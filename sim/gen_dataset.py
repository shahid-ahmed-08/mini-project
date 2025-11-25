"""
Dataset generation pipeline for IPMSM ML training.
Generates CSV/NPY datasets with multiple trajectory types.
"""

import numpy as np
import pandas as pd
import argparse
import sys
from pathlib import Path
from typing import List, Tuple

# Handle both module import and standalone script execution
try:
    from .ipmsm_model import SimpleIPMSM
    from .sim_runner import SimRunner
except ImportError:
    # If running as standalone script, add parent directory to path
    sys.path.insert(0, str(Path(__file__).parent))
    from ipmsm_model import SimpleIPMSM
    from sim_runner import SimRunner


class DatasetGenerator:
    """
    Generate training datasets with multiple trajectory types.
    All generators are deterministic and reproducible.
    """
    
    def __init__(
        self,
        Ld: float = 0.001,
        Lq: float = 0.002,
        R: float = 0.1,
        psi: float = 0.1,
        pole_pairs: int = 4,
        J: float = 0.01,
        B: float = 0.001,
        dt: float = 0.0001
    ):
        """Initialize with IPMSM parameters."""
        self.model = SimpleIPMSM(
            Ld=Ld, Lq=Lq, R=R, psi=psi,
            pole_pairs=pole_pairs, J=J, B=B, dt=dt
        )
        self.runner = SimRunner(self.model)
        self.dt = dt
    
    def generate_random_voltages(
        self,
        num_samples: int,
        v_max: float = 12.0,
        seed: int = 42
    ) -> List[Tuple[float, float]]:
        """
        Generate random voltage patterns within ±v_max range.
        
        Args:
            num_samples: Number of samples to generate
            v_max: Maximum voltage magnitude (V)
            seed: Random seed for reproducibility
            
        Returns:
            List of (vd, vq) tuples
        """
        np.random.seed(seed)
        vd = np.random.uniform(-v_max, v_max, num_samples)
        vq = np.random.uniform(-v_max, v_max, num_samples)
        return list(zip(vd, vq))
    
    def generate_step_responses(
        self,
        num_samples: int,
        step_length: int = 50,
        v_max: float = 12.0,
        seed: int = 42
    ) -> List[Tuple[float, float]]:
        """
        Generate step response patterns.
        
        Args:
            num_samples: Total number of samples
            step_length: Length of each step (samples)
            v_max: Maximum step magnitude (V)
            seed: Random seed for reproducibility
            
        Returns:
            List of (vd, vq) tuples
        """
        np.random.seed(seed)
        sequence = []
        num_steps = num_samples // step_length
        
        for _ in range(num_steps):
            # Random step values
            vd_step = np.random.uniform(-v_max, v_max)
            vq_step = np.random.uniform(-v_max, v_max)
            
            # Create step
            for _ in range(step_length):
                sequence.append((vd_step, vq_step))
        
        # Fill remaining samples
        remaining = num_samples - len(sequence)
        for _ in range(remaining):
            sequence.append((0.0, 0.0))
        
        return sequence[:num_samples]
    
    def generate_sine_vq_excitation(
        self,
        num_samples: int,
        amplitude: float = 12.0,
        frequency: float = 1.0,
        vd_constant: float = 0.0
    ) -> List[Tuple[float, float]]:
        """
        Generate sine-wave vq excitation with constant vd.
        
        Args:
            num_samples: Number of samples
            amplitude: Amplitude of vq sine wave (V)
            frequency: Frequency of sine wave (Hz)
            vd_constant: Constant d-axis voltage (V)
            
        Returns:
            List of (vd, vq) tuples
        """
        sequence = []
        for i in range(num_samples):
            t = i * self.dt
            vq = amplitude * np.sin(2 * np.pi * frequency * t)
            sequence.append((vd_constant, vq))
        return sequence
    
    def generate_random_load_disturbance(
        self,
        num_samples: int,
        vd: float = 0.0,
        vq: float = 0.0,
        load_max: float = 5.0,
        disturbance_length: int = 100,
        seed: int = 42
    ) -> Tuple[List[Tuple[float, float]], List[float]]:
        """
        Generate random load disturbances with constant voltages.
        
        Args:
            num_samples: Number of samples
            vd: Constant d-axis voltage (V)
            vq: Constant q-axis voltage (V)
            load_max: Maximum load disturbance magnitude (N⋅m)
            disturbance_length: Length of each disturbance (samples)
            seed: Random seed for reproducibility
            
        Returns:
            Tuple of (voltage_sequence, load_profile)
        """
        np.random.seed(seed)
        voltage_sequence = [(vd, vq)] * num_samples
        load_profile = [0.0] * num_samples
        
        num_disturbances = num_samples // (disturbance_length * 2)
        
        for i in range(num_disturbances):
            start_idx = i * disturbance_length * 2
            end_idx = start_idx + disturbance_length
            
            if end_idx < num_samples:
                load_value = np.random.uniform(-load_max, load_max)
                for j in range(start_idx, end_idx):
                    load_profile[j] = load_value
        
        return voltage_sequence, load_profile
    
    def generate_mixed_dataset(
        self,
        total_samples: int,
        v_max: float = 12.0,
        seed: int = 42
    ) -> pd.DataFrame:
        """
        Generate mixed dataset with all trajectory types.
        
        Args:
            total_samples: Total number of samples
            v_max: Maximum voltage (V)
            seed: Random seed for reproducibility
            
        Returns:
            DataFrame with columns: vd, vq, id, iq, Te, omega, theta
        """
        np.random.seed(seed)
        all_data = []
        
        # Allocate samples to different patterns
        samples_per_pattern = total_samples // 4
        
        # 1. Random voltages
        print(f"Generating {samples_per_pattern} random voltage samples...")
        v_sequence = self.generate_random_voltages(samples_per_pattern, v_max, seed)
        self.runner.reset()
        data = self.runner.run_simulation(v_sequence)
        all_data.extend(data)
        
        # 2. Step responses
        print(f"Generating {samples_per_pattern} step response samples...")
        v_sequence = self.generate_step_responses(samples_per_pattern, step_length=50, v_max=v_max, seed=seed+1)
        self.runner.reset()
        data = self.runner.run_simulation(v_sequence)
        all_data.extend(data)
        
        # 3. Sine-wave vq excitation
        print(f"Generating {samples_per_pattern} sine-wave vq excitation samples...")
        v_sequence = self.generate_sine_vq_excitation(samples_per_pattern, amplitude=v_max, frequency=1.0)
        self.runner.reset()
        data = self.runner.run_simulation(v_sequence)
        all_data.extend(data)
        
        # 4. Random load disturbances
        print(f"Generating {samples_per_pattern} load disturbance samples...")
        v_sequence, load_profile = self.generate_random_load_disturbance(
            samples_per_pattern, vd=5.0, vq=5.0, load_max=5.0, seed=seed+2
        )
        self.runner.reset()
        data = self.runner.run_simulation(v_sequence, load_profile)
        all_data.extend(data)
        
        # Convert to DataFrame
        df = pd.DataFrame(all_data)
        
        # Ensure correct column order
        columns = ['vd', 'vq', 'id', 'iq', 'Te', 'omega', 'theta']
        df = df[columns]
        
        return df


