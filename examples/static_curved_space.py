#!/usr/bin/env python3
"""
Example: Visualize a static curved space configuration.

This script demonstrates the basic workflow:
1. Create a simulation grid
2. Define a curved spacetime metric (Gaussian bump)
3. Extract and visualize a 2D slice of the curvature
"""

import sys
import os

# Add src to path for development
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

import numpy as np
from src.core import SimulationGrid
from src.physics import curved_static_metric
from src.visualization import plot_curvature_scalar


def main():
    print("Warp Bubble Simulation - Static Curved Space Example")
    print("=" * 55)
    
    # Step 1: Create simulation grid
    print("\n[1] Creating simulation grid...")
    grid = SimulationGrid(
        bounds={'x': (-5.0, 5.0), 'y': (-5.0, 5.0), 'z': (-5.0, 5.0)},
        resolution=50
    )
    X, Y, Z = grid.get_coords()
    print(f"    Grid shape: {grid.get_shape()}")
    print(f"    Bounds: x={grid.bounds['x']}, y={grid.bounds['y']}, z={grid.bounds['z']}")
    
    # Step 2: Compute curved spacetime metric
    print("\n[2] Computing curved spacetime metric (Gaussian bump)...")
    amplitude = 0.5
    width = 2.0
    metric = curved_static_metric(X, Y, Z, amplitude=amplitude, width=width)
    print(f"    Metric tensor shape: {metric.shape}")
    print(f"    Curvature amplitude: {amplitude}")
    print(f"    Curvature width: {width}")
    
    # Step 3: Extract spatial curvature component (g_xx - 1 gives us the perturbation h)
    print("\n[3] Extracting curvature field for visualization...")
    # The deviation from flat space in the xx component
    curvature_field = metric[:, :, grid.resolution['z']//2, 1, 1] - 1.0
    X_slice, Y_slice = grid.slice_z()
    print(f"    Slice shape: {curvature_field.shape}")
    
    # Step 4: Visualize
    print("\n[4] Generating visualization...")
    try:
        fig = plot_curvature_scalar(
            X_slice, 
            Y_slice, 
            curvature_field,
            title=f"Static Curved Space (z=0 slice)\nAmplitude={amplitude}, Width={width}",
            save_path="curved_space_example.png",
            show=False  # Set to True if running interactively with display
        )
        print("    ✓ Saved figure to 'curved_space_example.png'")
    except Exception as e:
        print(f"    Warning: Could not save/display plot: {e}")
        print("    (This is normal in headless environments)")
    
    print("\n" + "=" * 55)
    print("Example completed successfully!")
    print("\nTo view the plot, set show=True in plot_curvature_scalar()")
    print("or open the saved PNG file.")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
