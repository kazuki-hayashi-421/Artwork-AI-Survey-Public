"""Query Crossref by title for records whose initial metadata audit needs review.
Search hits are suggestions, and never automatically replace bibliography fields.
"""
import csv,json,re,unicodedata,time,urllib.parse,urllib.request
from difflib import SequenceMatcher
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def norm(t):
 t=re.sub(r'\\[a-zA-Z]+','',t or '')
 t=''.join(c for c in unicodedata.normalize('NFKD',t) if not unicodedata.combining(c))
 return ' '.join(re.findall(r'\w+',t.casefold()))
with (R/'data/bibliography_coverage_audit.csv').open() as f: audit=list(csv.DictReader(f))
out=[]
for row in audit:
 if not row['assessment'].startswith('review'):continue
 q=urllib.parse.urlencode({'query.bibliographic':row['bib_title'].replace('{','').replace('}',''),'rows':3,'select':'title,author,published,container-title,DOI,URL'})
 url='https://api.crossref.org/works?'+q
 result={'key':row['key'],'query_url':url,'candidate_title':'','candidate_authors':'','candidate_year':'','candidate_venue':'','candidate_doi':'','candidate_url':'','title_similarity':'','status':''}
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'ArtworkSurveyResearch/1.0'})
  with urllib.request.urlopen(req,timeout=15) as f: items=json.load(f)['message']['items']
  if items:
   best=max(items,key=lambda x:SequenceMatcher(None,norm(row['bib_title']),norm((x.get('title') or [''])[0])).ratio())
   title=(best.get('title') or [''])[0]; dates=best.get('published',{}).get('date-parts',[[]])
   result.update(candidate_title=title,candidate_authors='; '.join(' '.join(a.get(j,'') for j in ('given','family')).strip() for a in best.get('author',[])),candidate_year=str(dates[0][0]) if dates and dates[0] else '',candidate_venue=(best.get('container-title') or [''])[0],candidate_doi=best.get('DOI',''),candidate_url=best.get('URL',''),title_similarity=round(SequenceMatcher(None,norm(row['bib_title']),norm(title)).ratio(),3),status='search suggestion; review against primary source')
  else:result['status']='no result'
 except Exception as e:result['status']='lookup error: '+str(e)
 out.append(result);time.sleep(.35)
with (R/'data/remaining_bibliography_search.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
print('Search suggestions',len(out))
