from pathlib import Path
import json,hashlib,shutil
base=Path('/workspace/scratch/028fc82c1e64')
dest=Path(__file__).resolve().parent
spec=[('author-packet','iic-scale-meeting-followup','58aebd266bb838aae20a0e07b90a5504072f34dc38ca2170b1426f498146fc2f',30),('pre-candidate-source-preparation','iic-scale-meeting-review/source-preparation','c22d21febcb9570ccc94ebe98c6957b8de64b0e6e1f7a3e127d01ec4c953f9cb',20)]
def ident(p,root):
 b=p.read_bytes();return {'path':str(p.relative_to(root)),'bytes':len(b),'lf':b.count(b'\n'),'cr':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
reports=[]
for dirname,rel,sha,n in spec:
 src=base/rel;fb=(src/'freeze.json').read_bytes();assert hashlib.sha256(fb).hexdigest()==sha
 rows=json.loads(fb)['objects'];assert len(rows)+1==n
 for row in rows:
  b=(src/row['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==row['sha256'],row['path']
 actual=[p.relative_to(src).as_posix() for p in src.rglob('*') if p.is_file()]
 expected=[r['path'] for r in rows]+['freeze.json']
 assert sorted(actual)==sorted(expected),(dirname,'unbound files')
 out=dest/dirname;assert not out.exists();shutil.copytree(src,out)
 copied=[ident(out/r,out) for r in sorted(expected)]
 reports.append({'source_absolute':str(src),'copy_relative':dirname,'expected_file_count':n,'freeze_sha256':sha,'all_objects_match':True,'copied_objects':copied})
(dest/'initial-object-verification.json').write_text(json.dumps({'packets':reports,'mathematical_programs':0,'received_helpers':0,'selfwritten_uv_metadata_invocation':1},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'verified_packets':[{'path':r['source_absolute'],'files':r['expected_file_count'],'all_match':True} for r in reports],'author_inventory':[{'path':r['path'],'lf':r['lf'],'bytes':r['bytes']} for r in reports[0]['copied_objects']]},indent=2))
