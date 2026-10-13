from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

# Own newly written finite identity checks. No received Python is imported.
ROOT = Path('/workspace/scratch/028fc82c1e64')
HERE = ROOT / 'oct13-static-pair-sum-complete-review'
CAND = ROOT / 'oct13-original-static-pair-sum-route'
PREP = ROOT / 'oct13-static-pair-sum-old-source-preparation'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
OWN = ('opening-and-contact-record.md', 'review_metadata.py', 'candidate-reception.json',
    'complete-independent-review.md', 'formula-and-request-coverage.md',
    'sources-reading-and-contributions.md', 'execution-and-final-readback.md', 'final-readback.md')
PINS = {
    CAND / 'all-real-static-pair-bounds-and-logarithmic-first-power-costs.md':
        dict(bytes=22848, LF=348, CR=0, final_LF=True,
        sha256='58ccec5efb35ef2a1be5f03d179263b670ea8b76fc9d9d8100e9000e9f7b8668',
        git_blob='75f82c49e6631a16ab084631f202283ceb12099d'),
    CAND / 'candidate-freeze.json': dict(bytes=4548, LF=151, CR=0, final_LF=True,
        sha256='4f1369317f77b815e8b29a4eaefdf0b1ae9d43e4420fed583652812658cef536',
        git_blob='b8fef85b2bb3b33e87773c3578d18248c47c5a06'),
    PREP / 'preparation-freeze.json': dict(bytes=21019, LF=90, CR=0, final_LF=True,
        sha256='1b0df5659c9f05c7dd374e8ce71b190fd88ae7987b78aa90d5499b66006aacc5',
        git_blob='4c69806ea55955ce55f0464a8ee1ad790e62c6bf'),
}

def now():
    return datetime.now(timezone.utc).isoformat()

def ident(path):
    path = Path(path)
    assert path.is_absolute() and path.is_relative_to(ROOT)
    assert path.name != 'AGENTS2.md' and not path.is_symlink()
    raw = path.read_bytes()
    raw.decode('utf-8')
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'),
        final_LF=raw.endswith(b'\n'), sha256=hashlib.sha256(raw).hexdigest(),
        git_blob=hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest())

def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def exact_files(base):
    return sorted(str(p.relative_to(base)) for p in base.rglob('*') if p.is_file())

def save_new(path, record):
    with Path(path).open('x', encoding='utf-8', newline='\n') as stream:
        stream.write('{\n')
        pairs = list(record.items())
        for index, (key, value) in enumerate(pairs):
            comma = ',' if index < len(pairs) - 1 else ''
            if isinstance(value, list) and value:
                stream.write('  ' + json.dumps(key) + ': [\n')
                for pos, item in enumerate(value):
                    stream.write('    ' + json.dumps(item, ensure_ascii=False, separators=(',', ':')) + (',' if pos < len(value) - 1 else '') + '\n')
                stream.write('  ]' + comma + '\n')
            else:
                stream.write('  ' + json.dumps(key) + ': ' + json.dumps(value, ensure_ascii=False) + comma + '\n')
        stream.write('}\n')

def capture():
    files = {}
    matches = 0
    def check(path, expected):
        nonlocal matches
        path = Path(path)
        got = ident(path)
        files[str(path)] = got
        for key, value in expected.items():
            assert got[key] == value, (str(path), key)
        matches += 1
        return got
    for path, expected in PINS.items():
        check(path, expected)
    frozen = read_json(CAND / 'candidate-freeze.json')
    names = [row['path'] for row in frozen['bound_objects']] + ['candidate-freeze.json']
    assert exact_files(CAND) == sorted(names)
    for row in frozen['bound_objects']:
        path = CAND / row['path']
        assert path.resolve().is_relative_to(CAND)
        check(path, row['identity'])
    source_spec = read_json(CAND / 'source-specification.json')
    receipt = read_json(CAND / 'source-identities.json')
    receipt_map = {(row['kind'], row['path']): row for row in receipt['bound_objects']}
    assert len(receipt_map) == 16
    for row in source_spec['sources']:
        key = ('external', row['path'])
        assert receipt_map[key]['label'] == row['label']
        got = check(ROOT / row['path'], row['expected'])
        assert got == receipt_map[key]['identity']
    for row in source_spec['resident_navigation']:
        key = ('navigation', row['path'])
        got = check(CAND / row['path'], row['expected'])
        assert got == receipt_map[key]['identity']
    assert source_spec['primary_web_source'] == receipt['primary_web_source']
    old = read_json(PREP / 'preparation-freeze.json')
    assert exact_files(PREP) == sorted(old['exact_files'])
    for row in old['bound_members'] + old['external_objects']:
        check(row['path'], row['identity'])
    return dict(UTC=now(), actor='/root/p70_source_recovery', role='complete SPL independent review byte reception',
        external_objects=[dict(path=path, identity=value) for path, value in sorted(files.items())],
        identity_statements=matches, candidate_files=sorted(names),
        supplied_source_objects=len(source_spec['sources']), navigation_objects=1,
        source_spec_receipt_joins=16, unchanged_pure_preparation_files=old['exact_files'],
        scope='Exact delivered SPL, 15 direct old objects, and own prior frozen preparation identity domain; no source-helper execution or recursive ancestor replay.',
        differences=[])

mode = sys.argv[1]
if mode == 'capture':
    data = capture()
    save_new(HERE / 'candidate-reception.json', data)
    print(json.dumps(dict(UTC=data['UTC'], distinct=len(data['external_objects']),
        comparisons=data['identity_statements'], candidate_files=len(data['candidate_files']), differences=[])))
elif mode == 'freeze':
    earlier = read_json(HERE / 'candidate-reception.json')
    current = capture()
    assert current['external_objects'] == earlier['external_objects']
    assert exact_files(HERE) == sorted(OWN)
    data = dict(UTC=now(), actor='/root/p70_source_recovery', scope='One whole nonauthor SPL-v1 review; report defines verdict and qualifications.',
        bound_members=[dict(path=str(HERE / name), identity=ident(HERE / name)) for name in sorted(OWN)],
        external_objects=current['external_objects'], exact_files=sorted(list(OWN) + ['review-freeze.json']),
        mathematics='All proof checking manual; received helpers inert.', differences=[])
    save_new(HERE / 'review-freeze.json', data)
    print(json.dumps(dict(UTC=data['UTC'], members=len(OWN), external=len(data['external_objects']), freeze=ident(HERE / 'review-freeze.json'), differences=[])))
elif mode == 'check':
    data = read_json(HERE / 'review-freeze.json')
    assert exact_files(HERE) == data['exact_files']
    for row in data['bound_members'] + data['external_objects']:
        assert ident(row['path']) == row['identity'], row['path']
    current = capture()
    assert current['external_objects'] == data['external_objects']
    print(json.dumps(dict(UTC=now(), checked=len(data['bound_members']) + len(data['external_objects']), freeze=ident(HERE / 'review-freeze.json'), differences=[])))
else:
    raise ValueError('Unknown finite metadata mode')
