"""Root-owned BFV reception freeze; UTF-8 and file-identity metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

root = Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/bfv-root-intake')
target = root / 'reception-freeze.json'
assert not target.exists()


def identity(path):
    body = path.read_bytes()
    body.decode('utf-8', errors='strict')
    return {'bytes': len(body), 'LF': body.count(b'\n'), 'CR': body.count(b'\r'),
            'final_LF': body.endswith(b'\n'), 'sha256': hashlib.sha256(body).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(body)).encode() + b'\0' + body).hexdigest()}


files = sorted(p for p in root.rglob('*') if p.is_file())
assert not any(p.is_symlink() for p in files)
bindings = [{'path': p.relative_to(root).as_posix(), **identity(p)} for p in files]
record = {'kind': 'BFV root complete reception and publication-mapping freeze', 'actor': '/root',
          'frozen_utc': datetime.now(timezone.utc).isoformat(), 'bound_count': len(bindings),
          'resident_files_including_freeze': len(bindings) + 1, 'bound_objects': bindings,
          'paths_relative_to_this_directory': True, 'no_external_bound_objects': True,
          'accepted_complete_BFV_nonauthor_votes': 1, 'vote_belongs_to': '/root/source_response_route',
          'proof_author': '/root/selected_spin_route', 'root_new_proof_or_review_votes': 0,
          'complete_author_acceptance_received': True, 'candidate_repairs': 0,
          'original_binding_publication_map_checks': 308, 'old_published_references': 67,
          'new_chronology_only_EIV_freeze_child_bindings_not_adopted': True,
          'old_frozen_objects_modified': False, 'received_helpers_executed_imported_sourced': 0,
          'mathematical_programs': 0, 'remote_writes_by_this_freezer': 0,
          'old_backend_fully_stopped': 'UNKNOWN', 'publication_success_not_pre_recorded': True,
          'original_problem': 'OPEN'}
with target.open('x', encoding='utf-8', newline='\n') as handle:
    handle.write(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
for row in bindings:
    assert identity(root / row['path']) == {k: v for k, v in row.items() if k != 'path'}
assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()} == {r['path'] for r in bindings} | {target.name}
print(json.dumps({'freeze': str(target), 'identity': identity(target), 'bound': len(bindings),
                  'resident_files': len(bindings) + 1, 'frozen_utc': record['frozen_utc'],
                  'read_only_postcheck_completed_utc': datetime.now(timezone.utc).isoformat(), 'differences': 0}))
