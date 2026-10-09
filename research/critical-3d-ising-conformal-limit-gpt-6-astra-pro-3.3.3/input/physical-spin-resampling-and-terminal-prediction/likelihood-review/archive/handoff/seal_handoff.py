from pathlib import Path
import hashlib, json
BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=Path(__file__).resolve().parent
def ident(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
root=BASE/'physical-spin-likelihood-frontier-followup'
assert ident(root/'freeze.json')['sha256']=='905def7e3171a4e94bba32ef5365efa242ad8ed22fd2d47699a22aa26f12203d'
m=json.loads((root/'freeze.json').read_text())
assert {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}=={e['path'] for e in m['objects']}|{'freeze.json'}
for e in m['objects']:
 got=ident(root/e['path'])
 assert all(got[k]==e[k] for k in got)
assert ident(BASE/'physical-spin-likelihood-frontier-review/source-preparation/freeze.json')['sha256']=='5217f10e606bee1c631aa11cf32ad8f6914c123aaf582d3d06a42121c3383424'
objects=[dict(path=p.relative_to(OUT).as_posix(),**ident(p)) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='freeze.json']
assert not (OUT/'freeze.json').exists()
(OUT/'freeze.json').write_text(json.dumps(dict(status='additive complete review handoff, original checkpoint unchanged; no verdict',bound_count=len(objects),total_files=len(objects)+1,original_packet_files_verified=30,metadata_successes_this_addendum=1,metadata_failures_this_addendum=0,math_programs=0,received_helpers=0,objects=objects),indent=2)+'\n')
print(json.dumps(dict(total_files=len(objects)+1,main=ident(OUT/'review-request.md'),freeze=ident(OUT/'freeze.json')),indent=2))
