"""Root-owned QPF author-response intake: byte identities and direct bindings only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT/'oct11-root-continuation/qpf-root-intake'
ACCEPT = ROOT/'oct11-selected-spin-route/qpf-review-author-acceptance'
P62 = ROOT/'oct11-selected-spin-route/next-peer331-p62-intake'
FIELDS = ('bytes','LF','CR','final_LF','sha256','git_blob')
checks = []
identities = {}

def read(path):
    return json.loads(Path(path).read_bytes().decode('utf-8'))

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8')
    d = dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'), final_LF=b.endswith(b'\n'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
    assert identities.setdefault(str(path),d) == d
    return d

def verify(path, expected, label):
    d = identity(path)
    e = expected.get('identity',expected)
    fields = [k for k in FIELDS if k in e]
    assert 'sha256' in fields and 'git_blob' in fields
    assert all(d[k] == e[k] for k in fields), (str(path),label)
    checks.append(dict(path=str(path),label=label,fields=fields,matches=True))
    return d

def resolve(base,path):
    p = Path(path)
    return p if p.is_absolute() else base/p

def member(freeze,path):
    freeze = Path(freeze)
    d = read(freeze)
    rows = next(d[k] for k in ('bound_objects','bound_files','files') if isinstance(d.get(k),list))
    matches = [r for r in rows if resolve(freeze.parent,r['path']) == Path(path)]
    assert len(matches) == 1
    return matches[0]

started = datetime.now(timezone.utc).isoformat()
freeze = ACCEPT/'acceptance-freeze.json'
fid = identity(freeze)
assert fid['sha256'] == 'de854435808f30d2d4e9a4987b0d1a506ca20ea9d613e72b2d8c540289e5f806'
f = read(freeze)
assert len(f['bound_objects']) == 34
resident = []
for r in f['bound_objects']:
    p = resolve(ACCEPT,r['path'])
    verify(p,r,'acceptance direct bound object')
    if p.is_relative_to(ACCEPT): resident.append(str(p))
actual = sorted(str(p) for p in ACCEPT.rglob('*') if p.is_file())
assert len(resident) == 6 and len(actual) == 7
assert actual == sorted(resident+[str(freeze)])
v = read(ACCEPT/'metadata/author-verification.json')
assert v['differences'] == 0
for key,n,files in [('review',136,103),('author',109,85)]:
    g = v[key]
    anchor = Path(g['freeze']['path'])
    verify(anchor,g['freeze'],'author metadata exact '+key+' freeze')
    assert len(g['bindings']) == g['binding_count'] == n
    for r in g['bindings']:
        p = resolve(anchor.parent,r['declared_path'])
        verify(p,r['actual_identity'],'author recorded '+key+' identity')
        verify(p,member(anchor,p),'author recorded '+key+' direct freeze relation')
    names = sorted(str(p.relative_to(anchor.parent)) for p in anchor.parent.rglob('*') if p.is_file())
    assert names == sorted(g['resident_files']) and len(names) == g['resident_file_count'] == files
sizes = {'resident_candidate_copy_relations':84,'copy_files':85,'sources':35,
    'object_projection_checks':110,'saved_GET_checks':20,'old_direct_members':19,
    'old_authority_identities':5,'preparation_members':7,'WPV_selected_locator_fields':14}
assert all(len(v[k]) == n for k,n in sizes.items())
assert v['coverage_counts'] == dict(formulas=33,contiguous_blocks=22,requests=10,main_LF=371)
verify(v['preparation_freeze']['path'],v['preparation_freeze'],'preparation freeze unchanged')
prior = OUT/'review-verification.json'
assert identity(prior)['sha256'] == 'b56d88b30df5bbe623dbb3aab141ffbb0970b00dc6e414603938a2bb68aa41b5'
assert identity(P62/'intake-freeze.json')['sha256'] == 'a54eab5126552f611a9e6c26fff95576875a320c86cd3933c095f0a7f75a41c7'
for name in ('source-identities.json','source-reading-and-role-ledger.md','author-readback.md'):
    p = P62/name
    verify(p,member(P62/'intake-freeze.json',p),'selected historical P62 evidence member')
selected = next(r for r in read(P62/'source-identities.json')['objects'] if r['key'] == 'qpf-main')
alias = P62/selected['identity']['path']
verify(alias,selected['identity'],'historical complete-read QPF alias')
verify(alias,member(P62/'intake-freeze.json',alias),'historical QPF alias exact P62 member')
verify(selected['source']['path'],member(selected['source']['authority_path'],selected['source']['path']),'historical QPF original exact member')
assert alias.read_bytes() == Path(selected['source']['path']).read_bytes()
assert selected['actual_reading'] == 'Current complete rereading LF1–190 and191–371 after prior author freeze.'
result = dict(kind='Root QPF author response byte/direct-member verification',actor='/root',
    started_utc=started,completed_utc=datetime.now(timezone.utc).isoformat(),
    acceptance_freeze=dict(path=str(freeze),identity=fid),bound_objects=34,
    resident_bound=6,external_bound=28,resident_files=7,identities=identities,checks=checks,
    selected_P62_historical_QPF_record=selected,author_recorded_collection_sizes=sizes,
    prior_root_complete_review_verification_sha256=identity(prior)['sha256'],
    current_scope='Author response and current bindings; earlier root full review source/projection check retained unchanged. No entire P62 or deeper ancestor replay.',
    differences=0,mathematical_programs=0,received_helper_execute_import_source=0,
    root_independent_QPF_votes=0,original_problem='OPEN')
target = OUT/'acceptance-verification.json'
with target.open('x') as h:h.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(output=str(target),identity=identity(target),checks=len(checks),differences=0)))
