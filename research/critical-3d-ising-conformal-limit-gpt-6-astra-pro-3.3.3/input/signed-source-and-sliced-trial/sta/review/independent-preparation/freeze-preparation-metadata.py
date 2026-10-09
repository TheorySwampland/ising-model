from pathlib import Path
import hashlib,json
from datetime import datetime,timezone

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'odd-trial-geometry-review/source-preparation'
def identity(data):
    return {'bytes':len(data),'LF':data.count(b'\n'),'CR':data.count(b'\r'),
            'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}
def dump(path,obj):
    assert not path.exists(),str(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def copy(source,dest):
    data=(BASE/source).read_bytes(); p=OUT/dest
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    return identity(data)

snapshot_path=BASE/'space-root-moments-cas-parent-2.json'
snap=json.loads(snapshot_path.read_text())
assert snap['head']=='26cf718ba10c3d7a97f0281d861892d960b69654'
tree=snap['tree']
assert tree['sha']=='9cf8e96b7b56bc36bdf8d0a7d9349766cc82cef3'
assert tree['truncated'] is False
leaves=tree['tree']

# Only named old-source strings and their old bindings are touched.
catalog=[
 ('OT','physical-odd-overlap-interface/sources/OT.md','837f4845787215ccf215f75197dcba62cf430355',[[1,154]],'full'),
 ('ST','physical-odd-overlap-interface/sources/ST.md','b15119d78cae0bbdbe9e83a4c6b9d266a834f306',[[1,251]],'full'),
 ('OT-review','physical-odd-overlap-interface/sources/OT-review.md','b3299a9dcd0beb3d72abb0cb6234b8e9eb8892f3',[[1,200]],'full'),
 ('CGP','own111-completed-geometry-intake/sources/CGP.md','a5116d8553b2e352dd39ca33c15f71061facf322',[[1,218]],'full'),
 ('CGP-review','own111-completed-geometry-intake/sources/CGP-review.md','dd4983647069a4d000ce58100656c812ae699a85',[[1,143]],'full'),
 ('CGP-intake','own111-completed-geometry-intake/intake.md',None,[[1,107]],'full bounded intake, not inherited reading'),
 ('WS','bounded-window-ui-review/source-preparation/sources/WS.md','fe3991afd1fad7ddba8c4eff7e912d1d83a79382',[[1,103]],'selected'),
 ('WS-review','bounded-window-ui-review/source-preparation/sources/WS-review.md','5d5f26b4888198b33ea606084bac9029806ce942',[[1,104]],'full'),
 ('problem','ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/problem.md','56bf8b6e961c7421f5f71ea4d8a8c44d75250b81',[[1,18]],'full'),
 ('HSA','own111-completed-geometry-intake/comparison-sources/HSA.md','2925c3ec80ec2cdd35d5aef4a9a91c3acfcee4c2',[[1,163]],'selected law comparison'),
 ('RM-v2','own111-completed-geometry-intake/comparison-sources/RM-v2.md','252cbc95d8e63be2d4be6e1d1d18e6759c90f2d8',[[1,75]],'selected law comparison; prior complete reviewer role disclosed')]
sources=[]; bindings=[]
for key,source,blob,ranges,scope in catalog:
    current=copy(source,f'sources/{key}.md')
    if blob: assert current['git_blob']==blob,(key,current)
    item={'key':key,'source_path':str(BASE/source),'path':f'sources/{key}.md',**current,
          'fresh_ranges':ranges,'scope':scope,'fresh_LF':sum(b-a+1 for a,b in ranges)}
    if key not in {'CGP-intake','RM-v2'}:
        matches=[x for x in leaves if x.get('type')=='blob' and x.get('sha')==blob and x.get('size')==current['bytes']]
        assert matches,key
        preferred=[x for x in matches if '/work/' in x['path'] or '/msg/' in x['path'] or x['path'].endswith('/input/problem.md')]
        leaf=min(preferred or matches,key=lambda x:(len(x['path']),x['path']))
        item.update(fixed_ref=snap['head'],true_tree=tree['sha'],repository_path=leaf['path'])
        bindings.append(leaf)
    sources.append(item)

for key in ['OT','ST','OT-review']:
    origin=BASE/f'physical-odd-overlap-interface/responses/{key}.json'
    response=json.loads(origin.read_text())['structuredContent']
    actual=(OUT/f'sources/{key}.md').read_bytes()
    assert response['content'].encode()==actual
    assert response['sha']==identity(actual)['git_blob']
    copy(str(origin.relative_to(BASE)),f'responses/{key}.json')

archive='own111-completed-geometry-intake'
for name in ['acquisition-identities.json','version-mapping.json','fixed-snapshot-bindings.json','freeze.json']:
    copy(f'{archive}/{name}',f'bindings/CGP-{name}')
cgpfreeze=json.loads((BASE/archive/'freeze.json').read_text())
for src in [x for x in sources if x['key'] in {'CGP','CGP-review','CGP-intake','HSA','RM-v2'}]:
    local=str(Path(src['source_path']).relative_to(BASE/archive))
    old=next(x for x in cgpfreeze['objects'] if x['path']==local)
    for k,v in identity((OUT/src['path']).read_bytes()).items(): assert old[k]==v

for name in ['CGP111_v1_main.md','CGP111_main.md','CGP111_review.md']:
    copy(f'{archive}/originals/{name}',f'originals/{name}')
copy(f'{archive}/v1-to-v2.diff','originals/CGP-v1-to-v2.diff')
for canonical,raw in [('CGP','CGP111_main.md'),('CGP-review','CGP111_review.md')]:
    lines=(OUT/f'sources/{canonical}.md').read_bytes().splitlines(keepends=True)
    assert b''.join(lines[:2]+lines[4:])==(OUT/f'originals/{raw}').read_bytes()
copy('proper-q-root-moment-followup-v2/freeze.json','bindings/RM-v2-freeze.json')
rmfreeze=json.loads((BASE/'proper-q-root-moment-followup-v2/freeze.json').read_text())
rm=next(x for x in rmfreeze['objects'] if x['path']=='proper-q-root-mass-second-moment.md')
for k,v in identity((OUT/'sources/RM-v2.md').read_bytes()).items(): assert rm[k]==v

dump(OUT/'bindings/current-fixed-leaves.json',{
 'source_snapshot':str(snapshot_path),'snapshot_identity':identity(snapshot_path.read_bytes()),
 'head':snap['head'],'true_tree':tree['sha'],'tree_truncated':False,'selected_leaves':bindings,
 'acquisition':'existing root snapshot reused, zero new remote GETs'})
full=sum(x['fresh_LF'] for x in sources if x['scope'].startswith('full'))
selected=sum(x['fresh_LF'] for x in sources if not x['scope'].startswith('full'))
assert full==1195 and selected==341,(full,selected)
dump(OUT/'source-identities-and-reading.json',{
 'preparer':'/root/foundation_audit','sources':sources,
 'fresh_full_LF':full,'fresh_selected_LF':selected,'fresh_distinct_LF':full+selected,
 'canonical_raw_double_count':False,'new_primary_reading':False,'candidate_access':False,
 'scope':'No claim of whole SG, HSA, NS, CT, PCC or other hidden ancestor reading from a reviewed citation.'})
dump(OUT/'execution-and-independence.json',{
 'metadata_python_successful_runs':1,
 'command':'uv run --no-project python odd-trial-geometry-review/source-preparation/freeze-preparation-metadata.py',
 'mathematical_programs':0,'received_helpers_executed':0,'remote_GETs':0,
 'repo_mutations':0,'remote_mutations':0,'external_posts':0,'new_review_votes':0,
 'candidate_access':False,'blocked_candidate_path_not_opened':'physical-odd-overlap-interface/research-checkpoint.md',
 'prior_roles':['AE/NQ/BW author','NC coauthor','actual history/geometry ancestor author','FUI/RM complete reviewer'],
 'interruption':'Prepared sources before and after a separately completed SX review; no successor proof received.'})
for key,source,blob,ranges,scope in catalog:
    assert (BASE/source).read_bytes()==(OUT/f'sources/{key}.md').read_bytes()
objects=[{'path':str(p.relative_to(OUT)),**identity(p.read_bytes())} for p in sorted(OUT.rglob('*')) if p.is_file()]
dump(OUT/'freeze.json',{
 'schema':'odd-trial-geometry-independent-source-preparation-v1','unit':'Ising 3.3.3',
 'preparer':'/root/foundation_audit','frozen_at':datetime.now(timezone.utc).isoformat(),
 'status':'FROZEN_BEFORE_CANDIDATE_ACCESS','new_review_votes':0,'mathematical_programs':0,
 'received_helpers_executed':0,'fresh_full_LF':full,'fresh_selected_LF':selected,
 'bound_count':len(objects),'packet_count':len(objects)+1,'objects':objects})
print(json.dumps({'main':identity((OUT/'source-preparation.md').read_bytes()),
                  'freeze':identity((OUT/'freeze.json').read_bytes()),'packet_count':len(objects)+1,'bound_count':len(objects)},indent=2))
