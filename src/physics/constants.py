# Physical constants and utility values

import numpy as np

# Speed of light (natural units where c=1 often used, but keeping SI for clarity)
C = 299792458.0  # m/s

# Gravitational constant
G = 6.67430e-11  # m^3 kg^-1 s^-2

# Planck length (for reference)
PLANCK_LENGTH = 1.616255e-35  # m

# Default simulation bounds
DEFAULT_BOUNDS = {
    'x': (-10.0, 10.0),
    'y': (-10.0, 10.0),
    'z': (-10.0, 10.0),
}

# Default grid resolution
DEFAULT_RESOLUTION = 100