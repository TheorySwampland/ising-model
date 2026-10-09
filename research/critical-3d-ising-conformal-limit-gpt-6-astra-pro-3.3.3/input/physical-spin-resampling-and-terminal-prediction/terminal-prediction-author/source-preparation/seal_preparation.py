from pathlib import Path
import hashlib,json,shutil
B=Path('/workspace/scratch/028fc82c1e64')
D=B/'native-prediction-frontier-followup/source-preparation'
def ident(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
entries=[
('SNC-v2','selected-scale-native-capture-frontier-v2/selected-initial-excess-and-original-late-cost.md','8cb955c06248708bd3fcbf000100d9ec1b5732b16238cb17f83481e1768b1a8e'),
('SNC-review','selected-scale-native-capture-continuation-review/review-selected-initial-excess-and-original-late-cost.md','0fc8b441842ef4b7b50c692a96df95f9153f1d52c30268fde8708f4dee30b2e9'),
('LH','late-source-hit-frontier-followup/minimal-source-hit-lift-of-the-original-late-chi.md','7f5aa4cad7514247a639e9a115b52d815f6116ecf4bdfe5e6b74196db0f8e0b2'),
('LH-review-v2','late-source-hit-frontier-continuation-review-v2/review-minimal-source-hit-lift-of-the-original-late-chi.md','223bef74362fefc7bc02c81c5b911936c15eaf7d3ad009018fddff90da1434d7'),
('CD','selected-scale-native-capture-frontier/source-preparation/sources/CD.md','d4e9ebfbd482d8fae981d06dffa63c232d0d6ea79257bd75b6c8eecc2cabeb2b'),
('CD-review','selected-scale-native-capture-frontier/source-preparation/sources/CD-review.md','14dd723f66f377314198832bf790e8863d5f4736ae00028310367074c6446c11'),
('SP','source-weighted-nonbridge-payment/sources/single-stop-prediction-budget.md','b9022b9495f303ae29723f05b786a289a2e71f83c9c8601c136f0eef0bc9c0d9')]
out=[]
for label,src,pin in entries:
 p=B/src; i=ident(p);assert i['sha256']==pin,(label,i)
 dest=D/'sources'/f'{label}.md';dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest)
 assert dest.read_bytes()==p.read_bytes()
 out.append(dict(label=label,source_path=str(p),copy_path=str(dest.relative_to(D)),read_scope=f'full 1-{i["LF"]}',**i))
for label in ['SP','SP-review']:
 obj=json.loads((D/'acquisition'/f'{label}.GET.json').read_text());s=obj['structuredContent']['content'].encode()
 dest=D/'sources'/f'{label}.md'
 if label=='SP':assert dest.read_bytes()==s
 else:
  dest.write_bytes(s);i=ident(dest);out.append(dict(label=label,source_url=obj['structuredContent']['url'],copy_path=str(dest.relative_to(D)),read_scope=f'full 1-{i["LF"]}',**i))
binds=[('SNC-correction.json','selected-scale-native-capture-frontier-v2/correction.json'),('SNC-freeze.json','selected-scale-native-capture-frontier-v2/freeze.json'),('SNC-review-freeze.json','selected-scale-native-capture-continuation-review/freeze.json'),('LH-freeze.json','late-source-hit-frontier-followup/freeze.json'),('LH-review-v2-freeze.json','late-source-hit-frontier-continuation-review-v2/freeze.json'),('LH-review-correction.json','late-source-hit-frontier-continuation-review-v2/correction.json'),('CD.json','selected-scale-native-capture-frontier/source-preparation/bindings/CD.json'),('SP-older-packet-freeze.json','source-weighted-nonbridge-payment/freeze.json')]
for name,src in binds:
 (D/'bindings').mkdir(exist_ok=True);shutil.copyfile(B/src,D/'bindings'/name)
def write(name,o):(D/name).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
write('identities.json',dict(sources=out,full_read_LF=sum(x['LF'] for x in out),new_votes=0,execution=dict(math=0,received_helpers=0,metadata_uv_success=1,metadata_uv_failure=0,fixed_GET_success=2,fixed_GET_failure=0)))
assert sum(x['LF'] for x in out)==1361
objects=[dict(path=str(p.relative_to(D)),**ident(p)) for p in sorted(D.rglob('*')) if p.is_file() and p.name!='freeze.json']
write('freeze.json',dict(status='frozen old-source preparation; no candidate theorem and zero new review votes',bound_count=len(objects),objects=objects))
print(json.dumps(dict(files=len(objects)+1,bound=len(objects),main=ident(D/'source-preparation.md'),freeze=ident(D/'freeze.json')),indent=2))
