from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
PREP = ROOT / 'source-preparation'

def identity(path):
    data = path.read_bytes()
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())

def verify(path, expected):
    actual = identity(path)
    for key in ('bytes', 'LF', 'CR', 'sha256', 'git_blob'):
        if key in expected:
            assert actual[key] == expected[key], (str(path), key, actual[key], expected[key])
    return actual

assert not (ROOT / 'freeze.json').exists(), 'First-freeze script never rewrites a frozen packet.'
verify(PREP / 'freeze.json', {'sha256':'ebcf7e8d408b8ff16e4224b4455fd5076d83d0cf4f6cede968270fa432cc7f30'})
prep = json.loads((PREP / 'freeze.json').read_text())
for obj in prep['objects']:
    verify(PREP / obj['path'], obj)
prep_paths = {str(p.relative_to(PREP)) for p in PREP.rglob('*') if p.is_file()}
assert prep_paths == {o['path'] for o in prep['objects']} | {'freeze.json'}
sources = json.loads((PREP / 'source-identities.json').read_text())
for obj in sources['sources']:
    verify(PREP / obj['copy'], obj)
    verify(Path(obj['original']), obj)
for i, original in enumerate(sources['bindings']):
    copy = PREP / 'bindings' / (str(i)+'-'+Path(original).name)
    assert copy.read_bytes() == Path(original).read_bytes(), original
main = ROOT / 'visible-domain-energy-and-source-biased-simulation.md'
main_data = main.read_bytes()
assert not any(c < 32 and c not in (9,10) for c in main_data), 'Unexpected control byte'
tags = re.findall(rb'\\tag\{PSE(\d+)\}', main_data)
assert tags == [str(i).encode() for i in range(1,14)], tags
for path in ROOT.iterdir():
    if path.is_file() and path.suffix == '.md':
        assert identity(path)['CR'] == 0
objects = []
for path in sorted(ROOT.rglob('*')):
    if path.is_file():
        objects.append(dict(path=str(path.relative_to(ROOT)), **identity(path)))
freeze = {
    'status':'PSE-v1 author frozen; awaiting complete independent review',
    'author':'foundation_audit; root question/coordination only; reviewer has no candidate proof contribution',
    'scope':'Conditional physical-spin geometric energy criterion and exact original-source cost; actual critical energy decay remains unpaid',
    'source_reading':{'fresh_distinct_LF':68,'retained_disjoint_LF':3165,'postprep_repeated_PSK_LF':106,'new_source_distinct_LF_after_preparation':0},
    'execution':{'mathematics_programs':0,'received_helper_executions':0,'successful_self_written_uv_metadata_runs':2,'failed_uv_metadata_runs':0,'repo_or_remote_mutations':0},
    'objects':objects,
}
(ROOT / 'freeze.json').write_text(json.dumps(freeze, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'main':identity(main),'freeze':identity(ROOT/'freeze.json'),'preparation_unchanged_files':len(prep_paths),'source_originals_verified':len(sources['sources'])},ensure_ascii=False,indent=2))
