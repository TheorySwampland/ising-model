"""Root's direct ACW review intake; byte/path/text metadata only."""
from pathlib import Path
import copy
import hashlib
import json
import re
from datetime import datetime, timezone

W = Path('/workspace/scratch/028fc82c1e64')
R = W / 'oct11-source-response-route/acw-review'
A = W / 'oct11-main-frontier-audit/next-original-p-response-frontier'
P = W / 'oct11-source-response-route/acw-review-preparation'
O = W / 'oct11-root-continuation/acw-root-intake'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []

def identity_bytes(b):
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest())

def identity(path):
    return identity_bytes(Path(path).read_bytes())

def read(path):
    return json.loads(Path(path).read_text())

def check(label, matches, detail):
    checks.append(dict(relation=label, matches=bool(matches), detail=detail))
    if not matches:
        raise AssertionError(label)

def same_decl(actual, declared):
    return all(actual[k] == declared[k] for k in KEYS)

def frozen(path, expected_sha, expected_count, expected_files):
    doc = read(path)
    ident = identity(path)
    check('freeze identity', ident['sha256'] == expected_sha,
          dict(path=str(path), identity=ident))
    rows = doc['bound_objects']
    check('binding count', len(rows) == expected_count == doc['bound_count'],
          dict(path=str(path), count=len(rows)))
    check('unique exact paths', len({x['path'] for x in rows}) == len(rows), str(path))
    resident = {str(path)}
    for row in rows:
        f = Path(row['path'])
        actual = identity(f)
        check('direct frozen binding', same_decl(actual, row),
              dict(path=str(f), identity=actual, freeze=str(path)))
        local = f.is_relative_to(path.parent)
        check('declared residency', local == row['kind'].startswith('resident'), str(f))
        if local:
            resident.add(str(f))
    actual_set = {str(f) for f in path.parent.rglob('*') if f.is_file()}
    check('exact resident file set', resident == actual_set and len(resident) == expected_files,
          dict(directory=str(path.parent), count=len(actual_set),
               missing=sorted(resident-actual_set), extra=sorted(actual_set-resident)))
    return doc

started = datetime.now(timezone.utc).isoformat()
review = frozen(R/'review-freeze.json',
    '7b4ec2dd818f3e7f77e6186ec4a674e0f277ea699885b0ca98e6b4090fbf3fc8', 93, 54)
author = frozen(A/'acw-freeze.json',
    'c6f8575cba5ced19ddf761deed5008bb301172e7d39f53c99b4988262a9869e3', 34, 28)
scope = read(R/'source-object-coverage.json')
intake = read(R/'candidate-intake-corrected.json')
initial = read(R/'candidate-intake.json')
old = read(P/'source-scope.json')
old_by_id = {x['canonical_id']: x for x in old['canonical_records']}
direct = scope['direct_bound_objects']
check('scope and intake object counts', len(direct) == len(intake['rows']) == 34, 34)
old_relations = 0
for n, (s, i, a) in enumerate(zip(direct, intake['rows'], author['bound_objects']), 1):
    original = Path(s['original_path'])
    received = Path(s['received_copy'])
    actual = identity(original)
    check('original received scope intake author correspondence',
          s['candidate_index'] == i['index'] == n
          and str(original) == i['original_path'] == a['path']
          and str(received) == i['received_copy']
          and original.read_bytes() == received.read_bytes()
          and same_decl(actual, s['identity']) and same_decl(actual, i['identity'])
          and same_decl(actual, a),
          dict(index=n, original=str(original), received=str(received), identity=actual))
    if 'prior_own_scope_anchor' in s:
        p = old_by_id[s['prior_own_scope_anchor']['canonical_id']]
        check('exact prior preparation identity and preserved scope',
              str(original) == p['original_path']
              and original.read_bytes() == Path(p['local_copy']).read_bytes()
              and same_decl(actual, p['identity'])
              and s['prior_prep_retained_contract'] == p.get('retained_mathematical_contract')
              and s['prior_prep_excluded_expansion'] == p.get('excluded_claims_and_role_expansions')
              and s['prior_own_scope_anchor']['scope_sha256'] == identity(P/'source-scope.json')['sha256'],
              dict(index=n, canonical_id=p['canonical_id'], prior_copy=p['local_copy']))
        old_relations += 1
check('eighteen precise prior relations', old_relations == 18, old_relations)
check('author freeze exact received copy',
      (A/'acw-freeze.json').read_bytes() == (R/'author-freeze.json').read_bytes(),
      identity(R/'author-freeze.json'))
