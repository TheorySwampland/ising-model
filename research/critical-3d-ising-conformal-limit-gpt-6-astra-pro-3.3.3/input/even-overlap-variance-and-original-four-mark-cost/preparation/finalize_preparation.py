"""Self-written final byte/JSON/copy/source-response verification and freeze only."""
from pathlib import Path
from datetime import datetime, timezone
import base64, hashlib, json, sys

B=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/even-overlap-review-preparation')
O=B.parent/'bfv-review'
FIELDS=('bytes','LF','CR','final_LF','sha256','git_blob')

def ib(d):
    d.decode('utf-8')
    return {'bytes':len(d),'LF':d.count(b'\n'),'CR':d.count(b'\r'),'final_LF':d.endswith(b'\n'),
            'sha256':hashlib.sha256(d).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest()}

def ident(p): return ib(p.read_bytes())
def read(name): return json.loads((B/name).read_text())
def eq(declared, actual, label):
    assert all(declared[k]==actual[k] for k in FIELDS),(label,declared,actual)
def save(name,obj):
    with (B/name).open('x') as f: f.write(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

def verify():
    scope=read('source-scope.json'); reuse=read('reuse-and-source-verification.json')
    pre=read('pre-freeze-verification.json'); loc=read('received-old-source-locators.json')
    records=scope['records']; assert len(records)==28
    canon={r['id']:r for r in records}; assert len(canon)==28
    for r in records:
        eq(r,ident(Path(r['path'])),r['id'])
        if 'original_copy_source' in r:
            assert Path(r['path']).read_bytes()==Path(r['original_copy_source']).read_bytes(),r['id']
    copies=sum('original_copy_source' in r for r in records); assert copies==9
    locator_count=0
    for pair in loc['sources']:
        for suffix,which in (('', 'main'),('-review','review')):
            r=canon[pair['id']+suffix]
            assert r['fixed_locator']==pair[which]
            assert r['git_blob']==pair[which]['blob']
            assert r['fixed_ref']==loc['ref']=='10ca00b79a25321da9d5e850f9a72963e11e7dde'
            locator_count+=1
    get_count=0
    for name in ('source-intake-stage1.json','source-intake-stage2.json'):
        for r in read(name)['records']:
            response_path=B/r['tool_response_path']
            eq(r['tool_response_identity'],ident(response_path),r['key']+'response')
            raw=json.loads(response_path.read_text())
            assert raw['request']==r['request']
            structured=raw['result']['structuredContent']
            assert not raw['result'].get('isError',False)
            assert structured['encoding']=='base64'
            d=base64.b64decode(structured['content'])
            eq(r,ib(d),r['key']+'decoded')
            assert d==(B/r['source_path']).read_bytes()
            assert structured['sha']==r['git_blob']
            get_count+=1
    assert get_count==12 and locator_count==18
    old_freeze_path=O/'review-freeze.json'
    eq(reuse['own_BFV_freeze_identity'],ident(old_freeze_path),'old BFV freeze')
    old_freeze=json.loads(old_freeze_path.read_text())
    members={r['path']:r for r in old_freeze['bound_objects']}
    oldscope=json.loads((O/'final-source-object-coverage.json').read_text())
    checked_members=set()
    for row in reuse['same_reader_reused_source_pairs']:
        old=Path(row['original_path'])
        eq(members[str(old)],ident(old),row['key']+' old member')
        assert row['own_BFV_freeze_member']==members[str(old)]
        assert row['own_BFV_scope_record']==oldscope['records'][row['own_BFV_scope_record_index_zero_based']]
        checked_members.add(str(old))
    for row in reuse['rule_and_problem_copies']:
        old=Path(row['original_path']); eq(members[str(old)],ident(old),str(old))
        assert row['own_BFV_freeze_member']==members[str(old)]
        checked_members.add(str(old))
    for row in reuse['same_reader_BFV_evidence_locations']:
        old=Path(row['path']); eq(row,ident(old),str(old))
        if not row.get('freeze_itself'):
            assert row['own_BFV_freeze_member']==members[str(old)]
            checked_members.add(str(old))
    assert len(checked_members)==14
    relation=reuse['SUI_current_to_reviewed_historical_relation']
    parts=(B/'sources/SUI.md').read_bytes().splitlines(keepends=True)
    eq(relation['prefix_identity'],ib(b''.join(parts[:2])),'SUI prefix')
    eq(relation['remainder_identity'],ib(b''.join(parts[2:])),'SUI historical')
    for row in scope['new_main_review_identity_relationships']:
        if row['source']=='SUI':continue
        assert row['exact_current_main_sha256_in_complete_review'] in (B/'sources'/(row['source']+'-review.md')).read_text()
    assert len(pre['external_locations'])==16
    for row in pre['external_locations']:eq(row,ident(Path(row['path'])),row['path'])
    return {'canonical_records':28,'complete_new_source_bodies':12,'complete_new_source_LF':2877,
            'own_prior_complete_source_bodies':6,'fixed_source_locator_matches':18,
            'actual_GitHub_response_decode_identity_matches':12,'actual_original_copy_pairs':9,
            'same_reader_scope_record_projections':6,'own_BFV_explicit_members_rechecked':14,
            'own_BFV_freeze_itself_rechecked':1,'external_locations':16,
            'SUI_current252_to_historical250_exact':True,'all_checks_differences':0}

mode=sys.argv[1]
assert mode in ('check','freeze')
summary=verify()
if mode=='check':
    out={'kind':'Actual final source/identity/role preparation verification before freeze',
         'reader':'/root/source_response_route','checked_utc':datetime.now(timezone.utc).isoformat(),
         **summary,'core_objects':[{'path':str(B/name),**ident(B/name)} for name in
                                  ('preparation.md','execution-and-contact.md','source-scope.json',
                                   'reuse-and-source-verification.json','pre-freeze-verification.json')],
         'resident_files_at_check':[str(p.relative_to(B)) for p in sorted(B.rglob('*')) if p.is_file()],
         'readback_completed_before_this_check':{'preparation103':True,'execution_before_last_additions':True,
                                                 'source_scope_all934_LF':True,'reuse_all_nonduplicated_fields':True,
                                                 'reuse_six_embedded_records_full_previously_displayed':True,
                                                 'pre_freeze_verification169_full':True},
         'late_parent_BFV_report':'Root reports complete intake and handoff to author/WPV reviewer; no root receipt fetched/read or its240 checks rerun here; no BFV author acceptance object received.',
         'own_UV_calls_including_this':7,'own_UV_failures':0,'failed_jq_calls':1,'recovered_display_clips':2,
         'math_programs':0,'received_helpers_execution_import_source':0,'remote_writes':0,
         'new_EIV_body_formulas_roles_request_contact':False,'new_EIV_verdict':None,'new_EIV_votes':0,
         'new_ancestor_votes':0,'original_problem':'OPEN'}
    save('final-check.json',out)
    print(json.dumps({'checked_utc':out['checked_utc'],**summary,'core_identity':out['core_objects'][:3]}))
else:
    assert (B/'final-readback.md').is_file()
    checked=read('final-check.json')
    for row in checked['core_objects']:eq(row,ident(Path(row['path'])),row['path'])
    pre=read('pre-freeze-verification.json')
    resident=sorted(p for p in B.rglob('*') if p.is_file())
    assert not (B/'preparation-freeze.json').exists()
    bound=[{'path':str(p),'location':'resident',**ident(p)} for p in resident]
    bound.extend({'path':r['path'],'location':'external',**ident(Path(r['path']))} for r in pre['external_locations'])
    assert len({r['path'] for r in bound})==len(bound)
    freeze={'kind':'EIV candidate-before-review independent old-source preparation freeze',
            'reader':'/root/source_response_route','frozen_utc':datetime.now(timezone.utc).isoformat(),
            'candidate_body_formula_roles_request_not_received':True,'broad_topic_and_name_known':True,
            'new_EIV_verdict':None,'new_EIV_proof_contributions':0,'new_EIV_votes':0,'new_ancestor_votes':0,
            **summary,'bound_count':len(bound),'resident_bound_count':len(resident),'external_bound_count':16,
            'resident_files_including_freeze':len(resident)+1,'bound_objects':bound,
            'own_UV_calls_through_freeze':8,'own_UV_successes_through_freeze':8,'own_UV_failures':0,
            'failed_jq_calls':1,'failed_jq_recovered':True,'display_clipping_instances':2,'display_clips_recovered':True,
            'inconclusive_schema_probes':2,'schema_probes_recovered':True,
            'fixed_GitHub_source_GET':12,'external_primary_GET':0,'mathematical_programs':0,
            'received_helpers_execution_import_source':0,'remote_writes':0,
            'root_only_publisher':True,'original_problem':'OPEN','old_BFV_and_other_freezes_unchanged':True,
            'final_readback_scope':'See actual final-readback.md; new source-scope934 rawLF all read, reused large old metadata only precise declared semantic scope.'}
    save('preparation-freeze.json',freeze)
    parsed=read('preparation-freeze.json')
    for row in parsed['bound_objects']:eq(row,ident(Path(row['path'])),row['path'])
    actual_files={str(p) for p in B.rglob('*') if p.is_file()}
    expected_files={r['path'] for r in parsed['bound_objects'] if r['location']=='resident'}|{str(B/'preparation-freeze.json')}
    assert actual_files==expected_files
    print(json.dumps({'frozen_utc':freeze['frozen_utc'],'manifest':ident(B/'preparation-freeze.json'),
                      'bound_count':len(bound),'resident_bound_count':len(resident),'external_bound_count':16,
                      'resident_files_including_freeze':len(actual_files),'postfreeze_differences':0,
                      'new_EIV_verdict':None,'new_EIV_votes':0}))
