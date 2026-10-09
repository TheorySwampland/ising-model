from pathlib import Path
import hashlib,json
B=Path('/workspace/scratch/028fc82c1e64')
O=B/'fixed-mark-natural-kernel-followup'

def ident(p):
 b=Path(p).read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def put(p,v):
 assert not p.exists(),str(p)
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')

def cp(s,d):
 assert not d.exists(),str(d)
 d.parent.mkdir(parents=True,exist_ok=True)
 d.write_bytes(s.read_bytes());assert ident(s)==ident(d)
 return ident(d)

def verify_freeze(folder, expected):
 f=folder/'freeze.json'
 assert ident(f)['sha256']==expected
 x=json.loads(f.read_text())
 for r in x['objects']:
  got=ident(folder/r['path'])
  for k in got:
   assert r[k]==got[k],(folder,r['path'],k)
 return len(x['objects'])+1

assert not (O/'freeze.json').exists()
prep_count=verify_freeze(O/'source-preparation','bf53976188581367ab5a3105e7a4b7ba178bc11a7201f3c99f6f19cbd447dfdb')
na_count=verify_freeze(B/'natural-prefix-approximation-followup','f11bf40f136d7a7ca12321729cafaf3ee12aa4c62b380ed9a7ebd674d06a5b1c')
assert prep_count==12 and na_count==32

specs=[
 ('PCC','proper-q-root-moment-followup/sources/PCC.md',[[1,150]],[], 'PCC1-3 actual complete/source-normalized terminal probability and UI; later selected text context only'),
 ('PCC-review','proper-q-root-moment-followup/sources/PCC-review.md',[[1,77]],[], 'explicit finite-lifetime versus local-martingale distinction and inherited proper law'),
 ('NA','natural-prefix-approximation-followup/local-natural-prefix-error-and-deficit-scale.md',[],[[1,201]],'own prior main retained complete; NA13-15 and positive full-input extension adopted after late independent PASS'),
 ('NA-review','natural-prefix-approximation-continuation-review/review-local-natural-prefix-error-and-deficit-scale.md',[[1,107]],[],'complete actual nonauthor review read after receipt of PASS during this task'),
 ('WS','natural-prefix-approximation-followup/source-preparation/sources/WS.md',[],[[1,210]],'all-real original full Gaussian V comparison; retained prior whole reading'),
 ('WS-review','natural-prefix-approximation-followup/source-preparation/sources/WS-review.md',[],[[1,104]],'retained complete review'),
 ('GW','natural-prefix-approximation-followup/source-preparation/sources/GW.md',[],[[1,110]],'only retained selected full-label fourth sign/normalization and initial all-real setup'),
 ('GW-review','natural-prefix-approximation-followup/source-preparation/sources/GW-review.md',[],[[1,125]],'retained selected review only')]
rows=[]
for key,rel,fresh,retained,scope in specs:
 info=cp(B/rel,O/'sources'/f'{key}.md')
 rows.append(dict(key=key,original=str(B/rel),copy=f'sources/{key}.md',**info,fresh=fresh,retained=retained,scope=scope))

bindings=[('proper-q-root-moment-followup/freeze.json','PCC-prior-author-freeze.json'),('proper-q-root-moment-followup/source-identities-and-reading.json','PCC-prior-identities.json'),('natural-prefix-approximation-followup/freeze.json','NA-author-freeze.json'),('natural-prefix-approximation-continuation-review/freeze.json','NA-review-freeze.json')]
for rel,name in bindings:cp(B/rel,O/'bindings'/name)

pcc_freeze=json.loads((O/'bindings/PCC-prior-author-freeze.json').read_text())
for key in ('PCC','PCC-review'):
 r=next(x for x in rows if x['key']==key)
 found=next(x for x in pcc_freeze['objects'] if x['path']==f'sources/{key}.md')
 assert found['sha256']==r['sha256'] and found['git_blob']==r['git_blob']
na_review_freeze=json.loads((O/'bindings/NA-review-freeze.json').read_text())
r=next(x for x in rows if x['key']=='NA-review')
found=next(x for x in na_review_freeze['objects'] if x['path']=='review-local-natural-prefix-error-and-deficit-scale.md')
assert r['sha256']==found['sha256'] and r['git_blob']==found['git_blob']
assert r['sha256']=='477c4efb9c3ffd0f61750f5096123ede2711a7fdd4e49c315a651bb4c6f63d44'

old=json.loads((O/'source-preparation/source-identities.json').read_text())['sources']
for x in old:
 x=dict(x);x['copy']='source-preparation/'+x['copy'];rows.append(x)
fresh=sum(sum(b-a+1 for a,b in x.get('fresh',[])) for x in rows)
retained=sum(sum(b-a+1 for a,b in x.get('retained',[])) for x in rows)
assert fresh==812 and retained==926,(fresh,retained)
put(O/'source-ledger.json',dict(schema='FKM-v1-source-scope',sources=rows,fresh_distinct_LF=fresh,retained_disjoint_LF=retained,
  reading_note='Source-prep fresh478/retained176 remains unchanged; later fresh PCC150 + PCC-review77 + NA-review107. NA main201 retained own authorship; WS314/GW235 retained prior read ranges. Copied unread remainders are not counted.',
  author='foundation_audit',root_proof_steps=0,new_ancestor_review_votes=0,
  reviewer_preparation_notice=dict(path='fixed-mark-natural-kernel-review/source-preparation',freeze_sha256='8d71cecb947a21b49f2ba8c4d738034a4e1583fbd405350cbcdd07d683d0b558',status='notice only; author did not read reviewer prep or supply new proof before its freeze'),
  external_primary_fetches=0,new_remote_GETs=0,actor_boundary='No cross-thread identity assumption from equal actor labels.'))

main=O/'whole-record-natural-input-deficiency.md'
text=main.read_text();assert ident(main)['CR']==0
for n in range(1,17):assert text.count('\\tag{FKM'+str(n)+'}')==1,n
assert 'OPEN' in text and 'MPK' in text
put(O/'identity-verification.json',dict(status='PASS exact-copy metadata only; no mathematical program',
  original_author_source_prep_files_verified=prep_count,original_NA_author_files_verified=na_count,
  PCC_source_objects_bound_to_original_freeze=2,NA_review_object_bound_to_actual_review_freeze=True,
  source_files_copied_exactly=len(specs),mathematical_programs=0,received_helper_executions=0,
  self_written_uv_metadata_runs=2,remote_or_repository_mutations=0,old_frozen_mutations=0,
  display_issue='initial aggregate truncation resolved by explicit bounded rereading; no missing LF counted',new_review_votes=0))
objects=[dict(path=str(p.relative_to(O)),**ident(p)) for p in sorted(O.rglob('*')) if p.is_file()]
put(O/'freeze.json',dict(schema='FKM-author-freeze-v1',status='author frozen; complete nonauthor review required',unit='Ising 3.3.3',author='foundation_audit',root_proof_contributions=0,bound_count=len(objects),total_files=len(objects)+1,objects=objects))
for x in objects:assert ident(O/x['path'])['sha256']==x['sha256']
print(json.dumps(dict(main=ident(main),freeze=ident(O/'freeze.json'),total_files=len(objects)+1,bound_count=len(objects)),indent=2))
