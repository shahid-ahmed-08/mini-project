"""
Evaluation script with metrics and plots.
"""

import torch
import torch.nn as nn
from torch.utils.data import DataLoader
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import argparse
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

from .model import IPMSMController
from .dataset import IPMSMDataset


def evaluate_model(model, dataloader, dataset, device):
    """Evaluate model and return predictions."""
    model.eval()
    predictions = []
    targets = []
    
    with torch.no_grad():
        for X, y in dataloader:
            X, y = X.to(device), y.to(device)
            outputs = model(X)
            
            predictions.append(outputs.cpu().numpy())
            targets.append(y.cpu().numpy())
    
    predictions = np.concatenate(predictions, axis=0)
    targets = np.concatenate(targets, axis=0)
    
    # Denormalize
    predictions = dataset.denormalize(predictions)
    targets = dataset.denormalize(targets)
    
    return predictions, targets


def compute_metrics(predictions, targets):
    """Compute evaluation metrics."""
    mse = mean_squared_error(targets, predictions)
    mae = mean_absolute_error(targets, predictions)
    r2 = r2_score(targets, predictions)
    rmse = np.sqrt(mse)
    
    return {
        'MSE': mse,
        'MAE': mae,
        'RMSE': rmse,
        'R2': r2
    }


def plot_predictions(predictions, targets, output_path):
    """Plot predictions vs targets."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    output_names = ['vd', 'vq']
    for i, name in enumerate(output_names):
        ax = axes[i]
        ax.scatter(targets[:, i], predictions[:, i], alpha=0.5)
        ax.plot([targets[:, i].min(), targets[:, i].max()],
                [targets[:, i].min(), targets[:, i].max()], 'r--', lw=2)
        ax.set_xlabel(f'True {name}')
        ax.set_ylabel(f'Predicted {name}')
        ax.set_title(f'{name} Prediction')
        ax.grid(True)
    
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def main():
    parser = argparse.ArgumentParser(description='Evaluate IPMSM neural network controller')
    parser.add_argument('--model', type=str, required=True, help='Path to trained model')
    parser.add_argument('--data', type=str, required=True, help='Path to test data CSV')
    parser.add_argument('--window_size', type=int, default=10, help='Input window size')
    parser.add_argument('--hidden_dim', type=int, default=64, help='Hidden dimension')
    parser.add_argument('--num_layers', type=int, default=2, help='Number of RNN layers')
    parser.add_argument('--output', type=str, default='evaluation_results.png', help='Output plot path')
    
    args = parser.parse_args()
    
    # Device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    
    # Load data
    data = pd.read_csv(args.data)
    dataset = IPMSMDataset(data, window_size=args.window_size)
    dataloader = DataLoader(dataset, batch_size=32, shuffle=False)
    
    # Load model
    model = IPMSMController(
        input_dim=len(dataset.input_cols),
        hidden_dim=args.hidden_dim,
        num_layers=args.num_layers,
        output_dim=len(dataset.output_cols)
    ).to(device)
    
    model.load_state_dict(torch.load(args.model, map_location=device))
    
    # Evaluate
    predictions, targets = evaluate_model(model, dataloader, dataset, device)
    
    # Compute metrics
    metrics = compute_metrics(predictions, targets)
    print("Evaluation Metrics:")
    for key, value in metrics.items():
        print(f"  {key}: {value:.6f}")
    
    # Plot
    plot_predictions(predictions, targets, args.output)
    print(f"Plot saved to {args.output}")


if __name__ == '__main__':
    main()

