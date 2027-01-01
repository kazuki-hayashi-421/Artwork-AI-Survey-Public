"""Resolve selected indexed-abstract citations against stored registry metadata.
This checks identity fields only. It does not check the study's findings.
"""
import csv,re,unicodedata
from pathlib import Path
from difflib import SequenceMatcher
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/'data'/n).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def norm(s):return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKD',s or '').casefold()))
def doi(s):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',(s or '').strip(),flags=re.I).lower()
def tex(s):return (s or '').replace('&',r'\&').replace('%',r'\%').replace('{','').replace('}','').replace('\n',' ')
atlas={r['candidate_group']:r for r in read('evidence_atlas.csv')}
checks={r['candidate_group']:r for r in read('crossref_metadata_checks.csv')}
suggestions={r['candidate_group']:r for r in read('suggested_identifier_checks.csv') if r['title_exact']=='True'}
old=read('manuscript_source_map.csv')
bydoi={doi(r['doi']):r['key'] for r in old if r['doi']}
paths=list((R/'manuscript/sections').glob('*.tex'))
keys={k.strip() for p in paths for g in re.findall(r'\\cite\w*\s*\{([^}]+)\}',p.read_text()) for k in g.split(',') if k.strip().startswith('atlasC')}
aliases={};audit=[];bib=[]
for key in sorted(keys):
 g=key.removeprefix('atlas');a=atlas[g];c=checks.get(g,{})
 if c.get('title_match')=='exact title':
  d=doi(c.get('doi'));title=c.get('crossref_title','');authors=c.get('crossref_authors','');year=c.get('crossref_year','');venue=c.get('crossref_venue','');route='Crossref stored title match'
 else:
  c=suggestions.get(g,{})
  d=doi(c.get('identifier'));title=c.get('title','');authors=c.get('authors','');year=c.get('year','');venue=c.get('venue','');route='stored identifier suggestion'
 score=SequenceMatcher(None,norm(title),norm(a.get('indexed_title',''))).ratio()
 ok=bool(d and d==doi(a.get('doi_or_identifier')) and score>=.85 and authors and year)
 canonical=bydoi.get(d,key) if ok else ''
 audit.append({'key':key,'candidate_group':g,'doi':d,'registry_title':title,'registry_authors':authors,'registry_year':year,
  'registry_venue':venue,'title_similarity_to_index':round(score,3),'metadata_route':route,'canonical_key':canonical,
  'decision':'metadata matched; abstract-level claim review required' if ok else 'hold for identity review'})
 if not ok:continue
 if canonical!=key:aliases[key]=canonical;continue
 bib.append('@misc{'+key+',\n  title = {{'+tex(title)+'}},\n  author = {'+' and '.join(tex(x) for x in authors.split('; '))+'},\n  year = {'+tex(year)+'},\n  howpublished = {'+tex(venue)+'},\n  doi = {'+d+'}\n}\n')
for p in paths:
 s=p.read_text()
 for k,v in aliases.items():s=s.replace(k,v)
 p.write_text(s)
(R/'manuscript/supplements/indexed_selected.bib').write_text('\n'.join(bib),encoding='utf-8')
if audit:
 with (R/'data/indexed_citation_audit.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(audit[0]));w.writeheader();w.writerows(audit)
print('Selected indexed citations',len(keys),'aliases',len(aliases),'held',sum(not r['canonical_key'] for r in audit))
if any(not r['canonical_key'] for r in audit):raise SystemExit('Resolve held sources before building')
