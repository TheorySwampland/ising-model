from pathlib import Path
import hashlib, json

BASE = Path('/workspace/scratch/028fc82c1e64')
UPSTREAM = BASE / 'iic-macroscopic-overlap-followup/source-preparation'
OUT = BASE / 'iic-macroscopic-overlap-review/source-preparation'
KEYS = ['AR', 'AR-review', 'CT', 'CT-review', 'BI', 'BI-review', 'MI', 'MI-review', 'SCC']

def identity(data):
    return dict(bytes=len(data), lf=data.count(b'\n'), cr=data.count(b'\r'),
                sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())

def exact_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert path.read_bytes() == data, f'existing different bytes: {path}'
    else:
        path.write_bytes(data)

def write_json(path, obj):
    exact_write(path, (json.dumps(obj, ensure_ascii=False, indent=2)+'\n').encode())

assert not (OUT / 'freeze.json').exists(), 'already frozen'
old = {x['key']: x for x in json.loads((UPSTREAM/'source-identities.json').read_bytes())}
rows = []
for key in KEYS:
    oldrow = old[key]
    src = UPSTREAM / oldrow['copy']
    data = src.read_bytes()
    ident = identity(data)
    for name, value in ident.items():
        assert value == oldrow[name], (key, name)
    origin = Path(oldrow['source_path'])
    assert origin.read_bytes() == data, f'origin mismatch: {key}'
    dst = OUT/'sources'/f'{key}.md'
    exact_write(dst, data)
    rows.append(dict(key=key, copy=str(dst.relative_to(OUT)), original_path=str(origin),
                     copied_from=str(src), actual_scope=f'fresh complete LF1–{ident["lf"]}',
                     role='old source, zero new review votes', **ident))

assert sum(row['lf'] for row in rows) == 1705
write_json(OUT/'source-identities.json', rows)
upfreeze = UPSTREAM/'freeze.json'
write_json(OUT/'upstream-binding.json', {
    'description':'Exact local old-source snapshot binding; no fresh remote GET or inherited reading scope.',
    'source_freeze_path':str(upfreeze), 'source_freeze_identity':identity(upfreeze.read_bytes()),
    'source_ledger_path':str(UPSTREAM/'source-identities.json'),
    'source_ledger_identity':identity((UPSTREAM/'source-identities.json').read_bytes()),
    'adopted_keys':KEYS,
    'candidate_access_before_this_freeze':False
})
write_json(OUT/'verification.json', {
    'nine_copied_source_objects_and_original_paths_match':True,
    'fresh_complete_source_lf':1705, 'retained_only_source_lf':0,
    'mathematical_programs':0, 'received_helpers_executed':0,
    'metadata_invocations_this_preparation':1,
    'new_review_votes':0, 'repository_and_remote_mutations':0,
    'new_primary_retrievals':0,
    'display_repairs':['CT LF220–243 and CT-review LF1–150 after truncated combined display',
                       'MI LF164–171 and MI-review LF1–8 after truncated combined junction'],
    'candidate_unread':True
})
objects = []
for path in sorted(OUT.rglob('*')):
    if path.is_file():
        objects.append(dict(path=str(path.relative_to(OUT)), **identity(path.read_bytes())))
write_json(OUT/'freeze.json', {
    'packet':'LM independent pre-candidate source preparation',
    'reviewer':'foundation_audit', 'date':'2026-10-09 UTC',
    'candidate_unread_at_freeze':True, 'new_review_votes':0,
    'bound_count':len(objects), 'objects':objects
})
print(json.dumps({'file_count':len(objects)+1, 'bound_count':len(objects),
                  'main':identity((OUT/'source-preparation.md').read_bytes()),
                  'freeze':identity((OUT/'freeze.json').read_bytes())}, ensure_ascii=False, indent=2))
