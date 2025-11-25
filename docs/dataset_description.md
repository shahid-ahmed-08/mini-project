# Dataset Description

## Overview

The dataset is generated using the physics-based IPMSM simulation model and contains time-series data for training neural network controllers.

## Data Format

### CSV Format
- Timestamp (s)
- id (A) - d-axis current
- iq (A) - q-axis current
- vd (V) - d-axis voltage
- vq (V) - q-axis voltage
- omega_r (rad/s) - rotor speed
- theta_r (rad) - rotor position
- torque (N⋅m) - electromagnetic torque

### NPY Format
Multi-dimensional numpy arrays with shape `(samples, timesteps, features)` for windowed sequences.

## Scenarios

### Step Response
Rapid changes in reference currents to test transient behavior.

### Sine Sweep
Sinusoidal reference signals at varying frequencies for frequency response analysis.

### Load Disturbance
Step changes in load torque to evaluate disturbance rejection.

## Preprocessing

- Normalization: Features are normalized to zero mean and unit variance
- Windowing: Sequences are windowed with configurable lookback horizon
- Augmentation: Noise injection and time warping for robustness

