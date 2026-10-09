from pathlib import Path
import hashlib
import json
import shutil

B = Path(__file__).resolve().parent
W = B.parents[1]
OLD = W / 'late-source-hit-frontier-followup/source-preparation'
P47 = W / 'peer-p47-capped-source-hit-intake'
SSW = W / 'own125-separated-source-intake'

def ident(path):
    raw = path.read_bytes()
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'),
                sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest())

def verify(root, expected=None):
    if expected:
        assert ident(root / 'freeze.json')['sha256'] == expected
    frozen = json.loads((root / 'freeze.json').read_text())
    objects = frozen.get('objects', frozen.get('files'))
    assert isinstance(objects, list)
    actual = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert actual == {'freeze.json'} | {o['path'] for o in objects}
    for o in objects:
        for k, value in ident(root / o['path']).items():
            assert value == o[k], (root, o['path'], k)
    return {'root': str(root), 'total_files': len(actual), 'freeze': ident(root / 'freeze.json')}

before = [verify(OLD, '7154d95c3af88f0de3bdd018cb9a20eb5f5ccef3ff4ae6aa696370a86ec15532'), verify(P47),
          verify(SSW, '399298b08746fd30e4f10d4e1cd73e46b5cd47c8ce7efc32e8e39ee487eade00')]
for name in ('sources', 'bindings', 'acquisition'):
    (B / name).mkdir()
old_ids = json.loads((OLD / 'source-identities.json').read_text())
fresh_ranges = {'QP': [[1, 301]], 'CGN': [[1, 193]], 'P47-review': [[1, 391]], 'SG': [[1, 326]],
                'CE': [[1, 350]], 'OC': [[1, 245]], 'SSW': [[182, 293]], 'SSW-review': [[70, 119]]}
sources = []
for entry in old_ids:
    origin = OLD / entry['file']
    key = origin.stem
    data = ident(origin)
    assert all(data[k] == entry[k] for k in data)
    target = B / entry['file']
    shutil.copyfile(origin, target)
    assert origin.read_bytes() == target.read_bytes()
    retained = [[1, 181]] if key == 'SSW' else ([[1, 69]] if key == 'SSW-review' else [])
    sources.append(dict(key=key, original=str(origin), copy=entry['file'], **data,
                        fresh=fresh_ranges[key], retained=retained,
                        scope='independent actual displayed source body; SSW retained remainder from own125, no author-reading inheritance'))
assert sum(x['LF'] for x in sources) == 2218
assert sum(b-a+1 for ranges in fresh_ranges.values() for a,b in ranges) == 1968
for key, oldname in [('QP','SH.md'), ('CGN','CL.md'), ('P47-review','review.md')]:
    assert (B / 'sources' / (key+'.md')).read_bytes() == (P47 / 'sources' / oldname).read_bytes()
assert (B / 'sources/SSW.md').read_bytes() == (SSW / 'sources/main.md').read_bytes()
assert (B / 'sources/SSW-review.md').read_bytes() == (SSW / 'sources/review.md').read_bytes()
acq_evidence = []
for key in ('SG', 'CE', 'OC'):
    origin = OLD / 'acquisition' / (key + '.json')
    raw = json.loads(origin.read_text())
    content = raw['result']['structuredContent']['content']
    assert content.encode('utf-8') == (B / 'sources' / (key+'.md')).read_bytes()
    assert '91eacf29f11b91d8c1ec9e4f9755552800e7e44b' in raw['url']
    target = B / 'acquisition' / origin.name
    shutil.copyfile(origin, target)
    assert target.read_bytes() == origin.read_bytes()
    acq_evidence.append(dict(key=key, url=raw['url'], original=str(origin), copy=str(target.relative_to(B)), **ident(origin), fresh_GET=False))
tree = json.loads((P47 / 'fixed-tree-projection.json').read_text())
assert tree['head'] == 'f4ec1176fae1398eedd914542f88a5c7207ce22e'
assert tree['actual_commit_tree'] == tree['commit']['tree']['sha'] == tree['tree_response_sha'] == '557b5b7d647064a4408916fc42695d5bcd8f995c'
assert tree['tree_truncated'] is False
assert ident(Path(tree['source_snapshot']))['sha256'] == tree['source_snapshot_sha256']
for name in ['QP', 'CGN', 'P47-review']:
    x = next(q for q in sources if q['key'] == name)
    assert any(q['sha'] == x['git_blob'] and q['size'] == x['bytes'] for q in tree['requested_leaves'])
bindings = [(OLD / 'freeze.json','old-preparation-freeze.json'), (OLD / 'source-identities.json','old-source-identities.json'),
            (P47 / 'freeze.json','P47-intake-freeze.json'), (P47 / 'fixed-tree-projection.json','P47-fixed-tree-projection.json'),
            (P47 / 'frozen-version-mapping.json','P47-version-mapping.json'), (P47 / 'source-identities.json','P47-source-identities.json'),
            (SSW / 'freeze.json','own125-freeze.json')]
for origin, name in bindings:
    target = B / 'bindings' / name
    shutil.copyfile(origin,target)
    assert origin.read_bytes() == target.read_bytes()
ledger = dict(reader='transport_review', candidate_seen=False, new_proof_contribution=False,
              fresh_source_LF=1968, retained_disjoint_LF=250, source_count=8, sources=sources,
              exact_acquisition_rebindings=acq_evidence, old_packet_checks=before,
              review_scope='P47 complete review newly read for QP/CGN; SSW whole review retained with 70-119 reread; SG/CE/OC separate old full reviews not newly acquired or read',
              author_locator_clarification='new_unit_intake confirmed prep has no separate SG/CE/OC review and did not claim fresh reads thereof; SSW reviewer P45-review reading is not ours',
              routing_history='broad filename and equation rg outputs truncated; one acquisition JSON raw text output truncated; not counted as full reading; all declared mathematical body ranges separately displayed without truncation',
              role='old AR/GM/BI/MI/LM/HR author; CO/GN/PSK and other review roles retained; no new ancestor votes; new candidate author new_unit_intake, no candidate received',
              execution={'math_programs':0,'received_helpers':0,'new_GETs':0,'new_primary':0,'new_review_votes':0,
                         'self_written_uv_metadata_successes':1,'metadata_failures':0,'repository_or_remote_mutations':0})
(B / 'source-identities.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
assert [verify(OLD, '7154d95c3af88f0de3bdd018cb9a20eb5f5ccef3ff4ae6aa696370a86ec15532'), verify(P47), verify(SSW, '399298b08746fd30e4f10d4e1cd73e46b5cd47c8ce7efc32e8e39ee487eade00')] == before
objects = [dict(path=str(p.relative_to(B)),**ident(p)) for p in sorted(B.rglob('*')) if p.is_file() and p != B/'freeze.json']
assert len(objects) == 21
freeze = dict(status='independent old-source preparation frozen before candidate', unit='Ising 3.3.3', original_problem='OPEN',
              candidate_seen=False, new_proof_contribution=False, new_review_votes=0, math_programs=0, received_helpers=0,
              new_GETs=0, metadata_successes=1, source_fresh_LF=1968, source_retained_LF=250,
              total_files=22,bound_count=21,objects=objects)
(B/'freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
for obj in objects:
    assert ident(B / obj['path']) == {k:v for k,v in obj.items() if k != 'path'}
assert len([p for p in B.rglob('*') if p.is_file()]) == 22
print(json.dumps({'main':ident(B/'source-preparation.md'),'freeze':ident(B/'freeze.json'),'files':22,'bound':21},ensure_ascii=False,indent=2))
