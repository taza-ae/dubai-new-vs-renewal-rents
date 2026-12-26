"""Draw the supplementary figure from the published analysis tables. Python 3.9+."""
import argparse
import csv
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--inputs", type=Path, default=HERE.parent, help="Folder of analysis tables")
parser.add_argument("--check", action="store_true", help="Compare the SVG without writing")
args = parser.parse_args()


def read(name):
    with (args.inputs / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def save(name, text):
    data = (text.rstrip() + "\n").encode("utf-8")
    if args.check:
        if (HERE / name).read_bytes() != data:
            raise ValueError(f"Difference in {name}")
        print("Verified", name)
    else:
        (HERE / name).write_bytes(data)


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


data = {(r["segment"], int(r["months"])): r for r in read("horizons.csv")}
assert len(data) == 10
height = 687
begin(height, "Lease indices", "Renewal growth led over all five intervals",
      "Renewal growth minus new lease growth, percentage points  /  All intervals end in November 2026")
for x, color, title in ((38, TEAL, "Units"), (223, ORANGE, "Villas")):
    line(x, 182, x+33, 182, color, 10)
    label(x+48, 189, title, 21, color, 700)
label(38, 241, "Starting month", 20, INK, 700)
def xpos(gap):
    return 302 + 93*gap
for tick in range(8):
    x = xpos(tick)
    label(x, 241, tick, 18, MUTED, anchor="middle")
    line(x, 253, x, 594)
for i, (m, month) in enumerate(((1, "October 2026"), (3, "August 2026"), (6, "May 2026"),
                                (10, "January 2026"), (12, "November 2025"))):
    y = 287 + 69*i
    label(38, y+7, month, 21)
    label(272, y+7, f"{m}m", 18, MUTED, anchor="end")
    for key, color, offset in (("units", TEAL, -12), ("villas", ORANGE, 12)):
        row = data[key, m]
        gap = -float(row["gap_pp"])
        assert row["end"] == "2026-11" and abs(float(row["renewal_pct"])-float(row["new_pct"])-gap)<0.00002
        assert gap > 0
        line(xpos(0), y+offset, xpos(gap), y+offset, color, 14)
        label(xpos(gap)+10, y+offset+7, f"{gap:.2f}", 20, color, 700)
finish("chart", height, "Taza  /  Dubai Data and Statistics Establishment   •   Cumulative changes in Ejari rent indices")
