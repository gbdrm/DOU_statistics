"""Recompute every published number from the batch logs. Run: python tools/check_stats.py
Intervals are 95% bootstraps over page batches (topics are not logged one by one), so they cover sampling
noise only, not labelling errors."""
import csv
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
sys.stdout.reconfigure(encoding="utf-8")
SEG = re.compile(r"(20\d\d(?:-\d\d)?) t(\d+)(?:\(\d+w\))?(?: z\d+)? ([nc])(\d+)(.*)")
TRI = re.compile(r"\b(UA|RU|O)(\d+)/(\d+)/(\d+)")


def parse(name, prefix):
    batches = []
    for line in (DATA / name).read_text(encoding="utf-8").splitlines():
        if not line.startswith(prefix) or ":" not in line:
            continue
        head, body = line.split(": ", 1)
        rows = {}
        for part in body.split(";"):
            m = SEG.match(part.strip())
            if not m:
                continue
            tri = {k: [int(a), int(b), int(c)] for k, a, b, c in TRI.findall(m[5])}
            other = re.search(r"\bo(\d+)", m[5])
            o = int(other[1]) if other else sum(tri.get("O", []))
            rows[m[1]] = dict(t=int(m[2]), n=int(m[4]), UA=tri.get("UA", [0] * 3), RU=tri.get("RU", [0] * 3), o=o)
            total = sum(rows[m[1]]["UA"]) + sum(rows[m[1]]["RU"]) + o
            if total != int(m[4]):
                print(f"  mismatch {head[:40]} {m[1]}: stated {m[4]}, parts {total}")
        batches.append(rows)
    return batches


def pool(batches, keys=None):
    r = dict(t=0, UA=[0] * 3, RU=[0] * 3, o=0)
    for b in batches:
        for k, v in b.items():
            if keys is None or k in keys:
                r["t"] += v["t"]
                r["o"] += v["o"]
                for lang in ("UA", "RU"):
                    r[lang] = [x + y for x, y in zip(r[lang], v[lang])]
    return r


def stats(r):
    ua, ru = sum(r["UA"]), sum(r["RU"])
    n = ua + ru + r["o"]
    avg = lambda c: (c[0] - c[2]) / sum(c) if sum(c) else float("nan")
    return dict(n=n, ua=ua, ru=ru, ua_share=100 * ua / n if n else 0, ru_share=100 * ru / n if n else 0,
                ua_avg=avg(r["UA"]), ru_avg=avg(r["RU"]), gap=avg(r["UA"]) - avg(r["RU"]))


def ci(batches, keys, field, f=None, reps=4000):
    rng = random.Random(1)
    use = [b for b in batches if keys is None or any(k in b for k in keys)]
    out = []
    for _ in range(reps):
        s = [rng.choice(use) for _ in use]
        v = f(s) if f else stats(pool(s, keys))[field]
        if v == v:
            out.append(v)
    out.sort()
    return out[int(.025 * len(out))], out[int(.975 * len(out))]


def show(label, batches, keys):
    r = pool(batches, keys)
    s = stats(r)
    a, b = ci(batches, keys, "ua_avg"), ci(batches, keys, "ru_avg")
    print(f"{label}: topics {r['t']}, n {s['n']}, UA {s['ua']} ({s['ua_share']:.1f}%) {r['UA']} {s['ua_avg']:+.3f} "
          f"[{a[0]:+.2f},{a[1]:+.2f}], RU {s['ru']} ({s['ru_share']:.1f}%) {r['RU']} {s['ru_avg']:+.3f} "
          f"[{b[0]:+.2f},{b[1]:+.2f}]")
    return s


if __name__ == "__main__":
    m = parse("batch-log-2026-monthly.md", "Pages ")
    print(f"2026: {len(m)} batches")
    table = {r["month"]: r for r in csv.DictReader(open(DATA / "dou-2026-monthly.csv", encoding="utf-8"))}
    bad = 0
    for k in sorted(table):
        s, t = show(k, m, {k}), table[k]
        ok = (int(t["comments_sampled"]) == s["n"] and int(t["topics"]) == pool(m, {k})["t"]
              and abs(float(t["ukrainian_avg_positivity"]) - s["ua_avg"]) < .0051
              and abs(float(t["russian_avg_positivity"]) - s["ru_avg"]) < .0051
              and abs(float(t["ukrainian_share_pct"]) - s["ua_share"]) < .51
              and abs(float(t["russian_share_pct"]) - s["ru_share"]) < .51)
        if not ok:
            bad += 1
            print("   ^ differs from the CSV:", dict(t))
    show("YEAR 2026", m, None)
    print("UA-RU gap", ci(m, None, "gap"))
    h1, h2 = {f"2026-{i:02d}" for i in range(1, 10)}, {"2026-10", "2026-11", "2026-12"}
    show("Jan-Sep", m, h1)
    show("Oct-Dec", m, h2)
    print("Oct-Dec minus Jan-Sep, UA avg",
          ci(m, None, "", lambda s: stats(pool(s, h2))["ua_avg"] - stats(pool(s, h1))["ua_avg"]))
    print("Sep-Oct minus the other months, RU share",
          ci(m, None, "", lambda s: stats(pool(s, {"2026-09", "2026-10"}))["ru_share"]
             - stats(pool(s, set(table) - {"2026-09", "2026-10"}))["ru_share"]))
    y = parse("batch-log-2020-2025-yearly.md", "Batch ")
    print(f"\n2020-2025: {len(y)} batch lines")
    for k in range(2020, 2026):
        show(str(k), y, {str(k)})
    print("\nCSV rows that differ:", bad)
