"""
Configuration management.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Config:
    """Server configuration."""
    
    # Model paths
    model_path: str = "ml/saved_models/motor_pred.pth"  # Not used in dummy mode
    onnx_model_path: str = "ml/saved_models/motor_pred.onnx"  # Not used in dummy mode
    use_onnx: bool = False  # Disable ONNX to use our dummy model
    
    # Control parameters
    control_frequency: float = 10000.0  # Hz
    dt: float = 0.0001  # s
    
    # Reference values
    id_ref: float = 0.0
    iq_ref: float = 0.0
    
    # Model parameters
    input_dim: int = 6
    window_size: int = 10
    hidden_dim: int = 64
    num_layers: int = 2
    output_dim: int = 2
    
    def __post_init__(self):
        """Validate configuration."""
        if self.control_frequency <= 0:
            raise ValueError("control_frequency must be positive")
        if self.dt <= 0:
            raise ValueError("dt must be positive")

