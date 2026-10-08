"""Read-only source identity verification; performs zero mathematical tests."""
from pathlib import Path
import json,hashlib
ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'source-manifest.json').read_text())
def identity(b):
 return {'bytes':len(b),'raw_LF':b.count(b'\n'),'raw_CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
rows=[]
for e in manifest['sources']:
 b=(ROOT/e['file']).read_bytes();assert identity(b)==e['identity'];live=Path(e['original_local_path'])
 comparison='not_available'
 if live.exists():assert live.read_bytes()==b;comparison='identical'
 rows.append({'file':e['file'],'identity':identity(b),'original_local_comparison':comparison})
print(json.dumps({'role':'metadata identity check, not mathematical tests','status':'PASS','source_objects':len(rows),'objects':rows},indent=2))
