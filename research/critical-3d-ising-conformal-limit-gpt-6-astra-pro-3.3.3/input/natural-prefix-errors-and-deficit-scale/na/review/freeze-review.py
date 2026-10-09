from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
R=Path('/workspace/scratch/028fc82c1e64');D=R/'natural-prefix-approximation-continuation-review'
def ident(b):
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def enc(o):return (json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode()
assert not (D/'freeze.json').exists()
v=json.loads((D/'reception-verification.json').read_bytes())
for packet in v['packets']:
 S=Path(packet['source']);A=D/packet['target']
 assert ident((S/'freeze.json').read_bytes())==packet['freeze']
 expected={x['path']:x for x in packet['objects']}
 for B in [S,A]:
  files={p.relative_to(B).as_posix():p for p in B.rglob('*') if p.is_file()}
  assert set(files)==set(expected)
  for name,p in files.items():assert ident(p.read_bytes())=={k:expected[name][k] for k in ident(b'')}
  for name,p in files.items():assert p.read_bytes()==(S/name).read_bytes()
scope=json.loads((D/'read-scope.json').read_bytes())
assert scope['mandatory_corrections']==0 and scope['new_complete_review_votes']==1
assert scope['combined_distinct_actual_fresh_LF']==1810 and scope['review_reread_LF']==243
main=D/'review-local-natural-prefix-error-and-deficit-scale.md'
assert b'PASS for unchanged NA-v1' in main.read_bytes()
objects=[dict(path=p.relative_to(D).as_posix(),**ident(p.read_bytes())) for p in sorted(D.rglob('*')) if p.is_file()]
assert len(objects)==62,len(objects)
f=dict(schema='NA-v1-complete-nonauthor-review',unit='Ising 3.3.3',reviewer='root',author='foundation_audit',verdict='PASS unchanged NA-v1',mandatory_mathematical_corrections=0,mandatory_scope_limit_or_attribution_corrections=0,new_complete_review_votes=1,new_ancestor_votes=0,root_new_author_proof_contribution=False,created_utc=datetime.now(timezone.utc).isoformat(),objects=objects,bound_count=len(objects),total_file_count=len(objects)+1,author_original_files=32,independent_preparation_original_files=23,all_originals_unchanged=True,mathematical_programs=0,received_helpers_executed=0,review_self_written_uv_metadata_successes=2,separate_preparation_uv_metadata_successes=1,actual_source_reading=scope)
(D/'freeze.json').write_bytes(enc(f))
for o in objects:assert ident((D/o['path']).read_bytes())=={k:o[k] for k in ident(b'')}
print(json.dumps(dict(files=len(objects)+1,bound=len(objects),verdict=f['verdict'],main=ident(main.read_bytes()),freeze=ident((D/'freeze.json').read_bytes()),all_original_files_exact=True,math_programs=0,review_uv_metadata_successes=2)))
