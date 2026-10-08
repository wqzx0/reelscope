import numpy as np
import pandas as pd

def safe_rate(numerator, denominator):
    n = pd.to_numeric(numerator, errors="coerce")
    d = pd.to_numeric(denominator, errors="coerce")
    return (n / d.replace(0, np.nan)) * 100

def add_metrics(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for c in ["views","likes","comments","shares","saves"]:
        if c not in out: out[c] = np.nan
    out["like_rate"] = safe_rate(out.likes, out.views)
    out["comment_rate"] = safe_rate(out.comments, out.views)
    out["share_rate"] = safe_rate(out.shares, out.views)
    out["save_rate"] = safe_rate(out.saves, out.views)
    out["engagement_rate"] = safe_rate(out[["likes","comments","shares","saves"]].fillna(0).sum(axis=1), out.views)
    if "followers_gained" in out:
        out["follower_conversion"] = safe_rate(out.followers_gained, out.views)
    else:
        out["follower_conversion"] = np.nan
    if "followers_at_publish" in out:
        out["views_to_follower"] = out.views / out.followers_at_publish.replace(0, np.nan)
    else:
        out["views_to_follower"] = np.nan
    return out

def performance_scores(df: pd.DataFrame) -> pd.Series:
    metrics = ["views","engagement_rate","share_rate","save_rate","comment_rate","follower_conversion"]
    normalized = pd.DataFrame(index=df.index)
    for m in metrics:
        if m not in df:
            continue
        s = pd.to_numeric(df[m], errors="coerce")
        med = s.median()
        if pd.isna(med) or med == 0:
            normalized[m] = 50.0
        else:
            # Log-like ratio against the user's own median, capped for stability.
            ratio = (s / med).clip(0, 4)
            normalized[m] = (ratio / 4 * 100).fillna(50)
    weights = {"views": .20, "engagement_rate": .25, "share_rate": .20,
               "save_rate": .15, "comment_rate": .10, "follower_conversion": .10}
    score = sum(normalized[m] * w for m, w in weights.items() if m in normalized)
    return score.fillna(50).round(1).clip(0, 100)

def enrich(df: pd.DataFrame) -> pd.DataFrame:
    out = add_metrics(df)
    out["performance_score"] = performance_scores(out)
    return out
