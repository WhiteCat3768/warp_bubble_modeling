# Warp Bubble Simulation

A Python-based research toolkit for simulating warp bubble configurations and curved spacetime geometries, designed for flexibility, readability, and operation on limited hardware.

## Overview

This project provides tools for:
- **Physics Models**: Spacetime metrics, curvature calculations, and energy conditions
- **Simulation Engine**: Grid-based numerical methods for evolving spacetime configurations  
- **Visualization**: 2D/3D plotting and animation of metric tensors and curvature fields
- **Configuration System**: YAML-based configuration for reproducible experiments

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Install package (optional, for development)
pip install -e .
```

## Quick Start

Run the basic example to visualize a static curved space configuration:

```bash
python examples/static_curved_space.py
```

This will generate a visualization of a Gaussian curvature bump in space.

## Project Structure

```
warp-bubble-sim/
├── src/                    # Main source code
│   ├── core/               # Simulation engine (grid, solver)
│   ├── physics/            # Physics models (metrics, constants)
│   └── visualization/      # Plotting and animation tools
├── config/                 # Configuration files
├── examples/               # Example scripts and notebooks
├── tests/                  # Test suite
└── docs/                   # Documentation (future)
```

## Basic Usage

```python
from src.core import SimulationGrid
from src.physics import curved_static_metric
from src.visualization import plot_curvature_scalar

# Create grid
grid = SimulationGrid(resolution=50)
X, Y, Z = grid.get_coords()

# Compute metric
metric = curved_static_metric(X, Y, Z, amplitude=0.5, width=2.0)

# Visualize
curvature = metric[:, :, 25, 1, 1] - 1.0  # Extract g_xx perturbation at z-slice
X_slice, Y_slice = grid.slice_z()
plot_curvature_scalar(X_slice, Y_slice, curvature)
```

## Configuration

Default parameters can be modified in `config/default.yaml`. Pre-defined scenarios are available in `config/scenarios/`.

## License

MIT License - see [LICENSE](LICENSE) for details.

## Contributing

Contributions are welcome! Please read our contributing guidelines (coming soon) before submitting pull requests.

## Acknowledgments

This project is for educational and research purposes. Warp drive physics remains theoretical, and this simulation toolkit is designed to explore the mathematical foundations of such concepts within general relativity.
