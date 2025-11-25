"""
Export PyTorch model to ONNX format for deployment.
"""

import torch
import torch.onnx
import argparse
from pathlib import Path

from .model import IPMSMController


def export_to_onnx(
    model_path: str,
    output_path: str,
    input_dim: int = 6,
    window_size: int = 10,
    hidden_dim: int = 64,
    num_layers: int = 2,
    output_dim: int = 2
):
    """Export PyTorch model to ONNX."""
    
    # Device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    
    # Load model
    model = IPMSMController(
        input_dim=input_dim,
        hidden_dim=hidden_dim,
        num_layers=num_layers,
        output_dim=output_dim
    ).to(device)
    
    model.load_state_dict(torch.load(model_path, map_location=device))
    model.eval()
    
    # Create dummy input
    dummy_input = torch.randn(1, window_size, input_dim).to(device)
    
    # Export
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    torch.onnx.export(
        model,
        dummy_input,
        str(output_path),
        export_params=True,
        opset_version=11,
        do_constant_folding=True,
        input_names=['input'],
        output_names=['output'],
        dynamic_axes={
            'input': {0: 'batch_size', 1: 'sequence_length'},
            'output': {0: 'batch_size'}
        }
    )
    
    print(f"Model exported to {output_path}")


def main():
    parser = argparse.ArgumentParser(description='Export PyTorch model to ONNX')
    parser.add_argument('--model', type=str, required=True, help='Path to PyTorch model')
    parser.add_argument('--output', type=str, default='saved_models/motor_pred.onnx', help='Output ONNX path')
    parser.add_argument('--input_dim', type=int, default=6, help='Input dimension')
    parser.add_argument('--window_size', type=int, default=10, help='Input window size')
    parser.add_argument('--hidden_dim', type=int, default=64, help='Hidden dimension')
    parser.add_argument('--num_layers', type=int, default=2, help='Number of RNN layers')
    parser.add_argument('--output_dim', type=int, default=2, help='Output dimension')
    
    args = parser.parse_args()
    
    export_to_onnx(
        args.model,
        args.output,
        args.input_dim,
        args.window_size,
        args.hidden_dim,
        args.num_layers,
        args.output_dim
    )


if __name__ == '__main__':
    main()

