"""Reviewer-written byte metadata only; never runs archived or received code."""
from pathlib import Path
import datetime
import hashlib
import json
import shutil
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = Path(__file__).resolve().parent
INPUTS = (
    ('author-packet', BASE / 'random-infinite-deletion-followup',
     '1171d2a47960f61d8d5547658e95224e9e24379dfe84c0a6a72cfa9c0b92f763', 16),
    ('independent-source-preparation', BASE / 'random-infinite-deletion-review/source-preparation',
     '6698e227710ae7d5192ffe316fc1780ce47d37f155cfd980d9e612d38232db15', 24),
)

def identity(path):
    raw = path.read_bytes()
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'),
                sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest())

def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

def verify_input(label, root, expected_hash, expected_count, copy):
    manifest = root / 'freeze.json'
    assert identity(manifest)['sha256'] == expected_hash, (root, 'freeze hash')
    objects = json.loads(manifest.read_text())['objects']
    expected = {x['path'] for x in objects} | {'freeze.json'}
    files = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert files == expected and len(files) == expected_count, (root, 'inventory')
    for item in objects:
        actual = identity(root / item['path'])
        for field in actual:
            assert item[field] == actual[field], (root, item['path'], field)
    records = []
    for name in sorted(files):
        original, archived = root / name, OUT / label / name
        if copy:
            assert not archived.exists(), archived
            archived.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(original, archived)
        assert original.read_bytes() == archived.read_bytes(), (label, name, 'copy')
        records.append(dict(path=name, **identity(original)))
    return dict(label=label, original_path=str(root), total_files=len(files),
                bound_count=len(objects), unchanged=True, exact_archive=True, objects=records)

mode = sys.argv[1]
assert mode in ('prepare', 'freeze')
assert not (OUT / 'freeze.json').exists(), 'Frozen review cannot be modified'
reports = [verify_input(*item, copy=(mode == 'prepare')) for item in INPUTS]
if mode == 'prepare':
    # Match the six duplicated actual source strings, without treating identity as reading.
    overlaps = []
    for name in ('GM', 'GM-review', 'FE', 'FE-review', 'ID', 'ID-review'):
        author = OUT / 'author-packet/source-preparation/sources' / (name + '.md')
        own = OUT / 'independent-source-preparation/sources' / (name + '.md')
        assert author.read_bytes() == own.read_bytes(), name
        overlaps.append(dict(source=name, exact=True, **identity(author)))
    write_json(OUT / 'identity-verification.json', dict(
        kind='reviewer byte metadata, not mathematical testing',
        created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        input_packets=reports, source_overlaps=overlaps,
        original_files_verified=40, external_primary_cache_copied=False,
        mathematical_programs=0, received_helpers_executed=0))
    print(json.dumps(dict(operation='prepare', verified_original_files=40,
                          exact_source_overlaps=6, mathematical_programs=0)))
else:
    objects = [dict(path=str(p.relative_to(OUT)), **identity(p))
               for p in sorted(OUT.rglob('*')) if p.is_file()]
    manifest = dict(schema='complete-nonauthor-review-v1', unit='Ising 3.3.3',
                    verdict='PASS', mandatory_corrections=0,
                    reviewer='/root/new_unit_intake', author='/root',
                    created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    total_files=len(objects)+1, bound_count=len(objects),
                    candidate_main_sha256='b04e456b2983a3642d6a649c422e39475ac69cf707eacf005d5bb0e6996bf69d',
                    candidate_main_git_blob='8b6a578e0e6900d54739d293d8f5ae418f88095c',
                    original_files_reverified=40, mathematical_programs=0,
                    received_helpers_executed=0, self_written_uv_metadata_runs=2,
                    new_ancestor_review_votes=0, external_primary_cache_copied=False,
                    objects=objects)
    write_json(OUT / 'freeze.json', manifest)
    print(json.dumps(dict(operation='freeze', total_files=manifest['total_files'],
                          bound_count=manifest['bound_count'], freeze=identity(OUT / 'freeze.json'),
                          review=identity(OUT / 'review-uniform-critical-spin-kernels-and-random-infinite-deletion.md'))))
