"""Self-written LTS author-reception metadata checks; no mathematics or imports of received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

DEST = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/lts-review-author-acceptance')
REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/lts-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/next-actual-geometry-variance-gap')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    path = Path(path)
    data = path.read_bytes()
    data.decode('utf-8')
    return {
        'path': str(path), 'bytes': len(data), 'LF': data.count(b'\n'),
        'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }


def compare(left, right):
    return {key: {'expected': left[key], 'actual': right[key]}
            for key in FIELDS if left[key] != right[key]}


def write_new(name, value):
    with (DEST / name).open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


freeze_path = REVIEW / 'review-freeze.json'
freeze_id = identity(freeze_path)
assert freeze_id['sha256'] == '837379a449f94a9931d5ec2fa4435c57cb47a76214e84707c7702e59781f7548'
freeze = json.loads(freeze_path.read_text())
records = []
for item in freeze['bound_objects']:
    assert Path(item['path']).is_absolute()
    actual = identity(item['path'])
    differences = compare(item, actual)
    records.append({'expected': item, 'actual': actual, 'differences': differences})
assert len(records) == freeze['binding_count'] == 91
assert len({item['actual']['path'] for item in records}) == len(records)
assert all(not item['differences'] for item in records)
actual_files = sorted(str(path.relative_to(REVIEW)) for path in REVIEW.rglob('*') if path.is_file())
expected_files = sorted(freeze['resident_files_including_freeze'])
assert actual_files == expected_files
assert len(actual_files) == freeze['resident_file_count_including_freeze'] == 30

copies = []
for path in sorted((REVIEW / 'candidate').iterdir()):
    assert path.is_file()
    original = AUTHOR / path.name
    received_id, original_id = identity(path), identity(original)
    differences = compare(original_id, received_id)
    assert not differences
    copies.append({'original': original_id, 'received_copy': received_id, 'differences': differences})
assert len(copies) == 16
assert sorted(path.name for path in AUTHOR.iterdir() if path.is_file()) == sorted(path.name for path in (REVIEW/'candidate').iterdir())

main_id = identity(REVIEW / 'complete-independent-review.md')
assert main_id['sha256'] == 'a87ad84fd5dd8cf7ea03c31a30f44a03047fb350662e61fbe15b7345e2c35c7a'
assert not compare(freeze['main_review'], main_id)
assert not compare(freeze['candidate_main'], identity(REVIEW/'candidate/local-thermal-scores-and-the-original-colored-variance-gap.md'))
assert not compare(freeze['candidate_freeze'], identity(REVIEW/'candidate/lts-freeze.json'))
assert not compare(freeze['own_preparation_freeze'], identity(freeze['own_preparation_freeze']['path']))

result = {
    'actor': '/root/main_frontier_audit',
    'checked_utc': datetime.now(timezone.utc).isoformat(),
    'role': 'sole LTS proof author receiving one complete nonauthor review',
    'freeze': freeze_id,
    'main_review': main_id,
    'direct_binding_count': len(records),
    'resident_binding_count': sum(item['expected']['residency'] == 'resident' for item in records),
    'external_binding_count': sum(item['expected']['residency'] == 'external' for item in records),
    'direct_binding_records': records,
    'exact_resident_files': actual_files,
    'resident_files_including_freeze': len(actual_files),
    'unchanged_original_candidate_file_comparisons': copies,
    'candidate_original_and_review_copy_file_sets_equal': True,
    'own_original_author_files_modified': False,
    'differences': 0,
    'root_846_checks_reexecuted_or_inherited': False,
    'reviewer_deep_checks_reexecuted_or_inherited': False,
    'byte_reading_is_not_semantic_source_reading': True,
    'received_helpers_executed_imported_sourced': 0,
    'mathematical_programs': 0,
    'new_independent_LTS_votes': 0,
    'author_decision': None,
    'original_problem': 'OPEN',
}
write_new('received-review-verification.json', result)
print(json.dumps({key: result[key] for key in ['checked_utc', 'direct_binding_count', 'resident_binding_count', 'external_binding_count', 'resident_files_including_freeze', 'differences', 'author_decision', 'original_problem']}, ensure_ascii=False))
print(json.dumps({'candidate_original_copy_comparisons': len(copies), 'written_result': identity(DEST/'received-review-verification.json')}, ensure_ascii=False))
