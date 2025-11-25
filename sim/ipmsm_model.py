"""
dq-axis IPMSM model implementation for ML training.
Simple, lightweight, and deterministic model suitable for dataset generation.
"""

import numpy as np
from typing import Tuple


class SimpleIPMSM:
    """
    Simple Interior Permanent Magnet Synchronous Motor (IPMSM) model in dq-axis.
    
    This is a computationally lightweight model designed for ML training data generation.
    The model is deterministic and numerically stable.
    
    Parameters:
        Ld: d-axis inductance (H)
        Lq: q-axis inductance (H)
        R: Stator resistance (Ω)
        psi: Permanent magnet flux linkage (Wb)
        pole_pairs: Number of pole pairs
        J: Moment of inertia (kg⋅m²)
        B: Viscous friction coefficient (N⋅m⋅s/rad)
        dt: Time step (s)
    """
    
    def __init__(
        self,
        Ld: float = 0.001,        # d-axis inductance (H)
        Lq: float = 0.002,        # q-axis inductance (H)
        R: float = 0.1,           # Stator resistance (Ω)
        psi: float = 0.1,         # Permanent magnet flux (Wb)
        pole_pairs: int = 4,      # Number of pole pairs
        J: float = 0.01,          # Moment of inertia (kg⋅m²)
        B: float = 0.001,         # Viscous friction (N⋅m⋅s/rad)
        dt: float = 0.0001        # Time step (s)
    ):
        self.Ld = Ld
        self.Lq = Lq
        self.R = R
        self.psi = psi
        self.pole_pairs = pole_pairs
        self.J = J
        self.B = B
        self.dt = dt
        
        # State variables
        self.id = 0.0
        self.iq = 0.0
        self.omega = 0.0  # Electrical speed (rad/s)
        self.theta = 0.0  # Electrical angle (rad)
        self.torque = 0.0 # Electromagnetic torque (N·m)
        self.omega = 0.0
        self.theta = 0.0
        
    def step(
        self,
        vd: float,
        vq: float,
        load_torque: float = 0.0
    ) -> Tuple[float, float, float, float, float]:
        """
        Perform one simulation step.
        
        Args:
            vd: d-axis voltage (V)
            vq: q-axis voltage (V)
            load_torque: Load torque (N⋅m)
            
        Returns:
            Tuple of (id, iq, Te, omega, theta)
            - id: d-axis current (A)
            - iq: q-axis current (A)
            - Te: Electromagnetic torque (N⋅m)
            - omega: Rotor speed (rad/s)
            - theta: Rotor position (rad)
        """
        # Calculate electromagnetic torque
        Te = (3/2) * self.pole_pairs * (self.psi * self.iq + (self.Ld - self.Lq) * self.id * self.iq)
        
        # Update currents (dq-axis voltage equations)
        # vd = R*id + Ld*(did/dt) - omega*Lq*iq
        # vq = R*iq + Lq*(diq/dt) + omega*(Ld*id + psi)
        did_dt = (vd - self.R * self.id + self.omega * self.Lq * self.iq) / self.Ld
        diq_dt = (vq - self.R * self.iq - self.omega * (self.Ld * self.id + self.psi)) / self.Lq
        
        # Euler integration
        self.id += did_dt * self.dt
        self.iq += diq_dt * self.dt
        
        # Update mechanical dynamics
        # J*(domega/dt) = Te - Tl - B*omega
        domega_dt = (Te - load_torque - self.B * self.omega) / self.J
        self.omega += domega_dt * self.dt
        self.theta += self.omega * self.dt
        
        # Normalize theta to [0, 2π]
        self.theta = self.theta % (2 * np.pi)
        
        return self.id, self.iq, Te, self.omega, self.theta
    
    def reset(self):
        """Reset model to initial state."""
        self.id = 0.0
        self.iq = 0.0
        self.omega = 0.0
        self.theta = 0.0


    def get_state(self) -> dict:
        """
        Get the current state of the motor.
        
        Returns:
            dict: Dictionary containing the current state variables
        """
        return {
            'id': self.id,
            'iq': self.iq,
            'omega': self.omega,       # Electrical speed (rad/s)
            'omega_r': self.omega,     # Alias for compatibility
            'theta': self.theta,       # Electrical angle (rad)
            'theta_r': self.theta,     # Alias for compatibility
            'torque': self.torque,     # Electromagnetic torque (N·m)
            'vd': 0.0,                # d-axis voltage (V) - placeholder
            'vq': 0.0                 # q-axis voltage (V) - placeholder
        }

# Alias for backward compatibility
IPMSMModel = SimpleIPMSM

