from pathlib import Path
import hashlib, json, shutil

B = Path('/workspace/scratch/028fc82c1e64')
O = Path(__file__).resolve().parent
assert not (O / 'freeze.json').exists()

def identity(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

packets = [
    ('CK-author', 'infinite-deletion-current-followup', 'c18cf9a131b9352ae49819a3c9954e4f4273b2184e67f42248597205884ef220'),
    ('CK-review', 'infinite-deletion-current-continuation-review', 'c2f9c948881f93a6ba32ced2a5c4bd44c1ad76de50c4b2a630d3daad56fef5cf'),
    ('DV-author', 'deleted-domain-vacuum-followup', '387b01dc6e82e7de65869d13a705d53aa91b24bf090f49530f11d550364d8593'),
    ('DV-review', 'deleted-domain-vacuum-continuation-review', '7359d0e5c482c12441998fcbe4f5b021eed06cd5065065420bd3728d981d0a02'),
    ('old-preparation', 'arbitrary-domain-current-finiteness-review/source-preparation', '88c16ca4bd389f394244e154aaa8772c26c1babf0119cbdcfc675537875cbe85'),
]
(O / 'sources').mkdir(exist_ok=True)
(O / 'bindings').mkdir(exist_ok=True)
checked, bound_maps = [], {}
for label, rel, expected in packets:
    root = B / rel
    frozen = root / 'freeze.json'
    assert identity(frozen)['sha256'] == expected
    data = json.loads(frozen.read_text())
    objects = data['objects']
    for obj in objects:
        got = identity(root / obj['path'])
        for old, new in [('bytes', 'bytes'), ('LF', 'LF'), ('lf', 'LF'), ('CR', 'CR'), ('cr', 'CR'), ('sha256', 'sha256'), ('blob', 'git_blob'), ('git_blob', 'git_blob')]:
            if old in obj:
                assert obj[old] == got[new], (label, obj['path'], old)
    actual = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert actual == {obj['path'] for obj in objects} | {'freeze.json'}, label
    target = O / 'bindings' / (label + '-freeze.json')
    shutil.copyfile(frozen, target)
    assert target.read_bytes() == frozen.read_bytes()
    bound_maps[label] = {obj['path']: obj for obj in objects}
    checked.append({'label': label, 'origin': str(root), 'files_verified': len(actual), 'bound': len(objects), 'freeze': identity(frozen), 'unchanged': True})

oldprep = B / packets[-1][1]
oldids = oldprep / 'source-identities.json'
shutil.copyfile(oldids, O / 'bindings/old-source-identities.json')
assert oldids.read_bytes() == (O / 'bindings/old-source-identities.json').read_bytes()

sources = [
    ('CK', 'CK-author', 'critical-current-kernels-and-iic-exterior-disintegration.md', [[1, 215]], []),
    ('CK-review', 'CK-review', 'review-critical-current-kernels-and-iic-exterior-disintegration.md', [[1, 97]], []),
    ('DV', 'DV-author', 'boundary-pinning-and-deleted-domain-vacuum-finiteness.md', [[1, 155]], []),
    ('DV-review', 'DV-review', 'review-boundary-pinning-and-deleted-domain-vacuum-finiteness.md', [], [[1, 91]]),
    ('ID', 'old-preparation', 'sources/ID.md', [[1, 145], [246, 260]], [[146, 245]]),
    ('ID-review', 'old-preparation', 'sources/ID-review.md', [[1, 146]], []),
    ('UC', 'old-preparation', 'sources/UC.md', [[1, 90], [179, 188]], [[91, 178]]),
    ('UC-review', 'old-preparation', 'sources/UC-review.md', [], [[1, 85]]),
    ('AR', 'old-preparation', 'sources/AR.md', [[129, 179]], [[1, 128], [180, 197]]),
    ('AR-review', 'old-preparation', 'sources/AR-review.md', [[62, 97]], [[1, 61], [98, 116]]),
]
roots = {label: B / rel for label, rel, _ in packets}
rows, fresh_full, fresh_selected, retained_total, total = [], 0, 0, 0, 0
for label, binding, bound_path, fresh, retained in sources:
    src = roots[binding] / bound_path
    obj = identity(src)
    assert bound_path in bound_maps[binding]
    def expand(ranges):
        result = []
        for low, high in ranges:
            assert 1 <= low <= high <= obj['LF']
            result.extend(range(low, high + 1))
        assert len(result) == len(set(result))
        return set(result)
    fs, rs = expand(fresh), expand(retained)
    assert not (fs & rs)
    assert fs | rs == set(range(1, obj['LF'] + 1))
    dest = O / 'sources' / (label + '.md')
    shutil.copyfile(src, dest)
    assert dest.read_bytes() == src.read_bytes()
    if len(fs) == obj['LF']:
        fresh_full += len(fs)
    else:
        fresh_selected += len(fs)
    retained_total += len(rs)
    total += obj['LF']
    rows.append({'id': label, 'path': str(dest.relative_to(O)), 'origin': str(src), 'identity': obj,
                 'binding': 'bindings/' + binding + '-freeze.json', 'bound_path': bound_path,
                 'fresh_ranges': fresh, 'fresh_LF': len(fs), 'disjoint_retained_ranges': retained,
                 'disjoint_retained_LF': len(rs), 'new_remote_GET': False})
assert (fresh_full, fresh_selected, retained_total, total) == (613, 347, 590, 1550)
assert sum(p['files_verified'] for p in checked) == 153
save(O / 'source-identities.json', {'sources': rows, 'old_packets_verified': checked,
                                  'original_files_verified': 153, 'identity_is_math_test': False,
                                  'canonical_ID_note': 'ID main260/review146 include adopted navigation; raw258/144 citations are not identities of these copies. No fresh raw or remote mapping verification.'})
save(O / 'read-scope.json', {'kind': 'independent old-source preparation before candidate access',
                           'preparer': '/root/new_unit_intake', 'sources': [{k: r[k] for k in ['id', 'fresh_ranges', 'fresh_LF', 'disjoint_retained_ranges', 'disjoint_retained_LF']} for r in rows],
                           'source_total_LF': 1550, 'fresh_full_LF': 613, 'fresh_selected_LF': 347,
                           'fresh_total_LF': 960, 'disjoint_retained_LF': 590,
                           'candidate_access': False, 'candidate_formulas_received': False,
                           'new_proof_contribution': False, 'new_ancestor_votes': 0, 'new_candidate_votes': 0,
                           'math_programs': 0, 'received_helpers': 0, 'external_primary_retrievals': 0,
                           'new_remote_GETs': 0, 'metadata_invocations': 1,
                           'metadata_successes': 1, 'metadata_failures': 0,
                           'shell_navigation_note': 'Guessed CK source-ledger.md missing; actual freeze/preparation metadata used. Existing old review-request was read. No missing-file reading credited.',
                           'external_fulltext_in_packet': False})

for name in ['source-preparation.md', 'roles-and-execution.md']:
    assert (O / name).exists()
objects = [{'path': str(p.relative_to(O)), **identity(p)} for p in sorted(O.rglob('*')) if p.is_file()]
save(O / 'freeze.json', {'unit': 'Ising 3.3.3', 'kind': 'independent old-source preparation, no new theorem or review vote',
                        'preparer': '/root/new_unit_intake', 'candidate_access_before_freeze': False,
                        'new_proof_contribution': False, 'objects': objects, 'bound_count': len(objects),
                        'total_files': len(objects) + 1, 'math_programs': 0, 'received_helpers': 0,
                        'metadata_invocations': 1, 'metadata_successes': 1, 'metadata_failures': 0})
print(json.dumps({'phase': 'FROZEN', 'files': len(objects) + 1, 'bound': len(objects),
                  'main': identity(O / 'source-preparation.md'), 'freeze': identity(O / 'freeze.json'),
                  'old_files_verified_unchanged': 153, 'fresh_full_LF': fresh_full,
                  'fresh_selected_LF': fresh_selected, 'retained_LF': retained_total,
                  'math_programs': 0, 'received_helpers': 0, 'metadata_invocations': 1}, indent=2))
