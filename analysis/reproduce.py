"""Rebuild and verify the supplementary data and figures. Python 3.9+."""
import argparse
import csv
import io
import math
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET


HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--data", type=Path, default=HERE.parent / "data.csv")
parser.add_argument("--check", action="store_true", help="Compare all files without writing")

args = parser.parse_args()
with args.data.open(encoding="utf-8-sig", newline="") as stream:
    base = list(csv.DictReader(stream))



def save(name, text):
    data = (text.rstrip() + "\n").encode("utf-8")
    if args.check:
        if (HERE / name).read_bytes() != data:
            raise ValueError(f"Difference in {name}")
        print("Verified", name)
    else:
        (HERE / name).write_bytes(data)


def table(name, rows):
    text = io.StringIO()
    writer = csv.DictWriter(text, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    save(name + ".csv", text.getvalue())


INK, MUTED, TEAL, ORANGE, RULE = "#132d38", "#49616c", "#00766a", "#b44a24", "#d5dfdf"
svg = []


def label(x, y, text, size=21, color=INK, weight=400, anchor="start"):
    svg.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" '
               f'font-weight="{weight}" fill="{color}">{escape(str(text))}</text>')


def line(x1, y1, x2, y2, color=RULE, width=1):
    svg.append(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" '
               f'stroke="{color}" stroke-width="{width}" fill="none"/>')


def dot(x, y, color=TEAL, radius=7):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')


def begin(height, section, title, subtitle):
    svg.clear()
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 {height}" '
                f'width="1060" height="{height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc>',
                '<rect width="100%" height="100%" fill="#fbfaf6"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    label(38, 45, "TAZA     /     DUBAI     +     " + section.upper(), 18, TEAL, 700)
    label(38, 98, title, 37, INK, 700)
    label(38, 138, subtitle, 21, MUTED)


def finish(name, height, credit):
    line(38, height - 66, 1022, height - 66)
    label(38, height - 26, credit, 17, MUTED)
    svg.append("</g></svg>")
    text = "\n".join(svg)
    ET.fromstring(text)
    save(name + ".svg", text)


def growth(now, then):
    return 100 * (now / then - 1)


def interval(a, b, c, d, tolerance):
    low = growth(a-tolerance, b+tolerance) - growth(c+tolerance, d-tolerance)
    high = growth(a+tolerance, b-tolerance) - growth(c-tolerance, d+tolerance)
    return round(low, 6), round(high, 6)


segments = ("units", "villas")
annual, periods, paths = [], [], []
for segment in segments:
    subset = [r for r in base if r["segment"] == segment]
    assert [r["month"] for r in subset] == [f"2026-{m:02}" for m in range(1, 12)]
    for r in subset:
        a, b, c, d = (float(r[f]) for f in ("new_now", "new_year_ago", "renewal_now", "renewal_year_ago"))
        x, y = growth(a, b), growth(c, d)
        assert [round(v, 3) for v in (x, y, x-y)] == [float(r[f]) for f in
            ("new_yoy_pct", "renewal_yoy_pct", "new_minus_renewal_pp")]
        lo, hi = interval(a, b, c, d, 0.005)
        wide_lo, wide_hi = interval(a, b, c, d, 0.01)
        assert lo <= x-y <= hi and lo * hi > 0
        annual.append(dict(segment=segment, month=r["month"], new_yoy_pct=round(x, 6),
                           renewal_yoy_pct=round(y, 6), gap_pp=round(x-y, 6),
                           low_half_tick_pp=lo, high_half_tick_pp=hi,
                           low_one_tick_pp=wide_lo, high_one_tick_pp=wide_hi))
    for months in (1, 3, 6, 10, 12):
        before = subset[-months-1] if months < 12 else subset[-1]
        field = "_now" if months < 12 else "_year_ago"
        start = before["month"] if months < 12 else "2025-11"
        x, y = (growth(float(subset[-1][s + "_now"]), float(before[s+field])) for s in ("new", "renewal"))
        assert x < y
        periods.append(dict(segment=segment, start=start, end="2026-11", months=months,
                            new_pct=round(x, 5), renewal_pct=round(y, 5), gap_pp=round(x-y, 5)))
    for kind in ("new", "renewal"):
        past = [float(r[kind+"_year_ago"]) for r in subset]
        now = [float(r[kind+"_now"]) for r in subset]
        peak = now.index(max(now))
        # Exact telescoping identity. Both legs use November 2025 as denominator.
        up = (now[peak]-past[-1])*100/past[-1]
        back = (now[-1]-now[peak])*100/past[-1]
        assert math.isclose(up+back, growth(now[-1], past[-1]), abs_tol=1e-10)
        assert math.isclose((1+growth(now[0], past[0])/100)*(now[-1]/now[0])/(past[-1]/past[0]),
                            now[-1]/past[-1], abs_tol=1e-12)
        paths.append(dict(segment=segment, series=kind, jan_nov_2025_pct=round(growth(past[-1], past[0]), 5),
                          jan_nov_2026_pct=round(growth(now[-1], now[0]), 5),
                          high_month=subset[peak]["month"], high_index=now[peak],
                          falling_steps_after_high=sum(x > y for x, y in zip(now[peak:], now[peak+1:])),
                          nov_vs_high_pct=round(growth(now[-1], now[peak]), 5),
                          to_high_pp=round(up, 5), after_high_pp=round(back, 5),
                          november_yoy_pct=round(up+back, 5)))
