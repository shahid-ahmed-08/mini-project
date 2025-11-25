"""
CNN+GRU/LSTM neural network model for IPMSM control.
"""

import torch
import torch.nn as nn
from typing import Tuple, Optional


class IPMSMController(nn.Module):
    """
    Neural network controller for IPMSM.
    Architecture: CNN feature extraction + GRU/LSTM temporal modeling.
    """
    
    def __init__(
        self,
        input_dim: int = 6,      # [id, iq, id_ref, iq_ref, omega_r, theta_r]
        hidden_dim: int = 64,
        num_layers: int = 2,
        output_dim: int = 2,     # [vd, vq]
        use_lstm: bool = False,
        dropout: float = 0.1
    ):
        super(IPMSMController, self).__init__()
        
        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        self.num_layers = num_layers
        self.output_dim = output_dim
        
        # CNN feature extraction
        self.conv1d = nn.Sequential(
            nn.Conv1d(input_dim, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Conv1d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(),
        )
        
        # Temporal modeling
        if use_lstm:
            self.rnn = nn.LSTM(64, hidden_dim, num_layers, batch_first=True, dropout=dropout)
        else:
            self.rnn = nn.GRU(64, hidden_dim, num_layers, batch_first=True, dropout=dropout)
        
        # Output layer
        self.fc = nn.Sequential(
            nn.Linear(hidden_dim, 32),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(32, output_dim),
            nn.Tanh()  # Normalize outputs to [-1, 1]
        )
        
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            x: Input tensor of shape (batch, seq_len, input_dim)
            
        Returns:
            Output tensor of shape (batch, output_dim) - [vd, vq]
        """
        batch_size, seq_len, _ = x.shape
        
        # CNN feature extraction: (batch, seq_len, input_dim) -> (batch, input_dim, seq_len)
        x = x.transpose(1, 2)
        x = self.conv1d(x)  # (batch, 64, seq_len)
        x = x.transpose(1, 2)  # (batch, seq_len, 64)
        
        # RNN temporal modeling
        rnn_out, _ = self.rnn(x)  # (batch, seq_len, hidden_dim)
        
        # Use last timestep
        last_hidden = rnn_out[:, -1, :]  # (batch, hidden_dim)
        
        # Output layer
        output = self.fc(last_hidden)  # (batch, output_dim)
        
        return output


class SimpleLSTMController(nn.Module):
    """
    Simpler LSTM-based controller (alternative architecture).
    """
    
    def __init__(
        self,
        input_dim: int = 6,
        hidden_dim: int = 128,
        num_layers: int = 2,
        output_dim: int = 2,
        dropout: float = 0.1
    ):
        super(SimpleLSTMController, self).__init__()
        
        self.lstm = nn.LSTM(
            input_dim,
            hidden_dim,
            num_layers,
            batch_first=True,
            dropout=dropout if num_layers > 1 else 0
        )
        
        self.fc = nn.Sequential(
            nn.Linear(hidden_dim, 64),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(64, output_dim),
            nn.Tanh()
        )
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Forward pass."""
        lstm_out, _ = self.lstm(x)
        last_hidden = lstm_out[:, -1, :]
        output = self.fc(last_hidden)
        return output

