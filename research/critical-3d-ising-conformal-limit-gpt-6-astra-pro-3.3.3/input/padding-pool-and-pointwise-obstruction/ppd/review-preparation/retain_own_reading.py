"""Own metadata-only reconciliation of personally read old sources for PPD.
No mathematical computation; no received code import or execution.
"""
from pathlib import Path
import datetime
import hashlib
import json
import shutil

OWN = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route')
HERE = OWN/'ppd-review-preparation'

def ident(p):
    b = p.read_bytes()
    return {'bytes':len(b), 'LF':b.count(b'\n'), 'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def copy(src, dst, expected=None):
    got = ident(src)
    for key in got:
        if expected and key in expected:
            assert got[key] == expected[key], (src,key)
    assert not dst.exists(), dst
    dst.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(src,dst)
    assert ident(dst) == got
    return {'original_path':str(src),'copy_path':str(dst),**got,'copy_matches':True}

for rel, sha in [
 ('own-history/mce-preparation-freeze.json','6ff609126103a349ddf1ddd028fa466219f5f8a86eec72d1095c36dcd43dcdf5'),
 ('own-history/mce-review-freeze.json','8ae2245503578a83cae17af0d1c8b7455edfea45b36b23517b0a70d6ec962259')]:
    assert ident(HERE/rel)['sha256'] == sha

previous = json.loads((OWN/'mce-review-preparation/final-source-scope.json').read_text())
old_rows = []
for row in previous['own_core_old_full_source_reuse']:
    name = row['name']
    src = OWN/'mce-review-preparation'/row['current_local_path']
    if name in ['CCS','CCS-review','IH','IH-review','OC','OC-review','IRM','IRM-review']:
        out = copy(src,HERE/'source-reuse'/f'{name}.md',row)
    else:
        alias = {'CFK':'cfk-main','CFK-review':'cfk-review','NFK':'nfk-main',
                 'NFK-review':'nfk-review','NPF':'npf-main','NPF-review':'npf-review',
                 'LH':'lh-main','LH-review':'lh-review'}[name]
        dst = HERE/'received-fcc/sources'/f'{alias}.md'
        assert ident(src) == ident(dst)
        out = {'original_path':str(src),'copy_path':str(dst),**ident(dst),'copy_matches':True}
    out.update({'name':name,'actual_prior_read_scope':row['actual_prior_read_scope'],
                'prior_freeze':row['prior_freeze'],'repository_path':row['repo_path'],
                'source_of_reading_claim':'Own same-agent frozen reading; not FCC author reading'})
    old_rows.append(out)

extra = []
for name in ['mpc-final-review.md','mpc-review-source-scope.md','mpc-review-execution.md',
             'mpc-review-formula-coverage.json','mpc-review-source-coverage.json','mpc-review-freeze.json',
             'mpc-author-acceptance.md','mpc-acceptance-freeze.json',
             'mpc-source-clarification.md','mpc-clarification-freeze.json']:
    extra.append(copy(OWN/'mce-review/received/sources'/name,HERE/'source-reuse'/name))
assert ident(HERE/'source-reuse/mpc-final-review.md')['sha256'] == '7c27b837a2d6c5c2307b305e326850ce061c8ace2cf6f1141e8f2707a19961d9'
for name in ['actual-readback-and-integrity.json','source-identities.json']:
    extra.append(copy(OWN/'mce-review/post-preparation-source-notes'/name,HERE/'source-reuse'/name))
for name in ['old-source-reuse.json','source-identity-reconciliation.json']:
    extra.append(copy(OWN/'mce-review'/name,HERE/'own-history'/f'mce-{name}'))

old_mce = OWN/'mce-review'
matches = []
for label in ['CFK','GM','FRA','SG']:
    for suffix in ['', '-review']:
        src=old_mce/'source-reuse'/f'{label}{suffix}.md'
        dst=HERE/'received-fcc/sources'/f'{label.lower()}-{ "review" if suffix else "main"}.md'
        assert ident(src)==ident(dst)
        matches.append({'name':label+suffix,'own_prior_path':str(src),'current_path':str(dst),**ident(dst)})
for name in ['ssg-main.md','ssg-review.md','ssg-roles.md','cms-main.md','cms-review.md',
             'qac-main.md','qac-review.md','mpc-main.md','mpc-roles.md']:
    src=old_mce/'received/sources'/name
    dst=HERE/'received-fcc/sources'/name
    assert ident(src)==ident(dst)
    matches.append({'name':name,'own_prior_path':str(src),'current_path':str(dst),**ident(dst)})
for name, oldname in [('mpc-review-request.md','mpc-request.md'),('mpc-author-freeze.json','mpc-author-freeze.json')]:
    src=old_mce/'received/sources'/oldname; dst=HERE/'received-fcc/sources'/name
    assert ident(src)==ident(dst)
    matches.append({'name':name,'own_prior_path':str(src),'current_path':str(dst),**ident(dst)})

result = {'task':'PPD old-source preparation','recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'actor':'/root/source_response_route','core_old_full_read_reuse':old_rows,
 'extra_exact_retained_copies':extra,'same_agent_own_frozen_comparisons':matches,
 'resolved_initial_metadata_locator':{'incorrect':'mce-review/received/sources/mpc-full-review.md',
  'correct':'mce-review/received/sources/mpc-final-review.md',
  'effect':'No source difference or failed mathematical check; initial existence probe is retained in initial receipt'},
 'FCC_mathematical_source_bodies_not_directly_read':['sources/swq-main.md','sources/swq-review.md',
  'sources/scpp-main.md','sources/scpp-review.md','sources/peer335-rp-main.md','sources/peer335-rp-review.md'],
 'unread_source_use':'Only FCC author references/metadata encountered; no independent adoption or inherited full reading',
 'FCC_complete_independent_review_received':False,'PPD_candidate_contact':False,
 'no_math_programs':True,'no_received_helper_execution_or_import':True,'all_comparisons_match':True}
out=HERE/'own-source-reconciliation.json'; assert not out.exists()
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'core_old_rows':len(old_rows),'extra_copies':len(extra),'own_frozen_matches':len(matches),
 'differences':0,'math_programs':0,'received_helper_execution':0,'output':str(out)},ensure_ascii=False))
