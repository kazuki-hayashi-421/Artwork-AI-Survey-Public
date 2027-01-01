"""Suggest identifiers for unresolved records; suggestions require manual adjudication."""
import csv,json,re,time,urllib.request,urllib.parse,urllib.error
from concurrent.futures import ThreadPoolExecutor,as_completed
from difflib import SequenceMatcher
from pathlib import Path
from check_crossref import norm
ROOT=Path(__file__).resolve().parents[1]
def get(url):
 for attempt in range(3):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'ArtworkSurveyResearch/1.0','Accept':'application/json'}),timeout=18) as f:return json.load(f)
  except urllib.error.HTTPError as e:
   if e.code==404:return {}
   if e.code not in (429,500,502,503,504):return {}
  except (OSError,ValueError):pass
  time.sleep(2**attempt)
 return {}
def lookup(r):
 d=r['doi'].strip().removeprefix('https://doi.org/')
 candidates=[]; routes=[]
 if d.startswith('10.'):
  url='https://api.datacite.org/dois/'+urllib.parse.quote(d,safe='')
  routes.append(url);a=get(url).get('data',{}).get('attributes',{})
  if a:candidates.append((a.get('titles',[{}])[0].get('title',''),a.get('doi',''),str(a.get('publicationYear','')),'DataCite'))
 if not candidates:
  url='https://api.crossref.org/works?'+urllib.parse.urlencode({'query.bibliographic':r['title'],'rows':3})
  routes.append(url)
  for m in get(url).get('message',{}).get('items',[]):
   candidates.append(((m.get('title') or [''])[0],m.get('DOI',''),str((m.get('issued',{}).get('date-parts',[['']])[0] or [''])[0]),'Crossref title search'))
 ranked=sorted(candidates,key=lambda c:SequenceMatcher(None,norm(r['title']),norm(c[0])).ratio(),reverse=True)
 if ranked:
  t,d,y,route=ranked[0]; score=SequenceMatcher(None,norm(r['title']),norm(t)).ratio()
 else:t=d=y=route='';score=0
 return dict(candidate_group=r['candidate_group'],original_title=r['title'],suggested_title=t,
  suggested_doi=d,suggested_year=y,route=route,similarity=round(score,3),
  decision='unadjudicated suggestion',requests=' ; '.join(routes),checked='2027-01-01 JST')
if __name__=='__main__':
 with (ROOT/'data/crossref_metadata_checks.csv').open(encoding='utf-8',newline='') as f:checks={r['candidate_group']:r for r in csv.DictReader(f)}
 with (ROOT/'data/candidate_index.csv').open(encoding='utf-8',newline='') as f:rows=[r for r in csv.DictReader(f) if checks[r['candidate_group']]['title_match']=='unresolved']
 out=[]
 with ThreadPoolExecutor(max_workers=4) as pool:
  for i,f in enumerate(as_completed([pool.submit(lookup,r) for r in rows]),1):
   out.append(f.result())
   if i%50==0:print(i,'of',len(rows),flush=True)
 out.sort(key=lambda r:r['candidate_group'])
 with (ROOT/'data/identifier_suggestions.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
 print('Wrote',len(out),'unadjudicated suggestions')
