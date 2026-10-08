from dataclasses import dataclass
from datetime import datetime
import pandas as pd
import numpy as np

REQUIRED = ["reel_id"]
ALIASES = {
    "id": "reel_id", "reel": "reel_id", "reelid": "reel_id",
    "plays": "views", "video_views": "views", "view_count": "views",
    "likes_count": "likes", "comments_count": "comments",
    "shares_count": "shares", "saves_count": "saves",
    "date": "published_at", "published": "published_at",
    "duration": "duration_seconds",
    "followers": "followers_at_publish",
}

@dataclass
class ValidationResult:
    dataframe: pd.DataFrame
    errors: list[str]
    warnings: list[str]
    duplicates: int
    invalid_rows: int

def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    rename = {}
    for col in df.columns:
        key = str(col).strip().lower().replace(" ", "_").replace("-", "_")
        rename[col] = ALIASES.get(key, key)
    return df.rename(columns=rename)

def validate_dataframe(df: pd.DataFrame) -> ValidationResult:
    df = normalize_columns(df.copy())
    errors, warnings = [], []
    for col in REQUIRED:
        if col not in df.columns:
            errors.append(f"Missing required column: {col}")
    if errors:
        return ValidationResult(df, errors, warnings, 0, len(df))

    df["reel_id"] = df["reel_id"].astype(str).str.strip()
    duplicate_mask = df["reel_id"].duplicated(keep="first")
    duplicates = int(duplicate_mask.sum())
    if duplicates:
        warnings.append(f"{duplicates} duplicate Reel IDs detected.")
        df = df.loc[~duplicate_mask].copy()

    if "published_at" in df:
        parsed = pd.to_datetime(df["published_at"], errors="coerce")
        bad = int(parsed.isna().sum() - df["published_at"].isna().sum())
        if bad:
            warnings.append(f"{bad} invalid publication dates were found.")
        df["published_at"] = parsed

    numeric = ["views","likes","comments","shares","saves","reach","impressions",
               "watch_time_seconds","average_watch_time_seconds","followers_gained",
               "followers_at_publish","duration_seconds"]
    invalid_rows = 0
    for col in numeric:
        if col in df:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            neg = df[col].lt(0).fillna(False)
            invalid_rows += int(neg.sum())
            if neg.any():
                warnings.append(f"{int(neg.sum())} negative values found in {col}; converted to missing.")
                df.loc[neg, col] = np.nan

    if df.empty:
        errors.append("The dataset contains no valid rows after validation.")

    for col in ["views","likes","comments","shares","saves"]:
        if col not in df:
            warnings.append(f"No {col} data found; related metrics may be N/A.")

    return ValidationResult(df, errors, warnings, duplicates, invalid_rows)
