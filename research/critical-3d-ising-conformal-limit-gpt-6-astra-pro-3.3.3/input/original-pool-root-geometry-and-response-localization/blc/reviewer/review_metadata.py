"""BLC reviewer-owned document metadata. No received code or mathematics.

Read this complete file before its first UV invocation. Only REVIEW is writable.
The program hashes bytes, compares explicit manifests and emits review metadata.
It never imports, executes or adapts a source helper and never calls a network.
"""

from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
REVIEW = BASE / 'oct11-selected-spin-route/blc-review'
AUTHOR = BASE / 'oct11-main-frontier-audit/post-bpt-branching-response-route'
PREP = BASE / 'oct11-selected-spin-route/branching-review-preparation'
MAIN = 'local-plaquette-abundance-and-the-original-pool-response.md'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
HAND_MAIN = {'bytes': 30241, 'LF': 377,
             'sha256': 'db063f9ce5fbc0d0134ffdde37240fef8272bc5f993780e86fa416a17f5f48e8',
             'git_blob': 'a476f31b810a9d63135a394999a44a6fc8c5e32b'}
HAND_FREEZE = {'bytes': 25349, 'LF': 613,
               'sha256': 'ed09cfcc87983b1cc5635f3d162dbfd817b748b8d2e2fcc263a3047d9a007daa',
               'git_blob': '4e9f45ff8ed81fbd8fcce871587feaddb29d972d'}
HAND_PREP = {'bytes': 30235, 'LF': 811,
             'sha256': 'e8e706871a68b35c4d23d8971055bdc56ab88a497bc55f1e437cb5af34924f21',
             'git_blob': '5fa047ae60fb61b63f7259daacf88a4654d14a85'}


