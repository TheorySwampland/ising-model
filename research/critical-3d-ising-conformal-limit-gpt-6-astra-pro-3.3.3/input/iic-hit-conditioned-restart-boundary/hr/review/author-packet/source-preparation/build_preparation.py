"""Author's new self-written source identity operation; no mathematical program."""
from pathlib import Path
import hashlib
import json
import shutil

ROOT=Path('/workspace/scratch/028fc82c1e64')
OUT=Path(__file__).resolve().parent
specs=[
 ('LM','iic-macroscopic-overlap-followup/gaussian-mixed-local-iic-meeting.md','fresh'),
 ('LM-review','iic-macroscopic-overlap-continuation-review/review-gaussian-mixed-local-iic-meeting.md','fresh'),
 ('AR','averaged-current-return-followup/short-source-switching-and-gaussian-return.md','fresh'),
 ('AR-review','averaged-current-return-review/review-short-source-switching-and-gaussian-return.md','fresh'),
 ('IT','iic-infinite-component-followup/unique-infinite-iic-component-and-almost-sure-intersections.md','retained'),
 ('IT-review','iic-topology-interface-continuation-review/review-unique-infinite-iic-component-and-almost-sure-intersections.md','retained'),
 ('MI','finite-source-iic-meeting-interface/finite-source-meeting-and-iic-window-boundaries.md','retained'),
 ('MI-review','gaussian-pair-iic-continuation-review/review-finite-source-meeting-and-iic-window-boundaries.md','retained'),
 ('BI','iic-intersection-bubble-followup/independent-iic-intersections-and-bubble-growth.md','retained'),
 ('BI-review','iic-intersection-bubble-continuation-review/review-independent-iic-intersections-and-bubble-growth.md','retained'),
 ('DV','deleted-domain-vacuum-followup/boundary-pinning-and-deleted-domain-vacuum-finiteness.md','retained'),
 ('DV-review','deleted-domain-vacuum-continuation-review/review-boundary-pinning-and-deleted-domain-vacuum-finiteness.md','retained'),
 ('EH','iic-exterior-history-followup/actual-iic-interior-conditioning-and-component-histories.md','retained'),
 ('EH-review','iic-exterior-history-continuation-review/review-actual-iic-interior-conditioning-and-component-histories.md','retained')]

def id(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def put(name,obj):
 p=OUT/name
 assert not p.exists(),p
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

rows=[]
for key,path,scope in specs:
 p=ROOT/path; f=p.parent/'freeze.json'
 manifest=json.loads(f.read_text())
 objects=manifest.get('objects',manifest.get('files',[]))
 matches=[r for r in objects if r.get('path')==p.name]
 assert len(matches)==1,(key,list(manifest),p.name)
 row=matches[0]; got=id(p)
 for k in ['bytes','LF','CR','sha256','git_blob']:
  if k in row: assert got[k]==row[k],(key,k)
 dest=OUT/'sources'/f'{key}.md'; assert not dest.exists()
 dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest)
 assert p.read_bytes()==dest.read_bytes()
 rows.append(dict(key=key,path=str(p),copy=str(dest.relative_to(OUT)),identity=got,read_scope=scope,read_range=[1,got['LF']],origin_freeze=dict(path=str(f),**id(f)),origin_member=row))
fresh=sum(r['identity']['LF'] for r in rows if r['read_scope']=='fresh')
retained=sum(r['identity']['LF'] for r in rows if r['read_scope']=='retained')
assert (fresh,retained)==(606,1382),(fresh,retained)
correction=ROOT/'averaged-current-return-review/author-additive-correction'
for name in ['reading-and-handoff-correction.md','freeze.json']:
 p=correction/name;dest=OUT/'AR-additive-correction'/name
 dest.parent.mkdir(parents=True,exist_ok=True);assert not dest.exists();shutil.copyfile(p,dest)
 assert p.read_bytes()==dest.read_bytes()
assert id(correction/'freeze.json')['sha256']=='93cb2fc425a557d8eb8d1f624004e765aaaac1e131f56f216872810f40704766'
put('source-identities.json',dict(reader='transport_review',fresh_math_LF=fresh,retained_math_LF=retained,total_math_scope_LF=fresh+retained,source_count=14,sources=rows,AR_additive_correction=dict(path=str(correction/'reading-and-handoff-correction.md'),**id(correction/'reading-and-handoff-correction.md')),roles=dict(reader_ancestor_author=['LM','AR','GM','BI','MI','OQ','FF'],reader_IT_reviewer=True,new_ancestor_votes=0),new_primary_retrievals=0))
put('verification.json',dict(all_14_original_freeze_members_matched=True,all_originals_unchanged=True,AR_correction_preserved=True,new_candidate_before_this_preparation=False,new_mathematical_programs=0,received_helpers=0,self_written_uv_metadata_successes=1,new_review_votes=0,original_goal='OPEN'))
objects=[dict(path=str(p.relative_to(OUT)),**id(p)) for p in sorted(OUT.rglob('*')) if p.is_file()]
assert len(objects)==20,len(objects)
put('freeze.json',dict(kind='author old-source preparation before new written candidate',author='transport_review',bound_file_count=len(objects),total_file_count=len(objects)+1,new_theorems=0,new_review_votes=0,objects=objects))
print(json.dumps(dict(main=id(OUT/'source-preparation.md'),freeze=id(OUT/'freeze.json'),files=len(objects)+1,fresh=fresh,retained=retained),indent=2))
