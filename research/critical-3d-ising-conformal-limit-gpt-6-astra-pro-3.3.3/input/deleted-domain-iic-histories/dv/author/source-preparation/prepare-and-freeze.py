from pathlib import Path
import hashlib,json,shutil,datetime
B=Path('/workspace/scratch/028fc82c1e64')
P=B/'deleted-domain-vacuum-followup/source-preparation'
def ident(p):
 b=p.read_bytes()
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def bind(root,relative):
 m=json.loads((root/'freeze.json').read_text())
 r=next(x for x in m['objects'] if x['path']==relative)
 q=root/relative
 for k,v in ident(q).items(): assert r[k]==v,(q,k,r[k],v)
 return q
U=B/'random-infinite-deletion-followup'
R=B/'random-infinite-deletion-continuation-review'
rows=[]
for label,base,rel,reading in [
 ('UC',U,'uniform-critical-spin-kernels-and-random-infinite-deletion.md','fresh complete'),
 ('UC-review',R,'review-uniform-critical-spin-kernels-and-random-infinite-deletion.md','fresh complete'),
 *[(name,U/'source-preparation',f'sources/{name}.md','retained complete' if name.startswith('AR') else 'fresh complete') for name in ['FE','FE-review','ID','ID-review','AR','AR-review']]
]:
 q=bind(base,rel); dest=P/'sources'/f'{label}.md';dest.parent.mkdir(parents=True,exist_ok=True);assert not dest.exists();shutil.copyfile(q,dest)
 rows.append({'label':label,'original_path':str(q),'path':str(dest.relative_to(P)),'reading':reading,'range':f'1-{ident(q)["LF"]}',**ident(q)})
for label,q in [('UC-author',U/'freeze.json'),('UC-review',R/'freeze.json'),('UC-preparation',U/'source-preparation/freeze.json')]:
 dest=P/'bindings'/f'{label}-freeze.json';dest.parent.mkdir(parents=True,exist_ok=True);assert not dest.exists();shutil.copyfile(q,dest)
(P/'source-identities.json').write_text(json.dumps({'sources':rows,'fresh_complete_LF':sum(x['LF'] for x in rows if x['reading']=='fresh complete'),'retained_complete_LF':sum(x['LF'] for x in rows if x['reading']=='retained complete'),'new_ancestor_votes':0},indent=2)+'\n')
objects=[{'path':str(q.relative_to(P)),**ident(q)} for q in sorted(P.rglob('*')) if q.is_file() and q.name!='freeze.json']
freeze={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'unit':'Ising 3.3.3','purpose':'independent pre-candidate old-source preparation','bound_count':len(objects),'total_files':len(objects)+1,'math_programs':0,'received_helpers':0,'self_written_uv_metadata_runs':1,'objects':objects}
(P/'freeze.json').write_text(json.dumps(freeze,indent=2)+'\n')
print(json.dumps({'main':ident(P/'source-preparation.md'),'freeze':ident(P/'freeze.json'),'total_files':len(objects)+1,'fresh_LF':sum(x['LF'] for x in rows if x['reading']=='fresh complete'),'retained_LF':sum(x['LF'] for x in rows if x['reading']=='retained complete')},indent=2))
