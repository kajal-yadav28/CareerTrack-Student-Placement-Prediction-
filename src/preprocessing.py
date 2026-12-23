import pandas as pd
from src.config import COLUMNS


def to_frame(student):
    """Put inputs in the same column order used during training."""
    return pd.DataFrame([student])[COLUMNS].astype(float)
