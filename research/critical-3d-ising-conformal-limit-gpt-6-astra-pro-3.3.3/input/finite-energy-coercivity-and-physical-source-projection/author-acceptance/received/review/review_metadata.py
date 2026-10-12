"""Self-written FEP review metadata operations; no proof or received code execution."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review')
CAND = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review-preparation')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'final_LF': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }


def emit(value):
    print(json.dumps(value, ensure_ascii=False, separators=(',', ':')))


def normalized_binding(record, base):
    path = Path(record['path'])
    if not path.is_absolute():
        path = base / path
    expected = record.get('identity', record)
    return path, {key: expected[key] for key in KEYS if key in expected}


def show(args):
    data = read_json(args.file)
    if args.key == '@header':
        emit({key: value for key, value in data.items() if not isinstance(value, list)})
        emit({'list_keys_and_lengths': {key: len(value) for key, value in data.items() if isinstance(value, list)}})
        return
    value = data if args.key == '@all' else data[args.key]
    if isinstance(value, list):
        end = min(len(value), args.start + args.count)
        emit({'file': str(Path(args.file)), 'key': args.key, 'total': len(value), 'slice': [args.start, end]})
        for index in range(args.start, end):
            emit({'index': index, 'value': value[index]})
    else:
        emit(value)


def verify():
    checks = []
    details = {}

    def compare(kind, label, expected, actual):
        item = {'kind': kind, 'label': label, 'equal': expected == actual}
        if expected != actual:
            item['expected'] = expected
            item['actual'] = actual
        checks.append(item)

    def verify_identity(kind, path, expected):
        observed = identity(path)
        compare(kind, str(path), expected, {key: observed[key] for key in expected})
        return observed

    supplied = [
        (CAND / 'candidate-freeze.json', {'bytes': 29099, 'LF': 759, 'sha256': '5a265fbc88ceeb5200ae3d7eff412c4a8dc1ea898d0d7f1e73bffd6ab298ff81', 'git_blob': '6470b8ee09bc603bff82d7f3d85ec9961cba2794'}),
        (CAND / 'finite-energy-coercivity-and-original-physical-source-projection.md', {'bytes': 24830, 'LF': 337, 'sha256': 'add5266a5bb951cd8170ee34be85e5504f5098fd18763463101ec9d6e9fb0795', 'git_blob': '091271fe0df3724a8003c6cf988aef3301cebdbd'}),
        (PREP / 'preparation-freeze.json', {'bytes': 48482, 'LF': 1339, 'sha256': 'c01991b704b3dcea3c247c360b74e014576337d1003e92378fe1b957de94f70a', 'git_blob': '6f17e7441eba47748064ea72c8c8f433037d1267'}),
    ]
    for path, expected in supplied:
        details[str(path)] = verify_identity('explicit handoff or own preparation identity', path, expected)

    candidate = read_json(CAND / 'candidate-freeze.json')
    candidate_map = {}
    for record in candidate['bound_files']:
        path, expected = normalized_binding(record, CAND)
        verify_identity('candidate direct binding', path, expected)
        candidate_map[str(path)] = expected
    compare('candidate count', 'all direct bindings', candidate['bound_count'], len(candidate['bound_files']))
    compare('candidate count', 'unique direct paths', candidate['bound_count'], len(candidate_map))
    for location in ('resident', 'external'):
        compare('candidate count', location, candidate[location + '_bound_count'], sum(record['location'] == location for record in candidate['bound_files']))
    actual_files = sorted(str(path.relative_to(CAND)) for path in CAND.rglob('*') if path.is_file())
    compare('candidate file set', str(CAND), sorted(candidate['resident_files_including_freeze']), actual_files)

    preparation = read_json(PREP / 'preparation-freeze.json')
    preparation_map = {}
    for record in preparation['bound_objects']:
        path, expected = normalized_binding(record, PREP)
        verify_identity('own old preparation direct binding', path, expected)
        preparation_map[str(path)] = expected
    compare('preparation count', 'all bindings', preparation['binding_count'], len(preparation['bound_objects']))
    compare('preparation file set', str(PREP), sorted(preparation['resident_files']), sorted(str(path.relative_to(PREP)) for path in PREP.rglob('*') if path.is_file()))

    source = read_json(CAND / 'source-identity-and-scope.json')
    own = read_json(PREP / 'source-reading-records.json')
    own_map = {record['label']: record for record in own['sources']}
    compare('source count', 'candidate records', source['record_count'], len(source['records']))
    own_links = []
    for record in source['records']:
        label = record['label']
        compare('source direct binding relation', label, record['identity'], candidate_map.get(record['path']))
        old = own_map[label]
        compare('own preparation source path', label, old['path'], record['path'])
        compare('own preparation source identity', label, old['identity'], record['identity'])
        own_links.append({'label': label, 'candidate_source_index': record['index'], 'candidate_path': record['path'], 'identity': record['identity'], 'own_preparation_record_index': old['index'], 'personal_reading_scope': old['personal_reading_scope'], 'personal_exact_relation': old.get('personal_exact_relation'), 'new_reading_inferred_by_code': False})
    external = {record['path']: record['identity'] for record in source['external_binding_plan']}
    manifest_external = {record['path']: record['identity'] for record in candidate['bound_files'] if record['location'] == 'external'}
    compare('external binding plan', 'exact candidate external map', manifest_external, external)
    source_parts = source['records'] + source['source_closure_evidence'] + source['history_objects']
    composed = {record['path']: record['identity'] for record in source_parts}
    compare('external binding plan', 'exact 30 source plus closure/history union', external, composed)
    compare('external binding count', 'plan', source['external_binding_count'], len(external))

    preflight = read_json(CAND / 'prefreeze-verification.json')
    compare('author preflight internal inventory', 'check count', preflight['check_count'], len(preflight['checks']))
    compare('author preflight internal inventory', 'reported differences', preflight['differences'], [record for record in preflight['checks'] if not record['equal']])
    main_text = (CAND / 'finite-energy-coercivity-and-original-physical-source-projection.md').read_text(encoding='utf-8')
    tags = []
    for line in main_text.splitlines():
        marker = '\\tag{FEP'
        if marker in line:
            for part in line.split(marker)[1:]:
                tags.append('FEP' + part.split('}', 1)[0])
    compare('numbered text inventory only', 'FEP tags', ['FEP' + str(index) for index in range(1, 29)], tags)

    result = {'actor': '/root/selected_spin_route', 'checked_utc': datetime.now(timezone.utc).isoformat(), 'kind': 'Own direct metadata verification, not mathematical computation or inherited author preflight', 'details': details, 'candidate_direct_binding_count': len(candidate['bound_files']), 'candidate_resident_file_count': len(actual_files), 'own_preparation_direct_binding_count': len(preparation['bound_objects']), 'source_relations': len(own_links), 'candidate_formula_tags': tags, 'checks': checks, 'check_count': len(checks), 'differences': [record for record in checks if not record['equal']], 'received_helper_execution_import_source': 0, 'mathematical_programs': 0, 'remote_or_old_object_writes': 0, 'deep_ancestor_reading_claimed': False}
    output = ROOT / 'direct-object-verification.json'
    with output.open('x', encoding='utf-8') as handle:
        handle.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    projection = {'actor': '/root/selected_spin_route', 'kind': 'Exact reuse of this reviewer frozen preparation; semantics authored there, not inferred by metadata', 'preparation_freeze': {'path': str(PREP / 'preparation-freeze.json'), 'identity': identity(PREP / 'preparation-freeze.json')}, 'records': own_links, 'candidate_author_reading_not_inherited': True}
    with (ROOT / 'own-source-reuse.json').open('x', encoding='utf-8') as handle:
        handle.write(json.dumps(projection, ensure_ascii=False, indent=2) + '\n')
    emit({'output': str(output), 'identity': identity(output), 'check_count': len(checks), 'differences': result['differences'], 'own_source_projection_identity': identity(ROOT / 'own-source-reuse.json')})
    if result['differences']:
        raise SystemExit(1)


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('verify')
    reader = sub.add_parser('show')
    reader.add_argument('file')
    reader.add_argument('key')
    reader.add_argument('--start', type=int, default=0)
    reader.add_argument('--count', type=int, default=10)
    args = parser.parse_args()
    if args.action == 'show':
        show(args)
    else:
        verify()


if __name__ == '__main__':
    main()
