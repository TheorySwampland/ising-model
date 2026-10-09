from pathlib import Path
import hashlib,json

B=Path('/workspace/scratch/028fc82c1e64')
D=Path(__file__).resolve().parent
def ident(x):
    return dict(bytes=len(x),LF=x.count(b'\n'),CR=x.count(b'\r'),sha256=hashlib.sha256(x).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest())
def verify(folder,sha):
    d=B/folder
    f=(d/'freeze.json').read_bytes()
    assert ident(f)['sha256']==sha
    j=json.loads(f)
    rows=j.get('objects',j.get('files'))
    names={r['path'] for r in rows}
    assert {str(p.relative_to(d)) for p in d.rglob('*') if p.is_file()}==names|{'freeze.json'}
    out=[]
    for r in rows:
        m=ident((d/r['path']).read_bytes())
        assert all(m[k]==r[k] for k in m),(folder,r['path'])
        out.append(dict(path=r['path'],**m))
    return dict(folder=folder,files=len(rows)+1,bound=len(rows),freeze=ident(f),verified=out)
out=[verify('sq-selected-scale-interface-followup','8808615bbd5a4733b399c04af274b3b5df794c3d26377a336d5d91a949f5368b'),verify('sq-selected-scale-interface-review/source-preparation','7838ca01650a69dcf9b308264c75bd500d9d60f324a973135572b70072524b9a')]
(D/'initial-identity-audit.json').write_text(json.dumps(dict(math_programs=0,received_helpers=0,uv_metadata_run=1,packets=out),indent=2)+'\n')
print(json.dumps([dict(folder=r['folder'],files=r['files'],bound=r['bound'],freeze_sha=r['freeze']['sha256']) for r in out],indent=2))
