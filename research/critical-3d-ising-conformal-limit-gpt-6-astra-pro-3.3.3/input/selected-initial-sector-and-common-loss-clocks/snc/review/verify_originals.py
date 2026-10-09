from pathlib import Path
import json,hashlib,shutil
B=Path('/workspace/scratch/028fc82c1e64')
D=Path(__file__).resolve().parent
def ident(b):
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def verify(root,sha,destination):
 f=root/'freeze.json'; assert ident(f.read_bytes())['sha256']==sha
 j=json.loads(f.read_text()); objects=j['objects']
 expected={e['path'] for e in objects}|{'freeze.json'}
 actual={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
 assert expected==actual,(root,actual-expected,expected-actual)
 checked=[]
 for e in objects:
  p=root/e['path']; got=ident(p.read_bytes())
  for k in got: assert got[k]==e[k],(p,k,got[k],e[k])
  checked.append({'path':e['path'],**got})
 for path in sorted(expected):
  p=root/path; q=D/destination/path;q.parent.mkdir(parents=True,exist_ok=True)
  assert not q.exists();shutil.copyfile(p,q);assert p.read_bytes()==q.read_bytes()
 return {'original':str(root),'freeze':ident(f.read_bytes()),'packet_count':len(expected),'bound_count':len(objects),'copied_to':destination,'objects':checked}
author=verify(B/'selected-scale-native-capture-frontier','96f40bc0b7c2a162d3fa4802e575c2b62689a5a232ced7aa43a61f27c9d6248a','author-packet')
prep=verify(B/'selected-scale-native-capture-review/source-preparation','804e6aaa5213a82c70a62d6bc27f5213ac563b1647b4eaabac25e7b458343354','independent-source-preparation')
out={'author':author,'preparation':prep,'metadata_only':True,'mathematical_programs':0,'received_helpers':0,'timing':'Verification after first complete candidate reading, with prior supplied pins; not claimed to precede that read.'}
(D/'original-object-verification.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'author_files':author['packet_count'],'author_bound':author['bound_count'],'prep_files':prep['packet_count'],'prep_bound':prep['bound_count'],'all_equal':True}))
