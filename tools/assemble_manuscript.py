"""Assemble cited entries from the working bibliography and section supplements."""
import re,unicodedata,csv,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
source=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'manuscript'
files=[source/'base_references.bib']+sorted((source/'supplements').glob('*.bib'))
entries={}; origin={}; conflicts=[]
for f in files:
 if not f.exists():continue
 text=f.read_text(encoding='utf-8')
 starts=list(re.finditer(r'(?m)^@(\w+)\s*\{\s*([^,\s]+)\s*,',text))
 for i,m in enumerate(starts):
  key=m.group(2); block=text[m.start():starts[i+1].start() if i+1<len(starts) else len(text)].strip()
  if key in entries:
   if block!=entries[key]:conflicts.append((key,origin[key],f.name))
   continue
  entries[key]=block;origin[key]=f.name
used=set()
for p in (source/'sections').glob('*.tex'):
 for g in re.findall(r'\\cite\w*\s*\{([^}]+)\}',p.read_text(encoding='utf-8')):
  used.update(x.strip() for x in g.split(','))
missing=used-entries.keys()
if missing:raise SystemExit('Missing citation keys: '+', '.join(sorted(missing)))
repl={'‐':'-','ł':r'{\l{}}','Ł':r'{\L{}}','–':'--','—':'---','’':"'",'“':chr(96)*2,'”':"''",'æ':r'{\ae}','Æ':r'{\AE}','ø':r'{\o}','ß':r'{\ss}','ı':r'{\i}'}
accents={'\u0301':"'",'\u0300':chr(96),'\u0302':'^','\u0303':'~','\u0308':'"','\u030c':'v','\u030a':'r','\u0304':'=','\u0327':'c','\u0307':'.','\u030b':'H'}
def tex(s):
 out=''
 for c in s:
  if c in repl:out+=repl[c];continue
  n=unicodedata.normalize('NFD',c)
  if ord(c)>127 and len(n)==2 and n[1] in accents:
   out+='{\\'+accents[n[1]]+'{'+n[0]+'}}'
  else:out+=c
 return out
result='\n\n'.join(tex(entries[k].replace(r'\&amp;',r'\&')) for k in sorted(used))+'\n'
blocks=re.split(r'(?m)(?=^@)',result)
for i,b in enumerate(blocks):
 if b.startswith('@inproceedings'):
  b=re.sub(r'(?m)^\s*publisher\s*=.*\n','',b)
  if re.search(r'(?m)^\s*volume\s*=',b):
   b=re.sub(r'(?m)^\s*number\s*=.*\n','',b)
  blocks[i]=b
(source/'references.bib').write_text(''.join(blocks),encoding='utf-8')
print('Cited keys:',len(used),'duplicate entries:',len(conflicts))
with (ROOT/'data/bibliography_merge_notes.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['key','retained_file','other_file','action'])
 for k,a,b in conflicts:w.writerow([k,a,b,'retained first; review differences'])
