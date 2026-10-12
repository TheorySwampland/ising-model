"""Self-authored BCR review metadata only; never imports received helpers."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/bcr-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-native-conditional-source-response')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
MAIN_SHA = '42c6d681118c58d3c05f00e599a67ad1712bacf8a884dd39c6c7088249b3401a'
AUTHOR_FREEZE_SHA = 'c28cac06c457b13d7eb4cc006bd7e2f0765fc19eba6594b0f96cf4f689b5378e'


def now():
    return datetime.now(timezone.utc).isoformat()


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def identity(path):
    p = Path(path)
    assert p.is_file() and not p.is_symlink(), str(p)
    b = p.read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}


def check(path, expected):
    actual = identity(path)
    assert all(k in expected for k in FIELDS), ('incomplete expected identity', str(path))
    differences = {k: {'expected': expected[k], 'actual': actual[k]}
                   for k in FIELDS if expected[k] != actual[k]}
    assert not differences, (str(path), differences)
    return actual


def exclusive_json(path, obj):
    with Path(path).open('x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


def resident_paths():
    return sorted(p for p in BASE.rglob('*') if p.is_file())


def external_bindings(scope):
    rows = []
    for r in scope['author_source_records']:
        rows.append({'path': r['candidate_source_path'], 'identity': r['identity'],
                     'category': 'BCR exact declared old-source copy',
                     'scope': r['actual_scope']})
    for r in scope['exact_own_prior_evidence']:
        rows.append({'path': r['path'], 'identity': r['identity'],
                     'category': 'same-person immutable earlier reading evidence', 'scope': r['scope']})
    for r in scope['later_FNC_author_acceptance']['additional_bound_external_evidence']:
        rows.append({'path': r['path'], 'identity': r['identity'],
                     'category': 'explicitly handed-off FNC acceptance metadata', 'scope': r['scope']})
    assert len(rows) == 49 and len({r['path'] for r in rows}) == 49
    assert all(Path(r['path']).is_absolute() and not Path(r['path']).is_relative_to(BASE) for r in rows)
    return rows


def verify():
    assert not (BASE / 'review-freeze.json').exists()
    assert not (BASE / 'prefreeze-validation.json').exists()
    assert not (BASE / 'final-readback.md').exists()
    started = now()
    scope = read_json(BASE / 'source-object-coverage.json')
    coverage = read_json(BASE / 'formula-and-request-coverage.json')
    candidate_freeze = read_json(AUTHOR / 'bcr-freeze.json')
    freeze_id = identity(AUTHOR / 'bcr-freeze.json')
    assert freeze_id['sha256'] == AUTHOR_FREEZE_SHA
    main_id = identity(AUTHOR / 'boundary-cluster-pairs-in-the-actual-root-response.md')
    assert main_id['sha256'] == MAIN_SHA and main_id['LF'] == 365
    candidate_rows = candidate_freeze['bound_objects']
    assert len(candidate_rows) == candidate_freeze['bound_count'] == 46
    candidate_checked = []
    for row in candidate_rows:
        p = AUTHOR / row['path']
        check(p, row)
        candidate_checked.append({'relative_path': row['path'], 'identity_fields_checked': 6, 'differences': 0})
    expected_files = {str((AUTHOR / r['path']).resolve()) for r in candidate_rows} | {str((AUTHOR / 'bcr-freeze.json').resolve())}
    actual_files = {str(p.resolve()) for p in AUTHOR.rglob('*') if p.is_file()}
    assert actual_files == expected_files and len(actual_files) == 47
    source_checked = []
    for r in scope['author_source_records']:
        copy_path, original = Path(r['candidate_source_path']), Path(r['source_original_readonly_path'])
        check(copy_path, r['identity'])
        check(original, r['identity'])
        assert copy_path.read_bytes() == original.read_bytes()
        source_checked.append({'copy': str(copy_path), 'original': str(original), 'differences': 0})
    assert len(source_checked) == 37
    retained_checked = []
    for r in scope['candidate_top_objects']:
        check(r['original_path'], r['identity'])
        check(r['retained_path'], r['identity'])
        assert Path(r['original_path']).read_bytes() == Path(r['retained_path']).read_bytes()
        retained_checked.append({'original': r['original_path'], 'retained': r['retained_path'], 'differences': 0})
    for section in ('late_FNC_independent_review', 'later_FNC_author_acceptance'):
        for r in scope[section]['retained_core']:
            check(r['original'], r['identity'])
            check(r['retained'], r['identity'])
            assert Path(r['original']).read_bytes() == Path(r['retained']).read_bytes()
            retained_checked.append({'original': r['original'], 'retained': r['retained'], 'differences': 0})
    assert len(retained_checked) == 22
    old_freezes = []
    for r in scope['old_six_manifest_identity_checks']:
        check(r['freeze_path'], r['freeze_identity'])
        old_freezes.append({'path': r['freeze_path'], 'differences': 0, 'nested_child_bodies_reexecuted': False})
    assert len(old_freezes) == 6
    external = external_bindings(scope)
    for r in external:
        check(r['path'], r['identity'])
    assert len(coverage['formulas']) == coverage['formula_count'] == 28
    assert [r['formula'] for r in coverage['formulas']] == ['BCR' + str(n) for n in range(1, 29)]
    groups = coverage['continuous_whole_body_and_unnumbered_groups']
    assert len(groups) == coverage['whole_body_group_count'] == 21
    next_lf = 1
    for r in groups:
        lo, hi = r['whole_body_LF']
        assert lo == next_lf and hi >= lo and r['entire_range_read'] is True
        next_lf = hi + 1
    assert next_lf == 366 and coverage['whole_body_LF_covered'] == 365
    assert len(coverage['request_groups']) == coverage['request_group_count'] == 10
    assert [r['group'] for r in coverage['request_groups']] == list(range(1, 11))
    for doc in (coverage, scope):
        assert doc['verdict'] == 'PASS within stated scope'
        assert not doc['mandatory_corrections'] and not doc['blockers'] and not doc['unresolved_mathematical_objections']
        assert doc['new_BCR_complete_nonauthor_votes'] == 1 and doc['new_ancestor_votes'] == 0
        assert doc['original_problem'] == 'OPEN'
    exceptions = scope['metadata_exceptions']
    assert exceptions['own_nonzero_exits'] == 2 and exceptions['own_display_clippings'] == 5
    assert exceptions['candidate_main_clipping'] == exceptions['unresolved_adopted_semantic_gaps'] == 0
    snapshot = [{'path': str(p), **identity(p)} for p in resident_paths()]
    result = {
        'kind': 'BCR-v1 actual final prefreeze metadata verification, not a mathematical program',
        'reviewer': '/root/main_frontier_audit', 'started_utc': started, 'completed_utc': now(),
        'candidate_main_identity': main_id, 'candidate_freeze_identity': freeze_id,
        'candidate_bound_count': 46, 'candidate_fileset_including_freeze': 47,
        'candidate_checks': candidate_checked,
        'source_original_copy_count': 37, 'source_original_copy_checks': source_checked,
        'retained_copy_count': 22, 'retained_copy_checks': retained_checked,
        'old_freeze_identity_count': 6, 'old_freeze_identity_checks': old_freezes,
        'external_final_bound_count': 49,
        'external_final_expected_identity_checks': [{'path': r['path'], 'category': r['category'], 'differences': 0} for r in external],
        'own_prior_evidence_identity_count': 10, 'later_FNC_acceptance_external_metadata_identity_count': 2,
        'late_FNC_prior_actual_bound_check': {'count': 134, 'receipt': 'late-fnc-review-reception.json', 'not_reexecuted_deeper_327': True, 'current_core_original_copy_count': 8},
        'FNC_acceptance_prior_actual_bound_check': {'count': 18, 'receipt': 'late-fnc-author-acceptance-reception.json', 'current_core_original_copy_count': 4},
        'own_prep89_and_RPF62_child_bindings_reexecuted': False,
        'old162_author_nested_body_checks_reexecuted': False,
        'semantic_coverage_already_manually_read': {'candidate_LF': 365, 'complete_main_reads': 2, 'formulas': 28, 'continuous_whole_body_groups': 21, 'request_groups': 10, 'source_records': 37},
        'metadata_continuity_check_is_not_mathematical_proof': True,
        'resident_snapshot_count_before_this_validation': len(snapshot),
        'resident_snapshot_before_this_validation': snapshot,
        'expected_later_new_resident_files': ['prefreeze-validation.json', 'final-readback.md', 'review-freeze.json'],
        'current_own_failure_counts': exceptions,
        'all_checked_identity_or_fileset_differences': 0,
        'received_helper_execution_import_source': 0, 'mathematical_programs': 0,
        'new_primary_or_repository_GET': 0, 'remote_writes': 0,
        'BFV_original_object_or_new_formula_access': False,
        'old_frozen_or_candidate_bytes_modified': False,
        'verdict': 'PASS within stated scope', 'mandatory_corrections': 0, 'blockers': 0,
        'unresolved_mathematical_objections': 0, 'new_BCR_complete_nonauthor_votes': 1,
        'new_ancestor_votes': 0, 'original_problem': 'OPEN'
    }
    exclusive_json(BASE / 'prefreeze-validation.json', result)
    print(json.dumps({'result': 'verification completed', 'completed_utc': result['completed_utc'],
                      'candidate_bound': 46, 'candidate_fileset': 47, 'source_origin_copy': 37,
                      'retained_copy': 22, 'old_freeze_identity': 6, 'external_final': 49,
                      'resident_snapshot': len(snapshot), 'differences': 0,
                      'validation_identity': identity(BASE / 'prefreeze-validation.json')}, ensure_ascii=False))


def postcheck():
    path = BASE / 'review-freeze.json'
    manifest = read_json(path)
    rows = manifest['bound_objects']
    assert len(rows) == manifest['bound_count']
    assert len({r['path'] for r in rows}) == len(rows)
    for r in rows:
        check(r['path'], r)
    expected = {r['path'] for r in rows if Path(r['path']).is_relative_to(BASE)} | {str(path)}
    actual = {str(p) for p in resident_paths()}
    assert expected == actual and len(actual) == manifest['resident_files_including_freeze']
    print(json.dumps({'result': 'readonly postfreeze check completed', 'checked_utc': now(),
                      'bound_count': len(rows), 'resident_files': len(actual),
                      'external_bound_count': manifest['external_bound_count'], 'differences': 0,
                      'freeze_identity': identity(path)}, ensure_ascii=False))


def freeze():
    assert not (BASE / 'review-freeze.json').exists()
    validation = read_json(BASE / 'prefreeze-validation.json')
    for r in validation['resident_snapshot_before_this_validation']:
        check(r['path'], r)
    previous = {r['path'] for r in validation['resident_snapshot_before_this_validation']}
    expected = previous | {str(BASE / 'prefreeze-validation.json'), str(BASE / 'final-readback.md')}
    assert {str(p) for p in resident_paths()} == expected
    assert identity(BASE / 'final-readback.md')['LF'] > 0
    scope = read_json(BASE / 'source-object-coverage.json')
    rows = []
    for p in resident_paths():
        rows.append({'path': str(p), **identity(p), 'category': 'resident review evidence; see source and execution scope'})
    external = external_bindings(scope)
    for r in external:
        actual = check(r['path'], r['identity'])
        rows.append({'path': r['path'], **actual, 'category': r['category'], 'scope': r['scope']})
    assert len({r['path'] for r in rows}) == len(rows)
    result = {
        'kind': 'BCR-v1 complete independent nonauthor review freeze',
        'reviewer': '/root/main_frontier_audit', 'sole_candidate_new_proof_author': '/root/selected_spin_route',
        'root_role': 'coordination/source-scope checks/sole remote publisher; no new BCR proof',
        'frozen_utc': now(), 'candidate_main_sha256': MAIN_SHA, 'candidate_freeze_sha256': AUTHOR_FREEZE_SHA,
        'own_preparation_freeze_sha256': '2890c2aa1300ee430d8b08c34fd4e6b8f379a435a2ad27a7556ad90914f1bb0b',
        'late_FNC_review_freeze_sha256': '2cb148225e87af2f29c88fa95740a302700146f4fd304fb7bad3f604202199b5',
        'later_FNC_author_acceptance_freeze_sha256': '87f0a8b072d5a4a7550d1dcbbb54d9d0a1b97f3ab0776365f720bb4815e6c337',
        'verdict': 'PASS within stated scope', 'mandatory_corrections': 0, 'blockers': 0,
        'unresolved_mathematical_objections': 0, 'new_BCR_complete_nonauthor_votes': 1, 'new_ancestor_votes': 0,
        'coverage': {'candidate_LF': 365, 'full_main_reads': 2, 'formulas': 28, 'continuous_whole_body_groups': 21, 'request_groups': 10, 'author_source_records': 37},
        'bound_count': len(rows), 'resident_bound_count': len(rows) - len(external),
        'external_bound_count': len(external), 'resident_files_including_freeze': len(rows) - len(external) + 1,
        'paths_are_absolute': True, 'freeze_excludes_itself': True,
        'own_prep89_RPF62_old162_and_other_reviewer327_child_checks_not_reexecuted': True,
        'own_nonzero_metadata_exits': 2, 'own_display_clippings': 5, 'unresolved_adopted_semantic_gaps': 0,
        'candidate_mathematical_body_clipping': 0,
        'received_helper_execution_import_source': 0, 'mathematical_programs': 0,
        'new_repository_or_primary_GET': 0, 'remote_writes': 0,
        'topic_known_not_blind': True, 'early_pending_history_unchanged': True,
        'BFV_metadata_contact_only_no_original_object_access': True,
        'old_frozen_or_candidate_bytes_modified': False,
        'reviewer_candidate_proof_repair_or_authorship': False,
        'original_problem': 'OPEN',
        'bound_objects': rows
    }
    exclusive_json(BASE / 'review-freeze.json', result)
    postcheck()


if __name__ == '__main__':
    assert len(sys.argv) == 2 and sys.argv[1] in ('verify', 'freeze', 'postcheck')
    {'verify': verify, 'freeze': freeze, 'postcheck': postcheck}[sys.argv[1]]()
