"""Reviewer-requested display-only SX revision. Does not mutate v1."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,re,difflib
BASE=Path(__file__).resolve().parent
OLD=BASE.parent/'signed-source-extension-followup'
def ident(b):
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
assert not (BASE/'freeze.json').exists()
oldfreeze=json.loads((OLD/'freeze.json').read_text())
assert ident((OLD/'freeze.json').read_bytes())['sha256']=='558ef9dd5f853c7a30b29fc6a2b45f8e181747b652bf7e9be91ddd0adb8b08e5'
for r in oldfreeze['objects']:
 assert ident((OLD/r['path']).read_bytes())=={k:v for k,v in r.items() if k!='path'}
name='signed-source-budgets-and-countable-observers.md'
v1=(OLD/name).read_text();assert ident(v1.encode())['sha256']=='7bfa46b89f552a7015c582790f522f9bfc5654d44fdd45594b6ca5333d5edf6b'
pattern=re.compile(r'(?<![\\A-Za-z])(qquad|quad)\b')
tokens=[{'line':v1.count('\n',0,m.start())+1,'token':m.group(1)} for m in pattern.finditer(v1)]
v2=pattern.sub(lambda m:'\\'+m.group(1),v1)
assert len(tokens)==16
assert v2.count('EB_o^2,EA^2')==1
v2=v2.replace('EB_o^2,EA^2','EB_o^2\\,EA^2')
assert v2.count('SX-v1')==1
v2=v2.replace('SX-v1','SX-v2',1)
assert not pattern.search(v2)
(BASE/name).write_text(v2)
diff=''.join(difflib.unified_diff(v1.splitlines(keepends=True),v2.splitlines(keepends=True),fromfile='SX-v1/'+name,tofile='SX-v2/'+name))
(BASE/'v1-to-v2.diff').write_text(diff)
changes=[{'line':i+1,'v1':a.rstrip('\n'),'v2':b.rstrip('\n')} for i,(a,b) in enumerate(zip(v1.splitlines(keepends=True),v2.splitlines(keepends=True))) if a!=b]
assert len(v1.splitlines())==len(v2.splitlines())==228
dump(BASE/'correction.json',{'schema':'SX-display-only-v2','requester':'/root/foundation_audit',
 'request':'Repair bare display separators and SX5 explicit product; preserve all v1 bytes.',
 'author_bounded_extension':'Same missing-backslash separator defect also repaired at SX6/7/8/9/15/17, disclosed to reviewer before revision.',
 'v1':{'path':str(OLD/name),**ident(v1.encode())},'v2':{'path':name,**ident(v2.encode())},
 'version_marker_replacements':1,'bare_separator_replacements':tokens,
 'product_replacements':[{'line':47,'old':'EB_o^2,EA^2','new':'EB_o^2\\,EA^2'}],
 'changed_lines':changes,'formulas_and_mathematical_claims_changed':False,
 'all_v1_packet_files_checked_unchanged':31,'old_freeze_identity':ident((OLD/'freeze.json').read_bytes()),
 'metadata_python_invocations':1,'mathematical_programs':0,'received_helpers_run':0})
objects=[]
for p in sorted(BASE.iterdir()):
 if p.is_file():objects.append({'path':p.name,**ident(p.read_bytes())})
freeze={'schema':'SX-display-v2-freeze','unit':'Ising 3.3.3','author':'/root/new_unit_intake',
 'status':'AUTHOR_FROZEN_PENDING_COMPLETION_OF_NONAUTHOR_REVIEW',
 'frozen_at':datetime.now(timezone.utc).isoformat(),'v1_freeze_sha256':ident((OLD/'freeze.json').read_bytes())['sha256'],
 'bound_count':len(objects),'packet_count':len(objects)+1,'objects':objects}
dump(BASE/'freeze.json',freeze)
for r in oldfreeze['objects']:
 assert ident((OLD/r['path']).read_bytes())=={k:v for k,v in r.items() if k!='path'}
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'main':ident(v2.encode()),
 'freeze':ident((BASE/'freeze.json').read_bytes()),'bare_quad':sum(x['token']=='quad' for x in tokens),
 'bare_qquad':sum(x['token']=='qquad' for x in tokens),'changed_lines':len(changes),
 'v1_packet_all_31_unchanged':True,'mathematical_programs':0},indent=2))
