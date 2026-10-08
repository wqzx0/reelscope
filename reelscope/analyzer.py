import pandas as pd
from .metrics import enrich

def analyze(df: pd.DataFrame) -> pd.DataFrame:
    out = enrich(df)
    if "published_at" in out:
        out["published_at"] = pd.to_datetime(out["published_at"], errors="coerce")
        out["weekday"] = out.published_at.dt.day_name()
        out["hour"] = out.published_at.dt.hour
        out["week"] = out.published_at.dt.to_period("W").astype(str)
    return out

def baseline(df):
    fields = ["views","engagement_rate","shares","saves","comments","performance_score"]
    return {f: float(df[f].median()) for f in fields if f in df and df[f].notna().any()}

def summary(df):
    return {
        "reel_count": int(len(df)),
        "average_views": float(df.views.mean()) if "views" in df else None,
        "median_views": float(df.views.median()) if "views" in df else None,
        "average_engagement_rate": float(df.engagement_rate.mean()) if "engagement_rate" in df else None,
        "average_score": float(df.performance_score.mean()) if "performance_score" in df else None,
    }
