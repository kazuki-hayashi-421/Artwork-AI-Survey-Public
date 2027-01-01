"""Build an illustrative, nonrepresentative matrix of cited studies and purposes."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
# Capability, purpose, evidence connection, evaluation unit, scope.
rows=[
 ('lecoutre2017style','style classification','catalogue organization','image to style label','image classification','dataset labels'),
 ('khan2021ukiyo','artist, era and date prediction','collection analysis','print image to labels','task-specific prediction','ukiyo-e image set'),
 ('fouhey2016shape','shape attributes','form comparison','image to shape attribute','attribute prediction','visibility depends on view'),
 ('castellano2022artgraph','attribute prediction','collection description','image and graph embeddings','prediction benchmark','graph and image inputs'),
 ('ref06','visual question answering','question answering','image and structured records','question accuracy','benchmark construction'),
 ('ref08','chain-based question answering','contextual explanation','image, title and supporting chain','answer exact match','gold chain changes inputs'),
 ('ref09','knowledge graph completion','record enrichment','graph, text and image','completion and diagnostics','leakage controls matter'),
 ('sartini2023icon','interpretation representation','scholarly annotation','ontology and assertions','competency questions','conceptual representation'),
 ('atlasC1dad5c84bab9fe','multi-intent search','collection exploration','collection evidence and query','automated answer judging','question-level benchmark'),
 ('atlasC044a66f81e0acc','planned evidence retrieval','artwork explanation','retrieved evidence and question','benchmark and grounding','task-specific comparison'),
 ('atlasC7e72c00d7a949b','caption annotation','description development','image and descriptions','caption dataset assessment','multiple references per image'),
 ('atlasC855f715bdf92dd','label retrieval','art-historical indexing','image or text to definitions','retrieval benchmark','Iconclass definitions'),
 ('castellotti2023','label reading','art appreciation','descriptive and essential labels','viewing and self-report','museum study without AI'),
 ('martins2026gazes','gaze comparison','museum learning','works and exhibition context','gaze and learning measures','student sample'),
 ('rector2017eyesfree','proxemic description','accessible exploration','proximity and audio','participant preference and interview','laboratory comparison'),
 ('aoki2002sotto','shared audio','social interpretation','paired guide audio','interviews and interaction analysis','historic-house visits'),
 ('pitsch2014','spatial reference','locate an exhibit','robot gesture and speech','visitor orientation episodes','repair affects success'),
 ('cavazos2021','touch and audio','accessible exploration','tactile representation and audio','participant comparison','conditions differ in multiple features'),
 ('asakawa2019independent','navigation and description','independent access','location and orientation cues','route-following study','closed museum setting'),
 ('schaffer2024','conversational response','museum information','questions and guide responses','field interaction and ratings','self-selected input modes'),
 ('tue2026','conversational guidance','artwork exploration','dialogue and AR artworks','exploratory visitor study','limited field sample'),
 ('liu2026artiq','question routing','artist participation','questions and artist escalation','routing and visitor responses','four-gallery deployment'),
 ('candC0afa7c1839f5fa','guide generation','visitor-specific interpretation','artwork context and visitor categories','content preferences and expert review','three artworks'),
 ('kisida2016','museum education','critical interpretation','visit and educational program','coded responses to unfamiliar works','multi-component intervention'),
]
# Selected examples are descriptive, not an estimate of the field.
with (R/'data/representative_evidence_matrix.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['citation_key','capability_or_activity','human_purpose','evidence_connection','evaluation_unit','scope']);w.writerows(rows)
keys={r['key'] for r in csv.DictReader((R/'data/manuscript_source_map.csv').open(encoding='utf-8'))}
missing=[r[0] for r in rows if r[0] not in keys]
if missing:raise SystemExit('Uncited keys: '+str(missing))
print('Illustrative source rows',len(rows))
