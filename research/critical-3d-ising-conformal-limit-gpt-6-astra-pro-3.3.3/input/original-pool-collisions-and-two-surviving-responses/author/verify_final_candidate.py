"""Self-written text/identity metadata only; no received code is executed."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

route = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-geometric-response-route')
out = route / 'final-verification.json'
assert not out.exists()
assert not (route / 'candidate-freeze.json').exists()
fields = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {'path': str(path), 'bytes': len(data), 'LF': data.count(b'\n'),
            'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

phase_path = route / 'prefreeze-verification.json'
phase = json.loads(phase_path.read_text())
assert identity(phase_path)['sha256'] == '1910f34a1452365757c2b556578000f997f31a022e98054a69b6d4450aaf6c3a'
loc_path = route / 'old-source-locators.json'
loc = json.loads(loc_path.read_text())
scope = json.loads((route / 'source-preparation/source-scope.json').read_text())
assert len(loc['objects']) == len(scope['source_objects']) == 19
assert len(loc['old_authority_identities']) == 3

for row in phase['direct_old_sources_and_authorities']:
    assert identity(Path(row['path'])) == row
authority_maps = {}
for row in loc['old_authority_identities']:
    path = Path(row['path'])
    assert identity(path) == row
    doc = json.loads(path.read_text())
    members = doc.get('bound_objects', doc.get('bound_files'))
    assert isinstance(members, list)
    index = {}
    for member in members:
        p = Path(member['path'])
        if not p.is_absolute():
            p = path.parent / p
        index[str(p)] = member
    authority_maps[str(path)] = index
member_checks = []
for row, scoped in zip(loc['objects'], scope['source_objects']):
    actual = identity(Path(row['path']))
    expected = {k: row[k] for k in ('path',) + fields}
    assert actual == expected == scoped['identity']
    assert row['label'] == scoped['name']
    assert row['old_direct_authority'] == scoped['own_direct_authority']
    member = authority_maps[row['old_direct_authority']][row['path']]
    assert all(actual[k] == member[k] for k in fields)
    member_checks.append({'label': row['label'], 'sha256': actual['sha256'],
                          'source_scope_and_locator_equal': True,
                          'own_old_direct_member_equal': True})

prep_path = route / 'source-preparation/preparation-freeze.json'
assert identity(prep_path) == phase['source_checkpoint_identity']
prep = json.loads(prep_path.read_text())
for row in prep['bound_objects']:
    actual = identity(Path(row['path']))
    assert actual == {k: v for k, v in row.items() if k != 'kind'}
assert sorted(p.name for p in prep_path.parent.iterdir() if p.is_file()) == sorted(prep['resident_files_including_freeze'])

main_path = route / 'original-unit-pool-collisions-and-two-surviving-responses.md'
main_id = identity(main_path)
assert main_id == phase['candidate_main']
coverage_path = route / 'author-formula-and-request-coverage.json'
coverage = json.loads(coverage_path.read_text())
assert coverage['main'] == main_id
lines = main_path.read_text().splitlines()
tags = [(i, re.search(r'\\tag\{(PCR\d+)\}', line).group(1))
        for i, line in enumerate(lines, 1) if re.search(r'\\tag\{(PCR\d+)\}', line)]
assert [t for _, t in tags] == [f'PCR{i}' for i in range(1, 28)]
assert [f['tag'] for f in coverage['formulas']] == [t for _, t in tags]
for row in coverage['formulas']:
    assert row['actual_display'] == '\n'.join(lines[row['start_LF']-1:row['end_LF']])
    assert row['independent_verdict'] is None
next_line = 1
for row in coverage['continuous_main_coverage']:
    assert row['start_LF'] == next_line
    assert row['end_LF'] >= row['start_LF']
    next_line = row['end_LF'] + 1
assert next_line == len(lines) + 1 == 311
request_path = route / 'complete-independent-review-request.md'
assert identity(request_path) == coverage['request']
requests = [{'group': int(m.group(1)), 'full_request': m.group(2)}
            for line in request_path.read_text().splitlines()
            if (m := re.match(r'^(\d+)\. (.*)$', line))]
assert requests == coverage['complete_requests']
assert [r['group'] for r in requests] == list(range(1, 11))

phase_core = []
for old in phase['candidate_core']:
    actual = identity(Path(old['path']))
    changed = actual != old
    if Path(old['path']).name == 'execution-and-contact.md':
        assert changed
        reason = 'Own prefreeze execution update after successful operation 3 and actual final reads; earlier identity remains phase history.'
    else:
        assert not changed
        reason = 'Unchanged from metadata operation 3.'
    phase_core.append({'name': Path(old['path']).name, 'phase_identity': old,
                       'current_identity': actual, 'authorized_prefreeze_change': changed,
                       'explanation': reason})

doc = {
    'kind': 'Final author direct identity and complete text-coverage verification; not independent review',
    'checked_utc': datetime.now(timezone.utc).isoformat(),
    'self_written_UV_metadata_ordinal': 4,
    'main': main_id,
    'source_checkpoint': identity(prep_path),
    'source_checkpoint_bindings_checked': len(prep['bound_objects']),
    'source_checkpoint_resident_set_count': len(prep['resident_files_including_freeze']),
    'source_checkpoint_resident_set_equal': True,
    'direct_old_sources_and_authorities_checked': len(phase['direct_old_sources_and_authorities']),
    'old_selected_direct_members': member_checks,
    'old_authority_identities_checked': 3,
    'whole_ancestor_recheck_claimed': False,
    'formula_displays_checked': len(coverage['formulas']),
    'continuous_main_coverage': [1, len(lines)],
    'complete_request_groups_checked': len(requests),
    'phase3_snapshot': identity(phase_path),
    'phase3_to_current_core': phase_core,
    'new_proof_author': '/root/source_response_route',
    'independent_reviews': 0,
    'original_problem': 'OPEN',
    'execution': {'successful_self_written_UV_metadata_including_this': 4,
                  'failed_UV_executions': 0, 'mathematical_programs': 0,
                  'received_helper_execution_import_source': 0,
                  'new_GET': 0, 'remote_writes': 0, 'old_object_writes': 0},
    'scope': 'Only byte identities, exact source/member relationships and text/tag/coverage comparisons. Author analytic proof reading is recorded separately.',
    'differences': []
}
out.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + '\n')
assert json.loads(out.read_text()) == doc
print(json.dumps({'verification': identity(out), 'main': main_id,
                  'direct_old': 22, 'selected_old_members': 19,
                  'source_checkpoint_bindings': 28, 'formula_displays': 27,
                  'request_groups': 10, 'differences': []}, ensure_ascii=False))
