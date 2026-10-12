from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/gcv-review-author-acceptance')
REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/gcv-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-even-variance-actual-selector')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/next-colored-fk-review-preparation')
QPF = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-actual-fk-feedback-comparison/qpf-freeze.json')
FIELDS = ['bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob']
PINS = {
    REVIEW / 'review-freeze.json': 'b99c854f3d57625a247e65891c9555451bc50c1d5524bcc8b6c59bbceb4fb434',
    REVIEW / 'complete-independent-review.md': '4de527c4ea7e386616e43e3b0c40f0dbce840c43440093a5a23aac9d22748b73',
    AUTHOR / 'gcv-freeze.json': 'f9158946ffa6c761921ca0bdaef31a95b37d03459cc162a423adf075c332ba47',
    AUTHOR / 'curie-weiss-gaussian-field-and-colored-variance-gap.md': '92dbc0c1068422b86f88f540e52ef34f979054deddf0e798526b896ec59272b2',
    PREP / 'preparation-freeze.json': 'cf0e216e1a5693c6437d827c5a3f8a41ce8761fe0728a3903c269cc0af44e5a6',
    QPF: '9365a7fbf2d5fcc443e64dd1b84cf21dce2cd5599a008db9145720cf2e8c11ee',
}

def read_json(p):
    return json.loads(p.read_text(encoding='utf-8'))

def ident(p):
    b = p.read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def check(p, expected):
    got = ident(p)
    diff = {k: [expected[k], got[k]] for k in FIELDS if k in expected and expected[k] != got[k]}
    if diff:
        raise ValueError((str(p), diff))
    return {'path': str(p), **got, 'differences': {}}

def resolve(root, p):
    q = Path(p)
    return q if q.is_absolute() else root / q

def members(d):
    return next(d[k] for k in ['bound_objects', 'bound_files', 'files', 'bound'] if k in d)

def manifest_checks(p):
    d = read_json(p)
    checks = [check(resolve(p.parent, r['path']), r) for r in members(d)]
    actual = sorted(str(f.relative_to(p.parent)) for f in p.parent.rglob('*') if f.is_file())
    if actual != sorted(d['resident_files_including_freeze']):
        raise ValueError(('file set', str(p)))
    if len(checks) != d['bound_count']:
        raise ValueError(('bound count', str(p)))
    return d, checks, actual

