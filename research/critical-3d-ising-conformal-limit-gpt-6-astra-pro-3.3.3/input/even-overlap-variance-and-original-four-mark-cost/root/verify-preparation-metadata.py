"""Root-owned source preparation reception; byte and JSON relations only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import base64

ROOT=Path('/workspace/scratch/028fc82c1e64')
PREP=ROOT/'oct11-source-response-route/even-overlap-review-preparation'
BFV=ROOT/'oct11-source-response-route/bfv-review'
OUT=ROOT/'oct11-root-continuation/eiv-root-intake/preparation-verification.json'
KEYS=('bytes','LF','CR','final_LF','sha256','git_blob')

def ident_bytes(b):
    b.decode('utf-8')
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'final_LF':b.endswith(b'\n'),'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def ident(p):
    return ident_bytes(Path(p).read_bytes())

def readj(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

def check(p,r):
    actual=ident(p)
    assert all(actual[k]==r[k] for k in KEYS), ('identity mismatch',str(p))
    return {'path':str(Path(p).resolve()),'identity':actual,'differences':0}

assert not OUT.exists(), 'Refuse to overwrite previous preparation verification'
freeze=PREP/'preparation-freeze.json'
assert ident(freeze)['sha256']=='8c11873206bef8cdc3bb9d92014ccee1bc91ae970abff1860c53bd37999eb6ec'
f=readj(freeze)
assert len(f['bound_objects'])==66
bindings=[check(r['path'],r) for r in f['bound_objects']]
resident={r['path'] for r in f['bound_objects'] if r['location']=='resident'}|{str(freeze)}
assert {str(p) for p in PREP.rglob('*') if p.is_file()}==resident and len(resident)==51
scope=readj(PREP/'source-scope.json')
canonical=[check(r['path'],r) for r in scope['records']]
assert len(canonical)==28
locator_count=0
for row in scope['records']:
    if 'fixed_locator' in row:
        assert ident(row['path'])['git_blob']==row['fixed_locator']['blob']
        assert row['fixed_ref']=='10ca00b79a25321da9d5e850f9a72963e11e7dde'
        locator_count+=1
assert locator_count==18
decodes=[]
for name in ('source-intake-stage1.json','source-intake-stage2.json'):
    for r in readj(PREP/name)['records']:
        response=readj(PREP/r['tool_response_path'])
        assert response['request']==r['request']
        check(PREP/r['tool_response_path'],r['tool_response_identity'])
        s=response['result']['structuredContent']
        assert s['encoding']=='base64' and not response['result']['isError']
        b=base64.b64decode(s['content'])
        assert b==(PREP/r['source_path']).read_bytes()
        assert s['sha']==ident_bytes(b)['git_blob']==r['expected_blob']
        check(PREP/r['source_path'],r)
        decodes.append({'key':r['key'],'path':r['source_path'],'blob':s['sha'],'differences':0})
assert len(decodes)==12
reuse=readj(PREP/'reuse-and-source-verification.json')
bfv_freeze=BFV/'review-freeze.json'
check(bfv_freeze,reuse['own_BFV_freeze_identity'])
bmap={r['path']:r for r in readj(bfv_freeze)['bound_objects']}
oldscope=readj(BFV/'final-source-object-coverage.json')['records']
relations=[]
copies=[]
scope_equal=[]
for r in reuse['same_reader_reused_source_pairs']+reuse['rule_and_problem_copies']:
    check(r['original_path'],r)
    check(PREP/r['source_path'],r)
    assert Path(r['original_path']).read_bytes()==(PREP/r['source_path']).read_bytes()
    assert r['own_BFV_freeze_member']==bmap[r['original_path']]
    relations.append(r['original_path'])
    copies.append({'original':r['original_path'],'copy':str(PREP/r['source_path']),'differences':0})
    if 'own_BFV_scope_record' in r:
        assert r['own_BFV_scope_record']==oldscope[r['own_BFV_scope_record_index_zero_based']]
        scope_equal.append(r['key'])
for r in reuse['same_reader_BFV_evidence_locations']:
    check(r['path'],r)
    if not r.get('freeze_itself'):
        assert r['own_BFV_freeze_member']==bmap[r['path']]
        relations.append(r['path'])
assert len(relations)==14 and len(scope_equal)==6 and len(copies)==8
locator=readj(PREP/'locator-reception.json')
assert Path(locator['original_path']).read_bytes()==(PREP/'received-old-source-locators.json').read_bytes()
copies.append({'original':locator['original_path'],'copy':str(PREP/'received-old-source-locators.json'),'differences':0})
external=[check(r['path'],r) for r in readj(PREP/'pre-freeze-verification.json')['external_locations']]
assert len(external)==16 and len(copies)==9
sui=ident_bytes(b''.join((PREP/'sources/SUI.md').read_bytes().splitlines(keepends=True)[2:]))
assert sui==reuse['SUI_current_to_reviewed_historical_relation']['remainder_identity']
out={'kind':'Root actual EIV candidate-before-review source preparation reception',
     'actor':'/root','checked_utc':datetime.now(timezone.utc).isoformat(),'freeze_identity':ident(freeze),
     'binding_checks':bindings,'canonical_checks':canonical,'decoded_response_checks':decodes,
     'original_copy_checks':copies,'BFV_explicit_direct_members':relations,'same_reader_full_record_equalities':scope_equal,
     'BFV_freeze_identity':ident(bfv_freeze),'external_checks':external,'SUI_exact_historical_body':sui,
     'direct_preparation_bindings':66,'exact_resident_files_with_freeze':51,'canonical_records':28,
     'fixed_source_locators':18,'actual_saved_tool_response_decodes':12,'original_copy_pairs':9,
     'same_reader_scope_record_projection_count':6,'BFV_selected_direct_member_count':14,
     'BFV_freeze_itself_count':1,'external_count':16,'differences':0,
     'BFV_194_or_deeper_checks_reexecuted':False,'root_reuse_of_other_readers_semantic_history':False,
     'new_EIV_review_vote':0,'new_ancestor_votes':0,'metadata_not_mathematics':True,
     'root_this_preparation_intake_UV_calls':1,'root_this_preparation_intake_UV_failures':0,
     'root_this_preparation_intake_display_clips':0,'received_helper_execution_import_source':0,
     'mathematical_programs':0,'new_primary_GET_by_program':0,'remote_or_peer_writes':0,'original_problem':'OPEN'}
OUT.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'output':str(OUT),'identity':ident(OUT),'bindings':66,'fileset':51,'canonical':28,
                  'locators':18,'decodes':12,'copies':9,'old_scope_projections':6,
                  'old_selected_members':14,'old_freeze_itself':1,'external':16,'differences':0},ensure_ascii=False))
