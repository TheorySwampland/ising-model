from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct13-peer336-bsc-root-source-intake')

def identity(path):
    path = Path(path).resolve()
    if not path.is_relative_to(BASE) or path.name == 'AGENTS2.md':
        raise ValueError('Outside the explicit reception')
    raw = path.read_bytes()
    return {'path': str(path), 'bytes': len(raw), 'LF': raw.count(b'\n'),
            'CR': raw.count(b'\r'), 'final_LF': raw.endswith(b'\n'),
            'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

catalog = json.loads((BASE / 'direct-source-identities.json').read_text())
for row in catalog['rows']:
    if identity(row['actual']['path']) != row['actual']:
        raise ValueError('Direct source identity changed')
expected = ['additional-target-spec.json', 'bounded-source-assessment.md',
            'direct-source-identities.json', 'execution-and-scope.md',
            'receive_metadata.py', 'seal_metadata.py', 'source-reception-spec.json',
            'whole-body-readback-observation.json']
spec = json.loads((BASE / 'source-reception-spec.json').read_text())
expected += [str(Path(row['local_path']).relative_to(BASE)) for row in spec['rows']]
actual = sorted(str(path.relative_to(BASE)) for path in BASE.rglob('*') if path.is_file())
if actual != sorted(expected) or len(expected) != 19:
    raise ValueError('Unexpected prefreeze resident file set')
members = [identity(BASE / path) for path in actual]
freeze = {'actor': '/root', 'unit': 'Ising 3.3.3',
          'created_utc': datetime.now(timezone.utc).isoformat(),
          'scope': 'Bounded BSC source reception, not an independent proof review',
          'source_commit': spec['source_commit'], 'members': members,
          'direct_source_occurrences_rechecked': len(catalog['rows']),
          'identity_differences': 0, 'resident_files_including_freeze': 20,
          'new_proofs': 0, 'new_review_votes': 0,
          'mathematical_programs': 0, 'received_program_execution': False,
          'AGENTS2_body_read': False, 'old_backend_fully_stopped': 'UNKNOWN',
          'whole_saved_freeze_read_at_formation': 'pending subsequent actual read'}
out = BASE / 'intake-freeze.json'
with out.open('x') as stream:
    stream.write(json.dumps(freeze, ensure_ascii=False, indent=2) + '\n')
if json.loads(out.read_text()) != freeze:
    raise ValueError('Saved freeze JSON differs')
for row in members:
    if identity(row['path']) != row:
        raise ValueError('Member changed after freezing')
after = sorted(str(path.relative_to(BASE)) for path in BASE.rglob('*') if path.is_file())
if after != sorted(expected + ['intake-freeze.json']):
    raise ValueError('Unexpected postfreeze resident file set')
print(json.dumps({'freeze_identity': identity(out), 'members': len(members),
                  'direct_source_rechecks': len(catalog['rows']),
                  'differences': 0, 'resident_files': len(after),
                  'postcheck_utc': datetime.now(timezone.utc).isoformat()}))
