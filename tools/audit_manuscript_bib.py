"""Check cited bibliography against DOI registries; content claims require source review."""
import csv,re,unicodedata,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
from check_crossref import fetch,norm
from resolve_unmatched import get
ROOT=Path(__file__).resolve().parents[1]
def entries(s):
 starts=list(re.finditer(r'(?m)^@(\w+)\s*\{\s*([^,\s]+)\s*,',s))
 return [(m[2],s[m.end():starts[i+1].start() if i+1<len(starts) else len(s)]) for i,m in enumerate(starts)]
def field(s,name):
 m=re.search(r'(?im)^\s*'+name+r'\s*=\s*\{',s)
 if not m:return ''
 depth=1; i=m.end();j=i
 while j<len(s) and depth:
  if s[j]=='{' and (j==0 or s[j-1]!='\\'):depth+=1
  if s[j]=='}' and (j==0 or s[j-1]!='\\'):depth-=1
  j+=1
 return s[i:j-1]
def plain(s):
 s=re.sub(r"\\[^a-zA-Z0-9\s]",'',s)
 s=re.sub(r'[{}\\]','',s)
 return ''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c))
def one(item):
 k,s=item;title=field(s,'title');d=field(s,'doi');year=field(s,'year')
 m=fetch(d) if d.startswith('10.') else {}
 if d.startswith('10.') and m.get('status')!='retrieved':
  a=get('https://api.datacite.org/dois/'+urllib.parse.quote(d,safe='')).get('data',{}).get('attributes',{})
  if a:m=dict(status='DataCite retrieved',title=(a.get('titles') or [{}])[0].get('title',''),
    authors='; '.join(x.get('name','') for x in a.get('creators',[])),year=str(a.get('publicationYear','')),venue='',url='https://doi.org/'+d)
 rt=m.get('title','');score=SequenceMatcher(None,norm(plain(title)),norm(rt)).ratio() if rt else 0
 return dict(key=k,doi=d,title=title,year=year,author=field(s,'author'),registry_status=m.get('status','no DOI'),
  registry_title=rt,registry_author=m.get('authors',''),registry_year=m.get('year',''),
  title_similarity=round(score,3) if rt else '',registry_url=m.get('url',''),
  decision='title match only' if score==1 else 'review identity or access')
with ThreadPoolExecutor(max_workers=5) as pool:
 out=list(pool.map(one,entries((ROOT/'manuscript/references.bib').read_text())))
with (ROOT/'data/manuscript_bibliography_audit.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
print('Checked',len(out),'cited entries')
