"""
Classical PI controller for baseline comparison.
"""

from typing import Tuple


class PIController:
    """Proportional-Integral controller for dq-axis currents."""
    
    def __init__(
        self,
        Kp_d: float = 1.0,
        Ki_d: float = 10.0,
        Kp_q: float = 1.0,
        Ki_q: float = 10.0
    ):
        self.Kp_d = Kp_d
        self.Ki_d = Ki_d
        self.Kp_q = Kp_q
        self.Ki_q = Ki_q
        
        # Integral terms
        self.integral_d = 0.0
        self.integral_q = 0.0
    
    def compute(
        self,
        id_ref: float,
        iq_ref: float,
        id: float,
        iq: float,
        dt: float = 0.0001
    ) -> Tuple[float, float]:
        """
        Compute PI control output.
        
        Args:
            id_ref: d-axis current reference (A)
            iq_ref: q-axis current reference (A)
            id: d-axis current (A)
            iq: q-axis current (A)
            dt: Time step (s)
            
        Returns:
            Tuple of (vd, vq) voltage commands
        """
        # Error
        error_d = id_ref - id
        error_q = iq_ref - iq
        
        # Integral update
        self.integral_d += error_d * dt
        self.integral_q += error_q * dt
        
        # Anti-windup (simple clamping)
        max_integral = 10.0
        self.integral_d = max(-max_integral, min(max_integral, self.integral_d))
        self.integral_q = max(-max_integral, min(max_integral, self.integral_q))
        
        # PI control
        vd = self.Kp_d * error_d + self.Ki_d * self.integral_d
        vq = self.Kp_q * error_q + self.Ki_q * self.integral_q
        
        return vd, vq
    
    def reset(self):
        """Reset integral terms."""
        self.integral_d = 0.0
        self.integral_q = 0.0

