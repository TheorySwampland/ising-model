from pathlib import Path
import hashlib, json

B = Path('/workspace/scratch/028fc82c1e64')
D = Path(__file__).resolve().parent
assert not (D/'freeze.json').exists()

def ident(data):
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'), sha256=hashlib.sha256(data).hexdigest(), git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())

rows = [
('RF','whole-defect-scale-frontier-followup/pinned-root-source-flux-and-whole-defect-boundary.md','2c80051ebe855e662e65565558b60ce8f6a7e47a6763ff0f2e7ed9d081268c96',[[1,141]],[]),
('RF-review','whole-defect-scale-frontier-continuation-review/review-pinned-root-source-flux-and-whole-defect-boundary.md','8dafc0de74e3c8ce713a3be97bed670ee091f50f28fd14743f9dedfe3f064883',[[1,96]],[]),
('SNC-v2','selected-scale-native-capture-frontier-v2/selected-initial-excess-and-original-late-cost.md','8cb955c06248708bd3fcbf000100d9ec1b5732b16238cb17f83481e1768b1a8e',[],[[1,177]]),
('SNC-review','selected-scale-native-capture-continuation-review/review-selected-initial-excess-and-original-late-cost.md','0fc8b441842ef4b7b50c692a96df95f9153f1d52c30268fde8708f4dee30b2e9',[],[[1,79]]),
('SIE','selected-scale-native-capture-frontier/source-preparation/sources/SIE.md','3136ec2d478b6c505302ba248d2155c1c9e6a17a13fc4ca183043e4bef2511da',[[1,499]],[]),
('SIE-review','selected-scale-native-capture-frontier/source-preparation/sources/SIE-review.md','9e943be8c71b7d61fd2546b21fd0f5016b3b55f92f539d3088aabb233098dc9a',[[1,188]],[]),
('SUI','selected-scale-native-capture-frontier/concurrent-SUI/initial-gaussian-likelihood-moments-on-positive-density-scales.md','6ee2e150c6dbb83ab6ddc729c8e2969b94e0b638d9f75fb9e12fbd859a966a0e',[[1,252]],[]),
('SUI-review','selected-scale-native-capture-frontier/concurrent-SUI/review-initial-gaussian-likelihood-moments-on-positive-density-scales.md','44f4370711b15e4c340d9f0988e381765dffc13960764c5bd73626f553307110',[[1,107]],[]),
('PRF-v2','whole-defect-pinned-remainder-followup-v2/same-sq-pinned-remainder-and-relative-source-flux.md','b5b942c51652814630dd2d78c35256d01cc56854bff8ae4c7def7cb84ec0ccef',[[1,153]],[]),
('PRF-review','whole-defect-pinned-remainder-continuation-review/review-same-sq-pinned-remainder-and-relative-source-flux.md','49273da966fb2d467b1aabbd4872b824524fd9d0f8f40e9e0d92ad841db567aa',[[1,67]],[]),
('SMC','whole-defect-pinned-remainder-followup/source-supplement/sources/SMC.md','2161dbbbcf04a53a565ff8436ecd37df0d5dd6b11e3b1c132d70b44ddb1e71a1',[[1,180]],[[181,315]]),
('SMC-review','whole-defect-pinned-remainder-followup/source-supplement/sources/SMC-review.md','6833344c33b96f6492b73c78033d4aa3ea500299be1069f9084e3474eff74f73',[[1,241]],[]),
('GHSC','whole-defect-pinned-remainder-followup/source-preparation/sources/GHSC.md','43ce0e3c934d14aa073be18d93015d6cd11280c65548609bf817adfc9910f0da',[[1,250]],[[251,586]]),
('GHSC-review','whole-defect-pinned-remainder-followup/source-preparation/sources/GHSC-review.md','d4dea9ef22f2c28cadc53fc8bdfa94d08ff3d41774fe783a26213b5121c3467c',[[1,115]],[]),
('GW','whole-defect-pinned-remainder-followup/source-preparation/sources/GW.md','45f1206c384a526d29ca36b25b23be9799b6f3da8bc97fb89f28d0ce3fdb8814',[[1,520],[650,1018]],[]),
('GW-review','whole-defect-pinned-remainder-followup/source-preparation/sources/GW-review.md','a0938349fc1fb21474e0a9f9cd101a4e7e17b85c29c7706d59d63966edd613e5',[[1,189]],[]),
('SD','sq-selected-scale-interface-followup/source-supplement/sources/SD.md','09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1',[[1,358]],[]),
('SD-review','sq-selected-scale-interface-followup/source-supplement/sources/SD-review.md',None,[[1,65]],[]),
]
bindings = {
 'SIE-binding.json':'selected-scale-native-capture-frontier/source-preparation/bindings/SIE.json',
 'SUI-identities.json':'selected-scale-native-capture-frontier/concurrent-SUI/identities.json',
 'SUI-tree-binding.json':'selected-scale-native-capture-frontier/concurrent-SUI/tree-binding.json',
 'SUI-freeze.json':'selected-scale-native-capture-frontier/concurrent-SUI/freeze.json',
 'SNC-v2-correction.json':'selected-scale-native-capture-frontier-v2/correction.json',
 'SNC-v2-freeze.json':'selected-scale-native-capture-frontier-v2/freeze.json',
 'SNC-review-freeze.json':'selected-scale-native-capture-continuation-review/freeze.json',
 'PRF-v2-correction.json':'whole-defect-pinned-remainder-followup-v2/correction.json',
 'PRF-v2-freeze.json':'whole-defect-pinned-remainder-followup-v2/freeze.json',
 'PRF-review-freeze.json':'whole-defect-pinned-remainder-continuation-review/freeze.json',
 'prior-PRF-prep-reading.json':'whole-defect-pinned-remainder-review/source-preparation/source-identities-and-reading.json',
 'prior-PRF-prep-freeze.json':'whole-defect-pinned-remainder-review/source-preparation/freeze.json',
 'prior-NPF-prep-identities.json':'native-prediction-frontier-followup/source-preparation/identities.json',
 'prior-NPF-prep-freeze.json':'native-prediction-frontier-followup/source-preparation/freeze.json',
 'SD-old-GET.json':'sq-selected-scale-interface-followup/source-supplement/acquisition/SD.json',
 'SD-review-old-GET.json':'sq-selected-scale-interface-followup/source-supplement/acquisition/SD-review.json',
}
originals = {}
records = []
for name, path, sha, fresh, retained in rows:
    p = B/path
    data = p.read_bytes()
    m = ident(data)
    if sha: assert m['sha256']==sha, (name,m)
    if name=='SD-review': assert m['git_blob']=='95a45b2d19e1e59ba26402b8b6fd2397b54253e8'
    fn = 'sources/'+name+'.md'
    (D/fn).parent.mkdir(parents=True,exist_ok=True)
    (D/fn).write_bytes(data)
    originals[str(p)]=data
    covered={k for a,b in fresh+retained for k in range(a,b+1)}
    assert all(1<=k<=m['LF'] for k in covered)
    records.append(dict(label=name,source_path=str(p),copy=fn,**m,fresh_ranges=fresh,retained_ranges=retained,not_read_this_preparation_LF=m['LF']-len(covered)))
