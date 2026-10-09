from pathlib import Path
import hashlib, json, re
from datetime import datetime, timezone

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'signed-source-extension-continuation-review'

def identity(data):
    return {'bytes':len(data),'LF':data.count(b'\n'),'CR':data.count(b'\r'),
            'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def dump(path,obj):
    assert not path.exists(), str(path)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

def verify_packet(directory, freeze_sha):
    freeze_bytes=(directory/'freeze.json').read_bytes()
    assert identity(freeze_bytes)['sha256']==freeze_sha
    freeze=json.loads(freeze_bytes)
    objects=freeze['objects']
    assert len(objects)==freeze['bound_count']
    assert len(objects)+1==freeze['packet_count']
    paths={x['path'] for x in objects}|{'freeze.json'}
    assert paths=={str(x.relative_to(directory)) for x in directory.rglob('*') if x.is_file()}
    for obj in objects:
        actual=identity((directory/obj['path']).read_bytes())
        for k,v in actual.items(): assert obj[k]==v,(directory,obj['path'],k)
    return freeze, paths

specs=[
 ('author-v1','signed-source-extension-followup','558ef9dd5f853c7a30b29fc6a2b45f8e181747b652bf7e9be91ddd0adb8b08e5'),
 ('author-v2','signed-source-extension-followup-v2','3a3e7f935c6df3f5088f2aec718682f3c56f8886d5da7dc80e63e21db43be9ef'),
 ('independent-preparation','signed-source-extension-review/source-preparation','3b8c5986d4c2e0fce9f0b65c438e7b4974e216ffda1c4016252f5bfe1512861a')]
packets=[]
for target,source,sha in specs:
    origin=BASE/source
    freeze,paths=verify_packet(origin,sha)
    for relative in sorted(paths):
        destination=OUT/target/relative
        assert not destination.exists(),str(destination)
        destination.parent.mkdir(parents=True,exist_ok=True)
        destination.write_bytes((origin/relative).read_bytes())
    packets.append({'source':str(origin),'copy':target,'freeze_sha256':sha,'files':len(paths)})

name='signed-source-budgets-and-countable-observers.md'
v1=(BASE/specs[0][1]/name).read_text()
v2=(BASE/specs[1][1]/name).read_text()
tokens=re.findall(r'(?<!\\)\b(q?quad)\b',v1)
assert tokens.count('quad')==7 and tokens.count('qquad')==9
mapped=re.sub(r'(?<!\\)\b(q?quad)\b',lambda m:'\\'+m.group(1),v1)
assert mapped.count('EB_o^2,EA^2')==1
mapped=mapped.replace('EB_o^2,EA^2',r'EB_o^2\,EA^2')
assert mapped.count('SX-v1')==1
mapped=mapped.replace('SX-v1','SX-v2')
assert mapped==v2
assert len(v1.splitlines())==len(v2.splitlines())==228
changed=[i for i,(a,b) in enumerate(zip(v1.splitlines(),v2.splitlines()),1) if a!=b]
assert len(changed)==15
correction=json.loads((BASE/specs[1][1]/'correction.json').read_text())
assert [x['line'] for x in correction['changed_lines']]==changed

author=BASE/specs[0][1]
ledger=json.loads((author/'sources-and-scope.json').read_text())
source_checks=[]
for source in ledger['sources']:
    current=identity((author/source['path']).read_bytes())
    assert current=={k:source[k] for k in current}
    binding=json.loads((author/source['binding']).read_text())
    if 'binding_member' in source:
        old=next(x for x in binding['objects'] if x['path']==source['binding_member'])
        assert current=={k:old[k] for k in current}
    else:
        old=next(x for x in binding['selected_leaves'] if x['path']==source['repository_path'])
        assert old['sha']==current['git_blob'] and old['size']==current['bytes']
        assert binding['head']==source['fixed_ref']
        assert binding['true_tree']==source['true_tree']
    source_checks.append({'key':source['key'],'path':'author-v1/'+source['path'],**current,'old_binding_checked':True})

prep=BASE/specs[2][1]
shared=['SWQ','SWQ-review','FUI','FUI-review','NQ','NQ-review']
for key in shared:
    assert (prep/'sources'/f'{key}.md').read_bytes()==(author/'sources'/f'{key}.md').read_bytes()

read_scope={
 'independent_preparation_freeze':specs[2][2],
 'preparation_totals':{'fresh_full_LF':597,'fresh_selected_LF':317,'retained_disjoint_LF':760,'distinct_LF':1674},
 'fresh_after_handoff':[
  {'key':'SWQ','ranges':[[1,327]],'scope':'full'},
  {'key':'SWQ-review','ranges':[[1,153]],'scope':'full'},
  {'key':'FUI','ranges':[[1,186]],'scope':'full; truncated combined display completed by reopening110–186'},
  {'key':'BW','ranges':[[1,211]],'scope':'full; own prior authorship disclosed'},
  {'key':'BW-review','ranges':[[1,100]],'scope':'full'},
  {'key':'LP','ranges':[[130,178]],'scope':'selected attribution'},
  {'key':'SM','ranges':[[72,135]],'scope':'selected attribution'},
  {'key':'SM-review','ranges':[[82,112]],'scope':'selected attribution'}],
 'fresh_after_handoff_full_LF':977,'fresh_after_handoff_selected_LF':144,
 'combined_distinct_old_source_LF':2129,
 'candidate':{'v1_full_LF':228,'v2': 'complete proof inherited by exact checked display-only equality; all15 changed lines and full105LF diff read'},
 'identity_only_not_fresh_full_semantics':['SWQ-report','SWQ-audit','unselected LP/SM/SM-review portions'],
 'fresh_primary_paper_reading':0,'remote_GETs':0,'new_ancestor_votes':0,
 'read_only_failure':'One guessed contributions-and-execution.md filename absent; actual author-ledger.md then read.',
 'sources':source_checks}
dump(OUT/'review-reading-and-scope.json',read_scope)
dump(OUT/'identity-and-correction-evidence.json',{
 'verified_original_packets':packets,'author_source_bindings_checked':len(source_checks),
 'shared_preparation_sources_equal':shared,
 'display_mapping':{'quad':7,'qquad':9,'product':1,'version':1,'changed_lines':changed,'no_other_changes':True},
 'adopted_main':identity(v2.encode()),'v1_original':identity(v1.encode()),
 'independence':'No SX proof received before independent preparation; prior BW/NQ/AE author, NC coauthor and FUI reviewer disclosed. New feedback was display-only.',
 'mathematical_programs':0,'received_helpers_executed':0})
dump(OUT/'execution-receipt.json',{
 'metadata_python_successful_runs':1,
 'command':'uv run --no-project python signed-source-extension-continuation-review/freeze-review-metadata.py',
 'mathematical_programs':0,'received_helpers_executed':0,'repo_mutations':0,'remote_mutations':0,
 'new_successor_review_votes':1,'new_ancestor_review_votes':0,
 'mathematical_or_scope_corrections':0,'resolved_display_correction_classes':1,'outstanding_requirements':0})
for _,source,sha in specs: verify_packet(BASE/source,sha)
objects=[]
for path in sorted(OUT.rglob('*')):
    if path.is_file(): objects.append({'path':str(path.relative_to(OUT)),**identity(path.read_bytes())})
freeze={'schema':'SX-v2-complete-nonauthor-review-v1','reviewer':'/root/foundation_audit','status':'PASS',
        'frozen_at':datetime.now(timezone.utc).isoformat(),'unit':'Ising 3.3.3',
        'adopted_author_v2_main':identity(v2.encode()),'adopted_author_v2_freeze':specs[1][2],
        'mandatory_outstanding':0,'mathematical_programs':0,'received_helpers_executed':0,
        'new_review_votes':1,'new_ancestor_votes':0,'bound_count':len(objects),'packet_count':len(objects)+1,'objects':objects}
dump(OUT/'freeze.json',freeze)
verify_packet(OUT,identity((OUT/'freeze.json').read_bytes())['sha256'])
review=OUT/'review-signed-source-budgets-and-countable-observers.md'
print(json.dumps({'review':identity(review.read_bytes()),'freeze':identity((OUT/'freeze.json').read_bytes()),
                  'bound_count':len(objects),'packet_count':len(objects)+1,'status':'PASS'},indent=2))
