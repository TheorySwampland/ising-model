from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'input-image-record-interface-review/source-preparation'
assert not (HERE / 'freeze.json').exists()

def ident(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def write_json(relative, obj):
    path = HERE / relative
    assert not path.exists(), str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + '\n')

def copy_exact(source, relative):
    target = HERE / relative
    assert not target.exists(), str(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    target.write_bytes(data)
    assert source.read_bytes() == target.read_bytes() == data

OLD = {
    'NPF': 'native-prediction-frontier-review/source-preparation',
    'SNC': 'selected-scale-native-capture-frontier',
    'SNC-prep': 'selected-scale-native-capture-frontier/source-preparation',
    'SQE': 'sq-selected-scale-interface-followup',
    'SQE-review': 'sq-selected-scale-interface-continuation-review',
    'OQ': 'core-tail-followup',
}
expected = {
    'NPF': '6c4a8ad0e68bf669ae445806aeca7971ae01f66387d5a7f11ba99884906f326c',
    'SNC-prep': 'e77154c305b8463d3c8979281cd099acca393062a7f4cec8a91fee764d8b71b8',
    'SQE': '8808615bbd5a4733b399c04af274b3b5df794c3d26377a336d5d91a949f5368b',
    'SQE-review': '946f91bfe5556c36bf6e72c48fe05a7a1f2f159887b2e6ca88a69c667e627a6a',
}
tables = {}
bindings = []
protected = {}
for label, olddir in OLD.items():
    path = BASE / olddir / 'freeze.json'
    fi = ident(path)
    if label in expected:
        assert fi['sha256'] == expected[label], label
    body = json.loads(path.read_text())
    tables[label] = {row['path']: row for row in body['objects']}
    assert len(tables[label]) == len(body['objects'])
    protected[str(path)] = path.read_bytes()
    dest = f'bindings/{label}-freeze.json'
    copy_exact(path, dest)
    bindings.append({'label': label, 'original_path': str(path), 'copy_path': dest, **fi})

def check_bound(label, relative):
    source = BASE / OLD[label] / relative
    actual = ident(source)
    old = tables[label][relative]
    for key, value in actual.items():
        assert value == old[key], (label, relative, key)
    protected[str(source)] = source.read_bytes()
    return source, actual

extra_bindings = [
    ('NPF', 'identities-and-reading.json', 'NPF-identities-and-reading.json'),
    ('SNC', 'source-preparation/identities-and-reading.json', 'SNC-identities-and-reading.json'),
    ('SNC', 'late-old-sources/identities.json', 'SNC-late-identities.json'),
    ('SNC', 'author-history-and-source-scope.md', 'SNC-author-history-and-source-scope.md'),
]
for label, relative, filename in extra_bindings:
    path, actual = check_bound(label, relative)
    dest = 'bindings/' + filename
    copy_exact(path, dest)
    bindings.append({'label': filename, 'original_path': str(path), 'copy_path': dest, **actual})

specs = [
    ('SQE', 'SQE', 'original-sq-neighborhoods-and-existing-record-scales.md', [(1,145)], None),
    ('SQE-review', 'SQE-review', 'review-original-sq-neighborhoods-and-existing-record-scales.md', [(1,84)], None),
    ('NS-batch14', 'OQ', 'sources/NS.md', [(1,266)], None),
    ('NS-batch14-review', 'OQ', 'sources/NS-review.md', [(1,173)], None),
    ('SNC-v2', 'NPF', 'sources/SNC-v2.md', [(1,76),(154,177)], 'bindings/NPF-identities-and-reading.json'),
    ('SNC-review', 'NPF', 'sources/SNC-review.md', [], 'bindings/NPF-identities-and-reading.json'),
    ('CD', 'NPF', 'sources/CD.md', [(11,145)], 'bindings/NPF-identities-and-reading.json'),
    ('CD-review', 'NPF', 'sources/CD-review.md', [], 'bindings/NPF-identities-and-reading.json'),
    ('LH', 'NPF', 'sources/LH.md', [(13,39),(201,209)], 'bindings/NPF-identities-and-reading.json'),
    ('LH-review-v2', 'NPF', 'sources/LH-review-v2.md', [], 'bindings/NPF-identities-and-reading.json'),
    ('SP', 'NPF', 'sources/SP.md', [(1,49),(260,278)], 'bindings/NPF-identities-and-reading.json'),
    ('SP-review', 'NPF', 'sources/SP-review.md', [], 'bindings/NPF-identities-and-reading.json'),
    ('PQ', 'SNC', 'late-old-sources/ns-bounded-prefix-response-comparison.md', [(1,115),(270,344)], 'bindings/SNC-author-history-and-source-scope.md'),
    ('PQ-review-P44', 'SNC', 'late-old-sources/review-p44-bounded-response-and-common-potential.md', [], 'bindings/SNC-author-history-and-source-scope.md'),
    ('SSW', 'SNC', 'source-preparation/sources/SSW.md', [(1,50),(116,145),(182,274)], 'bindings/SNC-author-history-and-source-scope.md'),
    ('SSW-review', 'SNC', 'source-preparation/sources/SSW-review.md', [], 'bindings/SNC-author-history-and-source-scope.md'),
    ('CE', 'SNC', 'source-preparation/sources/CE.md', [(1,47),(94,128),(317,350)], 'bindings/SNC-author-history-and-source-scope.md'),
    ('CE-review-P45', 'SNC', 'late-old-sources/review-p45-bounded-current-event.md', [], 'bindings/SNC-author-history-and-source-scope.md'),
]

def intervals(lines):
    out = []
    for i in sorted(lines):
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return out

sources = []
for label, group, relative, ranges, prior in specs:
    path, actual = check_bound(group, relative)
    copy_path = f'sources/{label}.md'
    copy_exact(path, copy_path)
    all_lines = set(range(1, actual['LF'] + 1))
    fresh = {i for lo, hi in ranges for i in range(lo, hi + 1)}
    assert fresh <= all_lines
    retained = all_lines - fresh
    assert prior or not retained, label
    sources.append({'label': label, 'original_path': str(path), 'copy_path': copy_path,
                    'source_freeze': f'bindings/{group}-freeze.json', **actual,
                    'fresh_read_ranges_LF': intervals(fresh), 'fresh_LF': len(fresh),
                    'retained_personal_ranges_LF': intervals(retained), 'retained_LF': len(retained),
                    'previous_personal_reading_evidence': prior,
                    'complete_main_or_review_coverage': True,
                    'scope': 'batch14 source-law/synchronization ancestor only; not proper Q' if label.startswith('NS-batch14') else 'old contract only; candidate unseen'})

fresh = sum(x['fresh_LF'] for x in sources)
retained = sum(x['retained_LF'] for x in sources)
assert len(sources) == 18 and fresh == 1486 and retained == 2293
write_json('identities-and-reading.json', {
    'status': 'independent pre-candidate old-source preparation',
    'fresh_distinct_LF': fresh, 'retained_disjoint_personal_LF': retained,
    'total_distinct_LF': fresh + retained, 'old_mathematical_texts': len(sources),
    'sources': sources, 'binding_objects': bindings,
    'new_ancestor_votes': 0, 'candidate_access_before_freeze': False,
    'candidate_formulas_received': False, 'candidate_proof_contributions': 0,
})
write_json('execution.json', {
    'self_written_uv_metadata_runs': 1, 'successes': 1, 'failures': 0,
    'mathematical_programs': 0, 'received_helpers': 0, 'new_GET': 0, 'new_primary': 0,
    'new_review_votes': 0, 'repository_remote_or_old_packet_mutations': 0,
    'read_issue_and_recovery': [
        'One cat used nonexistent old independent-source-preparation.md; rg located actual source-preparation.md, subsequently fully read.',
        'Initial combined NS main/review orchestration return was truncated; main LF180-266 separately fully redisplayed; no missing main ranges remain.',
    ],
    'navigation': 'rg/wc/head locate and inspect old source metadata only; matches are not full-body reading.',
    'late_remote_notice': 'c1ecca5bb95e9095b6492eb96020f989ca8e3f83 metadata only; no new body read/adopted before this freeze.',
    'candidate': 'No new manuscript/formula/request/ledger received or opened; no proof supplied.',
})
for path, data in protected.items():
    assert Path(path).read_bytes() == data, path

objects = sorted(p for p in HERE.rglob('*') if p.is_file())
write_json('freeze.json', {
    'status': 'independent old-source preparation frozen before candidate access; zero new votes',
    'bound_count': len(objects), 'packet_count': len(objects) + 1,
    'objects': [{'path': str(p.relative_to(HERE)), **ident(p)} for p in objects],
})
for name in ['source-preparation.md', 'freeze.json']:
    print(json.dumps({'path': str(HERE / name), **ident(HERE / name)}))
print(json.dumps({'packet_count': len(objects) + 1, 'bound_count': len(objects),
                  'sources': len(sources), 'fresh_LF': fresh, 'retained_LF': retained,
                  'verified_protected_original_paths': len(protected)}))
