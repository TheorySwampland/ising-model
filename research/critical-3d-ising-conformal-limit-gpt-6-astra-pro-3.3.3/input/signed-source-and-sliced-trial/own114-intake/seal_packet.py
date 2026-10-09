"""Self-authored terminal metadata seal; no mathematical execution."""
from pathlib import Path
import json,hashlib
B=Path(__file__).resolve().parent
def identity(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
rows=[dict(path=str(p.relative_to(B)),**identity(p.read_bytes())) for p in sorted(B.rglob('*')) if p.is_file() and p.name!='freeze.json']
f=dict(schema='bounded-intake-freeze-v1',status='frozen read-only source intake; zero new review votes',objects=rows,bound_count=len(rows),file_count=len(rows)+1,mathematical_programs=0,metadata_executions=3)
(B/'freeze.json').write_text(json.dumps(f,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(file_count=len(rows)+1,bound_count=len(rows),main=identity((B/'intake.md').read_bytes()),freeze=identity((B/'freeze.json').read_bytes())),indent=2))
