"""Own byte-only continuing TPG-v2 receipt; received helpers are never executed."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/tpg-v2-review')
AGENT = OUT.parent
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/tpg-attribution-v2')
OLD_AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-native-comparison')
OLD_REVIEW = AGENT/'tpg-review'
assert not (OUT/'received').exists()
assert not (OUT/'initial-receipt.json').exists()

def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def check(p,row):
    assert p.is_file() and not p.is_symlink(), str(p)
    b=p.read_bytes()
    found=ident(b)
    for k,v in found.items():
        if k in row:
            assert row[k]==v,(str(p),k,row[k],v)
    return b,found

def package(p,expected):
    b,found=check(p,expected)
    d=json.loads(b)
    rows=d['files'] if 'files' in d else d['bound_files']
    for r in rows:
        rel=Path(r['path'])
        assert not rel.is_absolute() and '..' not in rel.parts
        check(p.parent/rel,r)
    return d,{'path':str(p),**found,'unchanged_bound_files':len(rows)}

manifest_expected={'bytes':13943,'LF':416,'CR':0,
 'sha256':'ef8cd8ab2d18a14924d069eaea98ff06f92ab84a274672665b66e0ed517e4608',
 'git_blob':'de8776403540fe2b6efb14ca6e8b8beb7f1449d0'}
d,author_checked=package(AUTHOR/'tpg-v2-freeze.json',manifest_expected)
assert len(d['files'])==50
old,old_author_checked=package(OLD_AUTHOR/'tpg-freeze.json',
 {'sha256':'63b894da36d746e8d6fee4589d86957e8a43ab823ee51ae43bdac33ff580c8d2'})
old_review,old_review_checked=package(OLD_REVIEW/'review-freeze.json',
 {'sha256':'473ac5eb3da549d9382c490585c26ee69694ca131d2673f06693617742641351'})
assert old_review['verdict']=='REVISE — provenance only'
assert old_review_checked['unchanged_bound_files']==63
prep,prep_checked=package(AGENT/'fresh-gaussian-review-preparation/preparation-freeze.json',
 {'sha256':'59ed36055d0f0bf13361e1ed20e77d477c0347f7d19eac921948c95bdc697278'})
assert prep_checked['unchanged_bound_files']==15

copies=[]
for row in d['files']:
    src=AUTHOR/row['path']
    b,found=check(src,row)
    dst=OUT/'received'/row['path']
    dst.parent.mkdir(parents=True,exist_ok=True)
    with dst.open('xb') as f:
        f.write(b)
    assert dst.read_bytes()==b
    copies.append({'path':row['path'],**found})
with (OUT/'received/tpg-v2-freeze.json').open('xb') as f:
    f.write((AUTHOR/'tpg-v2-freeze.json').read_bytes())

v2_by_path={r['path']:r for r in copies}
changes=[]
unchanged=[]
for r in old['bound_files']:
    p=r['path']
    assert p in v2_by_path
    a=(OLD_AUTHOR/p).read_bytes()
    b=(AUTHOR/p).read_bytes()
    if a==b:
        unchanged.append(p)
    else:
        aa=a.split(b'\n'); bb=b.split(b'\n')
        changed_LF=[i+1 for i,(x,y) in enumerate(zip(aa,bb)) if x!=y]
        changes.append({'path':p,'old':ident(a),'new':ident(b),
                        'same_LF_count':len(aa)==len(bb),'changed_LF':changed_LF})
assert len(unchanged)==36 and len(changes)==2
record={
 'kind':'TPG-v2 continuing complete review exact receipt',
 'reviewer':'/root/source_response_route','received_at_utc':datetime.now(timezone.utc).isoformat(),
 'author_directory':str(AUTHOR),'candidate_manifest':author_checked,
 'old_author_package':old_author_checked,'own_prior_complete_review':old_review_checked,
 'own_immutable_preparation':prep_checked,'continuing_same_TPG_review':True,
 'new_independent_vote':False,'v1_verdict_unchanged':'REVISE — provenance only',
 'v2_verdict':None,'main_or_ledger_read_at_receipt':False,
 'v2_manifest_complete_read_before_receipt':True,
 'received_helpers_executed':0,'mathematical_programs':0,
 'unchanged_original_38_paths':unchanged,'changed_original_paths':changes,
 'candidate_bound_files':50,'candidate_bound_LF':sum(r['LF'] for r in copies),
 'files':copies
}
with (OUT/'initial-receipt.json').open('x') as f:
    f.write(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'received_at_utc':record['received_at_utc'],'files':50,
 'bound_LF':record['candidate_bound_LF'],'unchanged_original_objects':len(unchanged),
 'changed_objects':[(r['path'],r['changed_LF']) for r in changes],
 'old_v1_review_unchanged':63,'v2_verdict':None,'new_independent_vote':False},ensure_ascii=False,indent=2))

