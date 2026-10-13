"""Root-authored finite JSON/path/identity joins; no mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64').resolve()
PREP = BASE / 'oct13-static-pair-sum-publication-preparation'
ROOT = BASE / 'oct13-spl-osf-root-intake'

def safe(value):
    path = Path(value)
    if not path.is_absolute():
        path = BASE / path
    assert not path.is_symlink()
    path = path.resolve()
    assert path.is_relative_to(BASE) and path.is_file()
    assert not any('AGENTS2' in x for x in path.parts)
    assert 'oct12-peer337-sbr-source-intake' not in path.parts
    return path

def identity(path):
    data = safe(path).read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())

map_path = PREP / 'original-binding-publication-map.json'
map_id = identity(map_path)
assert map_id['sha256'] == '9a961152e0343ffd0056d572dad5bff46759f16b09850788f52c37410804dced'
mapping = json.loads(map_path.read_bytes())
assert mapping['all_identity_and_fileset_differences'] == 0
registry = mapping['original_object_registry']
for value in registry.values():
    assert identity(value['original_path']) == value['identity']
direct = json.loads((ROOT / 'direct-reception-identities.json').read_bytes())
joined = {}
for row in direct['rows']:
    path = str(safe(row['path']))
    assert path in registry
    actual = registry[path]['identity']
    assert all(actual[k] == v for k, v in row['actual'].items())
    joined[path] = dict(original_path=path, identity=actual,
                        publication_target=registry[path]['publication_target'])
assert len(joined) == 115
result = dict(actor='/root', unit='Ising 3.3.3', checked_utc=datetime.now(timezone.utc).isoformat(),
              map_identity=map_id, original_objects_rechecked=len(registry),
              original_binding_count=mapping['original_binding_count'],
              previous_direct_statements=len(direct['rows']),
              previous_direct_distinct_objects=len(joined),
              previous_direct_objects_in_publication=[joined[k] for k in sorted(joined)],
              differences=0, semantic_readings_added=0, independent_votes_added=0,
              received_helpers_executed_imported_sourced_adapted=0,
              mathematical_programs=0, original_problem='OPEN')
output = ROOT / 'current-map-reception.json'
with output.open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(output=str(output), identity=identity(output),
                     original_objects=len(registry), joined_objects=len(joined), differences=0)))
