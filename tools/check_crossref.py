"""Compare candidate identifiers with Crossref metadata. This does not verify study content."""
import csv,json,re,time,unicodedata,urllib.request,urllib.error,urllib.parse
from concurrent.futures import ThreadPoolExecutor,as_completed
from difflib import SequenceMatcher
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def norm(s):
 return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKC',s).casefold()))
def doi(s):
 return re.sub(r'^https?://(?:dx\.)?doi\.org/','',s.strip(),flags=re.I).lower()
def fetch(d):
 url='https://api.crossref.org/works/'+urllib.parse.quote(d,safe='')
 for attempt in range(4):
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'ArtworkSurveyResearch/1.0','Accept':'application/json'})
   with urllib.request.urlopen(req,timeout=25) as f:m=json.load(f)['message']
   dates=m.get('published',m.get('issued',{})).get('date-parts',[[]])
   return {'status':'retrieved','title':(m.get('title') or [''])[0],
     'authors':'; '.join(' '.join(a.get(k,'') for k in ('given','family')).strip() for a in m.get('author',[])),
     'year':str(dates[0][0]) if dates and dates[0] else '',
     'venue':(m.get('container-title') or [''])[0],'url':m.get('URL','')}
  except urllib.error.HTTPError as e:
   if e.code==404:return {'status':'not found'}
   if e.code not in (429,500,502,503,504):return {'status':'HTTP '+str(e.code)}
  except (OSError,ValueError,KeyError):pass
  time.sleep(min(8,2**attempt))
 return {'status':'request failed'}
if __name__=='__main__':
 with (ROOT/'data/candidate_index.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
 ds={doi(r['doi']) for r in rows if re.match(r'^10\.\d{4,9}/\S+$',doi(r['doi']))}
 results={}
 with ThreadPoolExecutor(max_workers=5) as pool:
  fs={pool.submit(fetch,d):d for d in ds}
  for i,f in enumerate(as_completed(fs),1):
   results[fs[f]]=f.result()
   if i%50==0:print('Checked',i,'of',len(ds),flush=True)
 out=[]
 for r in rows:
  d=doi(r['doi']); m=results.get(d,{'status':'no usable DOI'})
  t=m.get('title','')
  sim=SequenceMatcher(None,norm(r['title']),norm(t)).ratio() if t else 0
  match='exact title' if t and norm(r['title'])==norm(t) else 'similar title; review' if sim>=0.8 else 'title conflict; review' if t else 'unresolved'
  out.append(dict(candidate_group=r['candidate_group'],doi=d,crossref_status=m['status'],
   title_match=match,title_similarity=round(sim,3) if t else '',crossref_title=t,
   crossref_authors=m.get('authors',''),crossref_year=m.get('year',''),crossref_venue=m.get('venue',''),
   crossref_url=m.get('url',''),checked='2027-01-01 JST',content_check='not assessed by this script'))
 with (ROOT/'data/crossref_metadata_checks.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
 print('Wrote',len(out),'candidate-group checks',flush=True)
