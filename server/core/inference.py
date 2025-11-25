"""
Neural network inference wrapper for PyTorch and ONNX.
"""

import numpy as np
from typing import Optional, Tuple
import torch
import torch.nn as nn
import onnxruntime as ort
from pathlib import Path
import warnings


class InferenceEngine:
    """Wrapper for neural network inference."""
    
    def __init__(
        self,
        model_path: Optional[str] = None,
        onnx_path: Optional[str] = None,
        use_onnx: bool = True,
        input_dim: int = 6,
        window_size: int = 10,
        device: str = "cpu"
    ):
        self.input_dim = input_dim
        self.window_size = window_size
        self.device = device
        self.use_onnx = use_onnx
        self.model = None
        self.dummy_model = True
        
        try:
            if use_onnx and onnx_path and Path(onnx_path).exists():
                self._load_onnx(onnx_path)
                self.dummy_model = False
            elif model_path and Path(model_path).exists():
                self._load_pytorch(model_path)
                self.dummy_model = False
            else:
                warnings.warn(
                    "No valid model files found. Using dummy model for testing."
                    " This will generate random predictions."
                )
                self._init_dummy_model()
        except Exception as e:
            warnings.warn(
                f"Error loading model: {str(e)}\n"
                "Falling back to dummy model for testing."
            )
            self._init_dummy_model()
    
    def _load_onnx(self, onnx_path: str):
        """Load ONNX model."""
        self.session = ort.InferenceSession(onnx_path)
        self.use_onnx = True
    
    def _load_pytorch(self, model_path: str):
        """Load PyTorch model."""
        # Import here to avoid dependency if not using PyTorch
        from ml.model import IPMSMController
        
        self.model = IPMSMController(
            input_dim=self.input_dim,
            hidden_dim=64,
            num_layers=2,
            output_dim=2
        )
        self.model.load_state_dict(torch.load(model_path, map_location=self.device))
        self.model.eval()
        self.use_onnx = False
    
    def _init_dummy_model(self):
        """Initialize a dummy model for testing."""
        class DummyModel(nn.Module):
            def forward(self, x):
                # Return random values with the expected output shape (batch_size, 2)
                batch_size = x.size(0)
                return torch.randn(batch_size, 2)
        
        self.model = DummyModel().to(self.device)
        self.model.eval()
    
    def predict(self, input_window: np.ndarray) -> np.ndarray:
        """
        Run inference on input window.
        
        Args:
            input_window: Array of shape (window_size, input_dim)
            
        Returns:
            Output array of shape (output_dim,) - [vd, vq]
        """
        if self.dummy_model:
            # For dummy model, return random values
            return np.random.randn(2).astype(np.float32)
            
        # Ensure correct shape
        if input_window.shape != (self.window_size, self.input_dim):
            raise ValueError(f"Expected shape ({self.window_size}, {self.input_dim}), got {input_window.shape}")
        
        # Add batch dimension
        input_batch = input_window[np.newaxis, :, :].astype(np.float32)
        
        if self.use_onnx:
            # ONNX inference
            input_name = self.session.get_inputs()[0].name
            output = self.session.run(None, {input_name: input_batch})[0]
            return output[0]  # Remove batch dimension
        else:
            # PyTorch inference
            with torch.no_grad():
                input_tensor = torch.FloatTensor(input_batch).to(self.device)
                output = self.model(input_tensor)
                return output.cpu().numpy()[0]  # Remove batch dimension

