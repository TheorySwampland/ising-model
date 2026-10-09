from pathlib import Path
import hashlib,json
BASE=Path('/workspace/scratch/028fc82c1e64'); OUT=BASE/'own132-completed-clock-intake'
def pin(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
spec={
'source-identities.json':['schema','unit','batch','chronology','canonical_maps','root_reading_scope','role_and_credit','accepted_scope','unpaid','execution','self_identity'],
'author-metadata.json':['sole_new_proof_author','candidate','status','prepared_actual_utc','actual_main_create_utc','main','formation','independence','execution','freeze_plan','source_snapshot','frozen_NWA_input','reading_scope'],
'review-metadata.json':['reviewer','subject_author','subject','verdict','prepared_actual_utc','review_main','author_pair','exposure_and_reading','independence','accepted_scope','not_proved','postfreeze_administrative_notice','identity_protocol','execution','freeze_plan'],
'publication-manifest.json':['schema','batch','prepared_after_full_orphan_readback_utc','expected_parent','base_tree','base_entries','base_tree_truncated','proofs','raw_identities','canonical_maps','source_scope','execution','publication_status']}
projection={}
for name,keys in spec.items():
 data=json.loads((OUT/'sources'/name).read_text());projection[name]={k:data[k] for k in keys}
 if name=='author-metadata.json':
  projection[name]['published_source_rows_selected']=[{k:row.get(k) for k in ['id','path','blob_sha','bytes','LF','role','scope']} for row in data['published_source_rows']]
(OUT/'metadata-projections.json').write_text(json.dumps(projection,ensure_ascii=False,indent=2)+'\n')
ids=json.loads((OUT/'source-bindings.json').read_text())
for row in ids['objects']:
 assert all(pin(OUT/row['local_path'])[k]==row[k] for k in ['bytes','LF','CR','sha256','git_blob'])
maps=projection['source-identities.json']['canonical_maps']
prefix=maps[0]['prefix_exact'].encode()
assert len(prefix)==321 and prefix.count(b'\n')==2
assert (OUT/'sources/main.md').read_bytes()==prefix+(OUT/'sources/author-main.md').read_bytes()
assert (OUT/'sources/review.md').read_bytes()==(OUT/'sources/review-main.md').read_bytes()
by_blob={r['git_blob']:r for r in ids['objects']}
manifest=projection['publication-manifest.json']
for row in manifest['raw_identities']:
 actual=by_blob[row['blob_sha']]
 for k in ['bytes','LF','sha256']: assert row[k]==actual[k]
assert manifest['canonical_maps'][0]['prefix_exact'].encode()==prefix
reading=dict(full_fresh=[dict(path='sources/main.md',ranges=[[1,377]],LF=377),dict(path='sources/review.md',ranges=[[1,115]],LF=115),dict(path='sources/report.md',ranges=[[1,95]],LF=95)],distinct_full_fresh_LF=587,raw_duplicates='author-main375 LF and review-main115 LF are byte verified duplicate content, not additional fresh lines',metadata_selected_keys=spec,author_source_rows_projection=['id','path','blob_sha','bytes','LF','role','scope'],deeper_sources='No fresh full ancestor body reading; metadata references and CET proof reconstruction are not inherited reading.',new_primary_reading=0,mathematical_reviews_added=0)
(OUT/'reading-and-scope.json').write_text(json.dumps(reading,ensure_ascii=False,indent=2)+'\n')
execution=dict(successful_fixed_file_GETs=9,failed_file_GETs=0,new_whole_tree_GETs=0,existing_root_snapshot_reused=ids['snapshot_path'],self_written_uv_metadata_invocations=2,self_written_uv_metadata_successes=2,self_written_uv_metadata_failures=0,commands=['uv run --no-project python own132-completed-clock-intake/acquire.py','uv run --no-project python own132-completed-clock-intake/seal.py'],mathematical_programs=0,received_helpers=0,Forum_or_AGENTS2_body_reads=0,new_primary_imports=0,repository_or_remote_mutations=0,old_packet_mutations=0,source_execution='Prior author/reviewer zero-math/helper claims preserved as documented history; their shell/filesystem-zero counts are not this local intake counts.')
(OUT/'execution.json').write_text(json.dumps(execution,ensure_ascii=False,indent=2)+'\n')
rows=[dict(path=str(p.relative_to(OUT)),**pin(p)) for p in sorted(OUT.rglob('*')) if p.is_file() and p!=OUT/'freeze.json']
freeze=dict(unit='Ising 3.3.3',status='bounded full main/review/report intake; zero new mathematical review votes',fixed_ref=ids['fixed_ref'],true_tree=ids['true_commit_tree'],original_goal='OPEN',bound_count=len(rows),total_files=len(rows)+1,objects=rows)
(OUT/'freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(total_files=len(rows)+1,bound_count=len(rows),main=pin(OUT/'intake.md'),freeze=pin(OUT/'freeze.json')),indent=2))
