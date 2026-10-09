from pathlib import Path
import json, hashlib
from datetime import datetime, timezone
R=Path('/workspace/scratch/028fc82c1e64');D=R/'natural-prefix-approximation-continuation-review'
def ident(b):
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def enc(x):return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
assert not (D/'reception-verification.json').exists()
specs=[
 ('author','natural-prefix-approximation-followup',32,'f11bf40f136d7a7ca12321729cafaf3ee12aa4c62b380ed9a7ebd674d06a5b1c'),
 ('independent-preparation','natural-prefix-approximation-review/source-preparation',23,'0cee36aa46178a1000e1c2ac76f3fff38096cd307231c2d28f7d7f68dd5f0668')]
copies=[];packets=[]
for label,src,n,sha in specs:
 S=R/src;fb=(S/'freeze.json').read_bytes();assert ident(fb)['sha256']==sha
 f=json.loads(fb);rows=f['objects'];assert len(rows)==n-1
 files={p.relative_to(S).as_posix():p for p in S.rglob('*') if p.is_file()}
 assert set(files)=={x['path'] for x in rows}|{'freeze.json'}
 for x in rows:assert ident(files[x['path']].read_bytes())=={k:x[k] for k in ident(b'')}
 current=[]
 for name,p in sorted(files.items()):
  raw=p.read_bytes();out=D/'archive'/label/name;assert not out.exists()
  copies.append((out,raw));current.append(dict(path=name,**ident(raw)))
 packets.append(dict(label=label,source=str(S),target='archive/'+label,files=n,freeze=ident(fb),objects=current))
author_main=R/'natural-prefix-approximation-followup/local-natural-prefix-error-and-deficit-scale.md'
assert ident(author_main.read_bytes())==dict(bytes=17486,LF=201,CR=0,sha256='babfe01285c3bf6530f0df5d824c187c6cdc49c929af715b24473a6d0051075d',git_blob='344ea137d9dfe9f75fd075e3eccaa993c5abeba9')
for p,b in copies:p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
v=dict(unit='Ising 3.3.3',reviewer='root',candidate='NA-v1',status='Complete source-byte reception verified; mathematical verdict is deferred to the full review',checked_at=datetime.now(timezone.utc).isoformat(),source_packet_files=55,all_original_inventory_and_identities_exact=True,original_source_edits=0,packets=packets,exposure_order=['Independent old-source preparation frozen before any candidate/formula reception','Formal author handoff after its own freeze and root prep freeze','Root complete main/request/ledger display and first reading','Current complete identity/inventory copy before final review formation and verdict'],mathematical_programs=0,received_helpers_executed=0,review_self_written_uv_metadata_successes_so_far=1)
(D/'reception-verification.json').write_bytes(enc(v))
for p,b in copies:assert p.read_bytes()==b
print(json.dumps(dict(source_files=55,all_exact=True,main=ident(author_main.read_bytes()),verification=ident((D/'reception-verification.json').read_bytes()),mathematical_verdict='not yet frozen',math_programs=0)))
