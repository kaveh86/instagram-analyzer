from instagram_analyzer.analysis.data import load_posts
from instagram_analyzer.analysis.report import build_report

ROWS = {
    "reach": ("Median reach", "{:,.0f}", 1),
    "share_rate": ("Share rate", "{:.2%}", 1),
    "save_rate": ("Save rate", "{:.2%}", 1),
    "skip_rate": ("Skip rate", "{:.1f}%", 1),
    "avg_watch_time_ms": ("Watch time", "{:.1f} s", 0.001),
    "caption_length": ("Caption length", "{:.0f}", 1),
}

report = build_report(load_posts())

print("=== Instagram Analyzer report ===")
print(f"{report['total_posts']} posts, {report['reels']} Reels, "
      f"{report['left_out']} left out for bad data")
print(f"Top {report['top_count']} Reels vs the other {report['rest_count']} (medians)")
print()
print(f"{'':16}{'Top':>12}{'Rest':>12}")
for key, (label, fmt, scale) in ROWS.items():
    top = report["compare"][key]["top"] * scale
    rest = report["compare"][key]["rest"] * scale
    print(f"{label:16}{fmt.format(top):>12}{fmt.format(rest):>12}")

print()
print("Best days for top Reels:", ", ".join(f"{day} ({n})" for day, n in report["top_weekdays"]))
print()
print("Your 3 best Reels:")
for post in report["best_posts"]:
    print(f"  {post['timestamp'][:10]}  reach {post['reach']:,}  {post['permalink']}")