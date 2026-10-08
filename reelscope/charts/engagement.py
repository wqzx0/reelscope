from pathlib import Path
import matplotlib.pyplot as plt

def engagement_chart(df, output):
    cols = [c for c in ["like_rate","comment_rate","share_rate","save_rate"] if c in df]
    values = [df[c].median() for c in cols]
    fig, ax = plt.subplots(figsize=(9,5))
    ax.bar(cols, values)
    ax.set_title("Median Engagement Rates")
    ax.set_ylabel("Percent")
    fig.tight_layout()
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=140)
    plt.close(fig)
