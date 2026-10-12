"""Own boundary-mass old-source metadata intake; never executes received code.

Only UTF-8 byte identity, exact-copy comparison and prior personal scope matching.
No mathematical expression is parsed or tested. All writes stay in this new prep.
"""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/boundary-mass-review-preparation')
HOME_TASK = BASE.parent
BCR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-native-conditional-source-response')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
assert BASE.is_dir() and (BASE / 'opening-contact.md').is_file()
assert not (BASE / 'old-source-intake.json').exists()


def read(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink()
    assert 'next-boundary-pair-mass-budget' not in path.parts
    assert path.name not in {'AGENTS2.md', 'retained-gram-response.md', 'retained-gram-response-review.md'}
    data = path.read_bytes()
    data.decode('utf-8')
    return data


def ident(data):
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=sha256(data).hexdigest(),
                git_blob=sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


def checked(path, expected):
    actual = ident(read(path))
    assert all(actual[key] == value for key, value in expected.items() if key in KEYS), str(path)
    return actual


def load(path):
    return json.loads(read(path))


def keep(path, relative):
    data = read(path)
    target = BASE / relative
    assert BASE in target.parents and not target.exists()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    assert read(target) == data
    return dict(original_path=str(path), retained_path=relative, **ident(data))


freeze_path = BCR / 'bcr-freeze.json'
freeze_data = read(freeze_path)
assert sha256(freeze_data).hexdigest() == 'c28cac06c457b13d7eb4cc006bd7e2f0765fc19eba6594b0f96cf4f689b5378e'
freeze = json.loads(freeze_data)
assert len(freeze['bound_objects']) == 46
assert freeze['main']['sha256'] == '42c6d681118c58d3c05f00e599a67ad1712bacf8a884dd39c6c7088249b3401a'
author_objects = []
for row in freeze['bound_objects']:
    relative = Path(row['path'])
    assert not relative.is_absolute() and '..' not in relative.parts
    identity = checked(BCR / relative, row)
    author_objects.append(dict(original_path=str(BCR / relative), author_relative_path=str(relative),
                               **identity, mathematical_or_semantic_read_inferred_from_hash=False))

scope_inputs = [
    (HOME_TASK / 'fnc-review/final-source-object-coverage.json', 'records',
     HOME_TASK / 'fnc-review', 'retained_path'),
    (HOME_TASK / 'fnc-review-preparation/source-scope.json', 'canonical_records',
     HOME_TASK / 'fnc-review-preparation', 'canonical_path'),
    (HOME_TASK / 'ppd-review-preparation/source-scope.json', 'canonical_reading_records',
     HOME_TASK / 'ppd-review-preparation', 'canonical_path'),
]
personal_scopes = []
scope_rows = []
for path, key, original_base, relative_key in scope_inputs:
    obj = load(path)
    records = obj[key]
    assert isinstance(records, list)
    personal_scopes.append(dict(path=str(path), **ident(read(path)), records_key=key,
                               records_count=len(records), inherited_other_actor_reading=False))
    for index, row in enumerate(records):
        scope_rows.append((path, index, row, original_base, relative_key))

source_manifest = load(BCR / 'source-manifest.json')
assert len(source_manifest['records']) == 37
relationships = []
unmatched = []
for row in source_manifest['records']:
    actual = checked(BCR / row['copied_path'], row['identity'])
    checked(row['original_readonly_path'], row['identity'])
    assert read(BCR / row['copied_path']) == read(row['original_readonly_path'])
    matches = []
    for path, index, old, original_base, relative_key in scope_rows:
        if old.get('sha256') == actual['sha256']:
            old_path = original_base / old[relative_key]
            checked(old_path, actual)
            matches.append(dict(scope_path=str(path), record_index=index,
                                exact_old_object_path=str(old_path),
                                exact_old_scope_record=old))
    if not matches:
        unmatched.append(row['copied_path'])
    relationships.append(dict(author_copied_path=str(BCR / row['copied_path']),
                              original_path=row['original_readonly_path'], identity=actual,
                              author_inherited_fixed_locators=row['inherited_fixed_source_locators'],
                              same_reader_exact_prior_matches=matches[:1],
                              all_same_reader_matching_record_count=len(matches),
                              no_new_full_read_claim_from_matching=True,
                              new_BCR_review_votes=0))

old_integrity = load(BCR / 'old-object-integrity.json')
ancestor_headers = []
assert len(old_integrity['checks']) == 6
for row in old_integrity['checks']:
    actual = checked(row['freeze_path'], row['freeze_identity'])
    ancestor_headers.append(dict(path=row['freeze_path'], identity=actual,
                                 bound_key=row['schema'], author_reported_bound=row['bound_count'],
                                 current_check='freeze identity only; no inherited member checks',
                                 author_member_checks_newly_inherited=False))

retained = []
for name in ('boundary-cluster-pairs-in-the-actual-root-response.md',
             'source-reading-and-contributions.md', 'complete-independent-review-request.md',
             'execution-record.md', 'author-readback.md', 'opening-contact.json',
             'source-manifest.json', 'old-object-integrity.json', 'bcr-freeze.json'):
    retained.append(keep(BCR / name, 'received-bcr/' + name))
for name in ('fcc-author-acceptance.md', 'fcc-acceptance-freeze.json'):
    retained.append(keep(BCR / 'sources' / name, 'new-source-contact/' + name))
for relative, target in (
    ('fnc-review/complete-independent-review.md', 'prior-own/fnc-complete-review.md'),
    ('fnc-review/source-reading-and-scope.md', 'prior-own/fnc-source-scope.md'),
    ('fnc-review/contact-and-execution.md', 'prior-own/fnc-execution.md'),
    ('fnc-review/review-freeze.json', 'prior-own/fnc-review-freeze.json'),
    ('mgc-review/complete-independent-review.md', 'prior-own/mgc-complete-review.md'),
    ('mgc-review/source-reading-and-scope.md', 'prior-own/mgc-source-scope.md'),
    ('mgc-review/review-freeze.json', 'prior-own/mgc-review-freeze.json'),
):
    retained.append(keep(HOME_TASK / relative, target))

result = dict(
    kind='Boundary-mass pre-candidate independent old-source intake, not a BCR review',
    reader='/root/source_response_route', recorded_utc=datetime.now(timezone.utc).isoformat(),
    BCR_freeze=dict(path=str(freeze_path), **ident(freeze_data)),
    BCR_author_bound_checked=46, BCR_author_objects=author_objects,
    BCR_original_source_relationships_checked=37, source_relationships=relationships,
    personal_scope_sources=personal_scopes, prior_unmatched_source_paths=unmatched,
    six_author_ancestor_freeze_identities=ancestor_headers,
    author_reported_162_member_checks_inherited=False,
    retained_copies=retained, retained_count=len(retained),
    full_ancestor_packages_copied=False,
    BCR_main_365_read_current=True, BCR_numbered_formulas_read=28,
    BCR_roles59_request25_execution15_readback11_opening16_read_current=True,
    BCR_source_manifest_722_full_read_with_recovery=True,
    BCR_old_integrity_scope='All non-check fields and all six check headers excluding their records arrays; not full2050LF.',
    BCR_received_helper='bcr_metadata.py byte identity only; not retained or executed/imported/sourced',
    BCR_independent_review_status='pending; no formal report delivered at intake',
    BCR_new_votes=0, next_candidate_body_formula_roles_request_contact=False,
    new_proof_contributions=0, own_uv_invocations_through_intake=1,
    own_command_nonzero_before_intake=1,
    nonzero_detail='Read-only jq assumed canonical_records in older PPD scope; actual key canonical_reading_records then inspected; no write.',
    display_clipping_episodes_before_intake=2,
    clipping_recovery='Old-integrity header query initially included records; corrected all headers read. Source manifest second half outer456tokens clipped, LF362-430 fully reread.',
    mathematical_programs=0, received_helper_execution_import_source=0,
    new_primary_or_repository_GET=0, remote_writes=0, old_frozen_objects_modified=False,
    original_problem='OPEN', differences=[])
(BASE / 'old-source-intake.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(dict(recorded_utc=result['recorded_utc'], BCR_freeze=result['BCR_freeze'],
                      author_bound_checked=46, source_relationships_checked=37,
                      six_ancestor_freeze_identities_checked=6, retained_count=len(retained),
                      unmatched=unmatched, current_BCR_verdict=None, differences=[]), ensure_ascii=False))
