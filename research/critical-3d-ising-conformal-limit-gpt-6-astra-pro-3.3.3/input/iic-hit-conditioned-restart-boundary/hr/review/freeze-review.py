from pathlib import Path
import hashlib
import json
import shutil

BASE = Path('/workspace/scratch/028fc82c1e64')
DEST = Path(__file__).resolve().parent

def identity(p, root):
    b = p.read_bytes()
    return {'path': p.relative_to(root).as_posix(), 'bytes': len(b),
            'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def matches(p, row):
    value = identity(p, p.parent)
    for key in ('bytes', 'sha256', 'git_blob'):
        if key in row:
            assert value[key] == row[key], (str(p), key)
    for upper, lower in [('LF', 'lf'), ('CR', 'cr')]:
        if upper in row or lower in row:
            assert value[upper] == row.get(upper, row.get(lower)), (str(p), upper)

def verify_packet(rel, copyrel, sha, expected):
    source = BASE / rel
    freeze = source / 'freeze.json'
    assert identity(freeze, source)['sha256'] == sha
    data = json.loads(freeze.read_text())
    rows = data['objects']
    assert len(rows) + 1 == expected
    names = sorted(r['path'] for r in rows) + ['freeze.json']
    actual = [p.relative_to(source).as_posix() for p in source.rglob('*') if p.is_file()]
    assert sorted(actual) == sorted(names)
    copied = DEST / copyrel
    copied_names = [p.relative_to(copied).as_posix() for p in copied.rglob('*') if p.is_file()]
    assert sorted(copied_names) == sorted(names)
    for row in rows:
        matches(source / row['path'], row)
    for name in names:
        assert (source / name).read_bytes() == (copied / name).read_bytes(), name
    return {'original_path': str(source), 'copied_relative': copyrel,
            'packet_files': expected, 'bound_files': expected - 1,
            'original_freeze_sha256': sha, 'all_exact_unchanged': True}

assert not (DEST / 'freeze.json').exists()
results = [
    verify_packet('iic-scale-meeting-followup', 'author-packet',
                  '58aebd266bb838aae20a0e07b90a5504072f34dc38ca2170b1426f498146fc2f', 30),
    verify_packet('iic-scale-meeting-review/source-preparation', 'pre-candidate-source-preparation',
                  'c22d21febcb9570ccc94ebe98c6957b8de64b0e6e1f7a3e127d01ec4c953f9cb', 20)
]

origin = BASE / 'pcc-component-amplitude-source-preparation'
origin_freeze = origin / 'freeze.json'
origin_data = json.loads(origin_freeze.read_text())
additional = DEST / 'additional-sources'
additional.mkdir(exist_ok=False)
shutil.copyfile(origin_freeze, additional / 'origin-freeze.json')
bindings = []
for name in ('FE.md', 'FE-review.md'):
    rel = 'sources/' + name
    rows = [r for r in origin_data['objects'] if r['path'] == rel]
    assert rows, rel
    for row in rows:
        matches(origin / rel, row)
    target = additional / name
    shutil.copyfile(origin / rel, target)
    assert target.read_bytes() == (origin / rel).read_bytes()
    bindings.append({'source_absolute': str(origin / rel), 'copied_relative': 'additional-sources/' + name,
                     'origin_freeze_absolute': str(origin_freeze),
                     'origin_freeze_identity': identity(origin_freeze, origin),
                     'origin_member': rel, 'identity': identity(target, DEST),
                     'scope': 'selected body ranges only; complete string copied for identity'})
(additional / 'bindings.json').write_text(json.dumps(bindings, ensure_ascii=False, indent=2) + '\n')

scope = json.loads((DEST / 'read-scope.json').read_text())
fresh_total = 0
overlap_total = 0
for row in scope['source_fresh_selected_in_this_review']:
    p = DEST / row['path']
    lines = identity(p, DEST)['LF']
    covered = set()
    for start, end in row['LF_ranges']:
        assert 1 <= start <= end <= lines
        covered.update(range(start, end + 1))
    assert len(covered) == row['distinct_LF']
    fresh_total += len(covered)
    overlap_total += row['overlap_with_preparation_fresh_LF']
assert fresh_total == 433 and overlap_total == 145
assert 1395 + fresh_total - overlap_total == 1683
assert 605 - 61 - 86 == 458

main = DEST / 'review-hit-conditioned-iic-total-law-and-restart-boundary.md'
assert b'**Verdict: PASS for HR-v1' in main.read_bytes()
final_report = {'original_packets': results, 'additional_sources': bindings,
                'all_original_and_copied_objects_exact': True,
                'mathematical_programs': 0, 'received_helpers': 0,
                'current_review_metadata_invocations': {'success': 2, 'failure': 0},
                'fresh_review_source_LF': fresh_total,
                'preparation_overlap_LF': overlap_total,
                'combined_distinct_fresh_source_LF': 1683,
                'combined_retained_from_preparation_LF': 458}
(DEST / 'final-object-verification.json').write_text(json.dumps(final_report, ensure_ascii=False, indent=2) + '\n')
files = sorted(p for p in DEST.rglob('*') if p.is_file())
objects = [identity(p, DEST) for p in files]
freeze = {'schema': 'HR-v1-complete-nonauthor-review',
          'reviewer': '/root/new_unit_intake', 'author': '/root/transport_review',
          'verdict': 'PASS', 'mandatory_corrections': 0,
          'new_HR_review_votes': 1, 'new_ancestor_review_votes': 0,
          'main': identity(main, DEST),
          'packet_count': len(objects) + 1, 'bound_count': len(objects),
          'mathematical_programs': 0, 'received_helpers': 0,
          'objects': objects}
(DEST / 'freeze.json').write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'packet_count': freeze['packet_count'], 'bound_count': freeze['bound_count'],
                  'verdict': freeze['verdict'], 'main': identity(main, DEST),
                  'freeze': identity(DEST / 'freeze.json', DEST),
                  'current_metadata_success': 2, 'current_metadata_failure': 0,
                  'mathematical_programs': 0}, ensure_ascii=False, indent=2))
