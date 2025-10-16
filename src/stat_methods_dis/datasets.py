from pathlib import Path
import pandas as pd

DATA_RAW = Path(__file__).resolve().parents[2] / "data" / "raw"
DATA_PROCESSED = Path(__file__).resolve().parents[2] / "data" / "processed"

def load_csv(name: str, kind: str = "raw") -> pd.DataFrame:
    base = DATA_RAW if kind == "raw" else DATA_PROCESSED
    return pd.read_csv(base / name)

def save_csv(df: pd.DataFrame, name: str, kind: str = "processed") -> None:
    base = DATA_PROCESSED if kind == "processed" else DATA_RAW
    base.mkdir(parents=True, exist_ok=True)
    df.to_csv(base / name, index=False)
