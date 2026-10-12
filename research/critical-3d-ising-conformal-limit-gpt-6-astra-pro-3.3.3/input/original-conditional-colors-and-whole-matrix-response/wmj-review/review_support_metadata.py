from pathlib import Path
import hashlib
import json
import sys
from datetime import datetime, timezone

BASE = Path('/workspace/scratch/028fc82c1e64')
PACKET = BASE / 'oct12-whole-matrix-complete-review'
AUTHOR = BASE / 'oct12-query-restoration-positive-floor'
IDENTITY_KEYS = ('bytes', 'lf', 'cr', 'final_lf', 'sha256', 'git_blob')

def stamp():
    return datetime.now(timezone.utc).isoformat()

def measured(path):
    data = path.read_bytes()
    data.decode('utf-8', errors='strict')
    return {
        'bytes': len(data), 'lf': data.count(b'\n'),
        'cr': data.count(b'\r'), 'final_lf': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest(),
    }

def resolve(value):
    path = (BASE / value).resolve()
    path.relative_to(BASE)
    if not path.is_file():
        raise ValueError('Missing local file: ' + value)
    return path

def write_new(name, value):
    with (PACKET / name).open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')

def lower_keys(value):
    return {key.lower(): item for key, item in value.items()}

def run_bindings():
    checks = []
    assets = {}

    def see(value):
        path = resolve(value)
        relative = str(path.relative_to(BASE))
        current = measured(path)
        if relative in assets and assets[relative] != current:
            raise ValueError('Changed during binding: ' + relative)
        assets[relative] = current
        return current

    def check(label, expected, actual):
        ok = expected == actual
        checks.append({'label': label, 'ok': ok})
        if not ok:
            raise ValueError(json.dumps({'label': label, 'expected': expected, 'actual': actual}, ensure_ascii=False))

    def compare_identity(label, value, expected):
        actual = see(value)
        wanted = {key: item for key, item in lower_keys(expected).items() if key in IDENTITY_KEYS}
        observed = {key: actual[key] for key in wanted}
        check(label, wanted, observed)
        return actual

    receipt = json.loads((AUTHOR / 'source-identities.json').read_text())
    spec = json.loads((AUTHOR / 'source-spec.json').read_text())
    declared = {row['id']: row for row in spec['sources']}
    if len(declared) != 17 or len(receipt['sources']) != 17:
        raise ValueError('Unexpected declared source set')
    by_id = {}
    paths = {}
    for row in receipt['sources']:
        source = row['source']
        source_id = source['id']
        if source_id in by_id:
            raise ValueError('Repeated source identity')
        check('source specification matches receipt: ' + source_id, declared[source_id], source)
        by_id[source_id] = compare_identity('source receipt actual bytes: ' + source_id, source['path'], row['actual'])
        paths[source_id] = source['path']
    compare_identity('source specification actual identity', 'oct12-query-restoration-positive-floor/source-spec.json', receipt['source_spec_identity'])
    if len(receipt['checks']) != 31 or receipt['check_count'] != 31 or receipt['difference_count'] != 0:
        raise ValueError('Unexpected author pin-count declaration')
    for row in receipt['checks']:
        field = 'git_blob' if row['field'] == 'fixed_remote_blob' else row['field']
        actual = by_id[row['source_id']][field]
        check('independent pin: ' + row['source_id'] + '/' + row['field'],
              [row['expected'], row['expected'], True], [actual, row['actual'], row['ok']])

    prep = BASE / 'oct12-whole-matrix-review-preparation'
    prep_freeze_path = 'oct12-whole-matrix-review-preparation/preparation-freeze.json'
    compare_identity('own earlier preparation freeze', prep_freeze_path, {
        'bytes': 14902, 'lf': 672, 'cr': 0, 'final_lf': True,
        'sha256': 'af7d08d69890fa2d77eadc0aed87b53702ca9446b4917b70eb29a8442b56574f',
        'git_blob': '36413d7d00687a3797906a91e0fc6b535569c563',
    })
    prep_data = json.loads((BASE / prep_freeze_path).read_text())
    if len(prep_data['members']) != 20:
        raise ValueError('Unexpected old preparation member count')
    prep_names = []
    for row in prep_data['members']:
        path = prep / row['relative_path']
        relative = str(path.relative_to(BASE))
        prep_names.append(relative)
        compare_identity('old preparation member: ' + row['relative_path'], relative, row['identity'])
    prep_actual = sorted(str(path.relative_to(BASE)) for path in prep.rglob('*') if path.is_file())
    check('complete old preparation file set', sorted(prep_names + [prep_freeze_path]), prep_actual)

    note = BASE / 'oct12-whole-matrix-review-preparation-display-note'
    note_identity_path = 'oct12-whole-matrix-review-preparation-display-note/display-identity.json'
    compare_identity('display note identity anchor', note_identity_path, {
        'bytes': 1939, 'lf': 56, 'cr': 0, 'final_lf': True,
        'sha256': '5c256c07055136d2cb0b52f456700e565487cef6f3851dae31165cb57be800ad',
    })
    note_data = json.loads((BASE / note_identity_path).read_text())
    note_names = []
    for row in note_data['members_before_identity']:
        path = note / row['path']
        relative = str(path.relative_to(BASE))
        note_names.append(relative)
        compare_identity('display member: ' + row['path'], relative, row['identity'])
    compare_identity('unchanged original CR-bearing preparation prose', note_data['original_path'], note_data['original_identity'])
    note_actual = sorted(str(path.relative_to(BASE)) for path in note.rglob('*') if path.is_file())
    check('complete display note file set', sorted(note_names + [note_identity_path]), note_actual)

    for source_id in ('MPC-main', 'MPC-review', 'CMU-main', 'CMU-review', 'WD-main', 'WD-review'):
        old_copy = see('oct12-whole-matrix-review-preparation/sources/' + source_id + '.md')
        check('own prior whole-read copy matches current source: ' + source_id, by_id[source_id], old_copy)

    coverage = json.loads((PACKET / 'formula-and-request-coverage.json').read_text())
    expected_labels = ['WMJ' + str(number) for number in range(1, 22)]
    check('all declared display coverage labels', expected_labels, [row['id'] for row in coverage['displays']])
    main = (AUTHOR / 'actual-entry-positivity-and-whole-matrix-original-coefficient.md').read_text()
    labels_present_once = all(main.count(chr(92) + 'tag{' + label + '}') == 1 for label in expected_labels)
    check('actual manuscript display-label inventory', [True, 21], [labels_present_once, main.count(chr(92) + 'tag{WMJ')])
    check('all eight explicit risk requests covered', list(range(1, 9)), [row['id'] for row in coverage['review_request_risks']])

    result = {
        'packet': 'WMJ-v1 independent support binding', 'reviewer': '/root/p70_source_recovery',
        'formed_utc': stamp(), 'scope': 'Metadata only; mathematical judgments are manual and separate.',
        'check_count': len(checks), 'difference_count': 0, 'checks': checks,
        'external_bindings': [{'path': name, **identity} for name, identity in sorted(assets.items())],
        'external_binding_count': len(assets),
        'old_preparation_files': len(prep_actual), 'display_note_files': len(note_actual),
        'new_mathematical_source_votes': 0,
    }
    write_new('support-bindings.json', result)
    print(json.dumps({key: result[key] for key in ('formed_utc', 'check_count', 'difference_count', 'external_binding_count', 'old_preparation_files', 'display_note_files')}, ensure_ascii=False))

