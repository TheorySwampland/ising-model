"""Root-authored ACW publication mapping; byte/path metadata only, no mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
ROOT = BASE / 'oct11-root-continuation/acw-root-intake'
proposal = json.loads((ROOT / 'binding-map-preparation-input.json').read_bytes())
unit = proposal['unit_prefix']
assert proposal['actual_current_owned_leaf_validation_pending'] is False
assert proposal['current_old_leaf_count_checked'] == proposal['old_candidate_count']
assert proposal['all_current_old_leaf_differences'] == 0


def ident(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8', errors='strict')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}


def verify(path, expected):
    current = ident(path)
    e = expected.get('identity', expected)
    e = {({'lf': 'LF', 'cr': 'CR', 'final_lf': 'final_LF'}).get(k, k): v for k, v in e.items()}
    for k, v in current.items():
        if k in e:
            assert e[k] == v, (str(path), k, e[k], v)
    return current


def rows(record):
    for k in ('bound_objects', 'bound_files', 'bound'):
        if isinstance(record.get(k), list):
            return record[k]
    raise AssertionError('Unknown freeze schema')


def resolve(raw, directory):
    p = Path(raw)
    return (p if p.is_absolute() else directory / p).resolve()


def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    assert not path.exists(), str(path)
    path.write_bytes(data)
    assert path.read_bytes() == data


native = {}
packet_records = []
all_bindings = []
extras = []
for group in proposal['original_packets']:
    directory = BASE / group['source_directory']
    freeze = directory / group['freeze']
    freeze_id = ident(freeze)
    assert freeze_id['sha256'] == group['expected_sha256']
    document = json.loads(freeze.read_bytes())
    bound = rows(document)
    assert len(bound) == group['bound_count']
    resident = {freeze.resolve()}
    for row in bound:
        p = resolve(row['path'], directory)
        value = verify(p, row)
        if p.is_relative_to(directory):
            resident.add(p)
        all_bindings.append((group, freeze, row, p, value))
    actual = {p.resolve() for p in directory.rglob('*') if p.is_file()}
    assert resident == actual and len(actual) == group['resident_files']
    for p in sorted(resident):
        destination = group['destination'] + '/' + p.relative_to(directory).as_posix()
        native[str(p)] = {'unit_destination': destination, 'identity': ident(p),
                          'local_exact_target_evidence': str(p), 'disposition': 'this-batch exact resident'}
        if group['label'] in ('author', 'preparation', 'review', 'author-acceptance', 'author-acceptance-postfreeze'):
            extras.append({'source': p.relative_to(BASE).as_posix(), 'destination': destination,
                           'role': 'Exact original ACW ' + group['label'] + ' resident; original external manifest retained without rebasing',
                           'expected': ident(p)})
    packet_records.append({**group, 'freeze_path': str(freeze), 'freeze_identity': freeze_id,
                           'actual_bindings_verified': len(bound), 'actual_resident_files': len(resident),
                           'fileset_differences': 0})

externals = {}
for row in proposal['external_paths']:
    source = Path(row['original_resolved_path'])
    value = verify(source, row['expected_identity'])
    if row.get('new_copy_required'):
        target = ROOT / 'referenced-objects' / (value['git_blob'] + '-' + source.name)
        write_new(target, source.read_bytes())
        assert ident(target) == value
        destination = proposal['package_destination'] + '/root/' + target.relative_to(ROOT).as_posix()
        externals[str(source)] = {'unit_destination': destination, 'identity': value,
                                 'local_exact_target_evidence': str(target),
                                 'disposition': 'this-batch exact external copy; original source role retained, child bindings and mathematics not newly adopted by copying'}
    else:
        verify(row['local_exact_target_evidence'], value)
        leaf = row['actual_current_owned_leaf']
        assert leaf['sha'] == value['git_blob'] and leaf['path'] == row['unit_destination']
        assert leaf['mode'] == '100644' and leaf['type'] == 'blob'
        externals[str(source)] = {'unit_destination': row['unit_destination'], 'identity': value,
                                 'local_exact_target_evidence': row['local_exact_target_evidence'],
                                 'disposition': 'unchanged already-published exact owned object',
                                 'actual_owned_leaf': leaf,
                                 'prior_evidence': row['prior_publication_evidence'],
                                 'identity_match_method': row['identity_match_method']}

result_rows = []
for group, freeze, row, path, value in all_bindings:
    match = native.get(str(path), externals.get(str(path)))
    assert match is not None, str(path)
    assert match['identity'] == value, str(path)
    verify(match['local_exact_target_evidence'], value)
    result_rows.append({'original_packet': group['label'], 'original_freeze': str(freeze),
                        'original_binding_path': row['path'], 'original_resolved_path': str(path),
                        'identity': value, 'unit_destination': match['unit_destination'],
                        'repository_destination': unit + '/' + match['unit_destination'],
                        'disposition': match['disposition'],
                        'local_exact_target_evidence': match['local_exact_target_evidence'], 'differences': 0})

assert len(result_rows) == 217 and len(extras) == 126 and len(externals) == proposal['unique_external_paths']
assert sum('external copy' in r['disposition'] for r in externals.values()) == proposal['new_copy_count']
report = {'kind': 'ACW original immutable binding to published exact-object map', 'actor': '/root',
          'created_utc': datetime.now(timezone.utc).isoformat(), 'original_problem': 'OPEN',
          'current_main_observed': proposal['current_main'], 'current_observed_owned_tree': proposal['current_owned_tree'],
          'current_owned_verification_method': proposal['current_owned_verification_method'],
          'preparation_evidence': 'publication-preparation-observation.json',
          'prior_publication_evidence': 'GCV/EIV/WPV/BFV/BCR exact original-path maps and GCV/EIV/WPV/BFV/BCR/FNC fixed-commit staging evidence; all nominated current owned leaves checked as recorded in preparation',
          'original_packets': packet_records, 'original_binding_count': len(result_rows),
          'original_bindings': result_rows, 'publication_extra_files': extras,
          'resident_extras_count': len(extras), 'external_unique_original_paths': len(externals),
          'new_external_copy_count': sum('external copy' in r['disposition'] for r in externals.values()),
          'old_published_reference_count': sum(r['disposition'].startswith('unchanged') for r in result_rows),
          'this_batch_reference_count': sum(r['disposition'].startswith('this-batch') for r in result_rows),
          'all_actual_original_bindings_verified_now': True, 'all_identity_and_fileset_differences': 0,
          'metadata_not_mathematics': True, 'no_received_helper_execution': True,
          'no_old_freeze_rebasing_or_modification': True, 'old_source_reading_not_expanded_by_mapping': True,
          'remote_mutations': 0, 'publication_success_not_pre_recorded': True}
target = ROOT / 'original-binding-publication-map.json'
write_new(target, (json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode())
print(json.dumps({'map': str(target), 'identity': ident(target), 'original_bindings': len(result_rows),
                  'resident_extras': len(extras), 'external_unique_paths': len(externals),
                  'old_published_references': report['old_published_reference_count'],
                  'new_external_copy_count': report['new_external_copy_count'], 'differences': 0}))
