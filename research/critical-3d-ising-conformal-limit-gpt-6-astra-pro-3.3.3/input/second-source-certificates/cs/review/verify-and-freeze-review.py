from pathlib import Path
import json,hashlib,shutil,sys
B=Path('/workspace/scratch/028fc82c1e64');O=Path(__file__).resolve().parent
def ident(p):
 b=p.read_bytes();return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def check(p,expected):
 assert ident(p/'freeze.json')['sha256']==expected
 d=json.loads((p/'freeze.json').read_text());es=d['objects']
 for e in es:
  got=ident(p/e['path'])
  for old,new in [('bytes','bytes'),('sha256','sha256'),('LF','LF'),('lf','LF'),('CR','CR'),('cr','CR'),('blob','git_blob'),('git_blob','git_blob')]:
   if old in e:assert got[new]==e[old],(p,e['path'],old)
 actual={str(q.relative_to(p)) for q in p.rglob('*') if q.is_file()}
 assert actual=={e['path'] for e in es}|{'freeze.json'}
 return {'path':str(p),'files':len(actual),'bound':len(es),'freeze':ident(p/'freeze.json'),'unchanged':True}
assert not (O/'freeze.json').exists()
A=B/'second-source-certificate-followup';P=B/'second-source-certificate-review/source-preparation'
checks=[check(A,'8e899aaf62e7d152df85768a867e6f50d2a70ac7930ad0bf32c26e53cc8a29ca'),check(P,'9cd7f4fefd534a3d3c7a49e262df5cf63556b688d278d457eaf268d71dafbbb6')]
matches=[]
for a,p in [('SC','SC'),('SC-review','SC-review'),('RM','RM-v2'),('RM-review','RM-review'),('retained-source-root-occupation-batch35','RSO'),('review-retained-source-root-occupation-batch35','RSO-review')]:
 pa=A/'source-preparation/sources'/f'{a}.md';pp=P/'sources'/f'{p}.md';assert pa.read_bytes()==pp.read_bytes();matches.append({'author_source':str(pa),'independent_source':str(pp),'identity':ident(pa),'exact':True})
if sys.argv[1]=='prepare':
 for src,sub in [(A,'author-packet'),(P,'independent-source-preparation')]:
  for path in src.rglob('*'):
   if path.is_file():
    dst=O/sub/path.relative_to(src);dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,dst);assert path.read_bytes()==dst.read_bytes()
 save(O/'identity-verification.json',{'packets':checks,'original_files':38,'source_matches':matches,'metadata_not_math':True,'author_and_independent_preparation_archived_exact':True})
 print(json.dumps({'phase':'prepare','original_files_verified':38,'duplicate_source_matches':6,'archive_files':38,'math_programs':0,'received_helpers':0,'self_metadata_invocations_so_far':1}))
elif sys.argv[1]=='freeze':
 for src,sub in [(A,'author-packet'),(P,'independent-source-preparation')]:
  for path in src.rglob('*'):
   if path.is_file():assert path.read_bytes()==(O/sub/path.relative_to(src)).read_bytes()
 required=['review-original-second-source-certificates-and-logarithmic-tails.md','analytic-evidence.md','read-scope.json','roles-and-execution.md','identity-verification.json']
 for name in required:assert (O/name).exists()
 es=[{'path':str(p.relative_to(O)),**ident(p)} for p in sorted(O.rglob('*')) if p.is_file()]
 save(O/'freeze.json',{'unit':'Ising 3.3.3','candidate':'CS-v1','reviewer':'/root/new_unit_intake','verdict':'PASS','mandatory_corrections':0,'new_CS_reviews':1,'new_ancestor_votes':0,'objects':es,'bound_count':len(es),'total_files':len(es)+1,'math_programs':0,'received_helpers':0,'review_metadata_invocations':2})
 print(json.dumps({'phase':'FROZEN','files':len(es)+1,'bound':len(es),'review':ident(O/required[0]),'freeze':ident(O/'freeze.json'),'original_files_reverified':38,'source_matches':6,'math_programs':0,'received_helpers':0,'review_metadata_invocations':2},indent=2))
else:raise ValueError('mode')
