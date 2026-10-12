"""Own byte/diff/coverage final gate for a continuing review; no mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import difflib
import hashlib
import json
import re

OUT=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/tpg-v2-review')
AGENT=OUT.parent
AUTHOR=Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation/tpg-attribution-v2')
OLD_AUTHOR=Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-native-comparison')
OLD_REVIEW=AGENT/'tpg-review'
for name in ['final-integrity.json','review-freeze.json']:
    assert not (OUT/name).exists(), 'Never overwrite a final object: '+name

def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def check(p,expected):
    assert p.is_file() and not p.is_symlink(),str(p)
    actual=ident(p.read_bytes())
    for k,v in actual.items():
        if k in expected:
            assert expected[k]==v,(str(p),k,expected[k],v)
    if 'sha' in expected:
        assert expected['sha']==actual['git_blob'],str(p)
    return actual

def rows(d):
    return d['files'] if 'files' in d else d['bound_files']

def package(p,expected,base=None):
    actual=check(p,expected)
    d=json.loads(p.read_text())
    rr=rows(d)
    assert len({r['path'] for r in rr})==len(rr)
    for r in rr:
        rel=Path(r['path'])
        assert not rel.is_absolute() and '..' not in rel.parts
        check((base or p.parent)/rel,r)
    return d,{'path':str(p),**actual,'unchanged_bound_files':len(rr)}

def new_json(name,value):
    with (OUT/name).open('x') as f:
        f.write(json.dumps(value,ensure_ascii=False,indent=2)+'\n')

v2_expected={'bytes':13943,'LF':416,'CR':0,
 'sha256':'ef8cd8ab2d18a14924d069eaea98ff06f92ab84a274672665b66e0ed517e4608',
 'git_blob':'de8776403540fe2b6efb14ca6e8b8beb7f1449d0'}
v2,author_checked=package(AUTHOR/'tpg-v2-freeze.json',v2_expected)
_,received_checked=package(OUT/'received/tpg-v2-freeze.json',v2_expected)
assert author_checked['unchanged_bound_files']==received_checked['unchanged_bound_files']==50
assert sum(r['LF'] for r in rows(v2))==10838
assert v2['current_v2_verdict']=='pending continuing complete nonauthor review'
assert v2['no_extra_independent_vote']
for r in rows(v2):
    assert (AUTHOR/r['path']).read_bytes()==(OUT/'received'/r['path']).read_bytes()

v1,old_author_checked=package(OLD_AUTHOR/'tpg-freeze.json',
 {'sha256':'63b894da36d746e8d6fee4589d86957e8a43ab823ee51ae43bdac33ff580c8d2'})
old_review,old_review_checked=package(OLD_REVIEW/'review-freeze.json',
 {'sha256':'473ac5eb3da549d9382c490585c26ee69694ca131d2673f06693617742641351'})
assert old_author_checked['unchanged_bound_files']==38
assert old_review_checked['unchanged_bound_files']==63
assert old_review['verdict']=='REVISE — provenance only'
assert old_review['mandatory_corrections']==1 and old_review['mathematical_corrections']==0

old_gate=json.loads((OLD_REVIEW/'final-integrity.json').read_text())
prior=[]
for r in old_gate['preserved_prior_packages']:
    base=AGENT if r['label']=='MSB_author_candidate' else None
    _,found=package(Path(r['path']),r,base)
    assert found['unchanged_bound_files']==r['unchanged_bound_files']
    prior.append({'label':r['label'],**found})
assert len(prior)==10
_,ffb_checked=package(Path(old_gate['additional_FFB_author_package']['path']),
                     old_gate['additional_FFB_author_package'])
qac_checked=[]
for r in old_gate['new_QAC_source_packages_unchanged']:
    _,found=package(Path(r['path']),r)
    assert found['unchanged_bound_files']==r['unchanged_bound_files']
    qac_checked.append({'label':r['label'],**found})
assert [r['unchanged_bound_files'] for r in qac_checked]==[5,17]
author_prep_row=old_gate['additional_selected_spin_original_preparation']
author_prep_path=Path(author_prep_row['path'])
author_prep_found=check(author_prep_path,author_prep_row)
author_prep=json.loads(author_prep_path.read_text())
for r in author_prep['sources']:
    check(author_prep_path.parent/'sources'/r['path'],r)
assert len(author_prep['sources'])==22
for key,name in [('preparation','preparation.md'),('acquisition','source-acquisition.json'),
                 ('metadata_program','freeze_preparation.py')]:
    check(author_prep_path.parent/name,author_prep[key])

main_name='fresh-terminal-gaussian-strength-and-natural-comparison.md'
ledger_name='tpg-source-reading-and-contributions.md'
wanted={main_name:[3,366],ledger_name:[1,3,55]}
unchanged=[]
changed=[]
diff=[]
for r in rows(v1):
    name=r['path']
    before=(OLD_AUTHOR/name).read_bytes()
    after=(OUT/'received'/name).read_bytes()
    if name in wanted:
        left=before.splitlines(keepends=True)
        right=after.splitlines(keepends=True)
        assert len(left)==len(right)
        loc=[i+1 for i,(a,b) in enumerate(zip(left,right)) if a!=b]
        assert loc==wanted[name],(name,loc)
        changed.append({'path':name,'changed_LF':loc,
                        'old':ident(before),'new':ident(after)})
    else:
        assert before==after,name
        unchanged.append(name)
assert len(unchanged)==36 and len(changed)==2
for name in [main_name,ledger_name]:
    a=(OLD_AUTHOR/name).read_text().splitlines(keepends=True)
    b=(OUT/'received'/name).read_text().splitlines(keepends=True)
    diff.extend(difflib.unified_diff(a,b,fromfile='v1/'+name,tofile='v2/'+name,n=2))
assert ''.join(diff).encode()==(OUT/'received/attribution-only.diff').read_bytes()
before=(OLD_AUTHOR/main_name).read_bytes().splitlines(keepends=True)
after=(OUT/'received'/main_name).read_bytes().splitlines(keepends=True)
assert before[4:361]==after[4:361]

history={
 'history/v1-main.md':OLD_AUTHOR/main_name,
 'history/v1-source-reading-and-contributions.md':OLD_AUTHOR/ledger_name,
 'history/v1-author-freeze.json':OLD_AUTHOR/'tpg-freeze.json',
 'history/v1-complete-independent-review.md':OLD_REVIEW/'complete-independent-review.md',
 'history/v1-review-freeze.json':OLD_REVIEW/'review-freeze.json'}
for rel,p in history.items():
    assert (OUT/'received'/rel).read_bytes()==p.read_bytes()

leaf=json.loads((OLD_REVIEW/'source-cache-leaf-evidence.json').read_text())
assert len(leaf['sources'])==13 and not leaf['mismatches']
assert leaf['fixed_ref']=='4629abec4329d61616b606f8f42e7eaa2b36010b'
for r in leaf['sources']:
    actual=check(OUT/r['candidate_path'],r)
    assert actual['bytes']==r['leaf']['size']
    assert actual['git_blob']==r['leaf']['sha']

coverage=json.loads((OUT/'coverage.json').read_text())
assert coverage['current_verdict']=='PASS within stated scope'
assert coverage['continuing_same_TPG_review']
assert coverage['additional_independent_votes']==0
assert all(coverage[k]==0 for k in ['mandatory_corrections','mathematical_corrections',
                                 'mathematical_blockers','packet_approval_blockers'])
assert coverage['v1_history']['verdict']=='REVISE — provenance only'
assert coverage['current_R1']['status']=='resolved in the exact current v2'
assert not coverage['current_R1']['outstanding_issue']
assert [r['id'] for r in coverage['requests']]==list(range(1,11))
assert all(r['complete'] and r['result']=='pass' for r in coverage['requests'])
assert coverage['requests'][9]['prior_v1_result']=='revise_provenance_R1'
assert [r['id'] for r in coverage['formulas']]==['TPG'+str(i) for i in range(1,28)]
assert all(r['proof_checked'] and r['current_v2_full_read'] and r['math_bytes_unchanged']
           for r in coverage['formulas'])
assert {(r['path'],r['LF'],r['sha256']) for r in coverage['packet_reading']}=={
    (r['path'],r['LF'],r['sha256']) for r in rows(v2)}
assert all(r['complete_content_covered'] and not r['received_helper_executed']
           for r in coverage['packet_reading'])
assert [i for r in coverage['main_scope'] for i in range(r['LF'][0],r['LF'][1]+1)]==list(range(1,372))
main_lines=(OUT/'received'/main_name).read_text().splitlines()
tags=[(i,re.search(r'\\tag\{(TPG\d+)\}',s).group(1))
      for i,s in enumerate(main_lines,1) if re.search(r'\\tag\{(TPG\d+)\}',s)]
assert tags==[(r['tag_LF'],r['id']) for r in coverage['formulas']]
assert 'SSG, authored by selected-spin' in main_lines[365]
assert 'Current QAC/TPG coauthorship does not alter SSG' in main_lines[365]
assert 'SSG/QAC, coauthored' not in '\n'.join(main_lines)
ledger_lines=(OUT/'received'/ledger_name).read_text().splitlines()
assert 'first-person reading and execution claims belong to selected-spin' in ledger_lines[2]
assert 'root\'s recorded role there is coordination and source checking' in ledger_lines[54]
assert 'SSG-v1 main is my complete 421-LF frozen current coauthor manuscript' not in '\n'.join(ledger_lines)
ssg=check(OUT/'received/current-author-ffb/sources/ssg/contribution-and-execution-ledger.md',
 {'sha256':'860840f6d4bfbdf1d9c6d4a661465392cd31640702d352a4bc070f8c00791bba'})

receipt=json.loads((OUT/'initial-receipt.json').read_text())
assert receipt['v2_verdict'] is None
assert not receipt['main_or_ledger_read_at_receipt']
assert not receipt['new_independent_vote']
review=check(OUT/'complete-continuing-review.md', {
 'bytes':20004,'LF':137,'CR':0,
 'sha256':'6374a07fa7e5a6f341ae2d05908af4709fe6aff5a022e90416b97d21272a388b',
 'git_blob':'399d02ef664de16677f49b4fe9ca0543aedbc7b7'})
for p in OUT.rglob('*'):
    if p.is_file():
        assert not p.is_symlink()
        assert p.suffix in {'.md','.json','.py','.diff'},str(p)
assert not (AGENT/'tpg-primary-reading-temporary').exists()

now=datetime.now(timezone.utc).isoformat()
integrity={
 'kind':'Complete continuing TPG-v2 review final byte and coverage gate',
 'checked_at_utc':now,'reviewer':'/root/source_response_route',
 'current_author':author_checked,'current_received':received_checked,
 'old_v1_author':old_author_checked,'own_old_v1_review':old_review_checked,
 'current_main':check(OUT/'received'/main_name,coverage['candidate']),
 'current_ledger':check(OUT/'received'/ledger_name,coverage['candidate_ledger']),
 'current_review':review,
 'preserved_prior_packages':prior,'additional_FFB_author':ffb_checked,
 'QAC_author_and_review_unchanged':qac_checked,
 'additional_selected_spin_preparation':{
    'path':str(author_prep_path),**author_prep_found,
    'unchanged_sources':22,'unchanged_metadata':3},
 'exact_changed_original_objects':changed,'unchanged_original_objects':36,
 'author_diff_matches_independent_diff':True,'historical_exact_copies':5,
 'main_mathematical_LF_5_to_361_byte_identical':True,
 'all_27_tags_and_proofs_checked':True,'complete_request_groups':10,
 'full_current_main_read_LF':371,'full_current_ledger_read_LF':88,
 'current_fixed_repository_source_matches':13,'SSG_controlling_source':ssg,
 'current_verdict':'PASS within stated scope','R1':'resolved in v2',
 'mandatory_corrections':0,'mathematical_corrections':0,
 'mathematical_blockers':0,'packet_approval_blockers':0,
 'continuing_same_TPG_review':True,'additional_independent_votes':0,
 'old_v1_verdict':'REVISE — provenance only',
 'author_or_old_object_mutations':0,'received_helpers_executed':0,
 'mathematical_programs':0,'new_primary_GETs':0,'new_repository_GETs':0,
 'primary_assets':0,'metadata_execution':'uv run --no-project seal_v2_review.py',
 'original_problem':'OPEN'}
new_json('final-integrity.json',integrity)
bound=[]
for p in sorted(OUT.rglob('*')):
    if p.is_file():
        bound.append({'path':p.relative_to(OUT).as_posix(),**ident(p.read_bytes())})
freeze={
 'kind':'Complete continuing TPG-v2 nonauthor review freeze','frozen_at_utc':now,
 'reviewer':'/root/source_response_route','authors':['/root/selected_spin_route','/root'],
 'candidate_main_sha256':coverage['candidate']['sha256'],
 'candidate_author_manifest_sha256':v2_expected['sha256'],
 'own_prior_complete_review_sha256':coverage['v1_history']['own_complete_review_sha256'],
 'own_prior_review_manifest_sha256':coverage['v1_history']['own_review_manifest_sha256'],
 'current_verdict':'PASS within stated scope','R1':'resolved in v2',
 'mandatory_corrections':0,'mathematical_corrections':0,
 'mathematical_blockers':0,'packet_approval_blockers':0,
 'continuing_same_TPG_review':True,'additional_independent_votes':0,
 'old_v1_verdict':'REVISE — provenance only',
 'current_main_complete_LF':371,'current_ledger_complete_LF':88,
 'formulas_checked':27,'complete_requests_checked':10,
 'every_unnumbered_proof_limit_and_nonconclusion_checked':True,
 'current_reviewer_new_mathematical_contribution':False,
 'received_helpers_executed':0,'mathematical_programs':0,
 'original_problem':'OPEN','publication_policy':'root only',
 'bound_files':bound}
new_json('review-freeze.json',freeze)
print(json.dumps({'review':review,'freeze':ident((OUT/'review-freeze.json').read_bytes()),
 'bound_files':len(bound),'current_author_files':50,'old_author_and_review':[38,63],
 'prior_packages':10,'R1':'resolved in v2','current_verdict':freeze['current_verdict'],
 'mandatory_corrections':0,'blockers':0,'additional_independent_votes':0,
 'frozen_at_utc':now},ensure_ascii=False,indent=2))

