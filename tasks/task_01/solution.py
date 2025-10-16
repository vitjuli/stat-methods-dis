import numpy as np
import pandas as pd

def sample_mean(x: pd.Series) -> float:
    return float(np.mean(x))

def sample_variance_unbiased(x: pd.Series) -> float:
    return float(np.var(x, ddof=1))
