from pathlib import Path
import hashlib,json
D=Path('/workspace/scratch/028fc82c1e64/native-prediction-frontier-followup')
def ident(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
verified=[]
for dirname,pin in [('source-preparation','2412afdcac004f35df3705b125cc1c8210b7ca1b44556641c7ee785fc5997ecc'),('source-supplement','a20001c37748af954c640e3610e86f72ef73d70c2c6152127ca05a4f8aef685c')]:
 sub=D/dirname;assert ident(sub/'freeze.json')['sha256']==pin
 fr=json.loads((sub/'freeze.json').read_text());expected={o['path'] for o in fr['objects']}|{'freeze.json'}
 assert {str(p.relative_to(sub)) for p in sub.rglob('*') if p.is_file()}==expected
 for o in fr['objects']:
  i=ident(sub/o['path'])
  for key in i:assert i[key]==o[key],(dirname,o['path'],key)
 verified.append(dict(directory=dirname,files=len(expected),freeze=ident(sub/'freeze.json')))
for o in json.loads((D/'source-preparation/identities.json').read_text())['sources']:
 if 'source_path' in o:
  p=Path(o['source_path']);assert ident(p)['sha256']==o['sha256'];assert p.read_bytes()==(D/'source-preparation'/o['copy_path']).read_bytes()
main=D/'terminal-full-pool-contact-and-prediction.md';s=main.read_text();assert s.count('\\[')==14 and s.count('\\]')==14
assert all(f'\\tag{{NPF{k}}}' in s for k in range(1,15));assert ',qquad' not in s and ')quad' not in s
receipt=dict(status='identity checks passed; not a mathematical program',old_preparations=verified,main=ident(main),execution=dict(mathematical_programs=0,received_helpers=0,metadata_uv_success_this_final_step=1,metadata_uv_failure_this_final_step=0,metadata_uv_success_total_including_preparations=3,immutable_GET_success=2,immutable_GET_failure=0,new_primary_reads=0),source_scope=dict(fresh_full_LF=1835,old_math_bodies=9,new_review_votes=0),author_readback='entire final main read; two spacing-backslash typos repaired before first author freeze')
(D/'author-identity-check.json').write_text(json.dumps(receipt,indent=2)+'\n')
objects=[dict(path=str(p.relative_to(D)),**ident(p)) for p in sorted(D.rglob('*')) if p.is_file() and p!=D/'freeze.json']
(D/'freeze.json').write_text(json.dumps(dict(label='NPF-v1',status='author-frozen candidate; complete nonauthor review pending',bound_count=len(objects),objects=objects),indent=2)+'\n')
print(json.dumps(dict(files=len(objects)+1,bound=len(objects),main=ident(main),freeze=ident(D/'freeze.json')),indent=2))
