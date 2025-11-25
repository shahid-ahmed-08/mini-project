"""
Real-time control loop integrating simulation and neural network controller.
"""

import asyncio
import numpy as np
from pathlib import Path
from typing import Optional, Callable, List
from .config import Config
from .inference import InferenceEngine
from .pi_controller import PIController
from .telemetry import TelemetryPackager
from sim.sim_runner import SimRunner
from sim.ipmsm_model import IPMSMModel
from server.utils.ring_buffer import RingBuffer


class ControlLoop:
    """Real-time control loop."""
    
    def __init__(self, config: Config):
        self.config = config
        self.running = False
        self.task: Optional[asyncio.Task] = None
        
        # Initialize components
        self.model = IPMSMModel(dt=config.dt)
        self.sim_runner = SimRunner(self.model)
        
        # Inference engine
        if config.use_onnx and Path(config.onnx_model_path).exists():
            self.inference = InferenceEngine(
                onnx_path=config.onnx_model_path,
                use_onnx=True,
                input_dim=config.input_dim,
                window_size=config.window_size
            )
        else:
            self.inference = InferenceEngine(
                model_path=config.model_path,
                use_onnx=False,
                input_dim=config.input_dim,
                window_size=config.window_size
            )
        
        # PI controller (baseline)
        self.pi_controller = PIController()
        
        # Ring buffer for input window
        self.input_buffer = RingBuffer(config.window_size, config.input_dim)
        
        # Telemetry
        self.telemetry_packager = TelemetryPackager()
        self.telemetry_callbacks: List[Callable] = []
        
        # Control mode
        self.use_nn_control = True
        self.id_ref = config.id_ref
        self.iq_ref = config.iq_ref
    
    async def initialize(self):
        """Initialize control loop."""
        # Pre-fill buffer with zeros
        for _ in range(self.config.window_size):
            state = self.model.get_state()
            self.input_buffer.append([
                state['id'],
                state['iq'],
                self.id_ref,
                self.iq_ref,
                state['omega_r'],
                state['theta_r']
            ])
    
    async def start(self):
        """Start the control loop."""
        if self.running:
            return
        
        self.running = True
        self.task = asyncio.create_task(self._control_loop())
    
    async def stop(self):
        """Stop the control loop."""
        self.running = False
        if self.task:
            await self.task
    
    async def _control_loop(self):
        """Main control loop."""
        dt = 1.0 / self.config.control_frequency
        
        while self.running:
            loop_start = asyncio.get_event_loop().time()
            
            # Get current state
            state = self.model.get_state()
            
            # Update input buffer
            self.input_buffer.append([
                state['id'],
                state['iq'],
                self.id_ref,
                self.iq_ref,
                state['omega_r'],
                state['theta_r']
            ])
            
            # Get control action
            if self.use_nn_control:
                # Neural network control
                input_window = np.array(self.input_buffer.get_all())
                control_output = self.inference.predict(input_window)
                vd, vq = control_output[0], control_output[1]
            else:
                # PI control
                vd, vq = self.pi_controller.compute(
                    id_ref=self.id_ref,
                    iq_ref=self.iq_ref,
                    id=state['id'],
                    iq=state['iq']
                )
            
            # Step simulation
            telemetry = self.sim_runner.step(vd, vq)

            # Adapt telemetry keys for WebSocket consumers
            # SimRunner returns keys: vd, vq, id, iq, Te, omega, theta
            # WebSocket broadcasting expects: id, iq, vd, vq, omega_r, theta_r, torque
            telemetry_for_ws = {
                **telemetry,
                "omega_r": telemetry.get("omega", 0.0),
                "theta_r": telemetry.get("theta", 0.0),
                "torque": telemetry.get("Te", 0.0),
            }

            # Broadcast telemetry
            for callback in self.telemetry_callbacks:
                try:
                    await callback(telemetry_for_ws)
                except Exception as e:
                    print(f"Telemetry callback error: {e}")
            
            # Maintain control frequency
            elapsed = asyncio.get_event_loop().time() - loop_start
            sleep_time = max(0, dt - elapsed)
            await asyncio.sleep(sleep_time)
    
    def set_reference(self, id_ref: float, iq_ref: float):
        """Set reference currents."""
        self.id_ref = id_ref
        self.iq_ref = iq_ref
    
    def set_voltage(self, vd: float, vq: float):
        """Set direct voltage commands (bypass controller)."""
        # This would require a different control mode
        pass
    
    def add_telemetry_callback(self, callback: Callable):
        """Add telemetry callback."""
        self.telemetry_callbacks.append(callback)

