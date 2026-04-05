# Physics module initialization

from .constants import C, G, DEFAULT_BOUNDS, DEFAULT_RESOLUTION
from .metrics import minkowski_metric, gaussian_curvature_bump, curved_static_metric

__all__ = [
    'C',
    'G', 
    'DEFAULT_BOUNDS',
    'DEFAULT_RESOLUTION',
    'minkowski_metric',
    'gaussian_curvature_bump',
    'curved_static_metric',
]