"""Reviewer-owned identity/copy/freeze bookkeeping. No mathematical evaluation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
AUTHOR = BASE/'posterior-hessian-continuation'
PREP = BASE/'posterior-hessian-review/source-preparation'
OUT = BASE/'posterior-hessian-continuation-review'

def ident(data):
    return {'bytes':len(data), 'LF':data.count(b'\n'), 'CR':data.count(b'\r'),
            'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def put(rel, data):
    target=OUT/rel
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        assert target.read_bytes()==data, f'existing reviewer object differs: {rel}'
    else:
        target.write_bytes(data)

def preserve_packet(source, target, expected_freeze_sha):
    fb=(source/'freeze.json').read_bytes()
    assert ident(fb)['sha256']==expected_freeze_sha
    freeze=json.loads(fb)
    expected={'freeze.json'}
    verified=[]
    for obj in freeze['objects']:
        rel=obj['path']
        assert not Path(rel).is_absolute() and '..' not in Path(rel).parts
        data=(source/rel).read_bytes()
        actual=ident(data)
        for key in actual:
            assert actual[key]==obj[key], (rel,key)
        expected.add(rel)
        put(str(Path(target)/rel),data)
        verified.append({'path':rel,**actual})
    actual_paths={str(p.relative_to(source)) for p in source.rglob('*') if p.is_file()}
    assert actual_paths==expected, (source, actual_paths^expected)
    put(str(Path(target)/'freeze.json'),fb)
    return {'source':str(source), 'copy':target, 'freeze':ident(fb),
            'bound_objects_verified':len(verified), 'total_files_preserved':len(expected),
            'objects':verified}

author=preserve_packet(AUTHOR,'author-packet',
 'e5bcad8ddbe899c9eb078cb591f07698d5cf11e93806249d30e334a11fca42ca')
prep=preserve_packet(PREP,'source-preparation',
 'c9bde7d8d8dbd791edf0a0d2d3261d1994bae6a004b153115f758bfad41e895c')
assert author['bound_objects_verified']==19 and author['total_files_preserved']==20
assert prep['bound_objects_verified']==18 and prep['total_files_preserved']==19
main=ident((AUTHOR/'all-strength-raw-hessian-via-innovations.md').read_bytes())
assert main['sha256']=='477b8c99a1fd291dcf8ce47311d298c621587ac685204bcb4b134bfce04e231e'
assert main['git_blob']=='27abea27cef30988eb1aad055a1e213b0ea0e4af'
overlaps=[]
for a,p in [
 ('sources/RH.md','sources/RH.md'),
 ('sources/PAT.md','sources/PAT.md'),
 ('sources/PAT-review.md','sources/PAT-review.md'),
 ('sources/WS.md','sources/WS.md'),
 ('sources/CM/complete-moving-posterior-budget.md','sources/CM.md'),
 ('sources/CM/review-complete-moving-posterior-budget.md','sources/CM-review.md')]:
    assert (AUTHOR/a).read_bytes()==(PREP/p).read_bytes()
    overlaps.append({'author':a,'preparation':p,'whole_bytes_equal':True})

full = [
 ('source-preparation/sources/RH.md',232),
 ('source-preparation/sources/RH-review.md',205),
 ('source-preparation/sources/PAT.md',262),
 ('source-preparation/sources/PAT-review.md',289),
 ('source-preparation/sources/WS.md',210),
 ('source-preparation/sources/WS-review.md',104),
 ('source-preparation/sources/CM.md',320),
 ('source-preparation/sources/CM-review.md',307),
 ('author-packet/sources/PFT.md',288),
 ('author-packet/sources/PFT-review.md',219)]
selected=[('author-packet/sources/GLM.md',185),('author-packet/sources/LG.md',170)]
scope={'candidate':{'path':'author-packet/all-strength-raw-hessian-via-innovations.md',
                    'complete_LF':[[1,257]],'scope':'AH1–20 and all intervening prose'},
       'fresh_complete_sources':[{'path':p,'read_LF_inclusive':[[1,n]],
                                  **ident((OUT/p).read_bytes())} for p,n in full],
       'fresh_selected_sources':[{'path':p,'read_LF_inclusive':[[1,n]],
                                  'not_freshly_read_LF_inclusive':[[n+1,ident((OUT/p).read_bytes())['LF']]],
                                  **ident((OUT/p).read_bytes())} for p,n in selected],
       'fresh_complete_source_objects':len(full),
       'fresh_complete_source_LF':sum(n for _,n in full),
       'fresh_selected_source_LF':sum(n for _,n in selected),
       'fresh_source_distinct_LF':sum(n for _,n in full+selected),
       'candidate_auxiliary_complete_read':[
         {'path':'author-packet/review-request.md','LF':21},
         {'path':'author-packet/author-check-and-execution.md','LF':24},
         {'path':'author-packet/execution-ledger.json','LF':28},
         {'path':'author-packet/sources-and-scope.json','LF':293},
         {'path':'author-packet/freeze.json','LF':165}],
       'identity_bound_but_not_semantically_read':['author-packet/sources/CM/batch-27.md',
          'author-packet/cm-acquisition.json', 'author-packet/bind_sources.py','author-packet/freeze_packet.py'],
       'deep_ancestor_scope':'No fresh complete UT/DO/SHF/HC or DSS primary-paper audit; prior RH primary scope retained.',
       'PAT_raw_duplicate_LF_not_recounted':547,
       'source_preparation_timing':'Eight full source bodies read before candidate freeze notice; notice arrived during preparation packet assembly; candidate main/request/ledger first read only after preparation freeze.',
       'roles':'Prior RH/RG/BS reviewer; SFN/DH/IF and native-history author; UG coauthor; DG author; no AH construction, repair or proof contribution.',
       'mathematical_program_runs':0,'source_helper_executions':0,'new_ancestor_review_votes':0}
assert scope['fresh_source_distinct_LF']==2791
put('read-scope.json',(json.dumps(scope,ensure_ascii=False,indent=2)+'\n').encode())
evidence={'created_utc':datetime.now(timezone.utc).isoformat(), 'author_packet':author,
          'source_preparation':prep, 'duplicate_source_checks':overlaps,
          'all_copied_bytes_unchanged':True,
          'author_programs_executed':False,'new_remote_acquisitions':0,
          'math_programs':0,'metadata_only_python':True,
          'review_outcome':'PASS','mandatory_mathematical_amendments':0,
          'mandatory_scope_amendments':0,'new_AH_review_votes':1,'new_ancestor_votes':0}
put('identity-evidence.json',(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n').encode())
objects=[]
for path in sorted(OUT.rglob('*')):
    if path.is_file() and path != OUT/'freeze.json':
        objects.append({'path':str(path.relative_to(OUT)),**ident(path.read_bytes())})
freeze={'unit':'Ising 3.3.3','label':'Complete AH-v1 nonauthor review',
        'created_utc':datetime.now(timezone.utc).isoformat(),
        'reviewer':'foundation_audit','author':'transport_review','verdict':'PASS',
        'mandatory_mathematical_amendments':0,'mandatory_scope_or_provenance_amendments':0,
        'review_main':'review-all-strength-raw-hessian-via-innovations.md',
        'candidate':main,'author_freeze':author['freeze'],
        'new_independent_AH_review_votes':1,'new_ancestor_review_votes':0,
        'mathematical_program_runs':0,'received_helper_executions':0,
        'fresh_complete_source_LF':2436,'fresh_selected_source_LF':355,
        'fresh_source_distinct_LF':2791,'all_author_files_preserved':20,
        'source_preparation_files_preserved':19,
        'bound_object_count':len(objects),'total_files_including_freeze':len(objects)+1,
        'objects':objects}
put('freeze.json',(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps({'review':ident((OUT/freeze['review_main']).read_bytes()),
                  'freeze':ident((OUT/'freeze.json').read_bytes()),
                  'bound_objects':len(objects),'total_files':len(objects)+1,
                  'author_originals_unchanged':all((AUTHOR/o['path']).read_bytes()==(OUT/'author-packet'/o['path']).read_bytes() for o in author['objects'])},indent=2))
