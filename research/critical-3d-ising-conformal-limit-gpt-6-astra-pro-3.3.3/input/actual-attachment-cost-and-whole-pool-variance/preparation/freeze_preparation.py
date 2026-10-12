"""Own final metadata only. No received helper or mathematical program is executed."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review-preparation')
def identity(b):
    b.decode('utf-8')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def read_json(name):
    return json.loads((HERE/name).read_bytes())
intake = read_json('old-source-intake.json')
scope = read_json('source-scope.json')
projection = read_json('direct-evidence-projection.json')
direct = read_json('direct-source-verification.json')
initial_scope = read_json('scope-build-verification.json')
opening = read_json('opening-contact.json')
freeze_path = HERE/'preparation-freeze.json'
assert not freeze_path.exists()
assert not (HERE/'final-verification.json').exists()

rows = {r['id']:r for r in intake['records']}
source_checks=[]
for row in scope['canonical_records']:
    rid=row['canonical_id']
    source=Path(row['original_path']).read_bytes()
    copy=Path(row['local_copy']).read_bytes()
    actual=identity(copy)
    assert source==copy and actual==row['identity']==rows[rid]['identity']
    assert row['handed_locator']==rows[rid]['original_locator']
    assert row['original_path']==rows[rid]['original_locator']['absolute_path']
    source_checks.append(dict(id=rid,original_copy_identity_equal=True,canonical_intake_locator_equal=True))
assert len(source_checks)==18

for anchor in scope['own_prior_role_identity_anchors']:
    assert identity(Path(anchor['path']).read_bytes())==anchor['identity']
locator_original=Path(opening['locator_original_path'])
locator_copy=HERE/'old-source-preparation-locators.json'
assert locator_original.read_bytes()==locator_copy.read_bytes()
assert identity(locator_copy.read_bytes())['sha256']==opening['locator_identity']['sha256']

old_scope_bytes=(HERE/'source-scope.json').read_bytes()
new_token=b'FCC/MPC review ownership'
old_token=b'FCC/MPL review ownership'
assert old_scope_bytes.count(new_token)==1 and old_scope_bytes.count(old_token)==0
reconstructed_initial=old_scope_bytes.replace(new_token,old_token)
assert identity(reconstructed_initial)==initial_scope['source_scope_identity']
clerical=dict(current_scope_identity=identity(old_scope_bytes),
              initial_scope_identity=initial_scope['source_scope_identity'],
              operation='Reverse exactly one FCC/MPC review ownership token to the initial FCC/MPL spelling in memory.',
              initial_identity_exactly_reconstructed=True,old_source_modified=False)

evidence_coverage=read_json('evidence/02-source-object-coverage.json')
evidence_external=read_json('evidence/03-external-source-bindings.json')
evidence_freeze=read_json('evidence/04-review-freeze.json')
for data,key in [(evidence_coverage,'coverage_header'),(evidence_external,'external_header'),(evidence_freeze,'review_freeze_header')]:
    excluded='source_records' if data is evidence_coverage else 'bound_objects'
    assert projection[key]=={k:v for k,v in data.items() if k!=excluded}
math_ids={rows[f'sources-{i:02d}']['identity']['sha256'] for i in (11,12,13,14)}
all_ids={r['identity']['sha256'] for r in rows.values()}
assert projection['coverage_WPV_PPD_rows']==[r for r in evidence_coverage['source_records'] if r.get('identity',{}).get('sha256') in math_ids]
assert projection['external_authorized_rows']==[r for r in evidence_external['bound_objects'] if r.get('sha256') in all_ids]
assert projection['review_freeze_authorized_rows']==[r for r in evidence_freeze['bound_objects'] if r.get('sha256') in all_ids]
assert all(r['identity_fields_match'] for r in projection['direct_binding_comparisons'])
assert len(projection['direct_binding_comparisons'])==12
grc=Path(rows['sources-09']['local_copy']).read_bytes()
prefix=direct['canonical_GRC_raw_relation']['removed_prefix'].encode()
assert grc.startswith(prefix)
assert identity(grc[len(prefix):])==direct['canonical_GRC_raw_relation']['raw_identity']
assert all(p['main_sha256_literal_present'] and p['main_blob_literal_present'] for p in direct['seven_main_review_identity_mentions'])
assert not scope['candidate_received'] and not scope['candidate_body_formula_role_request_contact']

final_verification=dict(kind='Actual final direct checks immediately before ACW old-source preparation freeze',
    actor='/root/source_response_route',checked_utc=datetime.now(timezone.utc).isoformat(),own_UV_metadata_ordinal=5,
    direct_source_count=18,source_checks=source_checks,personal_prior_identity_anchors_checked=4,
    pure_locator_original_copy_equal=True,selected_WPV_projection_literal_equality=True,
    selected_WPV_direct_identity_relations=12,main_review_identity_pairs=7,
    GRC_publication_prefix_bytes=335,GRC_publication_prefix_LF=2,GRC_raw_review_identity_equal=True,
    prefreeze_clerical_scope_history=clerical,
    canonical_records=18,new_complete_mathematical_objects=11,new_complete_mathematical_LF=2639,
    personally_reused_complete_objects=3,personally_reused_complete_LF=886,directed_reuse_LF=496,
    source_scope_all1041_lines_actually_read=True,own_preparation_all133_lines_actually_read=True,
    execution_all59_lines_actually_read=True,all_current_old_source_mathematics_read_before_candidate=True,
    candidate_contact=False,ACW_votes=0,mathematical_programs=0,received_helper_execution_import_source=0,
    current_navigation_display_clipping=1,clipping_recovered=True,current_orchestration_parse_failure=1,
    current_shell_or_UV_failures=0,current_network_GET=0,remote_writes=0,old_object_writes=0,
    differences=0,original_problem='OPEN')
(HERE/'final-verification.json').write_text(json.dumps(final_verification,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

resident=sorted(p for p in HERE.rglob('*') if p.is_file())
external={Path(r['original_locator']['absolute_path']) for r in intake['records']}
external.update(Path(r['path']) for r in scope['own_prior_role_identity_anchors'])
external.add(locator_original)
assert not any(p.is_relative_to(HERE) for p in external)
bindings=[]
for p in resident:
    bindings.append(dict(path=str(p),category='resident preparation member',**identity(p.read_bytes())))
for p in sorted(external):
    bindings.append(dict(path=str(p),category='read-only explicit old original or exact own personal reuse anchor',**identity(p.read_bytes())))
assert len({r['path'] for r in bindings})==len(bindings)
for row in bindings:
    assert identity(Path(row['path']).read_bytes())=={k:row[k] for k in ('bytes','LF','CR','final_LF','sha256','git_blob')}
manifest=dict(kind='ACW independent old-source preparation freeze; no candidate received',
    actor='/root/source_response_route',frozen_utc=datetime.now(timezone.utc).isoformat(),
    candidate_contact=False,candidate_proof_contributions=0,ACW_review_votes=0,topic_blind=False,
    own_earlier_A1_A3_proof_author='/root/source_response_route',own_earlier_A1_A3_independent_votes=0,
    own_earlier_A1_A3_not_ACW_contribution=True,WPV_old_complete_review_owner='/root/main_frontier_audit',
    WPV_old_review_votes=1,own_new_WPV_votes=0,own_existing_PPD_vote_not_multiplied=True,
    canonical_old_objects=18,mathematical_objects=14,new_complete_mathematical_objects=11,
    new_complete_mathematical_LF=2639,personally_reused_complete_mathematical_objects=3,
    personally_reused_complete_mathematical_LF=886,directed_current_reuse_LF=496,
    own_UV_metadata_runs=5,current_navigation_display_clipping=1,clipping_recovered=True,
    current_orchestration_parse_failure=1,parse_failure_before_file_operation=True,
    current_shell_or_UV_failures=0,mathematical_programs=0,received_helper_execution_import_source=0,
    current_network_GET=0,remote_writes=0,old_object_writes=0,
    preparation_main_identity=identity((HERE/'preparation.md').read_bytes()),
    source_scope_identity=identity((HERE/'source-scope.json').read_bytes()),
    bound_count=len(bindings),resident_bound_count=len(resident),external_bound_count=len(external),
    resident_files_including_freeze=len(resident)+1,paths_are_absolute=True,freeze_excludes_itself=True,
    initial_clerical_scope_identity_is_historical_and_reconstructable=True,
    initial_source_reading_and_later_complete_scope_times_preserved=True,
    complete_unselected_ancestor_binding_reexecution=False,
    binding_differences_before_freeze=0,original_problem='OPEN',bound_files=bindings)
encoded=(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode()
with freeze_path.open('xb') as f:
    f.write(encoded)
assert freeze_path.read_bytes()==encoded
post_differences=[]
for r in manifest['bound_files']:
    if identity(Path(r['path']).read_bytes())!={k:r[k] for k in ('bytes','LF','CR','final_LF','sha256','git_blob')}:
        post_differences.append(r['path'])
actual_set={str(p) for p in HERE.rglob('*') if p.is_file()}
expected_set={str(p) for p in resident}|{str(freeze_path)}
assert actual_set==expected_set and not post_differences
print(json.dumps(dict(frozen_utc=manifest['frozen_utc'],actual_postcheck_utc=datetime.now(timezone.utc).isoformat(),
    freeze_path=str(freeze_path),freeze_identity=identity(encoded),
    bound_count=manifest['bound_count'],resident_bound_count=len(resident),external_bound_count=len(external),
    resident_files_including_freeze=len(actual_set),postwrite_differences=post_differences,
    full_source_scope_identity=manifest['source_scope_identity'],
    preparation_identity=manifest['preparation_main_identity'],
    execution_identity=identity((HERE/'execution-and-contact.md').read_bytes()),
    readback_identity=identity((HERE/'final-readback.md').read_bytes()),
    final_verification_identity=identity((HERE/'final-verification.json').read_bytes()),
    candidate_contact=False,original_problem='OPEN'),ensure_ascii=False))
