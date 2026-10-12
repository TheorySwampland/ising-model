"""Self-authored RPF review metadata only; no mathematical computation.

Modes are sequential. validate writes one new validation record; freeze runs only
after the human/model readback record exists; check is read-only after freezing.
No received helper is executed, imported, or dynamically loaded.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/rpf-review')
ID_KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    data = path.read_bytes()
    return {
        'bytes': len(data), 'LF': data.count(b'\n'),
        'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def now():
    return datetime.now(timezone.utc).isoformat()


def exclusive_json(path, obj):
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


def same_identity(path, expected):
    actual = identity(path)
    assert all(actual[key] == expected[key] for key in ID_KEYS if key in expected), str(path)
    return actual


def files():
    return sorted(path for path in ROOT.rglob('*') if path.is_file())


def validate():
    assert not (ROOT / 'review-freeze.json').exists()
    receipt = load(ROOT / 'candidate-reception.json')
    candidate_rows = receipt['candidate_files']
    assert len(candidate_rows) == 38
    checked_candidates = []
    for row in candidate_rows:
        copied = ROOT / row['retained_copy']
        original = Path(row['original_path'])
        same_identity(copied, row)
        same_identity(original, row)
        assert copied.read_bytes() == original.read_bytes(), row['retained_copy']
        checked_candidates.append(row['retained_copy'])
    author_freeze = load(ROOT / 'received-rpf/rpf-freeze.json')
    assert len(author_freeze['bound_objects']) == 37
    for row in author_freeze['bound_objects']:
        same_identity(ROOT / 'received-rpf' / row['path'], row)
    checked_sources = []
    for row in receipt['candidate_sources']:
        copied = ROOT / 'received-rpf' / row['candidate_source_path']
        original = Path(row['original_source_path'])
        same_identity(copied, row)
        same_identity(original, row)
        assert copied.read_bytes() == original.read_bytes(), row['candidate_source_path']
        checked_sources.append(row['candidate_source_path'])
    assert len(checked_sources) == 32
    checked_evidence = []
    for row in receipt['own_prior_evidence'] + receipt['own_old_source_support']:
        copied = ROOT / row['retained_copy']
        original = Path(row['original_path'])
        same_identity(copied, row)
        same_identity(original, row)
        assert copied.read_bytes() == original.read_bytes(), row['retained_copy']
        checked_evidence.append(row['retained_copy'])
    own_prep = receipt['own_prep_freeze_check']
    prep_path = Path(own_prep['freeze_path'])
    same_identity(prep_path, own_prep)
    prep = load(prep_path)
    assert len(prep['bound_files']) == 72
    for row in prep['bound_files']:
        same_identity(prep_path.parent / row['path'], row)
    old_freezes = []
    for row in receipt['six_old_freeze_checks']:
        same_identity(Path(row['freeze_path']), row)
        old_freezes.append({'path': row['freeze_path'], 'sha256': row['sha256'],
                            'current_identity_differences': 0,
                            'earlier_current_review_reception_bound_check': row['bound_checked']})
    assert len(old_freezes) == 6
    formula = load(ROOT / 'formula-and-request-coverage.json')
    assert len(formula['formulas']) == 20
    assert [row['formula'] for row in formula['formulas']] == [f'RPF{i}' for i in range(1, 21)]
    assert len(formula['unnumbered_and_credited']) == 19
    assert len(formula['request_groups']) == 10
    assert len(formula['continuous_body_partition']) == 16
    covered = []
    for row in formula['continuous_body_partition']:
        first, last = row['LF']
        covered.extend(range(first, last + 1))
    assert covered == list(range(1, 295))
    main = ROOT / 'received-rpf/root-fusion-and-parity-measurable-irm-pool-response.md'
    same_identity(main, formula['candidate_main_identity'])
    sources = load(ROOT / 'source-object-coverage.json')
    assert len(sources['source_records']) == 32
    assert len(sources['own_support_records']) == 5
    assert len(sources['explicit_prior_only_reuse']) == 3
    assert len(sources['candidate_objects']) == 38
    for row in sources['source_records'] + sources['own_support_records']:
        same_identity(ROOT / row['retained_copy'], row['identity'])
    for row in sources['explicit_prior_only_reuse']:
        same_identity(Path(row['exact_old_bound_path']), row['identity'])
    assert not formula['mandatory_corrections']
    assert not formula['blockers']
    assert not formula['unresolved_mathematical_objections']
    review_text = (ROOT / 'complete-independent-review.md').read_text(encoding='utf-8')
    assert 'PASS within stated scope' in review_text
    assert 'OPEN' in review_text
    output = {
        'kind': 'RPF review final prefreeze metadata validation',
        'reviewer': '/root/main_frontier_audit', 'checked_utc': now(),
        'self_authored_metadata_only': True, 'received_helpers_executed_or_imported': 0,
        'mathematical_programs': 0, 'remote_GET_or_writes': 0,
        'candidate_main': identity(main),
        'candidate_freeze': identity(ROOT / 'received-rpf/rpf-freeze.json'),
        'candidate_objects_freshly_checked': checked_candidates,
        'candidate_objects_count': 38, 'candidate_bound_count': 37,
        'candidate_source_original_copy_checks': checked_sources,
        'candidate_source_count': 32,
        'own_prep_and_support_copies_freshly_checked': checked_evidence,
        'own_prep_evidence_count': 6, 'own_support_count': 5,
        'own_preparation_freeze': {'path': str(prep_path), **identity(prep_path)},
        'own_preparation_bound_paths_freshly_checked': [row['path'] for row in prep['bound_files']],
        'own_preparation_bound_count': 72,
        'six_old_freezes_identity_rechecked': old_freezes,
        'six_old_bound_check_scope': '197 bound objects were actually checked at this review reception; this final pass rechecks the six freeze identities only, not a second 197-body pass.',
        'formula_metadata_checks': {'formulas': 20, 'unnumbered_groups': 19, 'request_groups': 10,
                                    'continuous_partitions': 16, 'main_LF_exactly_once_in_partition': 294},
        'source_metadata_checks': {'candidate_sources': 32, 'own_support': 5,
                                   'prior_only': 3, 'candidate_objects': 38},
        'differences': 0,
        'metadata_is_not_semantic_reading_or_mathematical_proof': True,
        'semantic_readback_scope': 'Recorded separately after the actual full prose and every-field structured coverage readback.',
        'files_present_before_validation_record': len(files()),
    }
    destination = ROOT / 'prefreeze-validation.json'
    exclusive_json(destination, output)
    print(json.dumps({'result': 'completed', 'validation_identity': identity(destination),
                      'candidate_objects': 38, 'candidate_bound': 37, 'candidate_sources': 32,
                      'own_prep_bound': 72, 'six_old_freeze_identities': 6,
                      'differences': 0, 'checked_utc': output['checked_utc']}, ensure_ascii=False))


def freeze():
    destination = ROOT / 'review-freeze.json'
    assert not destination.exists()
    assert (ROOT / 'final-readback.md').is_file()
    validation = load(ROOT / 'prefreeze-validation.json')
    assert validation['differences'] == 0
    paths = files()
    bounds = [{'path': str(path.relative_to(ROOT)), **identity(path)} for path in paths]
    output = {
        'kind': 'RPF-v1 complete independent nonauthor review freeze',
        'reviewer': '/root/main_frontier_audit', 'frozen_utc': now(),
        'verdict': 'PASS within stated scope', 'mandatory_corrections': [],
        'blockers': [], 'unresolved_mathematical_objections': [],
        'independent_complete_review_votes': 1,
        'candidate_author': '/root/selected_spin_route',
        'reviewer_new_candidate_proof_contribution_or_repair': False,
        'root_role': 'Coordinator and source/scope intake; sole remote publisher; no new RPF proof or independent review vote.',
        'topic_known_before_candidate': True, 'blind_review_claim': False,
        'candidate_contact_only_after_own_prep_freeze_and_formal_handoff': True,
        'candidate_main': identity(ROOT / 'received-rpf/root-fusion-and-parity-measurable-irm-pool-response.md'),
        'candidate_freeze': identity(ROOT / 'received-rpf/rpf-freeze.json'),
        'own_preparation_freeze': identity(ROOT / 'own-before-candidate-preparation/freeze.json'),
        'full_candidate_body_LF': 294, 'formula_count': 20,
        'unnumbered_review_groups': 19, 'complete_review_request_groups': 10,
        'candidate_or_old_frozen_objects_modified': False,
        'mathematical_programs': 0, 'received_helpers_executed_or_imported': 0,
        'current_remote_GET': 0, 'current_primary_GET': 0, 'remote_writes': 0,
        'unassigned_MGC_MCE_FNC_HV_candidate_contact': False,
        'original_problem_status': 'OPEN',
        'unpaid_conclusions': ['Positive weighted covariance/surplus on a genuine fixed-mass IRM sector',
                               'Two-sided control of the full optimal pool response',
                               'Native non-Gaussian surplus and the original conformal scaling limit'],
        'actual_prefreeze_validation': {'path': 'prefreeze-validation.json', **identity(ROOT / 'prefreeze-validation.json')},
        'actual_final_readback': {'path': 'final-readback.md', **identity(ROOT / 'final-readback.md')},
        'bound_files_count': len(bounds), 'bound_files': bounds,
    }
    exclusive_json(destination, output)
    print(json.dumps({'result': 'frozen', 'bound_files_count': len(bounds),
                      'files_including_freeze': len(bounds) + 1,
                      'freeze_identity': identity(destination), 'frozen_utc': output['frozen_utc']}, ensure_ascii=False))


def check():
    destination = ROOT / 'review-freeze.json'
    frozen = load(destination)
    for row in frozen['bound_files']:
        same_identity(ROOT / row['path'], row)
    expected = {row['path'] for row in frozen['bound_files']} | {'review-freeze.json'}
    actual = {str(path.relative_to(ROOT)) for path in files()}
    assert actual == expected, {'missing': sorted(expected - actual), 'extra': sorted(actual - expected)}
    print(json.dumps({'result': 'postfreeze_check_completed', 'checked_utc': now(),
                      'bound_files_checked': len(frozen['bound_files']),
                      'actual_file_count': len(actual), 'differences': 0,
                      'missing': [], 'extra': [], 'freeze_identity': identity(destination),
                      'key_files': [{'path': name, **identity(ROOT / name)} for name in
                                    ['complete-independent-review.md', 'formula-and-request-coverage.json',
                                     'source-reading-and-scope.md', 'source-object-coverage.json',
                                     'contact-and-execution.md', 'execution-events.json',
                                     'prefreeze-validation.json', 'final-readback.md',
                                     'candidate-reception.json']]}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    modes = {'validate': validate, 'freeze': freeze, 'check': check}
    assert len(sys.argv) == 2 and sys.argv[1] in modes
    modes[sys.argv[1]]()
