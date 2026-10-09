from pathlib import Path
import hashlib,json,re,shutil,sys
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
 actual={str(q.relative_to(p)) for q in p.rglob('*') if q.is_file()};assert actual=={e['path'] for e in es}|{'freeze.json'}
 return {'origin':str(p),'files_verified':len(actual),'bound':len(es),'freeze':ident(p/'freeze.json'),'unchanged':True}
assert not (O/'freeze.json').exists()
A=B/'deleted-domain-vacuum-followup';P=B/'arbitrary-domain-current-finiteness-review/source-preparation'
checks=[check(A,'387b01dc6e82e7de65869d13a705d53aa91b24bf090f49530f11d550364d8593'),check(P,'88c16ca4bd389f394244e154aaa8772c26c1babf0119cbdcfc675537875cbe85')]
matches=[]
for name in ['UC','UC-review','FE','FE-review','ID','ID-review','AR','AR-review']:
 a=A/'source-preparation/sources'/f'{name}.md';p=P/'sources'/f'{name}.md';assert a.read_bytes()==p.read_bytes();matches.append({'id':name,'author_origin':str(a),'preparation_origin':str(p),'identity':ident(a),'exact':True})
if sys.argv[1]=='prepare':
 for src,sub in [(A,'author-packet'),(P,'independent-source-preparation')]:
  for q in src.rglob('*'):
   if q.is_file():
    dst=O/sub/q.relative_to(src);dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(q,dst);assert q.read_bytes()==dst.read_bytes()
 save(O/'identity-verification.json',{'packets':checks,'source_matches':matches,'original_files_verified':43,'external_fulltext_copied':False,'metadata_is_math_test':False})
 cache=B/'deleted-domain-vacuum-review-primary-cache';byid={'Klausen-v2':{},'HJK-v2':{},'HK-v1':{}};receipts=[]
 for p in sorted(cache.glob('*.json')):
  d=json.loads(p.read_text());receipts.append({'basename':p.name,**ident(p),'kind':'actual rendered web JSON; not original PDF/HTML binary'})
  for item in d.get('content',[]):
   if item.get('type')!='text':continue
   t=item['text'];sid=None
   for line in t.splitlines():
    if not line.startswith('L'):
     if 'https://arxiv.org/pdf/2006.15897' in line:sid='Klausen-v2'
     elif 'https://arxiv.org/html/2506.10765v2' in line:sid='HJK-v2'
     elif 'https://arxiv.org/html/2607.07616v1' in line:sid='HK-v1'
    m=re.match(r'^L(\d+)(?:@P[^:]+)?:\s?(.*)$',line)
    if m and sid is not None:
     n=int(m.group(1));val=m.group(2)
     if n in byid[sid]:assert byid[sid][n]==val
     byid[sid][n]=val
 scopes=[]
 for sid,url,lo,hi in [('Klausen-v2','https://arxiv.org/pdf/2006.15897',0,110),('HJK-v2','https://arxiv.org/html/2506.10765v2',166,209),('HK-v1','https://arxiv.org/html/2607.07616v1',32,61)]:
  text='\n'.join(f'L{n}: {byid[sid][n]}' for n in range(lo,hi+1))+'\n'
  scopes.append({'id':sid,'url':url,'ranges':[[lo,hi]],'selected_renderer_lines':hi-lo+1,'selected_renderer_utf8_sha256':hashlib.sha256(text.encode()).hexdigest(),'full_paper_read':False,'PDF_visual_inspection':False,'original_binary_obtained':False})
 save(O/'primary-scope-and-hashes.json',{'sources':scopes,'selected_renderer_lines':185,'web_calls':2,'open_commands':5,'purpose':'independent bounded verification of attribution/scope only, not premises for the new finite proof','hash_definition':'UTF8 actual selected lines normalized L<number>: <text>, LF joined with final LF','receipts':receipts,'external_cache_excluded':str(cache),'external_fulltext_in_packet':False,'Klausen_version_note':'Unversioned PDF return explicitly prints arXiv:2006.15897v2 at renderer61; header June7 2021, footer4June2021.'})
 print(json.dumps({'phase':'prepare','original_files_verified':43,'source_matches':8,'primary_selected_lines':185,'math_programs':0,'received_helpers':0,'metadata_invocations_so_far':2,'metadata_successes_so_far':1,'metadata_failures':1}))
elif sys.argv[1]=='freeze':
 for src,sub in [(A,'author-packet'),(P,'independent-source-preparation')]:
  for q in src.rglob('*'):
   if q.is_file():assert q.read_bytes()==(O/sub/q.relative_to(src)).read_bytes()
 for name in ['review-boundary-pinning-and-deleted-domain-vacuum-finiteness.md','analytic-evidence.md','read-scope.json','roles-and-execution.md','identity-verification.json','primary-scope-and-hashes.json']:assert (O/name).exists()
 es=[{'path':str(p.relative_to(O)),**ident(p)} for p in sorted(O.rglob('*')) if p.is_file()]
 save(O/'freeze.json',{'unit':'Ising 3.3.3','candidate':'DV-v1','reviewer':'/root/new_unit_intake','verdict':'PASS','mandatory_corrections':0,'new_DV_votes':1,'new_ancestor_votes':0,'objects':es,'bound_count':len(es),'total_files':len(es)+1,'math_programs':0,'received_helpers':0,'review_metadata_invocations':3,'metadata_successes':2,'metadata_failures':1})
 print(json.dumps({'phase':'FROZEN','files':len(es)+1,'bound':len(es),'review':ident(O/'review-boundary-pinning-and-deleted-domain-vacuum-finiteness.md'),'freeze':ident(O/'freeze.json'),'original_files_reverified':43,'source_matches':8,'math_programs':0,'received_helpers':0,'review_metadata_invocations':3,'metadata_successes':2,'metadata_failures':1},indent=2))
else:raise ValueError('mode')
