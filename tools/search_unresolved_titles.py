"""Search OpenAlex for a bounded sample of unresolved identities.
Search results are suggestions, not identity confirmation. No paid API key is used.
"""
import csv,json,re,unicodedata,urllib.request,urllib.parse,urllib.error,time
from pathlib import Path
import tempfile
from difflib import SequenceMatcher
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor,as_completed
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/'data'/n).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def write(n,rows):
 with (R/'data'/n).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def norm(s):
 return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKD',s or '').casefold()))
groups=read('candidate_index.csv')
existing={r['candidate_group'] for r in read('expanded_abstract_map.csv') if r['openalex_id']}
checks={r['candidate_group']:r for r in read('crossref_metadata_checks.csv')}
pending=[r for r in groups if r['candidate_group'] not in existing]
pending.sort(key=lambda r:(0 if checks.get(r['candidate_group'],{}).get('title_match') in ('title conflict; review','similar title; review') else 1,0 if r['year'] and r['authors'] else 1,r['candidate_group']))
pending=pending[:75]
def fetch(g):
 query=urllib.parse.urlencode({'search':g['title'],'per-page':3,'select':'id,doi,title,publication_year,primary_location,authorships,abstract_inverted_index'})
 url='https://api.openalex.org/works?'+query
 status='ok'; matches=[]
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'ArtworkSurveyResearch/1.0'}),timeout=25) as f:data=json.load(f)
  matches=data.get('results',[])
 except Exception as e:status=str(e)
 if matches:
  best=max(matches,key=lambda x:SequenceMatcher(None,norm(g['title']),norm(x.get('title'))).ratio())
  sim=SequenceMatcher(None,norm(g['title']),norm(best.get('title'))).ratio()
  au='; '.join((a.get('author') or {}).get('display_name','') for a in best.get('authorships',[]))
  loc=best.get('primary_location') or {}
  inv=best.get('abstract_inverted_index') or {}
  pos={n:w for w,ns in inv.items() for n in ns}
  abstract=' '.join(pos[i] for i in sorted(pos))
 else:best={};sim=0;au='';loc={};abstract=''
 return ({'candidate_group':g['candidate_group'],'inherited_title':g['title'],'suggested_title':best.get('title',''),'openalex_id':best.get('id',''),'doi':best.get('doi',''),'authors':au,'year':best.get('publication_year',''),'publisher_landing':loc.get('landing_page_url',''),'title_similarity':round(sim,3),'abstract_available':bool(abstract),'decision':'requires author/version verification' if sim>=.95 else 'unresolved title','status':status}, {'candidate_group':g['candidate_group'],'request':url,'status':status,'date':datetime.now().astimezone().isoformat()}, best.get('id',''),abstract)
out=[];logs=[];private={}
with ThreadPoolExecutor(max_workers=3) as ex:
 for future in as_completed([ex.submit(fetch,g) for g in pending]):
  row,log,key,abstract=future.result();out.append(row);logs.append(log)
  if key and abstract:private[key]=abstract
out.sort(key=lambda r:r['candidate_group']);logs.sort(key=lambda r:r['candidate_group'])
write('openalex_title_search.csv',out);write('openalex_title_search_log.csv',logs)
(Path(tempfile.gettempdir()) / 'artwork_title_search_abstracts.json').write_text(json.dumps(private,ensure_ascii=False),encoding='utf-8')
print('searched',len(out),'title similarity >= .95',sum(r['title_similarity']>=.95 for r in out),'indexed abstracts among close titles',sum(r['title_similarity']>=.95 and r['abstract_available'] for r in out),'errors',sum(r['status']!='ok' for r in out))
