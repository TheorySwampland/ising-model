"""Reviewer-written byte/coverage sealer. No received helper or mathematics is run."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/ffb-review')
AGENT = OUT.parent
SOURCE = Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/fresh-full-baseline')
PREP = AGENT/'fresh-gaussian-review-preparation'
OUTPUTS = ['source-reuse.json', 'final-integrity.json', 'review-freeze.json']
for name in OUTPUTS:
    assert not (OUT/name).exists(), 'Never overwrite final metadata: '+name

def identity(data):
    return {'bytes':len(data), 'LF':data.count(b'\n'), 'CR':data.count(b'\r'),
            'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def check(path, row):
    assert not path.is_symlink(), str(path)
    found = identity(path.read_bytes())
    for key, value in found.items():
        if key in row:
            assert row[key] == value, (str(path), key, row[key], value)
    return found

def bound_rows(data):
    return data['files'] if 'files' in data else data['bound_files']

def check_package(path, expected, base=None):
    found = check(path, expected)
    data = json.loads(path.read_text())
    rows = bound_rows(data)
    relative_base = base or path.parent
    for row in rows:
        check(relative_base/row['path'], row)
    return {'path':str(path), **found, 'unchanged_bound_files':len(rows)}

prep_row = {'sha256':'59ed36055d0f0bf13361e1ed20e77d477c0347f7d19eac921948c95bdc697278'}
prep_checked = check_package(PREP/'preparation-freeze.json', prep_row)
assert prep_checked['unchanged_bound_files'] == 15
prior = json.loads((PREP/'prior-freezes-verified.json').read_text())
preserved = []
for row in prior['prior_packages']:
    path = Path(row['path'])
    relative_base = AGENT if row['label']=='MSB_author_candidate' else None
    found = check_package(path, row, relative_base)
    assert found['unchanged_bound_files'] == row['unchanged_bound_files']
    preserved.append({'label':row['label'], **found})
preserved.append({'label':'fresh_Gaussian_old_source_preparation', **prep_checked})
assert len(preserved) == 9

candidate_expected = {'bytes':3466,'LF':106,'CR':0,
 'sha256':'555dd8643458c01cf8d030c91035a7ea63fe7e80a8a938516c0a8a9d9a2c4520',
 'git_blob':'8a3b1feef5e3c9c1d3fec05186553cef8efed9cc'}
candidate_checked = check_package(SOURCE/'candidate-freeze.json', candidate_expected)
received_checked = check_package(OUT/'received/candidate-freeze.json', candidate_expected)
assert candidate_checked['unchanged_bound_files']==received_checked['unchanged_bound_files']==12
manifest = json.loads((SOURCE/'candidate-freeze.json').read_text())
assert manifest['current_independent_verdict'] is None
assert sum(row['LF'] for row in manifest['files']) == 1399
receipt = json.loads((OUT/'initial-receipt.json').read_text())
assert receipt['candidate_verdict'] is None and not receipt['candidate_proofs_read_at_receipt']

coverage = json.loads((OUT/'coverage.json').read_text())
assert coverage['verdict']=='PASS within stated scope'
assert not coverage['mandatory_corrections'] and not coverage['blockers']
assert len(coverage['optional_findings'])==1
assert [r['id'] for r in coverage['requests']]==list(range(1,11))
assert all(r['result']=='pass' for r in coverage['requests'])
assert [r['id'] for r in coverage['formulas']]==['FFB'+str(i) for i in range(1,14)]
assert {(r['path'],r['LF']) for r in coverage['packet_reading']}=={(r['path'],r['LF']) for r in manifest['files']}
main = OUT/'received/full-gaussian-baseline-of-the-fresh-terminal-reference.md'
main_lines = main.read_text().splitlines()
tags = [(i,re.search(r'\\tag\{(FFB\d+)\}',line).group(1)) for i,line in enumerate(main_lines,1) if re.search(r'\\tag\{(FFB\d+)\}',line)]
assert tags==[(r['tag_LF'],r['id']) for r in coverage['formulas']]
assert [part['LF'] for part in coverage['main_scope']]==[[1,4],[5,28],[29,62],[63,125],[126,154],[155,163]]
review = check(OUT/'complete-independent-review.md', {'LF':173,'sha256':'b04d44aa8221ccb994a11131b1c8abe51e82cb7fcdb9cd49d10dad8361eb8c44'})

source_map = {
 'sources/npf/terminal-full-pool-contact-and-prediction.md': AGENT/'source/work/terminal-full-pool-contact-and-prediction.md',
 'sources/npf/review-terminal-full-pool-contact-and-prediction.md': AGENT/'source/work/review-terminal-full-pool-contact-and-prediction.md',
 'sources/ssg/selected-physical-spins-and-gaussian-observations.md': AGENT/'ssg-review/received/selected-physical-spins-and-gaussian-observations.md',
 'sources/ssg/complete-independent-review.md': AGENT/'ssg-review/complete-independent-review.md',
 'sources/ssg/contribution-and-execution-ledger.md': AGENT/'ssg-review/received/contribution-and-execution-ledger.md',
 'sources/ssg/post-preparation-source-disclosure.md': AGENT/'ssg-review/received/post-preparation-source-disclosure.md',
}
source_manifest = json.loads((OUT/'received/source-manifest.json').read_text())
source_rows = []
for row in source_manifest['copied_sources']:
    retained = source_map[row['path']]
    found = check(retained,row)
    assert check(OUT/'received'/row['path'],row)==found
    source_rows.append({'received_path':'received/'+row['path'], 'personally_retained_source':str(retained),
                        **found,'current_reading':'Complete fresh reread of this already known exact body',
                        'independent_new_source_vote':False})
assert len(source_rows)==6
msb_path = AGENT/'candidate/minimum-lift-source-budget-and-response-denominator.md'
msb = check(msb_path,{'bytes':31961,'LF':528,'sha256':'b3d38e006f9637651b05b303836f60f7b8eb4342e5a189b6063f4fb8c1277589'})
source_reuse = {
 'kind':'FFB copied-source matches and additional existing MSB attribution',
 'reviewer':'/root/source_response_route',
 'copied_sources':source_rows,
 'old_repository_identity_ref':'4629abec4329d61616b606f8f42e7eaa2b36010b',
 'NPF_identity_basis':'Exact leaves verified in immutable fresh-Gaussian preparation',
 'SSG_identity_basis':'Personally completed SSG review and author/source freezes; no new remote publication readback',
 'additional_MSB_source':{'path':str(msb_path),**msb,'current_reread_ranges':[[1,95],[195,255]],
  'prior_complete_reading':True,'current_reread_LF':156,'reviewer_relation':'Existing manuscript author',
  'used_scope':'MSB1 / section4 exact zero-deficit minimum-hit clause only',
  'new_independent_MSB_vote':False,'new_FFB_proof_contribution':False,
  'prior_complete_independent_review_sha256':'4a20fc69f38408c415dc4bd410daf5b72e54100aa1f4f303e0f54b4b97659734'},
 'new_primary_reads':0,'new_repository_GETs':0,'primary_full_text_assets':0,
 'DSS_and_STC_adopted_as_FFB_premises':False,'TPG_body_received':False}

now = datetime.now(timezone.utc).isoformat()
integrity = {
 'kind':'FFB complete review final identity and preservation checks', 'checked_at_utc':now,
 'reviewer':'/root/source_response_route','candidate':candidate_checked,'received_packet':received_checked,
 'candidate_bound_files':12,'candidate_bound_LF':1399,'manifest_LF':106,
 'preserved_prior_packages':preserved,'source_copy_matches':6,'additional_MSB_source':msb,
 'main':check(main,coverage['candidate']), 'complete_review':review,
 'full_requests_covered':10,'numbered_formulas_covered':13,'unnumbered_proofs_covered':True,
 'candidate_mutations':0,'old_frozen_object_mutations':0,'repository_mutations':0,
 'mathematical_programs':0,'received_helpers_executed':0,'new_primary_GETs':0,'new_repository_GETs':0,
 'metadata_script':'uv run --no-project seal_review.py',
 'verdict':'PASS within stated scope','mandatory_corrections':0,'blockers':0,'optional_attribution_notes':1,
 'TPG_verdict':None,'original_problem':'OPEN'}

def new_json(name,value):
    with (OUT/name).open('x') as handle:
        handle.write(json.dumps(value,ensure_ascii=False,indent=2)+'\n')

new_json('source-reuse.json',source_reuse)
new_json('final-integrity.json',integrity)
bound=[]
for path in sorted(OUT.rglob('*')):
    if path.is_file():
        assert not path.is_symlink()
        bound.append({'path':path.relative_to(OUT).as_posix(),**identity(path.read_bytes())})
freeze = {
 'kind':'Complete independent nonauthor FFB-v1 review freeze', 'frozen_at_utc':now,
 'reviewer':'/root/source_response_route','author':'/root',
 'candidate_main_sha256':coverage['candidate']['sha256'],
 'candidate_manifest_sha256':candidate_expected['sha256'],
 'independent_preparation_sha256':prep_row['sha256'],
 'verdict':'PASS within stated scope','mandatory_corrections':0,'blockers':0,
 'optional_attribution_notes':1,'current_FFB_proof_contribution':False,
 'prior_source_roles':['MSB author','SSG nonauthor reviewer','CMS nonauthor reviewer'],
 'new_ancestor_votes':0,'TPG_body_received':False,'TPG_verdict':None,'original_problem':'OPEN',
 'bound_files':bound}
new_json('review-freeze.json',freeze)
print(json.dumps({'review':review,'freeze':identity((OUT/'review-freeze.json').read_bytes()),
 'bound_files':len(bound),'preserved_prior_packages':len(preserved),
 'candidate_bound_files':12,'candidate_bound_LF':1399,
 'verdict':freeze['verdict'],'mandatory_corrections':0,'blockers':0,'optional_attribution_notes':1},indent=2))
