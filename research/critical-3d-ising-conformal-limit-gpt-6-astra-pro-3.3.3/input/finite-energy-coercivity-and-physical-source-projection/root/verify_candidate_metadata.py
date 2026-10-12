"""Root-written FEP candidate/source reception metadata only; no proof computation."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import re

W = Path('/workspace/scratch/028fc82c1e64')
D = W/'oct11-root-continuation/fep-root-intake'
A = W/'oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate'
S = A.parent/'source-completion-after-lqp'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []
cache = {}

def ident(path):
    p = Path(path)
    if p.is_symlink() or not p.resolve().is_relative_to(W):
        raise ValueError('Unsafe metadata source: '+str(p))
    b = p.read_bytes()
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def read(path):
    p = str(Path(path))
    if p not in cache:
        cache[p] = json.loads(Path(p).read_bytes())
    return cache[p]

def projected(row):
    value = row.get('identity', row)
    return {k: value[k] for k in KEYS if k in value}

def check(group, label, actual, expected):
    checks.append(dict(group=group, label=str(label), actual=actual, expected=expected,
                       equal=actual == expected))

def filecheck(group, path, expected):
    actual = ident(path)
    target = projected(expected)
    check(group, path, {k: actual[k] for k in target}, target)

def digest(value):
    b = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
    return hashlib.sha256(b).hexdigest()

def pointer(value, path):
    for token in path.lstrip('/').split('/'):
        token = token.replace('~1', '/').replace('~0', '~')
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value

def member(manifest, path):
    v = read(manifest)
    rows = v.get('bound_files', v.get('bound_objects', v.get('files')))
    if not isinstance(rows, list):
        raise ValueError('Read unrecognized old member schema before using: '+str(manifest))
    matches = [r for r in rows if r.get('path') == str(path)]
    if len(matches) != 1:
        raise ValueError('Nonunique explicit old path: '+str(path))
    return matches[0]

candidate = read(A/'candidate-freeze.json')
closure = read(S/'preparation-freeze.json')
scope = read(A/'source-identity-and-scope.json')
old = read(S/'completed-source-scope.json')
loc = read(S/'old-source-locators.json')
own = read(A.parent/'source-preparation/own-reuse-projection.json')
pre = read(A/'prefreeze-verification.json')
for folder, frozen, pin, count, residents in (
    (A, candidate, '5a265fbc88ceeb5200ae3d7eff412c4a8dc1ea898d0d7f1e73bffd6ab298ff81', 57, 13),
    (S, closure, '78f2df5520ff8dc97d63f10d3e60a34b0721c427b24d408479b27d25a662f2c2', 67, 10),
):
    fname = 'candidate-freeze.json' if folder == A else 'preparation-freeze.json'
    check('freeze_pin', fname, ident(folder/fname)['sha256'], pin)
    check('bound_count', fname, [frozen['bound_count'], len(frozen['bound_files'])], [count, count])
    actual_files = sorted(str(p.relative_to(folder)) for p in folder.rglob('*') if p.is_file())
    check('resident_set', fname, actual_files, sorted(frozen['resident_files_including_freeze']))
    check('resident_count', fname, len(actual_files), residents)
    for row in frozen['bound_files']:
        filecheck('direct_'+fname, row['path'], row)
for row in (scope['source_closure'], scope['pure_old_locator']):
    filecheck('direct_scope_anchor', row['path'], row)
check('canonical_record_count', 'current/old/locator', [len(scope['records']), len(old['records']), len(loc['objects'])], [30, 48, 30])
check('scope_record_ids', 'current', [r['index'] for r in scope['records']], list(range(1,31)))
locations = {r['path']: r for r in loc['objects']}
for row in scope['records']:
    name = row['label']
    prior = old['records'][row['old_closure_record_index']-1]
    old_member = closure['bound_files'][row['old_closure_direct_member_index']-1]
    locator = locations[row['path']]
    filecheck('current_source_bytes', row['path'], row)
    check('old_source_path_and_identity', name, [prior['path'], projected(prior)], [row['path'], row['identity']])
    check('old_record_digest', name, digest(prior), row['old_closure_record_canonical_sha256'])
    check('old_scope_projection', name, prior['actual_mathematical_or_metadata_scope'], row['exact_old_actual_read_scope'])
    check('old_stage_and_locator', name,
          [prior['stage'], prior.get('fixed_ref'), prior.get('repository_path')],
          [row['old_stage'], row['repository_ref'], row['repository_path']])
    check('old_direct_member', name, [old_member['path'], projected(old_member)], [row['path'], row['identity']])
    check('pure_locator', name,
          [locator['label'], {k: row['identity'][k] for k in projected(locator)}, locator['contains_new_FEP_formula_or_expected_verdict']],
          [name, projected(locator), False])
    check('scope_no_inherited_vote', name, [row['current_independent_source_votes'], row['reading_not_inherited_from_another_actor']], [0, True])
    if row['personal_anchor'] is not None:
        prior_own = next(x for x in own['records'] if x['canonical_path'] == row['path'])
        check('own_source_role_pointer', name,
              [prior_own['anchor'], prior_own.get('anchor_pointer'), prior_own['same_actor_prior_complete_read']],
              [row['personal_anchor'], row['personal_anchor_pointer'], True])
        if prior_own.get('anchor_pointer'):
            anchor = own['anchors'][prior_own['anchor']]
            check('own_full_record_projection', name,
                  pointer(read(anchor['scope_path']), prior_own['anchor_pointer']),
                  prior_own['prior_record_all_fields'])
        source = prior_own['source_direct_member']
        check('own_old_source_member', name, projected(member(source['freeze'], source['member_path'])), row['identity'])
for name, anchor in own['anchors'].items():
    for key in ('scope_identity', 'freeze_identity'):
        filecheck('personal_anchor_identity', anchor[key]['path'], anchor[key])
    check('personal_scope_member', name,
          projected(member(anchor['scope_member']['freeze'], anchor['scope_path'])),
          projected(anchor['scope_identity']))
external = scope['records'] + scope['source_closure_evidence'] + scope['history_objects']
expected_external = {r['path']: projected(r) for r in external}
plan = {r['path']: projected(r) for r in scope['external_binding_plan']}
frozen_external = {r['path']: projected(r) for r in candidate['bound_files'] if r['location']=='external'}
check('external_exact_set', '30+6+9 unique objects', [len(external), len(expected_external)], [45,45])
check('external_plan_projection', 'all45', plan, expected_external)
check('external_frozen_projection', 'all45', frozen_external, expected_external)
main = Path(candidate['main']['path'])
filecheck('main_freeze_identity', main, candidate['main'])
filecheck('main_prefreeze_identity', main, pre['main'])
check('main_pin', main.name, ident(main)['sha256'], 'add5266a5bb951cd8170ee34be85e5504f5098fd18763463101ec9d6e9fb0795')
tags = re.findall(r'\\tag\{(FEP\d+)\}', main.read_text())
check('literal_numbered_text_inventory', 'main', tags, ['FEP'+str(i) for i in range(1,29)])
check('author_prefreeze_tags', '28 literal tags only', pre['numbered_text_tags'], tags)
request = (A/'complete-independent-review-request.md').read_text()
check('literal_request_inventory', 'ten groups', re.findall(r'(?m)^(\d+)\. ', request), [str(i) for i in range(1,11)])
check('received_prefreeze_scope', 'actual record only', [pre['check_count'],len(pre['checks']),pre['differences'],all(x['equal'] for x in pre['checks'])], [165,165,[],True])
check('no_candidate_vote_or_edit', 'author pending', [candidate['complete_nonauthor_review_count'],candidate['proof_author'],candidate['verdict']], [0,'/root/source_response_route','pending independent complete review'])
differences = [r for r in checks if not r['equal']]
result = dict(kind='Root direct FEP candidate and old-source reception metadata; no proof computation',
              actor='/root', unit='Ising 3.3.3', verified_utc=datetime.now(timezone.utc).isoformat(),
              checks_count=len(checks), group_counts=dict(Counter(r['group'] for r in checks)),
              differences=differences, checks=checks, main_identity=ident(main),
              candidate_freeze_identity=ident(A/'candidate-freeze.json'),
              source_closure_identity=ident(S/'preparation-freeze.json'),
              direct_candidate_bindings=57, direct_closure_bindings=67,
              original_candidate_resident_files=13, source_closure_resident_files=10,
              canonical_current_source_records=30, own_personal_records=12,
              source_scope='Full current337-LF proof and all current prose read separately. All30 current nonduplicate scope records, locator requirements, six closure and nine history identities received. Only explicit old anchor/member relations checked; no deeper ancestor replay, other-actor reading or new source vote inferred.',
              mathematical_programs=0, received_helper_execution_import_source=0,
              root_new_proof=False, root_new_independent_votes=0, original_problem='OPEN')
target = D/'candidate-verification.json'
with target.open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(output=str(target), identity=ident(target), checks=len(checks),
                     differences=len(differences), groups=result['group_counts'])))
if differences:
    raise SystemExit(1)
