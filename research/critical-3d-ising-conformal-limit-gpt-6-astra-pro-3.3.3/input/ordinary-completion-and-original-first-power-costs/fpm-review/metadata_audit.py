"""Own FPM review byte and finite JSON metadata only; never execute inputs."""

from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'oct13-first-power-complete-review'
CANDIDATE = BASE / 'oct12-original-first-power-mixed-cost-route'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
MAIN = 'original-first-power-marked-kernels-and-j-cost.md'
EXPECTED_NAMES = {
    'author-self-check.md', 'complete-independent-review-request.md',
    'execution-and-final-readback.md', 'formation-checkpoint-2346.md',
    'formation-followup-2358.md', 'opening-and-formation.md', MAIN,
    'packet_metadata.py', 'source-identities.json',
    'source-reading-and-contracts.md', 'source-specification.json',
    'candidate-freeze.json',
}
REVIEW_NAMES = {
    'opening-and-contact-record.md', 'metadata_audit.py',
    'received-object-identities.json', 'complete-independent-review.md',
    'formula-and-request-coverage.md', 'sources-reading-and-contributions.md',
    'execution-and-final-readback.md', 'final-readback.md',
}
PINS = {
    MAIN: dict(zip(FIELDS, (
        27757, 335, 0, True,
        '1b70a356e6b1f56f57cb439e928b40534f74e12b0446b89a4633a01bee4116f0',
        '9fb6acb4dc20a1d331c080716a76b84195cdf99d'))),
    'candidate-freeze.json': dict(zip(FIELDS, (
        10871, 48, 0, True,
        '07bdafb1fa0ea0e6d829010683a9cdc210fd4570fe192a3f6fa7bbcad2b5efd1',
        '345fec90e05b2df73e309a049136bfac1fa10c90'))),
}


def need(condition, description):
    if not condition:
        raise ValueError(description)


def identity(path):
    path = Path(path)
    need(path.is_absolute() and path.is_relative_to(BASE), 'unbounded path')
    need(path.is_file() and not path.is_symlink(), 'nonregular input: ' + str(path))
    raw = path.read_bytes()
    raw.decode('utf-8', errors='strict')
    return dict(zip(FIELDS, (
        len(raw), raw.count(b'\n'), raw.count(b'\r'), raw.endswith(b'\n'),
        hashlib.sha256(raw).hexdigest(),
        hashlib.sha1(b'blob ' + str(len(raw)).encode('ascii') + b'\0' + raw).hexdigest(),
    )))


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def file_names(directory):
    return {str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file()}


def expect(actual, expected, label):
    need(set(expected) == set(FIELDS), 'incomplete identity: ' + label)
    need(actual == expected, 'identity mismatch: ' + label)


def new_json(path, data):
    encoded = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(encoded)
    need(read_json(path) == data, 'saved JSON mismatch: ' + str(path))


