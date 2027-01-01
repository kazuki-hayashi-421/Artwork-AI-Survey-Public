"""Map indexed abstracts and topical signals. Does not reproduce abstracts.
Run with --fetch to query OpenAlex. Raw abstracts are never written to the repository.
"""
import csv, json, re, sys, time, urllib.parse, urllib.request, urllib.error, unicodedata
from pathlib import Path
import tempfile
from difflib import SequenceMatcher
from datetime import datetime
ROOT=Path(__file__).resolve().parents[1]
def read(name):
    with (ROOT/'data'/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def norm(s):
    s=unicodedata.normalize('NFKD',s or '').casefold()
    return ' '.join(re.findall(r'\w+',s))
def doi(s):
    return re.sub(r'^https?://(?:dx\.)?doi\.org/','',(s or '').strip(),flags=re.I).lower()
def write(name,fields,rows):
    with (ROOT/'data'/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
groups=read('candidate_index.csv')
checks={r['candidate_group']:r for r in read('crossref_metadata_checks.csv')}
suggest={r['candidate_group']:r for r in read('suggested_identifier_checks.csv') if r['title_exact']=='True' and r['status']=='retrieved'}
patterns={
 'visual recognition':r'classification|recognition|attribution|style transfer|artist identification',
 'retrieval':r'retrieval|search engine|similarity search|image search',
 'language and text':r'caption|language model|textual|text mining|named entity|translation',
 'knowledge and provenance':r'knowledge graph|ontology|provenance|linked data|knowledge base|semantic web',
 'multimodal':r'multimodal|multi-modal|vision.language|image.text|cross.modal|visual.question',
 'generation':r'generat(?:e|ed|es|ion|ive)|large language model|chatgpt|gpt-4',
 'visitor interaction':r'visitor|user study|user studies|participants|interactive|interaction',
 'learning and education':r'educat|learning outcome|learning experience|pedagog|students',
 'curatorial work':r'curator|catalogu|catalogiz|catalogis|collection management',
 'accessibility':r'accessib|visually impaired|blind|disabil|inclusive',
 'embodiment and space':r'robot|embodi|augmented reality|virtual reality|spatial|situated',
 'evaluation':r'evaluat|experiment|benchmark|accuracy|usability|qualitative|survey',
 'cultural context':r'cultural|historical|heritage|museum|art histor',
 'rights and ethics':r'ethic|copyright|rights|bias|consent|privacy|decolon',
}
def request(url):
    for attempt in range(4):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'ArtworkSurveyResearch/1.0'})
            with urllib.request.urlopen(req,timeout=35) as resp:return json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code in (429,500,502,503,504) and attempt<3:time.sleep(2**attempt+1);continue
            raise
        except (OSError,ValueError):
            if attempt<3:time.sleep(2**attempt);continue
            raise
mapping={}
for g in groups:
    k=g['candidate_group']; c=checks.get(k,{}); s=suggest.get(k,{})
    d=doi(c.get('doi')) if c.get('title_match')=='exact title' else doi(s.get('identifier'))
    if d:mapping[k]=d
works={};logs=[]
if '--fetch' in sys.argv:
    unique=sorted(set(mapping.values()))
    for i in range(0,len(unique),40):
        batch=unique[i:i+40]
        query=urllib.parse.urlencode({'filter':'doi:'+'|'.join(batch),'per-page':50,'select':'id,doi,title,publication_year,primary_location,authorships,abstract_inverted_index'})
        url='https://api.openalex.org/works?'+query
        try:
            result=request(url)
            for w in result['results']:
                if w.get('doi'):works[doi(w['doi'])]=w
            logs.append({'batch':i//40+1,'requested':len(batch),'returned':len(result['results']),'status':'ok','request':url,'date':datetime.now().astimezone().isoformat()})
        except Exception as e:
            logs.append({'batch':i//40+1,'requested':len(batch),'returned':0,'status':str(e),'request':url,'date':datetime.now().astimezone().isoformat()})
        time.sleep(.2)
    write('openalex_query_log.csv',['batch','requested','returned','status','request','date'],logs)
    # Private, temporary source text for review, never included in the public artifacts.
    cache=(Path(tempfile.gettempdir()) / 'artwork_abstract_review.json')
    private={}
    for d,w in works.items():
        inv=w.get('abstract_inverted_index') or {}
        pos={n:word for word,ns in inv.items() for n in ns}
        private[d]=' '.join(pos[i] for i in sorted(pos))
    cache.write_text(json.dumps(private,ensure_ascii=False),encoding='utf-8')
    rows=[]
    for g in groups:
        k=g['candidate_group'];d=mapping.get(k,'');w=works.get(d,{})
        inv=w.get('abstract_inverted_index') or {}
        pos={n:word for word,ns in inv.items() for n in ns}
        abstract=' '.join(pos[i] for i in sorted(pos))
        flags=[name for name,pat in patterns.items() if re.search(pat,abstract,re.I)]
        title=w.get('title','') or ''
        sim=SequenceMatcher(None,norm(g['title']),norm(title)).ratio() if title else 0
        loc=w.get('primary_location') or {}
        authors='; '.join((a.get('author') or {}).get('display_name','') for a in (w.get('authorships') or []))
        rows.append({'candidate_group':k,'inherited_title':g['title'],'queried_doi':d,'openalex_id':w.get('id',''),'indexed_title':title,'indexed_authors':authors,'indexed_year':w.get('publication_year',''),'publisher_landing':loc.get('landing_page_url',''),'title_similarity':round(sim,3) if title else '', 'identity_status':('title exact; verify authors/version' if norm(title)==norm(g['title']) and title else 'title differs; review' if title else 'no indexed match / not queried'), 'abstract_status':('indexed abstract available' if inv else 'unavailable'), 'abstract_topic_signals':'; '.join(flags) if sim>=.95 else '', 'coding_basis':'automatic keyword signals in indexed abstract; not findings'})
    fields=list(rows[0])
    write('expanded_abstract_map.csv',fields,rows)
    print('groups',len(rows),'indexed',sum(bool(r['openalex_id']) for r in rows),'abstracts',sum(r['abstract_status']=='indexed abstract available' for r in rows),'title_match>=.95',sum(isinstance(r['title_similarity'],float) and r['title_similarity']>=.95 for r in rows))
else:
    print('Use --fetch to refresh indexed evidence signals')
