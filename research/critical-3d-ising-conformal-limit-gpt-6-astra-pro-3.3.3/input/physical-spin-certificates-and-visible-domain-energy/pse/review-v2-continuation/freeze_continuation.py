from pathlib import Path
import hashlib,json,shutil
B=Path('/workspace/scratch/028fc82c1e64')
O=B/'physical-spin-experiment-frontier-review-v2-continuation'
A=B/'physical-spin-experiment-frontier-followup-v2'
V1=B/'physical-spin-experiment-frontier-followup'
R1=B/'physical-spin-experiment-frontier-continuation-review'
P=B/'visible-double-spin-geometry-review/source-preparation'
N='visible-domain-energy-and-source-biased-simulation.md'
def ident(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def verify(root,sha,n):
 f=root/'freeze.json'
 assert ident(f)['sha256']==sha
 data=json.loads(f.read_text()); rows=data.get('objects',data.get('files'))
 assert len(rows)==n-1
 for r in rows:
  got=ident(root/r['path'])
  for k in ('bytes','LF','CR','sha256','git_blob'):
   if k in r: assert got[k]==r[k],(str(root),r['path'],k)
 assert len([p for p in root.rglob('*') if p.is_file()])==n
 return {'original':str(root),'files':n,'freeze':ident(f)}
checks=[verify(A,'2ba6d5bb3be61a8c374cc2438242ee85c3be14c4b0999e90dbc15370bdd666d0',6),
 verify(V1,'0b4ed4e6b0c604d057e1dd039150c5526fc25e959bc667a4879b3b46aa8f843a',37),
 verify(R1,'fb4b08a48206a0df74009f10a72f2d43ebeef18530d8db7d09d6455001c8d9a5',61),
 verify(P,'7fdef6dd909b4568d94e70b8b8727995e3c7a5ab55faa6363f7b5c4d6ae86a6e',15)]
mapping=json.loads((A/'correction.json').read_text())
old=(V1/N).read_bytes(); new=(A/N).read_bytes()
before=mapping['old_literal'].encode(); after=mapping['new_literal'].encode()
assert old.count(before)==1 and old.replace(before,after)==new and len(new)-len(old)==60
shutil.copytree(A,O/'author-v2')
(O/'bindings').mkdir()
for i,row in enumerate(checks[1:]): shutil.copyfile(Path(row['original'])/'freeze.json',O/'bindings'/f'{i}-freeze.json')
evidence={'reviewer':'transport_review','verdict':'PASS','remaining_mandatory_corrections':0,
 'adoption_scope_requests_resolved':1,'same_original_review_vote':True,'additional_independent_review_votes':0,
 'main_complete_reread_LF':133,'claims':'PSE1-PSE13 plus all prose/limits',
 'VDG_candidate_seen':False,'checks':checks,'old_main':ident(V1/N),'new_main':ident(A/N),
 'literal_mapping':{'before':mapping['old_literal'],'after':mapping['new_literal'],'occurrences':1,'byte_delta':60},
 'execution':{'self_written_uv_metadata_successes':1,'mathematical_programs':0,'received_helpers':0,'new_GETs':0,'new_primary':0,'repo_remote_mutations':0}}
(O/'evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
assert not (O/'freeze.json').exists()
rows=[{'path':str(p.relative_to(O)),**ident(p)} for p in sorted(O.rglob('*')) if p.is_file()]
(O/'freeze.json').write_text(json.dumps({'reviewer':'transport_review','verdict':'PASS','mandatory_corrections':0,
 'adoption_scope_requests_resolved':1,'same_original_review_vote':True,'additional_review_votes':0,'objects':rows},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(rows)+1,'bound':len(rows),'review':ident(O/'review-pse-v2-scope-continuation.md'),'freeze':ident(O/'freeze.json')},indent=2))
