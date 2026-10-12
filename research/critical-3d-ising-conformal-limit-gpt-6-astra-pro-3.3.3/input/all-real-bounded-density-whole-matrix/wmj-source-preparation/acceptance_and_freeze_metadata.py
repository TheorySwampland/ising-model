from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64')
OWN = ROOT / 'oct12-all-real-matrix-wmj-source-preparation'
ACCEPT = ROOT / 'oct12-whole-matrix-author-acceptance'
PRIOR = ROOT / 'oct12-all-real-matrix-review-preparation'
FIELDS = ('bytes', 'lf', 'cr', 'final_lf', 'sha256', 'git_blob')


def identity(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'lf': data.count(b'\n'), 'cr': data.count(b'\r'),
            'final_lf': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def save_new(path, value):
    with path.open('x') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def safe_path(value):
    path = Path(value).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError('invalid finite source path')
    return path


def compare(path, expected):
    actual = identity(path)
    if any(actual[key] != value for key, value in expected.items()):
        raise ValueError('identity mismatch: ' + str(path))
    return {'path': str(path), 'identity': actual}


def receive_acceptance():
    freeze = ACCEPT / 'author-acceptance-freeze.json'
    rows = [compare(freeze, {
        'bytes': 2259, 'lf': 74, 'cr': 0,
        'sha256': '576f551c69ee951e98091c246259c40790c30cac9df29069dc1623e9262bd671',
        'git_blob': '38131cbf055650abd4a710ac7e0c46dc2864e160',
    })]
    packet = json.loads(freeze.read_text())
    if packet['author'] != '/root/positive_response_recovery':
        raise ValueError('unexpected writing author')
    if len(packet['members']) != 6:
        raise ValueError('unexpected acceptance member count')
    names = set()
    for member in packet['members']:
        relative = Path(member['path'])
        if len(relative.parts) != 1 or relative.is_absolute():
            raise ValueError('unexpected acceptance member path')
        if str(relative) in names:
            raise ValueError('duplicate acceptance member')
        names.add(str(relative))
        rows.append(compare(ACCEPT / relative, {key: member[key] for key in FIELDS}))
    observed = {p.name for p in ACCEPT.iterdir()}
    expected = names | {freeze.name}
    if observed != expected:
        raise ValueError('acceptance file set mismatch')
    response = next(row for row in rows if row['path'].endswith('/actual-author-response.md'))
    if response['identity']['sha256'] != '1932dfdab29c990e3c8cd15aced3cd23ea8e84340a7f1cfb60891d26cd154d7c':
        raise ValueError('formal response pin mismatch')
    report = {
        'packet': 'WMJ writing-author acceptance direct source reception',
        'actor': '/root/blc_adoption_recovery',
        'checked_utc': datetime.now(timezone.utc).isoformat(),
        'scope': 'Seven direct frozen objects and one exact resident set; no replay of 221 historical author checks.',
        'direct_objects': rows, 'object_count': len(rows),
        'file_set_checks': 1, 'resident_files': sorted(observed), 'difference_count': 0,
        'new_mathematics': 0, 'new_review_votes': 0,
    }
    destination = OWN / 'actual-author-source-reception.json'
    save_new(destination, report)
    print(json.dumps({'report': str(destination), 'objects': len(rows), 'sets': 1,
                      'differences': 0, 'identity': identity(destination)}))


def seal():
    freeze = OWN / 'preparation-freeze.json'
    if freeze.exists():
        raise FileExistsError('preparation already frozen')
    ledger = json.loads((OWN / 'source-reading-and-role-ledger.json').read_text())
    if ledger['boundaries']['author_acceptance_not_yet_received']:
        raise ValueError('formal acceptance reception is still incomplete')
    source_rows = ledger['actually_complete_current_source_readings']
    source_rows += ledger['actual_author_acceptance_readings']
    initial = json.loads((OWN / 'direct-frozen-source-reception.json').read_text())
    preserved = {row['path']: row['identity'] for row in initial['rows']}
    retained = [PRIOR / 'preparation-freeze.json', PRIOR / 'old-source-contracts.md',
                PRIOR / 'source-reading-and-role-ledger.json',
                ROOT / 'oct12-peer336-wd-root-source-intake/source-main.md',
                ROOT / 'oct12-peer336-wd-root-source-intake/source-review.md']
    external = {}
    for row in source_rows:
        path = safe_path(row['path'])
        external[str(path)] = compare(path, row['identity'])
    for path in retained:
        external[str(path)] = compare(path, preserved[str(path)])
    bound = []
    resident = sorted(p for p in OWN.iterdir() if p.is_file())
    if len(resident) != len(list(OWN.iterdir())):
        raise ValueError('unexpected directory in preparation')
    for path in resident:
        item = identity(path)
        path.read_text()
        if item['cr'] != 0 or not item['final_lf']:
            raise ValueError('resident text convention mismatch')
        bound.append({'path': str(path), 'identity': item, 'residency': 'resident'})
    for path, row in sorted(external.items()):
        bound.append({'path': path, 'identity': row['identity'], 'residency': 'external_source'})
    packet = {
        'packet': 'WMJ second pure source preparation; actual author acceptance received',
        'actor': '/root/blc_adoption_recovery', 'unit': 'Ising 3.3.3',
        'frozen_utc': datetime.now(timezone.utc).isoformat(),
        'role': 'Source receiver only; no new mathematical derivation or review vote',
        'new_mathematics': 0, 'new_application_votes': 0, 'new_WMJ_votes': 0,
        'additional_ancestor_votes': 0, 'original_problem': 'OPEN',
        'new_application_accessed': False, 'live_author_acceptance_accessed': False,
        'bound_objects': bound, 'bound_object_count': len(bound),
        'direct_external_sources_rechecked': len(external), 'difference_count': 0,
        'resident_files_excluding_freeze': len(resident),
        'resident_files_including_freeze': len(resident) + 1,
    }
    save_new(freeze, packet)
    print(json.dumps({'freeze': str(freeze), 'identity': identity(freeze),
                      'bindings': len(bound), 'external': len(external),
                      'resident_including_freeze': len(resident) + 1, 'differences': 0}))


def check_frozen():
    freeze = OWN / 'preparation-freeze.json'
    packet = json.loads(freeze.read_text())
    expected_resident = {freeze.name}
    for row in packet['bound_objects']:
        path = safe_path(row['path'])
        compare(path, row['identity'])
        if row['residency'] == 'resident':
            expected_resident.add(path.name)
    actual = {path.name for path in OWN.iterdir()}
    if actual != expected_resident or len(actual) != packet['resident_files_including_freeze']:
        raise ValueError('frozen preparation file set mismatch')
    print(json.dumps({'checked_utc': datetime.now(timezone.utc).isoformat(),
                      'bindings': len(packet['bound_objects']), 'resident_files': len(actual),
                      'differences': 0, 'freeze_identity': identity(freeze)}))


if __name__ == '__main__':
    if sys.argv[1:] == ['receive']:
        receive_acceptance()
    elif sys.argv[1:] == ['seal']:
        seal()
    elif sys.argv[1:] == ['check']:
        check_frozen()
    else:
        raise SystemExit('expected receive, seal or check')
