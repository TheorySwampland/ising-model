"""Identity/copy bookkeeping only. No mathematical calculation or received helper."""
from pathlib import Path
import hashlib, json

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT / 'core-tail-followup'
def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(p, obj):
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
snap = json.loads((ROOT/'posterior-strength-preparation-parent.json').read_text())
assert snap['head']=='9d7a97e419f894315d7f5bdb63cc441cda47dfc8'
assert snap['tree']['sha']=='9658c00a29cbe8fb988defb3e9c86efb1c2a1e2e'
assert not snap['tree']['truncated']
entries = snap['tree']['tree']
tree = {x['path']:x for x in entries}

# Write retrieved bodies from exact structured strings, avoiding display/newline changes.
rr = json.loads((OUT/'ns-review-raw-response.json').read_text())
nsbytes = rr['content'].encode('utf-8')
assert ident(nsbytes)['git_blob']==rr['sha']=='e731584b99f519c07e95ea6c374c428d5e8bf62d'
(OUT/'sources/NS-review.md').write_bytes(nsbytes)
own = json.loads((OUT/'own108-intake/raw-responses.json').read_text())
own_records=[]
for name, r in zip(['DPS.md','DPS-review.md'],own['records']):
    b=r['content'].encode('utf-8'); ii=ident(b)
    assert ii['git_blob']==r['sha']
    remote=r['display_url'].split('/'+snap['head']+'/',1)[1]
    assert tree[remote]['sha']==r['sha'] and tree[remote]['size']==len(b)
    (OUT/'own108-intake/sources'/name).write_bytes(b)
    own_records.append({'packet_path':'sources/'+name,'remote_path':remote,'tree_entry':tree[remote],**ii,'reading_scope':'Fresh entire canonical body; no raw-version inverse mapping performed.'})
dump(OUT/'own108-intake/identities.json',{'ref':snap['head'],'true_tree':snap['tree']['sha'],'actual_GETs':2,'objects':own_records,'new_review_votes':0,'mathematical_executions':0})

specs = [
('NS','core-reference-occupation-followup/sources/NS.md','fresh_full','Entire 266 LF, including complete policy, source-law distinction and fixed-source passage; initial aggregate truncation was covered by an additional LF90–145 read.'),
('NS-review',None,'fresh_full','Entire fetched complete review; old checker/report executions are its author/reviewer evidence, not replayed here.'),
('CP','core-reference-occupation-followup/sources/CP.md','fresh_full','Entire 271 LF; actual P/Q, unchanged NS policy, optional erasure and common stop.'),
('CP-review','core-reference-occupation-followup/sources/CP-review.md','retained_full','Retained complete 182-LF reading from CO review; opening role/identity paragraphs freshly selected. No new vote.'),
('DH','source-history-potentials/reciprocal-source-potentials-and-history-cost.md','retained_full_selected','Retained complete 208 LF; freshly reread LF1–150 for original law, true kernel and compensation. No new vote.'),
('FF','finite-fault-correlation-followup/relative-finite-fault-correlations-and-core-kl.md','author_fresh_full','Own complete 230-LF frozen manuscript reread; FF12 and FF14–15 adopted after separate nonauthor PASS.'),
('FF-review','finite-fault-correlation-continuation-review/review-relative-finite-fault-correlations-and-core-kl.md','retained_full','Retained complete 145 LF; current task adopts that separate PASS, not a new independent vote.'),
('DG','finite-deletion-geometry-followup/linear-finite-deletion-and-core-kl.md','retained_full','Complete 201-LF reading retained from FF author work and SD review.'),
('DG-review','finite-deletion-geometry-review/review-linear-finite-deletion-and-core-kl.md','retained_full','Complete 139-LF reading retained from SD/FF source preparation.'),
('CK','core-kl-payment-followup/guarded-target-secants-and-core-kl-payment.md','retained_full','Complete 230-LF reading retained; old target secant, measures and cost interfaces.'),
('CK-review','core-kl-payment-review/review-guarded-target-secants-and-core-kl-payment.md','retained_full','Own prior 150-LF complete review; no new vote on CK.'),
('CO','core-reference-occupation-followup/certified-core-reference-occupation.md','retained_full','Complete 236 LF retained from own earlier CO review and FF reread; different compensated reference scope.'),
('CO-review','core-reference-occupation-review/review-certified-core-reference-occupation.md','retained_full','Own prior complete 138-LF review; no new ancestor vote.'),
('KR','core-reference-occupation-followup/sources/KR.md','author_retained_full','Own complete 176-LF manuscript retained; selected query/clock passages freshly searched. Different killed reference.'),
('KR-review','core-reference-occupation-followup/sources/KR-review.md','retained_full','Complete 196-LF review retained from completed KR handoff/CO task. No new vote.'),
('FRA','core-reference-occupation-followup/sources/FRA.md','fresh_full','Complete canonical 207 LF freshly read; LF1–70 additionally reread. Raw archive is not newly reconstructed.'),
('FRA-review','core-reference-occupation-followup/sources/FRA-review.md','retained_full','Complete canonical 123-LF reading retained from own94 intake/KR work; selected root-pairing paragraphs searched. An unverified 145-LF draft label in this new metadata script was corrected before freeze after actual byte counting; no source changed.'),
('WS','native-unweighted-review/source-preparation/sources/WS.md','fresh_full','Entire 210 LF freshly read; actual full Gaussian WS4–5 are proof inputs.'),
('WS-review','native-unweighted-review/source-preparation/sources/WS-review.md','retained_full','Complete 104-LF review retained from SD/FF source preparation; no new vote.'),
('OE','ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/record-scale-occupied-energy.md','fresh_full','Complete canonical main freshly read for bounded attribution: original sourced-plus-vacuum occupied-branch law, one-hit F^2 mechanism; its SQ energy application is not a new premise.'),
('LCN','ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-fourth-lower-bound-attempt.md','selected','Fresh LF110–180 only, including old one-hit/two-hit occupation discussion; no complete semantic reading claimed.'),
('peer334-b29-intake','peer334-batch29-root-intake/intake.md','fresh_full_memo','Entire 101-LF memo only, bounded frontier comparison. Underlying DRC/HSA main proofs and reviews NOT freshly read or adopted.'),
]
records=[]
for label, path, scope, detail in specs:
    dest=OUT/'sources'/f'{label}.md'
    if path:
        b=(ROOT/path).read_bytes(); dest.write_bytes(b)
    else:
        b=dest.read_bytes()
    ii=ident(b)
    matches=[{k:e[k] for k in ['path','sha','size']} for e in entries if e.get('type')=='blob' and e['sha']==ii['git_blob']]
    canonical=[e for e in matches if '/work/' in e['path'] or '/msg/' in e['path']]
    records.append({'label':label,'packet_path':str(dest.relative_to(OUT)),'original_local_path':str(ROOT/path) if path else rr['display_url'],
                    'reading_kind':scope,'reading_scope':detail,**ii,
                    'remote_same_blob_matches':canonical[:12] if canonical else matches[:12],
                    'remote_same_blob_match_total':len(matches)})
    assert dest.read_bytes()==b
