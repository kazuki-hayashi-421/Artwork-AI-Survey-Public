"""Audit cited metadata against DOI registrants or publisher citation metadata.
Existing successful source responses are reused unless --refresh is supplied.
Source title and name matching is heuristic. Full-text claim checks are separate.
"""
import csv,json,re,time,unicodedata,urllib.parse,urllib.request,sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from difflib import SequenceMatcher
from html.parser import HTMLParser
from pathlib import Path
R=Path(__file__).resolve().parents[1]
OUTPUT=R/'data/source_metadata_checks.csv'
def field(block,name):
 m=re.search(r'(?im)^\s*'+name+r'\s*=\s*\{',block)
 if not m:return ''
 a=b=m.end();depth=1
 while b<len(block) and depth:
  if block[b] in '{}' and (b==0 or block[b-1]!='\\'):depth+=1 if block[b]=='{' else -1
  b+=1
 return block[a:b-1]
def norm(s):
 s=(s or '').replace('ø','o').replace('ł','l').replace('æ','ae').replace('ß','ss').replace('ð','d').replace('þ','th').replace('ı','i').replace('{','').replace('}','')
 s=s.replace('\\l','l').replace('\\ss','ss').replace('\\i','i')
 s=re.sub(r'''\\["'\x60^~=.uvHc]\s*([A-Za-z])''',r'\1',s)
 s=s.replace('\\','')
 s=''.join(c for c in unicodedata.normalize('NFKD',s).casefold() if not unicodedata.combining(c))
 return ' '.join(re.findall(r'\w+',s))
def name_coverage(bib,names):
 def display_name(x):
  if ',' in x:
   family,given=x.split(',',1)
   return norm(given+' '+family)
  return norm(x)
 source=[display_name(x) for x in names.split('; ') if x.strip()]
 matches=0;parts=[x for x in bib.split(' and ') if x.strip()]
 for part in parts:
  if ',' in part:
   n=norm(part.split(',')[0])
   match=any(x==n or x.endswith(' '+n) for x in source)
  else:
   n=norm(part)
   match=any(x==n or x.endswith(' '+n) or n.endswith(' '+x) for x in source)
   if not match and n:match=any(x.split()[-1:]==n.split()[-1:] for x in source if x)
  matches+=bool(match)
 return round(matches/max(1,len(parts)),3) if source else ''
def get(url):
 req=urllib.request.Request(url,headers={'User-Agent':'ArtworkSurveyResearch/1.0 (bibliographic verification)'})
 with urllib.request.urlopen(req,timeout=12) as f:return f.read(2500000),f.geturl()
class Meta(HTMLParser):
 def __init__(self):super().__init__();self.values={}
 def handle_starttag(self,tag,attrs):
  if tag!='meta':return
  d=dict(attrs);n=(d.get('name') or d.get('property') or '').lower()
  if n.startswith('citation_') and d.get('content'):self.values.setdefault(n,[]).append(d['content'])
manual={}
manual_path=R/'data/manual_source_metadata.csv'
if manual_path.exists():
 with manual_path.open(encoding='utf-8') as f:manual={r['key']:r for r in csv.DictReader(f)}
cache={}
if OUTPUT.exists() and '--refresh' not in sys.argv:
 with OUTPUT.open(encoding='utf-8') as f:cache={r['key']:r for r in csv.DictReader(f)}
bib=(R/'manuscript/references.bib').read_text()
starts=list(re.finditer(r'(?m)^@\w+\s*\{\s*([^,\s]+)\s*,',bib))
items=[]
for i,m in enumerate(starts):
 b=bib[m.end():starts[i+1].start() if i+1<len(starts) else len(bib)]
 items.append((m[1],field(b,'title'),field(b,'author'),field(b,'year'),field(b,'doi'),field(b,'url'),field(b,'journal') or field(b,'booktitle') or field(b,'howpublished') or field(b,'note')))
