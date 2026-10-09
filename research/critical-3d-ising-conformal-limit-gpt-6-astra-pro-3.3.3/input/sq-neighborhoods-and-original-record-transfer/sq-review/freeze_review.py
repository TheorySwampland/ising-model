from pathlib import Path
import hashlib,json

B=Path('/workspace/scratch/028fc82c1e64')
D=Path(__file__).resolve().parent
assert not (D/'freeze.json').exists()
def ident(x):
    return dict(bytes=len(x),LF=x.count(b'\n'),CR=x.count(b'\r'),sha256=hashlib.sha256(x).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest())
audit=json.loads((D/'initial-identity-audit.json').read_text())
copies=[]
for prefix,packet in zip(['author-v1','independent-source-preparation'],audit['packets']):
    original=B/packet['folder']
    assert ident((original/'freeze.json').read_bytes())==packet['freeze']
    expected={r['path'] for r in packet['verified']}|{'freeze.json'}
    assert {str(p.relative_to(original)) for p in original.rglob('*') if p.is_file()}==expected
    for row in packet['verified']+[dict(path='freeze.json',**packet['freeze'])]:
        data=(original/row['path']).read_bytes()
        assert ident(data)=={k:v for k,v in row.items() if k!='path'}
        target=D/prefix/row['path']
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(data)
        assert target.read_bytes()==data
    copies.append(dict(original=str(original),copy=prefix,objects=len(expected),original_inventory_and_all_bytes_unchanged=True))
scope=dict(verdict='PASS',candidate='SQE-v1',new_candidate_review_votes=1,ancestor_votes=0,mandatory_corrections=0,unresolved_mandatory=0,read_scope=dict(candidate_full_LF=[1,145],all_numbered='SQE1-SQE12',all_prose_and_limits=True,review_request_all_ten=True,role_and_execution_ledger='full',source_scope_summary='full',author_old_preparation_and_supplement='full',independent_preparation=dict(old_bodies=18,fresh_LF=3790,retained_disjoint_LF=727,GW_not_read_ranges=[[521,649]],freeze_sha256='7838ca01650a69dcf9b308264c75bd500d9d60f324a973135572b70072524b9a'),review_phase_old_selected_rereads=dict(SNC=[[132,177]],SMC=[[1,125]],PRF=[[78,153]],note='all ranges overlap prior covered old bodies; no extra distinct ancestor coverage claimed'),rg_excerpts='navigation and exact-contract checks only, not additional full reading',primary_new_reads=0,SRP_read=False),roles=dict(reviewer='new_unit_intake',candidate_author='transport_review',reviewer_prior_roles=['RF author','LH author','NPF author','PRF reviewer','SNC reviewer'],reviewer_candidate_proof_contribution=False,root_candidate_proof_contribution='none recorded; root saw author announcement and is not counted as candidate-before-exposure reviewer'),execution=dict(math_programs=0,received_helpers=0,new_GET=0,new_primary_requests=0,review_uv_metadata_successes=2,review_uv_metadata_failures=0,review_failed_shell_path_lookups=1,failed_lookup='author-source-and-execution-ledger.md absent; actual separate author-roles-and-sequence.json and execution-ledger.json then located and fully read',prep_uv_metadata_successes_separate=1,prep_failed_shell_path_lookups_separate=1),original_preservation=copies,original_goal='OPEN')
(D/'review-scope-and-preservation.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2)+'\n')
files=[dict(path=str(p.relative_to(D)),**ident(p.read_bytes())) for p in sorted(D.rglob('*')) if p.is_file()]
freeze=dict(packet='Complete nonauthor review of SQE-v1',verdict='PASS',bound_count=len(files),objects=files)
(D/'freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
for row in files: assert ident((D/row['path']).read_bytes())=={k:v for k,v in row.items() if k!='path'}
print(json.dumps(dict(files=len(files)+1,bound=len(files),main=ident((D/'review-original-sq-neighborhoods-and-existing-record-scales.md').read_bytes()),freeze=ident((D/'freeze.json').read_bytes()),copied_old_objects=sum(x['objects'] for x in copies),review_uv_metadata_successes=2,math_programs=0),indent=2))
