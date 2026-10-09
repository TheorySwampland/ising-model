from pathlib import Path
import hashlib,json
B=Path('/workspace/scratch/028fc82c1e64');P=Path(__file__).resolve().parent
def ident(p):
 b=p.read_bytes();return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def put(n,x): (P/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
assert not (P/'freeze.json').exists()
a=json.loads((P/'acquisition.json').read_text());g=a['git_objects'];trees={}
def treesh(entries):
 entries=sorted(entries,key=lambda e:(e['path']+('/' if e['type']=='tree' else '')).encode())
 raw=b''.join((('40000' if e['type']=='tree' else e['mode'])+' '+e['path']).encode()+b'\0'+bytes.fromhex(e['sha']) for e in entries)
 return hashlib.sha1(b'tree '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
for key,v in g.items():
 if key=='basecommit':continue
 assert not v.get('truncated',False),key
 # Expand the two explicitly recursive new subtrees; all other responses are immediate.
 allentries=v['tree'];dirs={'':v['sha']}
 for e in allentries:
  if e['type']=='tree':dirs[e['path']]=e['sha']
 for path,sha in dirs.items():
  prefix=path+'/' if path else ''
  children=[dict(e,path=e['path'][len(prefix):]) for e in allentries if e['path'].startswith(prefix) and '/' not in e['path'][len(prefix):] and e['path']!=path]
  if path and not children:continue
  assert treesh(children)==sha,(key,path,sha)
  if sha in trees: assert trees[sha]==children
  trees[sha]=children
hc=a['head_commit_projection'];bc=g['basecommit']
assert hc['sha']=='f477889e237eb88fff6a5b3a64a7beedbb36f338' and hc['commit']['tree']['sha']==g['headroot']['sha']
assert bc['sha']=='3f4424e14234e47fa5fc8c49252d5959a7e515cd' and bc['tree']['sha']==g['baseroot']['sha']
unit='critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
for pref in ('base','head'):
 assert next(e['sha'] for e in g[pref+'root']['tree'] if e['path']=='research')==g[pref+'research']['sha']
 assert next(e['sha'] for e in g[pref+'research']['tree'] if e['path']==unit)==g[pref+'unit']['sha']
 for part in ('work','input','output'):assert next(e['sha'] for e in g[pref+'unit']['tree'] if e['path']==part)==g[pref+part]['sha']
changes=[]
def compare(old,new,path):
 if old==new:return
 od={e['path']:e for e in trees[old]} if old else {};nd={e['path']:e for e in trees[new]} if new else {}
 for k in sorted(set(od)|set(nd)):
  x=od.get(k);y=nd.get(k);s=path+k
  if x and y and (x['sha'],x['type'],x['mode'])==(y['sha'],y['type'],y['mode']):continue
  if (x or y)['type']=='tree':
   assert not(x and y and x['type']!=y['type']);compare(x['sha'] if x else None,y['sha'] if y else None,s+'/')
  else:changes.append({'path':s,'status':'added' if not x else 'deleted' if not y else 'modified','old':x,'new':y})
compare(g['baseunit']['sha'],g['headunit']['sha'],'')
put('changed-leaves.json',changes)
ids=[]
for f in a['file_acquisitions']:
 d=ident(P/f['saved']);assert d['git_blob']==f['sha'];ids.append({**f,**d})
src=json.loads((P/'sources/source-identities-original.json').read_text())
main=(P/'sources/MDS.md').read_bytes();prefix=src['canonical_maps'][0]['prefix_exact'].encode();assert main.startswith(prefix)
raw=main[len(prefix):];assert hashlib.sha256(raw).hexdigest()==src['canonical_maps'][0]['source_identity']['sha256']
blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();assert blob==src['canonical_maps'][0]['source_blob']
archive=g['mdsaudittree']['tree'];assert next(e['sha'] for e in archive if e['path']=='author/microscopic-record-defects-and-stress-boundary.md')==blob
assert next(e['sha'] for e in archive if e['path']=='review.md')==ids[1]['git_blob']
prep=B/'iic-macroscopic-reference-review/source-preparation';pf=json.loads((prep/'freeze.json').read_text())
for e in pf['objects']:assert ident(prep/e['path'])['sha256']==e['sha256']
assert ident(prep/'freeze.json')['sha256']=='f59ee53afcf7e9fa10ec80899b995c44be2aec23196512b26bc08a1523660684'
counts={s:sum(x['status']==s for x in changes) for s in ('added','modified','deleted')}
v={'fixed_head':hc['sha'],'true_tree':hc['commit']['tree']['sha'],'baseline':bc['sha'],'baseline_true_tree':bc['tree']['sha'],'unit':unit,'changed_leaf_count':len(changes),'leaf_change_counts':counts,'verified_git_tree_objects':len(trees),'work_changes':[x for x in changes if x['path'].startswith('work/')],'original_body_identities':ids,'canonical_mapping':{'exact_two_line_prefix_removed':True,'restored_raw_bytes':len(raw),'restored_raw_LF':raw.count(b'\n'),'restored_raw_sha256':hashlib.sha256(raw).hexdigest(),'restored_raw_blob':blob,'matches_actual_archive_tree':True,'raw_archive_body_separately_fetched':False,'review_work_and_archive_same_blob':True},'old_preparation_files_unchanged':len(pf['objects'])+1,'request_counts':a['requests'],'programs':{'math':0,'received_helpers':0,'self_written_uv_metadata':1},'new_review_votes':0}
put('verification.json',v)
put('read-scope.json',{'MDS_main':{'copied_complete_LF':242,'fresh_ranges':[[1,242]],'unread_LF':0},'MDS_review':{'copied_complete_LF':84,'fresh_ranges':[[1,84]],'unread_LF':0},'report':{'fresh_full_LF':84},'fresh_main_review_LF':326,'fresh_including_report_LF':410,'reading_chronology':'First32LF main/review plus report84; after explicit root expansion request, completed main17-242 and review17-84 before first packet freeze. No candidate review vote.','source_identities':'bounded semantic fields: batch/adoption roles, canonical mapping, four raw identity objects, old-source guard fields, read scopes; no ancestral main/review reading inherited','unread_ancestors_this_intake':['DS and full DSR','WM','BW','CF','AS','official infrared primary'], 'PP':'tree identity only, no new body retrieval or reading; old exact review role retained','other_units':'root/research/tree and head-commit metadata only; no fresh theorem adoption','Forum_and_AGENTS2_body_read':False,'full_direct_main_review_reading_claimed':True,'new_ancestor_review_votes':0})
objects=[{'path':str(x.relative_to(P)),**ident(x)} for x in sorted(P.rglob('*')) if x.is_file() and x.name!='freeze.json']
put('freeze.json',{'kind':'bounded read-only snapshot/intake, not new mathematical review','unit':'Ising 3.3.3','bound_file_count':len(objects),'total_file_count':len(objects)+1,'objects':objects})
print(json.dumps({'changes':counts,'change_total':len(changes),'trees_checked':len(trees),'packet_files':len(objects)+1,'bound':len(objects),'main':ident(P/'intake.md'),'freeze':ident(P/'freeze.json')},indent=2))
