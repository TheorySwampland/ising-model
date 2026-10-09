from pathlib import Path
import hashlib, json, difflib

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'own132-completed-clock-intake'
SNAP=BASE/'physical-spin-resampling-and-terminal-prediction-upload1-parent.json'
REF='c25e2dd9b59b8a53287fd802adf69c496131ef8d'
TREE='2d1bbabb4da6b61c744f12258e194afc3d7c546a'
def pin(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
s=json.loads(SNAP.read_text())
assert s['head']==REF and s['commit']['tree']['sha']==TREE
t=s['tree']; assert t['sha']==TREE and t['truncated'] is False
leaves={r['path']:r for r in t['tree'] if r['type']=='blob'}
responses=json.loads((OUT/'acquisition/github-responses.json').read_text())
names=['main.md','review.md','source-identities.json','author-main.md','author-metadata.json','review-main.md','review-metadata.json','publication-manifest.json','report.md']
rows=[]
(OUT/'sources').mkdir(exist_ok=True)
for raw,name in zip(responses,names):
 response=raw['result']; body=response['structuredContent']; path=raw['path']
 assert not response.get('isError',False) and body['encoding']=='utf-8'
 p=OUT/'sources'/name;p.write_bytes(body['content'].encode())
 ident=pin(p); leaf=leaves[path]
 assert ident['git_blob']==leaf['sha']==body['sha']
 assert ident['bytes']==leaf['size']
 rows.append(dict(local_path=str(p.relative_to(OUT)),remote_path=path,url=body['display_url'],leaf=leaf,**ident))
record=dict(fixed_ref=REF,true_commit_tree=TREE,snapshot_path=str(SNAP),snapshot_identity=pin(SNAP),snapshot_read='Existing root snapshot; exact head/commit.tree/true untruncated tree fields and nine leaves verified; no new whole-tree GET.',new_file_GETs=9,failed_file_GETs=0,objects=rows)
(OUT/'source-bindings.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
old=(OUT/'sources/author-main.md').read_text();new=(OUT/'sources/main.md').read_text()
diff=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='author-main.md',tofile='main.md'))
(OUT/'canonical-main.diff').write_text(diff)
assert (OUT/'sources/review.md').read_bytes()==(OUT/'sources/review-main.md').read_bytes()
print(json.dumps(rows,ensure_ascii=False,indent=2))
print('DIFF\n'+diff)
for name in ['source-identities.json','author-metadata.json','review-metadata.json','publication-manifest.json']:
 print(name, list(json.loads((OUT/'sources'/name).read_text())))
