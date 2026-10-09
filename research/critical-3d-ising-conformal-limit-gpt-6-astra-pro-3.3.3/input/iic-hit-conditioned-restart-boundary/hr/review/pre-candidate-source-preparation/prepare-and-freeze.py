from pathlib import Path
import hashlib,json

base=Path('/workspace/scratch/028fc82c1e64')
dest=Path(__file__).resolve().parent
spec=[
('LM','iic-macroscopic-overlap-followup/gaussian-mixed-local-iic-meeting.md',187,[[1,187]]),
('LM-review','iic-macroscopic-overlap-continuation-review/review-gaussian-mixed-local-iic-meeting.md',106,[[1,106]]),
('IT','iic-infinite-component-followup/unique-infinite-iic-component-and-almost-sure-intersections.md',160,[[1,160]]),
('IT-review','iic-topology-interface-continuation-review/review-unique-infinite-iic-component-and-almost-sure-intersections.md',104,[[1,104]]),
('MI','finite-source-iic-meeting-interface/finite-source-meeting-and-iic-window-boundaries.md',171,[[1,171]]),
('MI-review','gaussian-pair-iic-continuation-review/review-finite-source-meeting-and-iic-window-boundaries.md',130,[[1,130]]),
('AR','averaged-current-return-followup/short-source-switching-and-gaussian-return.md',197,[[55,92],[126,177]]),
('AR-review','averaged-current-return-review/review-short-source-switching-and-gaussian-return.md',116,[]),
('AR-correction','averaged-current-return-postfreeze-reading-correction/reading-and-handoff-correction.md',12,[[1,12]]),
('BI','iic-intersection-bubble-followup/independent-iic-intersections-and-bubble-growth.md',224,[[1,51],[155,224]]),
('BI-review','iic-intersection-bubble-continuation-review/review-independent-iic-intersections-and-bubble-growth.md',102,[[15,55],[72,87]]),
('DV','deleted-domain-vacuum-followup/boundary-pinning-and-deleted-domain-vacuum-finiteness.md',155,[[1,28],[99,155]]),
('DV-review','deleted-domain-vacuum-continuation-review/review-boundary-pinning-and-deleted-domain-vacuum-finiteness.md',91,[[45,91]]),
('EH','iic-exterior-history-followup/actual-iic-interior-conditioning-and-component-histories.md',150,[[1,29],[95,150]]),
('EH-review','iic-exterior-history-continuation-review/review-actual-iic-interior-conditioning-and-component-histories.md',95,[[15,22],[57,88]])]
def identity(p,root=dest):
 b=p.read_bytes()
 return {'path':str(p.relative_to(root)),'bytes':len(b),'lf':b.count(b'\n'),'cr':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def objects(data):
 if isinstance(data,dict):
  if 'path' in data and 'sha256' in data:yield data
  for v in data.values():yield from objects(v)
 elif isinstance(data,list):
  for v in data:yield from objects(v)
(dest/'sources').mkdir(exist_ok=True)
rows=[];bindings=[]
for name,rel,lf,intervals in spec:
 src=base/rel;b=src.read_bytes();sha=hashlib.sha256(b).hexdigest()
 assert b.count(b'\n')==lf,(name,b.count(b'\n'),lf)
 f=src.parent/'freeze.json';fr=f.read_bytes();parsed=json.loads(fr)
 hits=[o for o in objects(parsed) if o.get('path')==src.name and o.get('sha256')==sha]
 assert hits,(name,'exact root freeze entry required')
 out=dest/'sources'/(name+'.md')
 if out.exists():assert out.read_bytes()==b,name
 else:out.write_bytes(b)
 fresh=sum(hi-lo+1 for lo,hi in intervals)
 r=identity(out);r.update(id=name,original=str(src),fresh_intervals=intervals,fresh_lf=fresh,retained_disjoint_lf=lf-fresh,read_scope='fresh full' if fresh==lf else 'fresh selected plus retained complete' if fresh else 'retained complete only',new_review_votes=0)
 rows.append(r)
 bindings.append({'id':name,'original_freeze_absolute':str(f),'original_freeze_sha256':hashlib.sha256(fr).hexdigest(),'original_freeze_git_blob':hashlib.sha1(b'blob '+str(len(fr)).encode()+b'\0'+fr).hexdigest(),'exact_source_entry':hits[0],'matching_redundant_entry_count':len(hits)})
fresh=sum(r['fresh_lf'] for r in rows);ret=sum(r['retained_disjoint_lf'] for r in rows)
assert (fresh,ret)==(1395,605),(fresh,ret)
(dest/'sources-and-reading.json').write_text(json.dumps({'sources':rows,'fresh_complete_principal_lf':858,'fresh_selected_supporting_lf':525,'fresh_AR_sidecar_lf':12,'fresh_total_lf':fresh,'retained_disjoint_lf':ret,'candidate_accessed':False,'new_ancestor_review_votes':0,'mathematical_programs':0,'received_helpers':0,'remote_or_primary_requests':0,'selfwritten_uv_metadata_invocations':2,'metadata_successes':1,'metadata_failures':1,'metadata_failure':'First invocation copied six valid sources and then rejected two redundant matching AR main entries in the old freeze; revised handling preserves matching duplicated identity entries and rechecks the six existing copies without mutation. No math ran.','role':'NI old AR/GM/UC/CK/DV/EH reviewer; LM/IT/MI source-reader here, no extra ancestor vote','navigation':'three readonly failed path/glob navigations repaired; combined MI display truncation repaired by main155–171 and review1–20; no mathematics missing'},ensure_ascii=False,indent=2)+'\n')
(dest/'source-freeze-bindings.json').write_text(json.dumps({'binding_kind':'local exact source-to-existing-freeze entry; not new remote GET','sources':bindings},ensure_ascii=False,indent=2)+'\n')
files=[identity(p) for p in sorted(dest.rglob('*')) if p.is_file() and p.name!='freeze.json']
assert not (dest/'freeze.json').exists()
(dest/'freeze.json').write_text(json.dumps({'format':'exact-byte-freeze-v1','candidate_before_proof':True,'bound_count':len(files),'objects':files,'mathematical_programs':0,'new_review_votes':0},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'file_count':len(files)+1,'bound_count':len(files),'main':identity(dest/'source-preparation.md'),'freeze':identity(dest/'freeze.json'),'fresh_lf':fresh,'retained_lf':ret,'new_votes':0,'math_runs':0},indent=2))
