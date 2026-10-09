from pathlib import Path
import hashlib, json, shutil

base=Path('/workspace/scratch/028fc82c1e64')
dest=Path(__file__).parent
def identity(p):
    b=p.read_bytes()
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
F='fixed-mark-natural-kernel-followup'
N='natural-prefix-approximation-followup'
rows=[
 ('NFK',f'{F}/source-preparation/sources/NFK.md',[],[[1,246]],f'{F}/source-preparation/freeze.json'),
 ('NFK-review',f'{F}/source-preparation/sources/NFK-review.md',[],[[1,108]],f'{F}/source-preparation/freeze.json'),
 ('MPK',f'{F}/source-preparation/sources/MPK.md',[],[[1,154]],f'{F}/source-preparation/freeze.json'),
 ('MPK-review',f'{F}/source-preparation/sources/MPK-review.md',[],[[1,146]],f'{F}/source-preparation/freeze.json'),
 ('NA',f'{F}/sources/NA.md',[[1,55]],[[56,201]],f'{F}/freeze.json'),
 ('NA-review',f'{F}/sources/NA-review.md',[],[[1,107]],f'{F}/freeze.json'),
 ('FKM',f'{F}/whole-record-natural-input-deficiency.md',[[1,110]],[[111,171]],f'{F}/freeze.json'),
 ('FKM-review','fixed-mark-natural-kernel-continuation-review/review-whole-record-natural-input-deficiency.md',[[1,75]],[],'fixed-mark-natural-kernel-continuation-review/freeze.json'),
 ('PCC',f'{F}/sources/PCC.md',[],[[1,150]],f'{F}/freeze.json'),
 ('PCC-review',f'{F}/sources/PCC-review.md',[],[[1,77]],f'{F}/freeze.json'),
 ('WS',f'{F}/sources/WS.md',[],[[1,210]],f'{F}/freeze.json'),
 ('WS-review',f'{F}/sources/WS-review.md',[],[[1,104]],f'{F}/freeze.json'),
 ('GW',f'{F}/sources/GW.md',[[1,115]],[],f'{F}/freeze.json'),
 ('GW-review',f'{F}/sources/GW-review.md',[],[[1,125]],f'{F}/freeze.json'),
 ('H',f'{N}/later-sources/H.md',[[1,95]],[[96,175]],f'{N}/freeze.json'),
 ('H-review',f'{N}/later-sources/H-review.md',[],[[1,210]],f'{N}/freeze.json'),
 ('SSW','own125-separated-source-intake/sources/main.md',[[1,293]],[],'own125-separated-source-intake/freeze.json'),
 ('SSW-review','own125-separated-source-intake/sources/review.md',[[1,119]],[],'own125-separated-source-intake/freeze.json')]
out=[]
for key,rel,fresh,retained,binding in rows:
    src=base/rel; pin=identity(src)
    obj=json.loads((base/binding).read_text())
    assert any(x.get('sha256')==pin['sha256'] and x.get('bytes')==pin['bytes'] for x in obj['objects']), (key,binding)
    target=dest/'sources'/f'{key}.md'; target.parent.mkdir(parents=True,exist_ok=True)
    assert not target.exists(); shutil.copyfile(src,target)
    out.append(dict(key=key,original=str(src),copy=str(target.relative_to(dest)),binding=binding,fresh=fresh,retained=retained,**pin))
bindings=sorted(set(x[4] for x in rows))
for i,rel in enumerate(bindings):
    target=dest/'bindings'/f'freeze-{i}.json';target.parent.mkdir(exist_ok=True)
    shutil.copyfile(base/rel,target)
extra=['own125-separated-source-intake/source-identities.json','own125-separated-source-intake/canonical-mapping-verification.json','own125-separated-source-intake/tree-chain-verification.json']
for rel in extra:
    shutil.copyfile(base/rel,dest/'bindings'/Path(rel).name)
counts={field:sum(b-a+1 for row in out for a,b in row[field]) for field in ['fresh','retained']}
assert counts==dict(fresh=862,retained=1924),counts
(dest/'source-identities.json').write_text(json.dumps(dict(sources=out,scope_LF=counts,bindings=bindings,extra_bindings=extra),indent=2)+'\n')
objects=[dict(path=str(p.relative_to(dest)),**identity(p)) for p in sorted(dest.rglob('*')) if p.is_file() and p.name!='freeze.json']
(dest/'freeze.json').write_text(json.dumps(dict(status='author old-source preparation frozen before candidate writing',math_programs=0,received_helpers=0,objects=objects,bound_count=len(objects),total_files=len(objects)+1),indent=2)+'\n')
print(json.dumps(dict(freeze=identity(dest/'freeze.json'),bound_count=len(objects),total_files=len(objects)+1,scope_LF=counts)))
