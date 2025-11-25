"""
Ring buffer for maintaining sliding window of inputs.
"""

import numpy as np
from typing import List


class RingBuffer:
    """Fixed-size ring buffer for time-series data."""
    
    def __init__(self, size: int, feature_dim: int):
        """
        Initialize ring buffer.
        
        Args:
            size: Buffer size (number of timesteps)
            feature_dim: Number of features per timestep
        """
        self.size = size
        self.feature_dim = feature_dim
        self.buffer = np.zeros((size, feature_dim))
        self.index = 0
        self.full = False
    
    def append(self, data: List[float]):
        """
        Append new data point.
        
        Args:
            data: List of feature values
        """
        if len(data) != self.feature_dim:
            raise ValueError(f"Expected {self.feature_dim} features, got {len(data)}")
        
        self.buffer[self.index] = data
        self.index = (self.index + 1) % self.size
        
        if self.index == 0:
            self.full = True
    
    def get_all(self) -> np.ndarray:
        """
        Get all data in correct order (oldest to newest).
        
        Returns:
            Array of shape (size, feature_dim)
        """
        if self.full:
            # Buffer is full, return in correct order
            return np.concatenate([self.buffer[self.index:], self.buffer[:self.index]], axis=0)
        else:
            # Buffer not full yet, return only filled portion
            return self.buffer[:self.index]
    
    def reset(self):
        """Reset buffer."""
        self.buffer = np.zeros((self.size, self.feature_dim))
        self.index = 0
        self.full = False

