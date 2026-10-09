from pathlib import Path
import json,hashlib,shutil,re
B=Path('/workspace/scratch/028fc82c1e64');D=Path(__file__).resolve().parent
assert not (D/'freeze.json').exists()
def ident(b):
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(p,o): p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def verify(root,sha,dest):
 f=root/'freeze.json';assert ident(f.read_bytes())['sha256']==sha
 j=json.loads(f.read_text());obs=j['objects']; expected={e['path'] for e in obs}|{'freeze.json'}
 assert expected=={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
 for e in obs:
  i=ident((root/e['path']).read_bytes())
  for k in i:assert i[k]==e[k],(root,e['path'],k)
 for p in sorted(expected):
  source=root/p; target=D/dest/p;target.parent.mkdir(parents=True,exist_ok=True)
  if not target.exists():shutil.copyfile(source,target)
  assert source.read_bytes()==target.read_bytes()
 return {'original':str(root),'copy':dest,'packet_count':len(expected),'bound_count':len(obs),'freeze':ident(f.read_bytes()),'all_equal':True}
v1=verify(B/'selected-scale-native-capture-frontier','96f40bc0b7c2a162d3fa4802e575c2b62689a5a232ced7aa43a61f27c9d6248a','author-packet')
v2=verify(B/'selected-scale-native-capture-frontier-v2','ee8e539c5fe6d38a682e25f0b55087bc699843f08d269cdc90ea64bcfea7196c','author-v2-packet')
prep=verify(B/'selected-scale-native-capture-review/source-preparation','804e6aaa5213a82c70a62d6bc27f5213ac563b1647b4eaabac25e7b458343354','independent-source-preparation')
old=(D/'author-packet/selected-initial-excess-and-original-late-cost.md').read_bytes()
new=(D/'author-v2-packet/selected-initial-excess-and-original-late-cost.md').read_bytes()
c=json.loads((D/'author-v2-packet/correction.json').read_text()); mapped=old
for change in c['changes']:
 a=change['old_literal'].encode();b=change['new_literal'].encode();assert old.count(a)==1
 assert old.index(a)==change['original_zero_based_byte_offset']
 mapped=mapped.replace(a,b)
assert mapped==new
reverse=new
for change in reversed(c['changes']):
 a=change['old_literal'].encode();b=change['new_literal'].encode();assert reverse.count(b)==1;reverse=reverse.replace(b,a)
assert reverse==old and len(new)-len(old)==11
od=re.findall(rb'\\\[.*?\\\]',old,re.S);nd=re.findall(rb'\\\[.*?\\\]',new,re.S)
assert od==nd and len(od)==17
tags=re.findall(rb'\\tag\{(SNC\d+)\}',new)
assert tags==[f'SNC{i}'.encode() for i in range(1,18)]
dump(D/'evidence-and-version-map.json',{'verdict':'PASS SNC-v2','v1_mandatory_scope_findings':1,'resolved':1,'outstanding':0,'continuous_new_reviews':1,'new_ancestor_votes':0,
 'original_packet_checks':[v1,v2,prep],
 'version_map':{'changes':c['changes'],'forward_exact':True,'reverse_exact':True,'byte_delta':11,'numbered_displays_unchanged':17,'all_other_bytes_unchanged':True},
 'analytic_coverage':{'main_v1_complete_LF':177,'main_v2_complete_LF':177,'numbered_statements':17,'review_requests':10,'unumbered_scope':'all prose including coupling, fixed-rho, fixed-cap, positive-deficit schedules, zero cases and source limits','proof_method':'analytic reconstruction in complete review, no numerical/program test'},
 'correction_origin':'Author proactive postfreeze discovery; reviewer independent confirmation after provisional unsealed reconstruction. Peer334 batch43 not opened or used as a mathematical premise by reviewer.',
 'not_paid':['original narrower FD high-G mark discarded mass','late vanishing','positive native odd capture','arbitrary collapse-family intersection','original non-Gaussian conformal limit']})
dump(D/'execution.json',{'reviewer_self_written_uv_metadata_successes':2,'reviewer_self_written_uv_metadata_failures':0,'mathematical_programs':0,'enumerations':0,'simulations':0,'received_helpers_executed':0,'new_GETs':0,
 'operations':['First self-written uv verified/copied exact author-v1 and independent prep after initial proof read','Second self-written uv verified/copied v2, rechecked all old originals, reconstructed exact literal map and display equality, sealed this review'],
 'reading_navigation':'One broad rg output truncated; not counted as complete reading, adopted exact ranges separately displayed. All candidate v1/v2 main outputs untruncated.',
 'preparation_execution_separate':'Original prep preserves one successful and one failed metadata attempt plus one failed exact-line patch; not added to review uv count.',
 'author_execution_separate':'V2 author packet preserves one failed metadata assertion and one successful retry; not reviewer executions.',
 'mutations':'New continuation-review only; original 42+5+43 objects unchanged; no repo/remote modifications.',
 'review_status':'One complete nonauthor PASS for v2; v1 mandatory scope1 resolved, no unresolved items.'})
files=[{'path':str(p.relative_to(D)),**ident(p.read_bytes())} for p in sorted(D.rglob('*')) if p.is_file() and p.name!='freeze.json']
# Nested historical freezes are themselves bound and must not be omitted.
files=[{'path':str(p.relative_to(D)),**ident(p.read_bytes())} for p in sorted(D.rglob('*')) if p.is_file() and p!=D/'freeze.json']
dump(D/'freeze.json',{'status':'COMPLETE_NONAUTHOR_REVIEW_PASS_SNC_V2','reviewer':'/root/new_unit_intake','v1_mandatory_scope_findings':1,'resolved':1,'outstanding':0,'new_review_votes':1,'new_ancestor_votes':0,'mathematical_programs':0,'received_helpers':0,'bound_count':len(files),'packet_count':len(files)+1,'objects':files})
for e in files:
 i=ident((D/e['path']).read_bytes());assert all(i[k]==e[k] for k in i)
print(json.dumps({'review':ident((D/'review-selected-initial-excess-and-original-late-cost.md').read_bytes()),'freeze':ident((D/'freeze.json').read_bytes()),'files':len(files)+1,'bound':len(files),'verdict':'PASS SNC-v2; historical mandatory1 resolved, outstanding0'},indent=2))
