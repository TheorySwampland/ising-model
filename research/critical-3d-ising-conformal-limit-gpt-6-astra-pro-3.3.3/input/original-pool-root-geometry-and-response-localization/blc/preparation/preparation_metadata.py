"""Self-written document metadata only; no model calculation or received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
OWN = BASE / 'oct11-selected-spin-route'
ROOT = OWN / 'branching-review-preparation'
AUTHOR = BASE / 'oct11-main-frontier-audit'
OFFER = AUTHOR / 'post-bpt-branching-response-route'
LOCATORS = [
    (OFFER / 'old-source-locators.json', 'c4cc81cd4e403882a71223f94d12ac0aa3a10f34004b445b7e159ec1b81dadba'),
    (OFFER / 'old-source-locator-addendum.json', '2aa9155f6db6a9d1e7182f9ba36b594a05f72bcd3a2bb626c7c53ce93533f32f'),
]
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
FRESH = {'SG-main', 'SG-review', 'BPT-main-context', 'peer338-b36-main', 'peer338-b36-review', 'peer338-b36-formation'}
COMMON = {'agents', 'original-problem', 'bcr-main', 'bcr-review', 'rpc-main', 'rpc-review', 'CFK-main', 'CFK-review', 'SSG-main', 'SSG-review'}
EVIDENCE = [
    ('rce-review/source-reading-and-scope.md', 'rce-review/review-freeze.json'),
    ('rce-review/candidate-and-source-verification.json', 'rce-review/review-freeze.json'),
    ('rce-review-preparation/source-reading-and-roles.md', 'rce-review-preparation/preparation-freeze.json'),
    ('next-terminal-natural-observation/mpc-author-readback-record.md', 'next-terminal-natural-observation/mpc-freeze.json'),
    ('mpc-review-author-acceptance/selected-author-acceptance.md', 'mpc-review-author-acceptance/acceptance-freeze.json'),
    ('mpc-review-author-acceptance/actual-readback-and-integrity.json', 'mpc-review-author-acceptance/acceptance-freeze.json'),
    ('next-four-component-pool/ppd-author-readback.md', 'next-four-component-pool/ppd-freeze.json'),
    ('ppd-review-author-acceptance/selected-author-acceptance.md', 'ppd-review-author-acceptance/acceptance-freeze.json'),
]

def now():
    return datetime.now(timezone.utc).isoformat()

def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def normalized(record):
    value = record.get('identity', record)
    return {key: value[key] for key in KEYS if key in value}

def equal(actual, expected):
    return all(actual.get(key) == value for key, value in normalized(expected).items())

def members(path):
    data = read_json(path)
    for key in ('bound_objects', 'bound_files', 'files'):
        if isinstance(data.get(key), list):
            return data[key]
    raise ValueError('No known member array: ' + str(path))

def member_match(anchor, actual, path=None):
    found = []
    for row in members(anchor):
        if normalized(row).get('sha256') != actual['sha256']:
            continue
        candidate = row.get('absolute_path', row.get('path'))
        resolved = str((Path(anchor).parent / candidate).resolve()) if candidate else None
        found.append({'member_path': resolved, 'identity': normalized(row),
                      'same_requested_path': path is not None and resolved == str(Path(path).resolve()),
                      'identity_equal': equal(actual, row)})
    return found

def write_new(path, value):
    with Path(path).open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')

def verify():
    checks = []
    def check(label, passed):
        checks.append({'label': label, 'equal': bool(passed)})
    locator_rows = []
    for path, sha in LOCATORS:
        actual = identity(path)
        check('handed locator ' + path.name, actual['sha256'] == sha)
        locator_rows.append({'path': str(path), 'identity': actual})
    main, add = [read_json(path) for path, _ in LOCATORS]
    sources = main['source_objects'] + add['additional_old_objects']
    anchors = []
    for offered in main['identity_anchors']:
        path = offered.get('absolute_path', offered.get('path'))
        actual = identity(path)
        check('old anchor ' + path, equal(actual, offered))
        anchors.append({'path': path, 'identity': actual, 'scope': 'Relevant handed members only; no full descendant replay.'})
    rce_report = read_json(OWN / 'rce-review/candidate-and-source-verification.json')
    rce_sources = {row['id']: row for row in rce_report['source_joins']}
    rows = []
    for offered in sources:
        path = offered['absolute_path']
        source_id = offered.get('id', Path(path).stem)
        actual = identity(path)
        check('offered source ' + source_id, equal(actual, offered))
        old_anchor = offered.get('old_identity_authority')
        matches = member_match(old_anchor, actual, path) if old_anchor else []
        if old_anchor:
            check('offered member ' + source_id, bool(matches) and all(row['identity_equal'] for row in matches))
        reuse = None
        if source_id in COMMON:
            previous = rce_sources[source_id]
            reuse = {'evidence': str(OWN / 'rce-review/candidate-and-source-verification.json'),
                     'previous_id': source_id, 'previous_path': previous['path'],
                     'previous_identity': previous['identity'], 'identity_equal': equal(actual, previous['identity']),
                     'personal_reading_ledger': str(OWN / 'rce-review/source-reading-and-scope.md')}
        elif source_id == 'RCE-main-context':
            anchor = AUTHOR / 'post-cmu-positive-pool-response-route/candidate-freeze.json'
            previous = rce_report['candidate_freeze']['identity']
            reuse = {'evidence': str(OWN / 'rce-review/source-reading-and-scope.md'),
                     'reviewed_candidate_freeze': str(anchor), 'previous_identity': previous,
                     'identity_equal': equal(identity(anchor), previous),
                     'scope': 'Own completed full RCE review, later than the handed locator formation.'}
        elif source_id in {'MPC-main', 'PPD-main'}:
            subdir, freeze_name = ('next-terminal-natural-observation', 'mpc-freeze.json') if source_id == 'MPC-main' else ('next-four-component-pool', 'ppd-freeze.json')
            anchor = OWN / subdir / freeze_name
            previous = read_json(anchor)['main']
            reuse = {'evidence': str(anchor), 'previous_identity': normalized(previous),
                     'identity_equal': equal(actual, previous), 'scope': 'Own full author readback, separately member checked.'}
        elif source_id in {'MPC-review', 'PPD-review'}:
            subdir = 'mpc-review-author-acceptance' if source_id == 'MPC-review' else 'ppd-review-author-acceptance'
            evidence_path = OWN / subdir / 'selected-author-acceptance.md'
            previous_text = evidence_path.read_text(encoding='utf-8')
            reuse = {'evidence': str(evidence_path), 'exact_review_sha256': actual['sha256'],
                     'identity_equal': actual['sha256'] in previous_text,
                     'scope': 'Own complete review receipt expressly identifies this exact SHA256; not a new review vote.'}
        if source_id not in FRESH:
            check('personal full-reading reuse ' + source_id, reuse is not None and reuse['identity_equal'])
        rows.append({'id': source_id, 'path': path, 'identity': actual,
                     'locator_provenance': {key: offered[key] for key in ('locator', 'fixed_ref', 'repository_path', 'old_identity_authority') if key in offered},
                     'current_reading': 'Fresh complete body' if source_id in FRESH else 'Exact personal complete-reading reuse',
                     'old_member_matches': matches, 'personal_reuse': reuse,
                     'current_scope_source': 'source-reading-and-roles.md; no author/root reading inherited',
                     'status': 'Old context only' if source_id == 'BPT-main-context' or source_id.startswith('peer338-') else 'Old source or later personal RCE background; no new verdict'})
    evidence_rows = []
    own_anchors = {}
    for relative, authority in EVIDENCE:
        path, anchor = OWN / relative, OWN / authority
        actual = identity(path)
        matched = member_match(anchor, actual, path)
        check('own evidence member ' + relative, bool(matched) and any(row['same_requested_path'] and row['identity_equal'] for row in matched))
        evidence_rows.append({'path': str(path), 'identity': actual, 'anchor': str(anchor), 'members': matched,
                              'scope': 'Own precise prior reading evidence, full prose or selected old metadata fields as separately recorded.'})
        own_anchors[str(anchor)] = {'path': str(anchor), 'identity': identity(anchor), 'scope': 'Only these current evidence members and expressly recorded headers are consulted.'}
    for anchor, sha in [
        (OWN / 'rce-review/review-freeze.json', '46acc61b46cc65403dff8afa495721f435c3b7efd0b9977ae06fd4a4ac37e77f'),
        (OWN / 'rce-review-preparation/preparation-freeze.json', '9c9628afc7f17296ee2d1c242cb96457f29418112249fa5cfd786ecc13b38e59'),
        (OWN / 'next-terminal-natural-observation/mpc-freeze.json', 'b5e847045fc7deebac854a9e8352cd2219c644747f5702ba22db4bbf7d4af192'),
    ]:
        check('personal prior freeze ' + str(anchor), identity(anchor)['sha256'] == sha)
    check('21 complete old objects', len(rows) == 21)
    check('6 fresh complete body readings', sum(row['id'] in FRESH for row in rows) == 6)
    check('15 exact personal whole reuses', sum(row['id'] not in FRESH for row in rows) == 15)
    report = {'kind': 'Independent branching pure-old preparation: current direct metadata only',
              'actor': '/root/selected_spin_route', 'checked_utc': now(),
              'locators': locator_rows, 'old_anchors': anchors, 'source_objects': rows,
              'personal_evidence': evidence_rows, 'personal_anchors': list(own_anchors.values()),
              'peer_fixed_tree_provenance': add['peer338_fixed_tree_authority'],
              'peer_tree_scope': 'Offered old publication locator; local exact bytes and blob checked here, no own remote tree GET.',
              'deep_ancestor_sets_replayed': False, 'mathematical_programs': 0,
              'received_helper_execution_import_adaptation': 0, 'new_candidate_contact': False,
              'candidate_verdict': None, 'check_count': len(checks),
              'differences': [row for row in checks if not row['equal']], 'checks': checks}
    if report['differences']:
        raise ValueError(json.dumps(report['differences'], ensure_ascii=False))
    write_new(ROOT / 'source-and-personal-verification.json', report)
    print(json.dumps({'checked_utc': report['checked_utc'], 'checks': len(checks), 'differences': 0, 'identity': identity(ROOT / 'source-and-personal-verification.json')}))

def seal():
    report = read_json(ROOT / 'source-and-personal-verification.json')
    expected = {}
    for key in ('locators', 'old_anchors', 'source_objects', 'personal_evidence', 'personal_anchors'):
        for row in report[key]:
            expected[row['path']] = row['identity']
    checks = [{'path': path, 'equal': equal(identity(path), old)} for path, old in sorted(expected.items())]
    if not all(row['equal'] for row in checks):
        raise ValueError('A direct old object changed before seal')
    resident = sorted(path for path in ROOT.iterdir() if path.is_file())
    if (ROOT / 'preparation-freeze.json').exists():
        raise FileExistsError('Preparation already frozen')
    bound = [{'path': path, 'residency': 'external', 'identity': old} for path, old in sorted(expected.items())]
    bound += [{'path': str(path), 'residency': 'resident', 'identity': identity(path)} for path in resident]
    freeze = {'kind': 'Independent pure-old-source branching preparation; immutable after handoff',
              'actor': '/root/selected_spin_route', 'unit': 'Ising3.3.3', 'frozen_utc': now(),
              'whole_old_objects': 21, 'fresh_complete_body_reads': 6, 'exact_personal_whole_reuses': 15,
              'two_handed_locators': [str(path) for path, _ in LOCATORS],
              'old_source_anchors': 5, 'own_evidence_objects': len(report['personal_evidence']),
              'new_candidate_contact': False, 'new_proof_or_review_vote': 0, 'candidate_verdict': None,
              'original_problem': 'OPEN', 'received_helpers_or_math_programs': 0,
              'own_remote_or_primary_GETs': 0, 'old_peer_remote_writes': 0,
              'deep_ancestor_replay': False, 'source_scope': 'Current whole reads or exact personal reuse only; source-reading-and-roles.md controls the semantic scope.',
              'preseal_direct_checks': checks, 'bound_count': len(bound),
              'resident_bound_count': len(resident), 'external_bound_count': len(expected),
              'resident_files_including_freeze': [path.name for path in resident] + ['preparation-freeze.json'],
              'freeze_excludes_itself': True, 'bound_objects': bound}
    write_new(ROOT / 'preparation-freeze.json', freeze)
    print(json.dumps({'freeze': identity(ROOT / 'preparation-freeze.json'), 'bound_count': len(bound), 'files': len(resident) + 1, 'preseal_differences': 0}))

def post():
    path = ROOT / 'preparation-freeze.json'
    freeze = read_json(path)
    rows = [{'path': row['path'], 'equal': equal(identity(row['path']), row['identity'])} for row in freeze['bound_objects']]
    files = sorted(item.name for item in ROOT.iterdir() if item.is_file())
    rows.append({'fileset': files, 'equal': files == sorted(freeze['resident_files_including_freeze'])})
    print(json.dumps({'checked_utc': now(), 'freeze_identity': identity(path), 'checks': rows,
                      'check_count': len(rows), 'differences': sum(not row['equal'] for row in rows)}, ensure_ascii=False, indent=2))
    if not all(row['equal'] for row in rows):
        raise ValueError('Postfreeze mismatch')

if __name__ == '__main__':
    {'verify': verify, 'seal': seal, 'post': post}[sys.argv[1]]()
