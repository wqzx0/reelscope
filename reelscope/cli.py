import argparse
from pathlib import Path
from datetime import datetime
import pandas as pd
from rich.prompt import Prompt
from rich.table import Table

from .importers.csv_importer import load_csv
from .importers.json_importer import load_json
from .analyzer import analyze, summary
from .rankings import top_reels
from .insights import generate_insights, recommendations
from .utils.hashing import sha256_file
from .reports import json_report, csv_report, text_report, html_report
from .reports.terminal import console, banner, top_table
from .charts.trends import views_over_time, score_over_time
from .charts.engagement import engagement_chart
from .charts.performance import category_chart
from .storage.history import save, list_history, delete_analysis, clear_history

BASE = Path(__file__).resolve().parent.parent
REPORTS = BASE / "reports"
DB = BASE / "reelscope.db"

def load(path):
    suffix = Path(path).suffix.lower()
    if suffix == ".csv": result = load_csv(path)
    elif suffix == ".json": result = load_json(path)
    else: raise ValueError("Only CSV and JSON files are supported.")
    if result.errors: raise ValueError("; ".join(result.errors))
    return analyze(result.dataframe), result

def run_analysis(path):
    df, validation = load(path)
    return df, validation

def command_analyze(args):
    df, validation = run_analysis(args.file)
    s = summary(df)
    banner()
    console.print(f"[bold]Dataset:[/bold] {args.file}")
    console.print(f"Reels: {s['reel_count']} | Average views: {s['average_views']:,.0f} | "
                  f"Average engagement: {s['average_engagement_rate']:.2f}% | Score: {s['average_score']:.1f}")
    if validation.warnings:
        console.print("[yellow]Warnings:[/yellow]")
        for w in validation.warnings: console.print(f"  • {w}")
    top_table(top_reels(df, args.metric, args.limit))
    insights = generate_insights(df)
    console.print("[bold magenta]INSIGHTS[/bold magenta]")
    for x in insights: console.print(f"  • {x}")

def command_top(args):
    df, _ = run_analysis(args.file)
    banner(); top_table(top_reels(df, args.metric, args.limit), f"Top Reels by {args.metric}")

def command_trends(args):
    df, _ = run_analysis(args.file)
    out = REPORTS / "charts"; out.mkdir(parents=True, exist_ok=True)
    paths = []
    if df.published_at.notna().any():
        p1 = out / "views_over_time.png"; views_over_time(df,p1); paths.append(p1)
        p2 = out / "score_over_time.png"; score_over_time(df,p2); paths.append(p2)
    if "category" in df and df.category.notna().any():
        p3 = out / "category_performance.png"; category_chart(df,p3); paths.append(p3)
    console.print("[green]Trend charts generated:[/green]")
    for p in paths: console.print(f"  {p}")

def command_compare(args):
    df, _ = run_analysis(args.file)
    ids = args.ids
    selected = df[df.reel_id.astype(str).isin(ids)]
    if len(selected) < 2: raise ValueError("Provide at least two valid Reel IDs.")
    cols = ["reel_id","title","views","likes","comments","shares","saves","engagement_rate","performance_score"]
    table = Table(title="Reel Comparison")
    for c in cols: table.add_column(c)
    for _, r in selected.iterrows():
        table.add_row(*[str(r.get(c,"N/A")) if c in ["reel_id","title"] else
                        (f"{r[c]:,.2f}" if isinstance(r[c], (float,int)) and c not in ["views","likes","comments","shares","saves"] else f"{r.get(c,0):,.0f}") for c in cols])
    console.print(table)

