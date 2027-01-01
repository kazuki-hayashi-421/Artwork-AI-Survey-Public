"""Index cited prose passages and flag uncited numeric passages for review.
The ledger links passages to sources. It does not certify semantic support.
"""
import csv,re,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/'data'/n).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def write(n,rows):
 if not rows:return
 with (R/'data'/n).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
sources={r['key']:r for r in read('manuscript_source_map.csv')}
evidence={r['paper_id']:r for r in read('selected_evidence.csv')}
register={r['key']:r for r in read('source_evidence_register.csv')}
ledger=[];unlinked=[]
for path in sorted((R/'manuscript/sections').glob('*.tex')):
 text=path.read_text(encoding='utf-8')
 for i,p in enumerate(re.split(r'\n\s*\n',text),1):
  p=re.sub(r'(?m)^\\(?:section\*?|subsection\*?|subsubsection\*?|label)\{[^\n]*\}\s*$', '', p).strip()
  if not p or p.startswith('%'):continue
  keys=sorted({k.strip() for group in re.findall(r'\\cite\w*\s*\{([^}]+)\}',p) for k in group.split(',')})
  if not keys and not re.search(r'\d+(?:\.\d+)?(?:\\?%|\s+participants|\s+visitors|\s+years)',p,re.I):continue
  if p.startswith((r'\begin',r'\end',r'\caption',r'\section',r'\subsection')):continue
  cid='CL-'+hashlib.sha256((path.name+'\n'+p).encode()).hexdigest()[:12]
  base={'claim_id':cid,'location':path.name+':paragraph '+str(i),'passage_latex':p,
        'numeric_or_comparative':bool(re.search(r'\d|compar|more|higher|lower|increase|decrease|significant',p,re.I))}
  if not keys:
   unlinked.append({**base,'status':'check whether nearby source supports the passage'});continue
  for k in keys:
   src=sources.get(k,{}); ev=evidence.get(k,{})
   url=ev.get('url','') or src.get('source_url','') or ('https://doi.org/'+src['doi'] if src.get('doi') else '')
   ledger.append({**base,'citation_key':k,'source_title':src.get('title',''),'source_url':url,
    'source_locator':ev.get('locator','') or register.get(k,{}).get('recorded_locators',''),'access_record':ev.get('access','') or register.get(k,{}).get('recorded_content_access','not recorded'),
    'support_status':'source mapped; semantic claim check required'})
write('claim_ledger.csv',ledger);write('numeric_passages_to_check.csv',unlinked)
print('Cited passage-source links',len(ledger),'numeric passages without an in-paragraph citation',len(unlinked))
