"""Build a provisional, multi-label section index from the inherited candidate records."""
import csv, re
from collections import defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(name):
    with (ROOT/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(name,rows):
    with (ROOT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
sections={
 '01':'digital|heritage|collection|museum informatics|art history',
 '02':'appreciation|education|learning|visitor|museum studies',
 '03':'computer vision|visual recognition|classification|iconography|attribution',
 '04':'nlp|knowledge representation|provenance|art.historical|knowledge graph',
 '05':'vision.language|caption|vqa|visual question|multimodal',
 '06':'llm|vlm|rag|language model|grounded',
 '07':'hci|interaction|human.computer|attention',
 '08':'conversational|dialogue|chatbot|dialog',
 '09':'curator|professional|catalogu',
 '10':'situated|robot|embodied|spatial|3d|virtual reality',
 '11':'evaluation|benchmark|dataset|deployment|accessibility',
 '12':'survey|review|challenge|future|ethic'
}
overrides={
 'C055632fd91b578':'03','C0c85ee0bfc81bb':'05','C0da722cc72e34a':'03',
 'C1bac953acc4780':'03;06','C1d1e7a05d82bcf':'02;08','C2638bd763f966b':'03',
 'C301716f4456f9e':'02;11','C359402ed9088fe':'03','C36db16555891a5':'03',
 'C37e55c34557316':'03','C468b57565619f8':'03','C5b74d056f1fab3':'03',
 'C5c9d685985b8bc':'04;06','C6d54a4eeae9f15':'02;07','C70ffb88b4a7088':'03',
 'C72f572fd855ad3':'03','C731b7649022bfa':'04','C7dc9bcdfa833dc':'02;07',
 'C86a84d62a6cc07':'02','C87481a6c05c914':'03','C9b2285b12fffea':'03;04',
 'C9ed570f9227c03':'03','Ca5707105be581a':'04','Ca6a35a58c91cce':'02;07',
 'Cbcd90b2894a6b1':'05','Cf44cc3fceb2b6e':'02;07','Cfe3e0ef9937681':'03'
}
rows=read('data/inherited_records.csv')
groups=defaultdict(list)
for r in rows:groups[r['candidate_group']].append(r)
out=[]
for gid,rs in sorted(groups.items()):
    r=rs[0]; text=' '.join(x['source_workstream']+' '+x['title'] for x in rs).lower()
    tags=overrides.get(gid,'').split(';') if gid in overrides else [k for k,pat in sections.items() if re.search(pat,text)]
    out.append(dict(candidate_group=gid,title=r['title'],authors=r['authors'],year=r['year'],
       venue=r['venue'],doi=r['doi'],url=r['primary_url'],record_count=len(rs),
       suggested_sections=';'.join(tags),status='provisional; section routing is automatic',
       source_records=';'.join(x['row_id'] for x in rs)))
write('data/candidate_index.csv',out)
print(len(rows),'inherited records;',len(out),'provisional groups')
