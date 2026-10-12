"""Self-written BFV reviewer metadata only; no received code imports or mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path(__file__).resolve().parent
SOURCE = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/bcr-review')
DEST = HERE / 'late-bcr-review'
FNC = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return {
        'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
        'final_LF': raw.endswith(b'\n'),
        'sha256': hashlib.sha256(raw).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest(),
    }


def compare(path, expected):
    actual = identity(path)
    for key in FIELDS:
        if key in expected:
            assert actual[key] == expected[key], (str(path), key, actual[key], expected[key])
    return actual


assert not DEST.exists(), str(DEST)
assert not (HERE / 'late-bcr-reception.json').exists()
freeze_path = SOURCE / 'review-freeze.json'
freeze_id = compare(freeze_path, {
    'bytes': 46752, 'LF': 978,
    'sha256': '453fd3167065a855556b2b279ca4c39b6513b260b115df69fb92815a0df020e8',
})
freeze = json.loads(freeze_path.read_text())
rows = freeze['bound_objects']
assert len(rows) == 88
assert len({row['path'] for row in rows}) == 88
for row in rows:
    assert Path(row['path']).is_absolute()
    assert 'next-boundary-pair-mass-budget' not in row['path']
    assert 'wpv' not in row['path'].lower()

checks = []
resident = []
for row in rows:
    path = Path(row['path'])
    actual = compare(path, row)
    is_resident = path.is_relative_to(SOURCE)
    checks.append({'original_path': str(path), **actual, 'resident': is_resident,
                   'source_category': row.get('category'), 'source_scope': row.get('scope'),
                   'byte_check_does_not_transfer_semantic_reading_or_votes': True})
    if is_resident:
        resident.append(path)
assert len(resident) == 39
actual_files = {str(path.resolve()) for path in SOURCE.rglob('*') if path.is_file()}
expected_files = {str(path) for path in resident} | {str(freeze_path)}
assert actual_files == expected_files, (sorted(actual_files - expected_files), sorted(expected_files - actual_files))

main_id = compare(SOURCE / 'complete-independent-review.md', {
    'bytes': 25259, 'LF': 161,
    'sha256': '3bf40e5803018f40c8cdaa7e0c4a6118745fc82414dd7430875678d292fd510f',
})
DEST.mkdir()
copies = []
for original in sorted(resident + [freeze_path]):
    retained = DEST / original.relative_to(SOURCE)
    retained.parent.mkdir(parents=True, exist_ok=True)
    with retained.open('xb') as stream:
        stream.write(original.read_bytes())
    actual = identity(original)
    assert identity(retained) == actual
    copies.append({'original_path': str(original), 'retained_path': str(retained.relative_to(HERE)), **actual})
assert len(copies) == 40

same_bcr_sources = []
for late_name, current_name in [
    ('boundary-cluster-pairs-in-the-actual-root-response.md', 'bcr-main.md'),
    ('source-reading-and-contributions.md', 'bcr-roles.md'),
    ('bcr-freeze.json', 'bcr-author-freeze.json'),
]:
    first = SOURCE / 'received-bcr' / late_name
    second = HERE / 'received-author' / 'sources' / current_name
    assert identity(first) == identity(second)
    same_bcr_sources.append({'late_original': str(first), 'already_received': str(second), **identity(first)})

same_own_fnc = []
for original in sorted((SOURCE / 'post-intake-fnc-review').iterdir()):
    assert original.is_file()
    own = FNC / original.name
    assert identity(original) == identity(own)
    same_own_fnc.append({'late_copy_original': str(original), 'own_exact_prior': str(own), **identity(own)})
assert len(same_own_fnc) == 8

report = {
    'kind': 'BFV reviewer late BCR complete-review source receipt; no new BCR vote',
    'reviewer': '/root/source_response_route',
    'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'formal_late_source_handoff_received_after_own_BFV_full_math_read': True,
    'first_current_late_source_inventory_clock_UTC': '2026-10-12 06:31:30 UTC',
    'destination_confirmed_absent_before_create': True,
    'review_freeze_identity': {'original_path': str(freeze_path), **freeze_id},
    'review_main_identity': {'original_path': str(SOURCE / 'complete-independent-review.md'), **main_id},
    'bound_count_checked': 88,
    'resident_bound': 39,
    'external_bound': 49,
    'resident_files_including_freeze': 40,
    'retained_copy_count': 40,
    'checks': checks,
    'copies': copies,
    'same_BCR_current_author_source_identities': same_bcr_sources,
    'same_own_FNC_core_objects': same_own_fnc,
    'differences': 0,
    'BCR_review_actor': '/root/main_frontier_audit',
    'BCR_reported_verdict': freeze['verdict'],
    'BCR_reported_mandatory_corrections': freeze['mandatory_corrections'],
    'BCR_reported_blockers': freeze['blockers'],
    'BCR_reported_unresolved_mathematical_objections': freeze['unresolved_mathematical_objections'],
    'my_new_BCR_votes': 0,
    'my_BFV_verdict_at_this_metadata_receipt': None,
    'BCR_author_acceptance_formally_delivered_to_me': False,
    'own_prep_and_BFV_author_formation_BCR_pending_history_unchanged': True,
    'BCR_reviewer_89_62_162_327_deep_checks_not_reexecuted_or_inherited': True,
    'own_semantic_scope_to_be_recorded_in_final_coverage': True,
    'received_helpers_execution_import_source': 0,
    'mathematical_programs': 0,
    'new_repository_or_primary_GET': 0,
    'remote_writes': 0,
    'WPV_original_or_formula_access': False,
    'original_problem': 'OPEN',
}
with (HERE / 'late-bcr-reception.json').open('x') as stream:
    json.dump(report, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps({key: report[key] for key in [
    'recorded_utc', 'bound_count_checked', 'resident_bound', 'external_bound',
    'resident_files_including_freeze', 'retained_copy_count', 'differences',
    'my_new_BCR_votes', 'my_BFV_verdict_at_this_metadata_receipt',
]}, ensure_ascii=False))
