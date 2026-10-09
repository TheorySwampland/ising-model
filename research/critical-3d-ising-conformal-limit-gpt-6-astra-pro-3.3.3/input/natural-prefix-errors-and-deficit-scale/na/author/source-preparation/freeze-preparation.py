from pathlib import Path
import hashlib,json
BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'natural-prefix-approximation-followup/source-preparation'
assert not (OUT/'freeze.json').exists()
def ident(b):
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def put(p,b):
 p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists();p.write_bytes(b)
def js(p,v):put(p,(json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
nfk=BASE/'own-natural-fk-prefix-intake'
old=BASE/'bounded-window-ui-review/source-preparation'
groups=[(nfk,['NFK','NFK-review']),(old,['WS','WS-review','GW','GW-review'])]
rows=[]
ranges={'NFK':{'retained':[[1,246]]},'NFK-review':{'retained':[[1,108]]},'WS':{'fresh':[[1,210]]},'WS-review':{'fresh':[[1,104]]},'GW':{'fresh':[[1,110]]},'GW-review':{'fresh':[[1,125]]}}
for directory,names in groups:
 f=json.loads((directory/'freeze.json').read_bytes()); members={x['path']:x for x in f['objects']}
 for name in names:
  rel='sources/'+name+'.md';b=(directory/rel).read_bytes();i=ident(b);o=members[rel]
  for k in ['bytes','sha256','git_blob']:assert i[k]==o[k]
  assert i['LF']==o.get('LF',o.get('lf'))
  put(OUT/rel,b);rows.append({'key':name,'origin':str(directory/rel),'copy':rel,**i,'ranges':ranges[name],'scope':'only the explicit ranges; full copy is not full reading'})
bindings=[(nfk/'freeze.json','NFK-intake-freeze.json'),(nfk/'acquisition-identities.json','NFK-acquisition-identities.json'),(old/'freeze.json','WS-GW-prior-freeze.json'),(old/'source-ledger.json','WS-GW-prior-source-ledger.json')]
for src,name in bindings:put(OUT/'bindings'/name,src.read_bytes())
js(OUT/'source-identities.json',{'sources':rows,'fresh_complete_LF':314,'fresh_selected_LF':235,'retained_complete_LF':354,'new_review_votes':0,'new_remote_GETs':0})
js(OUT/'verification.json',{'status':'PASS old-source preparation','source_objects':6,'binding_objects':4,'fresh_LF':549,'retained_LF':354,'mathematical_programs':0,'received_helpers':0,'selfwritten_uv_metadata_runs':1,'source_navigation_failure':'source-identities.json absent at old prep; actual source-ledger.json located','new_candidate_formulas_sent_to_root':False,'old_objects_modified':False})
objects=[{'path':str(p.relative_to(OUT)),**ident(p.read_bytes())} for p in sorted(OUT.rglob('*')) if p.is_file()]
assert len(objects)==14
js(OUT/'freeze.json',{'schema':'natural-prefix-approximation-old-source-preparation-v1','bound_count':14,'total_files':15,'new_review_votes':0,'objects':objects})
for row in rows:assert ident(Path(row['origin']).read_bytes())=={k:row[k] for k in ['bytes','LF','CR','sha256','git_blob']}
print(json.dumps({'files':15,'bound':14,'main':ident((OUT/'source-preparation.md').read_bytes()),'freeze':ident((OUT/'freeze.json').read_bytes())},indent=2))
