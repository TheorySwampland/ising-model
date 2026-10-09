from pathlib import Path
import hashlib,json,shutil
B=Path('/workspace/scratch/028fc82c1e64');O=Path(__file__).resolve().parent
def ident(p):
 b=p.read_bytes();return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def save(p,v):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def copy(src,dest):
 dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest);assert ident(src)==ident(dest)
def entries(p):
 d=json.loads(p.read_text());return d.get('objects',d.get('files'))
def check(p):
 es=entries(p/'freeze.json');assert isinstance(es,list)
 for e in es:
  got=ident(p/e['path'])
  for k in ['bytes','sha256']:assert got[k]==e[k],(p,e['path'],k)
  for old,new in [('LF','LF'),('lf','LF'),('CR','CR'),('cr','CR'),('blob','git_blob'),('git_blob','git_blob')]:
   if old in e:assert got[new]==e[old],(p,e['path'],old)
 actual={str(q.relative_to(p)) for q in p.rglob('*') if q.is_file()}
 assert actual=={e['path'] for e in es}|{'freeze.json'}
 return {'origin':str(p),'files_verified':len(actual),'freeze_identity':ident(p/'freeze.json'),'unchanged':True}
assert not (O/'freeze.json').exists()
packets=[('SC-intake','current-peer-frontier-intake'),('RM-v2','proper-q-root-moment-followup-v2'),('RM-review','proper-q-root-moment-continuation-review'),('CP','history-compensator-partition-followup'),('CP-review','history-compensator-partition-review')]
verified=[]
for tag,path in packets:
 p=B/path;verified.append({'id':tag,**check(p)});copy(p/'freeze.json',O/'bindings'/f'{tag}-freeze.json')
copy(B/'current-peer-frontier-intake/identities-and-reading.json',O/'bindings/SC-intake-identities.json')
for name in ['correction.json','v1-to-v2.diff']:
 copy(B/'proper-q-root-moment-followup-v2'/name,O/'bindings'/('RM-v2-'+name))
def unwrap(p):
 d=json.loads(p.read_text())
 if 'structuredContent' in d and isinstance(d['structuredContent'].get('content'),str):return json.loads(d['structuredContent']['content'])
 for item in d.get('content',[]):
  if item.get('type')=='text':
   try:
    z=json.loads(item['text'])
    if isinstance(z,dict) and ('tree' in z or 'sha' in z):return z
   except json.JSONDecodeError:pass
 return d
acq=B/'current-peer-frontier-intake/acquisition'
c=unwrap(acq/'commit.json');top=unwrap(acq/'top-tree.json');research=unwrap(acq/'research-tree.json');unit=unwrap(acq/'unit334-tree.json')
ref='5ac53aebf3c90b6ba6973d3c3f2c3cb29d985ec9';true='5695524874fe0dde3f45848885fa5d0545cd067e'
assert c['sha']==ref and c.get('commit',c)['tree']['sha']==true and top['sha']==true
re=next(x for x in top['tree'] if x['path']=='research');assert re['sha']==research['sha']
ue=next(x for x in research['tree'] if x['path']=='critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4');assert ue['sha']==unit['sha']=='406b1a26b52c916e88cb07ff15fcea1c9664886d'
assert not unit.get('truncated')
specs=[('SC','current-peer-frontier-intake/sources/second-source-connection-transfer-batch36.md',[[1,229]],'work/second-source-connection-transfer-batch36.md'),('SC-review','current-peer-frontier-intake/sources/review-second-source-connection-transfer-batch36.md',[[1,116]],'work/review-second-source-connection-transfer-batch36.md'),('RSO','second-source-certificate-followup/source-preparation/sources/retained-source-root-occupation-batch35.md',[[1,211]],'work/retained-source-root-occupation-batch35.md'),('RSO-review','second-source-certificate-followup/source-preparation/sources/review-retained-source-root-occupation-batch35.md',[[1,120]],'work/review-retained-source-root-occupation-batch35.md'),('RM-v2','proper-q-root-moment-followup-v2/proper-q-root-mass-second-moment.md',[[1,267]],None),('RM-review','proper-q-root-moment-continuation-review/review-proper-q-root-mass-second-moment.md',[[1,126]],None),('CP','history-compensator-partition-followup/target-core-partition-and-reciprocal-history.md',[[1,145]],None),('CP-review','history-compensator-partition-review/review-target-core-partition-and-reciprocal-history.md',[[35,110]],None)]
records=[];selected=[]
for tag,path,fresh,remote in specs:
 src=B/path;idn=ident(src);copy(src,O/'sources'/f'{tag}.md')
 if remote:
  e=next(x for x in unit['tree'] if x['path']==remote);assert e['sha']==idn['git_blob'] and e['size']==idn['bytes'] and e['type']=='blob';selected.append(e)
 f={i for lo,hi in fresh for i in range(lo,hi+1)};rest=[]
 for i in range(1,idn['LF']+1):
  if i in f:continue
  if rest and rest[-1][1]==i-1:rest[-1][1]=i
  else:rest.append([i,i])
 records.append({'id':tag,'path':f'sources/{tag}.md','origin':str(src),'identity':idn,'fresh_ranges':fresh,'fresh_LF':len(f),'disjoint_retained_ranges':rest,'disjoint_retained_LF':idn['LF']-len(f),'remote_ref':ref if remote else None,'remote_path':('research/'+ue['path']+'/'+remote) if remote else None,'new_GET':False})