def main():
    """CLI entry point for dataset generation."""
    parser = argparse.ArgumentParser(
        description='Generate IPMSM dataset for ML training'
    )
    parser.add_argument(
        '--out',
        type=str,
        default='dataset.csv',
        help='Output file path (default: dataset.csv)'
    )
    parser.add_argument(
        '--samples',
        type=int,
        default=20000,
        help='Total number of samples to generate (default: 20000)'
    )
    parser.add_argument(
        '--len',
        type=int,
        default=200,
        help='Length of each trajectory segment (default: 200)'
    )
    parser.add_argument(
        '--vmax',
        type=float,
        default=12.0,
        help='Maximum voltage magnitude in ±V range (default: 12.0)'
    )
    parser.add_argument(
        '--seed',
        type=int,
        default=42,
        help='Random seed for reproducibility (default: 42)'
    )
    parser.add_argument(
        '--format',
        type=str,
        choices=['csv', 'npy'],
        default='csv',
        help='Output format: csv or npy (default: csv)'
    )
    
    args = parser.parse_args()
    
    # Create generator
    generator = DatasetGenerator()
    
    # Generate dataset
    print(f"Generating {args.samples} samples...")
    print(f"Voltage range: ±{args.vmax} V")
    print(f"Random seed: {args.seed}")
    
    df = generator.generate_mixed_dataset(
        total_samples=args.samples,
        v_max=args.vmax,
        seed=args.seed
    )
    
    # Save dataset
    output_path = Path(args.out)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    if args.format == 'csv':
        df.to_csv(output_path, index=False)
        print(f"Dataset saved to {output_path}")
        print(f"Shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")
        print(f"\nFirst few rows:")
        print(df.head())
    else:
        np.save(output_path, df.values)
        print(f"Dataset saved to {output_path}")
        print(f"Shape: {df.shape}")


if __name__ == '__main__':
    main()
