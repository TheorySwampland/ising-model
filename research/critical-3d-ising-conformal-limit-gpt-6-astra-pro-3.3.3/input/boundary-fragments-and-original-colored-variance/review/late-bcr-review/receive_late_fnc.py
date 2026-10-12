"""Self-authored byte/LF/provenance metadata; no mathematical computation.

This script reads data only. It never executes or imports a received helper.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OWN = BASE / 'oct11-main-frontier-audit/bcr-review'
SRC = BASE / 'oct11-source-response-route/fnc-review'
DEST = OWN / 'post-intake-fnc-review'
FREEZE_SHA = '2cb148225e87af2f29c88fa95740a302700146f4fd304fb7bad3f604202199b5'
MAIN_SHA = 'e036cd204f97e0ee4c2fd68133f2892d05c836ef81d2c7d1a90083b79eff1a13'

def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'final_LF': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }

assert not DEST.exists(), 'New late-source directory must not exist.'
assert not (OWN / 'review-freeze.json').exists()
freeze_path = SRC / 'review-freeze.json'
freeze_identity = identity(freeze_path)
assert freeze_identity['sha256'] == FREEZE_SHA
assert identity(SRC / 'complete-independent-review.md')['sha256'] == MAIN_SHA
freeze = json.loads(freeze_path.read_text())
rows = freeze['bound_files']
assert len(rows) == freeze['bound_count'] == 134
checks = []
for row in rows:
    path = (SRC / row['path']).resolve()
    assert path.is_relative_to(SRC.resolve()), str(path)
    assert not any(x in str(path).lower() for x in (
        'next-boundary-pair-mass-budget', 'root-mgc', 'root-mce',
        'next-native-conditional-source-response', 'rg-main', 'rg-review'))
    actual = identity(path)
    mismatches = {k: [row[k], actual[k]] for k in actual if row.get(k) != actual[k]}
    assert not mismatches, (str(path), mismatches)
    checks.append({'path': str(path), 'identity': actual, 'differences': 0})
actual_files = sorted(str(p.relative_to(SRC)) for p in SRC.rglob('*') if p.is_file())
expected_files = sorted([r['path'] for r in rows] + ['review-freeze.json'])
assert actual_files == expected_files

scope_names = [
    'complete-independent-review.md', 'source-reading-and-scope.md',
    'contact-and-execution.md', 'final-readback.md',
    'formula-and-request-coverage.json', 'final-source-object-coverage.json',
    'final-verification.json', 'review-freeze.json',
]
DEST.mkdir()
copies = []
for name in scope_names:
    data = (SRC / name).read_bytes()
    with (DEST / name).open('xb') as out:
        out.write(data)
    assert (DEST / name).read_bytes() == data
    copies.append({'original': str(SRC / name), 'retained': str(DEST / name),
                   'identity': identity(DEST / name), 'differences': 0})

matching = []
BCR = BASE / 'oct11-selected-spin-route/next-native-conditional-source-response/sources'
for late, existing in [
    ('received/first-current-fk-completion-and-native-variance-comparison.md', 'fnc-main.md'),
    ('received/fnc-freeze.json', 'fnc-freeze.json'),
    ('received/sources/rpf-main.md', 'rpf-main.md'),
    ('received/sources/rpf-freeze.json', 'rpf-freeze.json'),
]:
    left = identity(SRC / late)
    right = identity(BCR / existing)
    assert left == right
    matching.append({'late_review_path': str(SRC / late),
                     'existing_candidate_source': str(BCR / existing),
                     'identity': left, 'differences': 0})

now = datetime.now(timezone.utc).isoformat()
report = {
    'kind': 'BCR review post-initial-intake FNC independent review source reception',
    'reviewer': '/root/main_frontier_audit', 'recorded_utc': now,
    'formal_handoff': 'Parent explicitly supplied the whole FNC review during BCR review, after BCR preparation and initial intake.',
    'new_directory_confirmed_absent': True,
    'previous_pending_history_preserved': [
        'bcr-review-preparation/freeze.json', 'bcr-review/opening-contact.json',
        'bcr-review/candidate-intake-and-source-identity.json'],
    'freeze_identity': freeze_identity,
    'bound_count_checked': len(checks), 'fileset_with_freeze_count': len(actual_files),
    'checks': checks, 'retained_core_count': len(copies), 'retained_core': copies,
    'exact_existing_source_matches': matching,
    'actual_full_prose_reading_LF': {
        'complete-independent-review.md': [[1, 80], [81, 155]],
        'source-reading-and-scope.md': [[1, 79]],
        'contact-and-execution.md': [[1, 52]],
        'final-readback.md': [[1, 48]],
    },
    'formula_coverage_reading': 'All headers, all 19 formula records, all 22 unnumbered/whole-body groups and all 10 requests structurally read; not an additional FNC review vote.',
    'final_source_coverage_reading': {
        'all_nonrecord_headers': True,
        'records_1_48': 'All retained/original paths, category, actual display ranges and scope fields that are present.',
        'records_49_116': 'All fields other than repeated bytes/LF/CR/final_LF/SHA256/git_blob identities.',
        'outer_clipping_recovery': 'Combined display of49-82 and83-116 exceeded orchestration output. Complete projected77-89 redisplayed; all adopted semantic fields restored.',
        'full_2892_raw_LF_claim': False,
        'source_response_reading_inherited': False,
    },
    'freeze_reading': 'All non-bound headers and all134 bound pathnames read; every byte identity mechanically checked. Not all1315 raw LF displayed without clipping.',
    'final_verification_reading': 'All fields except retained_copy_paths, author_source_original_copy_relationships_checked, own_core_file_identities_after_readback; all major4 and ancestor4 manifest headers read. These are source_response reported checks, not my327 deep checks.',
    'other134_body_semantic_scope': 'Only declared retained core prose/metadata was newly read; other current aliases are byte-checked, with own exact prior scope reused where applicable. Received helper bodies outside my prior declared scope were not semantically audited.',
    'FNC_reported_verdict': 'PASS within stated scope',
    'FNC_reported_mandatory_corrections': 0, 'FNC_reported_blockers': 0,
    'FNC_complete_vote_actor': '/root/source_response_route',
    'my_new_FNC_independent_votes': 0,
    'FNC_author_acceptance_at_formal_handoff': 'Requested by root but not yet complete/delivered in that message; no later state inferred.',
    'author_and_prior_stage_pending_claims_not_rewritten': True,
    'root_late_execution_report': 'Frozen FNC execution had two display clipping episodes; root separately reports a third postfreeze outer metadata clipping of31 tokens recovered. This is not my own failure count.',
    'new_role_text_contacts': 'FNC reviewer old MCE/MGC roles and RG indirect-summary contact read as role/scope statements only. No MCE/MGC/RG original bodies or new BCR/BFV sibling bodies read, hashed or copied by me.',
    'root_new_FNC_intake_reports_read': False,
    'new_ancestor_bindings_reexecuted_from_other_reviewer_327_claim': 0,
    'received_helpers_executed_imported_sourced': 0, 'mathematical_programs': 0,
    'new_repository_or_primary_GET': 0, 'remote_writes': 0,
    'old_frozen_or_candidate_objects_modified': False,
    'metadata_is_not_mathematical_proof': True, 'differences': 0,
}
with (OWN / 'late-fnc-review-reception.json').open('x') as out:
    json.dump(report, out, ensure_ascii=False, indent=2)
    out.write('\n')

failure_path = OWN / 'failure-and-recovery.json'
failure = json.loads(failure_path.read_text())
failure['actual_successful_initial_recovery'] = {
    'recorded_utc': '2026-10-12T05:44:04.166995+00:00',
    'candidate_bound': 46, 'candidate_fileset': 47, 'sources': 37,
    'old_freeze_identities': 6, 'old_nested_rows_structural_only': 162,
    'differences': 0, 'historical_pre_recovery_flag_above_preserved': True,
}
failure['subsequent_current_events'] = [
    {'type': 'display_clipping', 'phase': 'late FNC source scope',
     'details': 'Combined two independent outputs totaled12294 tokens and outer output was truncated.',
     'recovery': 'All affected projected records77-89 redisplayed in a complete bounded call.',
     'candidate_or_mathematical_body_affected': False},
    {'type': 'own_readonly_metadata_nonzero_exit', 'phase': 'late FNC schema navigation',
     'exception': 'KeyError: bound_objects',
     'cause': 'Own inline projection assumed author-style bound_objects; actual FNC reviewer freeze uses bound_files.',
     'side_effects': 'Read-only display; no files written, no verification/copy success claimed.',
     'recovery': 'Actual bound_files schema inspected; correct all non-bound headers and needed final-verification fields displayed.',
     'associated_display_clipping': 'Wrong exclusion displayed134 identity rows; tool output clipped10911 tokens at6500. No full raw freeze read credited; all needed headers restored and134 identities now separately verified.'},
]
failure['final_current_counts_at_late_receipt'] = {
    'own_nonzero_metadata_exits': 2, 'own_display_clipping_episodes': 3,
    'candidate_main_clipping': 0, 'unresolved_adopted_semantic_gaps': 0,
}
failure['updated_utc'] = now
failure_path.write_text(json.dumps(failure, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'late_fnc_reception': identity(OWN / 'late-fnc-review-reception.json'),
                  'checked_utc': now, 'bound': 134, 'fileset': 135, 'core_copies': 8,
                  'source_identity_matches': 4, 'differences': 0}, ensure_ascii=False))