assert sum(r['identity']['LF'] for r in records)==1522
assert sum(r['fresh_LF'] for r in records)==1290
save(O/'source-identities.json',{'sources':records,'original_packets_verified':verified,'metadata_only':True})
save(O/'selected-remote-binding.json',{'commit':ref,'true_tree':true,'research_entry':re,'unit334_entry':ue,'unit334_tree':unit['sha'],'unit334_response_truncated':False,'selected_paths':selected,'actual_full_repository_recursive_tree_claim':False,'new_GETs':0,'receipt_identities':[{ 'path':str(acq/name),**ident(acq/name)} for name in ['commit.json','top-tree.json','research-tree.json','unit334-tree.json']]})
save(O/'read-scope.json',{'stage':'independent old-source preparation before candidate handoff','sources':[{'id':r['id'],'fresh_ranges':r['fresh_ranges'],'fresh_LF':r['fresh_LF'],'disjoint_retained_ranges':r['disjoint_retained_ranges'],'disjoint_retained_LF':r['disjoint_retained_LF']} for r in records],'fresh_full_LF':1069,'fresh_selected_LF':221,'disjoint_retained_LF':232,'total_LF':1522,'RM_main_truncated_display_repaired_by':[[225,267]],'raw_tree_preview_truncated':True,'binding_used':'actual JSON parsed selected chain/paths, not truncated preview','candidate_access':False,'new_proof_contribution':False,'new_votes':0,'math_programs':0,'received_helpers':0,'uv_metadata_invocations':1,'fresh_remote_GETs':0,'new_external_primary_reads':0,'old_roles':'RM/CP author; other old reviews/intakes not new ancestor votes'})
bound=[{'path':str(p.relative_to(O)),**ident(p)} for p in sorted(O.rglob('*')) if p.is_file()]
save(O/'freeze.json',{'unit':'Ising 3.3.3','status':'old-source preparation frozen before successor candidate access','objects':bound,'bound_count':len(bound),'total_files':len(bound)+1,'math_programs':0,'received_helpers':0,'uv_metadata_invocations':1})
print(json.dumps({'status':'FROZEN','files':len(bound)+1,'bound':len(bound),'main':ident(O/'source-preparation.md'),'freeze':ident(O/'freeze.json'),'source_LF':1522,'fresh_LF':1290,'retained_LF':232,'old_files_verified':sum(v['files_verified'] for v in verified),'math_programs':0,'received_helpers':0,'uv_metadata_invocations':1},indent=2))
