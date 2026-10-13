from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
PACKET = ROOT / 'oct13-spl-osf-root-intake'
SPEC = PACKET / 'direct-reception-specification.json'
OUTPUT = PACKET / 'direct-reception-identities.json'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def allowed_path(value):
    path = Path(value)
    if not path.is_absolute():
        path = ROOT / path
    path = path.absolute()
    if not path.is_relative_to(ROOT):
        raise ValueError('Path outside this task workspace')
    if 'AGENTS2' in path.name or 'oct12-peer337-sbr-source-intake' in path.parts:
        raise ValueError('Excluded source body')
    if path.is_symlink() or path.resolve() != path:
        raise ValueError('Symlink or noncanonical source path')
    return path

def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return {
        'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
        'final_LF': raw.endswith(b'\n'),
        'sha256': hashlib.sha256(raw).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest(),
    }

specification = json.loads(SPEC.read_text(encoding='utf-8'))
rows = []
differences = []
cache = {}
field_checks = 0
for position, declaration in enumerate(specification['bindings']):
    path = allowed_path(declaration['path'])
    if not path.is_file():
        raise ValueError('Missing declared source file: ' + str(path))
    key = str(path)
    if key not in cache:
        cache[key] = identity(path)
    actual = cache[key]
    expected = declaration['expected']
    if not expected or any(field not in FIELDS for field in expected):
        raise ValueError('Invalid finite identity schema')
    for field, value in expected.items():
        field_checks += 1
        if actual[field] != value:
            differences.append({'binding': position, 'path': key, 'field': field,
                                'expected': value, 'actual': actual[field]})
    rows.append({'label': declaration['label'], 'path': key,
                 'expected': expected, 'actual': actual})

sets = []
for item in specification['inventories']:
    directory = allowed_path(item['directory'])
    actual_files = []
    for path in sorted(directory.rglob('*')):
        allowed_path(str(path))
        if path.is_file():
            actual_files.append(str(path.relative_to(directory)))
    if len(actual_files) > 2000:
        raise ValueError('Unexpectedly large inventory')
    expected_files = sorted(item['files'])
    missing = sorted(set(expected_files) - set(actual_files))
    extra = sorted(set(actual_files) - set(expected_files))
    sets.append({'directory': str(directory), 'expected_files': expected_files,
                 'actual_files': actual_files, 'missing': missing, 'extra': extra})
    if missing or extra:
        differences.append({'directory': str(directory), 'missing': missing, 'extra': extra})

result = {
    'actor': '/root', 'unit': 'Ising 3.3.3',
    'checked_utc': datetime.now(timezone.utc).isoformat(),
    'scope': specification['scope'],
    'binding_statements': len(rows), 'identity_field_checks': field_checks,
    'distinct_direct_objects': len(cache), 'rows': rows,
    'exact_file_sets': sets, 'differences': differences,
    'received_helpers_executed_imported_sourced_adapted': False,
    'mathematical_program': False, 'new_mathematical_votes': 0,
    'original_problem': 'OPEN',
}
OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({
    'output': str(OUTPUT), 'output_identity': identity(OUTPUT),
    'checked_utc': result['checked_utc'],
    'binding_statements': len(rows), 'identity_field_checks': field_checks,
    'distinct_direct_objects': len(cache), 'file_sets': len(sets),
    'differences': differences, 'mathematical_program': False,
}, ensure_ascii=False))
if differences:
    raise SystemExit(1)
