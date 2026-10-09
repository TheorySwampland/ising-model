from pathlib import Path
import hashlib,json,shutil

base=Path('/workspace/scratch/028fc82c1e64');dest=Path(__file__).parent
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
gn=base/'general-mark-natural-kernel-followup'; review=base/'general-mark-natural-kernel-continuation-review'
old=json.loads((gn/'source-preparation/source-identities.json').read_text())['sources']
rows=[]
for row in old:
    key=row['key']; src=gn/'source-preparation'/row['copy'];assert ident(src)['sha256']==row['sha256']
    all_ranges=row['fresh']+row['retained']
    if key=='NFK':fresh=[[57,133]];retained=[[1,56],[134,246]]
    elif key=='FKM':fresh=[[94,171]];retained=[[1,93]]
    else:fresh=[];retained=sorted(all_ranges)
    rows.append((key,src,fresh,retained))
rows += [('GN',gn/'general-mark-overlap-and-gaussian-record-approximation.md',[],[[1,170]]),('GN-review',review/'review-general-mark-overlap-and-gaussian-record-approximation.md',[[1,63]],[])]
sources=[]
for key,src,fresh,retained in rows:
    out=dest/'sources'/f'{key}.md';out.parent.mkdir(parents=True,exist_ok=True);assert not out.exists();shutil.copyfile(src,out)
    sources.append(dict(key=key,original=str(src),copy=str(out.relative_to(dest)),fresh=fresh,retained=retained,**ident(src)))
bindings=[gn/'freeze.json',gn/'source-preparation/freeze.json',gn/'source-preparation/source-identities.json',review/'freeze.json']
for i,p in enumerate(bindings):
    out=dest/'bindings'/f'{i}-{p.name}';out.parent.mkdir(exist_ok=True);shutil.copyfile(p,out)
assert ident(gn/'freeze.json')['sha256']=='9df6f8897f825966196ca61968af75460710d4c6530333cac7370af18ff5dc93'
assert ident(review/'freeze.json')['sha256']=='a96574ade2f1e6b3a2cfa2be951576450484ff341f84d9a9a20a2831e2ae2ec3'
for source,freeze in [(gn,gn/'freeze.json'),(review,review/'freeze.json')]:
    obj=json.loads(freeze.read_text())
    candidates=[v for v in obj.values() if isinstance(v,list) and v and isinstance(v[0],dict) and ('sha256' in v[0])]
    assert candidates
    for row in candidates[0]:
        p=source/row['path'];assert ident(p)['sha256']==row['sha256'],str(p)
counts={k:sum(b-a+1 for r in sources for a,b in r[k]) for k in ['fresh','retained']}
assert counts==dict(fresh=218,retained=2801),counts
(dest/'source-identities.json').write_text(json.dumps(dict(sources=sources,scope_LF=counts,bindings=[str(p) for p in bindings]),indent=2)+'\n')
objects=[dict(path=str(p.relative_to(dest)),**ident(p)) for p in sorted(dest.rglob('*')) if p.is_file() and p.name!='freeze.json']
(dest/'freeze.json').write_text(json.dumps(dict(status='old-source preparation frozen before candidate manuscript',new_review_votes=0,math_programs=0,received_helpers=0,metadata_runs=1,objects=objects,bound_count=len(objects),total_files=len(objects)+1),indent=2)+'\n')
print(json.dumps(dict(freeze=ident(dest/'freeze.json'),bound_count=len(objects),total_files=len(objects)+1,scope_LF=counts)))
