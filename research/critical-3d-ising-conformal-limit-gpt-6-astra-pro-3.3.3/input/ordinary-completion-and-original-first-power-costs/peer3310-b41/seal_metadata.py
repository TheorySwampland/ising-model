from pathlib import Path
import hashlib
import json
import sys
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parent
FREEZE = BASE / 'intake-freeze.json'

def identity(raw):
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode('ascii') + b'\0' + raw).hexdigest()}

def own_path(relative):
    path = BASE / relative
    if path.is_symlink() or not path.resolve().is_relative_to(BASE):
        raise ValueError('Not an ordinary file within this reception directory')
    return path

def read_json(relative):
    return json.loads(own_path(relative).read_bytes().decode('utf-8'))

def write_new(relative, value):
    raw = (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    with own_path(relative).open('xb') as handle:
        handle.write(raw)
    return raw

def paths():
    result = sorted(path for path in BASE.rglob('*') if path.is_file())
    if len(result) > 100 or sum(path.stat().st_size for path in result) > 5000000:
        raise ValueError('Unexpectedly large reception directory')
    for path in result:
        own_path(path.relative_to(BASE))
    return result

def audit():
    first = read_json('initial-direct-verification.json')
    if first['differences'] != 0:
        raise ValueError('Initial check did not pass')
    expected = [(row['path'], row['identity']) for row in first['original_get_objects'] + first['decoded_originals']]
    second = read_json('direct-source-and-adoption-verification.json')
    if second['differences'] != 0:
        raise ValueError('Adoption check did not pass')
    names = {'Exact embedded final documentation handoff': 'decoded/original-14-documentation-handoff.txt',
             'Exact earlier author acceptance before source clarification': 'recovered/earlier-author-acceptance.json'}
    for row in second['bindings']:
        label = row['label']
        relative = names[label] if label in names else label.split(': ', 1)[0]
        expected.append((relative, row['identity']))
    bindings = []
    for relative, declared in expected:
        actual = identity(own_path(relative).read_bytes())
        differences = [key for key, value in declared.items() if actual[key] != value]
        bindings.append({'path': str(own_path(relative)), 'identity': actual, 'different_fields': differences})
    return {'actual_UTC': datetime.now(timezone.utc).isoformat(), 'direct_bindings': len(bindings),
            'field_checks': sum(len(row['identity']) for row in bindings),
            'differences': sum(len(row['different_fields']) for row in bindings), 'bindings': bindings}

def main():
    mode = sys.argv[1:]
    if mode == ['audit']:
        result = audit()
        print(write_new('pre-freeze-direct-checks.json', result).decode('utf-8'), end='')
        if result['differences']:
            raise SystemExit(1)
    elif mode == ['seal']:
        result = audit()
        if result['differences']:
            raise ValueError('A source or reconstructed original changed')
        members = [path for path in paths() if path != FREEZE]
        value = {'unit': 'Ising 3.3.3', 'actor': '/root/blc_adoption_recovery',
                 'kind': 'Immutable bounded old-source reception of peer Ising 3.3.10 B41; not an independent review',
                 'actual_freeze_UTC': datetime.now(timezone.utc).isoformat(),
                 'fixed_peer_commit': '628ae898d88fd77af3101188008e7e8d9410ae0b',
                 'new_proofs': 0, 'new_independent_votes': 0, 'original_problem': 'OPEN',
                 'resident_files_including_freeze': len(members) + 1,
                 'direct_source_check': {key: result[key] for key in ['actual_UTC', 'direct_bindings', 'field_checks', 'differences']},
                 'bound_objects': [{'path': str(path), 'identity': identity(path.read_bytes())} for path in members]}
        raw = write_new('intake-freeze.json', value)
        print(json.dumps({'freeze': str(FREEZE), 'identity': identity(raw),
                          'actual_freeze_UTC': value['actual_freeze_UTC'],
                          'resident_files_including_freeze': value['resident_files_including_freeze'],
                          'direct_source_check': value['direct_source_check']}, ensure_ascii=False))
    elif mode == ['verify']:
        freeze = read_json('intake-freeze.json')
        differences = []
        for row in freeze['bound_objects']:
            path = own_path(Path(row['path']).relative_to(BASE))
            if identity(path.read_bytes()) != row['identity']:
                differences.append(str(path))
        actual_set = {str(path) for path in paths()}
        expected_set = {row['path'] for row in freeze['bound_objects']} | {str(FREEZE)}
        differences.extend(sorted(actual_set.symmetric_difference(expected_set)))
        source = audit()
        result = {'actual_UTC': datetime.now(timezone.utc).isoformat(), 'bound_objects': len(freeze['bound_objects']),
                  'resident_files_including_freeze': len(actual_set), 'exact_resident_set': actual_set == expected_set,
                  'bound_differences': differences, 'direct_source_check': {key: source[key] for key in ['direct_bindings', 'field_checks', 'differences']},
                  'freeze_identity': identity(FREEZE.read_bytes())}
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if differences or source['differences'] or len(actual_set) != freeze['resident_files_including_freeze']:
            raise SystemExit(1)
    else:
        raise SystemExit('Use audit, seal, or verify')

if __name__ == '__main__':
    main()
