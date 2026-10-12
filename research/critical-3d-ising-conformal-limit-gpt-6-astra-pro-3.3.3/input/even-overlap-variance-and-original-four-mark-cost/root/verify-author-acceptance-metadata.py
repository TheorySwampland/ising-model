"""Root-owned EIV author-acceptance check: byte and file-set metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
ROOT = BASE / 'oct11-root-continuation/eiv-root-intake'
SOURCE = BASE / 'oct11-selected-spin-route/eiv-review-author-acceptance'
FREEZE = SOURCE / 'acceptance-freeze.json'
TARGET = ROOT / 'author-acceptance-verification.json'
assert not TARGET.exists()


def identity(path):
    body = path.read_bytes()
    body.decode('utf-8', errors='strict')
    return {'bytes': len(body), 'LF': body.count(b'\n'), 'CR': body.count(b'\r'),
            'final_LF': body.endswith(b'\n'), 'sha256': hashlib.sha256(body).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(body)).encode() + b'\0' + body).hexdigest()}


freeze_identity = identity(FREEZE)
assert freeze_identity['sha256'] == 'c9efe79be29234aca07ee869aabe6c7462ff98208372ea7d47e8b0f5a97f37a0'
freeze = json.loads(FREEZE.read_bytes())
assert freeze['bound_count'] == 30
assert len(freeze['bound_objects']) == 30
assert freeze['resident_bound_count'] == 8 and freeze['external_bound_count'] == 22
resident = {FREEZE.resolve()}
records = []
for row in freeze['bound_objects']:
    path = Path(row['path'])
    if not path.is_absolute():
        path = SOURCE / path
    assert not path.is_symlink()
    path = path.resolve()
    assert path.is_relative_to(BASE)
    current = identity(path)
    for key, value in current.items():
        assert row[key] == value, (str(path), key)
    inside = path.is_relative_to(SOURCE)
    assert row['scope'] == ('resident' if inside else 'external')
    if inside:
        resident.add(path)
    records.append({'original_path': row['path'], 'resolved_path': str(path),
                    'scope': row['scope'], **current, 'differences': 0})
actual = {p.resolve() for p in SOURCE.rglob('*') if p.is_file()}
assert actual == resident and len(actual) == 9
assert {p.relative_to(SOURCE).as_posix() for p in actual} == set(freeze['resident_files_including_freeze'])
assert freeze['existing_EIV_complete_independent_votes'] == 1
assert freeze['new_independent_votes_from_this_acceptance'] == 0
assert freeze['accepted_review'] == 'PASS within stated scope'
assert freeze['author_objections_or_requested_revisions'] == []

result = {'kind': 'Root actual direct EIV author-acceptance reception metadata',
          'actor': '/root', 'completed_utc': datetime.now(timezone.utc).isoformat(),
          'freeze_path': str(FREEZE), 'freeze_identity': freeze_identity,
          'bound_count': 30, 'external_bound_count': 22,
          'resident_files_including_freeze': 9, 'all_actual_file_set_differences': 0,
          'bound_checks': records, 'all_actual_binding_differences': 0,
          'received_review_pass_owner': '/root/source_response_route',
          'new_independent_votes': 0, 'root_is_EIV_proof_author': False,
          'author_208_and_source_relation_checks_rerun_by_this_program': False,
          'earlier_root_complete_review_checks_remain_separate': True,
          'old_nested_or_copied_freeze_descendants_newly_verified': False,
          'current_GCV_identity_is_chronology_only_not_GCV_math_adoption': True,
          'received_helpers_executed_imported_sourced': 0, 'mathematical_programs': 0,
          'remote_or_peer_writes': 0, 'old_objects_modified': False,
          'original_problem': 'OPEN'}
TARGET.write_bytes((json.dumps(result, ensure_ascii=False, indent=2) + '\n').encode())
assert json.loads(TARGET.read_bytes()) == result
print(json.dumps({'verification': str(TARGET), 'identity': identity(TARGET),
                  'completed_utc': result['completed_utc'], 'bound_checks': 30,
                  'external_checks': 22, 'resident_files': 9, 'differences': 0}))
