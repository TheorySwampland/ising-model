"""Root-authored frozen-byte metadata intake, no mathematics or received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
FREEZE = BASE / 'oct11-selected-spin-route/wpv-review-author-acceptance/acceptance-freeze.json'
DEST = BASE / 'oct11-root-continuation/wpv-root-intake/author-acceptance-verification.json'
EXPECTED_SHA = '76fbc4830edb809cb3da4b31868f9e7141ff55a19009b1502829d416a028a4f3'


def identity(path):
    data = path.read_bytes()
    data.decode('utf-8', errors='strict')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


started = datetime.now(timezone.utc).isoformat()
freeze_identity = identity(FREEZE)
assert freeze_identity['sha256'] == EXPECTED_SHA
document = json.loads(FREEZE.read_text(encoding='utf-8'))
assert len(document['bound_objects']) == 31
resident = {FREEZE.resolve()}
checked = []
external = 0
for row in document['bound_objects']:
    raw = Path(row['path'])
    path = (raw if raw.is_absolute() else FREEZE.parent / raw).resolve()
    actual = identity(path)
    expected = row.get('identity', row)
    for field in ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob'):
        if field in expected:
            assert actual[field] == expected[field], (str(path), field)
    assert 'sha256' in expected and 'git_blob' in expected
    if path.is_relative_to(FREEZE.parent):
        resident.add(path)
    else:
        external += 1
    checked.append({'original_binding_path': row['path'], 'resolved_path': str(path),
                    'identity': actual, 'differences': 0})
actual_files = {p.resolve() for p in FREEZE.parent.rglob('*') if p.is_file()}
assert actual_files == resident
assert len(resident) == 9 and external == 23
report = {
    'kind': 'Root direct WPV coauthor-acceptance frozen-byte intake',
    'actor': '/root', 'started_utc': started,
    'freeze_path': str(FREEZE), 'freeze_identity': freeze_identity,
    'direct_bound_occurrences': 31, 'external_bindings_checked': 23,
    'resident_files_including_freeze': 9, 'resident_fileset_differences': 0,
    'full_prose_read': ['selected-author-acceptance.md 12 LF',
                       'author-reading-and-execution.md 37 LF',
                       'author-readback.md 11 LF', 'opening-contact.json 20 LF',
                       'failure-and-recovery.json 28 LF',
                       'acceptance-freeze.json 351 LF'],
    'acceptance_verification_read_scope':
        'All top keys and all noncollection fields, including both complete packet headers. '
        'No new complete raw reading or replay of the author 132/36/12/7/10 repeated rows claimed.',
    'root_metadata_display_clippings': 2,
    'root_display_recovery':
        'First del used guessed source result field names, then guessed packet checks field. '
        'Final generic array-value exclusion read every intended noncollection header without clipping. '
        'Both earlier commands exited zero; no mathematical prose was clipped or changed.',
    'author_132_and_36_and_12_and_7_and_late_checks_reexecuted_in_this_intake': False,
    'root_prior_WPV_review_intake_retained_separately': True,
    'another_actors_reading_or_execution_inherited': False,
    'root_role': 'WPV proof coauthor, coordinator and publisher; zero independent votes',
    'selected_accepts_existing_complete_nonauthor_PASS': True,
    'existing_independent_WPV_votes': 1, 'new_independent_votes': 0,
    'mandatory': 0, 'blocking': 0, 'unresolved': 0, 'repairs': 0,
    'mathematical_programs': 0, 'received_helper_execution_import_source': 0,
    'old_frozen_objects_modified': False, 'remote_or_peer_writes': 0,
    'original_problem': 'OPEN', 'bound_checks': checked, 'differences': 0,
    'completed_utc': datetime.now(timezone.utc).isoformat()
}
with DEST.open('x', encoding='utf-8', newline='\n') as handle:
    handle.write(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'path': str(DEST), 'identity': identity(DEST),
                  'completed_utc': report['completed_utc'],
                  'direct_bound_occurrences': 31, 'resident_files': 9,
                  'external_bindings': 23, 'differences': 0}))
