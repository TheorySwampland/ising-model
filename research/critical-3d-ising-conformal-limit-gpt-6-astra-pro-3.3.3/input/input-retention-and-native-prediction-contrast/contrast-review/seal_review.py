from pathlib import Path
import hashlib,json
B=Path('/workspace/scratch/028fc82c1e64');D=Path(__file__).resolve().parent
assert not (D/'freeze.json').exists()
def ident(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
packets=[
 ('author','minimal-source-hit-native-information-followup','dd7f49dbf1ee0d972527640ecc207385273931604f66fcc7f809f5ddcf4f3b3e',33),
 ('handoff','native-interface-checkpoint-review-handoff','5e09e946224175067e3b2ece5b99bb2562ddf70663b4264a7294d3b77b85e425',5),
 ('independent-preparation','native-interface-checkpoint-review/source-preparation','1c32b65139721853556577d44ec8ffc6c01a845774b0741d7c1d5fdd632c02c8',21)]
evidence=[]
for outname,rel,sha,count in packets:
 p=B/rel;assert ident(p/'freeze.json')['sha256']==sha
 f=json.loads((p/'freeze.json').read_text());items=f.get('files',f.get('objects'))
 assert items is not None
 expected={r['path'] for r in items}|{'freeze.json'}
 actual={str(q.relative_to(p)) for q in p.rglob('*') if q.is_file()}
 assert expected==actual and len(actual)==count,(rel,expected^actual)
 for r in items:
  got=ident(p/r['path'])
  assert all(got[k]==r[k] for k in ('bytes','LF','CR','sha256','git_blob')),r['path']
 for q in sorted(p.rglob('*')):
  if q.is_file():
   dest=D/outname/q.relative_to(p);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(q.read_bytes());assert ident(dest)==ident(q)
 evidence.append(dict(packet=rel,copy_root=outname,total_files=count,freeze=ident(p/'freeze.json'),all_identity_and_inventory_checks_pass=True))
main=B/'minimal-source-hit-native-information-followup/conditional-completion-and-unpaid-prediction-contrast.md'
assert ident(main)['sha256']=='5f5b127e8b9d82972e53cb8f3fa684f20477fc88c52a360e7988698e298be653'
(D/'identity-evidence.json').write_text(json.dumps(dict(verdict='PASS as unresolved bounded checkpoint',mandatory=0,outstanding=0,main=ident(main),packets=evidence,
 original_packets_unchanged=True,new_ancestor_votes=0),ensure_ascii=False,indent=2)+'\n')
(D/'reading-and-proof-scope.json').write_text(json.dumps(dict(reviewer='/root/new_unit_intake',old_roles=['LH author','NPF author','other separately recorded old author/reviewer roles'],
 prior_preparation_fresh_LF=1252,prior_preparation_retained_LF=530,formal_candidate_complete_LF=91,formal_request_complete=True,
 formal_additional_selected_old_sources=[
 dict(path='author/source-supplement/sources/NA.md',fresh_ranges=[[1,5],[168,201]],fresh_LF=39,scope='deduplication/limits, not new full main/review adoption'),
 dict(path='author/source-supplement/sources/SSW.md',fresh_ranges=[[215,277]],fresh_LF=63,scope='unchanged horizon and retained residual')],
 formal_ledgers_full=['author/research-ledger.md','author/execution.json','author/source-preparation/preparation.md','author/source-supplement/identities-and-reading.json','handoff/handoff-identities-and-execution.json'],
 not_claimed_new_full_read=['CS','NA entire main or review','SSW entire main or review','copied author-only source bodies outside listed scopes','any primary ancestry'],
 checked_statements=['C1','C2','C3','C4','C5','C6','C7','C8','all prose/limits','all ten review requests'],
 proof_method='independent analytic reconstruction, no mathematical program',new_proof_or_revision_contribution=False),ensure_ascii=False,indent=2)+'\n')
(D/'execution.json').write_text(json.dumps(dict(math_programs=0,received_helpers=0,GET=0,new_primary=0,formal_selfwritten_uv_metadata_success=1,
 formal_selfwritten_uv_metadata_failure=0,preparation_selfwritten_uv_metadata_success=1,current_navigation_failures=0,current_display_truncations=0,
 inherited_author_failures_not_reviewer_execution=True,new_checkpoint_review_votes=1,new_ancestor_votes=0),indent=2)+'\n')
files=[dict(path=str(p.relative_to(D)),**ident(p)) for p in sorted(D.rglob('*')) if p.is_file()]
(D/'freeze.json').write_text(json.dumps(dict(verdict='PASS as explicitly unresolved bounded checkpoint',mandatory=0,outstanding=0,bound_count=len(files),files=files),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(total_files=len(files)+1,bound=len(files),review=ident(D/'review-conditional-completion-and-unpaid-prediction-contrast.md'),freeze=ident(D/'freeze.json')),ensure_ascii=False))
