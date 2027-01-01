"""Queue accessible registry abstracts for targeted source review."""
import csv,re,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(n):
 with (ROOT/'data'/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
idx={r['candidate_group']:r for r in read('candidate_index.csv')}
checks={r['candidate_group']:r for r in read('crossref_metadata_checks.csv')}
signals=read('abstract_signal_index.csv')
bib=(ROOT/'manuscript/references.bib').read_text().lower()
bundles={
 'foundations':({'01','02'},r'museum|art history|heritage|visitor|appreciation|education'),
 'vision':({'03'},r'visual|painting|classification|sculpture|iconograph|recognition'),
 'knowledge':({'04','06'},r'knowledge|provenance|language|ontology|graph|retrieval'),
 'multimodal':({'05'},r'multimodal|cross.modal|caption|visual question|grounding|image.text'),
 'interaction':({'07','08'},r'interaction|dialogue|conversation|chatbot|visitor|attention'),
 'practice':({'09','10','11','12'},r'curat|robot|spatial|evaluation|accessib|deployment|museum')
}
queues=collections.defaultdict(list)
for s in signals:
 g=s['candidate_group'];r=idx[g];c=checks[g]
 if s['abstract_status']!='registry abstract available' or not c['doi'] or c['doi'].lower() in bib:continue
 if not re.search(r'\b(art|artwork|museum|painting|sculpture|heritage|iconography|ukiyo|buddha|gallery|galleries|artworks)\b',r['title'],re.I):continue
 tags=set(r['suggested_sections'].split(';'))
 ranks=[(len(tags & ids)*2+bool(re.search(pat,r['title'],re.I))*3,name) for name,(ids,pat) in bundles.items()]
 score,name=max(ranks)
 if score:queues[name].append(dict(candidate_group=g,title=r['title'],authors=r['authors'],
  year=r['year'],doi=c['doi'],source=c['crossref_url'],suggested_sections=r['suggested_sections'],
  decision='abstract available; identity and relevance require review'))
out=[]
for name,rows in sorted(queues.items()):
 for r in sorted(rows,key=lambda r:r['candidate_group']):out.append(dict(bundle=name,**r))
with (ROOT/'data/abstract_review_queue.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
print({k:len(v) for k,v in queues.items()},'total',len(out))
