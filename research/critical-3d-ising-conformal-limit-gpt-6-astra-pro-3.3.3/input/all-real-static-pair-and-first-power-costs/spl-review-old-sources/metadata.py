from pathlib import Path
import datetime
import hashlib
import json
import sys

# Newly authored finite byte/JSON metadata only; no received executable is loaded.
ROOT = Path('/workspace/scratch/028fc82c1e64')
HERE = ROOT / 'oct13-static-pair-sum-old-source-preparation'
CAND = ROOT / 'oct12-original-first-power-mixed-cost-route'
REVIEW = ROOT / 'oct13-first-power-complete-review'
ACCEPT = ROOT / 'oct13-first-power-author-acceptance'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
MEMBERS = sorted(('opening-before-source-reading.md', 'metadata.py',
    'primary-dcp-theorem13-reception.md', 'source-identities.json',
    'old-source-contracts.md', 'reading-and-roles.md',
    'execution-and-final-readback.md', 'final-readback.md'))
PINS = {
    str(CAND / 'candidate-freeze.json'): '07bdafb1fa0ea0e6d829010683a9cdc210fd4570fe192a3f6fa7bbcad2b5efd1',
    str(CAND / 'original-first-power-marked-kernels-and-j-cost.md'): '1b70a356e6b1f56f57cb439e928b40534f74e12b0446b89a4633a01bee4116f0',
    str(REVIEW / 'review-freeze.json'): '095b80f9f5c1ac4be350e316f4f3aa79ecf0bb34bdd94471b4ed6799acc65821',
    str(REVIEW / 'complete-independent-review.md'): '7ef8265881aa2ac5c2a83d08d3abddf826f3b0999b5c170daad0eadbe14a5fce',
    str(ACCEPT / 'actual-author-response.md'): '802a794231eed173cc8d5def22153e66180f0ab40d64a7263d1106d476ea9d47',
    str(ROOT / 'oct13-peer336-all-real-old-source-preparation/reading-and-roles.md'): '404aeeee7e281910b06d98cf4bcf9552321a0798545d5cd96f2d96c62d359d5b',
    str(ROOT / 'oct13-ordinary-completion-complete-review/source-reading-and-contributions.md'): '0de6b80e1332a026a59c3b5b7c20c3405936b100071c91c0a9c1535c20db364b',
}

def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def identity(path):
    p = Path(path)
    assert p.is_absolute() and p.is_relative_to(ROOT)
    assert p.name != 'AGENTS2.md' and not p.is_symlink()
    data = p.read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
        final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
        git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())

