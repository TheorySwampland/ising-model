from pathlib import Path
import hashlib,json,shutil

base=Path('/workspace/scratch/028fc82c1e64');dest=Path(__file__).parent
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
previous=base/'physical-spin-natural-kernel-followup/source-preparation'
rows=json.loads((previous/'source-identities.json').read_text())['sources'];out=[]
for r in rows:
    src=previous/r['copy'];assert ident(src)['sha256']==r['sha256']
    r=dict(key=r['key'],original=str(src),copy=f"sources/{r['key']}.md",fresh=[],retained=sorted(r['fresh']+r['retained']),**ident(src));out.append(r)
psk=base/'physical-spin-natural-kernel-followup';review=base/'physical-spin-natural-kernel-continuation-review'
for key,p,fresh,retained in [('PSK',psk/'physical-spin-parity-and-whole-record-approximation.md',[],[[1,146]]),('PSK-review',review/'review-physical-spin-parity-and-whole-record-approximation.md',[[1,68]],[])]:
    out.append(dict(key=key,original=str(p),copy=f'sources/{key}.md',fresh=fresh,retained=retained,**ident(p)))
for r in out:
    p=dest/r['copy'];p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists();shutil.copyfile(r['original'],p)
bind=[previous/'freeze.json',previous/'source-identities.json',psk/'freeze.json',review/'freeze.json']
for i,p in enumerate(bind):
    target=dest/'bindings'/f'{i}-{p.name}';target.parent.mkdir(exist_ok=True);shutil.copyfile(p,target)
assert ident(review/'freeze.json')['sha256']=='c4313c48a4579a857718f117be2df2507a4a3d7b7051b4829eaeb95340abcc8a'
for packet in [psk,review]:
    f=json.loads((packet/'freeze.json').read_text())
    candidates=[v for v in f.values() if isinstance(v,list) and v and isinstance(v[0],dict) and 'sha256' in v[0]];assert candidates
    for r in candidates[0]:assert ident(packet/r['path'])['sha256']==r['sha256'],r['path']
counts={k:sum(b-a+1 for r in out for a,b in r[k]) for k in ['fresh','retained']};assert counts==dict(fresh=68,retained=3165),counts
(dest/'source-identities.json').write_text(json.dumps(dict(sources=out,scope_LF=counts,bindings=[str(p) for p in bind]),indent=2)+'\n')
caches=[base/'physical-spin-experiment-primary-cache'/f'primary-return-{i}.json' for i in [1,2]]
primary=dict(adopted_as_premise=False,whole_external_papers_packaged=False,objects=[dict(local_cache=str(p),**ident(p)) for p in caches],sources=[dict(url='https://arxiv.org/html/2306.06220v2',version='v2, 2024-02-22',scope='Abstract/search result; exact displayed find/open snippets, especially renderer79-89 hard versus soft definition, selected simulation/conclusion matches186-281; no full-paper claim or figure inspection'),dict(url='https://arxiv.org/html/2511.05748v1',version='v1 URL; displayed banner 2025-11-07, internal date 2026-08-24 retained without repair',scope='Displayed34-85 introduction/model plus find matches around99-102,117,165-167,218,239,253,284,342 and references; no full-paper or rigorous-percolation theorem claim')],calls=3,searches=4,fixed_version_opens=4,finds=4,failures=0,navigation_first_response_not_persisted=True)
(dest/'primary-reading.json').write_text(json.dumps(primary,indent=2)+'\n')
objs=[dict(path=str(p.relative_to(dest)),**ident(p)) for p in sorted(dest.rglob('*')) if p.is_file() and p.name!='freeze.json']
(dest/'freeze.json').write_text(json.dumps(dict(status='author old-source preparation frozen before candidate manuscript',objects=objs,bound_count=len(objs),total_files=len(objs)+1,metadata_runs=1,math_programs=0,received_helpers=0,new_review_votes=0),indent=2)+'\n')
print(json.dumps(dict(freeze=ident(dest/'freeze.json'),bound_count=len(objs),total_files=len(objs)+1,scope_LF=counts)))
