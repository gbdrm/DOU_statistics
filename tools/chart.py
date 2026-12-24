"""Draw the charts from the logged data. Run: python tools/chart.py [out_dir] [en|uk]
Writes dou-2026-positivity.png; with `uk` also writes dou-language-by-year.png (2020-2025 is partial)."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from check_stats import ci, parse, pool, stats

ROOT = Path(__file__).resolve().parent.parent
out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
uk = "uk" in sys.argv[2:]
UA, RU, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e4e4e4"
NAMES = ("Українською", "Російською") if uk else ("Ukrainian", "Russian")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
                     "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED})


def base(title, sub):
    fig, ax = plt.subplots(figsize=(8, 4.6), dpi=200)
    fig.subplots_adjust(left=.09, right=.84, top=.82, bottom=.1)
    fig.text(.02, .94, title, fontsize=13, weight="bold")
    fig.text(.02, .885, sub, fontsize=9, color=MUTED)
    ax.grid(axis="y", color=GRID, lw=.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0)
    return fig, ax


def series(ax, x, vals, bands, color, name, fmt, hollow=0):
    ax.fill_between(x, [b[0] for b in bands], [b[1] for b in bands], color=color, alpha=.12, lw=0)
    ax.plot(x, vals, color=color, lw=2, solid_capstyle="round")
    for i, (a, v) in enumerate(zip(x, vals)):
        ax.plot(a, v, "o", ms=8, mfc="white" if i < hollow else color, mec=color if i < hollow else "white", mew=2)
    ax.annotate(f"{name}\n{fmt(vals[-1])}", (x[-1], vals[-1]), xytext=(12, 0), textcoords="offset points",
                va="center", annotation_clip=False)


monthly = parse("batch-log-2026-monthly.md", "Pages ")
rows = list(csv.DictReader(open(ROOT / "data/dou-2026-monthly.csv", encoding="utf-8")))
x = list(range(len(rows)))
fig, ax = base("Середній тон коментарів на форумі DOU, 2026" if uk else "Average tone of DOU forum comments, 2026",
               "+1 позитивний, 0 нейтральний, −1 негативний; смуга — 95% інтервал вибірки; грудень до 18-го" if uk else
               "+1 positive, 0 neutral, -1 negative; band = 95% sampling interval; December to Dec 18")
for col, key, color, name in (("ukrainian_avg_positivity", "ua_avg", UA, NAMES[0]),
                              ("russian_avg_positivity", "ru_avg", RU, NAMES[1])):
    series(ax, x, [float(r[col]) for r in rows], [ci(monthly, {r["month"]}, key) for r in rows], color, name,
           lambda v: f"{v:+.2f}")
ax.axhline(0, color=MUTED, lw=1)
ax.set_xticks(x, [r["month"][5:] for r in rows])
ax.set_ylim(-.8, .6)
fig.savefig(out / "dou-2026-positivity.png")

if uk:
    yearly = parse("batch-log-2020-2025-yearly.md", "Batch ")
    src = [(yearly, {str(y)}) for y in range(2020, 2026)] + [(monthly, None)]
    x = list(range(2020, 2027))
    fig, ax = base("Мова коментарів на форумі DOU, 2020–2026",
                   "% коментарів у вибірці; смуга — 95% інтервал; порожні точки — роки з великими прогалинами в даних")
    for key, color, name in (("ua_share", UA, NAMES[0]), ("ru_share", RU, NAMES[1])):
        series(ax, x, [stats(pool(b, k))[key] for b, k in src], [ci(b, k, key) for b, k in src], color, name,
               lambda v: f"{v:.0f}%", hollow=3)
    ax.set_ylim(0, 100)
    ax.set_yticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100%"])
    fig.savefig(out / "dou-language-by-year.png")
