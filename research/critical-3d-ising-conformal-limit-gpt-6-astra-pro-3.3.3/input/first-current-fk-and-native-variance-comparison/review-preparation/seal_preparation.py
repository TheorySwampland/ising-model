"""Own metadata only: seal this new preparation without executing received code."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
from collections import Counter
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review-preparation')
FREEZE = BASE / 'preparation-freeze.json'
assert BASE.is_dir() and not FREEZE.exists()
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
FORBIDDEN_NAMES = {'retained-gram-response.md', 'retained-gram-response-review.md', 'AGENTS2.md'}
FORBIDDEN_ROUTE = 'next-hv-weighted-variance-response'


def read_bytes(path):
    path = Path(path)
    assert path.name not in FORBIDDEN_NAMES and FORBIDDEN_ROUTE not in str(path)
    assert path.is_file() and not path.is_symlink()
    return path.read_bytes()


def identity_bytes(data):
    data.decode('utf-8')
    return {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'final_LF': data.endswith(b'\n'), 'sha256': sha256(data).hexdigest(),
        'git_blob': sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }


def identity(path):
    return identity_bytes(read_bytes(path))


def check(path, expected):
    actual = identity(path)
    assert all(actual[key] == expected[key] for key in FIELDS), str(path)
    return actual


def load(name):
    return json.loads(read_bytes(BASE / name))


initial = load('initial-intake.json')
supplement = load('supplemental-intake.json')
scope = load('source-scope.json')
checks = load('source-original-identity-check.json')
check(BASE / 'initial-intake.json', supplement['initial_intake_preserved'])
copies = initial['copies'] + supplement['new_copies']
assert len(copies) == 151
retained_paths = set()
for row in copies:
    retained = row['retained_path']
    assert retained not in retained_paths
    retained_paths.add(retained)
    check(row['original_path'], row)
    check(BASE / retained, row)

records = scope['canonical_records']
assert len(records) == 100
aliases = []
canonical_original_relationships = 0
for row in records:
    names = [row['canonical_path']] + row['same_byte_aliases']
    aliases.extend(names)
    for name in names:
        check(BASE / name, row)
    for original in row['original_paths']:
        check(original, row)
        canonical_original_relationships += 1
assert len(aliases) == len(set(aliases)) == 151
assert set(aliases) == retained_paths
categories = dict(Counter(row['category'] for row in records))
assert categories == scope['category_counts']
assert categories == {
    'current_complete_raw_body': 52,
    'earlier_same_reader_complete_reused': 26,
    'identity_or_metadata_only_no_current_complete_body_claim': 21,
    'current_complete_structured_fields': 1,
}
assert scope['new_FNC_formula_body_roles_request_contact'] is False
assert scope['FNC_verdict'] is None and scope['new_candidate_or_ancestor_votes'] == 0
assert 'pending' in scope['RPF_status']
assert 'formulas' in scope['RG_contact'] and 'not zero' in scope['RG_contact']
assert checks['differences'] == []

source_relationships = checks['source_original_relationships']
assert len(source_relationships) == 53
for row in source_relationships:
    check(row['original_path'], row['identity'])
    check(BASE / row['retained_path'], row['copy_identity'])


def recheck_manifest_group(groups):
    total = 0
    for group in groups:
        check(group['path'], group['identity'])
        assert group['differences'] == []
        members = group['members']
        assert len(members) == group['bound_checked']
        for member in members:
            check(member['path'], member)
        total += len(members)
    return total


old_bound = recheck_manifest_group(checks['RPF_named_old_manifest_checks'])
own_bound = recheck_manifest_group(checks['own_immutable_manifest_checks'])
mgc_bound = recheck_manifest_group([checks['MGC_new_acceptance_packet_check']])
assert (old_bound, own_bound, mgc_bound) == (197, 323, 4)
assert len(checks['literal_publication_identity_checks']) == 2

all_paths = sorted(path for path in BASE.rglob('*') if path.is_file())
assert FREEZE not in all_paths and len(all_paths) == 161
bound = [dict(path=str(path), relative_path=str(path.relative_to(BASE)), **identity(path)) for path in all_paths]
final_prose = {name: identity(BASE / name) for name in (
    'preparation.md', 'execution-and-contact.md', 'final-readback.md',
    'source-scope.json', 'source-original-identity-check.json',
    'initial-intake.json', 'supplemental-intake.json', 'seal_preparation.py',
)}
assert final_prose['preparation.md']['LF'] == 128
assert final_prose['execution-and-contact.md']['LF'] == 63
assert final_prose['source-scope.json']['LF'] == 3709
frozen_utc = datetime.now(timezone.utc).isoformat()
manifest = {
    'kind': 'FNC independent old-source preparation, before candidate delivery',
    'reader': '/root/source_response_route', 'frozen_utc': frozen_utc,
    'initial_clock_utc': initial['initial_clock_utc'],
    'new_directory_initially_absent': True,
    'bound_count': len(bound), 'complete_file_set_with_manifest': len(bound) + 1,
    'retained_source_copies': 151, 'distinct_source_byte_objects': 100,
    'source_category_counts': categories,
    'retained_original_pairs_rechecked': len(copies),
    'canonical_original_relationships_rechecked': canonical_original_relationships,
    'explicit_source_relationships_rechecked': len(source_relationships),
    'RPF_named_old_manifest_bound_rechecked': old_bound,
    'own_immutable_manifest_bound_rechecked': own_bound,
    'MGC_late_acceptance_bound_rechecked': mgc_bound,
    'initial_source_packet_bound_checked': [
        {'packet': row['packet'], 'bound_checked': row['bound_checked']}
        for row in initial['packet_checks']
    ],
    'HV_intake_allowed_bound_checked': 5, 'HV_intake_total_bound': 7,
    'HV_719_historical_body_acquired_or_diffed': False,
    'RG_indirect_summary_and_formula_contact': True,
    'RG_two_direct_bodies_opened_hashed_copied_or_adopted': False,
    'RPF_final_complete_review_received': False, 'RPF_status': 'pending old author source; no new vote',
    'LPO_personal_first_complete_uptake': 'this preparation',
    'MGC_late_author_acceptance_personally_read': True,
    'no_old_status_backfill': True,
    'FNC_main_formula_roles_request_contact': False, 'topic_blindness_claim': False,
    'FNC_proof_contribution': False, 'FNC_verdict': None, 'new_review_votes': 0,
    'complete_current_readback': {
        'preparation_raw_LF': 128, 'execution_raw_LF': 63,
        'source_scope_all_canonical_records_and_nonrecord_fields': 100,
        'source_scope_raw_continuous_3709LF_claim': False,
        'source_identity_all53relations_all_headers_and_limits_read': True,
        'source_identity_all6341rawLF_claim': False,
        'member_hash_arrays_machine_checked_not_semantic_full_reread': True,
        'final_readback_file': 'final-readback.md',
    },
    'execution': {
        'own_uv_metadata_invocations_including_this_seal': 3,
        'prior_own_uv_failures': 0,
        'this_seal_identity_checks_completed_with_differences': 0,
        'received_helpers_executed_imported_or_sourced': False,
        'mathematical_programs': 0, 'remote_GETs': 0, 'remote_writes': 0,
        'external_person_messages': 0, 'subagent_delegations': 0,
        'own_display_clipping_episodes': 2, 'unrecovered_display_clipping': 0,
        'new_preparation_precision_clarifications': [
            'MGC reception-freeze actual EOF48, not draft53',
            'five MGC originals displayed before exact retained copies',
            'RG indirect summary and formulas explicit, not zero formula contact',
        ],
        'old_frozen_sources_modified': False,
    },
    'differences': [], 'original_problem': 'OPEN',
    'publication': 'Only root may publish; this packet does not grant a candidate verdict.',
    'final_primary_file_identities': final_prose, 'bound_files': bound,
}
FREEZE.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
for row in manifest['bound_files']:
    check(row['path'], row)
actual_paths = sorted(path for path in BASE.rglob('*') if path.is_file())
assert set(actual_paths) == set(all_paths) | {FREEZE}
freeze_identity = identity(FREEZE)
print(json.dumps({
    'freeze_path': str(FREEZE), 'frozen_utc': frozen_utc,
    'freeze_identity': freeze_identity,
    'bound_rechecked': len(bound), 'complete_files_rechecked': len(actual_paths),
    'retained_copies_rechecked': len(copies), 'canonical_objects': len(records),
    'canonical_original_relationships_rechecked': canonical_original_relationships,
    'old197_own323_MGC4_rechecked': [old_bound, own_bound, mgc_bound],
    'source_categories': categories, 'final_primary_file_identities': final_prose,
    'post_freeze_differences': 0, 'FNC_verdict': None, 'original_problem': 'OPEN',
}, ensure_ascii=False, indent=2))