table("turns", annual)
table("horizons", periods)
table("paths", paths)
assert [r["month"] for r in annual if r["low_one_tick_pp"] <= 0 <= r["high_one_tick_pp"]] == ["2026-07", "2026-02"]

height = 680
begin(height, "Ejari indices", "When renewals took the lead",
      "Annual index change for each month of 2026, %  /  January through November")
for x, c, name in ((39, TEAL, "New leases"), (234, ORANGE, "Renewals")):
    line(x, 180, x+29, 180, c, 5)
    label(x+39, 187, name, 20, c, 700)
for i, segment in enumerate(segments):
    left = 87 + i * 510
    data = [r for r in annual if r["segment"] == segment]
    label(left, 239, segment.title(), 24, INK, 700)
    for tick in (0, 3, 6, 9):
        y = 537 - 29*tick
        line(left, y, left+365, y)
        label(left-15, y+7, tick, 19, MUTED, anchor="end")
    for j, month in ((0, "Jan"), (2, "Mar"), (4, "May"), (6, "Jul"), (8, "Sep"), (10, "Nov")):
        label(left+36.5*j, 578, month, 18, MUTED, anchor="middle")
    for field, color in (("new_yoy_pct", TEAL), ("renewal_yoy_pct", ORANGE)):
        pts = [(left+36.5*j, 537 - 29*r[field]) for j, r in enumerate(data)]
        for a, b in zip(pts, pts[1:]):
            line(*a, *b, color, 4)
        for x, y in pts:
            dot(x, y, color, 4)
        label(pts[-1][0]+10, pts[-1][1]+7, f'{data[-1][field]:.2f}', 19, color, 700)
finish("turns", height, "Taza  /  Dubai Data and Statistics Establishment   •   Residential Rent Price Index, table 250159075")

height = 565
begin(height, "Villas", "Seven monthly falls erased nearly all the gain",
      "New villa lease index, 2024 = 100  /  January to November 2026")
for tick in range(110, 114):
    y = 425 - 75*(tick-110)
    line(106, y, 954, y)
    label(85, y+7, tick, 18, MUTED, anchor="end")
y = 425 - 75*(110.45-110)
line(106, y, 954, y, ORANGE, 2)
label(111, y-12, "November 2025    110.45", 20, ORANGE, 700)
subset = [r for r in base if r["segment"] == "villas"]
pts = [(106 + j*84.8, 425 - 75*(float(r["new_now"])-110)) for j, r in enumerate(subset)]
for a, b in zip(pts, pts[1:]):
    line(*a, *b, TEAL, 4)
for j, month in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov".split()):
    x, y = pts[j]
    dot(x, y, TEAL, 6)
    label(x, 462, month, 18, MUTED, anchor="middle")
    if j in (0, 3, 10):
        label(x+22 if j == 0 else x, y-19, subset[j]["new_now"], 20, TEAL, 700, "middle")
finish("villas", height, "Taza  /  Dubai Data and Statistics Establishment   •   Published index levels   •   Vertical scale begins at 110.")
