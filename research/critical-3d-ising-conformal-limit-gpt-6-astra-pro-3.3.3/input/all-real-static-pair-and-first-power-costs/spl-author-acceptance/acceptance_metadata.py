"""Fresh SPL author-reception metadata only; no source program or mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct13-static-pair-sum-author-acceptance'
CAND = BASE / 'oct13-original-static-pair-sum-route'
REVIEW = BASE / 'oct13-static-pair-sum-complete-review'
FREEZE = OUT / 'author-acceptance-freeze.json'

def now():
    return datetime.now(timezone.utc).isoformat()

def identity(path):
    path = Path(path).resolve()
    assert path.is_relative_to(BASE)
    data = path.read_bytes()
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()}

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def write_new(path, value):
    assert Path(path).parent == OUT
    with Path(path).open('x', encoding='utf-8', newline='\n') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')

def files(root):
    return sorted(str(p.relative_to(root)) for p in root.rglob('*') if p.is_file())

def receive():
    objects = {}
    counts = {'identity_statements': 0, 'identity_fields': 0, 'exact_sets': 0}
    def compare(path, expected):
        path = Path(path).resolve()
        got = objects.setdefault(str(path), identity(path))
        for key, value in expected.items():
            assert got[key] == value, (str(path), key, got[key], value)
        counts['identity_statements'] += 1
        counts['identity_fields'] += len(expected)
    compare(CAND / 'all-real-static-pair-bounds-and-logarithmic-first-power-costs.md',
            {'bytes':22848,'LF':348,'CR':0,'final_LF':True,'sha256':'58ccec5efb35ef2a1be5f03d179263b670ea8b76fc9d9d8100e9000e9f7b8668','git_blob':'75f82c49e6631a16ab084631f202283ceb12099d'})
    compare(CAND / 'candidate-freeze.json',
            {'bytes':4548,'LF':151,'CR':0,'final_LF':True,'sha256':'4f1369317f77b815e8b29a4eaefdf0b1ae9d43e4420fed583652812658cef536','git_blob':'b8fef85b2bb3b33e87773c3578d18248c47c5a06'})
    compare(REVIEW / 'complete-independent-review.md',
            {'bytes':19911,'LF':141,'CR':0,'final_LF':True,'sha256':'131e842cc63b5f115bb5cc52a1276da81f282f01e26abe61fbbe181d040b89e5','git_blob':'0e39ae905d8d9ae85ccf3af530a5c46745797fb8'})
    compare(REVIEW / 'review-freeze.json',
            {'bytes':27618,'LF':110,'CR':0,'final_LF':True,'sha256':'725369962ae08072d02172709dae88012013ed0519c8ca185b3e328880db2402','git_blob':'da50cba1db590bda55928cdf24b10e2703b3b9a8'})
    cf, rf = read(CAND / 'candidate-freeze.json'), read(REVIEW / 'review-freeze.json')
    for row in cf['bound_objects']:
        path = (CAND / row['path']).resolve()
        assert path.is_relative_to(CAND)
        compare(path, row['identity'])
    expected_candidate = sorted([r['path'] for r in cf['bound_objects']] + ['candidate-freeze.json'])
    assert files(CAND) == expected_candidate and len(expected_candidate) == cf['resident_files_including_freeze'] == 13
    counts['exact_sets'] += 1
    for row in rf['bound_members']:
        assert Path(row['path']).is_relative_to(REVIEW)
        compare(row['path'], row['identity'])
    assert files(REVIEW) == sorted(rf['exact_files']) and len(files(REVIEW)) == 9
    counts['exact_sets'] += 1
    spec, source_receipt = read(CAND / 'source-specification.json'), read(CAND / 'source-identities.json')
    for row in spec['sources']:
        compare(BASE / row['path'], row['expected'])
    for row in spec['resident_navigation']:
        compare(CAND / row['path'], row['expected'])
    for row in source_receipt['bound_objects']:
        path = (CAND if row['kind'] == 'navigation' else BASE) / row['path']
        assert str(path) in objects
        compare(path, row['identity'])
    assert spec['primary_web_source'] == source_receipt['primary_web_source']
    current_review_receipt = read(REVIEW / 'candidate-reception.json')
    selected = set(objects) - {str(REVIEW / name) for name in files(REVIEW)}
    counts['selected_review_external_objects'] = len(selected)
    for container in [rf['external_objects'], current_review_receipt['external_objects']]:
        selected_rows = {row['path']: row for row in container if row['path'] in selected}
        assert set(selected_rows) == selected
        for path, row in selected_rows.items():
            compare(path, row['identity'])
    assert current_review_receipt['candidate_files'] == expected_candidate
    counts['distinct_actual_objects'] = len(objects)
    return {'actor':'/root/blc_adoption_recovery','role':'Actual SPL original-author reception, zero independent votes',
            'checked_at_utc':now(),'counts':counts,'bound_objects':[{'path':p,'identity':objects[p]} for p in sorted(objects)],
            'scope':'All candidate13 and review9 files plus the candidate direct15 local sources; selected28 reviewer external records only; no recursive ancestor rehash or inherited semantic reading.',
            'received_helpers':'Bytes and identities only; never executed, imported, adapted or used as code provenance.',
            'differences':[]}

mode = sys.argv[1]
if mode == 'receive':
    result = receive()
    write_new(OUT / 'reception-identities.json', result)
    print(json.dumps({'mode':mode,'UTC':now(),'counts':result['counts'],'differences':0}))
elif mode == 'seal':
    previous, current = read(OUT / 'reception-identities.json'), receive()
    assert previous['bound_objects'] == current['bound_objects']
    assert previous['counts'] == current['counts']
    names = files(OUT)
    assert 'author-acceptance-freeze.json' not in names
    record = {'actor':'/root/blc_adoption_recovery','unit':'Ising 3.3.3','created_utc':now(),
              'role':'Actual SPL-v1 writing-author acceptance; not independent review',
              'independent_votes_added':0,'bound_objects':[{'path':str(OUT / name),'identity':identity(OUT / name)} for name in names],
              'resident_files_including_freeze':len(names)+1,'external_reception':'reception-identities.json',
              'external_objects_rechecked':len(current['bound_objects']),'differences':0,
              'scope':'Accept unchanged SPL-v1 with logarithmic costs only; full objective OPEN.'}
    write_new(FREEZE, record)
    print(json.dumps({'mode':mode,'UTC':now(),'members':len(names),'files_including_freeze':len(names)+1,'freeze_identity':identity(FREEZE)}))
elif mode == 'check':
    record = read(FREEZE)
    for row in record['bound_objects']:
        assert identity(row['path']) == row['identity']
    names = sorted([str(Path(row['path']).relative_to(OUT)) for row in record['bound_objects']] + [FREEZE.name])
    assert files(OUT) == names and len(names) == record['resident_files_including_freeze']
    previous, current = read(OUT / 'reception-identities.json'), receive()
    assert previous['bound_objects'] == current['bound_objects']
    print(json.dumps({'mode':mode,'UTC':now(),'members':len(record['bound_objects']),'files_including_freeze':len(names),
                      'external_objects':len(current['bound_objects']),'differences':0,'freeze_identity':identity(FREEZE)}))
else:
    raise ValueError(mode)
