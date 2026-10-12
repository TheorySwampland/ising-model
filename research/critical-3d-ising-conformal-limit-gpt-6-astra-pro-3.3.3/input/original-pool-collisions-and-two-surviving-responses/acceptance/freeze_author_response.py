from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/pcr-review-author-response')
REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review')
PAUSE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/original-positive-response-route/pause-for-pcr-review')

def identity(p):
    b = Path(p).read_bytes(); b.decode('utf-8')
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'final_LF':b.endswith(b'\n'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def read(p): return json.loads(Path(p).read_text())
def write_new(p,d):
    assert not p.exists(), str(p)
    p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')

intake = read(OUT/'review-intake-verification.json')
external = {}
def add(path, expected=None, role='direct immutable received object; reading scope remains explicit'):
    p=Path(path); got=identity(p)
    if expected is not None: assert got==expected,str(p)
    if str(p) in external:
        assert external[str(p)]['identity']==got
        if role not in external[str(p)]['roles']:external[str(p)]['roles'].append(role)
    else: external[str(p)]={'path':str(p),'identity':got,'roles':[role]}

for m in intake['manifests']:
    add(m['path'],m['identity'],m['label']+' direct manifest')
    for e in m['direct_bindings']:add(e['path'],e['identity'],m['label']+' direct bound member')
    base=Path(m['path']).parent
    assert sorted(str(p.relative_to(base)) for p in base.rglob('*') if p.is_file())==m['files_including_freeze']
for e in intake['exact_candidate_copies']:
    assert identity(e['original_path'])==identity(e['copy'])==e['identity']
for e in intake['old_source_preparation_joins']:assert identity(e['path'])==e['identity']
for e in intake['direct_old_authorities']:assert identity(e['path'])==e['identity']

scope=read(OUT/'reception-scope.json')
for key in ('review_resident_records','independent_preparation_resident_records','own_old_source_records'):
    for e in scope[key]:add(e['path'],e['identity'],'actual response reading category in reception-scope.json')
assert identity(PAUSE/'pause-freeze.json')['sha256']=='6b5ba9e113088725ecf4e053623b0dbb226bb63d29138ca63422f6392a2d35a7'
add(PAUSE/'pause-freeze.json',role='separate exploration pause identity only; not a PCR proof premise')
add(PAUSE/'pause-checkpoint.md',role='actual pause prose, not a PCR proof premise')

coverage=read(OUT/'author-response-coverage.json')
original=read(REVIEW/'formula-prose-request-coverage.json')
for e,r in zip(coverage['formula_responses'],original['formulas']):
    assert e['tag']==r['tag'] and e['main_LF']==[r['start_LF'],r['end_LF']]
    assert e['review_analysis']==r['independent_analysis'] and e['objection'] is None and not e['candidate_change']
for e,r in zip(coverage['complete_request_responses'],original['complete_requests']):
    assert e['group']==r['group'] and e['complete_original_request']==r['full_request']
    assert e['complete_reviewer_response']==r['independent_response'] and not e['new_independent_vote']
for e,r in zip(coverage['complete_prose_blocks'],original['continuous_prose_blocks']):
    assert {k:v for k,v in e.items() if k!='author_position'}==r
assert len(coverage['formula_responses'])==27 and len(coverage['complete_request_responses'])==10
assert len(coverage['complete_prose_blocks'])==10
response=(OUT/'author-response.md').read_text()
assert response.count('\\(')==response.count('\\)')
assert len([l for l in response.splitlines() if l.startswith('## ')])==11

external_records=[external[k] for k in sorted(external)]
guard={'direct_manifest_binding_total_with_duplicates':221,'manifest_count':4,
       'resident_sets':[36,20,6,20],'candidate_copy_pairs':20,'old_source_joins':19,'direct_authorities':3,
       'formula_responses':27,'continuous_main_blocks':10,'complete_request_responses':10,
       'current_scope_records':[36,20,19],'distinct_external_objects':len(external_records),'differences':0,
       'whole_deep_ancestor_recursion':False,'received_helpers_executed_imported_sourced':0,'mathematical_programs':0}

if len(sys.argv)==1:
    snapshot=[{'path':str(p),'identity':identity(p)} for p in sorted(OUT.rglob('*')) if p.is_file()]
    pre={'actor':'/root/source_response_route','verified_utc':datetime.now(timezone.utc).isoformat(),
         'kind':'Self-written author-response final metadata guard; no mathematical evaluation',
         'guard_counts':guard,'resident_before_final_readback':snapshot,
         'external_objects':external_records,'author_acceptance':'one complete scoped PASS accepted; no objection or repair',
         'candidate_changed':False,'new_independent_votes':0,'original_problem':'OPEN'}
    p=OUT/'prefreeze-response-verification.json';write_new(p,pre)
    print(json.dumps({'precheck_path':str(p),'identity':identity(p),'guards':guard,'resident_before_readback':len(snapshot)},indent=2))
elif sys.argv[1:] == ['--freeze']:
    pre=read(OUT/'prefreeze-response-verification.json')
    assert pre['guard_counts']==guard and pre['external_objects']==external_records
    for e in pre['resident_before_final_readback']:assert identity(e['path'])==e['identity'],e['path']
    assert (OUT/'final-readback.md').exists()
    residents=[p for p in sorted(OUT.rglob('*')) if p.is_file()]
    allowed=set(e['path'] for e in pre['resident_before_final_readback'])|{str(OUT/'prefreeze-response-verification.json'),str(OUT/'final-readback.md')}
    assert set(map(str,residents))==allowed
    bindings=[{'path':str(p),'identity':identity(p),'residency':'resident'} for p in residents]
    bindings += [{**e,'residency':'external'} for e in external_records]
    freeze={'actor':'/root/source_response_route','frozen_utc':datetime.now(timezone.utc).isoformat(),
            'kind':'Complete PCR-v1 author response after entire scoped independent review reception',
            'author_acceptance':'Accept one complete scoped PASS; zero author objections or candidate repairs',
            'original_candidate_unchanged':True,'new_independent_votes':0,
            'original_independent_reviewer':'/root/main_frontier_audit','root_role':'coordination and sole publisher',
            'main_response':{'path':str(OUT/'author-response.md'),'identity':identity(OUT/'author-response.md')},
            'readback':{'path':str(OUT/'final-readback.md'),'identity':identity(OUT/'final-readback.md')},
            'bound_objects':bindings,'bound_count':len(bindings),'resident_bound_count':len(residents),
            'external_bound_count':len(external_records),'resident_file_count_including_freeze':len(residents)+1,
            'resident_relative_paths_including_freeze':sorted([p.name for p in residents]+['acceptance-freeze.json']),
            'guard_counts':guard,'reading_scope':'Complete mathematics and request/role/source fields; precise identity-only and exact personal reuse categories in reception-scope.json',
            'received_helpers_executed_imported_sourced':0,'mathematical_programs':0,
            'failed_shell_UV_commands':0,'recovered_current_display_clips':1,
            'draft_delimiter_and_copy_path_precision_before_freeze':'recorded in actual readback; no mathematical or candidate change',
            'exploration_still_paused_until_this_response_handoff':True,'original_problem':'OPEN',
            'postfreeze_rule':'read-only verification only; no frozen member is rewritten'}
    p=OUT/'acceptance-freeze.json';write_new(p,freeze)
    for e in bindings:assert identity(e['path'])==e['identity']
    assert sorted(str(q.relative_to(OUT)) for q in OUT.rglob('*') if q.is_file())==freeze['resident_relative_paths_including_freeze']
    print(json.dumps({'freeze_path':str(p),'identity':identity(p),'bound_count':len(bindings),
                      'resident_bound_count':len(residents),'external_bound_count':len(external_records),
                      'resident_files_including_freeze':len(residents)+1,'postcheck_differences':0,
                      'main_response':freeze['main_response']},indent=2))
else:
    raise ValueError('Only no argument or --freeze is permitted')
