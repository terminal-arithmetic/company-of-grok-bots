#!/usr/bin/env python3
"""fred_macro_chart.py - fetch a public FRED series as CSV and draw a clean chart.

Default series: T5YIE, the 5-year breakeven inflation rate (nominal 5-year
Treasury yield minus 5-year TIPS yield), published by the Federal Reserve
Bank of St. Louis. No API key is needed.

Examples:
    python fred_macro_chart.py
    python fred_macro_chart.py --series T10YIE --start 2024-01-01 --out t10yie.png
    python fred_macro_chart.py --csv data/t5yie_snapshot.csv   # offline snapshot

If FRED cannot be reached (some networks block it), the script falls back to
the bundled snapshot in examples/data/ and says so on the chart.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import sys
import urllib.error
import urllib.request
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

FRED_CSV = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
HERE = Path(__file__).resolve().parent
SNAPSHOT = HERE / "data" / "t5yie_snapshot.csv"

TITLES = {
    "T5YIE": "5-Year Breakeven Inflation Rate",
    "T10YIE": "10-Year Breakeven Inflation Rate",
    "T5YIFR": "5-Year, 5-Year Forward Inflation Expectation Rate",
}


def fetch_fred(series: str, timeout: float = 20.0) -> str:
    url = FRED_CSV.format(series=series)
    req = urllib.request.Request(url, headers={"User-Agent": "fred_macro_chart/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


def parse_csv(text: str, start: dt.date | None) -> list[tuple[dt.date, float]]:
    rows: list[tuple[dt.date, float]] = []
    reader = csv.reader(io.StringIO(text))
    next(reader, None)  # header: date,<series>
    for row in reader:
        if len(row) < 2 or row[1].strip() in ("", "."):
            continue  # FRED marks missing observations with "."
        try:
            day = dt.date.fromisoformat(row[0].strip())
            value = float(row[1])
        except ValueError:
            continue
        if start and day < start:
            continue
        rows.append((day, value))
    return rows


def draw(rows: list[tuple[dt.date, float]], series: str, source_note: str, out: Path) -> None:
    dates = [r[0] for r in rows]
    values = [r[1] for r in rows]
    last_day, last_val = rows[-1]
    low_i = min(range(len(values)), key=values.__getitem__)
    high_i = max(range(len(values)), key=values.__getitem__)

    bg, fg, gold, cyan = "#0b1a2b", "#e8edf2", "#e6b325", "#2ec4d6"
    fig, ax = plt.subplots(figsize=(12, 6.75), dpi=150)
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)
    ax.plot(dates, values, color=gold, linewidth=1.8)
    ax.scatter([last_day], [last_val], color=cyan, zorder=3)
    ax.annotate(
        f"{last_day:%b %d, %Y}: {last_val:.2f}%",
        (last_day, last_val),
        xytext=(-12, 18),
        textcoords="offset points",
        ha="right",
        color=cyan,
        fontsize=11,
        fontweight="bold",
    )
    title = TITLES.get(series, series)
    fig.suptitle(f"{title}: {last_val:.2f}% on {last_day:%b %d, %Y}", x=0.06, ha="left",
                 color=gold, fontsize=16, fontweight="bold")
    ax.set_title(
        f"{series}, percent, {dates[0]:%b %Y} - {dates[-1]:%b %Y}. "
        f"Range {values[low_i]:.2f}% ({dates[low_i]:%b %d, %Y}) to "
        f"{values[high_i]:.2f}% ({dates[high_i]:%b %d, %Y}).",
        loc="left", color=fg, fontsize=10,
    )
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b '%y"))
    ax.tick_params(colors=fg)
    for spine in ax.spines.values():
        spine.set_color("#34506b")
    ax.grid(color="#1d3348", linewidth=0.6)
    ax.set_ylabel("Percent", color=fg)
    fig.text(0.06, 0.02, source_note, color=fg, fontsize=8)
    fig.tight_layout(rect=(0, 0.04, 1, 0.95))
    fig.savefig(out, facecolor=bg)
    plt.close(fig)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--series", default="T5YIE", help="FRED series id (default: T5YIE)")
    ap.add_argument("--start", default=None, help="first date to plot, YYYY-MM-DD")
    ap.add_argument("--csv", default=None, help="read a local CSV instead of fetching FRED")
    ap.add_argument("--out", default=None, help="output PNG (default: <series>_chart.png)")
    args = ap.parse_args()

    series = args.series.upper()
    start = dt.date.fromisoformat(args.start) if args.start else None
    out = Path(args.out or f"{series.lower()}_chart.png")

    if args.csv:
        text = Path(args.csv).read_text(encoding="utf-8")
        note = f"Source: local file {Path(args.csv).name} (FRED series {series})."
    else:
        try:
            text = fetch_fred(series)
            note = f"Source: FRED series {series}, Federal Reserve Bank of St. Louis. Pulled {dt.date.today():%b %d, %Y}."
        except (urllib.error.URLError, TimeoutError, OSError) as err:
            if series != "T5YIE" or not SNAPSHOT.exists():
                print(f"Could not fetch {series} from FRED: {err}", file=sys.stderr)
                return 1
            print(f"FRED unreachable ({err}); using bundled snapshot {SNAPSHOT.name}.", file=sys.stderr)
            text = SNAPSHOT.read_text(encoding="utf-8")
            note = f"Source: bundled snapshot of FRED series {series} ({SNAPSHOT.name}); live fetch unavailable."

    rows = parse_csv(text, start)
    if not rows:
        print("No observations to plot.", file=sys.stderr)
        return 1
    draw(rows, series, note, out)
    print(f"{series}: {len(rows)} observations, latest {rows[-1][1]:.2f}% on {rows[-1][0]}. Wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