def new_json(p, d):
    with p.open('x', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write('\n')

def guard():
    pins = [check(p, {'sha256': h}) for p, h in PINS.items()]
    rd, rchecks, rfiles = manifest_checks(REVIEW / 'review-freeze.json')
    ad, achecks, afiles = manifest_checks(AUTHOR / 'gcv-freeze.json')
    check(AUTHOR / 'gcv-freeze.json', rd['candidate_freeze_identity'])
    check(AUTHOR / 'curie-weiss-gaussian-field-and-colored-variance-gap.md', rd['candidate_main_identity'])
    intake = read_json(REVIEW / 'candidate-intake.json')
    scopes = read_json(REVIEW / 'source-and-object-coverage.json')
    paths = [r['path'] for r in achecks]
    if paths != [r['path'] for r in intake['direct_checks']]:
        raise ValueError('candidate intake path sequence')
    if paths != [r['absolute_path'] for r in scopes['candidate_objects']]:
        raise ValueError('candidate object scope sequence')
    for r in intake['direct_checks']:
        check(Path(r['path']), r['identity'])
    prep = read_json(PREP / 'preparation-freeze.json')
    prep_identities = read_json(PREP / 'source-identities.json')
    prep_by_label = {r['label']: r for r in prep_identities['records']}
    source_copies = []
    for r in intake['old_source_copy_checks']:
        c, o = Path(r['copy']), Path(r['old_original'])
        expected = prep_by_label[r['same_actor_preparation_source_label']]['identity']
        check(c, expected)
        check(o, expected)
        if c.read_bytes() != o.read_bytes():
            raise ValueError(('source copy', str(c)))
        source_copies.append({'copy': str(c), 'original': str(o),
                              'preparation_label': r['same_actor_preparation_source_label'],
                              'bytes_and_preparation_identity_equal': True})
    retained_scopes = []
    for r in scopes['candidate_objects']:
        if 'same_actor_preparation_record_label' in r:
            label = r['same_actor_preparation_record_label']
            check(Path(r['absolute_path']), prep_by_label[label]['identity'])
            retained_scopes.append({'object': r['object'], 'path': r['absolute_path'],
                                    'preparation_label': label, 'identity_equal': True,
                                    'author_inherits_reviewer_reading': False})
    prep_members = []
    for r in scopes['same_actor_preparation_payloads']:
        p = Path(r['path'])
        found = [m for m in members(prep) if resolve(PREP, m['path']).resolve() == p.resolve()]
        if len(found) != 1:
            raise ValueError(('preparation membership', str(p)))
        check(p, found[0])
        check(p, r['identity'])
        prep_members.append({'path': str(p), 'membership_and_identity_equal': True})
    cov = read_json(REVIEW / 'formula-and-request-coverage.json')
    lines = (AUTHOR / 'curie-weiss-gaussian-field-and-colored-variance-gap.md').read_text().splitlines(keepends=True)
    if [r['formula'] for r in cov['formula_records']] != ['GCV' + str(i) for i in range(1, 23)]:
        raise ValueError('formula labels')
    for r in cov['formula_records']:
        a, b = r['main_LF_range']
        if ''.join(lines[a - 1:b]).rstrip('\n') != r['complete_display']:
            raise ValueError(('display text', r['formula']))
    union = []
    for r in cov['complete_contiguous_body_groups']:
        a, b = r['main_LF_range']
        union.extend(range(a, b + 1))
    if union != list(range(1, len(lines) + 1)):
        raise ValueError('continuous body coverage')
    requests = (AUTHOR / 'complete-independent-review-request.md').read_text().splitlines()
    for r in cov['request_records']:
        if requests[r['request_LF'] - 1] != r['complete_request']:
            raise ValueError(('request text', r['request']))
    preguard = read_json(REVIEW / 'prefreeze-verification.json')
    preguard_rows = [check(REVIEW / r['path'], r) for r in preguard['resident_payloads_at_guard']]
    return {
        'kind': 'Actual GCV author-reception direct identity and document-coverage verification',
        'actor': '/root/selected_spin_route', 'verified_utc': datetime.now(timezone.utc).isoformat(),
        'pinned_identity_checks': pins,
        'review_bound_checks': rchecks, 'review_bound_count': len(rchecks),
        'review_resident_files': rfiles,
        'author_bound_checks': achecks, 'author_bound_count': len(achecks),
        'author_resident_files': afiles,
        'source_copy_triples': source_copies,
        'retained_reviewer_scope_identity_checks': retained_scopes,
        'selected_preparation_member_checks': prep_members,
        'review_prefreeze_payload_checks': preguard_rows,
        'formula_exact_text_count': len(cov['formula_records']),
        'complete_body_group_count': len(cov['complete_contiguous_body_groups']),
        'complete_body_LF': len(lines), 'request_exact_text_count': len(cov['request_records']),
        'scope_object_path_sequence_count': len(paths),
        'differences': 0, 'ancestor_full_packages_reexecuted': 0,
        'reviewer_or_root_reading_and_checks_inherited': False,
        'QPF_frozen_bytes_unchanged': True, 'mathematical_programs': 0,
        'received_helpers_executed_imported_sourced': 0, 'old_or_remote_writes': 0,
        'scope': 'UTF-8 identities, exact text and path/range metadata only; no formula was evaluated. This author separately read all review semantics.'
    }

def freeze():
    proof = read_json(ROOT / 'verification.json')
    if proof['differences'] != 0:
        raise ValueError('verification differences')
    resident = sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name != 'acceptance-freeze.json')
    external = {p for p in REVIEW.iterdir() if p.is_file()}
    external.update(AUTHOR / n for n in [
        'gcv-freeze.json', 'curie-weiss-gaussian-field-and-colored-variance-gap.md',
        'source-reading-and-contribution-ledger.md', 'primary-reading-and-application.md',
        'complete-independent-review-request.md', 'execution-and-contact.md', 'author-readback.md'])
    external.add(QPF)
    rows = [{'path': str(p.relative_to(ROOT)), 'residency': 'resident', **ident(p)} for p in resident]
    rows += [{'path': str(p), 'residency': 'external', **ident(p)} for p in sorted(external)]
    d = {'kind': 'Immutable GCV-v1 author acceptance after complete actual review reception',
         'actor': '/root/selected_spin_route', 'frozen_utc': datetime.now(timezone.utc).isoformat(),
         'author_accepts_scoped_review': True, 'author_objections': [], 'candidate_changes': 0,
         'review_verdict_received': 'PASS within stated scope',
         'existing_independent_GCV_votes': 1, 'new_independent_votes_from_this_acceptance': 0,
         'independent_reviewer': '/root/main_frontier_audit',
         'root_role': 'Coordination and reception; no GCV proof contribution or new vote',
         'QPF_frozen_before_GCV_review_body_read': True,
         'verification_path': 'verification.json', 'verification_differences': 0,
         'bound_count': len(rows), 'resident_bound_count': len(resident), 'external_bound_count': len(external),
         'resident_files_including_freeze': [str(p.relative_to(ROOT)) for p in resident] + ['acceptance-freeze.json'],
         'bound_objects': rows, 'original_problem': 'OPEN',
         'mathematical_programs': 0, 'received_helpers_execution_import_source': 0,
         'old_frozen_files_changed': 0, 'remote_or_peer_writes': 0}
    new_json(ROOT / 'acceptance-freeze.json', d)
    print(json.dumps({'freeze': ident(ROOT / 'acceptance-freeze.json'), 'bound_count': len(rows),
                      'resident_files': len(resident) + 1, 'external_bound_count': len(external)}))

