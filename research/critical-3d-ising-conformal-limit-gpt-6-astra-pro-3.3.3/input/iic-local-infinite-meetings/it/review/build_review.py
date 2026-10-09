"""Self-written reviewer metadata only. No mathematical program or received helper."""
from pathlib import Path
import hashlib
import json
import re
import shutil

ROOT = Path('/workspace/scratch/028fc82c1e64')
DEST = Path(__file__).resolve().parent
AUTHOR = ROOT / 'iic-infinite-component-followup'
PREP = ROOT / 'iic-topology-interface-review/source-preparation'
MAIN = 'unique-infinite-iic-component-and-almost-sure-intersections.md'
REVIEW = 'review-unique-infinite-iic-component-and-almost-sure-intersections.md'

def identity(path):
    b = path.read_bytes()
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def write_json(name, obj):
    p = DEST / name
    assert not p.exists(), p
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def verify_packet(base, expected_freeze, expected_count):
    assert identity(base / 'freeze.json')['sha256'] == expected_freeze
    manifest = json.loads((base / 'freeze.json').read_text())
    expected = {'freeze.json'}
    for row in manifest['objects']:
        p = base / row['path']
        got = identity(p)
        for k in ['bytes', 'LF', 'CR', 'sha256', 'git_blob']:
            if k in row:
                assert got[k] == row[k], (p, k, got[k], row[k])
        expected.add(row['path'])
    actual = {str(p.relative_to(base)) for p in base.rglob('*') if p.is_file()}
    assert actual == expected, (base, actual ^ expected)
    assert len(actual) == expected_count
    return [{'path': name, **identity(base / name)} for name in sorted(actual)]

author_before = verify_packet(AUTHOR, '86446d46935dd44dc7c881eedd529226f02c677de79ce5ca7329120a5a4b2db1', 25)
prep_before = verify_packet(PREP, '37cbf88239edab00d25e0b51b7f07ed61e46f3466d0001dbd338d44f5c97a871', 13)
assert identity(AUTHOR / MAIN)['sha256'] == '2ef9950378cc8f711ad90d51785c8dad58f18ff49f96d0bc12b02ddffa376e6b'
for base, folder, rows in [(AUTHOR, 'author-frozen', author_before), (PREP, 'independent-preparation', prep_before)]:
    for row in rows:
        src, out = base / row['path'], DEST / folder / row['path']
        assert not out.exists()
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, out)
        assert src.read_bytes() == out.read_bytes()

reading = {
    'CK': ([[1, 215]], []), 'CK-review': ([[1, 97]], []),
    'DV': ([[1, 155]], []), 'DV-review': ([[1, 91]], []),
    'EH': ([[1, 150]], []), 'EH-review': ([[1, 95]], []),
    'BI': ([[1, 34], [170, 224]], [[35, 169]]), 'BI-review': ([], [[1, 102]]),
    'MI': ([[1, 80], [113, 171]], [[81, 112]]), 'MI-review': ([], [[1, 130]]),
    'BP': ([[290, 388]], []), 'BP-review': ([[450, 482]], [])}
author_sources = json.loads((AUTHOR / 'source-identities-and-scope.json').read_text())['sources']
source_rows = []
for row in author_sources:
    key = row['key']
    src, archive = Path(row['source']), AUTHOR / row['packet_copy']
    got = identity(src)
    assert got == row['identity'], key
    assert src.read_bytes() == archive.read_bytes(), key
    fresh, retained = reading[key]
    entry = {'key': key, 'original_path': str(src),
             'review_packet_copy': 'author-frozen/' + row['packet_copy'],
             'identity': got, 'fresh_ranges': fresh, 'retained_ranges': retained}
    if row.get('origin_freeze'):
        of = Path(row['origin_freeze'])
        assert identity(of) == row['origin_freeze_identity']
        contents = json.loads(of.read_text())
        rel = str(src.relative_to(of.parent))
        matches = [x for x in contents['objects'] if x['path'] == rel]
        assert len(matches) == 1, (key, rel)
        for k in ['bytes', 'LF', 'CR', 'sha256', 'git_blob']:
            if k in matches[0]:
                assert got[k] == matches[0][k], (key, k)
        entry['origin_freeze'] = {'path': str(of), **identity(of)}
        entry['origin_member_rebound'] = True
    else:
        entry['origin_member_rebound'] = False
        entry['scope_note'] = 'Exact local original string; no new immutable remote fetch asserted.'
    source_rows.append(entry)
assert {x['key'] for x in source_rows} == set(reading)
fresh = sum(b-a+1 for x in source_rows for a,b in x['fresh_ranges'])
retained = sum(b-a+1 for x in source_rows for a,b in x['retained_ranges'])
assert (fresh, retained) == (1163, 399)
write_json('source-identities-and-reading.json', {
    'reader': 'transport_review', 'candidate_complete_LF': 160,
    'old_source_fresh_unique_LF': fresh, 'old_source_retained_disjoint_LF': retained,
    'old_source_coverage_LF': fresh + retained, 'sources': source_rows,
    'roles': {'candidate_author': 'foundation_audit', 'root_new_proof_contribution': False,
              'reviewer_new_proof_or_repair_contribution': False,
              'reviewer_ancestor_authorship': ['AR', 'GM', 'BI', 'MI', 'LM', 'OQ', 'FF'],
              'reviewer_old_review_example': 'SC', 'new_ancestor_reviews': 0,
              'new_complete_review': 'IT-v1'},
    'reading_notes': ['BI170-224 reread without double-counting.',
                      'MI review retained from previous complete reading.',
                      'BP and its review only selected stated ranges.',
                      'A broad rg output was truncated; no full reading attributed to it.']})

