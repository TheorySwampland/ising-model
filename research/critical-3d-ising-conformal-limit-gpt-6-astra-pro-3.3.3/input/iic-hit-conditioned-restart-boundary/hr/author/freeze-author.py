"""Self-written metadata only. No mathematical calculation or received helper."""
from pathlib import Path
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
BASE = ROOT / 'iic-scale-meeting-followup'

def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def check(path, expected):
    actual = identity(path)
    for key in ('bytes', 'LF', 'CR', 'sha256', 'git_blob'):
        if key in expected:
            assert actual[key] == expected[key], (str(path), key, actual[key], expected[key])
    return actual

def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

assert not (BASE / 'freeze.json').exists(), 'Never overwrite an author freeze'
prep = BASE / 'source-preparation'
check(prep / 'freeze.json', {'sha256': '5f6c8acc5a91f9a2dc5cc3140ee0ec9bb2cde74ab2b518e19d67c07baa18f129'})
prep_record = json.loads((prep / 'freeze.json').read_text())
for item in prep_record['objects']:
    check(prep / item['path'], item)

supplements = [
    {'name': 'GM', 'source': ROOT / 'iic-root-mass-followup/gaussian-root-mass-in-the-original-current-iic.md',
     'source_freeze': ROOT / 'iic-root-mass-followup/freeze.json',
     'freeze_member': 'gaussian-root-mass-in-the-original-current-iic.md',
     'sha256': '5e7706540675a77c3a7ebb157c943d22cadf7fc04ff8a1060f62268e34814d75',
     'selected_LF_ranges': [[35, 130]], 'unique_selected_LF': 96},
    {'name': 'CK', 'source': ROOT / 'iic-exterior-history-followup/source-preparation/sources/CK.md',
     'source_freeze': ROOT / 'iic-exterior-history-followup/source-preparation/freeze.json',
     'freeze_member': 'sources/CK.md',
     'sha256': 'e6fe739cb60abf8bd7a0d13bc60fcb090bb72ac3343be1753c504fd300139976',
     'selected_LF_ranges': [[1, 80], [90, 215]], 'unique_selected_LF': 206}
]
(BASE / 'supplemental-reading').mkdir(exist_ok=True)
supplement_rows = []
for source in supplements:
    item = next(x for x in json.loads(source['source_freeze'].read_text())['objects']
                if x['path'] == source['freeze_member'])
    actual = check(source['source'], item)
    assert actual['sha256'] == source['sha256']
    destination = BASE / 'supplemental-reading' / (source['name'] + '.md')
    assert not destination.exists()
    destination.write_bytes(source['source'].read_bytes())
    check(destination, actual)
    supplement_rows.append({
        'name': source['name'], 'path': str(destination.relative_to(BASE)),
        'original_path': str(source['source']), 'original_freeze': str(source['source_freeze']),
        'original_freeze_identity': identity(source['source_freeze']),
        'original_freeze_member': source['freeze_member'],
        'reading': 'post-preparation selected exploratory context, not an additional HR proof premise',
        'LF_ranges': source['selected_LF_ranges'], 'unique_selected_LF': source['unique_selected_LF'],
        **actual})
write_json(BASE / 'supplemental-reading.json', {
    'source_preparation_unchanged': True, 'fresh_selected_context_LF': 302,
    'new_external_primary_reads': 0, 'rows': supplement_rows})

main = BASE / 'hit-conditioned-iic-total-law-and-restart-boundary.md'
assert identity(main)['CR'] == 0
write_json(BASE / 'verification.json', {
    'preparation_bound_objects_checked': len(prep_record['objects']),
    'supplemental_original_members_checked': len(supplement_rows),
    'preparation_freeze_unchanged': True,
    'mathematical_programs': 0, 'received_helpers_executed': 0,
    'author_metadata_successes_this_final_stage': 1,
    'author_metadata_successes_including_preparation': 2,
    'author_metadata_failures': 0,
    'review_status': 'not reviewed by this author; independent full review requested'})

objects = [{'path': str(p.relative_to(BASE)), **identity(p)}
           for p in sorted(BASE.rglob('*')) if p.is_file() and p != BASE / 'freeze.json']
write_json(BASE / 'freeze.json', {
    'unit': 'Ising 3.3.3', 'label': 'HR-v1',
    'status': 'author-frozen awaiting complete nonauthor review',
    'author': 'transport_review', 'root_proof_contributions': 0,
    'bound_objects': len(objects), 'total_files_including_freeze': len(objects) + 1,
    'mathematical_programs': 0, 'received_helpers_executed': 0,
    'author_metadata_successes_including_preparation': 2,
    'new_ancestor_review_votes': 0, 'old_source_preparation_unchanged': True,
    'objects': objects})
print(json.dumps({'main': identity(main), 'freeze': identity(BASE / 'freeze.json'),
                  'bound_objects': len(objects), 'total_files': len(objects) + 1}, indent=2))
