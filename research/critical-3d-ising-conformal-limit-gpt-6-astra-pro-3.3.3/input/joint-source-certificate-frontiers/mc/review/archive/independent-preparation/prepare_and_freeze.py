from pathlib import Path
import json
import hashlib

B=Path('/workspace/scratch/028fc82c1e64')
P=B/'multiple-source-certificate-review/source-preparation'
OLD=B/'second-source-certificate-continuation-review/independent-source-preparation'

def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def dump(p,obj):
    assert not p.exists(),p
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

def copy(src,dst):
    assert not dst.exists(),dst
    dst.parent.mkdir(parents=True,exist_ok=True)
    dst.write_bytes(src.read_bytes())
    assert ident(src)==ident(dst)

def readfreeze(p):
    d=json.loads(p.read_text())
    for o in d['objects']:
        i=ident(p.parent/o['path'])
        assert i['sha256']==o['sha256'],(p,o['path'])
        assert i['git_blob']==o['git_blob']
        assert i['bytes']==o['bytes']
        assert i['LF']==o.get('LF',o.get('lf'))
        assert i['CR']==o.get('CR',o.get('cr'))
    return d

oldfreeze=readfreeze(OLD/'freeze.json')
oldledger=json.loads((OLD/'source-identities.json').read_text())
records={s['id']:s for s in oldledger['sources']}
spec=[]
for name in ['SC','SC-review','RSO','RSO-review','RM-v2','RM-review']:
    src=OLD/'sources'/f'{name}.md'
    assert ident(src)==records[name]['identity']
    spec.append((name,src,OLD/'freeze.json',records[name]))
CS=B/'second-source-certificate-followup'
CSR=B/'second-source-certificate-continuation-review'
csfreeze=readfreeze(CS/'freeze.json')
csrfreeze=readfreeze(CSR/'freeze.json')
spec.extend([
 ('CS',CS/'original-second-source-certificates-and-logarithmic-tails.md',CS/'freeze.json',None),
 ('CS-review',CSR/'review-original-second-source-certificates-and-logarithmic-tails.md',CSR/'freeze.json',None)])
sources=[]
for name,src,fr,prior in spec:
    i=ident(src)
    assert any(o['sha256']==i['sha256'] for o in json.loads(fr.read_text())['objects'])
    dst=P/'sources'/f'{name}.md'
    copy(src,dst)
    sources.append(dict(key=name,origin=str(src),copy=str(dst.relative_to(P)),identity=i,
        fresh_ranges=[[1,i['LF']]],fresh_LF=i['LF'],retained_ranges=[],retained_LF=0,
        original_freeze=str(fr),original_freeze_identity=ident(fr),
        prior_provenance_record=prior,new_GET=False))
assert sum(s['fresh_LF'] for s in sources)==1321
bindings=[
 ('old-independent-preparation-freeze.json',OLD/'freeze.json'),
 ('old-source-identities.json',OLD/'source-identities.json'),
 ('CS-author-freeze.json',CS/'freeze.json'),
 ('CS-review-freeze.json',CSR/'freeze.json'),
 ('CS-role-clarification.md',CS/'source-preparation-role-clarification.md')]
bound=[]
for name,src in bindings:
    dst=P/'bindings'/name
    copy(src,dst)
    bound.append(dict(origin=str(src),copy=str(dst.relative_to(P)),identity=ident(src)))
dump(P/'source-identities.json',dict(sources=sources,bindings=bound,
    scope='all eight mathematical bodies freshly read; administrative role clarification separately read; no candidate access',
    fresh_mathematical_source_LF=1321,disjoint_retained_LF=0,new_review_votes=0))
for s in sources:
    assert ident(Path(s['origin']))==s['identity']
for b in bound:
    assert ident(Path(b['origin']))==b['identity']
dump(P/'verification.json',dict(mathematical_source_objects=8,fresh_LF=1321,retained_LF=0,
    administrative_clarification_LF=ident(CS/'source-preparation-role-clarification.md')['LF'],
    candidate_main_read=False,candidate_formulas_received=False,new_proof_supplied=False,
    source_originals_unchanged=True,old_freezes_verified=True,
    mathematical_programs=0,received_helpers_executed=0,new_review_votes=0,
    uv_metadata_invocations=1,new_remote_GETs=0,new_primary_fetches=0,
    repo_writes=0,remote_writes=0))
files=sorted(p for p in P.rglob('*') if p.is_file())
assert len(files)==17,len(files)
dump(P/'freeze.json',dict(schema='multiple-source-certificate-independent-preparation-v1',
    reviewer='foundation_audit',candidate_access_before_freeze=False,new_review_votes=0,
    bound_file_count=len(files),total_packet_file_count=len(files)+1,
    objects=[dict(path=str(p.relative_to(P)),**ident(p)) for p in files]))
print(json.dumps(dict(files=len(files)+1,bound=len(files),main=ident(P/'source-preparation.md'),
    freeze=ident(P/'freeze.json')),indent=2))