cache_specs = [
    ('preparation', ROOT / 'iic-topology-primary-cache/panis-v2-open.json', [[258,315],[332,389]], [248,412], 311),
    ('review-middle', ROOT / 'external-primary-cache/iic-topology-review/section5-middle.json', [[763,937]], [747,937], 820),
    ('review-end', ROOT / 'external-primary-cache/iic-topology-review/section5-end.json', [[879,969]], [879,1076], 950)]

def strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for value in obj.values():
            yield from strings(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from strings(value)

primary_rows = []
all_adopted = {}
for label, path, ranges, returned, lineno in cache_specs:
    body = json.loads(path.read_text())
    indexed = {}
    for s in strings(body):
        for line in s.splitlines():
            m = re.match(r'^L(\d+):\s?(.*)$', line)
            if m:
                number = int(m.group(1))
                indexed.setdefault(number, line)
    selected = {}
    for lo, hi in ranges:
        for n in range(lo, hi+1):
            assert n in indexed, (label, n)
            selected[n] = indexed[n]
            all_adopted.setdefault(n, indexed[n])
    selected_bytes = ('\n'.join(selected[n] for n in sorted(selected)) + '\n').encode()
    primary_rows.append({'phase': label, 'url': 'https://arxiv.org/html/2406.15243v2',
                         'open_lineno': lineno, 'response_length': 'long',
                         'returned_renderer_range': returned, 'adopted_ranges': ranges,
                         'selected_renderer_lines': len(selected),
                         'selected_text_sha256': hashlib.sha256(selected_bytes).hexdigest(),
                         'external_cache': {'path': str(path), **identity(path)}})
assert len(all_adopted) == 323
write_json('primary-reading.json', {
    'source': 'Romain Panis, arXiv:2406.15243v2', 'version_date': '2025-11-27',
    'scope': 'Exact product definitions, Theorem2.5(2.8), Theorem3.1, Prop3.3 boundary, whole Section5.',
    'independent_web_open_calls': 3, 'preparation_calls': 1, 'new_review_calls': 2,
    'distinct_adopted_renderer_lines': 323, 'preparation_lines': 116, 'new_section5_lines': 207,
    'whole_paper_read': False, 'deep_cited_prerequisites_newly_read_or_reproved': False,
    'images_or_pdf_pages_inspected': 0, 'full_external_text_in_packet': False,
    'receipts': primary_rows,
    'nonblocking_primary_notation_observation':
        'In5.23 the finite reciprocal-connection bound can be taken over the larger fixed source-containing box before N tends to infinity. No quantitative bound or paper-wide correction is asserted.'})

assert author_before == verify_packet(AUTHOR, '86446d46935dd44dc7c881eedd529226f02c677de79ce5ca7329120a5a4b2db1', 25)
assert prep_before == verify_packet(PREP, '37cbf88239edab00d25e0b51b7f07ed61e46f3466d0001dbd338d44f5c97a871', 13)
write_json('verification.json', {
    'verdict': 'PASS', 'mandatory_corrections': 0, 'all_IT1_to_IT16_and_prose_reviewed': True,
    'all_ten_requests_reviewed': True, 'author_objects_unchanged': 25,
    'independent_preparation_objects_unchanged': 13,
    'all_twelve_source_original_strings_compared': True,
    'mathematical_programs': 0, 'received_helpers_executed': 0,
    'self_written_uv_metadata_invocations': 1, 'metadata_invocations_failed': 0,
    'execution_scope': 'Byte identities, copies, JSON manifests, source ranges and external-receipt hashes only.',
    'navigation_failures': ['Nonexistent contribution-and-execution.md read; actual ledger later fully read.'],
    'no_repository_or_remote_writes': True, 'new_review_votes': 1, 'new_ancestor_votes': 0,
    'primary_full_receipts_outside_packet': True,
    'source_manuscript': {'path': MAIN, **identity(AUTHOR / MAIN)},
    'review': {'path': REVIEW, **identity(DEST / REVIEW)}})
objects = [{'path': str(p.relative_to(DEST)), **identity(p)} for p in sorted(DEST.rglob('*')) if p.is_file()]
assert len(objects) == 43, len(objects)
write_json('freeze.json', {'schema': 'IT-v1-independent-complete-review',
                          'reviewer': 'transport_review', 'verdict': 'PASS', 'mandatory_corrections': 0,
                          'new_review_votes': 1, 'new_ancestor_votes': 0,
                          'mathematical_programs': 0, 'received_helpers_executed': 0,
                          'bound_file_count': len(objects), 'total_file_count': len(objects)+1,
                          'objects': objects})
print(json.dumps({'review': identity(DEST / REVIEW), 'freeze': identity(DEST / 'freeze.json'),
                  'files': len(objects)+1, 'verdict': 'PASS', 'mandatory_corrections': 0}, indent=2))