# NS current canonical main and review are explicit current-tree proof sources.
for label, remote in [('NS','research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md'),('NS-review','research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-native-two-parity-stopping-batch14.md')]:
    rec=next(x for x in records if x['label']==label)
    assert tree[remote]['sha']==rec['git_blob']
p39snap=json.loads((ROOT/'posterior-strength-cas-parent-1.json').read_text())
assert p39snap['head']=='20e432588bdfcd03337df8811f3a6988c774e23c'
assert p39snap['tree']['sha']=='79af47f2c49422c23c2f591962e708ec860c7eb2'
assert not p39snap['tree']['truncated']
p39tree={e['path']:e for e in p39snap['tree']['tree']}
p39raw=json.loads((OUT/'p39-intake/raw-responses.json').read_text())
p39records=[]
(OUT/'p39-intake/sources').mkdir(exist_ok=True)
for name,r in zip(['FW.md','FW-review.md','P39-report.md'],p39raw['records']):
    b=r['content'].encode('utf-8'); ii=ident(b)
    remote=r['display_url'].split('/'+p39snap['head']+'/',1)[1]
    assert ii['git_blob']==r['sha']==p39tree[remote]['sha'] and len(b)==p39tree[remote]['size']
    (OUT/'p39-intake/sources'/name).write_bytes(b)
    p39records.append({'packet_path':'sources/'+name,'remote_path':remote,'tree_entry':p39tree[remote],**ii,'reading_scope':'Fresh entire canonical body after OQ draft; context comparison only, not an OQ proof premise.'})
dump(OUT/'p39-intake/identities.json',{'ref':p39snap['head'],'true_tree':p39snap['tree']['sha'],'snapshot_identity':ident((ROOT/'posterior-strength-cas-parent-1.json').read_bytes()),'actual_GETs':3,'objects':p39records,'new_review_votes':0,'mathematical_executions':0})
dump(OUT/'sources-and-scope.json',{'schema':'OQ-source-scope-v1','fixed_ref':snap['head'],'true_tree':snap['tree']['sha'],
  'snapshot_path':str(ROOT/'posterior-strength-preparation-parent.json'),'snapshot_identity':ident((ROOT/'posterior-strength-preparation-parent.json').read_bytes()),
  'objects':records,'own108_objects':own_records,'p39_context_objects':p39records,'fresh_full_source_LF':sum(x['LF'] for x in records if x['reading_kind']=='fresh_full')+sum(x['LF'] for x in own_records),
  'fresh_p39_main_review_LF':sum(x['LF'] for x in p39records[:2]),'fresh_p39_report_LF':p39records[2]['LF'],
  'fresh_memo_LF':sum(x['LF'] for x in records if x['reading_kind']=='fresh_full_memo'),
  'own_author_fresh_LF':sum(x['LF'] for x in records if x['reading_kind']=='author_fresh_full'),
  'fresh_selected_unique_ranges':{'DH':[1,150],'LCN':[110,180]},
  'new_review_votes':0,'math_executions':0,
  'remote_scope':'Exact matching blobs in a supplied complete immutable tree; no local absence argument, exhaustive novelty certification or additional current-main fetch.'})
dump(OUT/'identity-evidence.json',{'kind':'successful identity-only preparation','snapshot_ref':snap['head'],'tree':snap['tree']['sha'],
   'source_copies':len(records),'own108_body_copies':len(own_records),'p39_body_copies':len(p39records),'original_GETs':6,'all_copy_bytes_equal':True,
   'explicit_tree_assertions':['own108 main','own108 review','NS main','NS review','P39 FW','P39 complete review','P39 report'],'mathematical_checks':0})
print(json.dumps({'metadata_only':'PASS','sources':len(records),'own108':len(own_records),'NS_review_LF':next(x['LF'] for x in records if x['label']=='NS-review'),'FRA_review_LF':next(x['LF'] for x in records if x['label']=='FRA-review'),'source_fresh_full_LF':sum(x['LF'] for x in records if x['reading_kind']=='fresh_full')+sum(x['LF'] for x in own_records)},ensure_ascii=False))
