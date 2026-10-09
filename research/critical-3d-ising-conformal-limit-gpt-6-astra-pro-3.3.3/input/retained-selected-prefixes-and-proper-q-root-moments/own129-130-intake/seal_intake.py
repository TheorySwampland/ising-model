from pathlib import Path
import hashlib,json,re

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=Path(__file__).resolve().parent
REF='2b1af5fde9312997a3d5032061f80518014943d8'
TREE='bbfa183bbf98ce0a9e1a1a54c12d0ce13c2145d6'
def ident(b):
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
  'sha256':hashlib.sha256(b).hexdigest(),
  'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def check(b,row):
 g=ident(b)
 for k in g:
  if k in row: assert g[k]==row[k],(row.get('path'),k)
 return g
def write(rel,b):
 p=OUT/rel;assert not p.exists(),p
 p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def dump(rel,x):write(rel,(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode())
snapshot_path=BASE/'selected-initial-sector-and-common-loss-clocks-adoption-parent.json'
snapshot_bytes=snapshot_path.read_bytes();snapshot=json.loads(snapshot_bytes)
assert snapshot['head']==REF and snapshot['commit']['tree']['sha']==TREE
assert snapshot['tree']['sha']==TREE and snapshot['tree']['truncated'] is False
leaves={x['path']:x for x in snapshot['tree']['tree']}
initial=json.loads((OUT/'acquisition-index.json').read_bytes())
initial.append({'name':'OT-raw-v1','local':'sources/OT-raw-v1.md','acquisition':'acquisition/OT-raw-v1.GET.json'})
full_names={'AQ','AQ-review','AQ-report','OT','OT-review','OT-report'}
sources=[]
for item in initial:
 a=json.loads((OUT/item['acquisition']).read_bytes())
 assert a['name']==item['name'] and not a['result']['isError']
 s=a['result']['structuredContent'];b=(OUT/item['local']).read_bytes()
 assert s['content'].encode()==b
 leaf=leaves[a['path']];g=ident(b)
 assert g['git_blob']==leaf['sha']==s['sha'] and g['bytes']==leaf['size']
 assert '/'+REF+'/' in s['display_url']
 sources.append({'name':item['name'],'path':a['path'],'local':item['local'],
   'acquisition':item['acquisition'],'ref':REF,'URL':s['display_url'],'tree_leaf':leaf,**g,
   'semantic_scope':('fresh full' if item['name'] in full_names else
     'metadata projection / exact version comparison; no additional full semantic reading'),
   'ranges':[[1,g['LF']]] if item['name'] in full_names else []})
assert sum(x['LF'] for x in sources if x['name'] in full_names)==852

cm=json.loads((OUT/'sources/AQ-identities.json').read_bytes())
qm=json.loads((OUT/'sources/OT-identities.json').read_bytes())
am=json.loads((OUT/'sources/OT-author-v2-metadata.json').read_bytes())
maps=[]
for label,meta,key,raw in [('AQ',cm,'canonical_maps','AQ-raw'),('OT',qm,'canonical_exact_maps','OT-raw-v2')]:
 c=(OUT/f'sources/{label}.md').read_bytes();r=(OUT/f'sources/{raw}.md').read_bytes()
 m=meta[key][0];prefix=m['prefix_exact'].encode()
 assert c==prefix+r and c[len(prefix):]==r
 assert prefix.count(b'\n')==2
 check(c,m['target_identity']);check(r,m['source_identity'])
 rr=next(x for x in sources if x['name']==label+'-review')
 assert meta[key][1]['source_blob']==rr['git_blob']
 maps.append({'canonical':label,'raw':raw,'prefix_exact':m['prefix_exact'],
  'prefix_identity':ident(prefix),'forward_exact':True,'reverse_exact':True,
  'review_is_exact_archived_blob':rr['git_blob']})
v1=(OUT/'sources/OT-raw-v1.md').read_text();v2=(OUT/'sources/OT-raw-v2.md').read_text()
f=v1
for m in am['literal_map']['items']:
 assert f.count(m['before'])==1,m['id']
 f=f.replace(m['before'],m['after'],1)
assert f==v2
r=v2
for m in reversed(am['literal_map']['items']):
 assert r.count(m['after'])==1,m['id']
 r=r.replace(m['after'],m['before'],1)
assert r==v1
displays1=re.findall(r'\\\[.*?\\\]',v1,re.S);displays2=re.findall(r'\\\[.*?\\\]',v2,re.S)
assert len(displays1)==19 and displays1==displays2
start='## 1. Finite objects and the original law';end='To distinguish the gain from'
core1=v1[v1.index(start):v1.index(end)];core2=v2[v2.index(start):v2.index(end)]
assert core1==core2
check(core1.encode(),am['protection']['protected_core_identity'])
projection={'canonical_maps':maps,'QBT_A1':am['issue'],'QBT_literal_items':am['literal_map']['items'],
 'QBT_map_checks':{'forward_exact':True,'reverse_exact':True,'displays_unchanged':19,
   'mathematical_core':ident(core1.encode())},
 'QBT_adoption':qm['new_adoption'],'QBT_source_scope_conclusions':am['source_scope_conclusions'],
 'CMT_adoption':cm['adoption'],'CMT_review_independence':cm['actual_reviewer_scope']['independence'],
 'scope_warning':'These are semantic projections of published ledgers, not inherited personal reading or proof votes.'}
dump('version-and-scope-projection.json',projection)

old=BASE/'own127-proper-q-overlap-intake';fb=(old/'freeze.json').read_bytes();of=json.loads(fb)
qom=(old/'sources/author-main.md').read_bytes()
qr=next(x for x in of['objects'] if x['path']=='sources/author-main.md')
check(qom,qr)
assert ident(qom)['git_blob']=='32134d085b28584984f1b945fc4e36097daa043b'
write('context/QOM.md',qom);write('bindings/QOM-intake-freeze.json',fb)
sources.append({'name':'QOM','local':'context/QOM.md','source_path':str(old/'sources/author-main.md'),
 'ref':of['ref'],'binding':'bindings/QOM-intake-freeze.json',**ident(qom),
 'semantic_scope':'fresh full','ranges':[[1,190]]})
assert (old/'sources/author-main.md').read_bytes()==qom and (old/'freeze.json').read_bytes()==fb
dump('source-identities.json',{'ref':REF,'tree':TREE,'snapshot_path':str(snapshot_path),
 'snapshot_identity':ident(snapshot_bytes),'snapshot_leaf_count':len(leaves),
 'sources':sources,'new_complete_reviews':0,'new_ancestor_votes':0,
 'fresh_full_LF':1042,'core_six_new_bodies_LF':852,'old_QOM_fresh_full_LF':190,
 'version_raw_overlap_not_added_LF':474,
 'unread_ancestor_scope':'No fresh full CQT/FE/CRB/RUI/SB/IM or primary; existing main/review source assertions retained with that limitation.',
 'actors':'Source-thread root/NI names are not identified with present thread agents.',
 'late_arrival':'No source inserted retroactively into NPF/SNC/SRP frozen premises.'})
dump('execution.json',{'fixed_GET_success':12,'fixed_GET_failure':0,
 'self_written_uv_metadata_success':5,'self_written_uv_metadata_failure':0,
 'metadata_stages':['tree path projection','operator-path projection','GET identity and ledger keys',
  'A1 literal/source-role projection','final exact maps and freeze'],
 'mathematical_programs':0,'received_helper_execution':0,'new_primary':0,
 'failed_reads':0,'unrecovered_truncations':0,'repository_writes':0,'remote_writes':0,
 'forbidden_bodies_read':False,'new_review_votes':0,
 'separate_NPF_review':'A separate formally handed-off NPF review was completed between acquisition and this full semantic reading; neither task inherits the other as a premise.'})
objects=[{'path':str(p.relative_to(OUT)),**ident(p.read_bytes())} for p in sorted(OUT.rglob('*')) if p.is_file()]
dump('freeze.json',{'status':'frozen bounded source intake; zero new mathematical review votes',
 'ref':REF,'tree':TREE,'bound_count':len(objects),'objects':objects})
for x in objects:check((OUT/x['path']).read_bytes(),x)
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'main':ident((OUT/'intake.md').read_bytes()),
 'freeze':ident((OUT/'freeze.json').read_bytes()),'reading_full_LF':1042},indent=2))
