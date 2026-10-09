from pathlib import Path
import difflib
import hashlib
import json
import re

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'multiple-source-certificate-continuation-review'
assert not (OUT / 'freeze.json').exists(), 'Never rewrite a frozen review'

def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    assert not path.exists(), f'Refusing to overwrite {path}'
    path.write_bytes(data)

def put_json(path, value):
    put(path, (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode())

packets = [
    ('author-v1', BASE / 'multiple-source-certificate-followup', 18,
     'd94e15ded3a93a71439cadafa43380f0e7292a35758b8c8b1b558e7867a9f95c'),
    ('author-v2', BASE / 'multiple-source-certificate-followup-v2', 5,
     'bbd34dd05bb1a12c62ea2c4c15fdb6599db09d4dcc38b7aff3b2b7ac87753390'),
    ('independent-preparation', BASE / 'multiple-source-certificate-review/source-preparation', 18,
     '988081fe0970447f8d98afb24f9c255565444d0c912696e7e47c537db4890ec2'),
]
archive_inventory = []
input_identities = {}
for label, directory, expected_count, freeze_sha in packets:
    raw_freeze = (directory / 'freeze.json').read_bytes()
    assert identity(raw_freeze)['sha256'] == freeze_sha
    manifest = json.loads(raw_freeze)
    objects = manifest['objects']
    assert len(objects) + 1 == expected_count
    declared = {obj['path'] for obj in objects} | {'freeze.json'}
    assert len(declared) == expected_count
    actual = {str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file()}
    assert actual == declared, (label, actual ^ declared)
    for obj in objects:
        rel = Path(obj['path'])
        assert not rel.is_absolute() and '..' not in rel.parts
        path = directory / rel
        assert not path.is_symlink()
        data = path.read_bytes()
        info = identity(data)
        for key in ('bytes', 'sha256', 'git_blob'):
            assert info[key] == obj[key], (label, obj['path'], key)
        assert info['LF'] == obj.get('LF', obj.get('lf'))
        assert info['CR'] == obj.get('CR', obj.get('cr'))
    for rel in sorted(declared):
        src = directory / rel
        data = src.read_bytes()
        target = OUT / 'archive' / label / rel
        put(target, data)
        assert target.read_bytes() == data
        input_identities[str(src)] = identity(data)
        archive_inventory.append({'source': str(src), 'copy': str(target.relative_to(OUT)), **identity(data)})

v1 = packets[0][1] / 'joint-coverage-of-source-change-certificates.md'
v2 = packets[1][1] / 'joint-coverage-of-source-change-certificates.md'
old, new = v1.read_bytes(), v2.read_bytes()
assert identity(old)['sha256'] == '1620bf3af62c9f4fc5e16bcb072b5a66b73dd87c7caa49901c30a986c78c18dd'
assert identity(new)['sha256'] == '25fe88a5daec77fe9574f0a45835e9786b0885091fe3913ff9cffc13c15a3dec'
correction = json.loads((packets[1][1] / 'correction.json').read_bytes())
assert len(correction['exact_replacements']) == 5
rebuilt = old
for item in correction['exact_replacements']:
    before, after = item['before'].encode(), item['after'].encode()
    assert rebuilt.count(before) == 1, item['reason']
    rebuilt = rebuilt.replace(before, after, 1)
assert rebuilt == new
old_displays = re.findall(rb'\\\[\n.*?\\\]', old, re.S)
new_displays = re.findall(rb'\\\[\n.*?\\\]', new, re.S)
assert len(old_displays) == 22 and old_displays == new_displays
assert re.findall(rb'\\tag\{MC(\d+)\}', new) == [str(i).encode() for i in range(1, 23)]
expected_diff = ''.join(difflib.unified_diff(
    old.decode().splitlines(keepends=True), new.decode().splitlines(keepends=True),
    fromfile='MC-v1/joint-coverage-of-source-change-certificates.md',
    tofile='MC-v2/joint-coverage-of-source-change-certificates.md'))
assert expected_diff.encode() == (packets[1][1] / 'v1-to-v2.diff').read_bytes()

source_names = ['SC', 'SC-review', 'CS', 'CS-review', 'RSO', 'RSO-review', 'RM-v2', 'RM-review']
source_reading = []
for name in source_names:
    author = packets[0][1] / 'source-preparation/sources' / (name + '.md')
    own = packets[2][1] / 'sources' / (name + '.md')
    assert author.read_bytes() == own.read_bytes()
    info = identity(own.read_bytes())
    source_reading.append({'key': name, 'source': str(own), **info,
                           'fresh_ranges': [[1, info['LF']]], 'retained_only_ranges': []})
assert sum(s['LF'] for s in source_reading) == 1321
put_json(OUT / 'reading-scope.json', {
    'reviewer': 'foundation_audit', 'target_version': 'MC-v2',
    'old_sources_fresh_complete_LF': 1321, 'old_sources_retained_only_LF': 0,
    'old_sources': source_reading, 'candidate_v1_full': [1, 253], 'candidate_v2_full_reread': [1, 253],
    'request_full': [1, 16], 'author_ledger_full': [1, 15], 'source_ledger_full': [1, 15],
    'v2_diff_full': [1, 46], 'correction_json_full': [1, 50],
    'administrative_CS_role_clarification': [1, 5],
    'new_primary_reads': 0, 'new_remote_GETs': 0, 'ancestor_review_votes': 0,
    'new_complete_review_votes': 1, 'source_preparation_preceded_candidate': True,
})

for absolute, before in input_identities.items():
    assert identity(Path(absolute).read_bytes()) == before
put_json(OUT / 'identity-verification.json', {
    'status': 'PASS', 'verdict': 'MC-v2 PASS after correction',
    'mandatory_v1_findings': 3, 'resolved': 3, 'outstanding': 0,
    'original_author_v1_files_unchanged': 18, 'original_author_v2_files_unchanged': 5,
    'original_independent_preparation_files_unchanged': 18,
    'archived_frozen_files': len(archive_inventory), 'inventory': archive_inventory,
    'exact_replacements_verified': 5, 'numbered_displays_byte_identical': 22,
    'exact_unified_diff_verified': True, 'old_source_body_pairs_identical': 8,
    'mathematical_programs': 0, 'received_helpers_executed': 0,
    'selfwritten_uv_metadata_this_final_review': 1,
    'selfwritten_uv_metadata_including_preparation': 2,
    'read_only_navigation_failures': ['author-ledger.md not found; actual author-execution-and-role-ledger.md subsequently read'],
    'old_objects_repo_and_remote_modified': False,
})
objects = []
for path in sorted(OUT.rglob('*')):
    if path.is_file():
        objects.append({'path': str(path.relative_to(OUT)), **identity(path.read_bytes())})
assert len(objects) == 47, len(objects)
put_json(OUT / 'freeze.json', {
    'schema': 'MC-v2-complete-independent-review-v1', 'reviewer': 'foundation_audit',
    'verdict': 'PASS for MC-v2', 'mandatory_v1_findings': 3, 'resolved': 3, 'outstanding': 0,
    'review_votes': 1, 'new_ancestor_votes': 0, 'bound_file_count': len(objects),
    'total_packet_file_count': len(objects) + 1, 'objects': objects,
    'mathematical_programs': 0, 'received_helpers_executed': 0,
})
for obj in objects:
    assert identity((OUT / obj['path']).read_bytes()) == {k: v for k, v in obj.items() if k != 'path'}
for absolute, before in input_identities.items():
    assert identity(Path(absolute).read_bytes()) == before
print(json.dumps({'status': 'PASS', 'files': len(objects) + 1, 'bound': len(objects),
    'review': identity((OUT / 'review-joint-coverage-of-source-change-certificates.md').read_bytes()),
    'freeze': identity((OUT / 'freeze.json').read_bytes())}, indent=2))
