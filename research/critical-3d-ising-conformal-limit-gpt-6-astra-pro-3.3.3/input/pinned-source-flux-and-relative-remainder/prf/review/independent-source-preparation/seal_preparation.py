from pathlib import Path
import hashlib,json
B=Path('/workspace/scratch/028fc82c1e64')
P=B/'whole-defect-pinned-remainder-review/source-preparation'
A=B/'whole-defect-pinned-remainder-followup/source-preparation'
S=B/'whole-defect-pinned-remainder-followup/source-supplement'
def ident(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
freezes={A:json.loads((A/'freeze.json').read_text()),S:json.loads((S/'freeze.json').read_text())}
assert ident(A/'freeze.json')['sha256']=='dc1a078d1675757bd34f131a94560be0732f2fb6684d8e53c71667abdb4a7adc'
assert ident(S/'freeze.json')['sha256']=='937717121e00165b139b5af97e0a0b0a1ea536004e4688d816b151982a199ab9'
ledger=[]
for n in ['RF','RF-review','GHSC','GHSC-review','SMC','SMC-review','WS','WS-review','SPT','SPT-review']:
 base=S if n.startswith('SMC') else A;p=base/'sources'/f'{n}.md'
 row=next(x for x in freezes[base]['objects'] if x['path']==f'sources/{n}.md')
 got=ident(p)
 for k in got: assert got[k]==row[k],(n,k)
 out=P/'sources'/f'{n}.md';out.write_bytes(p.read_bytes())
 ledger.append(dict(name=n,original_path=str(p),copy=str(out.relative_to(P)),**got,fresh_ranges=[[1,got['LF']]],reading='fresh full; earlier roles and earlier readings retained but no extra vote'))
assert sum(x['LF'] for x in ledger)==2589
smc=(S/'sources/SMC.md').read_bytes().splitlines(keepends=True)
raw=b''.join(smc[:2]+smc[4:])
assert hashlib.sha256(raw).hexdigest()=='569a9a7e91a4e73d85775b14fb91efe11a6a14753f1a21d3f0f2e6d9a8a7ce32'
bindings=[A/'freeze.json',S/'freeze.json',A/'bindings/RF-author-freeze.json',A/'bindings/RF-review-freeze.json',A/'bindings/RF-independent-source-identities.json',S/'bindings/AC-source-manifest.json']
for i,p in enumerate(bindings):
 out=P/'bindings'/f'{i:02d}-{p.name}';out.write_bytes(p.read_bytes());ledger.append(dict(name='binding-'+str(i),original_path=str(p),copy=str(out.relative_to(P)),**ident(p),reading='identity only, not ancestor semantic reading'))
(P/'source-identities-and-reading.json').write_text(json.dumps(dict(status='independent preparation before candidate exposure; no new candidate formula received or sent',fresh_full_LF=2589,fresh_selected_LF=0,new_ancestor_votes=0,math_programs=0,received_helpers=0,new_GETs=0,metadata_successes=1,metadata_failures=0,SMC_banner_mapping=dict(removed_canonical_lines=[3,4],raw_bytes=len(raw),raw_LF=raw.count(b'\n'),raw_sha256=hashlib.sha256(raw).hexdigest(),raw_git_blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()),sources=ledger),ensure_ascii=False,indent=2)+'\n')
objects=[dict(path=str(p.relative_to(P)),**ident(p)) for p in sorted(P.rglob('*')) if p.is_file() and p!=P/'freeze.json']
(P/'freeze.json').write_text(json.dumps(dict(status='candidate-before-reading old-source preparation frozen; no verdict',bound_count=len(objects),total_files=len(objects)+1,objects=objects),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(main=ident(P/'source-preparation.md'),freeze=ident(P/'freeze.json'),files=len(objects)+1,bound=len(objects)),indent=2))
