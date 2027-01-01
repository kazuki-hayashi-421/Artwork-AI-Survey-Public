"""Render provisional section reading lists; all evidence statuses remain inherited."""
import csv
from pathlib import Path
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[1]
def read(n):
 with (ROOT/'data'/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
records=read('inherited_records.csv'); groups=defaultdict(list)
for r in records:groups[r['candidate_group']].append(r)
index=read('candidate_index.csv')
names=['Artwork and Digital Technologies','Human Needs and Artwork Appreciation',
'Visual Understanding of Artworks','Linguistic and Knowledge Understanding of Artworks',
'Multimodal Understanding of Artworks','Large Language Models and Knowledge-Grounded AI',
'Human-Artwork Interaction','Conversational AI','Curatorial and Professional Practices',
'Situated, Embodied and Physical AI','Deployment and Evaluation','Research Gaps and Future Directions']
dest=ROOT/'docs'/'reading-lists';dest.mkdir(parents=True,exist_ok=True)
for i,name in enumerate(names,1):
 key=f'{i:02}'; lines=[f'# {key}. {name}', '',
 'Provisional routing of inherited records. A listing does not establish eligibility or full-text verification.', '']
 for r in index:
  if key not in r['suggested_sections'].split(';'):continue
  url=('https://doi.org/'+r['doi'].strip().removeprefix('https://doi.org/')) if r['doi'].strip().startswith('10.') else r['url']
  title=r['title'].replace('[','(').replace(']',')')
  lines+=['## '+(f'[{title}]({url})' if url.startswith(('https://','http://')) else title),'',
   f"{r['authors']} ({r['year']}). {r['venue']}.", '',
   f"Candidate group: `{r['candidate_group']}`. Records: {r['record_count']}.", '']
  notes=list(dict.fromkeys(x['inherited_notes'].strip() for x in groups[r['candidate_group']] if x['inherited_notes'].strip()))
  if notes:lines+=['Inherited notes (unverified): '+notes[0], '']
 (dest/(key+'.md')).write_text('\n'.join(lines),encoding='utf-8')
