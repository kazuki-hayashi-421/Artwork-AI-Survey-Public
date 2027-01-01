"""Look for unresolved titles using batched OpenAlex title filters.
Results are suggestions and require author, version and publisher checks.
"""
import csv,json,re,time,unicodedata,urllib.request,urllib.parse
from pathlib import Path
import tempfile
from difflib import SequenceMatcher
from datetime import datetime
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/'data'/n).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def write(n,rows):
 with (R/'data'/n).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def norm(s):
 return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKD',s or '').casefold()))
groups=read('candidate_index.csv')
covered={x['candidate_group'] for x in read('expanded_abstract_map.csv') if x['openalex_id']}
covered.update(x['candidate_group'] for x in read('openalex_title_search.csv') if float(x['title_similarity'] or 0)>=.95)
pending=[g for g in groups if g['candidate_group'] not in covered]
out=[];logs=[];private={}
for start in range(0,len(pending),10):
 batch=pending[start:start+10]
 terms=[' '.join(re.findall(r'\w+',g['title']))[:230] for g in batch]
 filter='title.search:'+'|'.join(terms)
 works=[];page=1
 while True:
  q=urllib.parse.urlencode({'filter':filter,'per-page':100,'page':page,'select':'id,doi,title,publication_year,primary_location,authorships,abstract_inverted_index'})
  url='https://api.openalex.org/works?'+q;status='ok';count=0;result=[]
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'ArtworkSurveyResearch/1.0'})
   with urllib.request.urlopen(req,timeout=35) as f:r=json.load(f)
   result=r.get('results',[]);count=r.get('meta',{}).get('count',0);works.extend(result)
  except Exception as e:status=str(e)
  logs.append({'batch':start//10+1,'page':page,'request':url,'status':status,'returned':len(result),'reported_count':count,'date':datetime.now().astimezone().isoformat()})
  if status!='ok' or page*100>=count or page>=10:break
  page+=1;time.sleep(.2)
 for g in batch:
  best=max(works,key=lambda w:SequenceMatcher(None,norm(g['title']),norm(w.get('title'))).ratio(),default={})
  sim=SequenceMatcher(None,norm(g['title']),norm(best.get('title'))).ratio() if best else 0
  loc=best.get('primary_location') or {}
  inv=best.get('abstract_inverted_index') or {}
  pos={n:w for w,ns in inv.items() for n in ns}
  abstract=' '.join(pos[i] for i in sorted(pos))
  work=best.get('id','')
  if work and abstract and sim>=.95:private[work]=abstract
  out.append({'candidate_group':g['candidate_group'],'inherited_title':g['title'],'suggested_title':best.get('title',''),
   'openalex_id':work,'doi':best.get('doi',''),'authors':'; '.join((a.get('author') or {}).get('display_name','') for a in best.get('authorships',[])),
   'year':best.get('publication_year',''),'publisher_landing':loc.get('landing_page_url',''),'title_similarity':round(sim,3),
   'abstract_available':bool(abstract),'request_status':status,'decision':'requires author/version review' if sim>=.95 else 'unresolved title'})
 time.sleep(.2)
write('batch_title_suggestions.csv',out);write('batch_title_search_log.csv',logs)
(Path(tempfile.gettempdir()) / 'artwork_batch_abstracts.json').write_text(json.dumps(private,ensure_ascii=False),encoding='utf-8')
print('unresolved searched',len(out),'close titles',sum(r['title_similarity']>=.95 for r in out),'close titles with abstract',sum(r['title_similarity']>=.95 and r['abstract_available'] for r in out),'requests with errors',sum(r['status']!='ok' for r in logs))
