from pathlib import Path
import hashlib, json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = Path(__file__).resolve().parent
OLD = BASE / 'native-prediction-frontier-followup/source-preparation'

def ident(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def check(data, row):
    got = ident(data)
    for key in got:
        if key in row:
            assert got[key] == row[key], (row.get('path', row.get('label')), key)
    return got

def write_new(rel, data):
    dest = OUT / rel
    assert not dest.exists(), str(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)

def dump(rel, obj):
    write_new(rel, (json.dumps(obj, ensure_ascii=False, indent=2)+'\n').encode())

old_freeze = (OLD/'freeze.json').read_bytes()
assert ident(old_freeze)['sha256'] == '2412afdcac004f35df3705b125cc1c8210b7ca1b44556641c7ee785fc5997ecc'
snapshot = {}
for row in json.loads(old_freeze)['objects']:
    data = (OLD/row['path']).read_bytes()
    check(data, row)
    snapshot[str(OLD/row['path'])] = data
snapshot[str(OLD/'freeze.json')] = old_freeze
write_new('bindings/locator-preparation-freeze.json', old_freeze)
write_new('bindings/locator-identities.json', (OLD/'identities.json').read_bytes())
rows = json.loads((OLD/'identities.json').read_bytes())['sources']
fresh = {'SP', 'SP-review', 'LH', 'CD'}
sources = []
for row in rows:
    data = (OLD/row['copy_path']).read_bytes()
    got = check(data, row)
    write_new(row['copy_path'], data)
    sources.append({**row, **got, 'read_by': 'foundation_audit',
                    'reading': 'fresh full' if row['label'] in fresh else 'retained personal full',
                    'read_ranges_LF': [[1, got['LF']]],
                    'binding': 'bindings/locator-preparation-freeze.json'})
for name in ['CD.json', 'LH-review-correction.json', 'SNC-correction.json']:
    write_new('bindings/'+name, (OLD/'bindings'/name).read_bytes())
for name in ['SP.GET.json', 'SP-review.GET.json']:
    write_new('acquisition/'+name, (OLD/'acquisition'/name).read_bytes())

hp_path = BASE/'shared-avoidance-review/current-hit-prediction.md'
hp = hp_path.read_bytes()
hp_manifest_path = BASE/'shared-avoidance-review/source-manifest.json'
hp_manifest = hp_manifest_path.read_bytes()
hp_row = next(x for x in json.loads(hp_manifest) if x['name'] == hp_path.name)
got = check(hp, hp_row)
assert got['LF'] == 474
write_new('sources/HP.md', hp)
write_new('bindings/HP-source-manifest.json', hp_manifest)
snapshot[str(hp_path)] = hp
snapshot[str(hp_manifest_path)] = hp_manifest
sources.append({'label': 'HP', 'source_path': str(hp_path), 'copy_path': 'sources/HP.md', **got,
                'read_by': 'foundation_audit', 'reading': 'fresh full', 'read_ranges_LF': [[1,474]],
                'binding': 'bindings/HP-source-manifest.json',
                'independent_review_scope': 'No separate complete HP review claimed; P21 complete review separately read.'})
fresh_lf = sum(x['LF'] for x in sources if x['reading'] == 'fresh full')
retained_lf = sum(x['LF'] for x in sources if x['reading'] == 'retained personal full')
assert (fresh_lf, retained_lf) == (1409,426)
dump('identities-and-reading.json', {'status': 'independent candidate-before-access old-source preparation',
     'sources': sources, 'fresh_full_LF': fresh_lf, 'retained_disjoint_full_LF': retained_lf,
     'total_distinct_LF': fresh_lf+retained_lf, 'new_ancestor_votes': 0,
     'candidate_access_before_freeze': False, 'candidate_proof_contributions': 0})
for path, data in snapshot.items():
    assert Path(path).read_bytes() == data, path
dump('execution.json', {'self_written_uv_metadata_success': 1, 'self_written_uv_metadata_failure': 0,
     'mathematical_programs': 0, 'received_helper_execution': 0, 'new_GET': 0, 'new_primary': 0,
     'repository_writes': 0, 'remote_writes': 0, 'old_objects_verified_unchanged': len(snapshot),
     'old_objects': [{'path': p, **ident(v)} for p,v in snapshot.items()],
     'note': 'Only this self-written metadata program was run; received seal_preparation.py was hash-checked and never executed or copied.'})
objects = [{'path': str(p.relative_to(OUT)), **ident(p.read_bytes())}
           for p in sorted(OUT.rglob('*')) if p.is_file()]
assert not (OUT/'freeze.json').exists()
dump('freeze.json', {'status': 'frozen independent old-source preparation; zero new review votes',
     'bound_count': len(objects), 'objects': objects})
for row in objects:
    check((OUT/row['path']).read_bytes(), row)
print(json.dumps({'files': len(objects)+1, 'bound': len(objects),
                 'main': ident((OUT/'source-preparation.md').read_bytes()),
                 'freeze': ident((OUT/'freeze.json').read_bytes()),
                 'fresh_full_LF': fresh_lf, 'retained_full_LF': retained_lf}, indent=2))
