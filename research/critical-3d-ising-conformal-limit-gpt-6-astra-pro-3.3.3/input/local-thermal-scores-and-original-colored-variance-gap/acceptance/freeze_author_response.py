"""Self-written LTS response freeze metadata. Never evaluates mathematical expressions."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

DEST = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/lts-review-author-acceptance')
REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/lts-review')
PCR_PAUSE = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review-preparation/pause-for-lts-author-response.json')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    path = Path(path)
    data = path.read_bytes()
    data.decode('utf-8')
    return {'path': str(path), 'bytes': len(data), 'LF': data.count(b'\n'),
            'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


def equal(expected, actual):
    assert all(expected[key] == actual[key] for key in FIELDS), actual['path']


def write_new(path, value):
    with Path(path).open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


def external_objects():
    receipt = json.loads((DEST/'received-review-verification.json').read_text())
    freeze_path = REVIEW/'review-freeze.json'
    equal(receipt['freeze'], identity(freeze_path))
    review_freeze = json.loads(freeze_path.read_text())
    assert len(review_freeze['bound_objects']) == 91
    output = []
    for item in review_freeze['bound_objects']:
        actual = identity(item['path'])
        equal(item, actual)
        output.append({'residency': 'external',
                       'role': 'Exact formally delivered review binding',
                       'original_review_role': item['role'],
                       **actual})
    actual_files = sorted(str(path.relative_to(REVIEW)) for path in REVIEW.rglob('*') if path.is_file())
    assert actual_files == sorted(review_freeze['resident_files_including_freeze'])
    assert len(actual_files) == 30
    for pair in receipt['unchanged_original_candidate_file_comparisons']:
        equal(pair['original'], identity(pair['original']['path']))
        equal(pair['received_copy'], identity(pair['received_copy']['path']))
    output.append({'residency': 'external', 'role': 'Entire delivered independent review freeze', **identity(freeze_path)})
    pause_id = identity(PCR_PAUSE)
    assert pause_id['sha256'] == '84cdf43790cee4b29d9306fd22f864c6d38411e9ee6bbdf8ee373c6bb63f6328'
    output.append({'residency': 'external', 'role': 'Actual PCR preparation pause before LTS author response', **pause_id})
    assert len(output) == len({record['path'] for record in output}) == 93
    return output


def current_files(exclude=()):
    return sorted(path for path in DEST.rglob('*') if path.is_file() and path.name not in exclude)


def verify_current_controls(paths):
    for path in paths:
        data = path.read_bytes()
        assert not any(byte < 32 and byte not in (9, 10, 13) for byte in data), str(path)


action = sys.argv[1]
if action == 'precheck':
    externals = external_objects()
    files = current_files()
    assert not (DEST/'prefreeze-verification.json').exists()
    assert not (DEST/'final-readback.md').exists()
    assert not (DEST/'acceptance-freeze.json').exists()
    verify_current_controls(files)
    for name in ('received-review-verification.json', 'coverage-and-projection-verification.json'):
        assert json.loads((DEST/name).read_text())['differences'] == 0
    result = {
        'actor': '/root/main_frontier_audit',
        'checked_utc': datetime.now(timezone.utc).isoformat(),
        'author_decision': 'Accept complete scoped review with no objection or requested revision',
        'review_direct_bindings_rechecked': 91,
        'review_fileset': 30,
        'original_candidate_copy_pairs_rechecked': 16,
        'external_binding_records': externals,
        'external_binding_count': len(externals),
        'current_before_prefreeze_file_records': [identity(path) for path in files],
        'current_before_prefreeze_file_count': len(files),
        'unexpected_control_bytes': 0, 'differences': 0,
        'mathematical_programs': 0, 'received_helpers_executed_imported_sourced': 0,
        'new_independent_LTS_votes': 0,
        'no_root_or_reviewer_deep_check_inheritance': True,
        'original_problem': 'OPEN',
    }
    write_new(DEST/'prefreeze-verification.json', result)
    print(json.dumps({key: value for key, value in result.items() if key not in ('external_binding_records', 'current_before_prefreeze_file_records')}, ensure_ascii=False))
elif action == 'freeze':
    pre = json.loads((DEST/'prefreeze-verification.json').read_text())
    assert (DEST/'final-readback.md').exists()
    assert not (DEST/'acceptance-freeze.json').exists()
    for record in pre['current_before_prefreeze_file_records']:
        equal(record, identity(record['path']))
    externals = external_objects()
    assert externals == pre['external_binding_records']
    files = current_files()
    verify_current_controls(files)
    allowed = {Path(item['path']).name for item in pre['current_before_prefreeze_file_records']} | {'prefreeze-verification.json', 'final-readback.md'}
    assert {path.name for path in files} == allowed
    resident = [{'residency': 'resident', 'role': 'Sole-author actual reception/response metadata or prose', **identity(path)} for path in files]
    value = {
        'title': 'LTS-v1 complete independent review: immutable sole-author acceptance',
        'frozen_utc': datetime.now(timezone.utc).isoformat(),
        'actor': '/root/main_frontier_audit',
        'role': 'Sole LTS proof author, no independent LTS review vote',
        'independent_reviewer': '/root/selected_spin_route',
        'root_role': 'Question/topic coordination and sole publisher; not another review vote',
        'author_decision': 'Accept complete PASS within stated scope',
        'author_math_source_or_scope_objections': 0,
        'required_revisions': 0, 'optional_revisions': 0, 'blockers': 0,
        'unresolved_mathematical_objections': 0, 'candidate_repairs': 0,
        'new_proof_contributions_in_response': 0, 'new_independent_LTS_votes': 0,
        'original_review_independent_votes': 1,
        'main_response': identity(DEST/'author-acceptance.md'),
        'reading_and_execution': identity(DEST/'reading-and-execution.md'),
        'actual_final_readback': identity(DEST/'final-readback.md'),
        'original_review_freeze': identity(REVIEW/'review-freeze.json'),
        'current_failed_commands': 1,
        'current_clipped_metadata_displays': 2,
        'current_clipping_fully_recovered': True,
        'received_helpers_executed_imported_sourced': 0, 'mathematical_programs': 0,
        'old_frozen_objects_modified': False, 'remote_operations': 0,
        'PCR_preparation_remains_paused_until_formal_handoff': True,
        'bound_objects': resident+externals,
        'binding_count': len(resident)+len(externals),
        'resident_binding_count': len(resident),
        'external_binding_count': len(externals),
        'resident_files_including_freeze': sorted([path.name for path in files]+['acceptance-freeze.json']),
        'resident_file_count_including_freeze': len(files)+1,
        'freeze_excludes_its_own_hash': True,
        'original_problem': 'OPEN',
    }
    write_new(DEST/'acceptance-freeze.json', value)
    print(json.dumps({'frozen_utc': value['frozen_utc'], 'freeze': identity(DEST/'acceptance-freeze.json'),
                      'binding_count': value['binding_count'], 'resident_binding_count': len(resident),
                      'external_binding_count': len(externals), 'files': len(files)+1}, ensure_ascii=False))
elif action == 'verify':
    path = DEST/'acceptance-freeze.json'
    value = json.loads(path.read_text())
    for item in value['bound_objects']:
        equal(item, identity(item['path']))
    assert sorted(item.name for item in current_files()) == sorted(value['resident_files_including_freeze'])
    print(json.dumps({'verified_utc': datetime.now(timezone.utc).isoformat(),
                      'freeze': identity(path), 'binding_count': len(value['bound_objects']),
                      'file_count': len(current_files()), 'differences': 0,
                      'new_independent_LTS_votes': 0, 'original_problem': 'OPEN'}, ensure_ascii=False))
else:
    raise SystemExit('Only precheck, freeze or verify actions are defined')
