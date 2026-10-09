from pathlib import Path
import hashlib,json
B=Path('/workspace/scratch/028fc82c1e64')
O=B/'fixed-mark-natural-kernel-followup/source-preparation'
def ident(p):
 b=Path(p).read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def put(p,obj):
 assert not p.exists(),str(p)
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def cp(s,d):
 assert not d.exists(),str(d)
 d.parent.mkdir(parents=True,exist_ok=True);d.write_bytes(s.read_bytes())
 assert ident(s)==ident(d)
 return ident(d)
assert not (O/'freeze.json').exists()
spec=[('NFK','natural-prefix-approximation-followup/source-preparation/sources/NFK.md',[[21,186]],[[1,20],[187,246]],'b7a36b0298973e506109f713916371de92c1c5aa0b42c89562cec3726d371adc'),
('NFK-review','natural-prefix-approximation-followup/source-preparation/sources/NFK-review.md',[[1,108]],[],'d04b87d2ca1a93935af4a92370b4c38223e0df22b127a81868801930357d2b3d'),
('MPK','natural-prefix-approximation-followup/later-sources/MPK.md',[[89,146]],[[1,88],[147,154]],'c1bde88dae3457f80aa75c020301c5c16fb6ed35e8506f3da631d5262c16e11b'),
('MPK-review','natural-prefix-approximation-followup/later-sources/MPK-review.md',[[1,146]],[],'22300ed54e544b14394ac4daf70c5da1beece4042510758f3d8962f61a69d8bb')]
sources=[]
for key,rel,fresh,retained,sha in spec:
 info=cp(B/rel,O/'sources'/f'{key}.md');assert info['sha256']==sha
 sources.append(dict(key=key,original=str(B/rel),copy=f'sources/{key}.md',**info,fresh=fresh,retained=retained))
for rel,name in [('own-natural-fk-prefix-intake/acquisition-identities.json','NFK-acquisition-identities.json'),('own-natural-fk-prefix-intake/freeze.json','NFK-intake-freeze.json'),('natural-prefix-approximation-followup/bindings/MPK-fixed-tree-projection.json','MPK-fixed-tree-projection.json'),('natural-prefix-approximation-followup/later-sources/mpk-get-records.json','MPK-GET-records.json')]:
 cp(B/rel,O/'bindings'/name)
proj=json.loads((O/'bindings/MPK-fixed-tree-projection.json').read_text())
for key in ('MPK','MPK-review'):
 item=next(x for x in sources if x['key']==key)
 assert any(e['sha']==item['git_blob'] and e['size']==item['bytes'] for e in proj['leaves'])
nfk=json.loads((O/'bindings/NFK-acquisition-identities.json').read_text())
for key in ('NFK','NFK-review'):
 item=next(x for x in sources if x['key']==key)
 assert any(e['identity']['git_blob']==item['git_blob'] and e['identity']['sha256']==item['sha256'] for e in nfk['records'])
put(O/'source-identities.json',dict(sources=sources,fresh_distinct_LF=478,retained_distinct_LF=176,new_review_votes=0,mathematical_programs=0,received_helper_executions=0,self_written_uv_metadata_runs=1,remote_GETs_this_preparation=0))
objects=[dict(path=str(p.relative_to(O)),**ident(p)) for p in sorted(O.rglob('*')) if p.is_file()]
put(O/'freeze.json',dict(status='old-source preparation frozen before new candidate handoff',bound_count=len(objects),total_files=len(objects)+1,objects=objects))
for x in objects:assert ident(O/x['path'])['sha256']==x['sha256']
print(json.dumps(dict(main=ident(O/'source-preparation.md'),freeze=ident(O/'freeze.json'),total_files=len(objects)+1,bound_count=len(objects)),indent=2))
