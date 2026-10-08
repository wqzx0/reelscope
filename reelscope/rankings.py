def top_reels(df, metric="performance_score", limit=10, ascending=False):
    if metric not in df.columns:
        raise ValueError(f"Unknown metric: {metric}")
    cols = [c for c in ["reel_id","title","views","engagement_rate","performance_score"] if c in df]
    return df.sort_values(metric, ascending=ascending, na_position="last").head(limit)[cols]

def rankings(df, limit=10):
    metrics = ["views","likes","comments","shares","saves","engagement_rate","performance_score","follower_conversion"]
    return {m: top_reels(df, m, limit) for m in metrics if m in df.columns}
