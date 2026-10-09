from pathlib import Path
import hashlib,json

root=Path(__file__).resolve().parent
prep=root/'source-preparation'
original_freeze=prep/'freeze.json'
assert hashlib.sha256(original_freeze.read_bytes()).hexdigest()=='06985f273cad407b1d15bfb14772aff38c4d7770f7a995b1dc4b778af89c8d66'
old=json.loads(original_freeze.read_text())
for item in old['objects']:
 b=(prep/item['path']).read_bytes()
 assert hashlib.sha256(b).hexdigest()==item['sha256'],item['path']
def identity(p):
 b=p.read_bytes()
 return {'path':str(p.relative_to(root)),'bytes':len(b),'lf':b.count(b'\n'),'cr':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
assert not (root/'freeze.json').exists()
files=[identity(p) for p in sorted(root.rglob('*')) if p.is_file()]
payload={'format':'exact-byte-freeze-v1','version':'MC-v1','bound_count':len(files),'objects':files,'mathematical_programs':0,'received_helpers':0,'selfwritten_uv_metadata_invocations_for_this_task':2,'old_preparation_objects_unchanged':len(old['objects'])+1}
(root/'freeze.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'file_count':len(files)+1,'bound_count':len(files),'main':identity(root/'joint-coverage-of-source-change-certificates.md'),'freeze':identity(root/'freeze.json'),'old_prep_checked':12,'math_runs':0,'uv_metadata_runs':2},indent=2))
