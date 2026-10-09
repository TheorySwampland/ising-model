"""Identity-only preparation of the CO packet; no mathematical computation."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'core-reference-occupation-followup'

def identity(path):
    b = path.read_bytes()
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def dump_new(path, value):
    b = (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()
    if path.exists():
        assert path.read_bytes() == b, f'refuse differing overwrite: {path}'
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b)

def copy_new(src, dst):
    assert OUT in dst.parents
    b = src.read_bytes()
    if dst.exists():
        assert dst.read_bytes() == b, f'refuse differing copy: {dst}'
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(b)

PACKETS = {
    'CP': BASE / 'history-compensator-partition-followup',
    'CP-review': BASE / 'history-compensator-partition-review',
    'KR': BASE / 'killed-reference-native-occupation',
    'KR-review': BASE / 'killed-reference-native-occupation-review',
}
FREEZE_SHA = {
    'CP': '68e12ef0f591d60c73cb036d6e2c59bd76d71ca008235aabae5cdd5189519f83',
    'CP-review': 'ce276bda8de14934eaa752a7f0f40cce9291043c08b23cc900d7621cd3181c3f',
    'KR': '958e0b0fea0993a523e463175c93c793c935c801b981cebad499c26304187c3a',
}
verified = {}
for key, directory in PACKETS.items():
    freeze = directory / 'freeze.json'
    ident = identity(freeze)
    if key in FREEZE_SHA:
        assert ident['sha256'] == FREEZE_SHA[key], (key, ident)
    doc = json.loads(freeze.read_text())
    rows = doc.get('objects', doc.get('files'))
    assert isinstance(rows, list)
    for row in rows:
        got = identity(directory / row['path'])
        for field in ('bytes', 'LF', 'CR', 'sha256'):
            assert got[field] == row[field], (key, row['path'], field)
        expected_blob = row.get('git_blob', row.get('blob'))
        assert got['git_blob'] == expected_blob, (key, row['path'], 'blob')
    verified[key] = {'source_freeze': str(freeze), **ident,
                     'bound_objects_verified': len(rows)}
    copy_new(freeze, OUT / 'provenance' / (key + '-freeze.json'))

SPECS = [
    ('CP.md', 'CP', 'target-core-partition-and-reciprocal-history.md', 'fresh complete', 'CP1–14, original laws and actual critical limits'),
    ('CP-review.md', 'CP-review', 'review-target-core-partition-and-reciprocal-history.md', 'retained complete; prior self-authored review', 'Prior CP PASS record, no independent vote for CO'),
    ('KR.md', 'KR', 'fk-domination-of-compensated-native-occupation.md', 'fresh complete', 'KR coupling, common reference, FK root average and tail'),
    ('KR-review.md', 'KR-review', 'review-fk-domination-of-compensated-native-occupation.md', 'fresh complete', 'Complete separate KR PASS, read after root PASS report'),
    ('FRA.md', 'KR', 'sources/FRA.md', 'fresh complete', 'FRA1–4 rooted moments and credited parity/FK coupling; no arm/IIC theorem used'),
    ('FRA-review.md', 'KR', 'sources/FRA-review.md', 'fresh complete', 'Full canonical FRA review; no new ancestor vote'),
    ('AD.md', 'CP', 'sources/AD.md', 'retained complete', 'Actual one-vertex projection and finite-deletion passage, from immediately preceding CP review'),
    ('NS.md', 'CP', 'sources/NS.md', 'retained complete', 'Actual two-color policy, source updates and finite cylinders, from immediately preceding CP review'),
    ('DH.md', 'CP', 'sources/DH.md', 'retained complete; prior author', 'Original P/Q, alpha, common compensated source potential; adopted through CP'),
    ('SFN.md', 'CP', 'sources/SFN.md', 'retained complete; prior author', 'Source-square payment ancestor; CP13 applied explicitly'),
]
sources = []
for name, key, rel, mode, scope in SPECS:
    src = PACKETS[key] / rel
    dst = OUT / 'sources' / name
    copy_new(src, dst)
    ident = identity(dst)
    sources.append({'path': str(dst.relative_to(OUT)), 'copied_from': str(src),
                    'bound_by_source_freeze': key, **ident,
                    'read_mode': mode, 'inclusive_read_ranges': [[1, ident['LF']]],
                    'used_scope': scope})

for key in ('CP', 'KR'):
    copy_new(PACKETS[key] / 'sources-and-scope.json',
             OUT / 'provenance' / (key + '-sources-and-scope.json'))
copy_new(PACKETS['CP-review'] / 'read-scope.json',
         OUT / 'provenance' / 'CP-review-read-scope.json')

fresh = sum(x['LF'] for x in sources if x['read_mode'] == 'fresh complete')
retained = sum(x['LF'] for x in sources if x['read_mode'].startswith('retained'))
assert (fresh, retained) == (973, 1267)
dump_new(OUT / 'sources-and-scope.json', {
    'unit': 'Ising 3.3.3', 'label': 'CO author v1', 'sources': sources,
    'verified_source_packets': verified,
    'fresh_complete_source_LF': fresh,
    'retained_complete_source_LF_including_prior_self_authored_CP_review': retained,
    'metadata_not_counted_as_mathematical_reading': True,
    'bounded_frontier_context': 'Earlier peer334/335 intake memo read completely as 198 LF; six new peer proofs not freshly read or used as CO premises. No global novelty claim.',
    'deep_ancestry': 'Primary pairing/Edwards–Sokal and other deep ancestor proofs adopted at the exact stated FRA/NS/CP interface; no fresh full primary audit claimed.',
    'roles': {'CO_author': '/root/foundation_audit',
              'root': 'Direction only; candidate recipient; no new proof step.',
              'transport_review': 'KR author; received CO candidate after KR freeze; explicitly no CO contribution.',
              'new_unit_intake': 'CP author and KR reviewer; no new CO derivation supplied.',
              'author_prior_roles': 'DH/SFN author and CP complete nonauthor reviewer, all disclosed; zero CO review votes.'},
    'mathematical_program_runs': 0,
    'new_independent_review_votes': 0,
})

objects = [{'path': str(p.relative_to(OUT)), **identity(p)}
           for p in sorted(OUT.rglob('*')) if p.is_file() and p.name != 'freeze.json']
dump_new(OUT / 'freeze.json', {
    'unit': 'Ising 3.3.3', 'label': 'CO author v1',
    'author': '/root/foundation_audit',
    'main': 'certified-core-reference-occupation.md',
    'status': 'author-frozen; complete separate nonauthor review required',
    'bound_count': len(objects), 'packet_count_including_freeze': len(objects) + 1,
    'objects': objects,
    'mathematical_program_runs': 0, 'new_independent_review_votes': 0,
    'prior_frozen_packets_and_repository_unchanged': True,
})
print(json.dumps({'packet_files': len(objects) + 1, 'bound_files': len(objects),
                  'main': identity(OUT / 'certified-core-reference-occupation.md'),
                  'freeze': identity(OUT / 'freeze.json'),
                  'fresh_source_LF': fresh, 'retained_source_LF': retained}, indent=2))
