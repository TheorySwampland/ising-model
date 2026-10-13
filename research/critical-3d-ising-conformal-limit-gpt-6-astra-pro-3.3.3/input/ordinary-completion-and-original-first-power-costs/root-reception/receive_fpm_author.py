from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'oct13-root-source-intake'
spec = json.loads((HERE / 'fpm-author-reception-spec.json').read_text())
aliases = {'lf': 'LF', 'cr': 'CR', 'final_lf': 'final_LF'}

def identity(path):
    path = Path(path).resolve()
    if not path.is_relative_to(BASE) or path.name == 'AGENTS2.md':
        raise ValueError('Path outside the explicit permitted body scope: ' + str(path))
    raw = path.read_bytes()
    return {'path': str(path), 'bytes': len(raw), 'LF': raw.count(b'\n'),
            'CR': raw.count(b'\r'), 'final_LF': raw.endswith(b'\n'),
            'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

rows = []
for item in spec['checks']:
    actual = identity(item['path'])
    expected = {aliases.get(key, key): value for key, value in item['expected'].items()}
    unknown = set(expected) - set(actual)
    if unknown:
        raise ValueError('Unknown identity fields: ' + repr(unknown))
    differences = {key: {'actual': actual[key], 'expected': value}
                   for key, value in expected.items() if actual[key] != value}
    rows.append({'label': item['label'], 'actual': actual,
                 'declared_fields': list(expected), 'expected': expected,
                 'differences': differences})
sets = []
for group in spec['file_sets']:
    directory = Path(group['directory']).resolve()
    if not directory.is_relative_to(BASE):
        raise ValueError('Directory outside workspace')
    actual = sorted(str(path.resolve()) for path in directory.rglob('*') if path.is_file())
    expected = sorted(group['expected_paths'])
    sets.append({'label': group['label'], 'directory': str(directory),
                 'expected_count': len(expected), 'actual_count': len(actual),
                 'missing': sorted(set(expected) - set(actual)),
                 'extra': sorted(set(actual) - set(expected)), 'equal': actual == expected})
result = {'actor': '/root', 'created_utc': datetime.now(timezone.utc).isoformat(),
          'role': 'Finite direct identity and exact file-set reception only',
          'mathematical_program': False, 'new_proofs': 0, 'new_review_votes': 0,
          'received_program_execution': False, 'AGENTS2_body_read': False,
          'identity_checks': len(rows), 'identity_differences': sum(bool(row['differences']) for row in rows),
          'file_set_checks': len(sets), 'file_set_differences': sum(not row['equal'] for row in sets),
          'rows': rows, 'file_sets': sets}
output = HERE / 'direct-fpm-author-reception.json'
if output.exists():
    raise FileExistsError('The first reception output already exists')
output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'output_identity': identity(output),
                  'identity_checks': result['identity_checks'],
                  'identity_differences': result['identity_differences'],
                  'file_set_checks': result['file_set_checks'],
                  'file_set_differences': result['file_set_differences']}, ensure_ascii=False))
if result['identity_differences'] or result['file_set_differences']:
    raise SystemExit(1)
