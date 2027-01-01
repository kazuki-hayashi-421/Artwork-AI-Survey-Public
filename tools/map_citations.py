"""Link manuscript citations to candidate records by identifier or normalized title."""
import csv,re,unicodedata
from pathlib import Path
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[1]
def read(n):
 with (ROOT/'data'/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def norm(s):
 s=re.sub(r'[{}\\]','',s).casefold()
 return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKC',s)))
def field(s,k):
 m=re.search(r'(?im)^\s*'+k+r'\s*=\s*\{',s)
 if not m:return ''
 i=m.end();n=1;j=i
 while j<len(s) and n:
  if s[j]=='{':n+=1
  if s[j]=='}':n-=1
  j+=1
 return s[i:j-1]
bib=(ROOT/'manuscript/references.bib').read_text()
starts=list(re.finditer(r'(?m)^@\w+\s*\{\s*([^,\s]+)\s*,',bib))
entries={m[1]:bib[m.end():starts[i+1].start() if i+1<len(starts) else len(bib)] for i,m in enumerate(starts)}
usage=defaultdict(set)
for p in (ROOT/'manuscript/sections').glob('*.tex'):
 for g in re.findall(r'\\cite\w*\s*\{([^}]+)\}',p.read_text()):
  for k in g.split(','):usage[k.strip()].add(p.stem)
idx=read('candidate_index.csv');bydoi=defaultdict(set);bytitle=defaultdict(set)
for r in idx:
 d=r['doi'].strip().lower().removeprefix('https://doi.org/')
 if d:bydoi[d].add(r['candidate_group'])
 bytitle[norm(r['title'])].add(r['candidate_group'])
suggestions=read('suggested_identifier_checks.csv')
suggest=defaultdict(set)
for r in suggestions:
 if r['title_exact']=='True':suggest[r['identifier'].lower()].add(r['candidate_group'])
mapped=defaultdict(list);sources=[]
for k in sorted(usage):
 s=entries.get(k,'');d=field(s,'doi').lower();title=field(s,'title')
 matches=[(g,'inherited DOI') for g in bydoi.get(d,set())] if d else []
 if not matches and d:matches=[(g,'suggested DOI; identity provisional') for g in suggest.get(d,set())]
 if not matches:matches=[(g,'normalized title; identity provisional') for g in bytitle.get(norm(title),set())]
 for g,b in matches:mapped[g].append((k,b))
 url=field(s,'url') or ('https://doi.org/'+d if d else '')
 sources.append(dict(key=k,title=title,doi=d,source_url=url,year=field(s,'year'),sections=';'.join(sorted(usage[k])),
  candidate_groups=';'.join(sorted(g for g,b in matches)),match_basis=';'.join(sorted({b for g,b in matches}))))
def write(n,rows):
 with (ROOT/'data'/n).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
write('manuscript_source_map.csv',sources)
write('candidate_citation_map.csv',[dict(candidate_group=r['candidate_group'],
 cited_keys=';'.join(k for k,b in mapped[r['candidate_group']]),
 match_basis=';'.join(sorted({b for k,b in mapped[r['candidate_group']]})),
 status='linked to manuscript' if mapped[r['candidate_group']] else 'not cited in manuscript') for r in idx])
print(len(sources),'cited keys;',sum(bool(v) for v in mapped.values()),'candidate groups linked')
