"""Own PPD receipt metadata; no received code execution or mathematics."""
from pathlib import Path
import datetime
import hashlib
import json
import shutil

OWN=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route')
HERE=OWN/'ppd-review'
BASE=Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-four-component-pool')
PREP=OWN/'ppd-review-preparation'

def identity(p):
    b=p.read_bytes()
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'final_LF':b.endswith(b'\n'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def copy(src,dst,row=None):
    ident=identity(src)
    if row:
        assert all(row[k]==v for k,v in ident.items()),src
    assert not dst.exists(),dst
    dst.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(src,dst)
    assert identity(dst)==ident
    return {'original_path':str(src),'local_path':str(dst.relative_to(HERE)),**ident,'match':True}

prep_manifest=PREP/'preparation-freeze.json'
assert identity(prep_manifest)['sha256']=='68f1609cf1d1964e1a7b4e7977ba817bd6481db60bf7e4aa22c6bfd03a363bd0'
pj=json.loads(prep_manifest.read_text())
assert len(pj['bound_files'])==159
for row in pj['bound_files']:
    assert identity(PREP/row['path'])=={k:v for k,v in row.items() if k!='path'},row['path']
manifest=BASE/'ppd-freeze.json'
assert identity(manifest)['sha256']=='ddf9978fccdf7dbe83e4b8fca623f6dde19aa53da9b92692bac8e0624b8855a8'
j=json.loads(manifest.read_text());assert len(j['bound_objects'])==48
rows=[]
for row in j['bound_objects']:
    src=Path(row['path']);rel=src.relative_to(BASE)
    rows.append(copy(src,HERE/'received'/rel,row))
mf=copy(manifest,HERE/'received/ppd-freeze.json')
old=[]
for rel in ['preparation.md','execution-and-contact.md','final-readback.md','source-scope.json','preparation-freeze.json']:
    old.append(copy(PREP/rel,HERE/'prior-preparation'/rel))
for rel in ['complete-independent-review.md','source-reading-and-scope.md','contact-and-execution.md',
            'formula-and-request-coverage.json','source-object-coverage.json','repository-locator-addendum.json','review-freeze.json']:
    old.append(copy(PREP/'received-fcc-review'/rel,HERE/'prior-fcc-review'/rel))
old_scope=json.loads((PREP/'source-scope.json').read_text())
prior_by_sha={r['sha256']:r for r in old_scope['canonical_reading_records']}
for row in rows:
    matched=prior_by_sha.get(row['sha256'])
    row['prior_own_preparation_exact_object']=None if matched is None else {
       'canonical_path':matched['canonical_path'],'current_category_in_prior_prep':matched['current_category'],
       'actual_prior_prep_displays':matched['actual_current_body_displays'],
       'earlier_same_reader_complete_scope':matched['earlier_same_reader_complete_scope']}
out={'candidate':'PPD-v1','reviewer':'/root/source_response_route','author':j['author'],
 'first_tool_clock_utc':'2026-10-12 03:20:06 UTC','receipt_completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'directory_absent_before_creation':True,'prep_precedes_candidate_contact':True,
 'prior_prep_bound_rehash_count':159,'prior_prep_differences':0,
 'candidate_manifest_full484LF_read_before_receipt':True,
 'candidate_main_not_yet_read_at_this_receipt':True,
 'bound_count':48,'bound_objects':rows,'manifest':mf,'old_retained_evidence':old,
 'received_source_exact_matches_in_own_prep':sum(r['prior_own_preparation_exact_object'] is not None for r in rows),
 'root_mass_gate_LPO_IRM_J_contact':False,'candidate_verdict':None,
 'received_helpers_executed_or_imported':False,'mathematical_programs':False,
 'new_remote_GETs':0,'differences':0,'original_problem':'OPEN'}
(HERE/'intake-receipt.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'candidate_bound_count':48,'old_prep_bound_checked':159,'differences':0,
 'old_retained_objects':len(old),'source_matches':out['received_source_exact_matches_in_own_prep'],
 'receipt_completed_utc':out['receipt_completed_utc']},ensure_ascii=False))
