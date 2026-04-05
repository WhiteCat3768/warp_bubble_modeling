# Spacetime metrics module

import numpy as np
from typing import Tuple, Callable


def minkowski_metric(x: np.ndarray, y: np.ndarray, z: np.ndarray, t: float = 0.0) -> np.ndarray:
    """
    Returns the Minkowski metric tensor (flat spacetime) at given coordinates.
    Signature: (-, +, +, +)
    
    Parameters
    ----------
    x, y, z : np.ndarray
        Spatial coordinates
    t : float
        Time coordinate
    
    Returns
    -------
    np.ndarray
        4x4 metric tensor array
    """
    eta = np.diag([-1.0, 1.0, 1.0, 1.0])
    # Broadcast to match input shapes if needed
    shape = np.broadcast_shapes(x.shape, y.shape, z.shape)
    return np.broadcast_to(eta, shape + (4, 4))


def gaussian_curvature_bump(
    x: np.ndarray, 
    y: np.ndarray, 
    z: np.ndarray,
    amplitude: float = 1.0,
    width: float = 2.0
) -> np.ndarray:
    """
    Creates a simple static curved space configuration using a Gaussian bump.
    This modifies the spatial part of the metric to create curvature.
    
    ds² = -dt² + (1 + h(x,y,z)) * (dx² + dy² + dz²)
    
    where h is a Gaussian function.
    """
    r_squared = x**2 + y**2 + z**2
    h = amplitude * np.exp(-r_squared / (2 * width**2))
    return h


def curved_static_metric(
    x: np.ndarray, 
    y: np.ndarray, 
    z: np.ndarray, 
    t: float = 0.0,
    amplitude: float = 0.5,
    width: float = 2.0
) -> np.ndarray:
    """
    Returns a static curved spacetime metric with a Gaussian curvature bump.
    
    Parameters
    ----------
    x, y, z : np.ndarray
        Spatial coordinates (can be grids from np.meshgrid)
    t : float
        Time coordinate (static, so this has no effect)
    amplitude : float
        Strength of the curvature
    width : float
        Spatial extent of the curvature region
    
    Returns
    -------
    np.ndarray
        4x4 metric tensor at each point, shape [..., 4, 4]
    """
    h = gaussian_curvature_bump(x, y, z, amplitude, width)
    
    # Get base shape
    shape = np.broadcast_shapes(x.shape, y.shape, z.shape)
    
    # Create metric tensor array
    g = np.zeros(shape + (4, 4), dtype=np.float64)
    
    # Time component (unchanged from Minkowski)
    g[..., 0, 0] = -1.0
    
    # Spatial components scaled by curvature
    for i in range(1, 4):
        g[..., i, i] = 1.0 + h
    
    return g