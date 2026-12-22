# Regenerate the chart: python tools/chart.py data/dou-2026-monthly.csv dou-2026-positivity.png
import csv, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
m = [r["month"][5:] for r in rows]
ua = [float(r["ukrainian_avg_positivity"]) for r in rows]
ru = [float(r["russian_avg_positivity"]) for r in rows]
fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150)
ax.axhline(0, color="#999", lw=0.8)
ax.plot(m, ua, marker="o", color="#2a6fdb", lw=2)
ax.plot(m, ru, marker="o", color="#d9822b", lw=2)
ax.text(len(m)-0.8, ua[-1], "Ukrainian", color="#2a6fdb", va="center")
ax.text(len(m)-0.8, ru[-1], "Russian", color="#d9822b", va="center")
ax.set_xlim(-0.5, len(m)+0.8)
ax.set_title("DOU forum comments, 2026: average positivity by month (+1 / 0 / -1)", fontsize=10, loc="left")
ax.set_xlabel("2026 month (December to Dec 18)"); ax.set_ylabel("mean score")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.text(0, -0.62, "Russian is 4-12% of comments a month (~20-100 comments): its line is noisy.", fontsize=8, color="#555")
ax.set_ylim(-0.7, 0.4)
fig.tight_layout(); fig.savefig(sys.argv[2])
