"""Freeze this bounded source-synthesis packet; metadata only."""
from pathlib import Path
import hashlib,json
P=Path('/workspace/scratch/028fc82c1e64/mixed-field-followup')
def ident(path):
 b=path.read_bytes()
 return {'path':str(path.relative_to(P)),'bytes':len(b),'lf':b.count(b'\n'),'cr':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
objects=[ident(p) for p in sorted(P.rglob('*')) if p.is_file() and p.name!='freeze.json']
assert all(o['cr']==0 for o in objects if o['path'].endswith('.md'))
f={'version':'MF source-interface v1','type':'bounded old-source synthesis, not new independent review or new Gaussianity theorem','independent_review_votes_added':0,'mathematical_programs':0,'received_helpers':0,'objects':objects}
target=P/'freeze.json'
assert not target.exists(),'Freeze already exists; do not overwrite it.'
target.write_text(json.dumps(f,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'packet_files':len(objects)+1,'bound_objects':len(objects),'main':ident(P/'mixed-field-source-interface.md'),'freeze':ident(target)},ensure_ascii=False,indent=2))
