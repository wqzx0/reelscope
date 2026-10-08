from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()

def banner():
    console.print(Panel.fit("[bold cyan]REELSCOPE[/bold cyan]\n[dim]Instagram Reels Analytics Tool[/dim]", box=box.ROUNDED))

def top_table(df, title="Top Reels"):
    table = Table(title=title, box=box.SIMPLE_HEAVY)
    for c in ["#","Reel","Views","ER","Score"]:
        table.add_column(c)
    for i, (_, r) in enumerate(df.iterrows(), 1):
        table.add_row(str(i), str(r.get("title") or r.reel_id)[:28],
                      f"{r.views:,.0f}", f"{r.engagement_rate:.2f}%",
                      f"{r.performance_score:.1f}")
    console.print(table)
