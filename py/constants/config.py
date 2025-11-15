# Value limits for design parameters
MIN_VAL, MAX_VAL = 5, 75  # Minimum and maximum values for Width, Length, Height, etc.

# Colors used in plots
COLOR_DEFAULT = "blue"  # Default design color
COLOR_PARETO = "red"  # Pareto-optimal designs
COLOR_SELECTED = "green"  # Currently selected design

# Base value for calculations / defaults
BASE = 200

# Number of designs settings
MIN_DESIGNS = 1  # Minimum number of designs
MAX_DESIGNS = BASE  # Maximum number of designs
DEFAULT_DESIGNS = BASE  # Default number of designs

# Seed settings for reproducibility
MIN_SEED = 0
MAX_SEED = 100
DEFAULT_SEED = 0

# Top-N selection settings
MIN_TOPN = 1
MAX_TOPN = MAX_DESIGNS
DEFAULT_TOPN = MAX_DESIGNS

# Selected index settings
MIN_INDEX = 0
MAX_INDEX = MAX_DESIGNS - 1
DEFAULT_INDEX = MAX_DESIGNS - 1
