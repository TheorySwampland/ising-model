"""Own PPD preparation metadata preflight/seal. Never imports received code.
No mathematical experiment, enumeration, simulation, or proof checker.
"""
from pathlib import Path
import collections
import datetime
import hashlib
import json
import sys

HERE=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/ppd-review-preparation')

def identity(p):
    b=p.read_bytes()
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'final_LF':b.endswith(b'\n'),'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

mode=sys.argv[1]
assert mode in ['preflight','seal']
assert not (HERE/'preparation-freeze.json').exists()
scope=json.loads((HERE/'source-scope.json').read_text())
seen=[]
for row in scope['canonical_reading_records']:
    for rel in [row['canonical_path']]+row['same_byte_aliases']:
        got=identity(HERE/rel)
        assert all(got[k]==row[k] for k in got),(rel,'identity')
        seen.append(rel)
    for display in row['actual_current_body_displays']:
        for lo,hi in display['ranges']:
            assert 1<=lo<=hi<=row['LF'],(display,row['LF'])
assert len(set(seen))==len(seen)==scope['retained_file_count']==143
assert len(scope['canonical_reading_records'])==91
cats=dict(collections.Counter(r['current_category'] for r in scope['canonical_reading_records']))
assert cats==scope['reading_categories']
integ=json.loads((HERE/'final-source-integrity.json').read_text())
for row in integ['copy_comparison_rows']:
    assert identity(Path(row['original']))['sha256']==row['sha256']
    assert identity(HERE/row['copy'])['sha256']==row['sha256']
for row in integ['additional_same_agent_comparisons']:
    assert identity(Path(row['own_original']))==identity(HERE/row['copy'])
for rel in ['preparation.md','preparation-before-final-fcc-review.md',
            'execution-before-final-fcc-review.md']:
    txt=(HERE/rel).read_text()
    assert not any(ord(c)<32 and c not in '\n\t\r' for c in txt),rel
assert not scope['source_stage_boundary']['PPD_body_formulas_or_mass_gate_or_LPO_contact']

if mode=='preflight':
    out=HERE/'pre-freeze-readback.json'
    assert not out.exists()
    report={'kind':'Actual metadata preflight after source-scope full read and own draft typography correction',
      'completed_utc':now(),'python_invocation_in_this_preparation':9,
      'retained_files_verified':143,'distinct_byte_objects':91,'reading_categories':cats,
      'original_copy_rows_reverified':len(integ['copy_comparison_rows']),
      'additional_same_reader_rows_reverified':3,'identity_differences':0,
      'declared_current_semantic_ranges_within_actual_EOF':True,
      'own_preparation_control_characters':0,
      'current_objects':[{ 'path':rel, **identity(HERE/rel)} for rel in
        ['preparation.md','preparation-before-final-fcc-review.md','execution-before-final-fcc-review.md',
         'source-scope.json','final-source-integrity.json']],
      'remaining':'Actual complete readback of final prose/execution and changed scope fields, then seal mode; no seal outcome pre-recorded.',
      'new_PPD_math_or_formulas':False,'received_helpers_executed':False,
      'mathematical_programs':False,'new_votes':0,'original_problem':'OPEN'}
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False))
else:
    assert (HERE/'pre-freeze-readback.json').exists()
    assert (HERE/'final-readback.md').exists()
    assert (HERE/'execution-and-contact.md').exists()
    retained=[]
    for p in sorted(HERE.rglob('*')):
        if p.is_file():
            assert not p.is_symlink(),p
            retained.append({'path':str(p.relative_to(HERE)),**identity(p)})
    manifest={'kind':'PPD independent old-source preparation freeze; no PPD candidate received',
      'actor':'/root/source_response_route','unit':'Ising3.3.3','frozen_at_utc':now(),
      'bound_count':len(retained),'bound_files':retained,
      'source_subsets':{'FCC_author_bound_count':41,'FCC_review_bound_count':71,
        'source_files_with_exact_aliases':143,'distinct_byte_sources':91},
      'current_role':'Old-source preparer and prospective nonauthor reviewer only',
      'historical_own_roles':{'MSB':'author','SSG_CMS_FFB_TPG_MCE':'complete nonauthor reviewer; TPG1 to2 one continuing vote',
        'QAC_MPC':'complete old-source reader, not author or second reviewer',
        'FCC':'current complete old-source reader of author main and actual complete independent review'},
      'FCC_review_received_as_old_source':True,
      'FCC_actual_review_verdict':'PASS within stated scope,0 mandatory/blocker/repair by main_frontier_audit; not a vote by this preparer',
      'PPD_candidate_body_or_formulas_contact':False,'root_mass_gate_or_LPO_contact':False,
      'new_PPD_proof_contribution':False,'new_candidate_or_ancestor_votes':0,
      'old_pending_stage_files_preserved':True,'source_or_old_freeze_mutations':False,
      'sealing_execution':{'mode':'seal','actual_python_invocation_in_this_preparation':10,
        'earlier_invocations_and_failures':'execution-and-contact.md',
        'source_identities_reverified_before_manifest_write':True,
        'own_metadata_only':True,'received_helpers_executed_or_imported':False,'mathematical_programs':False},
      'root_only_remote_publisher':True,'new_remote_GETs':0,'original_problem':'OPEN'}
    out=HERE/'preparation-freeze.json'
    out.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    actual=json.loads(out.read_text())
    for row in actual['bound_files']:
        assert identity(HERE/row['path'])=={k:v for k,v in row.items() if k!='path'},row['path']
    print(json.dumps({'frozen_at_utc':actual['frozen_at_utc'],'postfreeze_rehash_completed_utc':now(),
      'bound_count':len(actual['bound_files']),'differences':0,'manifest':identity(out),
      'main':identity(HERE/'preparation.md'),'execution':identity(HERE/'execution-and-contact.md'),
      'scope':identity(HERE/'source-scope.json'),'PPD_contact':False},ensure_ascii=False))
