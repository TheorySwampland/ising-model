from pathlib import Path
import hashlib,json
from datetime import datetime,timezone

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'odd-trial-geometry-continuation-review'
def identity(data):
    return {'bytes':len(data),'LF':data.count(b'\n'),'CR':data.count(b'\r'),
            'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}
def dump(path,obj):
    assert not path.exists(),str(path)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def verify(directory,expected):
    freeze_data=(directory/'freeze.json').read_bytes()
    assert identity(freeze_data)['sha256']==expected
    freeze=json.loads(freeze_data)
    objs=freeze['objects']; assert len(objs)==freeze['bound_count']
    assert freeze['packet_count']==len(objs)+1
    paths={x['path'] for x in objs}|{'freeze.json'}
    assert paths=={str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file()}
    for obj in objs:
        ident=identity((directory/obj['path']).read_bytes())
        for k,v in ident.items(): assert obj[k]==v,(obj['path'],k)
    return freeze,paths

specs=[
 ('author-packet','sliced-odd-trial-amplitude-followup','1c716c7bc2b3023e2b27e763908f9f26b52103bfa7468875ce315097d80d6f8a'),
 ('independent-preparation','odd-trial-geometry-review/source-preparation','49943f1f9b2b2c5473548890c52d9d90789bfc7fb976d3746b6113a8f14142a9')]
packets=[]
for target,source,sha in specs:
    origin=BASE/source
    freeze,paths=verify(origin,sha)
    for relative in sorted(paths):
        dest=OUT/target/relative
        assert not dest.exists(),str(dest)
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes((origin/relative).read_bytes())
    packets.append({'origin':str(origin),'copy':target,'freeze_sha256':sha,'files':len(paths)})

author=BASE/specs[0][1]
prep=BASE/specs[1][1]
snapshot=json.loads((BASE/'space-root-moments-cas-parent-2.json').read_text())
assert snapshot['head']=='26cf718ba10c3d7a97f0281d861892d960b69654'
assert snapshot['tree']['sha']=='9cf8e96b7b56bc36bdf8d0a7d9349766cc82cef3'
assert snapshot['tree']['truncated'] is False
leafmap={x['path']:x for x in snapshot['tree']['tree'] if x['type']=='blob'}
sourceledger=json.loads((author/'source-ledger.json').read_text())
sources=[]
for source in sourceledger['records']:
    current=identity((author/source['copy']).read_bytes())
    for k,v in current.items(): assert source[k]==v,(source['key'],k)
    for path in source['tree_matching_paths']:
        leaf=leafmap[path]
        assert leaf['sha']==current['git_blob'] and leaf['size']==current['bytes']
    sources.append({'key':source['key'],'path':'author-packet/'+source['copy'],**current,
                    'fixed_ref':snapshot['head'],'true_tree':snapshot['tree']['sha'],
                    'matched_paths':source['tree_matching_paths']})
shared={'OT':'OT','ST':'ST','P40-review':'OT-review','CGP':'CGP','CGP-review':'CGP-review',
        'WS':'WS','WS-review':'WS-review','problem':'problem'}
for a,b in shared.items():
    assert (author/'sources'/f'{a}.md').read_bytes()==(prep/'sources'/f'{b}.md').read_bytes()

dump(OUT/'review-reading-and-scope.json',{
 'reviewer':'/root/foundation_audit','candidate_complete_LF':171,
 'candidate_access':'Only after independent preparation freeze49943f1f... and formal handoff.',
 'independent_preparation':{'freeze_sha256':specs[1][2],'fresh_full_LF':1195,'fresh_selected_LF':341,'distinct_LF':1536},
 'after_handoff_sources':[
  {'key':'ST','ranges':[[1,122],[180,241]],'new_distinct_LF':0},
  {'key':'CGP','ranges':[[1,92]],'new_distinct_LF':0},
  {'key':'CT','ranges':[[1,243]],'scope':'full','new_distinct_LF':243},
  {'key':'CT-review','ranges':[[1,127],[256,296]],'scope':'selected current law/normalization/escape/finalscope','new_distinct_LF':168}],
 'after_handoff_source_reading_LF':687,'after_handoff_new_distinct_LF':411,
 'combined_distinct_old_source_LF':1947,
 'administrative':'Main171 and full request, author ledger17, source/execution ledgers and root coauthor-reading record read.',
 'not_claimed':['Fresh whole CT-review296','Fresh PCC384 or PCC-review137','Semantic reading of all archived author context notes','Fresh primary ADC/current-policy/exhaustion audit'],
 'sources':sources,'new_ancestor_review_votes':0,'mathematical_programs':0})
dump(OUT/'identity-and-independence-evidence.json',{
 'verified_packets':packets,'source_count_verified':len(sources),'shared_exact_sources':shared,
 'candidate_identity':identity((author/'actual-inverse-cost-of-the-sliced-odd-trial.md').read_bytes()),
 'authors':['/root','/root/transport_review'],'reviewer':'/root/foundation_audit',
 'prior_roles':['DG/UG and actual-history geometry ancestor authorship','AE/NQ/BW authorship','NC coauthorship','FUI/RM earlier reviews'],
 'new_candidate_contributions':False,'repairs_suggested':0,'candidate_read_before_preparation':False,
 'snapshot_reused':identity((BASE/'space-root-moments-cas-parent-2.json').read_bytes()),
 'fresh_remote_GETs':0,'all_original_author_and_preparation_objects_unchanged':True})
dump(OUT/'execution-receipt.json',{
 'metadata_python_successful_runs':1,
 'command':'uv run --no-project python odd-trial-geometry-continuation-review/freeze-review-metadata.py',
 'mathematical_programs':0,'received_helpers_executed':0,'new_review_votes':1,'ancestor_votes':0,
 'repo_or_remote_mutations':0,'external_posts':0,
 'read_only_filename_failure':'One cat command named absent sources-and-scope.json and contributions-and-execution.md; exact listed source-ledger/author-ledger then read.',
 'verdict':'PASS','mandatory_changes':0})
for _,source,sha in specs:verify(BASE/source,sha)
objs=[{'path':str(p.relative_to(OUT)),**identity(p.read_bytes())} for p in sorted(OUT.rglob('*')) if p.is_file()]
dump(OUT/'freeze.json',{
 'schema':'STA-v1-complete-nonauthor-review','unit':'Ising 3.3.3','reviewer':'/root/foundation_audit',
 'frozen_at':datetime.now(timezone.utc).isoformat(),'verdict':'PASS','mandatory_changes':0,
 'author_main':identity((author/'actual-inverse-cost-of-the-sliced-odd-trial.md').read_bytes()),
 'author_freeze_sha256':specs[0][2],'independent_preparation_freeze_sha256':specs[1][2],
 'new_review_votes':1,'ancestor_votes':0,'mathematical_programs':0,'received_helpers_executed':0,
 'bound_count':len(objs),'packet_count':len(objs)+1,'objects':objs})
verify(OUT,identity((OUT/'freeze.json').read_bytes())['sha256'])
print(json.dumps({'review':identity((OUT/'review-actual-inverse-cost-of-the-sliced-odd-trial.md').read_bytes()),
                  'freeze':identity((OUT/'freeze.json').read_bytes()),'packet_count':len(objs)+1,'bound_count':len(objs),'verdict':'PASS'},indent=2))
