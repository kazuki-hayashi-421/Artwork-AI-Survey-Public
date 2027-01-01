"""Flag metadata disagreements for review, without changing inherited identities."""
import csv,unicodedata,re
from pathlib import Path
from check_crossref import norm
ROOT=Path(__file__).resolve().parents[1]
def read(n):
 with (ROOT/'data'/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def plain(s):
 return ''.join(c for c in unicodedata.normalize('NFKD',s.casefold()) if not unicodedata.combining(c))
def first_family(s):
 s=s.split(';')[0].strip()
 if ',' in s:s=s.split(',')[0]
 else:s=s.split()[-1] if s.split() else ''
 return plain(s)
idx={r['candidate_group']:r for r in read('candidate_index.csv')}
out=[]
for c in read('crossref_metadata_checks.csv'):
 r=idx[c['candidate_group']]; flags=[]
 if c['title_match']!='exact title':flags.append(c['title_match'])
 a=first_family(r['authors']); b=first_family(c['crossref_authors'])
 if a and b and a!=b:flags.append('first author spelling or order')
 if r['year'] and c['crossref_year'] and r['year']!=c['crossref_year']:flags.append('year difference')
 if flags:out.append(dict(candidate_group=c['candidate_group'],title=r['title'],doi=r['doi'],
  flags='; '.join(flags),registry_title=c['crossref_title'],registry_authors=c['crossref_authors'],
  registry_year=c['crossref_year'],registry_url=c['crossref_url'],decision='manual review required'))
with (ROOT/'data/metadata_adjudication_queue.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
print(len(out),'groups flagged for identity review')
