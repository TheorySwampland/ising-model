"""Metadata only: bind PAT sources, restore canonical originals, copy bounded context."""
from pathlib import Path
import hashlib,json
BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'own102-posterior-intake'
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def save(rel,b):
    p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():assert p.read_bytes()==b
    else:p.write_bytes(b)
    return dict(path=str(rel),**ident(b))
sp=BASE/'dp-plane-initial-parent.json';s=json.loads(sp.read_text())
assert s['head']=='6fb14be0eb785d12b05c69701c805ce665f4586e'
assert s['commit']['tree']['sha']==s['tree']['sha']=='c5ca13a8d06047dcd28716319875cf1e57570513'
assert not s['tree']['truncated']
leaves={x['path']:x for x in s['tree']['tree'] if x['type']=='blob'}
rows=json.loads((OUT/'acquisition.json').read_text())
rows.append(json.loads((OUT/'archive-acquisition.json').read_text()))
sources=[]
for r in rows:
    b=r['content'].encode();got=ident(b);leaf=leaves[r['repository_path']]
    assert r['ref']==s['head'] and r['encoding']=='utf-8'
    assert got['git_blob']==r['sha']==leaf['sha']
    assert got['bytes']==leaf['size']
    item=save(Path('sources/PAT')/Path(r['repository_path']).name,b)
    item.update(repository_path=r['repository_path'],ref=r['ref'])
    sources.append(item)
arc=json.loads(rows[-1]['content'])
matches={
 'ecdef51ef0d4cf92d0947dd36355522aa380ec71':'posterior-appell-transfer-and-all-strength-tensors.md',
 '82646f0d128019652881ebddaadf7cefd14bab2b':'review-posterior-appell-transfer-and-all-strength-tensors.md'}
orig=[];maps=[]
for r in arc['originals']:
    b=r['content'].encode();got=ident(b)
    assert got['git_blob']==r['blob_sha']
    for k in ('bytes','LF','sha256'):assert got[k]==r[k]
    orig.append(dict(role=r.get('role'),**got))
    if got['git_blob'] in matches:
        fn=matches[got['git_blob']]
        can=(OUT/'sources/PAT'/fn).read_bytes()
        lines=can.splitlines(keepends=True)
        assert lines[2].startswith(b'Publication navigation: ') and lines[3]==b'\n'
        assert b''.join(lines[:2]+lines[4:])==b
        rl=b.splitlines(keepends=True);ins=b''.join(lines[2:4])
        assert b''.join(rl[:2])+ins+b''.join(rl[2:])==can
        item=save(Path('sources/PAT/raw')/fn,b)
        maps.append(dict(canonical_path='sources/PAT/'+fn,canonical=ident(can),
            original=item,canonical_removed_LF=[3,4],insertion_utf8=ins.decode(),
            forward_exact=True,inverse_exact=True))
assert len(maps)==2 and len(orig)==4
contexts=[]
for dirn,rel,scope in [
 ('raw-even-source-hessian-followup','raw-even-posterior-and-source-hessian.md','Fresh complete rereading; previous author.'),
 ('raw-even-source-hessian-followup','sources/PFT.md','Previously complete read; fresh selected 1-80 and 258-288 only.'),
 ('bulk-small-dose-quotient','bulk-small-dose-and-source-adapted-bsc.md','Previous coauthor; fresh selected 1-36 and 107-180; keyword output not full reading.')]:
    p=BASE/dirn/rel;b=p.read_bytes();got=ident(b)
    fd=json.loads((BASE/dirn/'freeze.json').read_text())
    found=[x for x in fd['objects'] if x['path']==rel]
    assert len(found)==1
    for k in got:assert found[0][k]==got[k]
    item=save(Path('sources/context')/Path(rel).name,b)
    item.update(original_local_path=str(p),bound_by=str(BASE/dirn/'freeze.json'),
                original_author_freeze_identity=ident((BASE/dirn/'freeze.json').read_bytes()),
                semantic_scope=scope)
    contexts.append(item)
# Bind the exact PFT raw version cited by PAT, without claiming new full reading.
pft=(OUT/'sources/context/PFT.md').read_bytes()
pl=pft.splitlines(keepends=True)
pft_raw=b''.join(pl[:2]+pl[4:])
assert ident(pft_raw)['git_blob']=='710c3d3e3bbcb253cc3f4a8af47d464f972c5017'
pft_mapping=dict(canonical_path='sources/context/PFT.md',canonical=ident(pft),
    raw_identity=ident(pft_raw),removed_LF=[3,4],
    scope='Metadata check of exact retained canonical to PAT cited raw; no extra semantic reading count.')
e=dict(fixed_ref=s['head'],true_tree=s['tree']['sha'],untruncated=True,
    supplied_snapshot=str(sp),supplied_snapshot_identity=ident(sp.read_bytes()),
    tree_entries=len(s['tree']['tree']),sources=sources,
    archive_metadata_scope='Top-level role/scope/timing and four identities; embedded author/review metadata not fully semantically read or executed.',
    archive_roles={k:v for k,v in arc.items() if k not in ('originals','root_identity_protocol')},
    four_original_identities=orig,canonical_inverse_maps=maps,context_sources=contexts,
    PFT_canonical_raw_mapping=pft_mapping,mathematical_program_runs=0,new_review_votes=0)
save(Path('identity-and-binding.json'),(json.dumps(e,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps(dict(sources=sources,originals=orig,context=contexts,archive_fields=e['archive_roles']),ensure_ascii=False,indent=2))

