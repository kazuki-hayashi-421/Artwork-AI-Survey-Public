"""Audit title, author, year and URL coverage using stored registry evidence.
With --fetch, query only records lacking a stored registry match. A match does
not validate study findings. Registry title fields may omit subtitles.
"""
import csv,re,sys,unicodedata,urllib.request,urllib.parse,json,time
from pathlib import Path
from difflib import SequenceMatcher
R=Path(__file__).resolve().parents[1]
def read(n):
 p=R/'data'/n
 if not p.exists():return []
 with p.open(encoding='utf-8') as f:return list(csv.DictReader(f))
def doi(s):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',(s or '').strip(),flags=re.I).lower()
def field(s,k):
 m=re.search(r'(?im)^\s*'+k+r'\s*=\s*\{',s)
 if not m:return ''
 i=m.end();j=i;n=1
 while j<len(s) and n:
  if s[j]=='{' and (j==0 or s[j-1]!='\\'):n+=1
  if s[j]=='}' and (j==0 or s[j-1]!='\\'):n-=1
  j+=1
 return s[i:j-1]
def norm(s):
 s=re.sub(r'\\[a-zA-Z]+','',s or '')
 s=''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c))
 return ' '.join(re.findall(r'\w+',s.casefold()))
def surname_set(s):
 return {norm(x.split(',')[0] if ',' in x else x.split()[-1]) for x in s.split(' and ') if x.strip()}
def registry_surnames(s):
 return {norm(x.split(',')[0] if ',' in x else x.split()[-1]) for x in s.split('; ') if x.strip()}
checks={}
for x in read('crossref_metadata_checks.csv'):
 if x['title_match']=='exact title':
  checks[doi(x['doi'])]=(x['crossref_title'],x['crossref_authors'],x['crossref_year'],x['crossref_venue'],'stored Crossref title match')
for x in read('suggested_identifier_checks.csv'):
 if x['title_exact']=='True':
  checks.setdefault(doi(x['identifier']),(x['title'],x['authors'],x['year'],x['venue'],'stored '+x['route']+' registry match'))
old={x['key']:x for x in read('manuscript_bibliography_audit.csv')}
coverage={x['key']:x for x in read('bibliography_coverage_audit.csv')}
bib=(R/'manuscript/references.bib').read_text();ms=list(re.finditer(r'(?m)^@\w+\s*\{\s*([^,\s]+)\s*,',bib))
out=[]
for i,m in enumerate(ms):
 k=m[1];b=bib[m.end():ms[i+1].start() if i+1<len(ms) else len(bib)]
 t=field(b,'title');au=field(b,'author');year=field(b,'year');d=doi(field(b,'doi'));url=field(b,'url') or ('https://doi.org/'+d if d else '')
 data=checks.get(d)
 if not data and k in old and doi(old[k].get('doi'))==d and old[k].get('registry_title'):
  o=old[k];data=(o['registry_title'],o['registry_author'],o['registry_year'],'','previous registry audit')
 if not data and k in coverage and doi(coverage[k].get('doi'))==d and coverage[k].get('registry_title'):
  o=coverage[k];data=(o['registry_title'],o['registry_authors'],o['registry_year'],o['registry_venue'],o['source_of_check'])
 if not data and d and '--fetch' in sys.argv:
  try:
   u='https://api.crossref.org/works/'+urllib.parse.quote(d,safe='')
   req=urllib.request.Request(u,headers={'User-Agent':'ArtworkSurveyResearch/1.0'})
   with urllib.request.urlopen(req,timeout=15) as f:r=json.load(f)['message']
   dates=r.get('published',r.get('issued',{})).get('date-parts',[[]])
   data=(' '.join((r.get('title') or [''])[:1])+(' '+(r.get('subtitle') or [''])[0] if r.get('subtitle') else ''),
    '; '.join(' '.join(a.get(j,'') for j in ('given','family')).strip() for a in r.get('author',[])),
    str(dates[0][0]) if dates and dates[0] else '',(r.get('container-title') or [''])[0],'fresh Crossref response')
  except Exception as e:data=('','','','','lookup failed: '+str(e))
  time.sleep(.3)
 rt,ra,ry,rv,route=data or ('','','','','no registry record in stored checks')
 sim=SequenceMatcher(None,norm(t),norm(rt)).ratio() if rt else 0
 intersection=surname_set(au)&registry_surnames(ra) if ra else set()
 out.append({'key':k,'doi':d,'source_url':url,'bib_title':t,'bib_year':year,'registry_title':rt,'registry_authors':ra,
  'registry_year':ry,'registry_venue':rv,'source_of_check':route,'title_similarity':round(sim,3) if rt else '',
  'author_check':'surname overlap' if intersection else 'review' if ra else 'unavailable',
  'year_check':'same' if year==ry and ry else 'different or unavailable',
  'assessment':'metadata overlap only; verify version and content' if sim>=.8 and intersection else 'review metadata or source access'})
with (R/'data/bibliography_coverage_audit.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
from collections import Counter
print('Bibliography audit',len(out),Counter(x['assessment'] for x in out))
