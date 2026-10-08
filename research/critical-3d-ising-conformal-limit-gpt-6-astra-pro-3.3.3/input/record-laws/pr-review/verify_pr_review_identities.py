"""Read-only identity verifier, relative to this file; performs zero math tests."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
scope=json.loads((ROOT/'source-read-scope.json').read_text())
def identity(b):
 return {'bytes':len(b),'raw_LF':b.count(b'\n'),'raw_CR':b.count(b'\r'),
 'sha256':hashlib.sha256(b).hexdigest(),
 'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
rows=[]
for e in scope['objects']:
 b=(ROOT/e['file']).read_bytes();h=identity(b)
 assert h==e['identity'],(e['file'],h,e['identity'])
 live=e.get('original_local_path');check='not_applicable'
 if live:
  q=Path(live);check='not_available'
  if q.exists():assert q.read_bytes()==b;check='identical'
 rows.append({'id':e['id'],'file':e['file'],'identity':h,'status':'PASS','original_local_comparison':check})
auth=json.loads((ROOT/'author-source-manifest.json').read_text())
for e in auth['sources']['sources']:
 b=(ROOT/'sources'/Path(e['path']).name).read_bytes();h=identity(b)
 assert h=={'bytes':e['bytes'],'raw_LF':e['LF'],'raw_CR':e['CR'],'sha256':e['sha256'],'git_blob':e['git_blob']}
freeze=json.loads((ROOT/'author-freeze.json').read_text())
for e in freeze['objects']:
 b=(ROOT/('author-'+Path(e['path']).name)).read_bytes();h=identity(b)
 assert h=={'bytes':e['bytes'],'raw_LF':e['LF'],'raw_CR':e['CR'],'sha256':e['sha256'],'git_blob':e['git_blob']}
print(json.dumps({'role':'identity verification only; zero mathematical tests','status':'PASS',
 'distinct_archived_objects_checked':len(rows),'author_freeze_bindings':2,
 'author_source_bindings':2,'objects':rows},ensure_ascii=False,indent=2))
