"""Self-authored QPF UV metadata ordinal 5: freeze this old-source preparation.

No mathematical computation or received-helper import/execution/source.
External paths are taken only from actually received sources or explicitly
verified own old records. The locator's authority-freeze pointers are not used.
"""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-review-preparation')
FREEZE = HERE / 'preparation-freeze.json'
assert not FREEZE.exists()

def ident(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {'bytes':len(data),'LF':data.count(b'\n'),'CR':data.count(b'\r'),
            'final_LF':data.endswith(b'\n'),'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

intake = json.loads((HERE/'initial-intake.json').read_text())
scope = json.loads((HERE/'source-scope.json').read_text())
verify = json.loads((HERE/'identity-verification.json').read_text())
projection = json.loads((HERE/'prior-reading-projection.json').read_text())
sources = {row['retained_copy']:row for row in scope['records']}
assert len(sources) == 35 and scope['contact']['QPF_verdict'] is None
assert not scope['contact']['QPF_main_opened'] and not verify['mismatches']
external = {}

def add_external(path, expected, use):
    path = str(Path(path))
    assert not Path(path).is_relative_to(HERE)
    current = ident(Path(path))
    assert current == expected, path
    if path in external:
        assert external[path]['identity'] == current
        external[path]['uses'].append(use)
    else:
        external[path] = {'identity':current,'uses':[use]}

add_external(intake['locator_original'],intake['locator_identity'],'Entire formally handed pure old-source locator, read before all source copies.')
for row in intake['rows']:
    add_external(row['authorized_original'],row['identity'],'One of the35 directly authorized old source originals; current copy and personal semantic scope are separately retained.')
for row in verify['own_anchor_and_freeze_checks']:
    add_external(row['anchor_path'],row['anchor_identity'],'Only exact selected own source-reading records and required headers/navigation are current semantic rereads.')
    add_external(row['freeze_path'],row['freeze_identity'],'Own historical freeze identity and specific member records only; not all nested old package checks.')
for row in verify['selected_personal_record_checks']:
    old = row['own_prior_body_recheck']
    assert old is not None
    add_external(old['path'],old['identity'],'Exact own prior source-body identity recheck; prior reading is established by the selected own scope, not the hash.')

resident = sorted(path for path in HERE.rglob('*') if path.is_file())
bound = []
for path in resident:
    relative = str(path.relative_to(HERE))
    if str(path) in sources:
        semantic = sources[str(path)]['category']+'; all actual ranges and earlier personal identity in source-scope.json'
    elif path.suffix == '.py':
        semantic = 'Self-authored metadata source; no received helper and no mathematical program.'
    elif relative == 'prior-reading-candidates.json':
        semantic = 'Generated metadata match table; all match counts/locations displayed; only selected19 records and7 anchors semantically read in exact full1213 projection.'
    else:
        semantic = 'Complete current preparation text or metadata actually read; exact ranges in final-readback.md, source-scope.json and opening record.'
    bound.append({'kind':'resident-preparation-object','path':str(path),**ident(path),'semantic_scope':semantic})
for path,item in sorted(external.items()):
    bound.append({'kind':'external-readonly-direct-object','path':path,**item['identity'],'semantic_scope':item['uses']})

for row in bound:
    assert ident(Path(row['path'])) == {key:row[key] for key in ['bytes','LF','CR','final_LF','sha256','git_blob']}
result = {
    'kind':'QPF independent old-source preparation freeze before any candidate handoff',
    'actor':'/root/source_response_route',
    'frozen_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'current_self_authored_UV_metadata_ordinal':5,
    'completed_prior_UV_metadata_invocations':4,
    'mathematical_programs':0,'received_helpers_executed_imported_sourced':0,
    'new_remote_GETs':0,'remote_or_old_object_writes':0,
    'display_clippings_before_freeze':2,'recovered_display_clippings':2,
    'UV_or_operation_failures_before_freeze':0,
    'authorized_old_source_count':35,'source_LF_total':10664,
    'current_first_complete_source_count':16,'current_first_complete_source_LF':6333,
    'prior_personal_complete_source_count':19,'prior_personal_complete_source_LF':4331,
    'semantic_category_counts':scope['category_counts'],
    'source_original_copy_locator_triples_checked':35,
    'own_prior_source_bodies_rechecked':19,
    'own_scope_anchor_and_freeze_pairs_checked':7,
    'exact_personal_scope_records_projected_and_read':19,
    'peer_ledger_direct_members_checked':14,
    'differences':[],
    'topic_blind':False,
    'QPF_main_formula_roles_request_formation_or_new_freeze_opened':False,
    'QPF_verdict':None,'QPF_proof_contributions':0,'QPF_new_review_votes':0,
    'new_ancestor_review_votes':0,
    'root_only_remote_publisher':True,'original_problem':'OPEN',
    'resident_bound_count':len(resident),'external_bound_count':len(external),
    'bound_object_count':len(bound),'resident_files_including_this_freeze':len(resident)+1,
    'bound_objects':bound,
    'scope_limits':'Only the35 formally handed old objects and exact own earlier reading anchors. No locator authority-freeze traversal, all-ancestor rerun, candidate conclusion or received helper execution.',
    'readback_record':'final-readback.md',
    'manifest_self_identity':'Reported after write; not recursively included in its own bound_objects.'
}
FREEZE.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
readback = json.loads(FREEZE.read_text())
assert readback == result
for row in readback['bound_objects']:
    assert ident(Path(row['path'])) == {key:row[key] for key in ['bytes','LF','CR','final_LF','sha256','git_blob']}
actual = {str(path) for path in HERE.rglob('*') if path.is_file()}
assert actual == {row['path'] for row in bound if row['kind']=='resident-preparation-object'} | {str(FREEZE)}
print(json.dumps({'freeze_path':str(FREEZE),'freeze_identity':ident(FREEZE),
                  'resident_bound':len(resident),'external_bound':len(external),
                  'all_bound':len(bound),'resident_files_with_freeze':len(actual),
                  'postwrite_readback_and_binding_differences':0,
                  'UV_metadata_invocation':5,'candidate_contact':False,
                  'verdict':None,'original_problem':'OPEN'},ensure_ascii=False))
