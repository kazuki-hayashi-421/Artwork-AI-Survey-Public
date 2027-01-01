"""Index topic mentions in accessible Crossref abstracts. Never store abstract text."""
import csv,json,re,urllib.request,urllib.parse,html,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
ROOT=Path(__file__).resolve().parents[1]
def read(n):
 with (ROOT/'data'/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
terms={
 'recognition':r'classif|recognit|attribution',
 'retrieval':r'retriev|recommend|similarity',
 'description_qa':r'caption|question.answer|visual qa|vqa|description',
 'knowledge':r'provenance|knowledge graph|knowledge.base|ontology|historical',
 'language_models':r'language model|llm|vision.language|generative',
 'interaction':r'interact|conversat|dialogue|chatbot',
 'education':r'educat|learn|teaching|pedagog',
 'accessibility':r'accessib|blind|visually impaired|tactile|disabil',
 'embodiment':r'robot|embodied|spatial|virtual reality|augmented reality|3d',
 'professional':r'curator|catalogu|conservat|museum professional',
 'human_evaluation':r'participant|visitor stud|user stud|interview|questionnaire',
 'cultural_context':r'cultural|religio|buddhis|ukiyo|chinese|japanese|indigenous'
}
def lookup(r):
 result={'candidate_group':r['candidate_group'],'doi':r['doi'],'abstract_status':'not queried: identity unresolved',
         'source':'','coding':'automatic term mentions; not study findings'}
 signals=''
 if r['title_match']=='exact title' and r['doi'].startswith('10.'):
  url='https://api.crossref.org/works/'+urllib.parse.quote(r['doi'],safe='')
  result['source']=url
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'ArtworkSurveyResearch/1.0','Accept':'application/json'})
   with urllib.request.urlopen(req,timeout=20) as f:m=json.load(f)['message']
   text=html.unescape(re.sub(r'<[^>]+>',' ',m.get('abstract',''))).strip().lower()
   if text:
    result['abstract_status']='registry abstract available'
    signals=';'.join(k for k,p in terms.items() if re.search(p,text))
   else:result['abstract_status']='registry has no abstract'
  except (OSError,ValueError,KeyError):result['abstract_status']='request failed'
 result['abstract_term_flags']=signals
 return result
with ThreadPoolExecutor(max_workers=4) as pool:out=list(pool.map(lookup,read('crossref_metadata_checks.csv')))
with (ROOT/'data/abstract_signal_index.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
print('Indexed',len(out),'groups; abstract available:',sum(r['abstract_status']=='registry abstract available' for r in out))
