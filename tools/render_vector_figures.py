"""Draw original vector figures. Requires reportlab. No external image assets."""
import csv
import math
from pathlib import Path
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "manuscript/figures"
OUT.mkdir(exist_ok=True)
INK = HexColor("#20344A")
MUTED = HexColor("#43576B")
TEAL = HexColor("#087E80")
BLUE = HexColor("#3866A1")
OCHRE = HexColor("#9B5C16")
LINE = HexColor("#BCC9D4")
PALE = HexColor("#EDF3F7")
WHITE = HexColor("#FFFFFF")


def text(c, x, y, value, size=9, bold=False, color=INK):
    c.setFillColor(color)
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.drawString(x, y, value)


def arrow(c, x1, y1, x2, y2, color=MUTED, dashed=False):
    c.setStrokeColor(color)
    c.setFillColor(color)
    c.setLineWidth(1.1)
    c.setDash(3, 2) if dashed else c.setDash()
    c.line(x1, y1, x2, y2)
    c.setDash()
    angle = math.atan2(y2-y1, x2-x1)
    back = 4.5
    points = [(x2, y2)] + [(x2-back*math.cos(angle)+sgn*2.1*math.sin(angle),
                           y2-back*math.sin(angle)-sgn*2.1*math.cos(angle)) for sgn in (-1, 1)]
    p = c.beginPath()
    p.moveTo(*points[0])
    for pt in points[1:]:
        p.lineTo(*pt)
    p.close()
    c.drawPath(p, stroke=0, fill=1)


def overview():
    c = canvas.Canvas(str(OUT / "survey_overview.pdf"), pagesize=(472, 132), invariant=1)
    c.setTitle("Survey overview")
    for x, color, heading, lines in [
        (12, BLUE, "Source material", ["Images and regions", "Catalogue records", "Documentary passages"]),
        (166, TEAL, "System operation", ["Identify and retrieve", "Describe and relate", "Explain with evidence"]),
        (320, OCHRE, "Human activity", ["Observe and compare", "Ask and interpret", "Review and correct"]),
    ]:
        c.setFillColor(PALE)
        c.setStrokeColor(LINE)
        c.roundRect(x, 44, 140, 78, 7, stroke=1, fill=1)
        c.setFillColor(color)
        c.roundRect(x, 100, 140, 22, 7, stroke=0, fill=1)
        c.rect(x, 100, 140, 10, stroke=0, fill=1)
        text(c, x+9, 107, heading, 10, True, WHITE)
        for i, line in enumerate(lines):
            text(c, x+9, 88-i*15, line, 9)
    arrow(c, 153, 82, 165, 82)
    arrow(c, 307, 82, 319, 82)
    c.setStrokeColor(MUTED)
    c.setLineWidth(.9)
    c.setDash(3, 2)
    c.line(390, 43, 390, 19)
    c.line(390, 19, 82, 19)
    c.setDash()
    arrow(c, 82, 19, 82, 42, dashed=True)
    c.setFillColor(WHITE)
    c.rect(175, 12, 122, 14, stroke=0, fill=1)
    text(c, 181, 17, "Review and correction", 8, False, MUTED)
    c.showPage()
    c.save()


def gold():
    with (ROOT / "data/figure_measurements.csv").open(encoding="utf-8", newline="") as f:
        rows = sorted((r for r in csv.DictReader(f) if r["figure"] == "gold"), key=lambda r: int(r["series"]))
    c = canvas.Canvas(str(OUT / "gold_conditions.pdf"), pagesize=(224, 111), invariant=1)
    c.setTitle("ArtHopQA reported conditions")
    for i, r in enumerate(rows):
        y = 88-i*43
        text(c, 10, y, r["label"], 9, True)
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(INK)
        c.drawRightString(212, y, r["value"]+"%")
        c.setFillColor(PALE)
        c.roundRect(10, y-16, 202, 9, 3, stroke=0, fill=1)
        c.setFillColor(BLUE if i == 0 else TEAL)
        c.roundRect(10, y-16, 202*float(r["value"])/100, 9, 3, stroke=0, fill=1)
    for x, label in [(10, "0"), (111, "50"), (212, "100")]:
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 7)
        c.drawCentredString(x, 11, label)
    text(c, 66, 1, "Normalized exact match (%)", 7, False, MUTED)
    c.showPage()
    c.save()


def signals():
    with (ROOT / "data/abstract_signal_counts.csv").open(encoding="utf-8", newline="") as f:
        data = {r["signal"]: r for r in csv.DictReader(f) if r["section"] == "all"}
    entries = [("evaluation", "Evaluation"), ("visitor interaction", "Interaction"),
               ("human study terms", "Human study"), ("learning and education", "Education"),
               ("longitudinal terms", "Longitudinal")]
    c = canvas.Canvas(str(OUT / "abstract_signals.pdf"), pagesize=(224, 155), invariant=1)
    c.setTitle("Keyword mentions in indexed abstracts")
    for i, (key, label) in enumerate(entries):
        n = int(data[key]["records_mentioning_signal"])
        denom = int(data[key]["records_with_indexed_abstract"])
        y = 140-i*27
        text(c, 10, y, label, 8.5, True)
        c.setFont("Helvetica", 8.5)
        c.setFillColor(INK)
        c.drawRightString(212, y, str(n))
        c.setFillColor(PALE)
        c.roundRect(10, y-11, 202, 5, 2, stroke=0, fill=1)
        if n:
            c.setFillColor(TEAL)
            c.roundRect(10, y-11, 202*n/denom, 5, min(2, 202*n/denom/2), stroke=0, fill=1)
    text(c, 10, 1, "Share of indexed abstracts", 7, False, MUTED)
    c.showPage()
    c.save()


if __name__ == "__main__":
    overview()
    gold()
    signals()
