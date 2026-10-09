import json, hashlib
from pathlib import Path
B=Path(__file__).resolve().parent
def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
d=json.loads((B/'acquisition/responses.json').read_text())
snap=Path('/workspace/scratch/028fc82c1e64/natural-prefix-errors-and-deficit-scale-preparation-parent.json')
s=json.loads(snap.read_text()); c=json.loads(d['responses'][0]['structuredContent']['content'])
assert s['head']==c['sha']=='0c7f9cd6f8fe60090d97f31fb9605d104a560dd3'
assert s['tree']['sha']==c['tree']['sha']=='c517df940e459cd5072ba3be092e00319349a53a'
assert s['tree']['truncated'] is False
entries={e['path']:e for e in s['tree']['tree']}
prefix='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/'
rows=[]
for path,r in zip(d['paths'],d['responses'][1:]):
    x=r['structuredContent']; raw=x['content'].encode('utf-8'); z=ident(raw); leaf=entries[prefix+path]
    assert z['git_blob']==x['sha']==leaf['sha']; assert z['bytes']==leaf['size']
    p=B/'sources'/path; p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
    rows.append({'path':prefix+path,'local':'sources/'+path,**z,'tree_leaf':leaf})
(B/'source-identities.json').write_text(json.dumps({'head':c['sha'],'tree':c['tree']['sha'],'commit_date':c['committer']['date'],'snapshot_path':str(snap),'snapshot_identity':ident(snap.read_bytes()),'snapshot_read_scope':'head, commit.tree, tree.truncated, seven exact selected leaves; other tree entries path metadata only, no other bodies','sources':rows},indent=2)+'\n')
print(json.dumps(rows,indent=2))
