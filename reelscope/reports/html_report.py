from pathlib import Path
import html

def write(df, path, summary, insights, recommendations, chart_paths=None):
    chart_paths = chart_paths or []
    top = df.sort_values("performance_score", ascending=False).head(10)
    rows = "".join(
        f"<tr><td>{html.escape(str(r.reel_id))}</td><td>{html.escape(str(r.get('title','')))}</td>"
        f"<td>{r.views:,.0f}</td><td>{r.engagement_rate:.2f}%</td><td>{r.performance_score:.1f}</td></tr>"
        for _, r in top.iterrows()
    )
    charts = "".join(f'<div><img src="{html.escape(str(p))}" alt="ReelScope chart"></div>' for p in chart_paths)
    page = f"""<!doctype html><html><head><meta charset="utf-8"><title>ReelScope Report</title>
<style>body{{font-family:Arial,sans-serif;max-width:1100px;margin:40px auto;padding:0 20px;background:#111;color:#eee}}
.card{{background:#1b1b1b;padding:20px;margin:16px 0;border-radius:12px}} table{{width:100%;border-collapse:collapse}}
td,th{{padding:10px;border-bottom:1px solid #333;text-align:left}} img{{max-width:100%;margin:12px 0;border-radius:8px}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}} .metric{{font-size:25px;font-weight:bold}}
</style></head><body><h1>ReelScope</h1><p>Instagram Reels Analytics & Performance Report</p>
<div class="grid"><div class="card"><div class="metric">{summary['reel_count']}</div>Reels</div>
<div class="card"><div class="metric">{summary['average_views']:,.0f}</div>Avg. views</div>
<div class="card"><div class="metric">{summary['average_engagement_rate']:.2f}%</div>Avg. engagement</div>
<div class="card"><div class="metric">{summary['average_score']:.1f}</div>Avg. score</div></div>
<div class="card"><h2>Top Reels</h2><table><tr><th>ID</th><th>Title</th><th>Views</th><th>ER</th><th>Score</th></tr>{rows}</table></div>
<div class="card"><h2>Charts</h2>{charts}</div>
<div class="card"><h2>Insights</h2><ul>{''.join('<li>'+html.escape(x)+'</li>' for x in insights)}</ul></div>
<div class="card"><h2>Recommendations</h2><ul>{''.join('<li>'+html.escape(x)+'</li>' for x in recommendations)}</ul></div>
<div class="card"><small>Generated locally by ReelScope. Historical patterns are not guarantees of future performance.</small></div>
</body></html>"""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(page, encoding="utf-8")
