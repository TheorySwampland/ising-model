"""Bounded SWQ source identity/extraction; no mathematical testing."""
from pathlib import Path
import json,hashlib
BASE=Path(__file__).resolve().parent
ROOT=BASE.parent
def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
snapshot_path=ROOT/'space-root-moments-upload-parent.json'
snapshot=json.loads(snapshot_path.read_text())
ref='03cb5fa5c338000087be87598de93e48d2e1eb98'
tree='c067ffa50e0be40de616cbb4850a408c672e2563'
assert snapshot['head']==snapshot['commit']['sha']==ref
assert snapshot['commit']['tree']['sha']==tree and snapshot['tree']['truncated'] is False
leaves={r['path']:r for r in snapshot['tree']['tree'] if r['type']=='blob'}
acquired=[]
for response in sorted((BASE/'responses').glob('*.json')):
    r=json.loads(response.read_text());actual=r['result']['structuredContent'];b=actual['content'].encode()
    ext='.json' if r['name'] in ['frozen-manuscripts','source-identities'] else '.md'
    dest=BASE/'sources'/(r['name']+ext);i=ident(b)
    assert dest.read_bytes()==b and r['ref']==ref
    assert i['git_blob']==actual['sha']==leaves[r['path']]['sha']
    assert i['bytes']==leaves[r['path']]['size']
    acquired.append({'local':str(dest.relative_to(BASE)),'response':str(response.relative_to(BASE)),
                     'repo_path':r['path'],'fixed_ref':ref,'true_tree':tree,**i})
dump(BASE/'acquisition-identities.json',{'objects':acquired})
dump(BASE/'fixed-snapshot-bindings.json',{'head':ref,'commit':snapshot['commit'],'true_tree':tree,
     'full_tree_was_truncated':False,'source_snapshot':str(snapshot_path),
     'source_snapshot_identity':ident(snapshot_path.read_bytes()),
     'selected_leaf_rows':[leaves[r['repo_path']] for r in acquired],
     'acquisition_role':'Root snapshot reused locally; not a new GET by this intake.'})
archive=json.loads((BASE/'sources/frozen-manuscripts.json').read_text())
(BASE/'originals').mkdir(exist_ok=True)
raw={};originals=[]
for r in archive['objects']:
    b=r['content'].encode();i=ident(b)
    assert all(i[k]==r[k] for k in ['bytes','LF','sha256']) and i['git_blob']==r['blob_sha']
    ext='.json' if 'metadata' in r['key'] else '.md'
    dest=BASE/'originals'/(r['key']+ext);dest.write_bytes(b);raw[r['key']]=b
    originals.append({'key':r['key'],'role':r['role'],'local':str(dest.relative_to(BASE)),**i})
maps=[]
for canonical,key in [('SWQ.md','SWQ_author_draft'),('SWQ-review.md','SWQ112_review')]:
    lines=(BASE/'sources'/canonical).read_bytes().splitlines(keepends=True)
    assert b''.join(lines[:2]+lines[4:])==raw[key]
    maps.append({'canonical':'sources/'+canonical,'raw':'originals/'+key+'.md',
                 'exact_operation':'delete only canonical LF3-4','deleted':b''.join(lines[2:4]).decode()})
dump(BASE/'canonical-mapping.json',{'raw_objects':originals,'canonical_maps':maps,
     'version':'SWQ-v1 only; no v2 in the four-object archive',
     'received_root_identity_helper_executed':False})

specs=[
('NQ','near-complete-quadratic-followup/supported-source-quadratics-in-near-complete-records.md',
 'near-complete-quadratic-followup/freeze.json','supported-source-quadratics-in-near-complete-records.md',[[1,98],[198,241]],[[99,197]]),
('NQ-review','full-target-linear-ui-followup/source-preparation/sources/NQ-review.md',
 'full-target-linear-ui-followup/source-preparation/bindings/NQ-review-binding-freeze.json','review-supported-source-quadratics-in-near-complete-records.md',[],[[1,138]]),
('NC','near-complete-quadratic-followup/sources/NC.md','near-complete-quadratic-followup/freeze.json','sources/NC.md',[[1,95]],[]),
('FUI','full-target-linear-ui-followup/full-target-predictor-fourth-moment-budget.md',
 'full-target-linear-ui-followup/freeze.json','full-target-predictor-fourth-moment-budget.md',[[1,95],[135,186]],[[96,134]]),
('FUI-review','full-target-linear-ui-continuation-review/review-full-target-predictor-fourth-moment-budget.md',
 'full-target-linear-ui-continuation-review/freeze.json','review-full-target-predictor-fourth-moment-budget.md',[[1,35],[106,127]],[])]
(BASE/'comparison-sources').mkdir(exist_ok=True)
(BASE/'comparison-bindings').mkdir(exist_ok=True)
comparisons=[]
for key,src,fr,member,fresh,retained in specs:
    b=(ROOT/src).read_bytes();i=ident(b);f=json.loads((ROOT/fr).read_text())
    record=next(x for x in f['objects'] if x['path']==member)
    assert all(i[k]==record[k] for k in i)
    (BASE/'comparison-sources'/(key+'.md')).write_bytes(b)
    (BASE/'comparison-bindings'/(key+'-freeze.json')).write_bytes((ROOT/fr).read_bytes())
    comparisons.append({'key':key,'local':'comparison-sources/'+key+'.md','original':str(ROOT/src),
        'binding':'comparison-bindings/'+key+'-freeze.json','binding_member':member,
        'fresh_selected_LF':fresh,'retained_disjoint_LF':retained,**i})
dump(BASE/'comparison-identities.json',{'sources':comparisons,
    'scope_warning':'Only ranges explicitly listed were freshly read; copying a full object does not imply whole reading.'})
print(json.dumps({'GET_objects':len(acquired),'raw_objects':len(originals),'canonical_maps':len(maps),
    'comparison_objects':len(comparisons),'all_exact':True,'raw_identities':originals},ensure_ascii=False,indent=2))
