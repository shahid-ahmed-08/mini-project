"""
Deterministic simulation runner for dataset generation.
"""

import numpy as np
import sys
from pathlib import Path
from typing import List, Dict, Any, Optional, Callable

# Handle both module import and standalone script execution
try:
    from .ipmsm_model import SimpleIPMSM
except ImportError:
    sys.path.insert(0, str(Path(__file__).parent))
    from ipmsm_model import SimpleIPMSM


class SimRunner:
    """
    Utility for running IPMSM model forward for N steps.
    Provides deterministic simulation suitable for dataset generation.
    """
    
    def __init__(
        self,
        model: Optional[SimpleIPMSM] = None,
        control_callback: Optional[Callable] = None
    ):
        self.model = model or SimpleIPMSM()
        self.control_callback = control_callback
        self.time = 0.0
        self.history = []
        
    def step(self, vd: float, vq: float, load_torque: float = 0.0) -> Dict[str, Any]:
        """
        Execute one simulation step.
        
        Args:
            vd: d-axis voltage command (V)
            vq: q-axis voltage command (V)
            load_torque: Load torque (N⋅m)
            
        Returns:
            Dictionary with state and telemetry data
        """
        # Run control callback if provided
        if self.control_callback:
            vd, vq = self.control_callback(self.model, self.time)
        
        # Step the model
        id, iq, Te, omega, theta = self.model.step(vd, vq, load_torque)
        
        # Update time
        self.time += self.model.dt
        
        # Package telemetry
        telemetry = {
            'vd': vd,
            'vq': vq,
            'id': id,
            'iq': iq,
            'Te': Te,
            'omega': omega,
            'theta': theta
        }
        
        # Store in history
        self.history.append(telemetry)
        
        return telemetry
    
    def reset(self):
        """Reset simulator to initial state."""
        self.model.reset()
        self.time = 0.0
        self.history = []
    
    def run_simulation(
        self,
        sequence_of_vd_vq: List[tuple],
        load_profile: Optional[List[float]] = None
    ) -> List[Dict[str, Any]]:
        """
        Run simulation with given voltage sequence and load profile.
        
        Args:
            sequence_of_vd_vq: List of (vd, vq) tuples for each time step
            load_profile: Optional list of load torque values (one per step).
                         If None, uses zero load torque.
            
        Returns:
            List of time-series dictionaries with keys:
            ['vd', 'vq', 'id', 'iq', 'Te', 'omega', 'theta']
        """
        self.reset()
        
        if load_profile is None:
            load_profile = [0.0] * len(sequence_of_vd_vq)
        
        if len(load_profile) != len(sequence_of_vd_vq):
            raise ValueError("load_profile must have same length as sequence_of_vd_vq")
        
        for (vd, vq), load_torque in zip(sequence_of_vd_vq, load_profile):
            self.step(vd, vq, load_torque)
        
        return self.history
    
    def run_for_duration(
        self,
        duration: float,
        vd_func: Optional[Callable[[float], float]] = None,
        vq_func: Optional[Callable[[float], float]] = None,
        load_func: Optional[Callable[[float], float]] = None
    ) -> List[Dict[str, Any]]:
        """
        Run simulation for a specified duration with time-dependent functions.
        
        Args:
            duration: Simulation duration (s)
            vd_func: Function vd(t) for d-axis voltage
            vq_func: Function vq(t) for q-axis voltage
            load_func: Function load_torque(t) for load torque
            
        Returns:
            List of telemetry dictionaries
        """
        self.reset()
        end_time = self.time + duration
        dt = self.model.dt
        
        while self.time < end_time:
            vd = vd_func(self.time) if vd_func else 0.0
            vq = vq_func(self.time) if vq_func else 0.0
            load_torque = load_func(self.time) if load_func else 0.0
            
            self.step(vd, vq, load_torque)
        
        return self.history

