"""Self-written LTS document/identity metadata only; no mathematical computation."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT / 'oct11-main-frontier-audit/next-actual-geometry-variance-gap'
AUDIT = ROOT / 'oct11-main-frontier-audit'
SELECTED = ROOT / 'oct11-selected-spin-route'

def identity(path):
    b = path.read_bytes()
    b.decode('utf-8')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def write_new(name, data):
    p = OUT / name
    if p.exists():
        raise RuntimeError(f'Refusing to overwrite {p}')
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')

anchor_paths = {
    'GCV': AUDIT / 'gcv-review/review-freeze.json',
    'WPV': AUDIT / 'wpv-review/review-freeze.json',
    'FCC': AUDIT / 'fcc-review/review-freeze.json',
}
known_anchor_sha = {
    'GCV': 'b99c854f3d57625a247e65891c9555451bc50c1d5524bcc8b6c59bbceb4fb434',
    'WPV': '8208b91d158c6b4dfcda71a30256821c061101a550699de257f1f3962c44cc3d',
}
anchors = {}
anchor_data = {}
for name, path in anchor_paths.items():
    ident = identity(path)
    if name in known_anchor_sha:
        assert ident['sha256'] == known_anchor_sha[name], (name, 'anchor mismatch')
    anchors[name] = {'path': str(path), 'identity': ident,
                     'prior_full_set_reexecuted': False,
                     'known_prior_freeze_sha_compared': name in known_anchor_sha}
    anchor_data[name] = json.loads(path.read_text())

evidence_paths = {
    'GCV': AUDIT / 'gcv-review/source-and-object-coverage.json',
    'FCC': AUDIT / 'fcc-review/source-object-coverage.json',
}
evidence = {k: json.loads(v.read_text()) for k, v in evidence_paths.items()}

def member(path, anchor):
    d = anchor_data[anchor]
    rows = d.get('bound_objects', d.get('files', []))
    hits = []
    for row in rows:
        q = Path(row['path'])
        if not q.is_absolute():
            q = anchor_paths[anchor].parent / q
        if q == path:
            hits.append(row)
    assert len(hits) == 1, (str(path), anchor, len(hits))
    actual = identity(path)
    differences = {k: [hits[0][k], actual[k]] for k in actual if k in hits[0] and hits[0][k] != actual[k]}
    assert not differences, (str(path), differences)
    return {'freeze': str(anchor_paths[anchor]), 'member_path': hits[0]['path'],
            'compared_fields': [k for k in actual if k in hits[0]], 'differences': differences}

for name, path in evidence_paths.items():
    member(path, name)

gcv_sources = SELECTED / 'next-even-variance-actual-selector/sources'
wpv = SELECTED / 'next-whole-pool-colored-variance'
specs = [
 ('CFK main', gcv_sources/'cfk-main.md', 'GCV', 'mathematical premise', 350,
  [[1,350]], [[1,125]],
  'Original base coins, hidden generating-pair density, complete critical raw/FK construction, and fixed summable-source passage; no new primary-paper audit.'),
 ('CFK complete review', gcv_sources/'cfk-review.md', 'GCV', 'complete old review', 211,
  [], [], 'Previously read all 211 LF, including exact parameter and separate complete-component/summable-source contracts; no new CFK review vote.'),
 ('CCS main', gcv_sources/'ccs-main.md', 'GCV', 'mathematical premise', 289,
  [[1,289]], [], 'Original coloring source density and the two-replica conditional-moment method; coloring and full FK fields remain different.'),
 ('CCS complete review', gcv_sources/'ccs-review.md', 'GCV', 'complete old review', 195,
  [], [], 'Previously read all 195 LF; scope of the original coloring-density proof, not a fresh complete source review.'),
 ('SSG main', gcv_sources/'ssg-main.md', 'GCV', 'mathematical premise and observer boundary', 421,
  [[1,125]], [[1,150]], 'SSG1-4 actual current-color-FK-spin kernel and physical density; unchanged selected completion and original Gaussian observation boundaries retained from prior complete reading.'),
 ('SSG complete review', gcv_sources/'ssg-review.md', 'GCV', 'complete old review', 261,
  [], [], 'Previously read all 261 LF in the formal later-source uptake. The original reviewer remains source_response_route, not this author.'),
 ('BFV main', gcv_sources/'bfv-main.md', 'GCV', 'mathematical premise', 343,
  [[1,343]], [], 'Complete original colored-field conditional identities and factorial/fourth-moment budget; no reversal of a root-response bound.'),
 ('BFV complete review', gcv_sources/'bfv-review.md', 'GCV', 'complete old review', 163,
  [], [], 'Personally read all 163 LF in the earlier WPV/GCV source uptake; no new BFV vote and no inheritance of reviewer deep metadata checks.'),
 ('WPV main', wpv/'whole-pool-response-and-colored-fk-variance.md', 'GCV', 'mathematical premise and boundary', 393,
  [[1,393]], [[256,330]], 'WPV12-16 full base/source density and full-field moment proof, with its critical passage; whole-pool upper-bound direction remains only the old contract.'),
 ('WPV own complete review', AUDIT/'wpv-review/complete-independent-review.md', 'GCV', 'own prior full review', 143,
  [], [], 'Exact previously completed own nonauthor WPV review. Its vote is not a vote on LTS, and its deep ancestor sets are not rerun.'),
 ('GCV main', SELECTED/'next-even-variance-actual-selector/curie-weiss-gaussian-field-and-colored-variance-gap.md', 'GCV', 'context only', 236,
  [], [], 'Previously fully reviewed finite-graph scope motivates the geometry question. No GCV counterexample or primary asymptotic proof is reproduced or used as a new LTS theorem.'),
 ('GCV own complete review', AUDIT/'gcv-review/complete-independent-review.md', 'GCV', 'own prior full review; context', 167,
  [], [], 'Own complete nonauthor GCV review completed before this new author exploration. No retrospective extra vote.'),
 ('FCC main', AUDIT/'fcc-review/received-fcc/augmentation-certificate-decay-and-four-component-pool-response.md', 'FCC', 'context only', 301,
  [[1,301]], [], 'Raw augmentation/current-certificate and actual pool-response distinctions reviewed as context; no FCC lower thermal-response premise is imported.'),
 ('FCC own complete review', AUDIT/'fcc-review/complete-independent-review.md', 'FCC', 'own prior full review; context', 288,
  [], [], 'Own earlier complete nonauthor FCC review, reused only for exact prior scope and role; no current complete review of FCC.'),
 ('Root AGENTS', wpv/'sources/root-agents.md', 'GCV', 'governing', 30,
  [[1,30]], [], 'Full exact root AGENTS read before exploration; uv-only Python and no received-helper or mathematical-program execution followed.'),
 ('Original problem', wpv/'sources/own-problem.md', 'GCV', 'original problem', 18,
  [], [[1,18]], 'Current complete 18 LF reread restores the exact critical free nearest-neighbor, full-real-mesh, Schwartz, OS/clustering, non-Gaussian and full-Mobius obligations, all still OPEN.'),
]

old_locator_path = SELECTED/'next-even-variance-actual-selector/old-source-locators.json'
old_locator = json.loads(old_locator_path.read_text())
locator_name = {
    'CFK main':'cfk-main.md','CFK complete review':'cfk-review.md',
    'CCS main':'ccs-main.md','CCS complete review':'ccs-review.md',
    'SSG main':'ssg-main.md','SSG complete review':'ssg-review.md',
    'BFV main':'bfv-main.md','BFV complete review':'bfv-review.md',
    'WPV main':'wpv-main','WPV own complete review':'wpv-review',
}
records = []
for label, path, anchor, role, old_lf, before, after, scope in specs:
    ident = identity(path)
    assert ident['LF'] == old_lf, (label, ident['LF'], old_lf)
    rel = member(path, anchor)
    reuse = None
    if anchor == 'GCV':
        hits = [x for x in evidence['GCV']['candidate_objects'] if x['absolute_path'] == str(path)]
        if hits:
            x = hits[0]
            reuse = {k:x[k] for k in ['object','prior_complete_LF','old_same_actor_complete_read_reused','current_complete_body_read','current_read_ranges','reading_kind','scope'] if k in x}
    elif label == 'FCC main':
        hits = [x for x in evidence['FCC']['received_records'] if anchor_paths['FCC'].parent/x['received_copy'] == path]
        assert len(hits) == 1
        x = hits[0]
        reuse = {k:x[k] for k in ['received_copy','cumulative_personal_complete_body_read','current_full_body_ranges','scope_note']}
    fixed = []
    if label in locator_name:
        hit = next(x for x in old_locator['objects'] if x['label'] == locator_name[label])
        fixed = hit.get('inherited_repository_locators', [])
        if 'identity' in hit:
            assert hit['identity']['sha256'] == ident['sha256']
    records.append({'label':label,'absolute_path':str(path),'identity':ident,
                    'role_in_current_manuscript':role,'same_actor_prior_complete_LF':old_lf,
                    'current_before_ACW_pause_ranges':before,'current_after_resume_ranges':after,
                    'current_adoption_scope':scope,'selected_member_guard':rel,
                    'same_actor_prior_reading_record':reuse,
                    'inherited_fixed_repository_locators':fixed,
                    'new_GET':False,'new_primary_paper_read':False,'new_independent_source_vote':0})

aliases = [
 (SELECTED/'next-boundary-pair-mass-budget/boundary-fragments-and-the-original-colored-fk-variance-budget.md',gcv_sources/'bfv-main.md'),
 (SELECTED/'next-augmentation-pool-observation/augmentation-certificate-decay-and-four-component-pool-response.md',AUDIT/'fcc-review/received-fcc/augmentation-certificate-decay-and-four-component-pool-response.md'),
]
alias_records=[]
for actual_read, canonical in aliases:
    a,b=identity(actual_read),identity(canonical)
    assert a==b, str(actual_read)
    alias_records.append({'actual_current_full_read_path':str(actual_read),'canonical_bound_path':str(canonical),'identity':a,'differences':0})

result={
 'kind':'LTS exact old-source identity and same-actor reading reuse; no new ancestor review',
 'actor':'/root/main_frontier_audit','created_utc':datetime.now(timezone.utc).isoformat(),
 'source_count':len(records),'source_records':records,'actual_read_aliases':alias_records,
 'selected_old_freeze_identities':anchors,
 'reading_evidence_objects':[{'path':str(p),'identity':identity(p),'selected_member_guard':member(p,k),
    'current_read_domain':'Selected source records and applicable role/scope fields, not the entire raw JSON or its transitive package.'} for k,p in evidence_paths.items()],
 'fixed_locator_metadata':{'path':str(old_locator_path),'identity':identity(old_locator_path),
    'current_read_domain':'All ten old object locator rows, both governing rows and displayed top/primary metadata; no new primary body or GET.'},
 'mathematical_programs':0,'received_helper_execution_import_source':0,'remote_writes':0,
 'new_repository_GET':0,'deep_old_freeze_payload_sets_reexecuted':False,
 'source_body_reading_inferred_from_hash_or_wrapper':False,
 'source_votes_inferred_from_root_or_review_metadata':False,
 'current_LTS_independent_review_votes':0,'original_problem':'OPEN',
}
write_new('source-identity-and-reuse.json',result)

pure={
 'kind':'Pure old-source locators for prospective independent preparation',
 'created_utc':datetime.now(timezone.utc).isoformat(),
 'new_candidate_formulas_or_proof_summaries':False,'expected_new_candidate_verdict':None,
 'objects':[{'label':x['label'],'absolute_readonly_path':x['absolute_path'],'identity':x['identity'],
   'existing_authority_freeze':x['selected_member_guard']['freeze'],
   'inherited_fixed_repository_locators':x['inherited_fixed_repository_locators'],
   'reading_requirement':('Context only: retain exact prior complete reading, or read this complete old body; do not claim a new independent review.' if 'context' in x['role_in_current_manuscript'] else 'Read the entire old mathematical body or complete review through actual EOF, or explicitly reuse your own exact completed reading. Governing objects are read in full.'),
   'new_GET_claimed':False} for x in records],
 'old_helpers':'Do not execute, import or source received helpers.',
 'primary_requirement':'No new external primary theorem is specified by this locator. Existing source proofs and their actual inherited primary boundaries must retain their credit and scope.',
}
write_new('old-source-locators.json',pure)
print(json.dumps({'created':[{'path':str(OUT/n),'identity':identity(OUT/n)} for n in ['source-identity-and-reuse.json','old-source-locators.json']],
                  'source_members':len(records),'read_alias_pairs':len(alias_records),'evidence_members':len(evidence_paths),'differences':0},ensure_ascii=False,indent=2))
