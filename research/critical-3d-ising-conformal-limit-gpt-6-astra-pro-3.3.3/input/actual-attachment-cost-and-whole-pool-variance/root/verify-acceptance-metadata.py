"""Root ACW acceptance intake: direct bytes, paths and literal text indexes only."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

W = Path('/workspace/scratch/028fc82c1e64')
A = W / 'oct11-main-frontier-audit/next-original-p-response-frontier'
R = W / 'oct11-source-response-route/acw-review'
P = W / 'oct11-source-response-route/acw-review-preparation'
S = W / 'oct11-main-frontier-audit/acw-review-author-acceptance'
O = W / 'oct11-root-continuation/acw-root-intake'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []

def read(path):
    return json.loads(Path(path).read_text())

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
        final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def same(actual, declared):
    return all(actual[k] == declared[k] for k in KEYS)

def check(label, ok, detail):
    checks.append(dict(relation=label, matches=bool(ok), detail=detail))
    if not ok:
        raise AssertionError(label)

def frozen(path, sha, count, files):
    doc = read(path)
    check('freeze identity', identity(path)['sha256'] == sha,
          dict(path=str(path), identity=identity(path)))
    rows = doc['bound_objects']
    check('declared count and unique paths',
          len(rows) == count == doc['bound_count'] == len({r['path'] for r in rows}), count)
    resident = {str(path)}
    for row in rows:
        p = Path(row['path'])
        actual = identity(p)
        check('direct binding', same(actual, row),
              dict(path=str(p), identity=actual, freeze=str(path)))
        local = p.is_relative_to(path.parent)
        check('residency', local == row['kind'].startswith('resident'), str(p))
        if local:
            resident.add(str(p))
    actual_set = {str(p) for p in path.parent.rglob('*') if p.is_file()}
    check('exact resident set', resident == actual_set and len(resident) == files,
          dict(path=str(path.parent), count=len(actual_set),
               missing=sorted(resident-actual_set), extra=sorted(actual_set-resident)))
    return doc

started = datetime.now(timezone.utc).isoformat()
acceptance = frozen(S/'acceptance-freeze.json',
    '437c93a08334e7ec8bd00c3a71b6733c820bdaae2915a46e307c4a1b5efed30b', 34, 10)
review = frozen(R/'review-freeze.json',
    '7b4ec2dd818f3e7f77e6186ec4a674e0f277ea699885b0ca98e6b4090fbf3fc8', 93, 54)
author = frozen(A/'acw-freeze.json',
    'c6f8575cba5ced19ddf761deed5008bb301172e7d39f53c99b4988262a9869e3', 34, 28)
received = read(S/'received-review-verification.json')
collections = {'review': (review, R/'review-freeze.json', 93, 54),
               'author': (author, A/'acw-freeze.json', 34, 28)}
check('two declared report collections',
      [c['collection'] for c in received['collections']] == ['review', 'author'], 2)
for collection in received['collections']:
    doc, path, count, files = collections[collection['collection']]
    check('report collection header', collection['freeze_path'] == str(path)
          and same(identity(path), collection['freeze_identity'])
          and collection['bindings_checked'] == count
          and collection['resident_files_including_freeze'] == files
          and collection['fileset_differences'] == {'missing': [], 'extra': []}
          and len(collection['records']) == count, collection['collection'])
    for n, (r, declared) in enumerate(zip(collection['records'], doc['bound_objects']), 1):
        check('all report rows versus actual current bindings',
              r['index'] == n and r['kind'] == declared['kind']
              and r['path'] == declared['path']
              and same(identity(r['path']), r['actual_identity'])
              and r['matches_frozen_identity'] is True,
              dict(collection=collection['collection'], index=n, path=r['path']))
scope = read(R/'source-object-coverage.json')['direct_bound_objects']
intake = read(R/'candidate-intake-corrected.json')['rows']
relations = received['current_direct_author_copy_relations']
check('complete current direct relation count', len(relations) == len(scope) == len(intake) == 34, 34)
for n, (r, s, i, a) in enumerate(zip(relations, scope, intake, author['bound_objects']), 1):
    original, copy = Path(r['original_path']), Path(r['received_copy'])
    actual = identity(original)
    check('actual author-review-report correspondence',
          r['candidate_index'] == s['candidate_index'] == i['index'] == n
          and str(original) == s['original_path'] == i['original_path'] == a['path']
          and str(copy) == s['received_copy'] == i['received_copy']
          and original.read_bytes() == copy.read_bytes()
          and same(actual, s['identity']) and same(actual, i['identity']) and same(actual, a)
          and r['bytes_equal'] is True and r['current_scope_and_corrected_intake_match'] is True
          and r['old_preparation_relation_reported_by_reviewer'] == i['old_preparation_relation']
          and r['current_body_read_at_initial_intake_metadata_step'] == i['current_body_read_at_this_metadata_step'],
          dict(index=n, original=str(original), copy=str(copy), identity=actual))
check('exact author freeze copy',
      (A/'acw-freeze.json').read_bytes() == (R/'author-freeze.json').read_bytes(), 1)
uptake = read(S/'author-uptake-and-reading-scope.json')
for key, count in [('current_received_reading', 17), ('exact_own_previous_source_reuse', 18)]:
    check('complete uptake reading records', len(uptake[key]) == count, dict(field=key, count=count))
    for row in uptake[key]:
        check('current uptake object identity', same(identity(row['path']), row['identity']),
              dict(field=key, path=row['path'], identity=identity(row['path'])))
coverage = read(R/'formula-and-request-coverage.json')
check('all 27 author formula responses use exact review contexts',
      len(uptake['formulas']) == 27 and
      [(x['tag'], x['original_tag_LF'], x['complete_context']) for x in uptake['formulas']]
      == [(x['tag'], x['tag_LF'], x['complete_reviewed_context']) for x in coverage['all_tagged_formulas']], 27)
check('all 20 complete prose intervals match review', len(uptake['complete_prose_scopes']) == 20
      and [x['range'] for x in uptake['complete_prose_scopes']]
      == [x['range'] for x in coverage['all_main_prose']], 20)
check('all ten literal request texts match review', len(uptake['complete_request_groups']) == 10
      and [(x['group'], x['complete_request']) for x in uptake['complete_request_groups']]
      == [(x['group'], x['complete_original_request']) for x in coverage['complete_request_groups']], 10)
check('author uptake is neither candidate repair nor independent vote',
      all(x['revision_or_repair'] is None and x['new_independent_vote'] == 0 for x in uptake['formulas'])
      and acceptance['candidate_repairs'] == acceptance['new_independent_review_votes'] == 0, 0)
earlier = O/'review-verification.json'
check('root earlier complete direct intake unchanged',
      identity(earlier)['sha256'] == 'ab66d64a769b08d054ae3b2d9e0ed913edc1998295b3d92f7928bae2b0c2af77',
      dict(path=str(earlier), identity=identity(earlier)))
out = dict(kind='Root actual ACW author acceptance direct intake', actor='/root',
    started_utc=started, completed_utc=datetime.now(timezone.utc).isoformat(),
    acceptance_bindings=34, acceptance_files=10, review_bindings=93, review_files=54,
    author_bindings=34, author_files=28, repeated_report_identity_rows=127,
    actual_current_copy_pairs=34, exact_author_freeze_copy=1,
    actual_uptake_identity_rows=35, formula_responses=27, complete_prose_ranges=20,
    literal_complete_requests=10, checks=checks, differences=[],
    scope='Own actual direct acceptance/review/author packets and report-row correspondence, current reading identities and literal coverage indexes. No execution of received code, new primary GET, transitive old-manifest audit or new proof check. Historical author/reviewer reading and executions remain attributed to their actors.',
    mathematical_programs=0, received_helper_execution_import_source=0,
    source_or_frozen_writes=0, new_review_votes=0, original_problem='OPEN')
target = O/'acceptance-verification.json'
with target.open('x') as f:
    f.write(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(path=str(target), identity=identity(target),
    completed_utc=out['completed_utc'], acceptance_bindings=34, acceptance_files=10,
    review_author_bindings=127, report_rows=127, copies=34,
    uptake_identities=35, formula_responses=27, prose_ranges=20, requests=10,
    differences=[]), ensure_ascii=False))
