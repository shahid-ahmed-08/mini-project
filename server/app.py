"""
FastAPI application with WebSocket support for real-time control.
"""

import asyncio
import json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import uvicorn

from .core.control_loop import ControlLoop
from .core.config import Config

app = FastAPI(title="IPMSM Control Server")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# WebSocket connections
active_connections: List[WebSocket] = []

# Control loop
control_loop: ControlLoop = None


@app.on_event("startup")
async def startup_event():
    """Initialize control loop on startup."""
    global control_loop
    config = Config()
    control_loop = ControlLoop(config)
    await control_loop.initialize()


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown."""
    global control_loop
    if control_loop:
        await control_loop.stop()


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


class ScenarioRequest(BaseModel):
    """Request body for loading a scenario from the frontend."""

    scenario: str


@app.post("/api/scenarios/load")
async def load_scenario(payload: ScenarioRequest):
    """Load a scenario configuration.

    Currently this just acknowledges the requested scenario. Control logic can
    later use `payload.scenario` to adjust references or load profiles.
    """
    return {"status": "loaded", "scenario": payload.scenario}


@app.post("/api/control/start")
async def start_control():
    """Start the control loop."""
    global control_loop
    if control_loop:
        await control_loop.start()
    return {"status": "started"}


@app.post("/api/control/stop")
async def stop_control():
    """Stop the control loop."""
    global control_loop
    if control_loop:
        await control_loop.stop()
    return {"status": "stopped"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time telemetry."""
    await websocket.accept()
    active_connections.append(websocket)
    
    try:
        # Subscribe to telemetry
        if control_loop:
            control_loop.add_telemetry_callback(lambda data: asyncio.create_task(broadcast_telemetry(data)))
        
        while True:
            # Receive messages from client
            data = await websocket.receive_text()
            message = json.loads(data)
            
            # Handle different message types
            if message.get("type") == "set_reference":
                id_ref = message.get("id_ref", 0.0)
                iq_ref = message.get("iq_ref", 0.0)
                if control_loop:
                    control_loop.set_reference(id_ref, iq_ref)
            
            elif message.get("type") == "set_voltage":
                vd = message.get("vd", 0.0)
                vq = message.get("vq", 0.0)
                if control_loop:
                    control_loop.set_voltage(vd, vq)
    
    except WebSocketDisconnect:
        active_connections.remove(websocket)
    except Exception as e:
        print(f"WebSocket error: {e}")
        if websocket in active_connections:
            active_connections.remove(websocket)


async def broadcast_telemetry(data: dict):
    """Broadcast telemetry to all connected clients."""
    try:
        # Convert all numpy types to native Python types
        def convert_numpy_types(obj):
            if hasattr(obj, 'item'):  # Check if it's a numpy type
                return obj.item()
            elif isinstance(obj, dict):
                return {k: convert_numpy_types(v) for k, v in obj.items()}
            elif isinstance(obj, (list, tuple)):
                return [convert_numpy_types(x) for x in obj]
            return obj

        # Create a copy of data with converted types
        converted_data = convert_numpy_types({
            "type": "telemetry",
            "timestamp": data.get("time", 0.0),
            "data": {
                "id": data.get("id", 0.0),
                "iq": data.get("iq", 0.0),
                "vd": data.get("vd", 0.0),
                "vq": data.get("vq", 0.0),
                "omega_r": data.get("omega_r", 0.0),
                "theta_r": data.get("theta_r", 0.0),
                "torque": data.get("torque", 0.0)
            }
        })
        
        message = json.dumps(converted_data)
    except Exception as e:
        print(f"Error preparing telemetry data: {e}")
        return
    
    disconnected = []
    for connection in active_connections:
        try:
            await connection.send_text(message)
        except:
            disconnected.append(connection)
    
    for conn in disconnected:
        if conn in active_connections:
            active_connections.remove(conn)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

