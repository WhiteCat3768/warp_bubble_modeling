# Warp Bubble Simulation Package

"""
warp_bubble_sim - A research toolkit for simulating warp bubble configurations.

This package provides tools for:
- Defining spacetime metrics and curvature configurations
- Numerical simulation on spatial grids  
- Visualization of metric tensors and curvature fields
- Configuration-driven experimentation
"""

__version__ = "0.1.0"
__author__ = "Warp Bubble Research Team"

from . import core
from . import physics
from . import visualization

__all__ = ['core', 'physics', 'visualization']