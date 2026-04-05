# Grid module for spatial discretization

import numpy as np
from typing import Tuple, Dict, Optional


class SimulationGrid:
    """
    Manages spatial discretization for simulations.
    
    Attributes
    ----------
    bounds : dict
        Dictionary with 'x', 'y', 'z' keys, each containing (min, max) tuple
    resolution : int or dict
        Number of grid points in each dimension
    """
    
    def __init__(
        self,
        bounds: Optional[Dict[str, Tuple[float, float]]] = None,
        resolution: Optional[int] = 50
    ):
        """
        Initialize the simulation grid.
        
        Parameters
        ----------
        bounds : dict, optional
            Spatial bounds {'x': (xmin, xmax), 'y': (ymin, ymax), 'z': (zmin, zmax)}
            Defaults to symmetric bounds around origin
        resolution : int, optional
            Number of grid points per dimension (default: 50)
        """
        if bounds is None:
            self.bounds = {
                'x': (-10.0, 10.0),
                'y': (-10.0, 10.0),
                'z': (-10.0, 10.0),
            }
        else:
            self.bounds = bounds
        
        if isinstance(resolution, int):
            self.resolution = {
                'x': resolution,
                'y': resolution,
                'z': resolution,
            }
        else:
            self.resolution = resolution
        
        # Generate coordinate arrays
        self._generate_coords()
    
    def _generate_coords(self):
        """Generate 1D coordinate arrays and meshgrid."""
        self.x_1d = np.linspace(
            self.bounds['x'][0], 
            self.bounds['x'][1], 
            self.resolution['x']
        )
        self.y_1d = np.linspace(
            self.bounds['y'][0], 
            self.bounds['y'][1], 
            self.resolution['y']
        )
        self.z_1d = np.linspace(
            self.bounds['z'][0], 
            self.bounds['z'][1], 
            self.resolution['z']
        )
        
        # Create 3D meshgrid
        self.X, self.Y, self.Z = np.meshgrid(
            self.x_1d, 
            self.y_1d, 
            self.z_1d, 
            indexing='ij'
        )
    
    def get_coords(self) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Returns the 3D coordinate meshgrids.
        
        Returns
        -------
        tuple
            (X, Y, Z) meshgrid arrays
        """
        return self.X, self.Y, self.Z
    
    def get_shape(self) -> Tuple[int, int, int]:
        """Returns the shape of the grid."""
        return self.X.shape
    
    def slice_z(self, z_index: Optional[int] = None) -> Tuple[np.ndarray, np.ndarray]:
        """
        Get X, Y coordinates for a specific z-slice.
        
        Parameters
        ----------
        z_index : int, optional
            Index of z-slice. If None, returns middle slice.
        
        Returns
        -------
        tuple
            (X_slice, Y_slice) 2D arrays
        """
        if z_index is None:
            z_index = self.resolution['z'] // 2
        
        return self.X[:, :, z_index], self.Y[:, :, z_index]