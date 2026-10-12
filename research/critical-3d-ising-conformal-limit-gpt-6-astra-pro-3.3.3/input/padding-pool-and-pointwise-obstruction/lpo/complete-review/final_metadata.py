"""Self-authored LPO review identity/coverage metadata only; no mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/lpo-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-completed-unit-noise-response')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/lpo-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def stamp():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    b = path.read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}


def check(path, expected):
    got = identity(path)
    for key in FIELDS:
        if key in expected:
            assert got[key] == expected[key], (str(path), key, got[key], expected[key])
    return got


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def exclusive_json(path, obj):
    with path.open('x', encoding='utf-8') as f:
        f.write(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


def validate():
    receipt = read_json(BASE / 'received-objects.json')
    check(AUTHOR / 'lpo-freeze.json', receipt['author_freeze'])
    check(BASE / 'received-lpo/lpo-freeze.json', receipt['author_freeze'])
    candidate = read_json(AUTHOR / 'lpo-freeze.json')
    assert len(candidate['bound_objects']) == len(receipt['objects']) == 30
    candidate_rows = {r['path']: r for r in candidate['bound_objects']}
    old_count = 0
    for row in receipt['objects']:
        original = Path(row['author_absolute_path'])
        assert original.is_relative_to(AUTHOR)
        check(original, row)
        check(original, candidate_rows[str(original)])
        check(BASE / row['retained_copy'], row)
        if row['own_preparation_source_match'] is not None:
            check(PREP / row['own_preparation_source_match'], row)
            old_count += 1
    assert old_count == 21
    for row in receipt['retained_preparation']:
        check(Path(row['original_path']), row)
        check(BASE / row['retained_copy'], row)
    prep = read_json(PREP / 'freeze.json')
    assert len(prep['files']) == 57
    for row in prep['files']:
        original = PREP / row['path']
        assert original.is_relative_to(PREP)
        check(original, row)
    predecessor = read_json(BASE / 'independent-predecessor-check.json')
    pred_count = 0
    for row in predecessor['checks']:
        original = Path(row['original_path'])
        check(original, row)
        check(BASE / row['retained_copy'], row)
        obj = read_json(original)
        entries = obj.get('bound_objects', obj.get('bound_files'))
        assert len(entries) == row['bound_checked']
        for entry in entries:
            path = Path(entry['path'])
            if not path.is_absolute():
                path = original.parent / path
            check(path, entry)
            pred_count += 1
    assert pred_count == 141
    coverage = read_json(BASE / 'source-object-coverage.json')
    assert len(coverage['records']) == 30
    receipt_rows = {row['retained_copy']: row for row in receipt['objects']}
    reread_objects = 0
    reread_lines = 0
    for row in coverage['records']:
        prior_row = receipt_rows[row['retained_copy']]
        for key, value in prior_row.items():
            assert row[key] == value, (row['retained_copy'], key)
        check(BASE / row['retained_copy'], row)
        actual_lines = set()
        for start, end in row['current_actual_body_ranges']:
            assert 1 <= start <= end <= row['LF']
            actual_lines.update(range(start, end + 1))
        assert len(actual_lines) == row['current_distinct_body_LF']
        if row['object_kind'] == 'old_exact_source_copy' and actual_lines:
            reread_objects += 1
            reread_lines += len(actual_lines)
    assert (reread_objects, reread_lines) == (7, 898)
    proof = read_json(BASE / 'formula-and-request-coverage.json')
    main = BASE / 'received-lpo/actual-one-answer-lh-hit-and-vanishing-pool-observation.md'
    check(main, proof['candidate_main'])
    text_lines = main.read_text(encoding='utf-8').splitlines()
    assert len(text_lines) == 230
    assert len(proof['formulas']) == 20 and len(proof['requests']) == 10
    for n, row in enumerate(proof['formulas'], 1):
        assert row['formula'] == 'LPO' + str(n)
        assert '\\tag{LPO' + str(n) + '}' in text_lines[row['actual_tag_LF'] - 1]
    covered = []
    for row in proof['unnumbered_arguments']:
        start, end = row['main_range']
        covered.extend(range(start, end + 1))
    assert covered == list(range(1, 231))
    return {'validated_utc': stamp(), 'candidate_original_bound_checked': 30,
            'candidate_received_bound_checked': 30, 'candidate_freeze_original_and_copy_checked': 2,
            'exact_prior_source_matches_checked': old_count, 'own_preparation_bound_checked': 57,
            'own_preparation_provenance_original_copy_pairs_checked': 7,
            'predecessor_bound_checks': pred_count, 'source_object_records_checked': 30,
            'current_targeted_source_objects': reread_objects, 'current_targeted_distinct_LF': reread_lines,
            'literal_formula_anchor_records_checked': 20, 'request_records_checked': 10,
            'main_unnumbered_range_union': [1, 230], 'mismatches': 0,
            'mathematical_check_claim_from_metadata': False, 'received_helpers_executed_or_imported': False,
            'mathematical_programs': 0, 'remote_writes': 0}


def seal():
    assert not (BASE / 'review-freeze.json').exists()
    assert (BASE / 'final-readback-record.md').exists()
    result = validate()
    files = []
    for path in sorted(BASE.rglob('*')):
        if path.is_file():
            got = identity(path)
            assert got['CR'] == 0 and got['final_LF'], str(path)
            files.append({'path': str(path.relative_to(BASE)), **got})
    obj = {'kind': 'Complete independent nonauthor LPO-v1 review', 'reviewer': '/root/main_frontier_audit',
           'frozen_utc': stamp(), 'write_root': str(BASE), 'verdict': 'PASS within the stated pointwise scope',
           'mandatory_corrections': 0, 'blockers': 0, 'candidate_repairs': 0,
           'candidate_main': identity(BASE / 'received-lpo/actual-one-answer-lh-hit-and-vanishing-pool-observation.md'),
           'candidate_author_freeze': identity(BASE / 'received-lpo/lpo-freeze.json'),
           'own_preparation_freeze': identity(BASE / 'preparation-provenance/freeze.json'),
           'source_contact_at_freeze': 'PPD predecessor candidate main already fully read; complete PPD independent review not received. No PPD vote or positive response premise borrowed.',
           'topic_known_before_preparation': True, 'topic_blindness_claim': False,
           'next_RPF_topic_only_received': True, 'RPF_or_MGC_new_candidate_read': False,
           'one_current_nonauthor_review_only': True, 'original_problem': 'OPEN',
           'final_validation': result, 'bound_file_count': len(files), 'files': files,
           'freeze_excludes_itself': True, 'candidate_or_old_freezes_modified': False,
           'received_helpers_executed_or_imported': False, 'mathematical_programs': 0,
           'remote_writes': 0, 'root_only_publication': True,
           'metadata_scope': 'Only UTF-8 bytes, identities, file sets and literal coverage ranges. Mathematical findings come from the complete analytic report.'}
    exclusive_json(BASE / 'review-freeze.json', obj)
    print(json.dumps({'freeze': identity(BASE / 'review-freeze.json'), 'bound_file_count': len(files),
                      'frozen_utc': obj['frozen_utc'], 'final_validation': result}, ensure_ascii=False))


def verify():
    obj = read_json(BASE / 'review-freeze.json')
    expected = {row['path'] for row in obj['files']}
    actual = {str(path.relative_to(BASE)) for path in BASE.rglob('*')
              if path.is_file() and path.name != 'review-freeze.json'}
    assert expected == actual and len(expected) == obj['bound_file_count']
    for row in obj['files']:
        check(BASE / row['path'], row)
    print(json.dumps({'postfreeze_verified_utc': stamp(), 'bound_file_count': len(expected),
                      'file_set_mismatches': 0, 'byte_mismatches': 0,
                      'freeze': identity(BASE / 'review-freeze.json')}, ensure_ascii=False))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'validate':
        result = validate()
        exclusive_json(BASE / 'pre-freeze-validation.json', result)
        print(json.dumps(result, ensure_ascii=False))
    elif mode == 'seal':
        seal()
    elif mode == 'verify':
        verify()
    else:
        raise ValueError('Unknown metadata mode')
