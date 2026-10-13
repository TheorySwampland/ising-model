"""Own finite text, JSON, path and byte identity bookkeeping; no mathematics."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64/oct12-peer336-all-real-source-intake')
FIELDS = {'bytes': 'bytes', 'LF': 'LF', 'lf': 'LF', 'CR': 'CR',
          'cr_count': 'CR', 'sha256': 'sha256', 'git_blob': 'git_blob',
          'final_LF': 'final_LF'}

def ident(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': sha256(data).hexdigest(),
            'git_blob': sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()}

def get_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

def own_path(value):
    path = Path(value)
    if not path.is_absolute():
        path = BASE / path
    if not path.resolve().is_relative_to(BASE.resolve()):
        raise ValueError('Outside the sole writable and audited packet: ' + str(path))
    return path

def nodes(value, pointer=''):
    if isinstance(value, dict):
        yield pointer, value
        for key, child in value.items():
            yield from nodes(child, pointer + '/' + str(key).replace('~', '~0').replace('/', '~1'))
    elif isinstance(value, list):
        for number, child in enumerate(value):
            yield from nodes(child, pointer + '/' + str(number))

def compare(declared, actual):
    return {key: {'declared': value, 'actual': actual[FIELDS[key]]}
            for key, value in declared.items() if key in FIELDS and value != actual[FIELDS[key]]}

def fresh_json(path, obj, compact_rows=False):
    if path.exists():
        raise FileExistsError(str(path))
    if compact_rows:
        parts = []
        for key, value in obj.items():
            if isinstance(value, list):
                encoded = '[\n' + ',\n'.join('    ' + json.dumps(row, ensure_ascii=False) for row in value) + '\n  ]'
            else:
                encoded = json.dumps(value, ensure_ascii=False)
            parts.append('  ' + json.dumps(key) + ': ' + encoded)
        text = '{\n' + ',\n'.join(parts) + '\n}\n'
    else:
        text = json.dumps(obj, ensure_ascii=False, indent=2) + '\n'
    path.write_text(text, encoding='utf-8', newline='')

def receive():
    acquisition = get_json(BASE / 'acquisition-and-scope.json')
    alias_spec = get_json(BASE / 'bounded-source-aliases.json')
    records, measured, errors = [], {}, []
    for source in acquisition['source_objects']:
        path = own_path(source['local_path'])
        actual = ident(path)
        expected = {'bytes': source['expected_bytes'], 'git_blob': source['git_blob']}
        for supplied, field in [('expected_sha256', 'sha256'), ('expected_LF', 'LF'), ('expected_CR', 'CR')]:
            if supplied in source:
                expected[field] = source[supplied]
        differences = compare(expected, actual)
        measured[str(path)] = actual
        records.append({'path': str(path), 'identity': actual, 'remote_or_archive_declared_fields': list(expected), 'differences': differences})
        if differences:
            errors.append({'source': str(path), 'differences': differences})
    aliases = {}
    for row in alias_spec['selected_source_objects']:
        path = str(own_path(row['local_path']))
        differences = compare(row['declared'], measured[path])
        if differences:
            errors.append({'source_index_target': path, 'differences': differences})
        for old_path in row['original_paths']:
            if old_path in aliases and aliases[old_path] != path:
                raise ValueError('Ambiguous selected alias: ' + old_path)
            aliases[old_path] = path
    json_scopes, historical = [], []
    matching_occurrences = 0
    for source in acquisition['source_objects']:
        path = own_path(source['local_path'])
        if path.suffix != '.json':
            continue
        raw = path.read_text(encoding='utf-8')
        if not raw.lstrip().startswith('{'):
            json_scopes.append({'path': str(path), 'kind': 'literal Markdown navigation wrapper; not parsed as JSON'})
            continue
        value = json.loads(raw)
        checked, outside = 0, 0
        for pointer, node in nodes(value):
            old_path = node.get('path')
            digest = node.get('sha256')
            if not isinstance(old_path, str) or not isinstance(digest, str):
                continue
            if old_path not in aliases:
                outside += 1
                continue
            target = aliases[old_path]
            actual = measured[target]
            if digest != actual['sha256']:
                historical.append({'document': str(path), 'pointer': pointer, 'path': old_path,
                                   'declared_sha256': digest, 'current_selected_sha256': actual['sha256'],
                                   'scope': 'Same alias, different historical identity; not silently checked against current bytes.'})
                continue
            differences = compare(node, actual)
            if differences:
                errors.append({'document': str(path), 'pointer': pointer, 'differences': differences})
            checked += 1
        matching_occurrences += checked
        scopes = {key: item for key, item in value.items()
                  if key in ['schema', 'status', 'scope', 'decision', 'verdict', 'mathematical_verdict',
                             'author', 'authors', 'actor', 'coauthor', 'reviewer', 'roles',
                             'whole_nonauthor_reviewer', 'roles_and_votes', 'review_counts',
                             'review_vote_boundary', 'whole_review_boundary', 'accepted_whole_review',
                             'mathematical_scope', 'accepted_mathematical_boundary', 'substantive_reception',
                             'historical_NW', 'separate_historical_NW_disposition', 'mathematical_exclusions',
                             'open_goal', 'open_scope', 'open_boundary', 'execution', 'preservation',
                             'original_target', 'original_goal', 'actual_author_reception', 'author_reception',
                             'subsequent_author_reception', 'source_depth_boundary', 'actual_reading_boundary']}
        json_scopes.append({'path': str(path), 'whole_JSON_parsed': True, 'matching_selected_current_identity_occurrences': checked,
                            'unbound_path_identity_occurrences_not_replayed': outside, 'selected_complete_scope_fields': scopes,
                            'reading_boundary': 'Selected fields and direct identities only unless separately listed as a whole source-document reading.'})
    pairs = []
    for route, main_name in [('all-real-moments', 'all-real-original-root-and-pool-moments.md'),
                             ('all-real-response', 'all-real-thinned-original-pool-response.md'),
                             ('arbitrary-wheel', 'arbitrary-strength-wheel-native-compensation.md')]:
        main = BASE / 'received/work' / ('batch36-' + route) / main_name
        freeze = main.parent / 'author-freeze.json'
        review = BASE / 'received/msg' / ('batch36-' + route) / 'independent-review.md'
        acceptance = review.parent / 'author-review-acceptance.md'
        differences = compare(get_json(freeze)['main'], measured[str(main)])
        if differences:
            errors.append({'author_freeze_main': str(freeze), 'differences': differences})
        pairs.append({'relation': 'original author freeze main identity', 'document': str(freeze), 'target': str(main), 'differences': differences})
        for document, target, role in [(review, main, 'complete review exact target'),
                                       (acceptance, main, 'actual author acceptance main'),
                                       (acceptance, review, 'actual author acceptance whole report')]:
            text = document.read_text(encoding='utf-8')
            literals = {field: measured[str(target)][field] in text for field in ['sha256', 'git_blob']}
            pairs.append({'relation': role, 'document': str(document), 'target': str(target), 'literal_fields_present': literals,
                          'scope': 'Literal target evidence; absent optional literal is reported, not invented.'})
            if not literals['sha256']:
                errors.append({'required_target_SHA_literal_missing': str(document), 'target': str(target)})
    wrappers = []
    for row in alias_spec['ancestor_navigation_wrappers']:
        path = own_path(row['local_path'])
        text = path.read_text(encoding='utf-8')
        ok = {field: row['target_identity'][field] in text for field in ['sha256', 'git_blob']}
        wrappers.append({'path': str(path), 'target_declared_identity': row['target_identity'], 'literal_fields_present': ok,
                         'scope': row['scope']})
        if not all(ok.values()):
            errors.append({'wrapper_target': str(path), 'literal_fields_present': ok})
    observed = {str(p) for p in (BASE / 'received').rglob('*') if p.is_file()}
    if observed != set(measured):
        errors.append({'received_file_set': {'missing': sorted(set(measured) - observed), 'extra': sorted(observed - set(measured))}})
    result = {'schema': 'Ising-3.3.3-peer336-B36-direct-reception-v1', 'checked_at_utc': datetime.now(timezone.utc).isoformat(),
              'actor': '/root/blc_adoption_recovery', 'source_commit': acquisition['source_commit'],
              'counts': {'exact_received_files': len(records), 'selected_index_objects': len(alias_spec['selected_source_objects']),
                         'selected_original_aliases': len(aliases), 'matching_current_identity_occurrences': matching_occurrences,
                         'same_alias_historical_identity_occurrences': len(historical), 'direct_main_review_acceptance_relations': len(pairs),
                         'ancestor_wrappers': len(wrappers), 'differences': len(errors)},
              'identity_records': records, 'direct_relations': pairs, 'ancestor_wrapper_relations': wrappers,
              'historical_identity_occurrences': historical, 'JSON_selected_scope_reading': json_scopes,
              'boundary': 'No recursive ancestor replay, no old packet-set audit, no literal draft reconstruction, no whole reading implied by JSON parsing, zero new proofs and votes.',
              'differences': errors}
    fresh_json(BASE / 'direct-reception.json', result, compact_rows=True)
    print(json.dumps({'counts': result['counts'], 'differences': errors, 'output_identity': ident(BASE / 'direct-reception.json')}, ensure_ascii=False))

def seal():
    paths = sorted(p for p in BASE.rglob('*') if p.is_file())
    if any(p.name == 'intake-freeze.json' for p in paths):
        raise FileExistsError('Packet already frozen')
    result = {'schema': 'Ising-3.3.3-peer336-B36-bounded-intake-freeze-v1', 'frozen_at_utc': datetime.now(timezone.utc).isoformat(),
              'actor': '/root/blc_adoption_recovery', 'unit': 'Ising 3.3.3', 'source_unit': 'Ising 3.3.6',
              'source_commit': 'b7b197ccdaaaeedafe16cce4d7114cac7a3e281c',
              'role': 'Read-only bounded source intake and factual scope assessment; no original authorship, no new proof, no new independent review vote.',
              'resident_files_including_freeze': len(paths) + 1,
              'bound_objects': [{'path': str(p), 'identity': ident(p)} for p in paths],
              'reading_record': 'actual-source-reading-and-roles.md', 'assessment': 'source-intake-assessment.md',
              'execution_record': 'execution-and-incidents.md', 'direct_reception': 'direct-reception.json',
              'no_received_program_execution': True, 'new_proofs': 0, 'new_independent_votes': 0,
              'remote_writes': 0, 'original_goal': 'OPEN',
              'self_readback': 'This saved freeze is read after save; its actual post-read identity and unchanged check are reported separately, without changing this field.'}
    fresh_json(BASE / 'intake-freeze.json', result, compact_rows=True)
    print(json.dumps({'freeze_identity': ident(BASE / 'intake-freeze.json'), 'resident_files_including_freeze': len(paths) + 1}))

def check():
    freeze = BASE / 'intake-freeze.json'
    manifest = get_json(freeze)
    differences = []
    expected = {str(freeze)}
    for row in manifest['bound_objects']:
        path = own_path(row['path'])
        expected.add(str(path))
        delta = compare(row['identity'], ident(path))
        if delta:
            differences.append({'path': str(path), 'differences': delta})
    observed = {str(p) for p in BASE.rglob('*') if p.is_file()}
    if observed != expected:
        differences.append({'file_set': {'missing': sorted(expected - observed), 'extra': sorted(observed - expected)}})
    if len(observed) != manifest['resident_files_including_freeze']:
        differences.append({'resident_count': len(observed), 'declared': manifest['resident_files_including_freeze']})
    print(json.dumps({'checked_at_utc': datetime.now(timezone.utc).isoformat(), 'bound_objects_checked': len(manifest['bound_objects']),
                      'file_set_checked': True, 'resident_files_including_freeze': len(observed), 'differences': differences,
                      'freeze_identity': ident(freeze)}, ensure_ascii=False))

if __name__ == '__main__':
    {'receive': receive, 'seal': seal, 'check': check}[sys.argv[1]]()
