"""Prepare review queues for title-search suggestions with indexed abstracts."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/'data'/n).open(encoding='utf-8') as f:return list(csv.DictReader(f))
rows=[r for r in read('evidence_atlas.csv') if r['abstract_available']=='True' and not r['lookup_status'].startswith('DOI lookup')]
rows.sort(key=lambda r:(r['routed_sections'].split(';')[0],r['candidate_group']))
for i,name in enumerate(('a','b','c')):
 subset=rows[i::3]
 out=[{k:r[k] for k in ('candidate_group','inherited_title','indexed_title','indexed_authors','indexed_year','doi_or_identifier','publisher_landing','openalex_id','lookup_status','routed_sections')} for r in subset]
 with (R/f'review/queues/suggested_{name}.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
print('Suggested abstract queues',len(rows))
