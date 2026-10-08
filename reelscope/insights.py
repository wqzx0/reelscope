def generate_insights(df):
    insights = []
    if len(df) < 3:
        return ["Not enough data to generate a reliable insight."]
    median_views = df.views.median()
    if df.views.max() >= median_views * 3:
        r = df.loc[df.views.idxmax()]
        insights.append(f'Reel "{r.get("title","Untitled")}" reached {r.views:,.0f} views, more than 3x the dataset median.')
    if "category" in df and df["category"].notna().any():
        cat = df.groupby("category")["performance_score"].mean().sort_values(ascending=False)
        if len(cat) >= 2:
            insights.append(f'Your strongest category by average score is "{cat.index[0]}" ({cat.iloc[0]:.1f}/100).')
    if "published_at" in df and df.published_at.notna().sum() >= 3:
        hour = df.dropna(subset=["hour"]).groupby("hour").performance_score.mean()
        if len(hour):
            h = int(hour.idxmax())
            insights.append(f'Your dataset shows higher average performance around {h:02d}:00.')
    if "share_rate" in df and df.share_rate.notna().any():
        if df.share_rate.median() > 0:
            insights.append(f'The median share rate is {df.share_rate.median():.2f}%; compare your highest-share Reels against this baseline.')
    return insights or ["Not enough data to generate a reliable insight."]

def recommendations(df):
    recs = []
    if "category" in df and df["category"].notna().any():
        cat = df.groupby("category").performance_score.mean().sort_values(ascending=False)
        if len(cat): recs.append(f'Test more content similar to your strongest category: {cat.index[0]}.')
    if "share_rate" in df:
        recs.append("Compare high-share Reels with the median to identify repeatable content patterns.")
    if "save_rate" in df:
        recs.append("Review your highest-save Reels for topics or formats worth testing again.")
    recs.append("Treat historical patterns as experiments, not guarantees of future reach.")
    return recs
