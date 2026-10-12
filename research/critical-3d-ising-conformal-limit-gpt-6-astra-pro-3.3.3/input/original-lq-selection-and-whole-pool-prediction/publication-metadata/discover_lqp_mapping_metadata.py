"""Root-written LQP mapping discovery: exact native paths and prior publication paths."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
ROOT = BASE/'oct11-root-continuation'
config = json.loads((ROOT/'lqp-packet-specs.json').read_bytes())

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def resolve(base,path):
    p = Path(path)
    return p.resolve() if p.is_absolute() else (base/p).resolve()

def records(d):
    return next(d[k] for k in ('bound_objects','bound_files','files') if isinstance(d.get(k),list))

native = {}
bindings = []
packet_counts = []
for group in config['original_packets']:
    directory = BASE/group['source_directory']
    freeze = directory/group['freeze']
    assert identity(freeze)['sha256'] == group['expected_sha256']
    rows = records(json.loads(freeze.read_bytes()))
    assert len(rows) == group['bound_count']
    resident = {freeze.resolve()}
    for index,row in enumerate(rows):
        path = resolve(directory,row['path'])
        actual = identity(path)
        expected = row.get('identity',row)
        assert 'sha256' in expected and 'git_blob' in expected
        assert all(actual[k] == expected[k] for k in actual if k in expected)
        if path.is_relative_to(directory): resident.add(path)
        bindings.append(dict(packet=group['label'],binding_index=index,
            original_declared_path=row['path'],original_resolved_path=str(path),
            expected_identity=actual,original_scope={k:v for k,v in row.items()
            if k not in ('path','identity','bytes','LF','CR','final_LF','sha256','git_blob')}))
    assert resident == {p.resolve() for p in directory.rglob('*') if p.is_file()}
    assert len(resident) == group['resident_files']
    for path in resident:
        destination = config['package']+'/'+group['label']+'/'+str(path.relative_to(directory))
        assert str(path) not in native
        native[str(path)] = dict(unit_destination=destination,local_exact_target_evidence=str(path),
            source=str(path.relative_to(BASE)),expected_identity=identity(path),packet=group['label'])
    packet_counts.append(dict(label=group['label'],bindings=len(rows),files=len(resident)))
assert len(bindings) == 290 and len(native) == 48

old = {}
for batch in ('pcr','pgr','lts','qpf','acw','gcv','eiv','wpv','bfv','bcr'):
    source = ROOT/(batch+'-root-intake')/'original-binding-publication-map.json'
    d = json.loads(source.read_bytes())
    for row in d['original_bindings']:
        path = str(Path(row['original_resolved_path']).resolve())
        old.setdefault(path,dict(unit_destination=row['unit_destination'],
            local_exact_target_evidence=row['local_exact_target_evidence'],
            prior_publication_evidence=str(source),
            identity_match_method='Exact original resolved path in earlier published original-binding map'))
for batch in ('pcr','pgr','lts','qpf','acw','gcv','eiv','wpv','bfv','bcr','fnc'):
    source = BASE/('oct12-'+batch+'-publication-v1')/'staging-manifest.json'
    d = json.loads(source.read_bytes())
    for row in d['files']:
        path = str(Path(row['source']).resolve())
        old.setdefault(path,dict(unit_destination=row['unit_path'],
            local_exact_target_evidence=row['local_stage'],prior_publication_evidence=str(source),
            identity_match_method='Exact original source path in an earlier full-readback staging manifest'))
external = {}
for row in bindings:
    path = row['original_resolved_path']
    if path in native or path in external: continue
    candidate = old.get(path)
    if candidate: assert identity(candidate['local_exact_target_evidence']) == row['expected_identity']
    external[path] = dict(original_resolved_path=path,expected_identity=row['expected_identity'],
        new_copy_required=candidate is None,**(candidate or {}))
result = dict(**config,kind='LQP exact original-binding candidates; current remote attachment pending',
    actor='/root',created_utc=datetime.now(timezone.utc).isoformat(),packet_counts=packet_counts,
    original_binding_count=len(bindings),resident_original_count=len(native),native_objects=native,
    original_bindings=bindings,external_paths=list(external.values()),
    unique_external_paths=len(external),old_candidate_count=sum(not r['new_copy_required'] for r in external.values()),
    new_copy_count=sum(r['new_copy_required'] for r in external.values()),differences=0,
    mathematical_programs=0,received_helper_execute_import_source=0)
target = ROOT/'lqp-mapping-candidates.json'
with target.open('x') as f:f.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(output=str(target),identity=identity(target),packets=packet_counts,
    original_bindings=len(bindings),resident_originals=len(native),external=len(external),
    old_candidates=result['old_candidate_count'],new_copies=result['new_copy_count'],differences=0)))

