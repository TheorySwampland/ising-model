"""Reviewer-written metadata reception only; never execute received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-actual-fk-feedback-comparison')
PREP = HERE.parent / 'qpf-review-preparation'

def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def dump(name, value):
    target = HERE / name
    assert not target.exists(), target
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

freeze_bytes = (AUTHOR / 'qpf-freeze.json').read_bytes()
freeze_id = identity(freeze_bytes)
assert freeze_id['sha256'] == '9365a7fbf2d5fcc443e64dd1b84cf21dce2cd5599a008db9145720cf2e8c11ee'
assert freeze_id['git_blob'] == 'a210bdc2d80133cb01efb1fef5857eacedae5593'
manifest = json.loads(freeze_bytes)
received = HERE / 'candidate'
received.mkdir()
results = []
for record in manifest['bound_objects']:
    original = AUTHOR / record['path'] if record['residency'] == 'resident' else Path(record['path'])
    data = original.read_bytes()
    actual = identity(data)
    differences = {key: {'expected': record[key], 'actual': value} for key, value in actual.items()
                   if record.get(key) != value}
    assert not differences, (original, differences)
    item = {'original_path': str(original), 'author_record': record, 'actual': actual,
            'differences': differences, 'reading_status_at_intake': 'identity only; semantic coverage to follow'}
    if record['residency'] == 'resident':
        copy = received / record['path']
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_bytes(data)
        assert copy.read_bytes() == data
        item['review_copy'] = str(copy)
    results.append(item)
(received / 'qpf-freeze.json').write_bytes(freeze_bytes)
author_set = sorted(str(p.relative_to(AUTHOR)) for p in AUTHOR.rglob('*') if p.is_file())
copy_set = sorted(str(p.relative_to(received)) for p in received.rglob('*') if p.is_file())
expected_set = sorted(manifest['resident_files_including_freeze'])
assert author_set == expected_set == copy_set
prep_bytes = (PREP / 'preparation-freeze.json').read_bytes()
assert identity(prep_bytes)['sha256'] == '389137f40ac50797595f16aaba6cec02de677197193a041eab9be243aaaa3260'
prep_source_files = [p for p in (PREP / 'sources').iterdir() if p.is_file()]
source_matches = []
for old in sorted(prep_source_files):
    old_data = old.read_bytes()
    matches = [str(p) for p in (received / 'sources').iterdir() if p.is_file() and p.read_bytes() == old_data]
    assert len(matches) == 1, (old, matches)
    source_matches.append({'own_preparation_copy': str(old), 'candidate_copy': matches[0],
                           'identity': identity(old_data), 'exact_bytes_equal': True,
                           'scope': 'Own frozen reading retained; not a new complete reread.'})
assert len(source_matches) == 35
now = datetime.now(timezone.utc).isoformat()
dump('opening-contact.json', {
    'recorded_utc': now, 'reviewer': '/root/source_response_route', 'candidate': 'QPF-v1',
    'new_review_directory': str(HERE), 'absence_observed': True,
    'absence_timing': 'test ! -e succeeded before the independently returned 2026-10-12T10:32:24.578160020Z; mkdir subsequently succeeded',
    'formal_handoff': 'Root delivered the full immutable author packet after reporting actual reception of my frozen QPF old-source preparation.',
    'before_handoff': 'Only the formally authorized locator and 35 old objects were read; author freeze status was indirect metadata. No QPF body/formula/formation/roles/request/freeze had been opened.',
    'after_handoff_contact_so_far': 'Directory path inventory and complete author freeze 1-1252 LF; root AGENTS copy reread. Main, author roles and request still unread at this opening record.',
    'navigation': 'Initial rg --files AGENTS.md across workspace was limited intentionally to first30 returned file names; no other new candidate bodies were opened.',
    'own_preparation_freeze': {'path': str(PREP / 'preparation-freeze.json'), **identity(prep_bytes)},
    'role': 'Independent nonauthor QPF reviewer; existing SSG/PPD/BFV and other review identities remain historical. No inherited ancestor vote.',
    'proof_author': '/root/selected_spin_route', 'root_role': 'Direction, reception and publisher; no QPF new proof or independent vote',
    'received_helpers_execution_import_source': 0, 'mathematical_programs': 0,
    'new_remote_GET': 0, 'remote_writes': 0, 'old_objects_modified': 0,
    'verdict': None, 'original_problem': 'OPEN'
})
dump('candidate-intake.json', {
    'checked_utc': now, 'checker': 'reviewer-written receive_candidate.py via uv run --no-project python',
    'author_root': str(AUTHOR), 'freeze': {'path': str(AUTHOR / 'qpf-freeze.json'), **freeze_id},
    'bound_count': len(results), 'resident_bound': sum(x['author_record']['residency']=='resident' for x in results),
    'external_bound': sum(x['author_record']['residency']=='external' for x in results),
    'resident_file_count_including_freeze': len(copy_set),
    'set_equal': True, 'differences': [], 'objects': results,
    'own_preparation_source_matches': source_matches,
    'execution_scope': 'Read/hash/copy/JSON metadata only; no mathematical calculation, received helper execution, import or source.'
})
print(json.dumps({'checked_utc': now, 'author_freeze': freeze_id, 'bound_count': len(results),
                  'resident_bound': 84, 'external_bound': 25, 'resident_file_set': len(copy_set),
                  'own_preparation_source_matches': len(source_matches), 'differences': 0}, ensure_ascii=False))
