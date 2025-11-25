# Improved IPMSM Neural Network Control System

A comprehensive digital twin and real-time control system for Interior Permanent Magnet Synchronous Motor (IPMSM) using neural network-based control.

## Project Structure

```
improved-ipmsm-nn-control/
├── sim/          # Digital twin: motor physics & dataset generation
├── ml/           # ML pipeline: training & model export
├── server/       # Backend real-time engine (FastAPI)
└── web/          # React dashboard (front-end)
```

## Features

- **Digital Twin Simulation**: Physics-based IPMSM model for dataset generation
- **Neural Network Control**: CNN+GRU/LSTM-based predictive controller
- **Real-time Backend**: FastAPI server with WebSocket support for live telemetry
- **Interactive Dashboard**: React-based web interface for monitoring and control

## Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Install frontend dependencies:
```bash
cd web
npm install
```

### Running the System

1. Start the backend server:
```bash
cd server
python app.py
```

2. Start the frontend development server:
```bash
cd web
npm run dev
```

3. Access the dashboard at `http://localhost:5173`

## Documentation

See the `docs/` folder for detailed documentation:
- System architecture overview
- API contracts
- Dataset descriptions
- Mathematical equations used

## License

MIT License

