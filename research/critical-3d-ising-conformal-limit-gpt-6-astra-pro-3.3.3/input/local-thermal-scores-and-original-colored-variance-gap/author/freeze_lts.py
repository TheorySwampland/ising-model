"""Self-written metadata-only LTS freeze guard. No mathematical program."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

ROOT=Path('/workspace/scratch/028fc82c1e64')
BASE=ROOT/'oct11-main-frontier-audit/next-actual-geometry-variance-gap'
MAIN=BASE/'local-thermal-scores-and-the-original-colored-variance-gap.md'
FREEZE=BASE/'lts-freeze.json'
CORE=[
 'opening-contact.json','exploration-notes.md','pause-for-acw-author-response.json',
 'resume-after-acw-author-acceptance.json',MAIN.name,'build_source_records.py',
 'source-identity-and-reuse.json','old-source-locators.json',
 'source-reading-and-contributions.md','complete-independent-review-request.md',
 'author-analytic-readback.md','execution-and-contact.md','freeze_lts.py',
]

def ident(p):
 b=p.read_bytes(); b.decode('utf-8')
 return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'final_LF':b.endswith(b'\n'),
         'sha256':hashlib.sha256(b).hexdigest(),
         'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def compare(p,expected):
 a=ident(p)
 diff={k:[expected[k],a[k]] for k in a if k in expected and expected[k]!=a[k]}
 assert not diff,(str(p),diff)
 return a

def new_json(p,d):
 assert not p.exists(),f'Refusing to overwrite {p}'
 p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')

assert not FREEZE.exists(),'Already frozen; do not rerun or overwrite'
mode=sys.argv[1]
assert mode in ('verify','freeze')
s=json.loads((BASE/'source-identity-and-reuse.json').read_text())
loc=json.loads((BASE/'old-source-locators.json').read_text())
assert len(s['source_records'])==16 and len(loc['objects'])==16
assert loc['new_candidate_formulas_or_proof_summaries'] is False
assert loc['expected_new_candidate_verdict'] is None

external={}
checks=[]
def add_external(p,category,expected=None):
 p=Path(p)
 a=compare(p,expected) if expected is not None else ident(p)
 if str(p) not in external:
  external[str(p)]={'path':str(p),'residency':'external','category':category,**a}
 return a

def member_check(p,relation,expected):
 fp=Path(relation['freeze'])
 d=json.loads(fp.read_text())
 candidates=d.get('bound_objects',d.get('files',[]))
 rows=[x for x in candidates if x['path']==relation['member_path']]
 assert len(rows)==1,(str(p),'member count',len(rows))
 a=compare(p,expected)
 compare(p,rows[0])
 checks.append({'path':str(p),'old_freeze':str(fp),'old_member':relation['member_path'],'differences':0})
 return a

for record,item in zip(s['source_records'],loc['objects']):
 p=Path(record['absolute_path'])
 assert item['absolute_readonly_path']==str(p)
 assert item['identity']==record['identity']
 member_check(p,record['selected_member_guard'],record['identity'])
 add_external(p,'Exact personally read old source or own old complete review',record['identity'])

for alias in s['actual_read_aliases']:
 p=Path(alias['actual_current_full_read_path'])
 a=add_external(p,'Actual current full-read alias of a retained exact old source',alias['identity'])
 assert a==ident(Path(alias['canonical_bound_path']))

for anchor in s['selected_old_freeze_identities'].values():
 add_external(anchor['path'],'Own old freeze identity; entire old payload not rerun',anchor['identity'])

for evidence in s['reading_evidence_objects']:
 p=Path(evidence['path'])
 member_check(p,evidence['selected_member_guard'],evidence['identity'])
 add_external(p,'Own selected old source-reading evidence; current field scope separately stated',evidence['identity'])

f=s['fixed_locator_metadata']
add_external(f['path'],'Existing pure locator metadata; inherited fixed refs are not new GETs',f['identity'])

resume=json.loads((BASE/'resume-after-acw-author-acceptance.json').read_text())
acw=resume['completed_ACW_author_acceptance']
add_external(acw['path'],'Separate completed ACW author acceptance freeze; chronology only',acw)
compare(BASE/'exploration-notes.md',resume['old_geometry_notes_unchanged'])
compare(BASE/'pause-for-acw-author-response.json',resume['immutable_pause_record_unchanged'])
ad=json.loads(Path(acw['path']).read_text())
pause_rows=[x for x in ad['bound_objects'] if x['path']==str(BASE/'pause-for-acw-author-response.json')]
assert len(pause_rows)==1
compare(BASE/'pause-for-acw-author-response.json',pause_rows[0])

body=MAIN.read_text()
tags=re.findall(r'\\tag\{(LTS\d+)\}',body)
assert tags==[f'LTS{i}' for i in range(1,30)]
req=(BASE/'complete-independent-review-request.md').read_text()
requests=re.findall(r'^(\d+)\. \*\*',req,re.M)
assert requests==[str(i) for i in range(1,11)]
assert ident(MAIN)['LF']==275
assert len(external)==25,len(external)

resident_names=CORE if mode=='verify' else CORE+['prefreeze-verification.json','final-readback.md']
expected_files=set(resident_names)
actual_files={str(p.relative_to(BASE)) for p in BASE.rglob('*') if p.is_file()}
assert actual_files==expected_files,{'unexpected':sorted(actual_files-expected_files),'missing':sorted(expected_files-actual_files)}
resident=[{'path':str(BASE/n),'residency':'resident','category':'LTS author manuscript/formation/source/metadata payload',**ident(BASE/n)} for n in resident_names]
bindings=resident+list(external.values())
now=datetime.now(timezone.utc).isoformat()

if mode=='verify':
 data={
  'kind':'LTS prefreeze identity and fileset check; no mathematical execution',
  'checked_utc':now,'actor':'/root/main_frontier_audit','source_members_checked':16,
  'actual_read_alias_pairs_checked':2,'own_evidence_members_checked':2,
  'old_freeze_identity_count':3,'whole_old_payload_sets_reexecuted':False,
  'separate_ACW_acceptance_and_immutable_pause_checked':True,
  'old_member_checks':checks,'direct_objects_checked':len(bindings),
  'resident_files_at_check':resident_names,'external_objects':len(external),
  'all_direct_objects':bindings,'formula_labels':tags,'request_labels':requests,
  'difference_count':0,'received_helper_execution_import_source':0,
  'mathematical_programs':0,'remote_or_old_frozen_writes':0,
  'later_readback_and_freeze_are_not_claimed_written_yet':True,
 }
 new_json(BASE/'prefreeze-verification.json',data)
 print(json.dumps({'written':str(BASE/'prefreeze-verification.json'),'identity':ident(BASE/'prefreeze-verification.json'),
  'checked_utc':now,'direct_objects':len(bindings),'old_members':len(checks),'differences':0},indent=2))
else:
 pre=json.loads((BASE/'prefreeze-verification.json').read_text())
 for item in pre['all_direct_objects']:
  compare(Path(item['path']),item)
 data={
  'kind':'Immutable complete LTS-v1 author candidate and exact source/formation packet',
  'frozen_utc':now,'sole_new_argument_author':'/root/main_frontier_audit',
  'root_role':'Question, limited old-source overlap reporting, coordination; no proof or repair',
  'old_WPV_GCV_FCC_roles':'Completed nonauthor reviewer; unchanged old votes',
  'ACW_role':'Sole author; separate completed author acceptance during recorded pause',
  'independent_LTS_review_received':False,'independent_LTS_votes':0,
  'expected_review_verdict':None,'new_ancestor_votes':0,
  'main_identity':{'path':str(MAIN),**ident(MAIN)},
  'complete_main_LF':275,'complete_formula_labels':tags,'complete_request_groups':10,
  'entire_unnumbered_proof_and_limit_scope_included':True,
  'current_source_objects':16,'exact_actual_read_aliases':2,
  'source_reading_is_not_inferred_from_byte_checks':True,
  'whole_old_source_packages_or_deep_metadata_reexecuted':False,
  'primary_new_GET_or_paper_body_read':False,
  'same_actor_initial_note_and_ACW_pause_unchanged':True,
  'received_helper_execution_import_source':0,'mathematical_programs':0,
  'current_source_search_display_recoveries':2,'unresolved_display_omissions':0,
  'resumed_command_failures':0,'source_identity_differences':0,
  'remote_or_peer_or_old_frozen_writes':0,
  'original_critical_thermal_ratio_or_noise_energy_separation_paid':False,
  'positive_original_completed_mass_or_pool_J_claimed':False,'original_problem':'OPEN',
  'bound_count':len(bindings),'resident_bound_count':len(resident),
  'external_bound_count':len(external),'resident_files_including_freeze':resident_names+[FREEZE.name],
  'paths_are_absolute':True,'freeze_excludes_itself':True,'bound_objects':bindings,
 }
 new_json(FREEZE,data)
 written=json.loads(FREEZE.read_text())
 for item in written['bound_objects']:
  compare(Path(item['path']),item)
 expected_after=set(resident_names+[FREEZE.name])
 assert {str(p.relative_to(BASE)) for p in BASE.rglob('*') if p.is_file()}==expected_after
 print(json.dumps({'freeze':str(FREEZE),'identity':ident(FREEZE),'frozen_utc':now,
  'postwrite_checked_utc':datetime.now(timezone.utc).isoformat(),'bound_count':len(bindings),
  'resident_bound':len(resident),'external_bound':len(external),'resident_files':len(expected_after),
  'postwrite_differences':0,'independent_review_votes':0},indent=2))
