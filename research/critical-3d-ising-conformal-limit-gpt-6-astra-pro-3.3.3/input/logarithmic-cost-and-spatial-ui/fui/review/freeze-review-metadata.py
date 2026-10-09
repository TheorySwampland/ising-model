"""Self-authored identity/copy operation only; no mathematical computation."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'full-target-linear-ui-continuation-review'
AUTHOR = BASE / 'full-target-linear-ui-followup'
PREP = BASE / 'full-target-linear-ui-review/source-preparation'
MAIN = 'review-full-target-predictor-fourth-moment-budget.md'

def ident(path, label):
    data = path.read_bytes()
    return dict(path=label, bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())

def check_packet(root, expected_sha, expected_count):
    info = ident(root/'freeze.json', 'freeze.json')
    assert info['sha256'] == expected_sha, (root, info)
    freeze = json.loads((root/'freeze.json').read_text())
    names = set()
    for row in freeze['objects']:
        name = row['path']
        assert not Path(name).is_absolute() and '..' not in Path(name).parts
        assert name not in names
        names.add(name)
        got = ident(root/name, name)
        assert all(got[k] == row[k] for k in ('path','bytes','LF','CR','sha256','git_blob')), (root,name)
    names.add('freeze.json')
    actual = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert actual == names and len(names) == expected_count, (root, actual ^ names)
    return sorted(names), info

def copy_exact(root, names, target):
    for name in names:
        dst = target/name
        dst.parent.mkdir(parents=True, exist_ok=True)
        data = (root/name).read_bytes()
        if dst.exists():
            assert dst.read_bytes() == data
        else:
            dst.write_bytes(data)
        assert dst.read_bytes() == data

def write_json(name, data):
    target = OUT/name
    assert not target.exists(), target
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')

assert not (OUT/'freeze.json').exists(), 'Never mutate an already frozen review'
author_names, author_freeze = check_packet(AUTHOR, '6d19ec2f35b66283280703a6fa829da0f3c4447de02457806c76234b609182b4', 19)
prep_names, prep_freeze = check_packet(PREP, '28b5f1c79143e492e6728d1caade2e99127c48c18662d2b88a1d91083a421ff4', 24)
check_packet(AUTHOR/'source-preparation', '4aef74ebf55d96dace77a82ed547c843d215b65fba5d217a02d4ec2ff53db5a6', 13)
shared = []
for name in ('NQ.md','NQ-review.md','AE.md','AE-review.md'):
    a = AUTHOR/'source-preparation/sources'/name
    p = PREP/'sources'/name
    assert a.read_bytes() == p.read_bytes(), name
    shared.append(ident(a, name))
copy_exact(AUTHOR, author_names, OUT/'author-packet')
copy_exact(PREP, prep_names, OUT/'independent-source-preparation')

write_json('review-evidence.json', {
    'unit':'Ising 3.3.3', 'status':'PASS', 'mandatory_revisions':0,
    'reviewer':'/root/foundation_audit', 'new_author':'/root/new_unit_intake',
    'candidate':ident(AUTHOR/'full-target-predictor-fourth-moment-budget.md','full-target-predictor-fourth-moment-budget.md'),
    'author_freeze':author_freeze, 'independent_preparation_freeze':prep_freeze,
    'author_objects_preserved':19, 'independent_preparation_objects_preserved':24,
    'four_shared_sources_identical':shared,
    'complete_statement_review':['FUI1–16','all prose and limits','all nine review-request points'],
    'independent_checks':[
        'actual same-record projection and L2 contraction',
        'countable covariance-Riesz factorization without inverse or trace',
        'physical signed-signal MGF and independent noise; exact spectral maximum',
        'variance-sensitive tail integral and coefficient 8+48/e^2<16',
        'joint budget before centered-square substitution',
        'full predictor fourth cumulant using inherited scalar energy',
        'fixed-radius, countable-observer and stipulated SQ limit scopes'
    ],
    'new_successor_independent_review_votes':1, 'new_ancestor_review_votes':0,
    'roles':{
        'reviewer':'NQ/AE author and NC coauthor; no new FUI proof or correction contribution',
        'author':'new_unit_intake; earlier AE independent reviewer',
        'root':'direction and receipt of provisional formulas; supplied ledger reports no proof contribution'
    },
    'execution':{
        'mathematical_programs':0, 'received_helpers_executed':0,
        'self_authored_metadata_invocations':1, 'metadata_successes':1, 'metadata_failures':0,
        'command':'uv run --no-project python full-target-linear-ui-continuation-review/freeze-review-metadata.py',
        'read_only_navigation_failures':1,
        'navigation_detail':'One guessed author-role-and-execution-ledger.md path was absent; actual author-ledger.md was then found and read in full.',
        'old_files_changed':False, 'repository_or_remote_mutation':False
    },
    'remaining_scope':'Unbudgeted all-strength full-target UI and the original non-Gaussian conformal problem remain open.'
})
write_json('source-reading-and-independence.json', {
    'independent_preparation_frozen_before_candidate_access':True,
    'preparation_freeze':prep_freeze,
    'repository_source_scope':{
        'fresh_full_LF_at_preparation':882, 'fresh_selected_LF_at_preparation':211,
        'retained_disjoint_LF_at_preparation':1309, 'distinct_covered_LF':2402,
        'fresh_full_objects':['NQ 241 LF','NQ review 138 LF','NC 207 LF','UT 296 LF'],
        'fresh_selected_ranges':{'AE':[[1,155],[218,273]]},
        'post_candidate_new_source_LF':0,
        'exact_ranges_and_source_pins':'independent-source-preparation/source-identities-and-reading.json',
        'retained_does_not_mean_new_full_read':True
    },
    'primary':{
        'url':'https://arxiv.org/html/2107.09243v3',
        'scope':'finite setup/Theorem 1.1/Corollary 1.3 and caveats; both short Corollary 1.3 derivations',
        'returned_parse_ranges':[[48,84],[263,286]], 'selected_parse_lines':61,
        'exact_preparation_record':'independent-source-preparation/primary-reading.json',
        'fresh_primary_after_candidate':False
    },
    'candidate_and_administration':{
        'candidate_full_LF':186, 'review_request_full_LF':17, 'author_ledger_full_LF':13,
        'author_source_preparation_memo_full_LF':11, 'author_primary_search_scope_full_LF':11,
        'author_freezes_and_reading_identity_json':'read and identity checked',
        'author_exploratory_external_search':'scope record read, no external papers adopted or re-read as premises'
    },
    'reviewer_roles':'NQ/AE author; NC coauthor; earlier AH/RH reviewer. No FUI proof contribution.',
    'new_vote':'FUI only; no new votes for any copied source or preparation'
})

# Validate immutable originals again after copying; never run copied scripts.
check_packet(AUTHOR, author_freeze['sha256'], 19)
check_packet(PREP, prep_freeze['sha256'], 24)
objects = [ident(p,str(p.relative_to(OUT))) for p in sorted(OUT.rglob('*')) if p.is_file()]
assert len(objects) == 47, len(objects)
write_json('freeze.json', {
    'schema':'FUI-complete-nonauthor-review-v1', 'unit':'Ising 3.3.3',
    'reviewer':'/root/foundation_audit', 'verdict':'PASS', 'mandatory_revisions':0,
    'new_successor_independent_review_votes':1, 'new_ancestor_review_votes':0,
    'mathematical_programs':0, 'received_helpers_executed':0,
    'main':ident(OUT/MAIN,MAIN), 'author_freeze_sha256':author_freeze['sha256'],
    'independent_preparation_freeze_sha256':prep_freeze['sha256'],
    'bound_count':47, 'packet_count':48, 'objects':objects
})
print(json.dumps({'main':ident(OUT/MAIN,MAIN), 'freeze':ident(OUT/'freeze.json','freeze.json'),
                  'bound_count':47, 'packet_count':48, 'verdict':'PASS'}, ensure_ascii=False, indent=2))
