from pathlib import Path
import hashlib
import json
import shutil

B = Path(__file__).resolve().parent
W = B.parents[1]
A = W / 'physical-spin-natural-kernel-followup'
R = W / 'physical-spin-natural-kernel-continuation-review'
P = W / 'physical-spin-natural-kernel-review/source-preparation'

def identity(path):
    raw = path.read_bytes()
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'),
                sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest())

def verify_packet(root, sha, count):
    assert identity(root / 'freeze.json')['sha256'] == sha
    members = json.loads((root / 'freeze.json').read_text())['objects']
    files = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert len(files) == count
    assert files == {'freeze.json'} | {o['path'] for o in members}
    for o in members:
        actual = identity(root / o['path'])
        for k in actual:
            assert actual[k] == o[k], (root, o['path'], k)
    return identity(root / 'freeze.json')

pins = [(A, '76a165360f7c42d79e4946db906ad2ca27c50582f4b56aeb84ade25c9a1dfbe4', 35),
        (R, 'c4313c48a4579a857718f117be2df2507a4a3d7b7051b4829eaeb95340abcc8a', 68),
        (P, 'eb0c8f453c7636238356278b2da95160659e82352917230d4b36d0496ba41cea', 29)]
before = [verify_packet(*x) for x in pins]
(B / 'sources').mkdir()
(B / 'bindings').mkdir()
sources = []
fresh = {'GN-review': [(1, 63)], 'FKM-review': [(1, 75)], 'NFK-review': [(50, 100)], 'PCC-review': [(1, 65)]}
origins = {k: P / 'sources' / (k + '.md') for k in ['GN', 'GN-review', 'FKM', 'FKM-review', 'NFK', 'NFK-review', 'PCC', 'PCC-review']}
origins['PSK'] = A / 'physical-spin-parity-and-whole-record-approximation.md'
origins['PSK-review'] = R / 'review-physical-spin-parity-and-whole-record-approximation.md'
for key, origin in origins.items():
    target = B / 'sources' / (key + '.md')
    shutil.copyfile(origin, target)
    assert origin.read_bytes() == target.read_bytes()
    data = identity(origin)
    fresh_ranges = fresh.get(key, [])
    fresh_rows = {i for a, b in fresh_ranges for i in range(a, b + 1)}
    retained = []
    start = None
    for i in range(1, data['LF'] + 2):
        is_retained = i <= data['LF'] and i not in fresh_rows
        if is_retained and start is None:
            start = i
        if not is_retained and start is not None:
            retained.append([start, i - 1])
            start = None
    sources.append(dict(key=key, original=str(origin), copy=str(target.relative_to(B)), **data,
                        fresh_reread=fresh_ranges, retained_read_ranges=retained,
                        retained_provenance='actual prior GN/PSK preparation and complete reviews; not inherited from author preparation'))

bindings = [(A / 'freeze.json', 'PSK-author-freeze.json'), (R / 'freeze.json', 'PSK-review-freeze.json'),
            (R / 'evidence.json', 'PSK-review-evidence.json'), (P / 'freeze.json', 'PSK-preparation-freeze.json'),
            (P / 'source-identities.json', 'PSK-preparation-source-identities.json')]
for origin, name in bindings:
    target = B / 'bindings' / name
    shutil.copyfile(origin, target)
    assert target.read_bytes() == origin.read_bytes()
assert sum(s['LF'] for s in sources) == 1568
assert sum(b - a + 1 for ranges in fresh.values() for a, b in ranges) == 254
ledger = dict(reader='transport_review', candidate_seen=False, new_proof_contribution=False,
              fresh_reread_LF=254, retained_disjoint_LF=1314, total_source_LF=1568,
              sources=sources, author_packet_checks=[{'root': str(t[0]), **v} for t, v in zip(pins, before)],
              role='GN/PSK reviewer; AR/GM/BI/MI/LM/HR author and CO reviewer retained; no new ancestor votes',
              execution={'mathematical_programs': 0, 'received_helpers': 0, 'new_GETs': 0, 'new_primary': 0,
                         'new_review_votes': 0, 'self_written_uv_metadata_successes': 1, 'metadata_failures': 0})
(B / 'source-identities.json').write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + '\n')
assert [verify_packet(*x) for x in pins] == before
objects = [{'path': str(p.relative_to(B)), **identity(p)} for p in sorted(B.rglob('*')) if p.is_file() and p != B / 'freeze.json']
assert len(objects) == 18
freeze = dict(status='independent old-source preparation frozen before successor candidate', unit='Ising 3.3.3',
              original_problem='OPEN', candidate_seen=False, new_proof_contribution=False, new_review_votes=0,
              mathematical_programs=0, received_helpers=0, new_GETs=0, metadata_successes=1,
              fresh_reread_LF=254, retained_disjoint_LF=1314, total_files=19, bound_count=18, objects=objects)
(B / 'freeze.json').write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + '\n')
assert len([p for p in B.rglob('*') if p.is_file()]) == 19
for o in objects:
    assert identity(B / o['path']) == {k: v for k, v in o.items() if k != 'path'}
print(json.dumps({'main': identity(B / 'source-preparation.md'), 'freeze': identity(B / 'freeze.json'), 'files': 19, 'bound': 18}, ensure_ascii=False, indent=2))