for name,path in bindings.items():
    data=(B/path).read_bytes()
    (D/'bindings').mkdir(exist_ok=True)
    (D/'bindings'/name).write_bytes(data)
    originals[str(B/path)]=data
    records.append(dict(label=name,source_path=str(B/path),copy='bindings/'+name,**ident(data),scope='identity/binding projection only; not mathematical body reading'))
maps=[]
for label,sha in [('SIE','8f044f3000d49b739320f4b14a195b8f6c2b1155247857f1c412f682faa3e412'),('SUI','81d136da0475ebafe88b26b8bbd295252b6eba0b967bea6612b82e99d000261d')]:
    data=(D/'sources'/f'{label}.md').read_bytes()
    raw=b''.join(data.splitlines(keepends=True)[2:])
    assert ident(raw)['sha256']==sha
    maps.append(dict(label=label,operation='remove canonical LF1-2 only',raw_identity=ident(raw)))
fresh=sum(b-a+1 for row in rows for a,b in row[3])
retained=sum(b-a+1 for row in rows for a,b in row[4])
assert (fresh,retained)==(3790,727)
ledger=dict(status='independent old-source preparation frozen before candidate exposure',fresh_math_LF=fresh,retained_disjoint_math_LF=retained,not_read_this_preparation_math_LF=129,new_candidate_read=False,new_candidate_formulas_received=False,new_proof_contributions=0,new_ancestor_votes=0,math_programs=0,received_helpers=0,new_GETs=0,uv_metadata_successes=1,uv_metadata_failures=0,failed_shell_path_lookups=1,failed_lookup='head of nonexistent whole-defect-pinned-remainder-review/source-preparation/read-scope.json; subsequently real filename obtained with rg',canonical_maps=maps,sources=records)
(D/'identities-and-reading.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
assert all(Path(p).read_bytes()==data for p,data in originals.items())
files=[]
for p in sorted(D.rglob('*')):
    if p.is_file(): files.append(dict(path=str(p.relative_to(D)),**ident(p.read_bytes())))
freeze=dict(packet='SQE independent old-source preparation',bound_count=len(files),files=files)
(D/'freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
for rec in files: assert ident((D/rec['path']).read_bytes())=={k:v for k,v in rec.items() if k!='path'}
print(json.dumps(dict(files=len(files)+1,bound=len(files),main=ident((D/'source-preparation.md').read_bytes()),freeze=ident((D/'freeze.json').read_bytes()),fresh_LF=fresh,retained_LF=retained,not_read_LF=129,originals_verified=len(originals)),indent=2))
