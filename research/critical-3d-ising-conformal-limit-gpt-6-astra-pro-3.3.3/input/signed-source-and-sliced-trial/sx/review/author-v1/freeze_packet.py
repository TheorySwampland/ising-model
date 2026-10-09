"""Freeze SX author packet. Metadata verification only, no mathematical test."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
BASE=Path(__file__).resolve().parent
def ident(b):
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
assert not (BASE/'freeze.json').exists(),'No mutation of a frozen packet.'
scope=json.loads((BASE/'sources-and-scope.json').read_text())
for r in scope['sources']:
 actual=ident((BASE/r['path']).read_bytes())
 assert all(actual[k]==r[k] for k in actual)
 assert (BASE/r['path']).read_bytes()==Path(r['original']).read_bytes()
main=BASE/'signed-source-budgets-and-countable-observers.md'
b=main.read_bytes();assert b.endswith(b'\n') and b.count(b'\r')==0
dump(BASE/'execution-receipt.json',{'metadata_python_successful_runs':2,
 'commands':['uv run --no-project python signed-source-extension-followup/prepare_sources.py',
             'uv run --no-project python signed-source-extension-followup/freeze_packet.py'],
 'mathematical_programs':0,'received_helpers_run':0,'new_primary_paper_queries':0,
 'remote_GETs_this_author_phase':0,'new_ancestor_review_votes':0,
 'source_objects_checked':len(scope['sources']),
 'bounded_text_search':'one head-limited/truncated local rg navigation; selected exact source passages subsequently read; no whole-repository absence claim',
 'all_original_sources_unchanged_at_seal':True})
objects=[]
for p in sorted(BASE.rglob('*')):
 if p.is_file():objects.append({'path':str(p.relative_to(BASE)),**ident(p.read_bytes())})
freeze={'schema':'SX-author-freeze-v1','unit':'Ising 3.3.3','author':'/root/new_unit_intake',
 'status':'AUTHOR_FROZEN_PENDING_COMPLETE_NONAUTHOR_REVIEW',
 'frozen_at':datetime.now(timezone.utc).isoformat(),
 'main':{'path':main.name,**ident(b)},'bound_count':len(objects),
 'packet_count':len(objects)+1,'mathematical_programs':0,'objects':objects}
dump(BASE/'freeze.json',freeze)
for r in objects:
 assert ident((BASE/r['path']).read_bytes())=={k:v for k,v in r.items() if k!='path'}
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'main':ident(b),
 'freeze':ident((BASE/'freeze.json').read_bytes()),'source_objects':len(scope['sources']),
 'metadata_python_successful_runs':2,'mathematical_programs':0,
 'all_bound_readback_exact':True},ensure_ascii=False,indent=2))
