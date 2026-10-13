from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct13-peer336-bsc-root-source-intake')

def identity(path):
    path = Path(path).resolve()
    if not path.is_relative_to(BASE) or path.name == 'AGENTS2.md':
        raise ValueError('Outside this explicit reception')
    raw = path.read_bytes()
    return {'path': str(path), 'bytes': len(raw), 'LF': raw.count(b'\n'),
            'CR': raw.count(b'\r'), 'final_LF': raw.endswith(b'\n'),
            'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

source = json.loads((BASE / 'source-reception-spec.json').read_text())
extra = json.loads((BASE / 'additional-target-spec.json').read_text())
rows = []
for kind, objects in [('remote_directory', source['rows']), ('declared_target', extra['rows'])]:
    for item in objects:
        actual = identity(item['local_path'])
        expected = item['expected']
        unknown = set(expected) - set(actual)
        if unknown:
            raise ValueError('Unknown declared fields: ' + repr(unknown))
        differences = {key: {'expected': value, 'actual': actual[key]}
                       for key, value in expected.items() if actual[key] != value}
        rows.append({'kind': kind, 'actual': actual, 'expected': expected,
                     'differences': differences})
actual_files = sorted(str(path.resolve()) for path in (BASE / 'sources').rglob('*') if path.is_file())
expected_files = sorted(item['local_path'] for item in source['rows'])
result = {'actor': '/root', 'created_utc': datetime.now(timezone.utc).isoformat(),
          'scope': 'Only the eleven returned original bodies and five explicit target declarations',
          'rows': rows, 'identity_checks': len(rows),
          'identity_differences': sum(bool(row['differences']) for row in rows),
          'source_file_set': {'expected_count': len(expected_files), 'actual_count': len(actual_files),
                              'equal': expected_files == actual_files,
                              'missing': sorted(set(expected_files) - set(actual_files)),
                              'extra': sorted(set(actual_files) - set(expected_files))},
          'new_proofs': 0, 'new_review_votes': 0, 'mathematical_program': False,
          'received_program_execution': False, 'AGENTS2_body_read': False}
out = BASE / 'direct-source-identities.json'
if out.exists():
    raise FileExistsError('Preserve the first reception output')
out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'output_identity': identity(out), 'identity_checks': len(rows),
                  'identity_differences': result['identity_differences'],
                  'file_set_equal': result['source_file_set']['equal']}))
if result['identity_differences'] or not result['source_file_set']['equal']:
    raise SystemExit(1)
