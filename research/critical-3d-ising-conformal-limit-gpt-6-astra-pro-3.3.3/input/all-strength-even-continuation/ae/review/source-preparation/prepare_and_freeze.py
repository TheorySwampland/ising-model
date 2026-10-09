from pathlib import Path
import hashlib,json,shutil
B=Path('/workspace/scratch/028fc82c1e64')
H=Path(__file__).resolve().parent
assert not (H/'freeze.json').exists(), 'Frozen preparation is immutable'
def ident(p):
 b=p.read_bytes()
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(rel,d):
 (H/rel).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
(H/'sources').mkdir(exist_ok=True);(H/'bindings').mkdir(exist_ok=True)
sources={
 'AH.md':('posterior-hessian-continuation/all-strength-raw-hessian-via-innovations.md',257),
 'AH-review.md':('posterior-hessian-continuation-review/review-all-strength-raw-hessian-via-innovations.md',189),
 'UT.md':('all-strength-even-followup/sources/UT.md',296),
 'UT-review.md':('all-strength-even-followup/sources/UT-review.md',356),
 'PAT.md':('posterior-hessian-review/source-preparation/sources/PAT.md',262),
 'PAT-review.md':('posterior-hessian-review/source-preparation/sources/PAT-review.md',289),
 'RG.md':('raw-gaussian-positive-time-interface/raw-gaussian-to-allocation-interface.md',232),
 'RG-review.md':('raw-gaussian-positive-time-interface-review/review-raw-gaussian-to-allocation-interface.md',163),
 'PAI.md':('raw-gaussian-positive-time-interface/interface-sources/PAI.md',206)}
rows=[]
for name,(rel,n) in sources.items():
 p=B/rel;d=ident(p);assert d['LF']==n and d['CR']==0,(name,d)
 shutil.copyfile(p,H/'sources'/name)
 rows.append({'path':'sources/'+name,**d,'copied_from':str(p),'semantic_scope':f'fresh complete LF1-{n}'})
bind={
 'AH-author-freeze.json':'posterior-hessian-continuation/freeze.json',
 'AH-review-freeze.json':'posterior-hessian-continuation-review/freeze.json',
 'RG-author-freeze.json':'raw-gaussian-positive-time-interface/freeze.json',
 'RG-review-freeze.json':'raw-gaussian-positive-time-interface-review/freeze.json',
 'UT-acquisition.json':'all-strength-even-followup/ut-acquisition.json',
 'PAT-intake-identity-and-binding.json':'posterior-hessian-review/source-preparation/bindings/PAT-intake-identity-and-binding.json',
 'PAT-raw-main.md':'posterior-hessian-review/source-preparation/bindings/PAT-raw-main.md',
 'PAT-raw-review.md':'posterior-hessian-review/source-preparation/bindings/PAT-raw-review.md'}
checks=[]
for name,rel in bind.items():
 p=B/rel;shutil.copyfile(p,H/'bindings'/name)
 if name.endswith('freeze.json'):
  f=json.loads(p.read_text())
  for o in f['objects']:
   d=ident(p.parent/o['path'])
   for k in ['bytes','LF','CR','sha256','git_blob']:
    if k in o:assert d[k]==o[k],(rel,o['path'],k)
  checks.append({'path':'bindings/'+name,'original_path':str(p),**ident(p),'bound_objects_verified':len(f['objects'])})
a=json.loads((H/'bindings/UT-acquisition.json').read_text())
utbind=[]
for row in a:
 name=Path(row['path']).name;p=H/'sources'/name
 assert p.read_text()==row['api_content_utf8']
 assert ident(p)['git_blob']==row['git_blob']
 utbind.append({k:v for k,v in row.items() if k!='api_content_utf8'})
maps=json.loads((H/'bindings/PAT-intake-identity-and-binding.json').read_text())['canonical_inverse_maps']
mapchecks=[]
for name,raw,record in zip(['PAT.md','PAT-review.md'],['PAT-raw-main.md','PAT-raw-review.md'],maps):
 p=H/'sources'/name;r=H/'bindings'/raw;lines=p.read_bytes().splitlines(keepends=True)
 assert b''.join(lines[:2]+lines[4:])==r.read_bytes()
 for k in ['bytes','LF','CR','sha256','git_blob']:
  assert ident(p)[k]==record['canonical'][k] and ident(r)[k]==record['original'][k]
 mapchecks.append({'canonical':'sources/'+name,'raw':'bindings/'+raw,'removed_literal_LF':[3,4],'whole_byte_inverse_exact':True})
dump('source-identities-and-reading.json',{'unit':'Ising 3.3.3','preparer':'/root/new_unit_intake',
 'candidate_read':False,'new_candidate_proof_contributions':0,'source_objects':rows,
 'fresh_complete_source_LF':sum(n for _,n in sources.values()),
 'mathematical_program_runs':0,'received_helper_executions':0,'new_review_votes':0,
 'UT_fixed_acquisition_metadata':utbind,'PAT_canonical_raw_maps':mapchecks,
 'ancestor_freeze_checks':checks,
 'scope':'Source preparation only. Full author/reviewer freezes checked bytewise, not all deeper contents semantically read. No new remote GET or complete tree fetch.',
 'roles':'Received root topic/risk notice and author existing-source locators only; candidate body/ledger/request unopened. Prior GP/MQ/PTA/PB/BQ/CP/HC authorship and NCS/UG reviews disclosed in preparation note.'})
objects=[{'path':str(p.relative_to(H)),**ident(p)} for p in sorted(H.rglob('*')) if p.is_file()]
dump('freeze.json',{'unit':'Ising 3.3.3','label':'Independent all-strength even source preparation',
 'preparer':'/root/new_unit_intake','date_UTC':'2026-10-09','candidate_read':False,
 'candidate_review_verdict':None,'fresh_complete_source_LF':2250,
 'mathematical_program_runs':0,'received_helpers_executed':0,'new_review_votes':0,
 'bound_count':len(objects),'packet_count_including_freeze':len(objects)+1,'objects':objects})
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'freeze':ident(H/'freeze.json'),'note':ident(H/'source-preparation.md'),
 'full_source_LF':2250,'ancestor_freeze_checks':[(x['path'],x['bound_objects_verified']) for x in checks]},indent=2))
