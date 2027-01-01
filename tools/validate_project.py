"""Run offline integrity checks and write a reproducible project QA report."""
import csv,re,json,collections
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def read(n):
 with (R/'data'/n).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def normdoi(d):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',(d or '').strip(),flags=re.I).lower()
bib=(R/'manuscript/references.bib').read_text()
starts=list(re.finditer(r'(?m)^@\w+\s*\{\s*([^,\s]+)\s*,',bib))
keys=[m[1] for m in starts]
doi_keys=collections.defaultdict(list)
for i,m in enumerate(starts):
 block=bib[m.end():starts[i+1].start() if i+1<len(starts) else len(bib)]
 d=re.search(r'(?im)^\s*doi\s*=\s*\{([^}]+)\}',block)
 if d:doi_keys[normdoi(d[1])].append(m[1])
texfiles=[R/'manuscript/main.tex',*sorted((R/'manuscript/sections').glob('*.tex'))]
text='\n'.join(p.read_text() for p in texfiles)
used={k.strip() for group in re.findall(r'\\cite\w*\s*\{([^}]+)\}',text) for k in group.split(',')}
labels=set(re.findall(r'\\label\{([^}]+)\}',text))
refs=set(re.findall(r'\\(?:ref|eqref|pageref)\{([^}]+)\}',text))
seen=set()
missing_inputs=[]
def visit(path):
 path=path.resolve()
 if path in seen:return
 seen.add(path)
 for target in re.findall(r'\\input\{([^}]+)\}',path.read_text()):
  child=R/'manuscript'/(target if target.endswith('.tex') else target+'.tex')
  if child.exists():visit(child)
  else:missing_inputs.append(target)
visit(R/'manuscript/main.tex')
figure_labels={x for x in labels if x.startswith(('fig:','tab:'))}
atlas=read('evidence_atlas.csv');groups=[r['candidate_group'] for r in atlas]
issues={
 'duplicate_bib_keys':[k for k,v in collections.Counter(keys).items() if v>1],
 'duplicate_dois':{k:v for k,v in doi_keys.items() if len(v)>1},
 'undefined_citations':sorted(used-set(keys)), 'unused_bib_keys':sorted(set(keys)-used),
 'undefined_references':sorted(refs-labels),
 'missing_inputs':missing_inputs,
 'unreachable_section_files':[p.name for p in (R/'manuscript/sections').glob('*.tex') if p.resolve() not in seen],
 'unreferenced_figures_tables':sorted(figure_labels-refs),
 'duplicate_candidate_groups':[k for k,v in collections.Counter(groups).items() if v>1],
 'placeholder_markers':[(p.name,t) for p in texfiles for t in ('TODO','FIXME','TBD') if t in p.read_text()],
}
report={'candidate_groups':len(groups),'cited_keys':len(used),'bibliography_entries':len(keys),
 'section_files':len([p for p in texfiles if re.fullmatch(r'\d\d\.tex',p.name)]),
 'atlas_indexed_groups':sum(bool(r['openalex_id']) for r in atlas),
 'atlas_abstract_groups':sum(r['abstract_available']=='True' for r in atlas),
 'checks':issues,'scope':'Offline structural checks only. Source support and submission readiness require separate review.'}
(R/'data/project_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
