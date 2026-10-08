from pathlib import Path
import json
import pandas as pd
from ..validator import validate_dataframe

def load_json(path):
    path = Path(path)
    if not path.exists(): raise FileNotFoundError(path)
    with path.open(encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data.get("reels", data.get("data", data))
    if not isinstance(data, list):
        raise ValueError("JSON must contain a list of Reel records or a 'reels'/'data' list.")
    return validate_dataframe(pd.DataFrame(data))