def check(item):
 k,t,a,y,d,u,v=item
 d=re.sub(r'^https?://(?:dx\.)?doi\.org/','',d,flags=re.I)
 u=u or ('https://doi.org/'+d if d else '')
 row=dict(key=k,bib_title=t,bib_authors=a,bib_year=y,bib_venue=v,doi=d,source_url=u,checked_at='',metadata_route='',metadata_url='',source_title='',source_authors='',source_year='',source_venue='',source_doi='',title_similarity='',author_surname_coverage='',year_comparison='',review_status='')
 old=cache.get(k,{})
 if k in manual:
  m=manual[k]
  row.update(checked_at='2027-01-01 JST',metadata_route=m['check_basis'],metadata_url=m['url'],source_title=m['title'],source_authors=m['authors'],source_year=m['year'],source_venue=m['venue'],source_doi=m['doi'])
 elif old.get('bib_title')==t and old.get('bib_authors')==a and old.get('bib_year')==y and old.get('doi')==d and old.get('source_title'):
  for key in ('checked_at','metadata_route','metadata_url','source_title','source_authors','source_year','source_venue','source_doi'):row[key]=old.get(key,'')
 else:
  row['checked_at']=datetime.now().astimezone().isoformat()
  errors=[]
  if d and not d.lower().startswith('10.48550/'):
   try:
    url='https://api.crossref.org/works/'+urllib.parse.quote(d,safe='')
    raw,_=get(url);m=json.loads(raw)['message']
    title=(m.get('title') or [''])[0];sub=(m.get('subtitle') or [''])[0]
    if sub and not norm(title).endswith(norm(sub)):title+=': '+sub
    authors='; '.join(' '.join(x.get(z,'') for z in ('given','family')).strip() for x in m.get('author',[]))
    dates=[str(x['date-parts'][0][0]) for z in ('published','published-print','published-online','issued') if (x:=m.get(z) or {}).get('date-parts') and x['date-parts'][0]]
    row.update(metadata_route='Crossref registrant metadata',metadata_url=url,source_title=title,source_authors=authors,source_year='; '.join(dict.fromkeys(dates)),source_venue=(m.get('container-title') or [''])[0],source_doi=m.get('DOI',''))
   except Exception as e:errors.append(str(e))
  if d and not row['source_title']:
   try:
    url='https://api.datacite.org/dois/'+urllib.parse.quote(d,safe='')
    raw,_=get(url);m=json.loads(raw)['data']['attributes']
    authors='; '.join(x.get('name') or ' '.join(x.get(z,'') or '' for z in ('givenName','familyName')).strip() for x in m.get('creators',[]))
    row.update(metadata_route='DataCite registrant metadata',metadata_url=url,source_title=(m.get('titles') or [{}])[0].get('title',''),source_authors=authors,source_year=str(m.get('publicationYear','')),source_venue=m.get('publisher','') if isinstance(m.get('publisher'),str) else str(m.get('publisher','')),source_doi=m.get('doi',''))
   except Exception as e:errors.append(str(e))
  if not row['source_title'] and u and not d:
   try:
    raw,final=get(u)
    if raw.startswith(b'%PDF'):
     row.update(metadata_route='linked PDF; manual title-page review',metadata_url=final,review_status='manual review')
     return row
    h=Meta();h.feed(raw.decode('utf-8','replace'));m=h.values
    title=(m.get('citation_title') or [''])[0];names='; '.join(m.get('citation_author',[]))
    date=(m.get('citation_publication_date') or m.get('citation_date') or [''])[0]
    year=(re.search(r'\d{4}',date) or [''])[0]
    row.update(metadata_route='publisher citation metadata',metadata_url=final,source_title=title,source_authors=names,source_year=year,source_venue=(m.get('citation_journal_title') or m.get('citation_conference_title') or [''])[0],source_doi=(m.get('citation_doi') or [''])[0])
   except Exception as e:errors.append(str(e))
  if not row['source_title']:
   row.update(metadata_route='; '.join(errors)[:180],review_status='lookup failed or manual review')
   return row
 title=row['source_title'];sim=SequenceMatcher(None,norm(t),norm(title)).ratio()
 cover=name_coverage(a,row['source_authors'])
 years=re.findall(r'\d{4}',row['source_year'])
 row.update(title_similarity=round(sim,3),author_surname_coverage=cover,year_comparison='same' if y in years else 'different or unavailable')
 row['review_status']='metadata overlap; check version and venue' if sim>=.9 and isinstance(cover,(int,float)) and cover>=.99 and y in years else 'manual review'
 time.sleep(.1)
 return row
with ThreadPoolExecutor(max_workers=3) as pool:rows=list(pool.map(check,items))
with OUTPUT.open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
from collections import Counter
print('Source metadata checks',len(rows),Counter(x['review_status'] for x in rows))
