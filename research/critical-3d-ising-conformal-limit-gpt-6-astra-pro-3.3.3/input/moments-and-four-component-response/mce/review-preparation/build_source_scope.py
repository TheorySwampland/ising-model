"""Own read-scope/byte administration, never mathematical or received-code execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/mce-review-preparation')
AGENT=OUT.parent
BASE=AGENT.parent

def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def checked(p,expected):
    assert p.is_file() and not p.is_symlink(),str(p)
    b=p.read_bytes(); m=ident(b)
    for k,v in m.items():
        if k in expected: assert expected[k]==v,(str(p),k)
    return b,m

def save(name,d):
    with (OUT/name).open('x') as f:
        f.write(json.dumps(d,ensure_ascii=False,indent=2)+'\n')

receipt=json.loads((OUT/'mpc-receipt.json').read_text())
copies=receipt['MPC_bound_files']
for r in copies:
    original,_=checked(Path(r['original_path']),r)
    copied,_=checked(OUT/r['local_path'],r)
    assert copied==original
assert len(copies)==52

reuse_path=AGENT/'cms-review-preparation/source-reuse.json'
reuse=json.loads(reuse_path.read_text())
assert reuse['fixed_ref']=='10ca00b79a25321da9d5e850f9a72963e11e7dde'
core=[]
new_copies=0
for r in reuse['records']:
    b,m=checked(Path(r['existing_local_path']),r)
    found=[q for q in copies if q['sha256']==m['sha256']]
    if found:
        local=found[0]['local_path']
    else:
        local='reused-sources/'+r['name']+'.md'
        target=OUT/local; target.parent.mkdir(parents=True,exist_ok=True)
        with target.open('xb') as f: f.write(b)
        new_copies+=1
    core.append({**r,'current_local_path':local,
                 'this_phase_full_reread':r['name'] in ['CFK','CFK-review'],
                 'reuse_basis':'This exact reviewer personally read the entire body in the separately frozen earlier preparation. No author or historical reviewer read is inherited.'})
assert len(core)==16 and sum(r['LF'] for r in core)==3176
assert new_copies==5

def package(path,expect,base=None):
    b,m=checked(path,expect); d=json.loads(b)
    rows=d.get('bound_files',d.get('files',d.get('bound_objects')))
    assert rows is not None
    for r in rows:
        rel=Path(r['path'])
        p=rel if rel.is_absolute() else (base or path.parent)/rel
        assert p.is_relative_to(BASE)
        checked(p,r)
    return {'path':str(path),**m,'bound_files':len(rows)}

old_gate=json.loads((AGENT/'tpg-v2-review/final-integrity.json').read_text())
prior=[]
for r in old_gate['preserved_prior_packages']:
    prior.append({'label':r['label'],**package(Path(r['path']),r,
                   AGENT if r['label']=='MSB_author_candidate' else None)})
for label,key in [('TPG_v1_author','old_v1_author'),('own_TPG_v1_review','own_old_v1_review'),
                  ('FFB_author','additional_FFB_author')]:
    r=old_gate[key];prior.append({'label':label,**package(Path(r['path']),r)})
for r in old_gate['QAC_author_and_review_unchanged']:
    prior.append({'label':r['label'],**package(Path(r['path']),r)})
prior.append({'label':'own_TPG_v2_review',**package(AGENT/'tpg-v2-review/review-freeze.json',
    {'sha256':'9b53b3dcbda3429137dc77ae10c0ed2d0128f4b347886edf9f5f41ec54cc2ddb'})})
assert len(prior)==16

ssg=json.loads((AGENT/'ssg-review/coverage.json').read_text())
cms=json.loads((AGENT/'cms-review/coverage.json').read_text())
qac=json.loads((AGENT/'tpg-review/qac-source-intake.json').read_text())
assert ssg['all_unnumbered_proofs_and_limits_read_and_checked']
assert cms['complete_main_LF_read']==233 and not cms['reviewer_CMS_authorship']
now=datetime.now(timezone.utc).isoformat()
save('prior-packages-verified.json',{'kind':'This reviewer own preceding frozen objects rechecked before MCE delivery',
 'checked_at_utc':now,'packages':prior,'mismatches':[],
 'no_additional_review_votes':True,'no_reading_inherited_from_other_actors':True})

fresh_names={
 'AGENTS.md','own-problem.md','gaussian-root-mass-in-the-original-current-iic.md',
 'review-gaussian-root-mass-in-the-original-current-iic.md',
 'root-mass-fk-moments-and-current-attachment.md',
 'review-root-mass-fk-moments-and-current-attachment.md',
 'original-susceptibility-bound.md','peer332-review-susceptibility-growth-adoption.md'}
fresh_prior={
 'selected-physical-spins-and-gaussian-observations.md',
 'contribution-and-execution-ledger.md','component-square-and-ordinary-bubble.md',
 'quantitative-lee-yang-small-ball-and-selected-moment.md',
 'qac-complete-independent-review.md','current-fk-completion.md',
 'current-fk-completion-review.md'}
range_map={
 'mixed-source-pool-prediction-and-current-certificate-decay.md':[[1,195],[196,390]],
 'selected-physical-spins-and-gaussian-observations.md':[[1,215],[216,421]],
 'qac-complete-independent-review.md':[[1,115],[116,225]],
 'current-fk-completion-review.md':[[1,120],[121,211]],
 'mpc-source-manifest.json':[[1,220],[221,440],[441,663]]}
scope=[]
for r in copies:
    name=Path(r['local_path']).name
    category=r['category']
    full=(category=='current-author-file' or
          category=='fixed-ref-new-acquisition' and name in fresh_names or
          name in fresh_prior)
    unused=category=='fixed-ref-new-acquisition' and name not in fresh_names
    scope.append({**r,'personally_full_read_this_phase':full,
       'current_read_ranges':range_map.get(name,[[1,r['LF']]]) if full else [],
       'prior_personal_full_read_reused':not full and not unused,
       'unread_source_body_not_adopted':unused,
       'scope_note':('Packet-only copy; author reading not inherited; no theorem or comparison adopted from this body.' if unused else
                    'Current full personal reread/reading; historical or current source status remains separately identified.' if full else
                    'Reuse exact own earlier completed reading and frozen identity; not a new full reread or another actor reading.'),
       'received_helper_executed':False})
assert sum(r['unread_source_body_not_adopted'] for r in scope)==10
assert sum(r['category']=='current-author-file' and r['personally_full_read_this_phase'] for r in scope)==11

evidence=json.loads((OUT/'fixed-source-leaf-evidence.json').read_text())
additional=json.loads((OUT/'additional-source-leaf-evidence.json').read_text())
leaf_by_blob={}
for t in evidence['tree_responses']:
    for leaf in t['selected_entries']:
        if leaf['type']=='blob': leaf_by_blob[leaf['sha']]=leaf
for leaf in additional['work_tree']['selected_entries']:
    leaf_by_blob[leaf['sha']]=leaf
fixed=[]
for r in copies:
    if r['category']=='fixed-ref-new-acquisition' and Path(r['local_path']).name in fresh_names:
        leaf=leaf_by_blob[r['git_blob']]
        assert leaf['size']==r['bytes']
        fixed.append({'local_path':r['local_path'],'git_blob':r['git_blob'],
                      'bytes':r['bytes'],'actual_fixed_tree_leaf':leaf})
assert len(fixed)==8

canonical=[]
for name,raw_sha in [
 ('root-mass-fk-moments-and-current-attachment.md','af86b2154aa82f2ad08d19b68794f02130b36c3c'),
 ('review-root-mass-fk-moments-and-current-attachment.md','401de1cee38cf54e2f717417cdc7933702465ae6')]:
    p=OUT/'received-mpc/candidate/sources'/name
    lines=p.read_bytes().splitlines(keepends=True)
    assert lines[2].startswith(b'Canonical adoption, batch 94:') and lines[3]==b'\n'
    stripped=b''.join(lines[:2]+lines[4:]);m=ident(stripped)
    assert m['git_blob']==raw_sha,(name,m)
    canonical.append({'canonical_path':str(p.relative_to(OUT)),
                       'removed_navigation_LF':[3,4],'unchanged_raw_author_or_review_identity':m})

save('source-scope.json',{
 'kind':'Actual old-source scope checkpoint before final MPC review and any MCE candidate',
 'recorded_at_utc':now,'reviewer':'/root/source_response_route',
 'preparation_frozen':False,'MPC_final_independent_review_delivered':False,
 'MPC_status':'Read as a complete old author candidate; no own MPC verdict or inherited review vote.',
 'MCE_manuscript_or_formula_contact':False,'CCB_manuscript_or_formula_contact':False,
 'MPC_manifest_full_read_LF':581,'MPC_bound_objects':scope,
 'own_core_old_full_source_reuse':core,'actual_current_fixed_leaf_matches':fixed,
 'FRA_canonical_and_raw_stage_checks':canonical,
 'own_prior_review_reading_anchors':{
   'SSG':{'coverage':'../ssg-review/coverage.json','full_main_ranges':ssg['full_main_read_ranges'],
          'full_unnumbered_proof_check':True,'role':'complete nonauthor reviewer; no proof authorship'},
   'CMS':{'coverage':'../cms-review/coverage.json','main_full_LF':233,
          'full_readback':cms['complete_main_readback_again'],'role':'complete nonauthor reviewer; no proof authorship'},
   'QAC':{'intake':'../tpg-review/qac-source-intake.json','timing':qac['timing'],
          'independence':qac['independence'],'role':'prior TPG source reader, not QAC author or a new QAC reviewer'},
   'TPG':{'current_review':'../tpg-v2-review/review-freeze.json',
          'current_verdict':'PASS within stated scope','v1_history':'REVISE — provenance only',
          'same_continuing_review':True,'additional_votes':0}},
 'present_prior_roles':['MSB author','SSG nonauthor reviewer','CMS nonauthor reviewer',
                        'FFB nonauthor reviewer','TPG continuing nonauthor reviewer',
                        'QAC complete old-source consumer'],
 'new_mathematical_or_repair_contributions':False,'mathematical_programs':0,
 'received_helpers_executed':0,'new_source_copies_from_own_frozen_cache':new_copies,
 'remaining_before_preparation_freeze':'Receive the actual final MPC complete review through root, read it completely with its role/scope record, and bind that actual intake.'})
print(json.dumps({'MPC_objects':len(scope),'current_full_read_objects':sum(r['personally_full_read_this_phase'] for r in scope),
 'old_reused_objects':sum(r['prior_personal_full_read_reused'] for r in scope),
 'unread_unused_packet_sources':10,'reused_core_bodies':16,'reused_core_LF':3176,
 'additional_core_copies':new_copies,'actual_fixed_leaf_matches':len(fixed),
 'prior_packages_rechecked':len(prior),'FRA_raw_identity_matches':2,'mismatches':0,
 'preparation_frozen':False,'MPC_final_review':'pending'},ensure_ascii=False,indent=2))
