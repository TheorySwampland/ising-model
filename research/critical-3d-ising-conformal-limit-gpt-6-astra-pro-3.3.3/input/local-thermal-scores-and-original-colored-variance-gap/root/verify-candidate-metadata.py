"""Root-written LTS candidate reception; only bytes, direct JSON members and indices."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

ROOT = Path('/workspace/scratch/028fc82c1e64')
CAND = ROOT/'oct11-main-frontier-audit/next-actual-geometry-variance-gap'
OUT = ROOT/'oct11-root-continuation/lts-root-intake'
FIELDS = ('bytes','LF','CR','final_LF','sha256','git_blob')
checks = []
identities = {}

def read(path):
    return json.loads(Path(path).read_bytes().decode('utf-8'))

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8')
    d = dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
        final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
    assert identities.setdefault(str(path), d) == d
    return d

def verify(path, expected, label):
    d = identity(path)
    e = expected.get('identity', expected)
    fields = [k for k in FIELDS if k in e]
    assert 'sha256' in fields and 'git_blob' in fields
    assert all(d[k] == e[k] for k in fields), (str(path), label)
    checks.append(dict(path=str(path), label=label, fields=fields, matches=True))
    return d

def resolve(base, path):
    p = Path(path)
    return p if p.is_absolute() else base/p

def member(freeze, path):
    freeze = Path(freeze)
    d = read(freeze)
    rows = next(d[k] for k in ('bound_objects','bound_files','files') if isinstance(d.get(k),list))
    matches = [r for r in rows if resolve(freeze.parent,r['path']) == Path(path)]
    assert len(matches) == 1, (str(freeze), str(path))
    return matches[0]

started = datetime.now(timezone.utc).isoformat()
freeze = CAND/'lts-freeze.json'
fid = identity(freeze)
assert fid['sha256'] == 'bbf4198a1572ebd7f7010e81ea5ba2b0d9ae63a1c655861abd4081333a66aeb5'
f = read(freeze)
assert len(f['bound_objects']) == 40
resident = []
for r in f['bound_objects']:
    p = resolve(CAND,r['path'])
    verify(p,r,'candidate frozen binding')
    if p.is_relative_to(CAND):
        resident.append(str(p))
actual = sorted(str(p) for p in CAND.rglob('*') if p.is_file())
assert len(resident) == 15 and len(actual) == 16
assert actual == sorted(resident+[str(freeze)])
source = read(CAND/'source-identity-and-reuse.json')
assert len(source['source_records']) == 16
for r in source['source_records']:
    p = Path(r['absolute_path'])
    verify(p,r['identity'],'source scope exact body')
    guard = r['selected_member_guard']
    assert p == resolve(Path(guard['freeze']).parent, guard['member_path'])
    verify(p,member(guard['freeze'],p),'selected old source member')
assert len(source['actual_read_aliases']) == 2
for r in source['actual_read_aliases']:
    a,b = Path(r['actual_current_full_read_path']),Path(r['canonical_bound_path'])
    verify(a,r['identity'],'actual read alias')
    verify(b,r['identity'],'canonical old alias')
    assert a.read_bytes() == b.read_bytes()
assert len(source['selected_old_freeze_identities']) == 3
for r in source['selected_old_freeze_identities'].values():
    verify(r['path'],r['identity'],'selected old freeze only')
assert len(source['reading_evidence_objects']) == 2
for r in source['reading_evidence_objects']:
    verify(r['path'],r['identity'],'selected reading evidence')
    guard = r['selected_member_guard']
    guarded_path = resolve(Path(guard['freeze']).parent, guard['member_path'])
    verify(guarded_path,member(guard['freeze'],guarded_path),'selected evidence exact old member')
pre = read(CAND/'prefreeze-verification.json')
assert len(pre['old_member_checks']) == 18
for r in pre['old_member_checks']:
    guarded_path = resolve(Path(r['old_freeze']).parent, r['old_member'])
    assert Path(r['path']) == guarded_path
    verify(r['path'],member(r['old_freeze'],guarded_path),'prefreeze selected old member')
assert len(pre['all_direct_objects']) == 38
for r in pre['all_direct_objects']:
    verify(r['path'],r,'prefreeze direct object')
main = CAND/'local-thermal-scores-and-the-original-colored-variance-gap.md'
verify(main,f['main_identity'],'exact main')
tags = re.findall(r'\\tag\{(LTS\d+)\}',main.read_text())
assert tags == f['complete_formula_labels'] == pre['formula_labels']
assert len(tags) == 29
request = (CAND/'complete-independent-review-request.md').read_text()
groups = re.findall(r'^(\d+)\. (.*)$',request,re.M)
assert [int(i) for i,_ in groups] == list(range(1,11))
result = dict(kind='Actual root LTS direct metadata intake; no mathematical computation',
    actor='/root', started_utc=started, completed_utc=datetime.now(timezone.utc).isoformat(),
    candidate_freeze=dict(path=str(freeze),identity=fid), bound_objects=40,
    resident_bound=15, external_bound=25, resident_files_with_freeze=16,
    identities=identities,checks=checks,source_records=16,old_aliases=2,
    selected_old_freeze_identities=3,selected_reading_evidence_objects=2,
    textual_formula_tags=tags,complete_request_groups=groups,difference_count=0,
    whole_old_payload_sets_reexecuted=0,received_helper_execution_import_source=0,
    mathematical_programs=0,root_independent_LTS_votes=0,original_problem='OPEN')
target = OUT/'candidate-verification.json'
with target.open('x') as f:
    f.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(output=str(target),identity=identity(target),checks=len(checks),differences=0)))
