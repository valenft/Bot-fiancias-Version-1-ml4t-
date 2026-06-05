"""Global configuration for the Bot Finanzas V1 repository."""

# Reproducibility seed for all model training and pipeline steps
SEED = 42

# Prediction horizon in business/trading days
HORIZON = 5

# Primary benchmarks for performance evaluation
BENCHMARKS = ["SPY"]

# Asset universe placeholder. Replace with CEDEAR tickers or other target symbols.
UNIVERSE = ["GGAL", "PBR", "BMA"]
