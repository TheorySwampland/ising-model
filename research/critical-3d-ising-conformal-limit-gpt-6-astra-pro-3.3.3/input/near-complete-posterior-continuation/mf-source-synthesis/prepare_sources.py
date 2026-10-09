"""Metadata-only copying and identity checks for the bounded mixed-field intake."""
from pathlib import Path
import hashlib, json, shutil

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'mixed-field-followup'
SNAP=BASE/'posterior-strength-preparation-parent.json'
snapshot=json.loads(SNAP.read_text())
tree={x['path']:x for x in snapshot['tree']['tree']}
U='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/'
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),lf=b.count(b'\n'),cr=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
specs=[
 ('FO.md','ising-model/'+U+'work/fixed-odd-degree-binder-budget.md',U+'work/fixed-odd-degree-binder-budget.md','full'),
 ('FO-review.md','ising-model/'+U+'work/review-fixed-odd-degree-binder-budget.md',U+'work/review-fixed-odd-degree-binder-budget.md','full'),
 ('SQ.md','ising-model/'+U+'work/square-root-plane-contacts.md',U+'work/square-root-plane-contacts.md','selected LF 1–180; exact list SQ9–14'),
 ('AM.md','ising-model/'+U+'work/automatic-spin-tangent-moments.md',U+'work/automatic-spin-tangent-moments.md','full'),
 ('UT.md','all-strength-even-followup/sources/UT.md',U+'work/gaussian-enveloped-target-prediction.md','full; prior complete review retained, not reread'),
 ('PAT.md','posterior-hessian-continuation/sources/PAT.md',U+'work/posterior-appell-transfer-and-all-strength-tensors.md','full; prior complete review retained, not reread'),
 ('AH.md','posterior-hessian-continuation/all-strength-raw-hessian-via-innovations.md',None,'full; own prior complete independent review retained'),
 ('AE.md','all-strength-even-followup/all-strength-even-quadratic-prediction.md',None,'full; own author; external complete PASS received during task'),
 ('GW.md','raw-gaussian-positive-time-interface/sources/growing-scale-defect-propagation.md','research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/growing-scale-defect-propagation.md','selected LF 1–210 only; earlier whole-file output truncated, not claimed full'),
 ('WS.md','finite-deletion-geometry-followup/sources/WS.md','research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/weak-observation-gaussian-source.md','selected LF 1–150; needed WS4–5; prior full reading retained'),
 ('AE-review.md','all-strength-even-continuation-review/review-all-strength-even-quadratic-prediction.md',None,'selected LF 1–25 only, actual PASS and scope/identity reception; not a new complete read'),
]
rows=[]
for name,src,rpath,scope in specs:
    src=BASE/src; dst=OUT/'sources'/name
    if dst.exists(): assert dst.read_bytes()==src.read_bytes(),dst
    else: shutil.copyfile(src,dst)
    row={'file':'sources/'+name,'copied_from':str(src),'reading':scope,**ident(dst)}
    if rpath:
        assert tree[rpath]['sha']==row['git_blob'],(name,tree[rpath]['sha'],row['git_blob'])
        row.update(ref=snapshot['head'],tree=snapshot['tree']['sha'],repository_path=rpath)
    else:
        row['binding']='Exact earlier frozen scratch object; frozen packet path retained in copied_from.'
        matches=[p for p,e in tree.items() if e['type']=='blob' and e['sha']==row['git_blob']]
        row['same_blob_in_fixed_snapshot']=matches
    rows.append(row)
peer='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/'
for name,scope in [
 ('gaussian-detection-repair.md','full'),('review-gaussian-detection-repair.md','full'),
 ('variance-field.md','full'),('review-variance-field.md','full'),
 ('moment-transfer.md','full'),('compact-detector.md','full; attribution only, no separated-analyticity premise adopted'),
 ('reflection-deficit.md','selected keyword lines only; attribution locator, not a theorem input')]:
    dst=OUT/'sources'/name; row={'file':'sources/'+name,'reading':scope,**ident(dst)}
    assert tree[peer+name]['sha']==row['git_blob'],(name,tree[peer+name]['sha'],row['git_blob'])
    row.update(ref=snapshot['head'],tree=snapshot['tree']['sha'],repository_path=peer+name)
    rows.append(row)
ledger={'kind':'bounded source intake; zero new independent mathematical review votes','snapshot':{'path':str(SNAP),'head':snapshot['head'],'tree':snapshot['tree']['sha'],**ident(SNAP)},'sources':rows,'execution':{'mathematical_programs':0,'received_helpers':0,'purpose':'hashing, exact copying, source identity checks only'}}
(OUT/'source-identities.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'sources':len(rows),'fresh_full_lf':sum(r['lf'] for r in rows if r['reading'].startswith('full')),'snapshot_head':snapshot['head']},ensure_ascii=False))
