"""Copy/verify exact old sources; metadata only. No mathematical tests."""
from pathlib import Path
import json,hashlib
BASE=Path(__file__).resolve().parent; ROOT=BASE.parent
def ident(b):
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
(BASE/'sources').mkdir(exist_ok=True);(BASE/'bindings').mkdir(exist_ok=True)
specs=[
('SWQ','own112-supported-window-intake/sources/SWQ.md','own112-supported-window-intake/freeze.json','sources/SWQ.md',[],[[1,327]],'direct adopted supported-source theorem'),
('SWQ-review','own112-supported-window-intake/sources/SWQ-review.md','own112-supported-window-intake/freeze.json','sources/SWQ-review.md',[],[[1,153]],'complete existing review'),
('SWQ-report','own112-supported-window-intake/sources/report.md','own112-supported-window-intake/freeze.json','sources/report.md',[],[[1,152]],'postfreeze NC/NQ attribution, not a new theorem input'),
('SWQ-audit','own112-supported-window-intake/sources/audit.md','own112-supported-window-intake/freeze.json','sources/audit.md',[],[[1,15]],'source/role audit'),
('FUI','full-target-linear-ui-followup/full-target-predictor-fourth-moment-budget.md','full-target-linear-ui-followup/freeze.json','full-target-predictor-fourth-moment-budget.md',[[96,134]],[[1,95],[135,186]],'actual covariance/Riesz and variance-sensitive fourth moment; own author'),
('FUI-review','full-target-linear-ui-continuation-review/review-full-target-predictor-fourth-moment-budget.md','full-target-linear-ui-continuation-review/freeze.json','review-full-target-predictor-fourth-moment-budget.md',[[36,105]],[[1,35],[106,127]],'complete existing nonauthor review after combining ranges'),
('BW','bounded-window-linear-ui-followup/spatial-budget-for-full-target-predictor.md','bounded-window-linear-ui-followup/freeze.json','spatial-budget-for-full-target-predictor.md',[[1,211]],[],'actual row-cost MGF/projection and A>1 window payment; read after formal PASS'),
('BW-review','bounded-window-linear-ui-continuation-review/review-spatial-budget-for-full-target-predictor.md','bounded-window-linear-ui-continuation-review/freeze.json','review-spatial-budget-for-full-target-predictor.md',[[1,100]],[],'complete independent transport review'),
('NQ','near-complete-quadratic-followup/supported-source-quadratics-in-near-complete-records.md','near-complete-quadratic-followup/freeze.json','supported-source-quadratics-in-near-complete-records.md',[[98,197]],[[1,97],[198,241]],'old two-predictor boundary and mechanism attribution'),
('NQ-review','full-target-linear-ui-followup/source-preparation/sources/NQ-review.md','full-target-linear-ui-followup/source-preparation/bindings/NQ-review-binding-freeze.json','review-supported-source-quadratics-in-near-complete-records.md',[],[[1,138]],'retained complete review; zero new vote')]
rows=[];binding_paths={}
for key,path,fr,member,fresh,retained,role in specs:
 b=(ROOT/path).read_bytes();i=ident(b);f=json.loads((ROOT/fr).read_text());r=next(x for x in f['objects'] if x['path']==member)
 assert all(i[k]==r[k] for k in i)
 if fr not in binding_paths:
  name='bindings/'+key+'-source-freeze.json';(BASE/name).write_bytes((ROOT/fr).read_bytes());binding_paths[fr]=name
 (BASE/'sources'/(key+'.md')).write_bytes(b)
 rows.append({'key':key,'path':'sources/'+key+'.md','original':str(ROOT/path),'binding':binding_paths[fr],'binding_member':member,'fresh_ranges':fresh,'retained_disjoint_ranges':retained,'role':role,**i})
snapshot_path=ROOT/'space-root-moments-upload-parent.json';s=json.loads(snapshot_path.read_text())
assert s['head']==s['commit']['sha']=='03cb5fa5c338000087be87598de93e48d2e1eb98'
assert s['commit']['tree']['sha']=='c067ffa50e0be40de616cbb4850a408c672e2563' and s['tree']['truncated'] is False
leaves={r['path']:r for r in s['tree']['tree'] if r['type']=='blob'}
prefix='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/'
selected=[]
for key,name,ranges in [('LP','linear-plane-projection.md',[[130,178]]),('SM','sparse-mask-complete-linear.md',[[72,135]]),('SM-review','review-sparse-mask-complete-linear.md',[[82,112]])]:
 path=prefix+name;b=(ROOT/'ising-model'/path).read_bytes();i=ident(b)
 assert i['git_blob']==leaves[path]['sha'] and i['bytes']==leaves[path]['size']
 (BASE/'sources'/(key+'.md')).write_bytes(b);selected.append(leaves[path])
 rows.append({'key':key,'path':'sources/'+key+'.md','original':str(ROOT/'ising-model'/path),'fixed_ref':s['head'],'true_tree':s['commit']['tree']['sha'],'repository_path':path,'binding':'bindings/LP-SM-path-bindings.json','fresh_ranges':ranges,'retained_disjoint_ranges':[],'role':'bounded deduplication/old finite-energy attribution only; remaining body not freshly read',**i})
dump(BASE/'bindings/LP-SM-path-bindings.json',{'head':s['head'],'commit':s['commit'],'true_tree':s['commit']['tree']['sha'],'tree_truncated':False,'selected_leaves':selected,'snapshot_identity':ident(snapshot_path.read_bytes()),'scope':'root snapshot reused; local exact strings matched, no new remote GET'})
fresh_full=sum(r['LF'] for r in rows if r['fresh_ranges']==[[1,r['LF']]])
fresh_selected=sum(b-a+1 for r in rows if r['fresh_ranges']!=[[1,r['LF']]] for a,b in r['fresh_ranges'])
retained=sum(b-a+1 for r in rows for a,b in r['retained_disjoint_ranges'])
assert fresh_full==311 and fresh_selected==353 and retained==1130
dump(BASE/'sources-and-scope.json',{'unit':'Ising 3.3.3','author':'/root/new_unit_intake','sources':rows,'fresh_full_LF':fresh_full,'fresh_selected_LF':fresh_selected,'retained_disjoint_LF':retained,'distinct_covered_LF':fresh_full+fresh_selected+retained,'new_ancestor_review_votes':0,'mathematical_programs':0,'received_helpers_run':0,'fresh_primary_papers':0,'remote_GETs_this_author_phase':0})
dump(BASE/'source-preparation-receipt.json',{'operation':'self-written uv metadata verification/copy','success':True,'sources':len(rows),'bindings':len(list((BASE/'bindings').glob('*.json'))),'fresh_full_LF':fresh_full,'fresh_selected_LF':fresh_selected,'retained_disjoint_LF':retained,'mathematical_programs':0})
print(json.dumps({'source_count':len(rows),'all_exact':True,'fresh_full_LF':fresh_full,'fresh_selected_LF':fresh_selected,'retained_disjoint_LF':retained},indent=2))
