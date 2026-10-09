from pathlib import Path
import hashlib, json
from datetime import datetime, timezone

R=Path('/workspace/scratch/028fc82c1e64')
D=R/'theta-defect-drift-continuation-review'
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def enc(x):
    return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()

assert not (D/'reception-verification.json').exists()
specs=[
    ('author-v1','theta-defect-drift-followup',50,'c86fec21b654bb19013c7174406c3cee526f9dabaf406fd311530c08cbe86f5c'),
    ('author-v2','theta-defect-drift-followup-v2',5,'dd02931a02975e34a386dec602f09744c38ad636b55d6da38d749ee92f266ff4'),
    ('independent-preparation','theta-defect-drift-review/source-preparation',35,'7c438364e1be063d97c35a35ea307f2c7a0533d5e4e97b6a45c7b5a9d63a1a0a'),
]
copies=[]; packets=[]
for label,src,n,sha in specs:
    S=R/src; fb=(S/'freeze.json').read_bytes()
    assert ident(fb)['sha256']==sha
    f=json.loads(fb); rows=f['objects']
    files={p.relative_to(S).as_posix():p for p in S.rglob('*') if p.is_file()}
    assert len(rows)==n-1 and len(files)==n
    assert set(files)=={x['path'] for x in rows}|{'freeze.json'}
    for x in rows:
        assert ident(files[x['path']].read_bytes())=={k:x[k] for k in ident(b'')}
    current=[]
    for name,p in sorted(files.items()):
        raw=p.read_bytes(); out=D/'archive'/label/name
        assert not out.exists()
        copies.append((out,raw)); current.append(dict(path=name,**ident(raw)))
    packets.append(dict(label=label,source=str(S),target='archive/'+label,files=n,
        freeze=ident(fb),objects=current))

main='bubble-scale-clock-and-defect-increments.md'
v1=(R/specs[0][1]/main).read_bytes()
v2=(R/specs[1][1]/main).read_bytes()
correction=json.loads((R/specs[1][1]/'correction.json').read_bytes())
old=correction['literal_old'].encode(); new=correction['literal_new'].encode()
assert v1.count(old)==1 and v2==v1.replace(old,new,1)
assert len(v2)==len(v1)+1 and v1.count(b'\n')==v2.count(b'\n')==202
assert v2.replace(new,old,1)==v1
assert ident(v1)=={k:correction['v1'][k] for k in ident(b'')}
assert ident(v2)=={k:correction['v2'][k] for k in ident(b'')}
assert ident(v2)['sha256']=='8b65e203882d9ff56cc5eff7ec5c95ffce67567eed9354f7725014719bd0ad6a'

for p,b in copies:
    p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(b)
record=dict(unit='Ising 3.3.3',reviewer='root',candidate='TDI-v2 after one mandatory TDI16 operator correction',
    checked_at=datetime.now(timezone.utc).isoformat(),source_packet_files=90,
    all_original_inventory_and_identities_exact=True,original_source_edits=0,packets=packets,
    v1=ident(v1),v2=ident(v2),literal_correction=dict(
        old=correction['literal_old'],new=correction['literal_new'],
        inserted_ascii_plus_bytes=1,LF_delta=0,replacement_count=1,
        all_other_bytes_unchanged=True,inverse_exact=True),
    review_history=dict(v1_mandatory_corrections=1,resolved_in_v2=1,
        correction_kind='Missing addition operator in the displayed TDI16; full review was still in progress',
        final_verdict='Deferred to the separate complete analytic review'),
    exposure_order=[
        'Root independent old-source preparation frozen before any candidate, new formula or full request reception',
        'Formal v1 handoff, complete 202 LF manuscript and 10-item request plus author ledgers read',
        'Root detected missing plus in TDI16 and requested an additive immutable correction packet without giving a new proof',
        'Author froze v2; root read all correction records, the sole diff and the complete 202 LF v2',
        'Root completed bounded fresh GW source reading; current original inventory and exact copy check precede final verdict',
    ],
    mathematical_programs=0,received_helpers_executed=0,
    review_selfwritten_uv_metadata_successes_so_far=1)
(D/'reception-verification.json').write_bytes(enc(record))
for p,b in copies:
    assert p.read_bytes()==b
print(json.dumps(dict(source_files=90,all_exact=True,
    v1=ident(v1),v2=ident(v2),sole_plus_correction_verified=True,
    verification=ident((D/'reception-verification.json').read_bytes()),
    mathematical_verdict='not yet frozen',mathematical_programs=0)))
