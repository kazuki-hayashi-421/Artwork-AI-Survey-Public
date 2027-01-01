"""Join all candidate records, lookup results, abstract signals and citation links.
The map records coverage and provenance. It does not certify study findings.
"""
import ast,csv,json,re,unicodedata
from pathlib import Path
from collections import Counter
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/'data'/n).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def write(n,rows):
 with (R/'data'/n).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def norm(s):
 s=unicodedata.normalize('NFKD',s or '').casefold()
 return ' '.join(re.findall(r'\w+',s))
def bykey(rows):return {r['candidate_group']:r for r in rows}
# Read the same published coding rules used by the primary signal analysis.
tree=ast.parse((R/'tools/summarize_abstract_signals.py').read_text())
patterns=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='patterns' for t in n.targets))
groups=read('candidate_index.csv')
base=bykey(read('expanded_abstract_map.csv'))
signals=bykey(read('abstract_topic_signals.csv'))
search=bykey(read('openalex_title_search.csv'))
batch=bykey(read('batch_title_suggestions.csv'))
citations=bykey(read('candidate_citation_map.csv'))
prior_signals=bykey(read('title_search_abstract_signals.csv'))
rows=[];extra=[]
for g in groups:
 k=g['candidate_group'];b=base.get(k,{});s=search.get(k,{})
 batchrow=batch.get(k,{})
 batch_close=bool(batchrow and float(batchrow.get('title_similarity') or 0)>=.95)
 direct=bool(b.get('openalex_id'))
 close=bool(s and float(s.get('title_similarity') or 0)>=.95)
 if direct:
  work=b.get('openalex_id','');title=b.get('indexed_title','');authors=b.get('indexed_authors','')
  year=b.get('indexed_year','');url=b.get('publisher_landing','');d=b.get('queried_doi','')
  available=b.get('abstract_status')=='indexed abstract available'
  terms=signals[k]['signals'] if available else ''
  status='DOI lookup, title exact; author and version review pending'
 elif close or batch_close:
  if not close:s=batchrow
  work=s.get('openalex_id','');title=s.get('suggested_title','');authors=s.get('authors','')
  year=s.get('year','');url=s.get('publisher_landing','');d=s.get('doi','')
  available=s.get('abstract_available')=='True'
  # Reuse the stored keyword signals. Raw third-party abstracts are not distributed.
  terms=prior_signals.get(k,{}).get('signals','') if available else ''
  status=('title-search suggestion' if close else 'batch-title suggestion')+'; author and version review pending'
  extra.append({'candidate_group':k,'openalex_id':work,'title_similarity':s['title_similarity'],'abstract_available':available,'signals':terms,'basis':'keyword mentions in suggested indexed abstract; identity unconfirmed'})
 else:
  work=title=authors=year=url=d=terms=''
  available=False;status='no close indexed match in this workflow'
  if batchrow.get('request_status') and batchrow['request_status']!='ok':
   status='title search incomplete due to request error; unresolved'
 c=citations.get(k,{})
 rows.append({'candidate_group':k,'inherited_title':g['title'],'inherited_year':g['year'],'inherited_authors':g['authors'],
  'routed_sections':g['suggested_sections'],'inherited_url':g['url'],'lookup_status':status,'indexed_title':title,
  'indexed_authors':authors,'indexed_year':year,'doi_or_identifier':d,'publisher_landing':url,'openalex_id':work,
  'abstract_available':available,'abstract_signals':terms,'manuscript_keys':c.get('cited_keys',''),
  'citation_status':c.get('status','not mapped'),'interpretation':'record-level routing and keyword signals only'})
write('evidence_atlas.csv',rows)
write('title_search_abstract_signals.csv',extra)
coverage=[]
for n in range(1,13):
 sec=f'{n:02d}';r=[x for x in rows if sec in x['routed_sections'].split(';')]
 coverage.append({'section':sec,'routed_groups':len(r),'doi_lookup_title_exact':sum(x['lookup_status'].startswith('DOI lookup') for x in r),
  'title_search_suggestions':sum(x['lookup_status'].startswith(('title-search','batch-title')) for x in r),
  'indexed_abstracts':sum(x['abstract_available'] for x in r),'linked_candidate_groups':sum(bool(x['manuscript_keys']) for x in r),
  'basis':'overlapping provisional groups; counts are not independent studies'})
write('section_evidence_summary.csv',coverage)
print('Atlas',len(rows),'DOI title matches',sum(x['lookup_status'].startswith('DOI lookup') for x in rows),
 'search suggestions',len(extra),'abstracts',sum(x['abstract_available'] for x in rows),
 'distinct indexed works',len({x['openalex_id'] for x in rows if x['openalex_id']}))
