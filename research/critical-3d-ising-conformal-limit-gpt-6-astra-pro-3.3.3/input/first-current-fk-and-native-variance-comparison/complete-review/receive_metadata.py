"""Own FNC reviewer metadata: copy exact authorized objects; no received code execution."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-hv-weighted-variance-response')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review-preparation')
ROOT_INTAKE = Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/fnc-root-intake')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
assert BASE.is_dir() and not (BASE / 'received-objects.json').exists()


def ident_bytes(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': sha256(data).hexdigest(),
            'git_blob': sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def read(path):
    path = Path(path)
    assert path.name not in {'retained-gram-response.md', 'retained-gram-response-review.md', 'AGENTS2.md'}
    assert path.is_file() and not path.is_symlink()
    return path.read_bytes()


def check(path, expected):
    actual = ident_bytes(read(path))
    assert all(actual[key] == expected[key] for key in KEYS), str(path)
    return actual


copies = []


def copy(path, relative, expected=None, kind='candidate'):
    data = read(path)
    actual = ident_bytes(data)
    if expected is not None:
        assert all(actual[key] == expected[key] for key in KEYS), str(path)
    destination = BASE / relative
    assert not destination.exists()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    assert destination.read_bytes() == data
    row = {'original_path': str(path), 'retained_path': relative, 'kind': kind, **actual}
    copies.append(row)
    return row


author_data = read(AUTHOR / 'fnc-freeze.json')
assert sha256(author_data).hexdigest() == 'a28d7e3ed4529daed9501e030d50216c6b850642803e66d0cdc408730edbcddb'
author = json.loads(author_data)
assert author['bound_count'] == len(author['bound_objects']) == 32
for row in author['bound_objects']:
    relative = row['path']
    assert not Path(relative).is_absolute() and '..' not in Path(relative).parts
    copy(AUTHOR / relative, 'received/' + relative, row)
copy(AUTHOR / 'fnc-freeze.json', 'received/fnc-freeze.json')
main = check(AUTHOR / author['main']['path'], author['main'])
assert main['sha256'] == 'd2bff12c6995a2cbfd4bfb71aaed0b39a729e2b73fda8586f703a752725e601d'

prep_data = read(PREP / 'preparation-freeze.json')
assert sha256(prep_data).hexdigest() == '027ef3a589aea66cdaf935afc9157ce462aa746297561521c4a3f219595294b4'
prep = json.loads(prep_data)
assert len(prep['bound_files']) == 161
for row in prep['bound_files']:
    check(row['path'], row)
for name in ('preparation-freeze.json', 'preparation.md', 'execution-and-contact.md',
             'final-readback.md', 'source-scope.json', 'source-original-identity-check.json',
             'initial-intake.json', 'supplemental-intake.json'):
    copy(PREP / name, 'prior-preparation/' + name, kind='own frozen preparation evidence')

for name in ('preparation-reception.md', 'root-preparation-verification.json',
             'candidate-reception.md', 'candidate-verification.json'):
    copy(ROOT_INTAKE / name, 'root-intake/' + name, kind='root intake after preparation freeze')

prior_scope = json.loads(read(PREP / 'source-scope.json'))
by_hash = {row['sha256']: row for row in prior_scope['canonical_records']}
source_matches = []
for row in copies:
    if not row['retained_path'].startswith('received/sources/'):
        continue
    old = by_hash.get(row['sha256'])
    source_matches.append({
        'current_source': row['retained_path'], 'sha256': row['sha256'],
        'prior_canonical_path': None if old is None else old['canonical_path'],
        'prior_reading_category': None if old is None else old['category'],
        'prior_actual_reading': None if old is None else old['actual_reading'],
        'identity_does_not_create_reading': True,
    })
assert len(copies) == 45 and len(source_matches) == 23
result = {
    'reviewer': '/root/source_response_route', 'candidate': 'FNC-v1',
    'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'initial_review_clock_utc': '2026-10-12 04:58:33 UTC',
    'new_review_directory_test_absent_exit_code': 0,
    'author_freeze_identity': ident_bytes(author_data), 'main_identity': main,
    'author_bound_checked': 32, 'author_manifest_copied': True,
    'own_preparation_identity': ident_bytes(prep_data), 'own_preparation_bound_rechecked': 161,
    'retained_copies': len(copies), 'source_objects': len(source_matches),
    'source_match_scope': source_matches,
    'initial_semantic_scope': {
        'author_freeze': 'Original full text actually read before this receipt.',
        'candidate_main_roles_request_and_other_core': 'Not yet semantically read at this initial metadata receipt.',
        'root_intake_four': 'Formally delivered and copied; complete direct reading still pending.',
        'prior_preparation': 'Personal complete prep frozen before candidate handoff; exact historical fields retained.',
        'RPF_complete_independent_review': 'Not delivered; pending old author source; no new RPF vote.',
    },
    'new_FNC_contact': 'Formal complete candidate handoff after own prep freeze and root actual intake.',
    'FNC_verdict': None, 'new_proof_contribution': False,
    'RG_direct_bodies_read_hashed_copied_or_adopted': False,
    'RG_prior_indirect_summary_and_formula_contact_retained': True,
    'own_uv_metadata_invocations': 1, 'received_helpers_executed_or_imported': False,
    'mathematical_programs': 0, 'new_primary_or_repository_GETs': 0, 'remote_writes': 0,
    'old_objects_modified': False, 'identity_differences': [], 'copies': copies,
    'original_problem': 'OPEN',
}
(BASE / 'received-objects.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({key: result[key] for key in (
    'recorded_utc', 'author_freeze_identity', 'main_identity', 'author_bound_checked',
    'own_preparation_bound_rechecked', 'retained_copies', 'source_objects', 'identity_differences')}, indent=2))
