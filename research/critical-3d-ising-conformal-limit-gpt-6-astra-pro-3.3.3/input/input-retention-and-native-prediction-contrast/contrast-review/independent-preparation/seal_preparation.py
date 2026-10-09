from pathlib import Path
import hashlib,json
B=Path('/workspace/scratch/028fc82c1e64');D=Path(__file__).resolve().parent
assert not (D/'freeze.json').exists()
def ident(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
N='native-prediction-frontier-followup/source-preparation/'
spec=[
 ('NPF','native-prediction-frontier-followup/terminal-full-pool-contact-and-prediction.md',[(1,136)],[]),
 ('NPF-review','native-prediction-frontier-continuation-review/review-terminal-full-pool-contact-and-prediction.md',[(1,67)],[]),
 ('SP',N+'sources/SP.md',[(1,278)],[]),('SP-review',N+'sources/SP-review.md',[],[(1,239)]),
 ('CD',N+'sources/CD.md',[(1,209)],[]),('CD-review',N+'sources/CD-review.md',[],[(1,87)]),
 ('LH',N+'sources/LH.md',[(1,209)],[]),('LH-review-v2',N+'sources/LH-review-v2.md',[],[(1,83)]),
 ('HP','native-prediction-frontier-followup/source-supplement/sources/HP.md',[(1,290),(361,423)],[(291,360),(424,474)])]
rows=[]
for name,rel,fresh,retained in spec:
 p=B/rel;out=D/'sources'/f'{name}.md';out.parent.mkdir(exist_ok=True);i=ident(p)
 assert sorted(n for a,b in fresh+retained for n in range(a,b+1))==list(range(1,i['LF']+1))
 out.write_bytes(p.read_bytes());assert ident(out)==i
 rows.append(dict(name=name,source_path=str(p),copy_path=str(out.relative_to(D)),**i,fresh_ranges=fresh,retained_ranges=retained))
bind=[
 ('NPF-freeze.json','native-prediction-frontier-followup/freeze.json'),
 ('NPF-review-freeze.json','native-prediction-frontier-continuation-review/freeze.json'),
 ('old-native-prep-freeze.json',N+'freeze.json'),
 ('old-native-prep-identities.json',N+'identities.json'),
 ('old-native-prep-reading.md',N+'source-preparation.md'),
 ('HP-supplement-freeze.json','native-prediction-frontier-followup/source-supplement/freeze.json'),
 ('HP-supplement-reading.md','native-prediction-frontier-followup/source-supplement/source-supplement.md'),
 ('LH-review-v2-correction.json',N+'bindings/LH-review-correction.json')]
bindings=[]
for name,rel in bind:
 p=B/rel;out=D/'bindings'/name;out.parent.mkdir(exist_ok=True);out.write_bytes(p.read_bytes());assert ident(out)==ident(p)
 bindings.append(dict(source_path=str(p),copy_path=str(out.relative_to(D)),**ident(p)))
count=lambda k:sum(b-a+1 for r in rows for a,b in r[k])
(D/'sources-and-reading.json').write_text(json.dumps(dict(candidate_access=False,new_formula_received=False,proof_contribution=False,
 sources=rows,bindings=bindings,fresh_distinct_LF=count('fresh_ranges'),retained_distinct_LF=count('retained_ranges'),
 execution=dict(math=0,received_helpers=0,GET=0,primary=0,uv_metadata_success=1,uv_metadata_failure=0),new_ancestor_votes=0),ensure_ascii=False,indent=2)+'\n')
files=[dict(path=str(p.relative_to(D)),**ident(p)) for p in sorted(D.rglob('*')) if p.is_file()]
(D/'freeze.json').write_text(json.dumps(dict(status='independent old-source preparation frozen before candidate access',bound_count=len(files),files=files),indent=2)+'\n')
print(json.dumps(dict(files=len(files)+1,bound=len(files),main=ident(D/'source-preparation.md'),freeze=ident(D/'freeze.json'),fresh=count('fresh_ranges'),retained=count('retained_ranges'))))
