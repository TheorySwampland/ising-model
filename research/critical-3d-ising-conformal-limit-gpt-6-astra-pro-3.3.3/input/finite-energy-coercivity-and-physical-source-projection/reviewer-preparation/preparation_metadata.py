"""Self-written source identity/member and immutable preparation metadata. No mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review-preparation')
OWN = ROOT.parent
PEER = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/'
AUTHORITIES = [
    ('lts-prep', OWN / 'lts-review-preparation/preparation-freeze.json', 'bound_objects'),
    ('lts-review', OWN / 'lts-review/review-freeze.json', 'bound_objects'),
    ('gcv-author', OWN / 'next-even-variance-actual-selector/gcv-freeze.json', 'bound_objects'),
    ('gcv-acceptance', OWN / 'gcv-review-author-acceptance/acceptance-freeze.json', 'bound_objects'),
    ('gcv-sequence', OWN / 'gcv-review-author-acceptance-postfreeze/note-freeze.json', 'bound_objects'),
    ('eiv-author', OWN / 'next-original-colored-variance-comparison/candidate-freeze.json', 'bound'),
    ('eiv-acceptance', OWN / 'eiv-review-author-acceptance/acceptance-freeze.json', 'bound_objects'),
    ('bfv-acceptance', OWN / 'bfv-review-author-acceptance/acceptance-freeze.json', 'bound_objects'),
    ('wpv-acceptance', OWN / 'wpv-review-author-acceptance/acceptance-freeze.json', 'bound_objects'),
    ('b27-intake', OWN / 'post-b27-prefix-response-intake/intake-freeze.json', 'bound_objects'),
]
EVIDENCE = [
    'lts-review-preparation/source-reading-and-roles.md',
    'lts-review-preparation/old-mathematical-scope.md',
    'lts-review/source-reading-and-scope.md',
    'lts-review/final-readback.md',
    'gcv-review-author-acceptance/author-reading-and-execution.md',
    'next-even-variance-actual-selector/source-reading-and-contribution-ledger.md',
    'next-even-variance-actual-selector/primary-reading-and-application.md',
    'eiv-review-author-acceptance/author-reading-and-execution.md',
    'next-original-colored-variance-comparison/source-reading-and-contribution-ledger.md',
    'bfv-review-author-acceptance/author-reading-and-execution.md',
    'wpv-review-author-acceptance/author-reading-and-execution.md',
    'post-b27-prefix-response-intake/source-reading-records.json',
]
CHECKS = []


def ident(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def readj(path):
    return json.loads(path.read_text(encoding='utf-8'))


def writej(path, value):
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def check(label, actual, expected):
    equal = actual == expected
    CHECKS.append({'check': label, 'actual': actual, 'expected': expected, 'equal': equal})
    if not equal:
        raise AssertionError(CHECKS[-1])


def row_identity(row):
    mapping = {'lf': 'LF', 'cr': 'CR'}
    return {mapping.get(key, key): value for key, value in row.items()
            if mapping.get(key, key) in ident(b'')}


def resolve(manifest, row):
    path = Path(row['path'])
    return path if path.is_absolute() else manifest.parent / path


def membership(path, authorities):
    for label, manifest, data, rows in authorities:
        for row in rows:
            if resolve(manifest, row) == path:
                found = ident(path.read_bytes())
                expected = row_identity(row)
                check('exact direct old member: ' + str(path),
                      {key: found[key] for key in expected}, expected)
                return {'authority': label, 'manifest': str(manifest),
                        'member': row, 'path': str(path), 'identity': found}
    raise AssertionError('No direct old member for ' + str(path))


def audit():
    locator = readj(ROOT / 'old-source-locators.json')
    authorities = []
    authority_records = []
    for label, manifest, key in AUTHORITIES:
        data = readj(manifest)
        authorities.append((label, manifest, data, data[key]))
        authority_records.append({'label': label, 'path': str(manifest),
                                  'identity': ident(manifest.read_bytes()),
                                  'frozen_utc': data.get('frozen_utc'),
                                  'whole_ancestor_collection_reverified': False})
    relations = []
    for index, offered in enumerate(locator['objects'][:24]):
        if index == 9:
            continue
        wanted = offered['identity']['sha256']
        matches = [(label, manifest, row) for label, manifest, data, rows in authorities
                   for row in rows if row.get('sha256') == wanted]
        assert matches, offered['label']
        label, manifest, row = matches[0]
        path = resolve(manifest, row)
        actual = ident(path.read_bytes())
        expected = row_identity(row)
        check('prior member identity: ' + offered['label'],
              {key: actual[key] for key in expected}, expected)
        check('offered source / personal exact object: ' + offered['label'],
              Path(offered['path']).read_bytes() == path.read_bytes(), True)
        relations.append({'index': index, 'label': offered['label'],
                          'offered_path': offered['path'], 'personal_authority': label,
                          'personal_manifest': str(manifest), 'selected_member': row,
                          'personal_path': str(path), 'identity': actual,
                          'semantic_reading': 'The separately authored personal reading specification controls this claim.'})
    check('direct reused object relation count', len(relations), 23)
    evidence = [membership(OWN / name, authorities) for name in EVIDENCE]
    prior = OWN / 'post-b27-prefix-response-intake'
    frame_names = ['b26-parent-commit', 'b26-parent-root-tree',
                   'b26-parent-research-tree', 'b26-parent-unit-recursive']
    frame_records = [membership(prior / 'remote' / (name + '.body.json'), authorities)
                     for name in frame_names]
    frame = [readj(prior / 'remote' / (name + '.body.json')) for name in frame_names]
    commit, root_tree, research_tree, unit_tree = frame
    check('peer old fixed commit', commit['sha'], '241a5006ad5373d692c0702909e8e7b290e57b0d')
    check('peer old root chain', commit['tree']['sha'], root_tree['sha'])
    check('peer old research chain', next(r['sha'] for r in root_tree['tree'] if r['path'] == 'research'), research_tree['sha'])
    unit = PEER.split('/')[1]
    check('peer old unit chain', next(r['sha'] for r in research_tree['tree'] if r['path'] == unit), unit_tree['sha'])
    check('peer exact recursive tree complete', unit_tree['truncated'], False)
    leaves = {row['path']: row for row in unit_tree['tree']}
    peer_relations = []
    for offered in locator['objects'][24:]:
        path = offered['repository_path']
        assert path.startswith(PEER)
        leaf = leaves[path[len(PEER):]]
        check('peer actual fixed leaf: ' + offered['label'],
              (leaf['sha'], leaf['size'], leaf['type']),
              (offered['identity']['git_blob'], offered['identity']['bytes'], 'blob'))
        check('peer locator same actual fixed ref: ' + offered['label'], offered['repository_ref'], commit['sha'])
        peer_relations.append({'label': offered['label'], 'repository_ref': commit['sha'],
                               'repository_path': path, 'exact_actual_leaf': leaf})
    get = readj(ROOT / 'lts-acceptance-fixed-get.json')
    target = locator['objects'][9]
    check('fresh LTS acceptance GET status', get['isError'], False)
    check('fresh LTS acceptance returned blob', get['structuredContent']['sha'], target['identity']['git_blob'])
    decoded = get['structuredContent']['content'].encode('utf-8')
    check('fresh fixed LTS acceptance content / offered bytes', decoded == Path(target['path']).read_bytes(), True)
    check('fresh LTS acceptance fixed URL', get['structuredContent']['display_url'],
          'https://github.com/TheorySwampland/ising-model/blob/' + target['repository_ref'] + '/' + target['repository_path'])
    histories = []
    for label, length, size, sha, blob in [
        ('peer338-b23-formation', 145, 10207, 'a05b499e866d1aa11b32dca8ef56bc26b089293f8d8c69f38a59b69969da59a5', '8e2bd3112d41c11a64ebf22c33662172e7ee0502'),
        ('peer338-b25-formation', 139, 11025, 'c39b2f561be769391396bf1726ff7c5c4ffb95a6930e15d88d59feb6a1688025', '63073e08f0698ae0828cb615f456e94866ee430d')]:
        source = next(row for row in locator['objects'] if row['label'] == label)
        prefix = b''.join(Path(source['path']).read_bytes().splitlines(keepends=True)[:length])
        found = ident(prefix)
        check('exact historical formation prefix: ' + label,
              (found['bytes'], found['LF'], found['sha256'], found['git_blob']),
              (size, length, sha, blob))
        histories.append({'label': label, 'historical_prefix_identity': found,
                          'later_acceptance_not_retrodated': True})
    writej(ROOT / 'personal-evidence-verification.json', {
        'actor': '/root/selected_spin_route', 'verified_utc': datetime.now(timezone.utc).isoformat(),
        'method': 'Only this current self-written fully read metadata helper.',
        'check_count': len(CHECKS), 'mismatches': 0, 'checks': CHECKS,
        'authorities': authority_records, 'personal_source_relations': relations,
        'personal_reading_evidence': evidence, 'peer_fixed_frame_members': frame_records,
        'peer_exact_leaf_relations': peer_relations, 'historical_formations': histories,
        'fresh_fixed_LTS_acceptance_GET': {'path': str(ROOT / 'lts-acceptance-fixed-get.json'),
            'decoded_identity': ident(decoded), 'complete_body_read_separately': True},
        'whole_old_freezes_or_primary_audits_inherited': False,
        'FEP_candidate_contact': False, 'FEP_verdict': None})
    print(json.dumps({'checks': len(CHECKS), 'mismatches': 0, 'personal_relations': len(relations),
                      'personal_reading_evidence': len(evidence), 'old_authorities': len(authorities),
                      'peer_actual_fixed_leaves': len(peer_relations)}))


if __name__ == '__main__':
    {'audit': audit}[sys.argv[1]]()
