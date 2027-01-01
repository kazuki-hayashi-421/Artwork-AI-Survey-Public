"""Prepare disjoint abstract-review bundles with provisional citation keys."""
import csv,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(n):
 with (ROOT/'data'/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
checks={r['candidate_group']:r for r in read('crossref_metadata_checks.csv')}
queue=read('abstract_review_queue.csv')
batches={n:[] for n in ['foundations','human','vision','knowledge','multimodal','practice']}
for r in queue:
 title=r['title'].lower();tags=set(r['suggested_sections'].split(';'))
 if re.search(r'caption|cross.modal|visual question|image.text|multimodal',title):b='multimodal'
 elif re.search(r'knowledge|provenance|ontology|semantic graph|language model',title):b='knowledge'
 elif re.search(r'robot|curat|deployment|spatial|3d|virtual reality|museum informatic',title):b='practice'
 elif re.search(r'visitor|visiting|education|learning|dialogue|chatbot|appreciation|interaction|attention|accessib|engagement|viewing',title):b='human'
 elif '03' in tags and re.search(r'painting|visual|recognition|classif|iconograph|sculpt',title):b='vision'
 elif tags & {'04','06'} and not tags & {'01','02'}:b='knowledge'
 else:b='foundations'
 c=checks[r['candidate_group']]
 batches[b].append(dict(key='cand'+r['candidate_group'],candidate_group=r['candidate_group'],
  title=c['crossref_title'],authors=c['crossref_authors'],year=c['crossref_year'],
  venue=c['crossref_venue'],doi=r['doi'],source=r['source'],suggested_sections=r['suggested_sections']))
for name,rows in batches.items():
 with (ROOT/'review/queues'/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
print({k:len(v) for k,v in batches.items()})
