"""Own FNC reviewer metadata for the formally delivered late RPF review.

This reads and copies bytes, hashes metadata, and writes this review's receipt.
It does not execute, import, or source any received program or do mathematics.
"""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review')
SOURCE = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/rpf-review')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
assert BASE.is_dir()
assert not (BASE / 'late-rpf-review').exists()
assert not (BASE / 'late-rpf-review-intake.json').exists()


def read(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink()
    assert path.name not in {'AGENTS2.md', 'retained-gram-response.md', 'retained-gram-response-review.md'}
    data = path.read_bytes()
    data.decode('utf-8')
    return data


def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': sha256(data).hexdigest(),
            'git_blob': sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


freeze_data = read(SOURCE / 'review-freeze.json')
assert sha256(freeze_data).hexdigest() == '787ac448776afc2f5b2e779edd7792481b82dccb86e0570ee657047b3b18cf32'
freeze = json.loads(freeze_data)
assert freeze['bound_files_count'] == len(freeze['bound_files']) == 62
prior = json.loads(read(BASE / 'prior-preparation/source-scope.json'))
prior_by_hash = {row['sha256']: row for row in prior['canonical_records']}
current = json.loads(read(BASE / 'independent-source-identity-check.json'))
initial = json.loads(read(BASE / 'received-objects.json'))
current_by_hash = {}
for row in initial['copies'] + current['new_copies']:
    current_by_hash.setdefault(row['sha256'], []).append(row['retained_path'])
copies = []
for row in freeze['bound_files'] + [{'path': 'review-freeze.json', **identity(freeze_data)}]:
    relative = row['path']
    assert not Path(relative).is_absolute() and '..' not in Path(relative).parts
    data = read(SOURCE / relative)
    actual = identity(data)
    assert all(actual[key] == row[key] for key in KEYS), relative
    destination = BASE / 'late-rpf-review' / relative
    assert not destination.exists()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    assert destination.read_bytes() == data
    old = prior_by_hash.get(actual['sha256'])
    copies.append({
        'original_path': str(SOURCE / relative),
        'retained_path': str(destination.relative_to(BASE)), **actual,
        'same_bytes_as_existing_fnc_review_copies': current_by_hash.get(actual['sha256'], []),
        'same_bytes_as_own_frozen_prep_canonical': None if old is None else old['canonical_path'],
        'own_frozen_prep_reading_category': None if old is None else old['category'],
        'own_frozen_prep_actual_reading': None if old is None else old['actual_reading'],
        'helper_execution_or_import': False,
    })
assert len(copies) == 63
main = next(row for row in copies if row['retained_path'] == 'late-rpf-review/complete-independent-review.md')
assert main['LF'] == 200
assert main['sha256'] == '4f8a6e6e6109538ddd035d83f943f947fb8e2470dc4098dda4a7e38f8c0b7864'
result = {
    'reviewer': '/root/source_response_route',
    'task': 'FNC-v1 complete independent nonauthor review',
    'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'formal_late_receipt_first_recorded_clock': '2026-10-12 05:06:51 UTC',
    'source_role': 'Later complete independent review of the previously read RPF author source; not an FNC verdict.',
    'late_review_source_reviewer': '/root/main_frontier_audit',
    'late_source_manifest_identity': identity(freeze_data),
    'late_source_main_identity': {key: main[key] for key in KEYS},
    'bound_files_independently_checked': 62,
    'retained_files': 63,
    'reported_rpf_verdict': freeze['verdict'],
    'reported_rpf_independent_votes': 1,
    'our_new_rpf_review_votes': 0,
    'root_or_author_acceptance_as_our_actual_reading': False,
    'initial_current_semantic_reading': {
        'review_freeze': 'Whole 636 LF read before receipt, then the first 105 LF reread after compaction.',
        'report_scope_coverage_execution_readback': 'To be read after this byte receipt; no summary-to-full-reading inference.',
        'received_helpers': 'Bytes only; never executed, imported, or sourced.',
    },
    'historical_pending_preserved': [
        'RPF pending during FNC author formation and FNC author freeze.',
        'RPF review not delivered at own FNC old-source preparation freeze.',
        'RPF review not delivered at FNC initial receipt or 05:06:28 source identity stage.',
    ],
    'old_stage_files_modified': False,
    'candidate_or_old_sources_modified': False,
    'mathematical_programs': 0,
    'received_helpers_executed_imported_or_sourced': 0,
    'own_uv_metadata_calls_through_this_receipt': 4,
    'own_metadata_failure_and_recovery': {
        'first_attempt_exit_code': 1,
        'error': "TypeError: 'int' object is not iterable at all_retained_copies.",
        'cause': 'The earlier identity record stores a count at all_retained_copies; copy rows live in initial copies and new_copies.',
        'stage': 'Before creating late-rpf-review or writing/copying any receipt object.',
        'recovery': 'Inspected actual JSON top-level keys; concatenate received-objects copies and identity-check new_copies; rerun own metadata only.',
        'received_code_execution': False,
    },
    'current_remote_GET': 0,
    'remote_writes': 0,
    'RG_direct_body_read_hash_or_copy': False,
    'differences': [],
    'copies': copies,
    'original_problem_status': 'OPEN',
}
(BASE / 'late-rpf-review-intake.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({key: result[key] for key in ('recorded_utc', 'bound_files_independently_checked', 'retained_files', 'differences')}, ensure_ascii=False))
