"""Export provisional candidate records separately from the cited bibliography.
These records may include duplicate versions, non-paper items and mistaken matches.
"""
import csv,re,urllib.parse
from pathlib import Path
R=Path(__file__).resolve().parents[1]
with (R/'data/evidence_atlas.csv').open(encoding='utf-8') as f:rows=list(csv.DictReader(f))
def esc(s):
 return (s or '').replace('\\',' ').replace('{','').replace('}','').replace('&',r'\&').replace('%',r'\%').replace('#',r'\#').replace('_',r'\_')
blocks=[];links=[]
for r in rows:
 k=r['candidate_group'];title=r['inherited_title'];authors=r['inherited_authors'];year=r['inherited_year']
 direct=r['publisher_landing'] or r['inherited_url']
 if not direct and r['doi_or_identifier'] and r['doi_or_identifier'].startswith('https://'):direct=r['doi_or_identifier']
 if not direct:
  direct='https://search.crossref.org/?'+urllib.parse.urlencode({'q':title})
  basis='title-search URL; source identity unresolved'
 else:basis='indexed landing page' if r['publisher_landing'] else 'inherited URL; not independently verified'
 links.append(dict(candidate_group=k,title=title,url=direct,link_basis=basis,identity_status=r['lookup_status']))
 author=' and '.join(esc(x.strip()) for x in re.split(r';\s*',authors) if x.strip())
 fields=[f'  title = {{{esc(title)}}}']
 if author:fields.append(f'  author = {{{author}}}')
 if re.fullmatch(r'\d{4}',year or ''):fields.append(f'  year = {{{year}}}')
 fields += [f'  howpublished = {{Provisional candidate record}}',
  f'  note = {{Unverified candidate; {esc(r["lookup_status"])}. Link type: {esc(basis)}.}}',
  f'  url = {{{direct}}}']
 blocks.append('@misc{'+k+',\n'+',\n'.join(fields)+'\n}')
(R/'data/candidate_bibliography.bib').write_text('\n\n'.join(blocks)+'\n',encoding='utf-8')
with (R/'data/candidate_source_links.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(links[0]));w.writeheader();w.writerows(links)
print('Provisional candidate bibliography',len(blocks))
