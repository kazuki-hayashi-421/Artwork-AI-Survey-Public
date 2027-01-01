"""Render the LaTeX wrapper for the source-linked ArtHopQA vector chart."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
source = r"""\begin{figure}[t]
\centering
\includegraphics[width=\surveyplotwidth]{figures/gold_conditions.pdf}
\caption{ArtHopQA reports normalized exact match for Qwen2.5-VL-72B under two input conditions \citep{ref08}. The conditions provide different evidence.}
\label{fig:gold}
\end{figure}
"""
(ROOT / "manuscript/sections/gold_figure.tex").write_text(source, encoding="utf-8")
