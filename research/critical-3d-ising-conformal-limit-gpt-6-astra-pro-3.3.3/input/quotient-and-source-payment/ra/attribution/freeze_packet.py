"""Source-byte and author-intake identity operations only."""
from pathlib import Path
import hashlib,json
B=Path('/workspace/scratch/028fc82c1e64/regular-anchor-source-history-postfreeze-b23')
REF='6ac696c7e1ecafc6ddc04e4adf7816524c38bdde'
P='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/'
S=[('source-projected-nonbridge-payment-batch23.md','cfec67389d8d896345837722f4c12851c8750f0d'),
('review-source-projected-nonbridge-payment-batch23.md','5f2be62d4721b267cec08e2abd8eda187b150392'),
('transverse-nonbridge-payment-batch23.md','de29179386c3c5e8e4a95217817c60acc0351d65'),
('review-transverse-nonbridge-payment-batch23.md','c584bafb1c54fc4efee194efa9241aaada8e89fa')]
def blob(x):return hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
def pin(p):
 x=p.read_bytes()
 return {'path':str(p.relative_to(B)),'bytes':len(x),'LF':x.count(b'\n'),'CR':x.count(b'\r'),'sha256':hashlib.sha256(x).hexdigest(),'git_blob':blob(x)}
src=[]
for n,s in S:
 p=B/'sources'/n;x=p.read_bytes()
 if blob(x)!=s and x.endswith(b'\n') and blob(x[:-1])==s:p.write_bytes(x[:-1])
 assert blob(p.read_bytes())==s
 src.append({**pin(p),'repository_path':P+n,'commit':REF,'read_scope':'Complete exact object freshly read; no associated mathematical program or unlisted ancestor newly read/run.','url':'https://github.com/TheorySwampland/ising-model/blob/'+REF+'/'+P+n})
ledger={'unit':'Ising 3.3.3','kind':'bounded postfreeze read-only intake, not an independent review',
 'source_commit':REF,'source_tree':'8841e7d051fda7d07c9b312043997ef425f68368','tree_verification_scope':'Exact mapping supplied by parent root; this agent fetched four fixed-commit path objects and checked blobs, no new full recursive tree audit.',
 'source_count':4,'sources':src,'attribution_adoption':'RA9/9a both paid source classes are already peer334 P15-19 and component-local paragraph at end of section 6; broader P7/source-odds and T17/T19 sectors are adopted. RA original bytes stay unchanged.',
 'reviews':'Both complete reviews are by audit_response, on two manuscripts by audit_scale. This intake adds no independent mathematical vote.',
 'candidate_boundary':'Absolute general-current minor domination and source-correlation-weighted payment are not found in these four read objects; no repo-wide absence or priority claim and no new theorem adopted here.',
 'verification':'No mathematical program, scan, old checker or primary-paper audit. Only exact byte/hash operations.',
 'frozen_parent_main_sha256':'5f129f9bf369b2d04dcea832f41421986526c14b2a512ecd53902b1e859a3114',
 'frozen_parent_freeze_sha256':'0061ede68f256c7511ee8724a8294a0b207502718f022b0a19fac8ddc152e85c'}
(B/'sources-and-scope.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
objects=[B/'intake.md',B/'sources-and-scope.json',B/'freeze_packet.py']+[B/'sources'/n for n,_ in S]
(B/'freeze.json').write_text(json.dumps({'label':'RA postfreeze peer334 batch23 intake v1','object_count':len(objects),'objects':[pin(p) for p in objects]},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'intake':pin(B/'intake.md'),'ledger':pin(B/'sources-and-scope.json'),'freeze':pin(B/'freeze.json'),'bound_objects':len(objects),'total_files':len(objects)+1},indent=2))
