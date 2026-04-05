# 2D plotting utilities for visualization

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from typing import Optional, Tuple


def plot_metric_slice(
    X: np.ndarray,
    Y: np.ndarray,
    metric_component: np.ndarray,
    title: str = "Metric Component",
    cmap: str = "viridis",
    colorbar_label: str = "Value",
    save_path: Optional[str] = None,
    show: bool = True
) -> plt.Figure:
    """
    Plot a 2D slice of a metric tensor component.
    
    Parameters
    ----------
    X, Y : np.ndarray
        2D coordinate arrays
    metric_component : np.ndarray
        2D array of metric component values
    title : str
        Plot title
    cmap : str
        Matplotlib colormap name
    colorbar_label : str
        Label for colorbar
    save_path : str, optional
        If provided, save figure to this path
    show : bool
        Whether to display the plot
    
    Returns
    -------
    plt.Figure
        The created figure
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    
    im = ax.imshow(
        metric_component.T,
        extent=[X.min(), X.max(), Y.min(), Y.max()],
        origin='lower',
        cmap=cmap,
        aspect='auto'
    )
    
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_title(title)
    
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label(colorbar_label)
    
    plt.tight_layout()
    
    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches='tight')
    
    if show:
        plt.show()
    
    return fig


def plot_curvature_scalar(
    X: np.ndarray,
    Y: np.ndarray,
    curvature: np.ndarray,
    title: str = "Curvature Scalar Field",
    save_path: Optional[str] = None,
    show: bool = True
) -> plt.Figure:
    """
    Plot a scalar curvature field as a heatmap with contours.
    
    Parameters
    ----------
    X, Y : np.ndarray
        2D coordinate arrays
    curvature : np.ndarray
        2D array of curvature values
    title : str
        Plot title
    save_path : str, optional
        If provided, save figure to this path
    show : bool
        Whether to display the plot
    
    Returns
    -------
    plt.Figure
        The created figure
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Filled contour plot
    levels = np.linspace(curvature.min(), curvature.max(), 50)
    cf = ax.contourf(X, Y, curvature, levels=levels, cmap=cm.viridis)
    
    # Overlay contour lines
    cs = ax.contour(X, Y, curvature, levels=levels[::5], colors='white', 
                    linewidths=0.5, alpha=0.7)
    ax.clabel(cs, inline=True, fontsize=8, fmt='%.2f')
    
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_title(title)
    ax.set_aspect('equal')
    
    cbar = plt.colorbar(cf, ax=ax)
    cbar.set_label('Curvature')
    
    plt.tight_layout()
    
    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches='tight')
    
    if show:
        plt.show()
    
    return fig


def create_visualization_grid(
    grid_3d: np.ndarray,
    slice_axis: int = 2,
    slice_index: Optional[int] = None
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Extract a 2D slice from a 3D grid for visualization.
    
    Parameters
    ----------
    grid_3d : np.ndarray
        3D array of values
    slice_axis : int
        Axis along which to slice (0=x, 1=y, 2=z)
    slice_index : int, optional
        Index of slice. If None, uses middle index.
    
    Returns
    -------
    tuple
        (X_2d, Y_2d, values_2d) for plotting
    """
    if slice_index is None:
        slice_index = grid_3d.shape[slice_axis] // 2
    
    # Create slice
    if slice_axis == 0:
        values_2d = grid_3d[slice_index, :, :]
    elif slice_axis == 1:
        values_2d = grid_3d[:, slice_index, :]
    else:
        values_2d = grid_3d[:, :, slice_index]
    
    return values_2d