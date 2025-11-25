"""
Telemetry data packaging utilities.
"""

from typing import Dict, Any
from datetime import datetime


class TelemetryPackager:
    """Package telemetry data for transmission."""
    
    @staticmethod
    def package(telemetry: Dict[str, Any]) -> Dict[str, Any]:
        """
        Package telemetry data.
        
        Args:
            telemetry: Raw telemetry dictionary
            
        Returns:
            Packaged telemetry dictionary
        """
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "time": telemetry.get("time", 0.0),
            "id": telemetry.get("id", 0.0),
            "iq": telemetry.get("iq", 0.0),
            "vd": telemetry.get("vd", 0.0),
            "vq": telemetry.get("vq", 0.0),
            "omega_r": telemetry.get("omega_r", 0.0),
            "theta_r": telemetry.get("theta_r", 0.0),
            "torque": telemetry.get("torque", 0.0)
        }

