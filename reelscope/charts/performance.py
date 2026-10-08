from pathlib import Path
import matplotlib.pyplot as plt

def category_chart(df, output):
    data = df.groupby("category").performance_score.mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(9,5))
    data.plot(kind="bar", ax=ax)
    ax.set_title("Average Reel Performance by Category")
    ax.set_ylabel("Score")
    ax.set_ylim(0,100)
    fig.tight_layout()
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=140)
    plt.close(fig)
