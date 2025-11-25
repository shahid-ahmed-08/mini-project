"""
Windowed dataset wrapper for IPMSM time-series data.
"""

import torch
from torch.utils.data import Dataset
import numpy as np
import pandas as pd
from typing import Tuple, Optional


class IPMSMDataset(Dataset):
    """
    Dataset for IPMSM control with windowed sequences.
    """
    
    def __init__(
        self,
        data: pd.DataFrame,
        window_size: int = 10,
        input_cols: Optional[list] = None,
        output_cols: Optional[list] = None,
        normalize: bool = True
    ):
        """
        Initialize dataset.
        
        Args:
            data: DataFrame with time-series data
            window_size: Number of timesteps in input window
            input_cols: Columns to use as input features
            output_cols: Columns to use as output targets
            normalize: Whether to normalize features
        """
        self.data = data.copy()
        self.window_size = window_size
        
        # Default input/output columns
        if input_cols is None:
            input_cols = ['id', 'iq', 'omega_r', 'theta_r']
        if output_cols is None:
            output_cols = ['vd', 'vq']
        
        self.input_cols = input_cols
        self.output_cols = output_cols
        
        # Extract features and targets
        self.X = self.data[input_cols].values
        self.y = self.data[output_cols].values
        
        # Normalize
        if normalize:
            self.X_mean = np.mean(self.X, axis=0)
            self.X_std = np.std(self.X, axis=0) + 1e-8
            self.y_mean = np.mean(self.y, axis=0)
            self.y_std = np.std(self.y, axis=0) + 1e-8
            
            self.X = (self.X - self.X_mean) / self.X_std
            self.y = (self.y - self.y_mean) / self.y_std
        else:
            self.X_mean = np.zeros(self.X.shape[1])
            self.X_std = np.ones(self.X.shape[1])
            self.y_mean = np.zeros(self.y.shape[1])
            self.y_std = np.ones(self.y.shape[1])
        
        # Create windows
        self.sequences = []
        for i in range(len(self.X) - window_size + 1):
            self.sequences.append((i, i + window_size))
    
    def __len__(self) -> int:
        return len(self.sequences)
    
    def __getitem__(self, idx: int) -> Tuple[torch.Tensor, torch.Tensor]:
        """Get a windowed sequence."""
        start, end = self.sequences[idx]
        
        X_window = self.X[start:end]
        y_target = self.y[end - 1]  # Predict next step
        
        return torch.FloatTensor(X_window), torch.FloatTensor(y_target)
    
    def denormalize(self, y: np.ndarray) -> np.ndarray:
        """Denormalize output predictions."""
        return y * self.y_std + self.y_mean