def run_seal():
    if (PACKET / 'review-freeze.json').exists():
        raise ValueError('Review is already frozen')
    intake = json.loads((PACKET / 'intake-identities.json').read_text())
    support = json.loads((PACKET / 'support-bindings.json').read_text())
    checks = []

    def verify(label, path, expected):
        actual = measured(resolve(path))
        wanted = {key: expected[key] for key in IDENTITY_KEYS}
        ok = actual == wanted
        checks.append({'label': label, 'path': path, 'ok': ok})
        if not ok:
            raise ValueError(json.dumps({'label': label, 'expected': wanted, 'actual': actual}, ensure_ascii=False))

    for row in intake['snapshot_register']:
        verify('unchanged received original', row['original'], row)
        verify('unchanged exact snapshot', row['snapshot'], row)
    for row in support['external_bindings']:
        verify('unchanged external source or preparation binding', row['path'], row)
    author_freeze = json.loads((AUTHOR / 'wmj-freeze.json').read_text())
    expected_files = sorted([row['path'] for row in author_freeze['members']] + ['oct12-query-restoration-positive-floor/wmj-freeze.json'])
    actual_files = sorted(str(path.relative_to(BASE)) for path in AUTHOR.rglob('*') if path.is_file())
    checks.append({'label': 'unchanged complete author file set', 'ok': expected_files == actual_files})
    if expected_files != actual_files:
        raise ValueError('Author file set changed')
    members = []
    for path in sorted(PACKET.rglob('*')):
        if path.is_file():
            current = measured(path)
            if current['cr'] != 0 or not current['final_lf']:
                raise ValueError('Unexpected CR or missing terminal LF: ' + str(path))
            members.append({'path': str(path.relative_to(PACKET)), **current})
    result = {
        'packet': 'WMJ-v1 complete independent nonauthor review',
        'reviewer': '/root/p70_source_recovery', 'unit': 'Ising 3.3.3',
        'frozen_utc': stamp(), 'verdict': 'PASS within the stated scope; unchanged WMJ-v1',
        'independent_whole_WMJ_votes': 1, 'additional_ancestor_votes': 0,
        'mandatory_findings': 0, 'blockers': 0, 'unresolved_mathematical_objections': 0,
        'mathematical_programs': 0, 'received_programs_executed': 0,
        'formal_review_remote_GETs': 0, 'formal_review_remote_writes': 0,
        'original_problem': 'OPEN',
        'members': members, 'member_count_excluding_freeze': len(members),
        'resident_files_including_freeze': len(members) + 1,
        'final_direct_checks': checks, 'final_direct_check_count': len(checks),
        'difference_count': 0,
    }
    write_new('review-freeze.json', result)
    print(json.dumps({
        'frozen_utc': result['frozen_utc'], 'members': len(members),
        'files_including_freeze': len(members) + 1, 'final_checks': len(checks),
        'differences': 0, 'freeze_identity': measured(PACKET / 'review-freeze.json'),
        'review_identity': measured(PACKET / 'complete-independent-review.md'),
    }, ensure_ascii=False))

if len(sys.argv) != 2 or sys.argv[1] not in ('bindings', 'seal'):
    raise SystemExit('Choose metadata phase bindings or seal')
if sys.argv[1] == 'bindings':
    run_bindings()
else:
    run_seal()