def parse(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def write_new(path, obj):
    with Path(path).open('x', encoding='utf-8', newline='\n') as out:
        out.write('{\n')
        items = list(obj.items())
        for index, (key, value) in enumerate(items):
            suffix = ',' if index + 1 < len(items) else ''
            if isinstance(value, list) and value:
                out.write('  ' + json.dumps(key) + ': [\n')
                for pos, row in enumerate(value):
                    out.write('    ' + json.dumps(row, ensure_ascii=False, separators=(',', ':')) + (',' if pos + 1 < len(value) else '') + '\n')
                out.write('  ]' + suffix + '\n')
            else:
                out.write('  ' + json.dumps(key) + ': ' + json.dumps(value, ensure_ascii=False) + suffix + '\n')
        out.write('}\n')

def receive():
    measured = {}
    comparisons = []
    sets = []
    def get(path):
        key = str(path)
        if key not in measured:
            measured[key] = identity(key)
        return measured[key]
    def compare(row, origin):
        got = get(row['path'])
        assert all(got[key] == row['identity'][key] for key in FIELDS), (origin, row['path'])
        comparisons.append(dict(origin=origin, path=row['path']))
    for path, sha in PINS.items():
        assert get(path)['sha256'] == sha, path
    for base, filename, member_key in ((CAND, 'candidate-freeze.json', 'bound_objects'),
            (REVIEW, 'review-freeze.json', 'bound_members'),
            (ACCEPT, 'author-acceptance-freeze.json', 'bound_objects')):
        frozen = parse(base / filename)
        get(base / filename)
        declared = sorted([Path(row['path']).name for row in frozen[member_key]] + [filename])
        actual = sorted(p.name for p in base.iterdir())
        assert actual == declared, base
        sets.append(dict(path=str(base), files=declared))
        for row in frozen[member_key]:
            assert Path(row['path']).parent == base
            compare(row, filename + ':members')
        for key in ('direct_old_objects', 'external_objects'):
            for row in frozen.get(key, []):
                compare(row, filename + ':' + key)
    for path, key in ((REVIEW / 'received-object-identities.json', 'external_objects'),
            (ACCEPT / 'reception-identities.json', 'bound_objects'),
            (CAND / 'source-identities.json', 'objects')):
        for row in parse(path)[key]:
            compare(row, str(path.relative_to(ROOT)))
    source_rows = parse(CAND / 'source-identities.json')['objects']
    source_by_id = {row['id']: row for row in source_rows}
    supplied = 0
    for row in parse(CAND / 'source-specification.json')['objects']:
        direct = source_by_id[row['id']]
        assert row['path'] == direct['path']
        for key, value in row['expected'].items():
            assert get(row['path'])[key] == value, (row['id'], key)
        supplied += bool(row['expected'])
    for short in ('GRM', 'ATR'):
        for suffix, sid in (('main', 'main'), ('review', 'review'), ('acceptance', 'author-acceptance')):
            copy = ROOT / 'oct13-peer336-all-real-old-source-preparation/sources' / (short + '-' + suffix + '.md')
            source = source_by_id[short + '-' + sid]
            assert get(copy) == get(source['path']), str(copy)
    return dict(UTC=stamp(), actor='/root/p70_source_recovery', task='pure old-source preparation; zero votes',
        measured_objects=[dict(path=path, identity=value) for path, value in sorted(measured.items())],
        six_field_statements=len(comparisons), sha256_pins_checked=len(PINS),
        source_joins=len(source_rows), earlier_nonempty_expectations=supplied,
        retained_GRM_ATR_copy_equalities=6, exact_source_file_sets=sets,
        scope='Three immediate FPM packets, their direct 22 old bindings and two own reading ledgers; no recursive ancestor replay or mathematical execution.',
        differences=[])

mode = sys.argv[1]
if mode == 'receive':
    result = receive()
    write_new(HERE / 'source-identities.json', result)
    print(json.dumps(dict(UTC=result['UTC'], objects=len(result['measured_objects']),
        six_field_statements=result['six_field_statements'], pins=result['sha256_pins_checked'],
        file_sets=len(result['exact_source_file_sets']), differences=[])))
elif mode == 'freeze':
    original = parse(HERE / 'source-identities.json')
    current = receive()
    assert original['measured_objects'] == current['measured_objects']
    assert sorted(p.name for p in HERE.iterdir()) == MEMBERS
    result = dict(UTC=stamp(), actor='/root/p70_source_recovery', task='pure old-source preparation',
        new_mathematics=0, new_independent_votes=0,
        bound_members=[dict(path=str(HERE / name), identity=identity(HERE / name)) for name in MEMBERS],
        external_objects=current['measured_objects'], exact_files=MEMBERS + ['preparation-freeze.json'],
        differences=[], limitations='No SPL body opened before this freeze; no positive-response live body or received helper executed; original target OPEN.')
    write_new(HERE / 'preparation-freeze.json', result)
    print(json.dumps(dict(UTC=result['UTC'], members=len(MEMBERS), external=len(current['measured_objects']),
        freeze=identity(HERE / 'preparation-freeze.json'), differences=[])))
elif mode == 'check':
    frozen = parse(HERE / 'preparation-freeze.json')
    assert sorted(p.name for p in HERE.iterdir()) == sorted(frozen['exact_files'])
    for row in frozen['bound_members'] + frozen['external_objects']:
        assert identity(row['path']) == row['identity'], row['path']
    current = receive()
    assert current['measured_objects'] == frozen['external_objects']
    print(json.dumps(dict(UTC=stamp(), checked=len(frozen['bound_members']) + len(frozen['external_objects']),
        freeze=identity(HERE / 'preparation-freeze.json'), differences=[])))
else:
    raise ValueError('Unknown finite metadata mode')
