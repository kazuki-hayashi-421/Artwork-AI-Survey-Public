"""Render the LaTeX wrapper for the indexed-abstract vector chart."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "data/abstract_signal_counts.csv").open(encoding="utf-8", newline="") as f:
    rows = [r for r in csv.DictReader(f) if r["section"] == "all"]
denominator = int(rows[0]["records_with_indexed_abstract"])
source = rf"""\begin{{figure}}[t]
\centering
\includegraphics[width=\surveyplotwidth]{{figures/abstract_signals.pdf}}
\caption{{Keyword mentions in {denominator} indexed abstracts. Bars show shares of the same denominator and allow multiple mentions per record. The interaction pattern also matches technical uses. Counts do not establish study design or findings.}}
\label{{fig:signals}}
\end{{figure}}
"""
(ROOT / "manuscript/sections/signal_figure.tex").write_text(source, encoding="utf-8")
