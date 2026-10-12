from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
OWN = ROOT / 'oct12-all-real-bounded-matrix-complete-review'
CANDIDATE = ROOT / 'oct12-all-real-bounded-matrix-route'
FIRST = ROOT / 'oct12-all-real-matrix-review-preparation/preparation-freeze.json'
SECOND = ROOT / 'oct12-all-real-matrix-wmj-source-preparation/preparation-freeze.json'


def identity(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def normalize(value):
    return {'bytes': value['bytes'], 'LF': value.get('LF', value.get('lf')),
            'CR': value.get('CR', value.get('cr')),
            'final_LF': value.get('final_LF', value.get('final_lf')),
            'sha256': value['sha256'], 'git_blob': value['git_blob']}


def bounded_path(value):
    path = Path(value).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError('path outside the fixed delivered workspace')
    return path


def main():
    checks = []
    objects = {}
    differences = []

    def check(path, expected, source):
        path = bounded_path(path)
        actual = identity(path)
        discrepancy = {key: {'expected': val, 'actual': actual[key]}
                       for key, val in expected.items() if actual[key] != val}
        checks.append({'path': str(path), 'declaration': source, 'differences': discrepancy})
        objects[str(path)] = actual
        if discrepancy:
            differences.append(checks[-1])

    freeze = CANDIDATE / 'candidate-freeze.json'
    manuscript = CANDIDATE / 'all-real-bounded-density-whole-matrix.md'
    check(freeze, {'bytes': 15665, 'LF': 447,
          'sha256': '4a3f6446a19ae1276f68e7205f3e38181372cfe8394c4307fb634da365565d12',
          'git_blob': 'a440d918cc2258e32f46f0c4197dc6e6304d5293'}, 'formal root delivery')
    check(manuscript, {'bytes': 12675, 'LF': 160, 'CR': 0, 'final_LF': True,
          'sha256': 'b45b0300310bdd1aa5d1c1e7acab3855123068b7fcc88114b2c57ee04e2de2e3',
          'git_blob': '9b6e7dc9c13c9b5ff7d5e31ab14047395538c666'}, 'formal root delivery')
    packet = json.loads(freeze.read_text())
    if len(packet['members']) != 12 or len(packet['source_bindings']) != 23:
        raise ValueError('unexpected delivered cardinality')
    names = set()
    for row in packet['members']:
        relative = Path(row['relative_path'])
        if relative.is_absolute() or len(relative.parts) != 1:
            raise ValueError('unexpected candidate relative member')
        if str(relative) in names:
            raise ValueError('duplicate candidate member')
        names.add(str(relative))
        check(CANDIDATE / relative, normalize(row['identity']), str(freeze))
    expected_set = names | {freeze.name}
    actual_set = {path.name for path in CANDIDATE.iterdir()}
    if expected_set != actual_set:
        differences.append({'file_set': 'candidate', 'expected': sorted(expected_set),
                            'actual': sorted(actual_set)})
    for row in packet['source_bindings']:
        check(row['path'], normalize(row['identity']), 'candidate direct source binding')

    for path, digest in [
        (FIRST, 'b89635ddd9917cde69ea01514a76871a58c0bf141333a029ccced3410755cc52'),
        (SECOND, '48ae9f296dd7e837848caeb5030a146fa10cf39f77555c752f7baf445b6992c1'),
    ]:
        check(path, {'sha256': digest}, 'reviewer own preceding frozen preparation')
    prior_maps = []
    for path in (FIRST, SECOND):
        packet_prior = json.loads(path.read_text())
        prior_maps.append({row['path']: normalize(row['identity'])
                           for row in packet_prior['bound_objects']})
    retained_matches = []
    for row in packet['source_bindings']:
        key = row['path']
        for prep_index, mapping in enumerate(prior_maps):
            if key in mapping:
                check(key, mapping[key], 'same-reviewer preparation ' + str(prep_index + 1))
                retained_matches.append({'path': key, 'prior_preparation': prep_index + 1})
    for prep_index, preparation in enumerate((FIRST.parent, SECOND.parent)):
        for filename in ('old-source-contracts.md', 'old-wmj-source-contracts.md',
                         'source-reading-and-role-ledger.json'):
            path = preparation / filename
            if str(path) in prior_maps[prep_index]:
                check(path, prior_maps[prep_index][str(path)], 'own prior scope record')

    report = {
        'packet': 'ARB-v1 complete independent review: initial direct identity reception',
        'reviewer': '/root/blc_adoption_recovery',
        'checked_utc': datetime.now(timezone.utc).isoformat(),
        'scope': 'Finite identities and exact candidate set; zero mathematical checks by program.',
        'objects': [{'path': path, 'identity': value} for path, value in sorted(objects.items())],
        'checks': checks,
        'candidate_file_set': {'expected': sorted(expected_set), 'actual': sorted(actual_set)},
        'retained_own_preparation_matches': retained_matches,
        'identity_comparison_count': len(checks), 'file_set_comparison_count': 1,
        'distinct_object_count': len(objects), 'difference_count': len(differences),
        'differences': differences,
    }
    output = OWN / 'direct-candidate-and-source-reception.json'
    with output.open('x') as handle:
        handle.write(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'report': str(output), 'identity': identity(output),
                      'identity_comparisons': len(checks), 'sets': 1,
                      'distinct_objects': len(objects), 'differences': len(differences)}))
    if differences:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
