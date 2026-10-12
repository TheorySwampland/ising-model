from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/pcr-review-author-response')
REVIEW = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-geometric-response-route')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def expected(entry):
    d = entry.get('identity', entry)
    return {k: d[k] for k in FIELDS}

def read(path):
    return json.loads(Path(path).read_text())

def bound(d):
    for key in ('bound_objects', 'bound_files'):
        if key in d:
            return d[key]
    raise ValueError('No direct binding field')

def check_entry(entry):
    got = identity(entry['path'])
    assert got == expected(entry), entry['path']
    return {'path': entry['path'], 'identity': got, 'matched': True}

review_freeze = REVIEW/'review-freeze.json'
assert identity(review_freeze)['sha256'] == 'c4c6452b1ce5f565124fcebef498855b29536934c94db4097b99a6554bdf69b8'
assert identity(REVIEW/'complete-independent-review.md')['sha256'] == '798677171492261b4ee10d6f7e76bc8fe27b1581db25501db8a35541934a6d17'
mf = read(review_freeze)
author_freeze = AUTHOR/'candidate-freeze.json'
af = read(author_freeze)
checkpoint = Path(af['source_checkpoint']['path'])
manifests = []
for label, path in [('review', review_freeze), ('original_candidate', author_freeze),
                    ('author_source_checkpoint', checkpoint), ('independent_preparation', PREP/'preparation-freeze.json')]:
    d = read(path)
    entries = [check_entry(e) for e in bound(d)]
    names = d.get('resident_relative_paths_including_freeze', d.get('resident_files_including_freeze'))
    if names is None:
        names = sorted(str(Path(e['path']).relative_to(path.parent)) for e in bound(d)
                       if Path(e['path']).is_relative_to(path.parent)) + [path.name]
    actual = sorted(str(p.relative_to(path.parent)) for p in path.parent.rglob('*') if p.is_file())
    assert actual == sorted(names), label
    manifests.append({'label': label, 'path': str(path), 'identity': identity(path),
                      'binding_count': len(entries), 'files_including_freeze': actual,
                      'direct_bindings': entries})
assert [x['binding_count'] for x in manifests] == [81, 41, 28, 71]
assert [len(x['files_including_freeze']) for x in manifests] == [36, 20, 6, 20]

coverage = read(REVIEW/'source-and-object-coverage.json')
copies = []
for e in coverage['candidate_objects']:
    a = identity(e['original_path'])
    b = identity(e['received_copy'])
    assert a == b == expected(e)
    copies.append({'original_path': e['original_path'], 'copy': e['received_copy'],
                   'identity': a, 'matched': True})
assert len(copies) == 20
source_records = read(PREP/'source-reading-coverage.json')['records']
joins = []
for e in coverage['old_sources']:
    original = source_records[e['own_preparation_record']-1]
    assert original['path'] == e['path']
    assert expected(original) == expected(e) == identity(e['path'])
    joins.append({'label': e['label'], 'path': e['path'], 'identity': identity(e['path']),
                  'preparation_record': e['own_preparation_record'], 'matched': True,
                  'reading_of_other_actor_inherited': False})
assert len(joins) == 19
authorities = [check_entry(e) for e in coverage['old_authorities']]
assert len(authorities) == 3

formula_coverage = read(REVIEW/'formula-prose-request-coverage.json')
main = AUTHOR/'original-unit-pool-collisions-and-two-surviving-responses.md'
main_lines = main.read_text().splitlines()
formula_checks = []
for e in formula_coverage['formulas']:
    text = '\n'.join(main_lines[e['start_LF']-1:e['end_LF']])
    assert text == e['actual_display'], e['tag']
    formula_checks.append({'tag': e['tag'], 'start_LF': e['start_LF'], 'end_LF': e['end_LF'], 'literal_match': True})
assert len(formula_checks) == 27
blocks = formula_coverage['continuous_prose_blocks']
assert blocks[0]['start_LF'] == 1 and blocks[-1]['end_LF'] == len(main_lines) == 310
assert all(a['end_LF']+1 == b['start_LF'] for a,b in zip(blocks,blocks[1:]))
requests = re.findall(r'^\d+\.\s+(.*)$', (AUTHOR/'complete-independent-review-request.md').read_text(), flags=re.M)
assert len(requests) == len(formula_coverage['complete_requests']) == 10
request_checks = []
for i,(literal,e) in enumerate(zip(requests,formula_coverage['complete_requests']),1):
    assert literal == e['full_request'], i
    request_checks.append({'group': i, 'literal_match': True})

result = {'actor': '/root/source_response_route', 'verified_utc': datetime.now(timezone.utc).isoformat(),
          'phase': 'author reception of the one complete independent PCR review; no new vote',
          'manifests': manifests, 'exact_candidate_copies': copies, 'old_source_preparation_joins': joins,
          'direct_old_authorities': authorities, 'literal_formula_checks': formula_checks,
          'complete_contiguous_main_blocks': blocks, 'complete_request_checks': request_checks,
          'review_status_as_received': {k: mf[k] for k in ['verdict','required_changes','optional_changes','blockers','candidate_repairs','independent_whole_PCR_votes']},
          'counts': {'direct_bindings': 221, 'candidate_copies': 20, 'old_source_joins': 19, 'old_authorities': 3,
                     'formulas': 27, 'main_blocks': 10, 'requests': 10},
          'differences': 0, 'author_acceptance_preclaimed': False,
          'mathematical_programs': 0, 'received_helpers_executed_imported_sourced': 0,
          'whole_deep_ancestor_payloads_replayed': False, 'new_repository_or_primary_GETs': 0,
          'root_or_reviewer_checks_inherited': False, 'original_problem': 'OPEN'}
dest = OUT/'review-intake-verification.json'
assert not dest.exists()
dest.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'path': str(dest), 'identity': identity(dest), 'counts': result['counts'],
                  'four_resident_file_counts': [len(x['files_including_freeze']) for x in manifests],
                  'differences': 0}, indent=2))