def inspect_inputs():
    need(file_names(CANDIDATE) == EXPECTED_NAMES, 'candidate exact file set')
    for name, pin in PINS.items():
        expect(identity(CANDIDATE / name), pin, name)
    frozen = read_json(CANDIDATE / 'candidate-freeze.json')
    bound = frozen['bound_objects']
    need(len(bound) == 11 and frozen['resident_files_including_freeze'] == 12, 'candidate counts')
    need({row['path'] for row in bound} == {str(CANDIDATE / n) for n in EXPECTED_NAMES - {'candidate-freeze.json'}}, 'candidate binding set')
    objects = []
    for row in bound:
        actual = identity(row['path'])
        expect(actual, row['identity'], row['path'])
        objects.append({'kind': 'candidate-member', 'path': row['path'], 'identity': actual})
    objects.append({'kind': 'candidate-freeze', 'path': str(CANDIDATE / 'candidate-freeze.json'), 'identity': identity(CANDIDATE / 'candidate-freeze.json')})
    specification = read_json(CANDIDATE / 'source-specification.json')['objects']
    recorded = read_json(CANDIDATE / 'source-identities.json')['objects']
    old = frozen['direct_old_objects']
    need(len(specification) == len(recorded) == len(old) == 22, 'direct source row count')
    spec_by_id = {row['id']: row for row in specification}
    record_by_id = {row['id']: row for row in recorded}
    old_by_path = {row['path']: row for row in old}
    need(len(spec_by_id) == len(record_by_id) == len(old_by_path) == 22, 'source uniqueness')
    need(set(spec_by_id) == set(record_by_id), 'source id join')
    need({row['path'] for row in specification} == set(old_by_path), 'source path join')
    expectation_count = 0
    direct_identities = {}
    for source_id, spec in spec_by_id.items():
        recorded_row = record_by_id[source_id]
        need(spec['path'] == recorded_row['path'], 'source path discrepancy: ' + source_id)
        actual = identity(spec['path'])
        expect(actual, recorded_row['identity'], source_id + ': source catalog')
        expect(actual, old_by_path[spec['path']]['identity'], source_id + ': freeze')
        expected = spec.get('expected', {})
        if expected:
            expect(actual, expected, source_id + ': prior expectation')
            expectation_count += 1
        need(set(recorded_row['expected_fields_checked']) == set(expected), 'expected-field scope: ' + source_id)
        direct_identities[spec['path']] = actual
        objects.append({'kind': 'direct-old-object', 'id': source_id, 'path': spec['path'], 'identity': actual})
    need(expectation_count == 20, 'expected 20 prior source identities')
    links = []
    intake = read_json(BASE / 'oct12-peer336-all-real-source-intake/intake-freeze.json')
    need(intake['source_commit'] == 'b7b197ccdaaaeedafe16cce4d7114cac7a3e281c', 'fixed intake source commit')
    scope = read_json(BASE / 'oct12-response-restoration-review-preparation/source-reading-scope.json')
    for label, rows, count in [('B36 intake', intake['bound_objects'], 7), ('old RPF preparation', scope['old_sources'], 6)]:
        selected = [row for row in rows if row['path'] in direct_identities]
        need(len(selected) == count, 'selected old relation count: ' + label)
        for row in selected:
            expect(direct_identities[row['path']], row['identity'], label + ': ' + row['path'])
            links.append({'carrier': label, 'path': row['path'], 'all_six_fields_match': True})
    need(len(objects) == len({row['path'] for row in objects}) == 34, '34 unique bound external objects')
    return {
        'schema': 'fpm-review-direct-byte-reception-v1',
        'actor': '/root/positive_response_recovery',
        'UTC': datetime.now(timezone.utc).isoformat(),
        'method': 'Own finite UTF-8 bytes, JSON relations and exact file-set checks only; received helpers inert; no mathematics executed.',
        'candidate_exact_files': 12,
        'external_objects': objects,
        'source_id_and_path_joins': 22,
        'source_prior_expectations_checked': expectation_count,
        'old_selected_identity_relations': links,
        'semantic_reading_record': 'sources-reading-and-contributions.md',
        'transitive_scope': 'Only the selected 13 old identity relations are rechecked; no whole old intake inventory or deep ancestor replay is claimed.',
        'differences': [],
    }


def main():
    need(len(sys.argv) == 2 and sys.argv[1] in {'capture', 'seal'}, 'use capture or seal')
    fresh = inspect_inputs()
    if sys.argv[1] == 'capture':
        target = HERE / 'received-object-identities.json'
        new_json(target, fresh)
        print(json.dumps({'action': 'capture', 'UTC': fresh['UTC'], 'objects': 34, 'candidate_files': 12, 'selected_old_relations': 13, 'differences': [], 'saved': identity(target)}, ensure_ascii=False))
        return
    saved = read_json(HERE / 'received-object-identities.json')
    need(fresh['external_objects'] == saved['external_objects'], 'external objects changed since direct capture')
    need(file_names(HERE) == REVIEW_NAMES, 'review exact prefreeze file set')
    members = [{'path': str(HERE / name), 'identity': identity(HERE / name)} for name in sorted(REVIEW_NAMES)]
    result = {
        'schema': 'fpm-one-complete-independent-review-freeze-v1',
        'actor': '/root/positive_response_recovery', 'unit': 'Ising 3.3.3',
        'UTC': datetime.now(timezone.utc).isoformat(),
        'verdict_record': 'complete-independent-review.md',
        'independent_whole_FPM_votes': 1, 'source_votes_added': 0,
        'bound_members': members, 'external_objects': fresh['external_objects'],
        'resident_files_including_freeze': 9,
        'direct_external_identity_count': 34, 'selected_old_relation_count': 13,
        'differences': [],
        'limits': 'No candidate or old source edit, new author proof, remote write, mathematical computation or received-helper execution; original endpoint and conformal goal OPEN.',
        'postsave_reading': 'Actual full saved freeze reading and its final identity are reported after save, not predeclared here.',
    }
    target = HERE / 'review-freeze.json'
    new_json(target, result)
    need(file_names(HERE) == REVIEW_NAMES | {'review-freeze.json'}, 'review exact frozen file set')
    for row in members:
        expect(identity(row['path']), row['identity'], 'saved review member')
    print(json.dumps({'action': 'seal', 'UTC': result['UTC'], 'members': len(members), 'files': 9, 'external_objects': 34, 'selected_old_relations': 13, 'differences': [], 'main': identity(HERE / 'complete-independent-review.md'), 'freeze': identity(target)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
