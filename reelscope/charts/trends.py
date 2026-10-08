from pathlib import Path
import matplotlib.pyplot as plt

def views_over_time(df, output):
    data = df.dropna(subset=["published_at"]).sort_values("published_at")
    fig, ax = plt.subplots(figsize=(10,5))
    ax.plot(data.published_at, data.views, marker="o", linewidth=1)
    ax.set_title("Reel Views Over Time")
    ax.set_ylabel("Views")
    fig.autofmt_xdate()
    fig.tight_layout()
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=140)
    plt.close(fig)

def score_over_time(df, output):
    data = df.dropna(subset=["published_at"]).sort_values("published_at")
    fig, ax = plt.subplots(figsize=(10,5))
    ax.plot(data.published_at, data.performance_score, marker="o", linewidth=1)
    ax.set_title("Performance Score Over Time")
    ax.set_ylabel("Score")
    ax.set_ylim(0,100)
    fig.autofmt_xdate()
    fig.tight_layout()
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=140)
    plt.close(fig)
