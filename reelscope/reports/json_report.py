import json
from pathlib import Path
def write(df, path, summary, insights, recommendations):
    records = json.loads(df.where(df.notna(), None).to_json(orient="records", date_format="iso"))
    payload = {"summary": summary, "insights": insights, "recommendations": recommendations, "reels": records}
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
