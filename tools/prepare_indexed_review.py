"""Prepare disjoint abstract-review queues. Abstract text stays in the temporary cache."""
import csv,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/'data'/n).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def write(p,rows):
 with (R/p).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def doi(s):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',(s or '').strip(),flags=re.I).lower()
atlas=read('evidence_atlas.csv')
sources=read('manuscript_source_map.csv')
existing={doi(r['doi']):r['key'] for r in sources if r['doi']}
bundles={'foundations':[],'human':[],'vision_language':[],'knowledge_models':[],'interaction_practice':[],'situated_evaluation':[]}
keys=[];bib=[]
def clean(s):
 return (s or '').replace('{','').replace('}','').replace('\n',' ').replace('&',r'\&').replace('%',r'\%')
for r in atlas:
 if r['abstract_available']!='True' or not r['lookup_status'].startswith('DOI lookup'):continue
 sec=r['routed_sections'].split(';')[0]
 bucket='foundations' if sec=='01' else 'human' if sec=='02' else 'vision_language' if sec in ('03','04') else 'knowledge_models' if sec in ('05','06') else 'interaction_practice' if sec in ('07','08','09') else 'situated_evaluation'
 d=doi(r['doi_or_identifier']);k=existing.get(d,'atlas'+r['candidate_group'])
 row={'candidate_group':r['candidate_group'],'citation_key':k,'title':r['indexed_title'],'authors':r['indexed_authors'],'year':r['indexed_year'],
  'doi':d,'publisher_landing':r['publisher_landing'],'openalex_id':r['openalex_id'],'sections':r['routed_sections'],'abstract_cache_key':d}
 bundles[bucket].append(row)
 if k.startswith('atlas'):
  authors=' and '.join(clean(a) for a in r['indexed_authors'].split('; '))
  bib.append('@misc{'+k+',\n  title = {{'+clean(r['indexed_title'])+'}},\n  author = {'+authors+'},\n  year = {'+str(r['indexed_year'])+'},\n  doi = {'+d+'},\n  note = {Indexed bibliographic record; venue to be checked}\n}\n')
for name,rows in bundles.items():write('review/queues/indexed_'+name+'.csv',rows)
(R/'review/bib/indexed_candidates.bib').write_text('\n'.join(bib),encoding='utf-8')
print({k:len(v) for k,v in bundles.items()},'provisional bibliography entries',len(bib))
