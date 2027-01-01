"""Render a small, explicitly illustrative subset of the evidence matrix."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
rows={r['citation_key']:r for r in csv.DictReader((R/'data/representative_evidence_matrix.csv').open(encoding='utf-8'))}
keys=['lecoutre2017style','ref06','ref08','ref09','castellotti2023','rector2017eyesfree','schaffer2024','liu2026artiq']
out=[r'\begin{table*}[t]',r'\centering\small',r'\setlength{\tabcolsep}{3pt}',
 r'\begin{tabular}{P{.22\textwidth}P{.20\textwidth}P{.25\textwidth}P{.23\textwidth}}',
 r'\toprule',r'Operation and source & Purpose & Evidence connection & Evaluation unit \\',r'\midrule']
for k in keys:
 r=rows[k];out.append(r['capability_or_activity']+' '+r'\citep{'+k+'} & '+r['human_purpose']+' & '+r['evidence_connection']+' & '+r['evaluation_unit']+r' \\')
out += [r'\bottomrule',r'\end{tabular}',r'\caption{Illustrative coding of eight cited studies. Purpose describes a possible use of the operation or the activity studied. Evaluation records the unit observed in each study. The rows do not share an outcome measure.}',r'\label{tab:empirical-matrix}',r'\end{table*}']
(R/'manuscript/sections/representative_matrix.tex').write_text('\n'.join(out)+'\n')
