"""New intake-only identity and canonical/raw checks. No mathematical test."""
from pathlib import Path
import json, hashlib
B=Path(__file__).resolve().parent
R=B.parent
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def dump(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
snap=R/'log-spatial-budgets-upload-parent.json'
s=json.loads(snap.read_text())
ref='0f25cbf2d19e18b625b3823f083b3bd8122acdd8'
tree='e5ab91484032aaa08adae26e0c2c4dfe61db59bd'
assert s['head']==s['commit']['sha']==ref and s['commit']['tree']['sha']==tree
assert s['tree']['truncated'] is False
leaves={r['path']:r for r in s['tree']['tree'] if r['type']=='blob'}
rows=[]
for p in sorted((B/'responses').glob('*.json')):
    x=json.loads(p.read_text()); y=x['result']['structuredContent']; b=y['content'].encode()
    ext='.json' if x['name'] in ('source-identities','frozen-manuscripts') else '.md'
    dst=B/'sources'/(x['name']+ext); i=ident(b)
    assert dst.read_bytes()==b and x['ref']==ref and i['git_blob']==y['sha']==leaves[x['path']]['sha']
    assert i['bytes']==leaves[x['path']]['size']
    rows.append(dict(local=str(dst.relative_to(B)),response=str(p.relative_to(B)),repo_path=x['path'],fixed_ref=ref,true_tree=tree,**i))
dump(B/'acquisition-identities.json',dict(objects=rows))
dump(B/'fixed-snapshot-bindings.json',dict(head=ref,commit=s['commit'],true_tree=tree,truncated=False,source_snapshot=str(snap),source_snapshot_identity=ident(snap.read_bytes()),selected_leaf_rows=[leaves[r['repo_path']] for r in rows],scope='Root-created complete snapshot reused locally; six actual immutable fetch_file calls by this intake.'))
a=json.loads((B/'sources/frozen-manuscripts.json').read_text())
(B/'originals').mkdir(exist_ok=True)
orig=[]
for x in a['objects']:
    b=x['content'].encode(); i=ident(b)
    assert all(i[k]==x[k] for k in ('bytes','LF','sha256')) and i['git_blob']==x['blob_sha']
    ext='.md' if x['key'].lower().endswith(('draft','review','main')) else '.json'
    dst=B/'originals'/(x['key']+ext);dst.write_bytes(b)
    orig.append(dict(key=x['key'],role=x.get('role',x.get('path','not supplied')),local=str(dst.relative_to(B)),**i))
maps=[]
for name in ('FWQ','FWQ-review'):
    b=(B/'sources'/(name+'.md')).read_bytes();ls=b.splitlines(keepends=True)
    raw=b''.join(ls[:2]+ls[4:])
    matches=[r for r in orig if (B/r['local']).read_bytes()==raw]
    assert len(matches)==1
    maps.append(dict(canonical='sources/'+name+'.md',raw=matches[0]['local'],operation='delete only canonical LF3–4',removed=b''.join(ls[2:4]).decode()))
dump(B/'canonical-mapping.json',dict(originals=orig,canonical_maps=maps,version='Four original objects, one author version and one complete review; no v2 replacement found in this archive.'))
specs=[('BW','bounded-window-linear-ui-followup/spatial-budget-for-full-target-predictor.md','bounded-window-linear-ui-followup/freeze.json','spatial-budget-for-full-target-predictor.md',[[1,211]],[]),('BW-review','bounded-window-linear-ui-continuation-review/review-spatial-budget-for-full-target-predictor.md','bounded-window-linear-ui-continuation-review/freeze.json','review-spatial-budget-for-full-target-predictor.md',[],[[1,100]]),('FUI','full-target-linear-ui-followup/full-target-predictor-fourth-moment-budget.md','full-target-linear-ui-followup/freeze.json','full-target-predictor-fourth-moment-budget.md',[],[[1,186]]),('FUI-review','full-target-linear-ui-continuation-review/review-full-target-predictor-fourth-moment-budget.md','full-target-linear-ui-continuation-review/freeze.json','review-full-target-predictor-fourth-moment-budget.md',[],[[1,127]])]
(B/'comparison-sources').mkdir(exist_ok=True);(B/'comparison-bindings').mkdir(exist_ok=True)
cr=[]
for k,p,f,member,fresh,retained in specs:
    b=(R/p).read_bytes();i=ident(b);fr=json.loads((R/f).read_text()); row=next(x for x in fr['objects'] if x['path']==member)
    assert all(i[x]==row[x] for x in i)
    dst=B/'comparison-sources'/(k+'.md');dst.write_bytes(b)
    fp=B/'comparison-bindings'/(k+'-freeze.json');fp.write_bytes((R/f).read_bytes())
    cr.append(dict(key=k,local=str(dst.relative_to(B)),original=str(R/p),binding=str(fp.relative_to(B)),binding_member=member,fresh_full_LF=fresh,retained_disjoint_LF=retained,**i))
dump(B/'comparison-identities.json',dict(objects=cr))
print(json.dumps(dict(acquired=rows,raw=orig,maps=maps,comparison=cr),ensure_ascii=False,indent=2))
