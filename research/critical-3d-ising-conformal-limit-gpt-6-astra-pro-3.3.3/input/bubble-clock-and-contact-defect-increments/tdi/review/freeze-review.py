from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
R=Path('/workspace/scratch/028fc82c1e64')
D=R/'theta-defect-drift-continuation-review'
def ident(b):
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def enc(x):return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
assert not (D/'freeze.json').exists()
v=json.loads((D/'reception-verification.json').read_bytes())
assert v['source_packet_files']==90 and v['all_original_inventory_and_identities_exact']
for p in v['packets']:
 S=Path(p['source']);A=D/p['target'];names={x['path'] for x in p['objects']}
 assert {q.relative_to(S).as_posix() for q in S.rglob('*') if q.is_file()}==names
 assert {q.relative_to(A).as_posix() for q in A.rglob('*') if q.is_file()}==names
 for x in p['objects']:
  a=(S/x['path']).read_bytes();b=(A/x['path']).read_bytes()
  assert a==b and ident(a)=={k:x[k] for k in ident(b'')}
scope=json.loads((D/'read-scope.json').read_bytes())
assert scope['old_preparation_fresh_distinct_LF']+scope['later_distinct_previously_unread_GW_LF']==scope['final_distinct_old_fresh_LF']
assert scope['final_distinct_old_fresh_LF']+scope['final_disjoint_old_retained_LF']==scope['final_distinct_old_inspected_LF']
assert scope['old_preparation_GW_copied_unread_LF']-scope['later_distinct_previously_unread_GW_LF']==scope['remaining_copied_unread']['LF']
assert sum(b-a+1 for a,b in scope['later_actual_GW_main_ranges'])==scope['later_actual_GW_display_LF']
main=D/'review-bubble-scale-clock-and-defect-increments.md'
assert main.read_bytes().count(b'\r')==0
objects=[dict(path=p.relative_to(D).as_posix(),**ident(p.read_bytes())) for p in sorted(D.rglob('*')) if p.is_file()]
assert len(objects)==97
freeze=dict(unit='Ising 3.3.3',reviewer='root',author='new_unit_intake',
 candidate='TDI-v2',verdict='PASS after one resolved mandatory missing addition operator in v1 TDI16',
 complete_review_votes=1,ancestor_new_votes=0,mandatory_v1_corrections=1,resolved_v2_corrections=1,
 unresolved_corrections=0,new_author_proof_contribution=False,complete_main_LF_each_version=202,complete_request_items=10,
 source_archive_files=90,total_files_including_freeze=98,bound_objects=97,
 original_author_and_preparation_edits=0,
 reviewer_selfwritten_uv_metadata_operations=2,independent_preparation_uv_metadata_operations=2,
 mathematical_programs=0,received_helpers_executed=0,new_remote_GETs=0,new_external_primary_requests=0,
 frozen_at=datetime.now(timezone.utc).isoformat(),objects=objects,self_digest_excluded=True,
 original_goal='OPEN')
(D/'freeze.json').write_bytes(enc(freeze))
for x in objects:
 assert ident((D/x['path']).read_bytes())=={k:x[k] for k in ident(b'')}
print(json.dumps(dict(files=98,bound=97,main=ident(main.read_bytes()),freeze=ident((D/'freeze.json').read_bytes()),verdict=freeze['verdict'],original_files_unchanged=90,mathematical_programs=0)))