def now():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write_new(name, value):
    path = REVIEW / name
    with path.open('x', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')


def run_verification():
    checks = []

    def check(label, actual, expected):
        checks.append({'label': label, 'actual': actual, 'expected': expected,
                       'equal': actual == expected})

    def check_bytes(path, expected, label):
        actual = identity(path)
        check(label, {k: actual[k] for k in KEYS if k in expected},
              {k: expected[k] for k in KEYS if k in expected})
        return actual

    check_bytes(AUTHOR / MAIN, HAND_MAIN, 'handed main')
    check_bytes(AUTHOR / 'candidate-freeze.json', HAND_FREEZE, 'handed author freeze')
    check_bytes(PREP / 'preparation-freeze.json', HAND_PREP, 'own frozen preparation')
    af = read_json(AUTHOR / 'candidate-freeze.json')
    pf = read_json(PREP / 'preparation-freeze.json')
    prep_record = read_json(PREP / 'source-and-personal-verification.json')
    source_record = read_json(AUTHOR / 'source-reading-register.json')
    author_bound = []
    for row in af['bindings']:
        p = row['absolute_path']
        actual = check_bytes(p, row, 'author binding ' + p)
        author_bound.append({'path': p, 'class': row['binding_class'], 'identity': actual})
    prep_bound = []
    for row in pf['bound_objects']:
        p = row['path']
        actual = check_bytes(p, row['identity'], 'preparation binding ' + p)
        prep_bound.append({'path': p, 'class': row['residency'], 'identity': actual})
    check('author bound count', len(af['bindings']), 52)
    check('own preparation bound count', len(pf['bound_objects']), 50)
    author_files = sorted(str(p.relative_to(AUTHOR)) for p in AUTHOR.rglob('*') if p.is_file())
    prep_files = sorted(str(p.relative_to(PREP)) for p in PREP.rglob('*') if p.is_file())
    check('author exact resident file set', author_files,
          sorted(af['resident_relative_paths_excluding_freeze'] + ['candidate-freeze.json']))
    check('own preparation exact resident file set', prep_files,
          sorted(pf['resident_files_including_freeze']))
    check('author resident size', len(author_files), 30)
    check('own preparation resident size', len(prep_files), 9)
    old_by_id = {row['id']: row for row in prep_record['source_objects']}
    sources = []
    for row in source_record['sources']:
        source_id = row['id']
        old = old_by_id[source_id]
        actual = identity(row['identity']['absolute_path'])
        check('author source / own preparation identity ' + source_id, actual, old['identity'])
        check('author source / own preparation exact path ' + source_id,
              row['identity']['absolute_path'], old['path'])
        sources.append({'id': source_id, 'path': old['path'], 'identity': actual,
                        'own_preparation_record': str(PREP / 'source-and-personal-verification.json'),
                        'own_preparation_reading': old['current_reading'],
                        'own_preparation_personal_reuse': old['personal_reuse'],
                        'source_locator_provenance': old['locator_provenance'],
                        'current_review_scope': 'See source-reading-and-scope.md; no author/root reading inherited.'})
    check('source IDs equal preparation IDs', sorted(row['id'] for row in sources), sorted(old_by_id))
    check('source object count', len(sources), 21)
    ctx = AUTHOR / 'peer338-context'
    c = read_json(ctx / 'peer338-fixed-commit.json')
    ts = {name: read_json(ctx / ('peer338-' + name + '-tree.json'))
          for name in ('root', 'research', 'unit', 'work', 'msg')}

    def leaf(tree, name):
        matches = [row for row in ts[tree]['tree'] if row['path'] == name]
        if len(matches) != 1:
            raise ValueError('Nonunique explicitly requested tree leaf: ' + tree + '/' + name)
        return matches[0]

    check('captured fixed commit', c['sha'], 'a55f101d6bedfb2343391a50de0b8e6659af19f8')
    check('captured commit to root', c['tree']['sha'], ts['root']['sha'])
    for parent, child, name in (
        ('root', 'research', 'research'),
        ('research', 'unit', 'critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8'),
        ('unit', 'work', 'work'), ('unit', 'msg', 'msg')):
        check('captured tree link ' + parent + '/' + child, leaf(parent, name)['sha'], ts[child]['sha'])
    selected_leaves = []
    for tree, name, local in (
        ('root', 'AGENTS.md', 'peer338-agents.md'),
        ('unit', 'ENTRY.md', 'peer338-entry.md'),
        ('work', 'parity-cluster-matching-response-batch-36.md', 'peer338-b36-main.md'),
        ('msg', 'review-parity-cluster-matching-batch-36.md', 'peer338-b36-review.md'),
        ('msg', 'formation-parity-cluster-matching-batch-36.md', 'peer338-b36-formation.md')):
        row = leaf(tree, name)
        actual = identity(ctx / local)
        check('captured leaf bytes/blob ' + name,
              {'bytes': actual['bytes'], 'git_blob': actual['git_blob']},
              {'bytes': row['size'], 'git_blob': row['sha']})
        selected_leaves.append({'tree': tree, 'path': name, 'local': str(ctx / local),
                                'selected_tree_row': row, 'identity': actual})
    check('extra AGENTS copy', identity(ctx / 'peer338-agents.md'), old_by_id['agents']['identity'])
    main_text = (AUTHOR / MAIN).read_text(encoding='utf-8')
    formula_labels = re.findall(r'\\tag\{BLC(\d+)(?:,[^}]*)?\}', main_text)
    check('all main display labels, metadata only', formula_labels, [str(i) for i in range(1, 31)])
    request_text = (AUTHOR / 'complete-independent-review-request.md').read_text(encoding='utf-8')
    request_labels = re.findall(r'^\s*(\d+)\.', request_text, re.M)
    check('all request labels, metadata only', request_labels, [str(i) for i in range(1, 11)])
    differences = [row for row in checks if not row['equal']]
    result = {'kind': 'BLC independent reviewer current direct identity checks, not mathematics',
              'actor': '/root/selected_spin_route', 'checked_utc': now(),
              'candidate_freeze': {'path': str(AUTHOR / 'candidate-freeze.json'), 'identity': identity(AUTHOR / 'candidate-freeze.json')},
              'own_preparation_freeze': {'path': str(PREP / 'preparation-freeze.json'), 'identity': identity(PREP / 'preparation-freeze.json')},
              'author_bound': author_bound, 'preparation_bound': prep_bound,
              'author_resident_files': author_files, 'preparation_resident_files': prep_files,
              'source_objects': sources, 'captured_selected_leaves': selected_leaves,
              'checks': checks, 'check_count': len(checks), 'differences': differences,
              'limits': 'Local byte checks of 52 author and 50 own-preparation bindings, 21 direct source joins, selected captured tree fields. No own remote GET, received helper, mathematical program or deep ancestor replay. Prose controls actual reading and verdict.'}
    return result


def freeze_review():
    checked = run_verification()
    if checked['differences']:
        raise ValueError('Current direct verification differs; freeze aborted.')
    old_report = read_json(REVIEW / 'candidate-and-source-verification.json')
    for key in ('author_bound', 'preparation_bound', 'author_resident_files', 'preparation_resident_files', 'source_objects'):
        if checked[key] != old_report[key]:
            raise ValueError('Input changed since reviewer verification: ' + key)
    direct = {}
    for key in ('author_bound', 'preparation_bound'):
        for row in checked[key]:
            direct[row['path']] = row['identity']
    for p in (AUTHOR / 'candidate-freeze.json', PREP / 'preparation-freeze.json'):
        direct[str(p)] = identity(p)
    resident = sorted(p for p in REVIEW.rglob('*') if p.is_file())
    if any(p.name == 'review-freeze.json' for p in resident):
        raise ValueError('Review freeze already exists.')
    for p in resident:
        direct[str(p)] = identity(p)
    bound = [{'path': p, 'residency': 'resident' if Path(p).is_relative_to(REVIEW) else 'external',
              'identity': ident} for p, ident in sorted(direct.items())]
    frozen = {'kind': 'BLC-v1 complete independent review; immutable after handoff',
              'actor': '/root/selected_spin_route', 'frozen_utc': now(),
              'candidate_proof_author': '/root/main_frontier_audit', 'root_role': 'coordination, no proof/repair/vote',
              'verdict': 'PASS within the explicitly stated scope',
              'mandatory_revisions': 0, 'blockers': 0, 'unresolved_math_objections': 0,
              'candidate_proof_repairs': 0, 'independent_review_votes': 1,
              'display_coverage': 30, 'continuous_body_blocks': 19, 'request_groups': 10,
              'current_check_count': checked['check_count'], 'current_differences': [],
              'source_scope': '21 exact own preparation bases, explicit targeted refreshes and all current candidate records; no inherited reading or vote.',
              'current_display_clips': 4, 'all_display_clips_recovered': True,
              'received_helpers_or_math_programs': 0, 'own_remote_or_primary_GETs': 0,
              'old_peer_remote_writes': 0, 'original_problem': 'OPEN',
              'bound_count': len(bound),
              'resident_bound_count': len(resident),
              'external_bound_count': len(bound) - len(resident),
              'resident_files_including_freeze': [str(p.relative_to(REVIEW)) for p in resident] + ['review-freeze.json'],
              'bound_objects': bound, 'freeze_excludes_itself': True}
    write_new('review-freeze.json', frozen)
    return {'path': str(REVIEW / 'review-freeze.json'), 'identity': identity(REVIEW / 'review-freeze.json'),
            'bound_count': len(bound), 'resident_files': len(resident) + 1,
            'frozen_utc': frozen['frozen_utc'], 'direct_checks': checked['check_count']}


def postcheck():
    f = read_json(REVIEW / 'review-freeze.json')
    differences = []
    for row in f['bound_objects']:
        if identity(row['path']) != row['identity']:
            differences.append(row['path'])
    files = sorted(str(p.relative_to(REVIEW)) for p in REVIEW.rglob('*') if p.is_file())
    if files != sorted(f['resident_files_including_freeze']):
        differences.append('resident file set')
    return {'checked_utc': now(), 'bound_count': len(f['bound_objects']),
            'resident_file_count': len(files), 'differences': differences,
            'freeze_identity': identity(REVIEW / 'review-freeze.json')}


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('verify', 'freeze', 'postcheck'):
        raise SystemExit('Use verify, freeze or postcheck.')
    if sys.argv[1] == 'verify':
        report = run_verification()
        write_new('candidate-and-source-verification.json', report)
        print(json.dumps({'checked_utc': report['checked_utc'], 'checks': report['check_count'],
                          'differences': report['differences'], 'report_identity': identity(REVIEW / 'candidate-and-source-verification.json')}, ensure_ascii=False))
    elif sys.argv[1] == 'freeze':
        print(json.dumps(freeze_review(), ensure_ascii=False))
    else:
        print(json.dumps(postcheck(), ensure_ascii=False))
