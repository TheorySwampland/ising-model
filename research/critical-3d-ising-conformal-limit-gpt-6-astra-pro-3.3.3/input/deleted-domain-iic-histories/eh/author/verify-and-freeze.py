from pathlib import Path
import hashlib,json,datetime,shutil
B=Path('/workspace/scratch/028fc82c1e64')
P=B/'iic-exterior-history-followup'
def ident(p):
 b=p.read_bytes()
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
prep=P/'source-preparation'
assert ident(prep/'freeze.json')['sha256']=='baa987b40ee230ff82ff0c714e3db6e11772e1944f778ce50b7301ad28f18718'
for r in json.loads((prep/'freeze.json').read_text())['objects']:
 for k,v in ident(prep/r['path']).items(): assert r[k]==v,(r['path'],k)
rows=[]
for name,root,rel,reading in [
 ('DV',B/'deleted-domain-vacuum-followup','boundary-pinning-and-deleted-domain-vacuum-finiteness.md','retained author text, full'),
 ('DV-review',B/'deleted-domain-vacuum-continuation-review','review-boundary-pinning-and-deleted-domain-vacuum-finiteness.md','fresh complete after prep freeze and actual PASS')
]:
 m=json.loads((root/'freeze.json').read_text());r=next(x for x in m['objects'] if x['path']==rel);q=root/rel
 for k,v in ident(q).items(): assert r[k]==v,(q,k)
 d=P/'sources'/f'{name}.md';d.parent.mkdir(parents=True,exist_ok=True);assert not d.exists();shutil.copyfile(q,d)
 rows.append({'name':name,'path':str(d.relative_to(P)),'original_path':str(q),'reading':reading,**ident(q)})
 f=P/'bindings'/f'{name}-freeze.json';f.parent.mkdir(parents=True,exist_ok=True);assert not f.exists();shutil.copyfile(root/'freeze.json',f)
(P/'late-source-identities.json').write_text(json.dumps({'late_sources':rows,'DV_at_prep_freeze':'pending','DV_at_author_freeze':'complete independent PASS, zero mandatory corrections','distinct_source_LF':964,'fresh_LF':541,'retained_LF':423,'new_ancestor_votes':0},indent=2)+'\n')
main=P/'actual-iic-interior-conditioning-and-component-histories.md'
assert ident(main)['CR']==0
assert ident(P/'source-preparation-wording-correction.json')['sha256']=='231babbb3208ec53d678135180508414cd20c1c2ecd12a68447b1280c9f0ff97'
objs=[{'path':str(q.relative_to(P)),**ident(q)} for q in sorted(P.rglob('*')) if q.is_file() and q!=P/'freeze.json']
freeze={'unit':'Ising 3.3.3','version':'EH-v1','author':'foundation_audit','status':'awaiting complete independent review','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'bound_count':len(objs),'total_files':len(objs)+1,'math_programs':0,'received_helpers':0,'self_written_uv_metadata_runs':2,'objects':objs}
(P/'freeze.json').write_text(json.dumps(freeze,indent=2)+'\n')
print(json.dumps({'main':ident(main),'freeze':ident(P/'freeze.json'),'total_files':len(objs)+1,'bound_count':len(objs)},indent=2))
