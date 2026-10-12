"""Root LTS preparation intake: direct bytes, old membership and locator equality."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
PREP = ROOT/'oct11-selected-spin-route/lts-review-preparation'
CAND = ROOT/'oct11-main-frontier-audit/next-actual-geometry-variance-gap'
OUT = ROOT/'oct11-root-continuation/lts-root-intake'
FIELDS = ('bytes','LF','CR','final_LF','sha256','git_blob')
checks = []

def read(path): return json.loads(Path(path).read_bytes().decode('utf-8'))

def identity(path):
    b=Path(path).read_bytes()
    b.decode('utf-8')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def resolve(base,path):
    p=Path(path)
    return p if p.is_absolute() else base/p

def verify(path,expected,label):
    d=identity(path)
    e=expected.get('identity',expected)
    fields=[k for k in FIELDS if k in e]
    assert 'sha256' in fields and 'git_blob' in fields
    assert all(d[k]==e[k] for k in fields),(str(path),label)
    checks.append(dict(path=str(path),identity=d,label=label,fields=fields))

def member(freeze,path):
    freeze=Path(freeze)
    d=read(freeze)
    rows=next(d[k] for k in ('bound_objects','bound_files','files') if isinstance(d.get(k),list))
    found=[r for r in rows if resolve(freeze.parent,r['path'])==Path(path)]
    assert len(found)==1
    return found[0]

started=datetime.now(timezone.utc).isoformat()
freeze=PREP/'preparation-freeze.json'
fid=identity(freeze)
assert fid['sha256']=='771f37a0729325fa1ce89215e5e37f575f59e5bc86cd831ee823b88b36f64c9e'
f=read(freeze)
assert len(f['bound_objects'])==39
resident=[]
for r in f['bound_objects']:
    p=resolve(PREP,r['path'])
    verify(p,r,'preparation bound object')
    if p.is_relative_to(PREP):resident.append(str(p.relative_to(PREP)))
files=sorted(str(p.relative_to(PREP)) for p in PREP.rglob('*') if p.is_file())
assert len(resident)==10 and len(files)==11
assert files==sorted(resident+['preparation-freeze.json'])==sorted(f['resident_files_including_freeze'])
assert (PREP/'old-source-locators.json').read_bytes()==(CAND/'old-source-locators.json').read_bytes()
loc=read(PREP/'old-source-locators.json')
v=read(PREP/'metadata/source-object-verification.json')
assert len(loc['objects'])==len(v['objects'])==16
for source,row in zip(loc['objects'],v['objects']):
    assert source['label']==row['label']
    p=Path(source['absolute_readonly_path'])
    assert row['identity']['path']==str(p)
    verify(p,source['identity'],'offered source pin')
    verify(p,row['identity'],'preparer source identity')
    anchor=Path(source['existing_authority_freeze'])
    assert row['authority_identity']['path']==str(anchor)
    verify(anchor,row['authority_identity'],'selected authority identity')
    actual_member=member(anchor,p)
    assert actual_member==row['member_pin']
    verify(p,actual_member,'exact old source member')
    assert source['reading_requirement']==row['reading_requirement']
    assert source['inherited_fixed_repository_locators']==row['inherited_repository_locators']
assert len({r['authority_identity']['path'] for r in v['objects']})==2
assert len(v['personal_reading_evidence_identities'])==6
for r in v['personal_reading_evidence_identities']:verify(r['path'],r,'personal evidence identity only')
resume=read(PREP/'metadata/qpf-resumption.json')
for key in ('QPF_acceptance_freeze','QPF_acceptance_main'):
    verify(resume[key]['path'],resume[key],'actual intervening QPF acceptance')
for row in resume['current_prose_control_byte_checks']:
    p=Path(row['identity']['path'])
    verify(p,row['identity'],'resumption prose identity')
    assert not any(b<32 and b not in (9,10) for b in p.read_bytes())
assert identity(CAND/'lts-freeze.json')['sha256']=='bbf4198a1572ebd7f7010e81ea5ba2b0d9ae63a1c655861abd4081333a66aeb5'
assert identity(OUT/'candidate-verification.json')['sha256']=='b944c1e75e0193b2ff329880023dad7dd1f9a8a224b0affdadaf7aeb0abc00b2'
result=dict(kind='Root LTS old-source preparation reception metadata',actor='/root',
    started_utc=started,completed_utc=datetime.now(timezone.utc).isoformat(),
    freeze_identity=fid,bound_objects=39,resident_bound=10,external_bound=29,resident_files=11,
    source_pins_and_exact_members=16,authority_identities=2,personal_evidence_identities=6,
    checks=checks,differences=0,whole_old_packages_reexecuted=0,
    root_inherited_source_reading=False,root_new_independent_votes=0,
    mathematical_programs=0,received_helper_execution_import_source=0,original_problem='OPEN')
target=OUT/'preparation-verification.json'
with target.open('x') as h:h.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(output=str(target),identity=identity(target),checks=len(checks),differences=0)))
