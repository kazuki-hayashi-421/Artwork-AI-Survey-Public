"""Render study-level reading cards for coded records, preserving access limits."""
import csv,urllib.parse
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/'data'/n).open(encoding='utf-8') as f:return list(csv.DictReader(f))
atlas={r['candidate_group']:r for r in read('evidence_atlas.csv')}
codes={r['candidate_group']:r for r in read('coded_abstract_evidence.csv')}
names=['Artwork and Digital Technologies','Human Needs and Artwork Appreciation','Visual Understanding','Language and Knowledge','Multimodal Understanding','Grounded Language Models','Human–Artwork Interaction','Conversational AI','Curatorial Practice','Situated and Physical AI','Deployment and Evaluation','Research Gaps']
out=R/'docs/coded-reading-lists';out.mkdir(parents=True,exist_ok=True)
def link(s):return urllib.parse.quote(s,safe=':/?&=._-#%')
for i,name in enumerate(names,1):
 sec=f'{i:02d}';rows=[r for r in atlas.values() if sec in r['routed_sections'].split(';')]
 lines=[f'# {sec} {name}','','Routing is provisional. Groups can appear in several lists. A paper link is shown only when a source link is available. Search links are labeled as searches. Abstract codes are provisional and do not establish full-text review.','']
 for r in sorted(rows,key=lambda r:r['inherited_title'].casefold()):
  k=r['candidate_group'];c=codes.get(k,{})
  title=r['indexed_title'] if c else r['inherited_title']
  url=r['publisher_landing'] or ('https://doi.org/'+r['doi_or_identifier'] if r['doi_or_identifier'].startswith('10.') else '') or r['inherited_url']
  source=f'[Source]({link(url)})' if url.startswith(('https://','http://')) else f'[Title search](https://search.crossref.org/?q={urllib.parse.quote(title)})'
  lines += [f'## {title}',f'**{k}** · {source} · {r["lookup_status"]} · {r["indexed_year"] or r["inherited_year"] or "year unresolved"}','']
  if c:
   for label,field in [('Triage','decision'),('Task','task'),('Input and output','input_output'),('Evaluation','evaluation'),('Reported finding','reported_finding'),('Limit','limitation'),('Access','access')]:
    lines.append(f'- **{label}** {c.get(field) or "Not recorded"}')
  else:lines.append('- **Review** No semantic abstract code in this pass. See the evidence atlas for lookup status and source links.')
  lines.append('')
 (out/(sec+'.md')).write_text('\n'.join(line.rstrip() for line in lines).rstrip()+'\n',encoding='utf-8')
print('Rendered',len(names),'reading lists')