def verify():
    p = ROOT / 'acceptance-freeze.json'
    d, checks, files = manifest_checks(p)
    fresh = guard()
    print(json.dumps({'verified_utc': datetime.now(timezone.utc).isoformat(),
                      'freeze': ident(p), 'acceptance_bound_count': len(checks),
                      'acceptance_resident_files': len(files),
                      'review_bound_count': fresh['review_bound_count'],
                      'author_bound_count': fresh['author_bound_count'],
                      'source_copy_triples': len(fresh['source_copy_triples']),
                      'retained_scope_identities': len(fresh['retained_reviewer_scope_identity_checks']),
                      'prep_members': len(fresh['selected_preparation_member_checks']),
                      'differences': 0, 'writes_in_verify': 0}))

mode = sys.argv[1]
if mode == 'guard':
    d = guard()
    new_json(ROOT / 'verification.json', d)
    print(json.dumps({'verified_utc': d['verified_utc'], 'review_bound_count': d['review_bound_count'],
                      'author_bound_count': d['author_bound_count'],
                      'review_files': len(d['review_resident_files']), 'author_files': len(d['author_resident_files']),
                      'source_copy_triples': len(d['source_copy_triples']),
                      'retained_scope_identities': len(d['retained_reviewer_scope_identity_checks']),
                      'prep_members': len(d['selected_preparation_member_checks']),
                      'formula_texts': d['formula_exact_text_count'], 'body_groups': d['complete_body_group_count'],
                      'request_texts': d['request_exact_text_count'], 'differences': 0}))
elif mode == 'freeze':
    freeze()
elif mode == 'verify':
    verify()
else:
    raise ValueError('unknown mode')
