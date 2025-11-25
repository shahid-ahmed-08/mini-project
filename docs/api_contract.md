# API Contract

## REST Endpoints

### GET /health
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T00:00:00Z"
}
```

### POST /api/scenarios/load
Load a scenario configuration.

**Request Body:**
```json
{
  "scenario": "step_response"
}
```

**Response:**
```json
{
  "status": "loaded",
  "scenario": "step_response"
}
```

### POST /api/control/start
Start the control loop.

**Response:**
```json
{
  "status": "started"
}
```

### POST /api/control/stop
Stop the control loop.

**Response:**
```json
{
  "status": "stopped"
}
```

## WebSocket Endpoint

### ws://localhost:8000/ws

**Message Format:**
```json
{
  "type": "telemetry",
  "timestamp": 1234567890.123,
  "data": {
    "id": 0.0,
    "iq": 0.0,
    "vd": 0.0,
    "vq": 0.0,
    "omega_r": 0.0,
    "theta_r": 0.0,
    "torque": 0.0
  }
}
```

**Client Messages:**
- `{"type": "subscribe"}` - Subscribe to telemetry stream
- `{"type": "set_reference", "id_ref": 0.0, "iq_ref": 0.0}` - Set reference currents
- `{"type": "set_voltage", "vd": 0.0, "vq": 0.0}` - Set direct voltage commands