anchors = read(R/'final-verification.json')['verification_scope']['anchor_identities']
check('five own preparation anchors', len(anchors) == 5, 5)
for anchor in anchors:
    check('direct selected preparation anchor', same_decl(identity(anchor['path']), anchor), anchor)
check('pure locator original copy',
      (A/'old-source-preparation-locators.json').read_bytes()
      == (P/'old-source-preparation-locators.json').read_bytes(), '203-LF pure locator')
check('preserved initial count correction',
      identity(R/'candidate-intake.json')['sha256'] == intake['count_correction']['initial_record_sha256']
      and initial['external_bound_count'] == 0 and intake['external_bound_count'] == 7
      and initial['rows'] == intake['rows'], 'initial 34 rows unchanged; only aggregate external count corrected')
clarification = read(R/'scope-label-clarification.json')
inverse = copy.deepcopy(scope)
inverse.pop('previous_scope_field_policy')
renaming = {v:k for k,v in clarification['renaming'].items()}
inverse['direct_bound_objects'] = [
    {renaming.get(k,k):v for k,v in row.items()} for row in inverse['direct_bound_objects']]
inverse_bytes = (json.dumps(inverse, ensure_ascii=False, indent=2)+'\n').encode()
build_rows = read(R/'coverage-build-verification.json')['generated_objects']
old_scope_row = next(x for x in build_rows if x['path'] == str(R/'source-object-coverage.json'))
check('scope exact inverse-label history',
      same_decl(identity_bytes(inverse_bytes), old_scope_row['identity'])
      and identity_bytes(inverse_bytes)['sha256'] == clarification['initial_scope_sha256']
      and identity(R/'source-object-coverage.json')['sha256'] == clarification['final_scope_sha256'],
      dict(initial=identity_bytes(inverse_bytes), current=identity(R/'source-object-coverage.json')))
coverage = read(R/'formula-and-request-coverage.json')
main_lines = (A/'actual-attachment-cost-and-whole-pool-variance.md').read_text().splitlines()
request_lines = (A/'complete-independent-review-request.md').read_text().splitlines()
actual_tags = [(n, t) for n, line in enumerate(main_lines, 1)
               for t in re.findall(r'\\tag\{(ACW\d+)\}', line)]
declared_tags = [(x['tag_LF'], x['tag']) for x in coverage['all_tagged_formulas']]
check('all literal formula tags', actual_tags == declared_tags and len(actual_tags) == 27,
      dict(count=len(actual_tags), tags=actual_tags))
line_cursor = 1
for group in coverage['all_main_prose']:
    lo, hi = group['range']
    check('contiguous complete prose ranges', lo == line_cursor and lo <= hi <= len(main_lines), [lo, hi])
    line_cursor = hi + 1
check('all main text indexed', line_cursor == 311 and len(coverage['all_main_prose']) == 20,
      dict(main_LF=len(main_lines), prose_groups=20))
check('request count', len(coverage['complete_request_groups']) == 10, 10)
for group in coverage['complete_request_groups']:
    check('literal full original request',
          request_lines[group['request_LF']-1] == group['complete_original_request'],
          dict(group=group['group'], request_LF=group['request_LF']))
out = dict(kind='Root actual ACW complete review direct metadata intake', actor='/root',
    started_utc=started, completed_utc=datetime.now(timezone.utc).isoformat(),
    review_binding_count=93, author_binding_count=34, review_files=54, author_files=28,
    original_copy_pairs=34, prior_preparation_relations=18, selected_preparation_anchors=5,
    text_tags=27, prose_groups=20, main_LF=310, complete_requests=10,
    checks=checks, differences=[],
    earlier_root_candidate_and_preparation_records=[
        dict(path=str(O/f), identity=identity(O/f))
        for f in ['candidate-verification.json', 'preparation-verification.json']],
    scope='Current direct packets/copies, five selected old anchors, preserved scope/count history and literal text indexes. No repeated traversal of full old preparation or WPV binding sets; no new network GET. The reviewer provenance report is read separately and is not re-executed here.',
    mathematical_programs=0, received_helper_execution_import_source=0,
    source_or_frozen_writes=0, new_review_votes=0, original_problem='OPEN')
target = O/'review-verification.json'
with target.open('x') as f:
    f.write(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(path=str(target), identity=identity(target), completed_utc=out['completed_utc'],
    review_bindings=93, author_bindings=34, review_files=54, author_files=28,
    copy_pairs=34, prior_relations=18, preparation_anchors=5,
    text_tags=27, prose_groups=20, requests=10, differences=[]), ensure_ascii=False))
