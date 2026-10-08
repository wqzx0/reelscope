from pathlib import Path
import pandas as pd
from ..validator import validate_dataframe

def load_csv(path):
    path = Path(path)
    if not path.exists(): raise FileNotFoundError(path)
    df = pd.read_csv(path)
    return validate_dataframe(df)
