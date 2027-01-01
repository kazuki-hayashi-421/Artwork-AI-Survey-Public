"""Check suggested identifiers without overwriting inherited records."""
import csv,urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from check_crossref import fetch,norm
from resolve_unmatched import get
ROOT=Path(__file__).resolve().parents[1]
def read(n):
 with (ROOT/'data'/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
idx={r['candidate_group']:r for r in read('candidate_index.csv')}
checks=read('crossref_metadata_checks.csv')
sug=read('identifier_suggestions.csv')
jobs=[(r['candidate_group'],r['suggested_doi'],'suggested DOI') for r in sug
      if r['similarity']=='1.0' and r['suggested_doi'].startswith('10.')]
def check(job):
 gid,d,route=job; m=fetch(d)
 if m.get('status')!='retrieved':
  a=get('https://api.datacite.org/dois/'+urllib.parse.quote(d,safe='')).get('data',{}).get('attributes',{})
  if a:m=dict(status='DataCite retrieved',title=(a.get('titles') or [{}])[0].get('title',''),
   authors='; '.join(x.get('name','') for x in a.get('creators',[])),year=str(a.get('publicationYear','')),
   venue='',url='https://doi.org/'+d)
 return dict(candidate_group=gid,identifier=d,route=route,status=m.get('status',''),
   title=m.get('title',''),authors=m.get('authors',''),year=m.get('year',''),
   venue=m.get('venue',''),url=m.get('url',''),title_exact=str(norm(idx[gid]['title'])==norm(m.get('title',''))),
   decision='requires identity and content review')
with ThreadPoolExecutor(max_workers=4) as pool:out=list(pool.map(check,jobs))
with (ROOT/'data/suggested_identifier_checks.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
print(len(out),'suggestions checked')
