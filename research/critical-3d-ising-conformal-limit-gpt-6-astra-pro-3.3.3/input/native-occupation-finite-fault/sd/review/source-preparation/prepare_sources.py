"""Independent NU source preparation; metadata and exact copies only."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'native-unweighted-review/source-preparation'
SRC = BASE / 'native-unweighted-followup/sources'


def ident(b):
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest())


def put(rel, b):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    assert not p.exists(), str(p)
    b.decode('utf-8')
    p.write_bytes(b)
    return dict(path=rel, **ident(b))


def write_json(rel, obj):
    return put(rel, (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode())


snap_path = BASE / 'ck-payment-initial-parent.json'
snap = json.loads(snap_path.read_text())
assert snap['head'] == 'a2987e7758971981e5e54d410fc81885e17b1cd6'
assert snap['tree']['sha'] == snap['commit']['tree']['sha']
assert not snap['tree']['truncated']
leaves = [x for x in snap['tree']['tree'] if x['type'] == 'blob']

bindings = {}
for key, directory in [
    ('CO-author', 'core-reference-occupation-followup'),
    ('CO-review', 'core-reference-occupation-review'),
    ('DG-author', 'finite-deletion-geometry-followup'),
    ('DG-review', 'finite-deletion-geometry-review')
]:
    p = BASE / directory / 'freeze.json'
    data = p.read_bytes()
    frozen = json.loads(data)
    bindings[key] = dict(directory=directory, freeze=frozen, identity=ident(data))
    put('bindings/' + key + '-freeze.json', data)

rows = [
 ('GW.md', '45f1206c384a526d29ca36b25b23be9799b6f3da8bc97fb89f28d0ce3fdb8814', '4e50b2a2418e11e5469f9fcc0b0396da0227aafa', 1018, None, None),
 ('GW-review.md', 'a0938349fc1fb21474e0a9f9cd101a4e7e17b85c29c7706d59d63966edd613e5', '50f149191ad837b89111fa9426e215e42f3665d5', 189, None, None),
 ('CT.md', 'af683cb597eceaf8fd0f9831100f8cd7b74166b2605d811bdd69bd948ba1336c', '2b6493be12992cd915ec327625fee959b443fab1', 243, None, None),
 ('CT-review.md', '2b4700ef53b23f7350392178c01fcad697ed5434e224d39924759f26ed3a6b14', '6e9002d5d4fcde6cc5ec0131b3ea6185c7448fc2', 296, None, None),
 ('CO.md', '7cb8bc60cc0d5ff85e3a85fe4d7981c3861b600dfc71350a03fa02c86b8e040e', 'f4a366fb22327ecd239de21caff12b1c9cd7db0e', 236, 'CO-author', 'certified-core-reference-occupation.md'),
 ('CO-review.md', '97c3bd738436a0318b8b9c2cb3b185743483650c099f8d33b256717223cca7f3', '9f5dba227602222f4317185f5c680e13b93b3dbd', 138, 'CO-review', 'review-certified-core-reference-occupation.md'),
 ('DG.md', 'e85e53cc36c14af397580f2f9ea161e209e6402939eaec2e690ff39e416eab36', '3ffb79bff0b468a282d36d03943bf476d915d9ab', 201, 'DG-author', 'linear-finite-deletion-and-core-kl.md'),
 ('DG-review.md', 'b5ab4b31697494cc4b446bb95ef96f1f86c2f1f45b128105aac900e2513ca5d7', 'bea19b95386fbb935316d52dce0981c0d3e17168', 139, 'DG-review', 'review-linear-finite-deletion-and-core-kl.md'),
 ('WS.md', '0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939', 'fe3991afd1fad7ddba8c4eff7e912d1d83a79382', 210, None, None),
 ('WS-review.md', '9f716f2aa443b06befd520da0cdf11da5aa355d69c7453b791b64223445186e8', '5d5f26b4888198b33ea606084bac9029806ce942', 104, None, None)
]
source_rows = []
matched_paths = []
for name, sha, blob, lines, binding, rel in rows:
    data = (SRC / name).read_bytes()
    got = ident(data)
    assert got['sha256'] == sha and got['git_blob'] == blob and got['LF'] == lines
    row = put('sources/' + name, data)
    row.update(reading='Fresh complete', read_LF=[[1, lines]], acquisition=str(SRC / name))
    if binding:
        bd = bindings[binding]
        original = BASE / bd['directory'] / rel
        assert original.read_bytes() == data
        item, = [x for x in bd['freeze']['objects'] if x['path'] == rel]
        assert all(item[k] == v for k, v in got.items())
        row.update(original_read_path=str(original), frozen_by='bindings/' + binding + '-freeze.json')
    relevant = [x for x in leaves if x['sha'] == blob and ('/work/' in x['path'] or '/msg/' in x['path'])]
    if not binding:
        assert len(relevant) == 1, (name, relevant)
    for leaf in relevant:
        assert leaf['size'] == got['bytes']
        matched_paths.append(leaf)
    row['fixed_tree_exact_canonical_paths'] = [x['path'] for x in relevant]
    source_rows.append(row)

write_json('snapshot-binding.json', {
    'provided_snapshot': str(snap_path), 'provided_snapshot_identity': ident(snap_path.read_bytes()),
    'head': snap['head'], 'true_tree': snap['tree']['sha'], 'untruncated': True,
    'matched_exact_objects': matched_paths,
    'scope': 'Only these old canonical source paths are rebound. This is not a new remote fetch or full semantic tree audit.'
})
assert sum(x['LF'] for x in source_rows) == 2774
write_json('read-scope.json', {
    'reviewer': '/root/transport_review', 'candidate_author': '/root/new_unit_intake',
    'phase': 'Independent old-source preparation before reading new candidate',
    'candidate_main_ledger_request_helpers_read': False,
    'precontact': 'Root candidate scope announcement; author old-source paths and pins only. No new proof step supplied by reviewer.',
    'roles': 'KR author; prior CO/CK/SFN reviewer; none provides a new ancestor vote.',
    'sources': source_rows, 'fresh_complete_source_LF': 2774,
    'new_review_votes': 0, 'mathematical_program_runs': 0, 'received_helpers_executed': 0,
    'successful_uv_metadata_invocations_in_this_preparation': 1,
    'primary_scope': 'No fresh full ADC/MMS/FE/ID/OL or deeper primary-paper audit. Use exact reviewed GW/CT/CO/DG/WS interfaces.',
    'execution_note': 'One filename search returned no matches (exit1); not a program error or mathematical test.'
})
objects = [dict(path=str(p.relative_to(OUT)), **ident(p.read_bytes()))
           for p in sorted(OUT.rglob('*')) if p.is_file()]
assert len(objects) == 18, len(objects)
freeze = write_json('freeze.json', {
    'unit': 'Ising 3.3.3', 'reviewer': '/root/transport_review',
    'status': 'Independent source preparation frozen before candidate read; no candidate verdict',
    'fresh_complete_source_LF': 2774, 'mathematical_program_runs': 0,
    'new_independent_review_votes': 0, 'objects': objects
})
print(json.dumps(dict(freeze=freeze, total_files=len(objects)+1, bound_objects=len(objects)), indent=2))
