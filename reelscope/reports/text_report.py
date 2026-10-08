from pathlib import Path
def write(df, path, summary, insights, recommendations):
    top = df.sort_values("performance_score", ascending=False).head(10)
    lines = ["REELSCOPE REPORT","="*70,"",f"Reels: {summary['reel_count']}",
             f"Average views: {summary['average_views']:.1f}",
             f"Average engagement: {summary['average_engagement_rate']:.2f}%",
             f"Average score: {summary['average_score']:.1f}","",
             "TOP REELS","-"]
    for _, r in top.iterrows():
        lines.append(f"{r.reel_id} | {r.get('title','')} | {r.views:,.0f} views | {r.performance_score:.1f} score")
    lines += ["","INSIGHTS","-"] + [f"- {x}" for x in insights] + ["","RECOMMENDATIONS","-"] + [f"- {x}" for x in recommendations]
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text("\n".join(lines), encoding="utf-8")
