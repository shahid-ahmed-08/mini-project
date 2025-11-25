# System Overview

## Architecture

The Improved IPMSM Neural Network Control System consists of four main components:

1. **Simulation Module (sim/)**: Digital twin implementation with physics-based IPMSM model
2. **Machine Learning Module (ml/)**: Neural network training and model export pipeline
3. **Backend Server (server/)**: Real-time control engine with FastAPI and WebSocket support
4. **Web Dashboard (web/)**: React-based frontend for visualization and control

## Data Flow

```
User Input (Web Dashboard)
    ↓
WebSocket Connection
    ↓
FastAPI Backend (Control Loop)
    ↓
Neural Network Inference
    ↓
IPMSM Simulation
    ↓
Telemetry Data
    ↓
WebSocket → Dashboard
```

## Key Components

### Digital Twin (sim/)
- Physics-based dq-axis IPMSM model
- Step-wise simulation runner
- Dataset generation for training

### ML Pipeline (ml/)
- CNN+GRU/LSTM architecture
- Training and evaluation scripts
- ONNX model export for deployment

### Backend (server/)
- Real-time control loop
- Neural network inference engine
- Classical PI controller baseline
- WebSocket telemetry streaming

### Frontend (web/)
- Real-time plotting
- Interactive control sliders
- Scenario player
- PWM visualization

