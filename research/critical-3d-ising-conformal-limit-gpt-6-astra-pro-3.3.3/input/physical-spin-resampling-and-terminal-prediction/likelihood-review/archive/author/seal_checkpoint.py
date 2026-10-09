from pathlib import Path
import hashlib,json
P=Path('/workspace/scratch/028fc82c1e64/physical-spin-likelihood-frontier-followup')
def ident(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
old=json.loads((P/'source-preparation/freeze.json').read_text())
assert ident(P/'source-preparation/freeze.json')['sha256']=='60ead353d0f14f8ccfee810601d61e24f3cb53cffa8e4daa2e629ea18f01ae17'
for o in old['objects']:
 got=ident(P/'source-preparation'/o['path'])
 for k in got: assert got[k]==o[k],(o['path'],k)
objects=[dict(path=str(p.relative_to(P)),**ident(p)) for p in sorted(P.rglob('*')) if p.is_file() and p!=P/'freeze.json']
(P/'freeze.json').write_text(json.dumps(dict(status='unreviewed unresolved checkpoint; no adoption request; original problem OPEN',math_programs=0,received_helpers=0,new_GETs=0,metadata_successes=2,metadata_failures=0,new_review_votes=0,bound_count=len(objects),total_files=len(objects)+1,objects=objects),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(main=ident(P/'likelihood-resampling-and-unpaid-small-probability-tail.md'),freeze=ident(P/'freeze.json'),files=len(objects)+1,bound=len(objects)),indent=2))
