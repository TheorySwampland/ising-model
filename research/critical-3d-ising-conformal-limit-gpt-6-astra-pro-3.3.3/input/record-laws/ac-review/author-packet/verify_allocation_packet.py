"""Verify frozen bytes relative to this file; no mathematical tests."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
freeze=json.loads((ROOT/'freeze.json').read_text())
for e in freeze['files']:
 b=(ROOT/e['file']).read_bytes()
 actual={'bytes':len(b),'raw_LF':b.count(b'\n'),'raw_CR':b.count(b'\r'),
         'sha256':hashlib.sha256(b).hexdigest(),
         'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
 assert actual==e['identity'],(e['file'],actual,e['identity'])
print(json.dumps({'status':'PASS','identity_objects':len(freeze['files']),
                  'scope':'identity only; zero mathematical tests'},indent=2))
