"""Fresh finite BGR review identities. No mathematics or received-code execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct13-boundary-fragment-complete-review'
CAND = BASE / 'oct13-post-ocm-original-positive-response'
PREP = BASE / 'oct13-bgr-review-source-preparation'
SEAL = OUT / 'review-freeze.json'

def utc():
    return datetime.now(timezone.utc).isoformat()

def ident(path):
    path = Path(path).resolve()
    assert path.is_relative_to(BASE)
    raw = path.read_bytes()
    return {'bytes':len(raw),'LF':raw.count(b'\n'),'CR':raw.count(b'\r'),'final_LF':raw.endswith(b'\n'),
            'sha256':hashlib.sha256(raw).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(raw)).encode('ascii')+b'\0'+raw).hexdigest()}

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def save(path, value):
    assert Path(path).parent == OUT
    with Path(path).open('x', encoding='utf-8', newline='\n') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')

def names(root):
    return sorted(str(p.relative_to(root)) for p in root.rglob('*') if p.is_file())

def capture():
    actual, counts = {}, {'statements':0,'fields':0,'exact_sets':0,'literal_targets':0,'byte_equalities':0}
    def check(path, expected):
        path = Path(path).resolve()
        got = ident(path)
        for key, value in expected.items():
            assert got[key] == value, (str(path),key,got[key],value)
        if str(path) in actual:
            assert actual[str(path)] == got
        actual[str(path)] = got
        counts['statements'] += 1
        counts['fields'] += len(expected)
    check(CAND / 'candidate-freeze.json', {'bytes':31410,'LF':931,'CR':0,'final_LF':True,
          'sha256':'d4f3d6c627abe297e972682aa5ee949f29662019131bfbb4b0031557dc204cde','git_blob':'326a0d82e56c50c8b66ade640b6959ec2538d313'})
    check(CAND / 'original-boundary-moments-and-growing-fragment-removal.md', {'bytes':22839,'LF':298,'CR':0,'final_LF':True,
          'sha256':'d85cb8935608d56d416fb147a186bc1c3a20ec8abcc1299f1564b70dd7c073dc','git_blob':'8ae5122183f146cbf7dc6fa0cf6f893a8947ce7c'})
    check(PREP / 'preparation-freeze.json', {'bytes':16459,'LF':459,'CR':0,'final_LF':True,
          'sha256':'4267987d1bd5b7f7d6a913ab8225dd1a2db8ed3fe0230eed9e0d5db3ad8449c0','git_blob':'97bb4ac42bbe8c0a46c3afa605781808734a02be'})
    cf, pf = read(CAND / 'candidate-freeze.json'), read(PREP / 'preparation-freeze.json')
    candidate_names = ['candidate-freeze.json']
    for row in cf['members_excluding_this_freeze']:
        path = (BASE / row['path']).resolve()
        assert path.is_relative_to(CAND)
        check(path,row['identity'])
        candidate_names.append(str(path.relative_to(CAND)))
    assert len(candidate_names) == 34 and len(candidate_names)-1 == cf['member_count']
    assert names(CAND) == sorted(candidate_names)
    counts['exact_sets'] += 1
    for row in pf['bound_objects']:
        assert Path(row['path']).is_relative_to(PREP)
        check(row['path'],row['identity'])
    assert names(PREP) == sorted([str(Path(row['path']).relative_to(PREP)) for row in pf['bound_objects']]+['preparation-freeze.json'])
    assert len(names(PREP)) == pf['resident_files_including_freeze'] == 41
    counts['exact_sets'] += 1
    spec, receipt = read(CAND / 'direct-source-specification.json'), read(CAND / 'direct-source-identities.json')
    byid = {row['id']:row for row in spec['sources']}
    for row in spec['sources']:
        check(BASE / row['path'],row['expected'])
    assert len(byid) == receipt['source_object_count'] == 33
    for container in [receipt['source_objects'],cf['direct_source_check']['source_objects']]:
        assert {row['id'] for row in container} == set(byid)
        for row in container:
            assert row['path'] == byid[row['id']]['path']
            check(BASE / row['path'],row['identity'])
    check(CAND / 'direct-source-specification.json',receipt['source_specification'])
    for first, second in spec['literal_equalities']:
        assert (BASE/byid[first]['path']).read_bytes() == (BASE/byid[second]['path']).read_bytes()
        counts['byte_equalities'] += 1
    for pair in spec['review_target_checks']:
        body = (BASE/byid[pair['review']]['path']).read_text(encoding='utf-8')
        expected = actual[str(BASE/byid[pair['main']]['path'])]
        for field in pair['fields']:
            assert expected[field] in body
            counts['literal_targets'] += 1
    bindings = read(PREP / 'source-bindings.json')
    for row in bindings['own_retained_complete_sources'] + bindings['own_reading_evidence']:
        check(row['path'],row['identity'])
    peer_pairs = []
    prep_rows = pf['bound_objects']
    for row in receipt['source_objects']:
        source = BASE / row['path']
        if source.is_relative_to(CAND / 'peer-osf') or source.is_relative_to(CAND / 'peer-b38'):
            matches = [r for r in prep_rows if r['identity'] == row['identity']]
            assert len(matches) == 1
            old = Path(matches[0]['path'])
            assert old.read_bytes() == source.read_bytes()
            counts['byte_equalities'] += 1
            peer_pairs.append({'candidate':str(source),'own_fully_read_preparation':str(old)})
    counts['distinct_actual_objects'] = len(actual)
    return {'UTC':utc(),'actor':'/root/blc_adoption_recovery','counts':counts,
            'bound_objects':[{'path':p,'identity':actual[p]} for p in sorted(actual)],
            'candidate_files':sorted(candidate_names),'unchanged_preparation_files':names(PREP),
            'peer_same_bytes':peer_pairs,'differences':[],
            'scope':'Exact frozen candidate, direct33 source statements, own complete prep and retained13 sources/3 reading-evidence objects only; no recursive ancestry or mathematical execution.'}

mode = sys.argv[1]
if mode == 'capture':
    value = capture()
    save(OUT/'candidate-reception.json',value)
    print(json.dumps({'mode':mode,'UTC':utc(),'counts':value['counts'],'differences':0}))
elif mode == 'freeze':
    old, current = read(OUT/'candidate-reception.json'), capture()
    assert old['bound_objects'] == current['bound_objects'] and old['counts'] == current['counts']
    member_names = names(OUT)
    assert SEAL.name not in member_names
    value = {'UTC':utc(),'actor':'/root/blc_adoption_recovery','unit':'Ising 3.3.3',
             'scope':'One whole nonauthor BGR-v1 review; complete report determines verdict and precise boundaries.',
             'bound_objects':[{'path':str(OUT/n),'identity':ident(OUT/n)} for n in member_names],
             'external_identity_record':'candidate-reception.json','external_object_count':len(current['bound_objects']),
             'resident_files_including_freeze':len(member_names)+1,'differences':0}
    save(SEAL,value)
    print(json.dumps({'mode':mode,'UTC':utc(),'members':len(member_names),'files':len(member_names)+1,'freeze_identity':ident(SEAL)}))
elif mode == 'check':
    value = read(SEAL)
    for row in value['bound_objects']:
        assert ident(row['path']) == row['identity']
    assert names(OUT) == sorted([str(Path(r['path']).relative_to(OUT)) for r in value['bound_objects']]+[SEAL.name])
    assert len(names(OUT)) == value['resident_files_including_freeze']
    old, current = read(OUT/'candidate-reception.json'), capture()
    assert old['bound_objects'] == current['bound_objects'] and old['counts'] == current['counts']
    print(json.dumps({'mode':mode,'UTC':utc(),'members':len(value['bound_objects']),'files':len(names(OUT)),
                      'external_objects':len(current['bound_objects']),'differences':0,'freeze_identity':ident(SEAL)}))
else:
    raise ValueError(mode)
