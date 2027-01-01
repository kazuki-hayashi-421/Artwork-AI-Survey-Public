"""Render a transparent descriptive table from provisional abstract-review codes."""
import csv
from collections import Counter
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/'data'/n).open(encoding='utf-8') as f:return list(csv.DictReader(f))
pairs=read('capability_goal_mentions.csv')
rows=read('coded_abstract_evidence.csv')
caps=list(dict.fromkeys(x['capability_mention'] for x in pairs))
goals=list(dict.fromkeys(x['purpose_mention'] for x in pairs))
values={(x['capability_mention'],x['purpose_mention']):int(x['records']) for x in pairs}
short=['Collection','Discovery','Interpretation','Learning','Access','Visit']
counts=Counter(x['decision'] for x in rows)
lines=[r'\subsection*{Patterns in the coded summaries}',
 f'The {len(rows)} provisional coded records include {counts["core"]} marked core, {counts["context"]} context, {counts["adjacent"]} adjacent, {counts["hold"]} hold and {counts["exclude"]} exclude. These are agent triage decisions at abstract level. They have not been independently calibrated. Table~\\ref{{tab:coded-pairs}} counts co-mentions of capabilities and purposes in the agents\' task and finding summaries. A record can contribute to multiple cells.',
 'The strongest displayed pairings include dialogue with visit experience and retrieval with discovery. Such pairings can help locate material for comparison. They depend on the wording of the summaries and the keyword rules, which can miss implicit purposes or count background discussion. The table includes tentative title matches and counts candidate groups rather than independent studies. A zero does not establish the absence of research. The interpretation of a particular system requires its source and evaluation design.',
 r'\begin{table*}[t]',r'\centering\small',r'\setlength{\tabcolsep}{4pt}',r'\begin{tabular}{lrrrrrr}',r'\toprule',
 'Capability & '+' & '.join(short)+r' \\',r'\midrule']
for cap in caps:
 lines.append(cap.capitalize()+' & '+' & '.join(str(values[cap,g]) for g in goals)+r' \\')
lines += [r'\bottomrule',r'\end{tabular}',
 r'\caption{Co-mentions in provisional abstract-review summaries. Visit abbreviates visit experience. Counts allow multiple labels and do not measure evaluated outcomes.}',
 r'\label{tab:coded-pairs}',r'\end{table*}']
(R/'manuscript/sections/coded_synthesis.tex').write_text('\n'.join(lines)+'\n')
