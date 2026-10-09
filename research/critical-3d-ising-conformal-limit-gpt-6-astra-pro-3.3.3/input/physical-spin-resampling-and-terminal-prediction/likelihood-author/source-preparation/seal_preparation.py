from pathlib import Path
import hashlib,json
B=Path('/workspace/scratch/028fc82c1e64')
P=B/'physical-spin-likelihood-frontier-followup/source-preparation'
def ident(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
source=[
('PSK','physical-spin-natural-kernel-followup/physical-spin-parity-and-whole-record-approximation.md',None),
('PSK-review','physical-spin-natural-kernel-continuation-review/review-physical-spin-parity-and-whole-record-approximation.md',None),
('PSE-v2','physical-spin-experiment-frontier-followup-v2/visible-domain-energy-and-source-biased-simulation.md',None),
('PSE-review','physical-spin-experiment-frontier-continuation-review/review-visible-domain-energy-and-source-biased-simulation.md',None),
('PSE-v2-review','physical-spin-experiment-frontier-review-v2-continuation/review-pse-v2-scope-continuation.md',None),
('VDG','visible-double-spin-geometry-frontier/critical-visible-domains-and-geometric-energy.md',None),
('VDG-review','visible-double-spin-geometry-continuation-review/review-critical-visible-domains-and-geometric-energy.md',None),
]+[(n,'physical-spin-natural-kernel-followup/source-preparation/sources/'+n+'.md',r) for n,r in [('GN',None),('GN-review',None),('FKM',None),('FKM-review',None),('NFK',[[1,118]]),('NFK-review',[[1,77]])]]
ledger=[]
for n,rel,scope in source:
 p=B/rel;b=p.read_bytes();out=P/'sources'/f'{n}.md';out.write_bytes(b)
 ledger.append(dict(name=n,original_path=str(p),copy=str(out.relative_to(P)),**ident(p),fresh_ranges=scope or [[1,b.count(b'\n')]],new_ancestor_votes=0))
bindings=[
'physical-spin-natural-kernel-followup/freeze.json',
'physical-spin-natural-kernel-continuation-review/freeze.json',
'physical-spin-experiment-frontier-followup-v2/freeze.json',
'physical-spin-experiment-frontier-followup-v2/correction.json',
'physical-spin-experiment-frontier-followup-v2/v1-to-v2.diff',
'physical-spin-experiment-frontier-continuation-review/freeze.json',
'physical-spin-experiment-frontier-review-v2-continuation/freeze.json',
'visible-double-spin-geometry-frontier/freeze.json',
'visible-double-spin-geometry-continuation-review/freeze.json',
]
for i,rel in enumerate(bindings):
 p=B/rel;out=P/'bindings'/f'{i:02d}-{p.name}';out.write_bytes(p.read_bytes())
 ledger.append(dict(name='binding-'+str(i),original_path=str(p),copy=str(out.relative_to(P)),**ident(p),scope='identity/version mapping only'))
c=json.loads((B/bindings[3]).read_text());old=(B/c['original']['path']).read_bytes();new=(B/source[2][1]).read_bytes()
assert old.count(c['old_literal'].encode())==1
assert old.replace(c['old_literal'].encode(),c['new_literal'].encode())==new
assert sum(sum(y-x+1 for x,y in x['fresh_ranges']) for x in ledger if 'fresh_ranges' in x)==1260
(P/'source-identities-and-reading.json').write_text(json.dumps(dict(sources=ledger,fresh_full_LF=1065,fresh_selected_LF=195,total_fresh_distinct_LF=1260,math_programs=0,received_helpers=0,new_GETs=0,metadata_runs=1,metadata_failures=0,new_review_votes=0,PSE_v2_literal_mapping=True),ensure_ascii=False,indent=2)+'\n')
objects=[dict(path=str(p.relative_to(P)),**ident(p)) for p in sorted(P.rglob('*')) if p.is_file() and p.name!='freeze.json']
(P/'freeze.json').write_text(json.dumps(dict(status='old-source preparation frozen; no candidate theorem; original goal OPEN',bound_count=len(objects),total_files=len(objects)+1,objects=objects),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(main=ident(P/'source-preparation.md'),freeze=ident(P/'freeze.json'),files=len(objects)+1,bound=len(objects)),indent=2))