def command_report(args):
    df, _ = run_analysis(args.file); s=summary(df)
    ins=generate_insights(df); recs=recommendations(df)
    REPORTS.mkdir(exist_ok=True)
    stem = datetime.now().strftime("report_%Y-%m-%d_%H%M%S")
    paths=[]
    if args.format in ("all","json"): p=REPORTS/f"{stem}.json"; json_report.write(df,p,s,ins,recs); paths.append(p)
    if args.format in ("all","csv"): p=REPORTS/f"{stem}.csv"; csv_report.write(df,p); paths.append(p)
    if args.format in ("all","txt"): p=REPORTS/f"{stem}.txt"; text_report.write(df,p,s,ins,recs); paths.append(p)
    if args.format in ("all","html"):
        chart_dir=REPORTS/"charts"; chart_dir.mkdir(exist_ok=True)
        cps=[]
        if df.published_at.notna().any():
            p1=chart_dir/"views_over_time.png"; views_over_time(df,p1); cps.append(str(p1.relative_to(REPORTS)))
            p2=chart_dir/"score_over_time.png"; score_over_time(df,p2); cps.append(str(p2.relative_to(REPORTS)))
        if "category" in df and df.category.notna().any():
            p3=chart_dir/"category_performance.png"; category_chart(df,p3); cps.append(str(p3.relative_to(REPORTS)))
        p=REPORTS/f"{stem}.html"; html_report.write(df,p,s,ins,recs,cps); paths.append(p)
    console.print("[green]Reports generated:[/green]")
    for p in paths: console.print(f"  {p}")

def command_history(_):
    rows=list_history(DB)
    if not rows: console.print("[dim]No analysis history yet.[/dim]"); return
    table=Table(title="Analysis History")
    for c in ["ID","Dataset","Date","Reels","Avg Views","Avg ER","Avg Score"]: table.add_column(c)
    for r in rows:
        table.add_row(str(r[0]),str(r[1]),str(r[3]),str(r[4]),f"{r[5] or 0:,.0f}",f"{r[6] or 0:.2f}%",f"{r[8] or 0:.1f}")
    console.print(table)

def build_parser():
    p=argparse.ArgumentParser(prog="reelscope", description="Local-first Instagram Reels analytics tool.")
    sub=p.add_subparsers(dest="command")
    for name, fn, helptext in [
        ("analyze",command_analyze,"Analyze a Reel dataset"),
        ("top",command_top,"Rank Reels"),
        ("trends",command_trends,"Generate trend charts"),
        ("compare",command_compare,"Compare selected Reels"),
        ("report",command_report,"Generate reports")]:
        sp=sub.add_parser(name,help=helptext); sp.add_argument("file")
        if name in ("analyze","top"):
            sp.add_argument("--metric",default="performance_score",choices=["views","likes","comments","shares","saves","engagement_rate","performance_score","follower_conversion"])
            sp.add_argument("--limit",type=int,default=10)
        if name=="compare": sp.add_argument("ids",nargs="+")
        if name=="report": sp.add_argument("--format",choices=["all","json","csv","txt","html"],default="all")
        sp.set_defaults(func=fn)
    h=sub.add_parser("history",help="View analysis history"); h.set_defaults(func=command_history)
    return p

def interactive():
    banner()
    while True:
        console.print("\n[1] Analyze dataset\n[2] Top Reels\n[3] Trends\n[4] Reports\n[5] History\n[0] Exit")
        choice=Prompt.ask("Select option",choices=["1","2","3","4","5","0"],default="0")
        if choice=="0": return
        try:
            if choice=="5": command_history(None); continue
            path=Prompt.ask("Dataset path",default="data/sample_reels.csv")
            if choice=="1": command_analyze(argparse.Namespace(file=path,metric="performance_score",limit=10))
            elif choice=="2": command_top(argparse.Namespace(file=path,metric="performance_score",limit=10))
            elif choice=="3": command_trends(argparse.Namespace(file=path))
            elif choice=="4": command_report(argparse.Namespace(file=path,format="all"))
        except Exception as e:
            console.print(f"[red]Error:[/red] {e}")

def main():
    parser=build_parser()
    args=parser.parse_args()
    if not args.command:
        interactive()
    else:
        try: args.func(args)
        except Exception as e:
            console.print(f"[red]Error:[/red] {e}")
            raise SystemExit(2)
