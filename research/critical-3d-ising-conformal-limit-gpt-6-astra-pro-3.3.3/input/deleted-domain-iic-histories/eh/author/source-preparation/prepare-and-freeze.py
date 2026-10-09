from pathlib import Path
import hashlib,json,datetime,shutil
B=Path('/workspace/scratch/028fc82c1e64')
P=B/'iic-exterior-history-followup/source-preparation'
def ident(p):
 b=p.read_bytes()
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def checked(root,rel):
 row=next(o for o in json.loads((root/'freeze.json').read_text())['objects'] if o['path']==rel)
 q=root/rel
 for k,v in ident(q).items(): assert row[k]==v,(q,k)
 return q
U=B/'infinite-deletion-current-followup'
R=B/'infinite-deletion-current-continuation-review'
rows=[]
items=[
 ('CK',U,'critical-current-kernels-and-iic-exterior-disintegration.md',[[1,215]],[]),
 ('CK-review',R,'review-critical-current-kernels-and-iic-exterior-disintegration.md',[[1,97]],[]),
 ('ID',U/'source-preparation','sources/ID.md',[[60,138]],[[1,59],[139,260]]),
 ('ID-review',U/'source-preparation','sources/ID-review.md',[[45,103]],[[1,44],[104,146]])
]
for name,root,rel,fresh,retained in items:
 q=checked(root,rel);d=P/'sources'/f'{name}.md';d.parent.mkdir(parents=True,exist_ok=True);assert not d.exists();shutil.copyfile(q,d)
 rows.append({'name':name,'original_path':str(q),'path':str(d.relative_to(P)),'fresh_ranges_LF':fresh,'retained_ranges_LF':retained,**ident(q)})
for name,q in [('CK-author',U/'freeze.json'),('CK-review',R/'freeze.json'),('CK-source-preparation',U/'source-preparation/freeze.json')]:
 d=P/'bindings'/f'{name}-freeze.json';d.parent.mkdir(parents=True,exist_ok=True);assert not d.exists();shutil.copyfile(q,d)
receipt=B/'infinite-deletion-current-publication-receipt.json';r=json.loads(receipt.read_text())
assert r['commit']=='23870bb06df5a8b0f1dee4d171a0a6facbd7ba62'
assert r['new_true_tree']=='8e123f7006b824f08993533b1b237b17d5c98d7a'
projection={'source_path':str(receipt),'source_identity':ident(receipt),'reading':'bounded existing receipt semantic projection, no new remote acquisition','status':r['status'],'commit':r['commit'],'parent':r['parent'],'new_true_tree':r['new_true_tree']}
(P/'bindings/CK-publication-projection.json').write_text(json.dumps(projection,indent=2)+'\n')
count=lambda key:sum(b-a+1 for row in rows for a,b in row[key])
(P/'source-identities.json').write_text(json.dumps({'sources':rows,'fresh_LF':count('fresh_ranges_LF'),'retained_LF':count('retained_ranges_LF'),'candidate_DV_status':'author frozen, pending complete independent review; not a premise','new_votes':0},indent=2)+'\n')
objects=[{'path':str(q.relative_to(P)),**ident(q)} for q in sorted(P.rglob('*')) if q.is_file() and q.name!='freeze.json']
freeze={'unit':'Ising 3.3.3','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'purpose':'pre-candidate source preparation, actual IIC exterior histories','bound_count':len(objects),'total_files':len(objects)+1,'math_programs':0,'received_helpers':0,'self_written_uv_metadata_runs':1,'objects':objects}
(P/'freeze.json').write_text(json.dumps(freeze,indent=2)+'\n')
print(json.dumps({'main':ident(P/'source-preparation.md'),'freeze':ident(P/'freeze.json'),'total_files':len(objects)+1,'fresh_LF':count('fresh_ranges_LF'),'retained_LF':count('retained_ranges_LF')},indent=2))
