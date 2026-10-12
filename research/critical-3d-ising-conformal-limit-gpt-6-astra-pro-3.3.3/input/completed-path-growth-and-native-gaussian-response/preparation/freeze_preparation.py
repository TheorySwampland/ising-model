"""Self-authored UTF-8/hash/fileset metadata only. Never a mathematical checker."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pgr-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
PRE = ROOT / 'prefreeze-verification.json'
FREEZE = ROOT / 'preparation-freeze.json'
ORIGINAL_LOCATOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-actual-contact-growth-comparison/old-source-locators.json')

def identity(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def load(path):
    return json.loads(Path(path).read_text())

def write_new(path, data):
    assert Path(path).parent == ROOT
    with Path(path).open('x') as h:
        h.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

def exact(path, expected):
    got = identity(path)
    diff = {k: {'expected': expected[k], 'actual': got[k]} for k in FIELDS
            if k in expected and expected[k] != got[k]}
    assert not diff, (str(path), diff)
    return got

def external_records():
    coverage = load(ROOT / 'source-reading-coverage.json')
    reuse = load(ROOT / 'reuse-and-identity-verification.json')
    rows = {}
    def add(path, expected, role):
        path = str(Path(path))
        got = exact(path, expected)
        assert not Path(path).is_relative_to(ROOT)
        if path in rows:
            assert rows[path]['identity'] == got
            rows[path]['roles'].append(role)
        else:
            rows[path] = {'path': path, 'identity': got, 'roles': [role]}
    for r in coverage['source_records']:
        add(r['path'], r['identity'], 'Explicit delivered old source; reading scope in coverage record ' + str(r['record']))
    for name, r in reuse['reuse_records'].items():
        add(r['exact_prior_alias'], r['member_guard']['identity'], 'Exact same-person prior full-scope alias for ' + name)
    for r in reuse['old_freeze_identity_guards']:
        add(r['path'], r['identity'], 'Own old freeze identity; selected member evidence only, no full payload replay')
    for r in reuse['current_evidence_objects']:
        add(r['path'], r['identity'], 'Own selected semantic reading-evidence object; current domains expressly recorded')
    add(ORIGINAL_LOCATOR, coverage['pure_locator_identity'], 'Only authorized candidate-directory non-source object: pure old-source locator')
    assert len(rows) == 58
    return [rows[k] for k in sorted(rows)]

def resident_files(exclude):
    paths = sorted(ROOT.iterdir())
    assert all(p.is_file() for p in paths)
    return [p for p in paths if p.name not in exclude]

def resident_record(path):
    return {'path': str(path), 'identity': identity(path), 'roles': ['Resident independent old-source preparation object']}

phase = sys.argv[1]
assert phase in ('prepare', 'freeze')
assert not FREEZE.exists(), 'Refuse to alter or rerun an existing preparation freeze'
externals = external_records()
if phase == 'prepare':
    assert not PRE.exists(), 'Refuse to overwrite prefreeze verification'
    residents = [resident_record(p) for p in resident_files({'prefreeze-verification.json', 'preparation-freeze.json'})]
    assert len(residents) == 11
    write_new(PRE, {
        'kind': 'Actual prefreeze UTF-8/identity/fileset check; no mathematics or candidate intake',
        'actor': '/root/main_frontier_audit', 'checked_utc': datetime.now(timezone.utc).isoformat(),
        'resident_baselines': residents, 'external_guarded_paths': [r['path'] for r in externals],
        'resident_baseline_count': len(residents), 'external_count': len(externals),
        'external_partition': {'delivered_old_sources':38, 'same_person_prior_aliases':14,
                               'own_freeze_identities':3, 'own_reading_evidence':2, 'original_pure_locator':1},
        'source_member_guard_record': 'reuse-and-identity-verification.json',
        'old_member_relationships_recomputed_in_this_invocation': False,
        'all_external_identities_recomputed_in_this_invocation': True,
        'identity_differences': [], 'mathematical_programs':0, 'received_helper_execution':0,
        'new_remote_GETs':0, 'candidate_received_or_read':False, 'PGR_verdict':None})
    print(json.dumps({'phase':phase, 'prefreeze_identity':identity(PRE),
                      'resident_baselines':len(residents), 'external_checks':len(externals), 'differences':0}))
else:
    pre = load(PRE)
    paths = resident_files({'prefreeze-verification.json', 'preparation-freeze.json'})
    assert {str(p) for p in paths} == {r['path'] for r in pre['resident_baselines']}
    for r in pre['resident_baselines']:
        exact(r['path'], r['identity'])
    assert [r['path'] for r in externals] == pre['external_guarded_paths']
    residents = [resident_record(p) for p in resident_files({'preparation-freeze.json'})]
    bound = residents + externals
    assert len(residents) == 12 and len(bound) == 70
    write_new(FREEZE, {
        'kind': 'Immutable independent PGR old-source preparation; candidate not received',
        'actor': '/root/main_frontier_audit', 'frozen_utc': datetime.now(timezone.utc).isoformat(),
        'directory': str(ROOT), 'bound_count': len(bound), 'resident_bound_count': len(residents),
        'external_bound_count': len(externals), 'resident_files_including_this_freeze':len(residents)+1,
        'current_complete_source_objects':24, 'current_complete_source_LF':5702,
        'same_person_complete_reused_objects':14, 'same_person_complete_reused_LF':3282,
        'scope': 'All 38 explicit old objects; three probability laws and complete-current passage separated; no source review vote inherited.',
        'semantic_readback_record': 'final-readback.md', 'execution_record':'execution-and-contact.md',
        'current_candidate_contact':False, 'PGR_verdict':None, 'new_ancestor_review_votes':0,
        'blind_review_claim':False, 'old_deep_payload_collections_reexecuted':0,
        'mathematical_programs':0, 'received_helper_execute_import_source':0,
        'new_remote_GETs':0, 'remote_peer_or_old_frozen_writes':0, 'original_problem':'OPEN',
        'prefreeze_verification_identity':identity(PRE), 'bound_objects':bound,
        'this_freeze_excluded_from_own_hash_list':True})
    for r in bound:
        exact(r['path'], r['identity'])
    assert len(resident_files(set())) == 13
    print(json.dumps({'phase':phase, 'freeze_identity':identity(FREEZE), 'bound_count':len(bound),
        'resident_bound':len(residents), 'external_bound':len(externals),
        'resident_files_including_freeze':13, 'postwrite_identity_differences':0,
        'fileset_differences':0, 'frozen_utc':load(FREEZE)['frozen_utc']}))
