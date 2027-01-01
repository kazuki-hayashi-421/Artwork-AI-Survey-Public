"""Create six disjoint review assignments from the targeted abstract queue."""
import csv,re,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
q=read(ROOT/'data/abstract_review_queue.csv')
checks={r['candidate_group']:r for r in read(ROOT/'data/crossref_metadata_checks.csv')}
bundles=collections.defaultdict(list)
for r in q:
 t=r['title'].lower();old=r['bundle']
 if old!='foundations':n=old
 elif re.search(r'looking|experience|view|perception|visitor|children|appreciation|learning|art museums|discourse|engaging',t):n='human'
 elif re.search(r'brushstroke|recognition|authentication|visual',t):n='vision'
 elif re.search(r'linguistic|descriptions|retrieval|explainable|llm',t):n='knowledge'
 elif re.search(r'augmented reality|agent|system|application|museum and archival|wayang',t):n='practice'
 else:n='foundations'
 bundles[n].append(r)
for r in list(bundles['human']):
 if len(bundles['human'])<=15:break
 if r['bundle']=='foundations' and not re.search(r'dialogue|chatbot|interaction',r['title'],re.I):
  bundles['human'].remove(r);bundles['foundations'].append(r)
bundles['human']+=bundles.pop('interaction',[])
bundles['knowledge']+=bundles.pop('multimodal',[])
practice=sorted(bundles.pop('practice'),key=lambda r:r['candidate_group'])
bundles['practice_a']=practice[::2];bundles['practice_b']=practice[1::2]
outdir=ROOT/'review/queues';outdir.mkdir(parents=True,exist_ok=True)
for n,rows in bundles.items():
 with (outdir/(n+'.csv')).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
bib=[]
for r in q:
 c=checks[r['candidate_group']]
 def esc(s):return s.replace('&',r'\&').replace('%',r'\%').replace('#',r'\#')
 authors=' and '.join(esc(a.strip()) for a in c['crossref_authors'].split(';') if a.strip())
 bib.append('@misc{cand'+r['candidate_group']+',\n  title = {{'+esc(c['crossref_title'])+'}},\n  author = {'+authors+'},\n  year = {'+c['crossref_year']+'},\n  howpublished = {'+esc(c['crossref_venue'])+'},\n  doi = {'+r['doi']+'}\n}')
(ROOT/'review/bib/queue_candidates.bib').write_text('\n\n'.join(bib)+'\n',encoding='utf-8')
print({k:len(v) for k,v in bundles.items()})
