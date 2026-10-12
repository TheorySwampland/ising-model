"""Root-owned ACW original-source mapping discovery; metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
CONFIG = BASE / 'oct11-root-continuation/acw-packet-specs.json'
OUTPUT = BASE / 'oct11-root-continuation/acw-mapping-candidates.json'
config = json.loads(CONFIG.read_bytes())


def identity(path):
    data = path.read_bytes()
    data.decode('utf-8', errors='strict')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


def records(document):
    for key in ('bound_objects', 'bound_files', 'bound'):
        if isinstance(document.get(key), list):
            return document[key]
    raise AssertionError('Unknown freeze schema')


def resolve(path, directory):
    p = Path(path)
    return (p if p.is_absolute() else directory / p).resolve()


native = set()
bindings = []
packet_counts = []
for group in config['original_packets']:
    directory = BASE / group['source_directory']
    freeze = directory / group['freeze']
    assert identity(freeze)['sha256'] == group['expected_sha256']
    document = json.loads(freeze.read_bytes())
    rows = records(document)
    assert len(rows) == group['bound_count']
    resident = {freeze.resolve()}
    for row in rows:
        path = resolve(row['path'], directory)
        value = identity(path)
        expected = row.get('identity', row)
        expected = {({'lf': 'LF', 'cr': 'CR', 'final_lf': 'final_LF'}).get(k, k): v for k, v in expected.items()}
        for key in value:
            if key in expected:
                assert value[key] == expected[key], (str(path), key)
        assert 'sha256' in expected and 'git_blob' in expected
        if path.is_relative_to(directory):
            resident.add(path)
        bindings.append((path, value))
    assert resident == {p.resolve() for p in directory.rglob('*') if p.is_file()}
    assert len(resident) == group['resident_files']
    native.update(resident)
    packet_counts.append({'label': group['label'], 'bindings': len(rows), 'files': len(resident)})

old = {}
for relative in (
    'oct11-root-continuation/gcv-root-intake/original-binding-publication-map.json',
    'oct11-root-continuation/eiv-root-intake/original-binding-publication-map.json',
    'oct11-root-continuation/wpv-root-intake/original-binding-publication-map.json',
    'oct11-root-continuation/bfv-root-intake/original-binding-publication-map.json',
    'oct11-root-continuation/bcr-root-intake/original-binding-publication-map.json',
):
    source = BASE / relative
    document = json.loads(source.read_bytes())
    for row in document['original_bindings']:
        path = str(Path(row['original_resolved_path']).resolve())
        old.setdefault(path, {
            'unit_destination': row['unit_destination'],
            'local_exact_target_evidence': row['local_exact_target_evidence'],
            'prior_publication_evidence': str(source),
            'identity_match_method': 'Same exact original resolved path in the previous published immutable binding map.',
        })
for relative in ('oct12-gcv-publication-v1/staging-manifest.json',
                 'oct12-eiv-publication-v1/staging-manifest.json',
                 'oct12-wpv-publication-v1/staging-manifest.json',
                 'oct12-bfv-publication-v1/staging-manifest.json',
                 'oct12-bcr-publication-v1/staging-manifest.json',
                 'oct12-fnc-publication-v1/staging-manifest.json'):
    source = BASE / relative
    document = json.loads(source.read_bytes())
    for row in document['files']:
        path = str(Path(row['source']).resolve())
        old.setdefault(path, {
            'unit_destination': row['unit_path'],
            'local_exact_target_evidence': row['local_stage'],
            'prior_publication_evidence': str(source),
            'identity_match_method': 'Same exact original source path in the previous full-readback staging manifest.',
        })

external = {}
for path, value in bindings:
    if path in native:
        continue
    key = str(path)
    if key in external:
        assert external[key]['expected_identity'] == value
        continue
    candidate = old.get(key)
    if candidate:
        assert identity(Path(candidate['local_exact_target_evidence'])) == value
    external[key] = {
        'original_resolved_path': key, 'expected_identity': value,
        'new_copy_required': candidate is None, **(candidate or {}),
    }
result = {
    **config, 'kind': 'ACW original binding candidates before actual current-tree leaf attachment',
    'actor': '/root', 'created_utc': datetime.now(timezone.utc).isoformat(),
    'packet_counts': packet_counts, 'original_binding_count': len(bindings),
    'native_original_paths': len(native), 'external_paths': list(external.values()),
    'unique_external_paths': len(external),
    'old_candidate_count': sum(not r['new_copy_required'] for r in external.values()),
    'new_copy_count': sum(r['new_copy_required'] for r in external.values()),
    'actual_current_owned_leaf_validation_pending': True,
    'metadata_only': True, 'original_problem': 'OPEN',
}
assert len(bindings) == 217
with OUTPUT.open('x', encoding='utf-8', newline='\n') as handle:
    handle.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'path': str(OUTPUT), 'identity': identity(OUTPUT), 'packets': packet_counts,
                  'external_paths': len(external), 'old_candidates': result['old_candidate_count'],
                  'new_copies': result['new_copy_count'], 'differences': 0}))
