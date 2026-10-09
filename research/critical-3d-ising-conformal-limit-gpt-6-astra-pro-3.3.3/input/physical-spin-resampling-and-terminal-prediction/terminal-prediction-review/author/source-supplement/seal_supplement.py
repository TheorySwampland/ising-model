from pathlib import Path
import hashlib,json,shutil
B=Path('/workspace/scratch/028fc82c1e64');D=B/'native-prediction-frontier-followup/source-supplement'
def ident(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
p=B/'shared-avoidance-review/current-hit-prediction.md';assert ident(p)['sha256']=='d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc'
(D/'sources').mkdir(exist_ok=True);shutil.copyfile(p,D/'sources/HP.md');shutil.copyfile(B/'shared-avoidance-review/source-manifest.json',D/'old-source-manifest.json')
objects=[dict(path=str(p.relative_to(D)),**ident(p)) for p in sorted(D.rglob('*')) if p.is_file() and p.name!='freeze.json']
(D/'freeze.json').write_text(json.dumps(dict(status='old-source supplement; zero new review votes',bound_count=len(objects),objects=objects),indent=2)+'\n')
print(json.dumps(dict(files=len(objects)+1,bound=len(objects),freeze=ident(D/'freeze.json')),indent=2))
