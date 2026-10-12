"""Own CMU receipt: UTF-8 identities, direct bindings, resident copies only.
No mathematical computation and no execution/import of received scripts.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
AUTHOR = BASE / 'oct11-main-frontier-audit/post-qsr-original-pool-response-route'
OWN = BASE / 'oct11-source-response-route/cmu-review'
FREEZE = AUTHOR / 'candidate-freeze.json'
EXPECTED_FREEZE = '701239da61f62792c7fac5063afd94c59cdf39ca6e3fe23a2b484ff63866e2cd'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def identity(data):
    data.decode('utf-8')
    return {
        'bytes': len(data),
        'LF': data.count(b'\n'),
        'CR': data.count(b'\r'),
        'final_LF': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest(),
    }

started = datetime.now(timezone.utc).isoformat()
freeze_data = FREEZE.read_bytes()
freeze_id = identity(freeze_data)
assert freeze_id['sha256'] == EXPECTED_FREEZE
manifest = json.loads(freeze_data)
objects = manifest['bound_objects']
assert len(objects) == manifest['bound_count'] == 66
assert len({item['path'] for item in objects}) == len(objects)
rows = []
resident_names = []
checks = []
raw_by_path = {}
for item in objects:
    path = Path(item['path'])
    assert path.is_absolute()
    data = path.read_bytes()
    actual = identity(data)
    differences = {key: {'expected': item[key], 'actual': actual[key]} for key in KEYS if actual[key] != item[key]}
    assert not differences, (str(path), differences)
    resident = path.is_relative_to(AUTHOR)
    assert resident == (item['kind'] == 'resident')
    if resident:
        resident_names.append(str(path.relative_to(AUTHOR)))
        raw_by_path[path] = data
    rows.append({
        'index': len(rows) + 1,
        'author_kind': item['kind'],
        'canonical_path': str(path),
        'actual_identity': actual,
        'matches_all_declared_identity_fields': True,
        'copy_path': str(OWN / 'received' / path.relative_to(AUTHOR)) if resident else None,
        'personal_semantic_reading_status_at_receipt': 'byte identity only; mathematical and semantic coverage recorded separately',
    })
    checks.append({'path': str(path), 'identity_fields_checked': list(KEYS), 'differences': differences})

assert len(resident_names) == 16
actual_author_set = sorted(str(path.relative_to(AUTHOR)) for path in AUTHOR.rglob('*') if path.is_file())
expected_author_set = sorted(resident_names + ['candidate-freeze.json'])
assert actual_author_set == expected_author_set, (actual_author_set, expected_author_set)
main_path = Path(manifest['main_path'])
main_id = identity(main_path.read_bytes())
assert main_id == manifest['main_identity']
assert manifest['formula_tags'] == ['CMU' + str(number) for number in range(1, 28)]

destination = OWN / 'received'
assert not destination.exists(), 'Receipt copy directory already exists; refusing overwrite'
destination.mkdir()
for path, data in raw_by_path.items():
    target = destination / path.relative_to(AUTHOR)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as stream:
        stream.write(data)
    assert target.read_bytes() == data
with (destination / 'candidate-freeze.json').open('xb') as stream:
    stream.write(freeze_data)
assert (destination / 'candidate-freeze.json').read_bytes() == freeze_data
copy_set = sorted(str(path.relative_to(destination)) for path in destination.rglob('*') if path.is_file())
assert copy_set == expected_author_set

report = {
    'actor': '/root/source_response_route',
    'kind': 'Fresh own CMU complete direct metadata reception, not proof review',
    'started_utc': started,
    'completed_utc': datetime.now(timezone.utc).isoformat(),
    'author_freeze': {'path': str(FREEZE), **freeze_id},
    'author_main': {'path': str(main_path), **main_id},
    'bound_count': len(rows),
    'resident_bound': len(resident_names),
    'external_bound': len(rows) - len(resident_names),
    'resident_files_including_freeze': len(copy_set),
    'author_resident_file_set': actual_author_set,
    'received_copy_set': copy_set,
    'rows': rows,
    'direct_identity_checks': checks,
    'all_direct_bound_identities_match': True,
    'resident_copies_equal_original_bytes': True,
    'root_execution_inherited': False,
    'mathematical_programs': 0,
    'received_helpers_executed_imported_sourced_or_adapted': 0,
    'remote_GET_or_writes': 0,
    'old_or_author_objects_modified': 0,
    'mathematical_verdict': None,
}
output = OWN / 'candidate-reception-verification.json'
with output.open('x', encoding='utf-8') as stream:
    json.dump(report, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps({key: report[key] for key in ('started_utc', 'completed_utc', 'bound_count', 'resident_bound', 'external_bound', 'resident_files_including_freeze', 'all_direct_bound_identities_match', 'resident_copies_equal_original_bytes')}, ensure_ascii=False))
print(json.dumps({'report_path': str(output), 'identity': identity(output.read_bytes())}, ensure_ascii=False))
