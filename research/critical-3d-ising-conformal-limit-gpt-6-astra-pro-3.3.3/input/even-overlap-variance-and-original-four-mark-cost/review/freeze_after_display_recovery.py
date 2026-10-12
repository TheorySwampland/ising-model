from pathlib import Path
from datetime import datetime, timezone
import base64
import hashlib
import json

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/eiv-review')
FREEZE = HERE / 'review-freeze.json'

def read_json(path):
    return json.loads(path.read_bytes())

def ident(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def save_new(path, value):
    with path.open('x', encoding='utf-8') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

assert not FREEZE.exists()
assert (HERE / 'final-readback.md').is_file()
assert (HERE / 'post-verification-display-recovery.md').is_file()
prepared_path = HERE / 'final-verification.json'
assert ident(prepared_path.read_bytes())['sha256'] == '27613289a63926819724477f54db7727e3f5b090b74767f1a0386fc3d0cdb061'
prepared = read_json(prepared_path)
assert prepared['self_written_UV_invocation_ordinal'] == 5
for row in prepared['core_outputs_at_verification']:
    actual = ident(Path(row['path']).read_bytes())
    assert all(actual[key] == row[key] for key in actual)
assert len(prepared['core_outputs_at_verification']) == 13

intake = read_json(HERE / 'candidate-intake.json')
relations = read_json(HERE / 'direct-source-relations.json')
scope = read_json(HERE / 'source-object-coverage.json')
coverage = read_json(HERE / 'formula-and-request-coverage.json')
external = {}
for row in scope['records']:
    original = Path(row['original_path'])
    retained = Path(row['retained_path'])
    data = original.read_bytes()
    assert data == retained.read_bytes()
    assert ident(data) == row['identity']
    external[str(original)] = {'path': str(original), 'binding_location': 'external', 'role': 'Direct formally delivered candidate object or original author freeze; exact pair in source-object-coverage.json.', **ident(data)}
assert len(external) == len(scope['records']) == 55
author_freeze_path = Path(intake['author_freeze_original'])
author_root = author_freeze_path.parent
author_manifest = read_json(author_freeze_path)
assert len(author_manifest['bound']) == 54
for row in author_manifest['bound']:
    path = author_root / row['path'] if row['scope'] == 'resident' else Path(row['path'])
    actual = ident(path.read_bytes())
    for old_key, actual_key in [('bytes', 'bytes'), ('lf', 'LF'), ('cr', 'CR'), ('sha256', 'sha256'), ('git_blob', 'git_blob')]:
        assert row[old_key] == actual[actual_key]
observed = sorted(str(p.relative_to(author_root)) for p in author_root.rglob('*') if p.is_file())
assert observed == sorted(author_manifest['complete_resident_file_set_including_freeze'])
assert len(observed) == 44

prep_freeze_path = Path(relations['own_preparation_freeze']['path'])
assert ident(prep_freeze_path.read_bytes()) == relations['own_preparation_freeze']['identity']
prep_manifest = read_json(prep_freeze_path)
prep_bound = {row['path']: row for row in prep_manifest['bound_objects']}
prep_scope = read_json(prep_freeze_path.parent / 'source-scope.json')
for row in relations['own_preparation_direct_evidence']:
    path = Path(row['path'])
    actual = ident(path.read_bytes())
    assert actual == row['identity']
    assert all(actual[key] == prep_bound[str(path)][key] for key in actual)
    external[str(path)] = {'path': str(path), 'binding_location': 'external', 'role': 'Own exact frozen pre-candidate preparation evidence; direct member only.', **actual}
assert len(relations['own_preparation_direct_evidence']) == 7
external[str(prep_freeze_path)] = {'path': str(prep_freeze_path), 'binding_location': 'external', 'role': 'Own preparation freeze identity and direct member authority.', **ident(prep_freeze_path.read_bytes())}
for row in relations['same_reader_source_relations']:
    old_path = Path(row['own_preparation_path'])
    retained = Path(row['retained_author_path'])
    assert old_path.read_bytes() == retained.read_bytes()
    actual = ident(old_path.read_bytes())
    assert actual == row['identity']
    assert all(actual[key] == prep_bound[str(old_path)][key] for key in actual)
    old_record = prep_scope['records'][int(row['own_record_JSON_pointer'].split('/')[-1])]
    assert old_record['id'] == row['own_preparation_record_id']
    assert old_record['actual_scope'] == row['own_prior_complete_read_scope']
    assert old_record['source_roles'] == row['old_source_roles']
    assert old_record['path'] == str(old_path)
    external[str(old_path)] = {'path': str(old_path), 'binding_location': 'external', 'role': 'Own exact pre-candidate source body and own frozen reading domain.', **actual}
assert len(relations['same_reader_source_relations']) == 18
bfv = relations['own_BFV_original_reviewed_main']
bfv_path = Path(bfv['path'])
assert ident(bfv_path.read_bytes()) == bfv['identity']
external[str(bfv_path)] = {'path': str(bfv_path), 'binding_location': 'external', 'role': 'Own previously completely reviewed BFV main equality anchor only.', **bfv['identity']}
assert len(external) == 82

for receipt in intake['author_saved_get_decodes']:
    obj = read_json(Path(receipt['receipt_path']))
    body = obj['content'].encode('utf-8') if obj['encoding'] == 'utf-8' else base64.b64decode(obj['content'], validate=True)
    assert body == Path(receipt['source_path']).read_bytes()
    assert ident(body)['git_blob'] == obj['sha']
assert len(intake['author_saved_get_decodes']) == 12
for row in relations['nonpremise_receipts']:
    obj = read_json(Path(row['receipt_path']))
    body = obj['structuredContent']['content'].encode('utf-8')
    assert ident(body) == row['decoded_identity']
    assert ident(body)['git_blob'] == obj['structuredContent']['sha']
assert len(relations['nonpremise_receipts']) == 2
for row in intake['six_author_prior_copy_equalities']:
    assert Path(row['external_original']).read_bytes() == Path(row['external_retained']).read_bytes() == Path(row['resident_source']).read_bytes()
assert len(intake['six_author_prior_copy_equalities']) == 6
for row in relations['context_main_member_relations']:
    main_ident = ident(Path(row['retained_main']).read_bytes())
    assert main_ident == row['actual_main_identity']
    assert all(main_ident[key] == row['original_main_binding'][key] for key in main_ident)
    assert ident(Path(row['retained_freeze']).read_bytes()) == row['freeze_identity']
assert len(relations['context_main_member_relations']) == 2
assert len(coverage['formulas']) == 26
assert len(coverage['complete_body_groups']) == 15 and len(coverage['requests']) == 10
covered_lines = []
for group in coverage['complete_body_groups']:
    first, last = group['main_range']
    covered_lines.extend(range(first, last + 1))
assert covered_lines == list(range(1, 325))
assert coverage['status'] == 'Complete analytical review; PASS within stated scope'
for field in ('mandatory_changes', 'blocking_issues', 'unresolved_math', 'reviewer_proof_repairs'):
    assert coverage[field] == 0

checks = {
    'author_direct_bindings': 54,
    'author_freeze_identity': ident(author_freeze_path.read_bytes()),
    'author_resident_file_set_count': 44,
    'original_retained_pairs': 55,
    'own_canonical_source_relations': 18,
    'author_saved_source_GET_decodes': 12,
    'nonpremise_saved_receipt_decodes': 2,
    'author_older_source_copy_pairs': 6,
    'BFV_WPV_direct_main_bindings': 2,
    'own_preparation_direct_members': 25,
    'own_preparation_freeze_identity': ident(prep_freeze_path.read_bytes()),
    'own_BFV_exact_prior_reviewed_main': 1,
    'unique_external_paths': len(external),
    'complete_formula_rows': 26,
    'continuous_body_groups': 15,
    'complete_request_rows': 10,
    'all_66_preparation_members_or_ancestor_packages_reverified': False,
    'identity_or_scope_failures': [],
    'source_math_or_received_helper_execution': 0,
}
assert checks == prepared['checks']
resident = sorted(p for p in HERE.rglob('*') if p.is_file())
assert all(not p.is_symlink() for p in resident)
bound = [{'path': str(p), 'binding_location': 'resident', **ident(p.read_bytes())} for p in resident]
bound.extend(external[path] for path in sorted(external))
result = {
    'kind': 'EIV-v1 complete independent nonauthor review freeze',
    'frozen_utc': datetime.now(timezone.utc).isoformat(),
    'reviewer': '/root/source_response_route',
    'candidate_proof_author': '/root/selected_spin_route',
    'root_role': 'Coordinator and sole publisher; no EIV proof authorship or additional independent review vote.',
    'review_verdict': 'PASS within stated scope',
    'mandatory_changes': 0,
    'blocking_issues': 0,
    'unresolved_mathematical_objections': 0,
    'reviewer_proof_repairs': 0,
    'new_EIV_independent_votes': 1,
    'new_ancestor_or_WPV_votes': 0,
    'main_review': 'complete-independent-review.md',
    'formula_and_request_coverage': 'formula-and-request-coverage.json',
    'source_object_coverage': 'source-object-coverage.json',
    'actual_source_and_role_record': 'source-reading-and-role-boundaries.md',
    'execution_records': ['execution-and-contact.md', 'post-verification-display-recovery.md', 'final-readback.md'],
    'stage_five_verification': {'path': 'final-verification.json', 'identity': ident(prepared_path.read_bytes()), 'original_13_core_outputs_unchanged': True},
    'direct_verification': checks,
    'resident_bound_count': len(resident),
    'external_bound_count': len(external),
    'bound_count': len(bound),
    'resident_file_set_including_freeze': sorted([str(p.relative_to(HERE)) for p in resident] + [FREEZE.name]),
    'execution_at_freeze': {'self_written_UV_invocation_ordinal': 6, 'UV_failures': 0, 'functions_parse_failures_recovered': 1, 'display_clips_recovered': 3, 'wrong_level_filter_recovered': 1, 'received_helper_execution_import_source': 0, 'mathematical_programs': 0, 'new_repository_or_primary_GET': 0, 'remote_or_other_unit_writes': 0, 'earlier_finalize_helper_prepare_executions': 1, 'earlier_finalize_helper_freeze_executions': 0},
    'late_contact_scope': {'WPV_complete_main_first_read_after_preparation': True, 'WPV_context_only_no_new_vote': True, 'RH_ES_unintended_clipped_excerpts_disclosed_no_adoption': True, 'OV_main_or_freeze_opened': False, 'BFV_author_acceptance_formally_delivered': False},
    'all_old_frozen_objects_unchanged': True,
    'original_problem': 'OPEN',
    'bound_objects': bound,
}
save_new(FREEZE, result)
reread = read_json(FREEZE)
for row in reread['bound_objects']:
    actual = ident(Path(row['path']).read_bytes())
    assert all(actual[key] == row[key] for key in actual)
actual_set = sorted(str(p.relative_to(HERE)) for p in HERE.rglob('*') if p.is_file())
assert actual_set == reread['resident_file_set_including_freeze']
print(json.dumps({'freeze': str(FREEZE), 'identity': ident(FREEZE.read_bytes()), 'resident_bound': len(resident), 'external_bound': len(external), 'bound_count': len(bound), 'resident_files_including_freeze': len(actual_set), 'postfreeze_readback_differences': 0, 'UV_invocations_completed': 6, 'display_clips_recovered': 3, 'mathematical_programs_and_received_helper_execution': 0}))
