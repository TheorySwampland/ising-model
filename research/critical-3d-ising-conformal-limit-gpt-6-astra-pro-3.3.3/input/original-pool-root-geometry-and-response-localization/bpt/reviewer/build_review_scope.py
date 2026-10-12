from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

# Fresh reviewer metadata only. No received code is imported, executed or adapted.
BASE = Path('/workspace/scratch/028fc82c1e64')
AUTHOR = BASE / 'oct11-main-frontier-audit/post-rce-parity-connectivity-response-route'
OUT = BASE / 'oct11-source-response-route/bpt-review'
PREP = BASE / 'oct11-source-response-route/bpt-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'),
                final_LF=raw.endswith(b'\n'), sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest())

def fields(row):
    item = row.get('identity', row)
    return {key: item[key] for key in FIELDS}

def canonical(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(',', ':')).encode('utf-8')).hexdigest()

def write_new(path, value):
    with path.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

checks = []
def check(kind, label, actual, expected):
    row = {'kind': kind, 'label': label, 'equal': actual == expected}
    if actual != expected:
        row.update(actual=actual, expected=expected)
    checks.append(row)

manifest_path = AUTHOR / 'candidate-freeze.json'
manifest = read(manifest_path)
initial = read(OUT / 'initial-candidate-reception.json')
prior = read(OUT / 'prior-source-reading.json')
old_scope = read(PREP / 'source-scope.json')
old_freeze = read(PREP / 'preparation-freeze.json')
locator = read(AUTHOR / 'old-source-locators.json')
register = read(AUTHOR / 'source-reading-register.json')
receipts = read(AUTHOR / 'peer334-intake/connector-body-receipts.json')
intake = read(AUTHOR / 'peer334-intake/intake-identities.json')
old_maps = read(PREP / 'peer-ledger-requested-projection.json')

check('formal-manifest', str(manifest_path), identity(manifest_path)['sha256'],
      '291e2a6740e7a19394c75d52cdd665e42bca3e0ebdcd169c3308a8069ab4db2c')
check('initial-receipt-manifest', 'original handoff identity', identity(manifest_path), initial['manifest']['identity'])
check('initial-receipt-main', 'original handoff identity', identity(Path(initial['main']['path'])), initial['main']['identity'])
check('initial-receipt-count', 'actual initial checks', len(initial['checks']), initial['check_count'])
check('initial-receipt-checks', 'all initial outcomes', all(x['equal'] for x in initial['checks']), True)
check('own-preparation-freeze', 'immutable pre-candidate anchor', identity(PREP / 'preparation-freeze.json'), prior['prior_freeze']['identity'])
check('own-scope-direct-member', 'frozen own record source', identity(PREP / 'source-scope.json'),
      fields(old_freeze['bound_objects'][prior['scope_member_index_zero_based']]))
check('own-scope-identity', 'projected own scope identity', identity(PREP / 'source-scope.json'), prior['scope_identity'])

by_source_path = {r['original_path']: r for r in old_scope['records']}
by_source_id = {r['id']: r for r in old_scope['records']}
loc_by_id = {r['id']: r for r in locator['source_objects']}
check('source-id-set', 'author register and own preparation', sorted(r['id'] for r in register['source_objects']), sorted(by_source_id))
check('source-count', 'exact prior records', len(prior['records']), 20)
prior_wrapper = {k: v for k, v in prior.items() if k != 'records'}
prior_wrapper['records'] = []
for index, projected in enumerate(prior['records']):
    actual = old_scope['records'][index]
    check('own-record-exact-projection', projected['id'], projected['exact_own_record'], actual)
    check('own-record-canonical', projected['id'], projected['canonical_sha256'], canonical(actual))
    check('own-record-index', projected['id'], projected['own_record_index_zero_based'], index)
    prior_wrapper['records'].append({k: v for k, v in projected.items() if k != 'exact_own_record'})
for row in register['source_objects']:
    label = row['id']
    check('register-locator-exact-fields', label, {k: row[k] for k in loc_by_id[label]}, loc_by_id[label])
    check('register-original-identity', label, fields(row), identity(Path(row['absolute_path'])))
    check('register-own-source-identity', label, fields(row), by_source_id[label]['identity'])

for row in manifest['bound_objects']:
    check('author-current-direct-binding', row['path'], identity(Path(row['path'])), fields(row))
resident_paths = sorted(str(p) for p in AUTHOR.rglob('*') if p.is_file())
expected_resident = sorted([r['path'] for r in manifest['bound_objects'] if Path(r['path']).is_relative_to(AUTHOR)] + [str(manifest_path)])
check('author-resident-set', 'all30 current files', resident_paths, expected_resident)
for row in initial['copies']:
    check('author-original-copy-pair', row['original_path'], identity(Path(row['original_path'])), identity(Path(row['copy_path'])))
    check('copy-initial-identity', row['copy_path'], identity(Path(row['copy_path'])), row['identity'])
check('received-copy-set', '30 exact received paths',
      sorted(str(p) for p in (OUT / 'received-author').rglob('*') if p.is_file()),
      sorted(row['copy_path'] for row in initial['copies']))

for anchor in register['identity_anchors']:
    check('author-authority-direct-identity', anchor['id'], identity(Path(anchor['absolute_path'])), fields(anchor))
old_map_by_path = {r['exact_publication_mapping']['path']: r['exact_publication_mapping'] for r in old_maps['mappings']}
for receipt, meta in zip(receipts['rows'], intake['rows'], strict=True):
    check('author-receipt-intake-fields', str(receipt['id']), {k: meta[k] for k in receipt}, receipt)
    check('author-saved-body-identity', str(meta['id']), identity(Path(meta['local_file'])), meta['actual_identity'])
    matching = next(r for r in register['source_objects'] if r['absolute_path'] == meta['local_file'])
    check('author-receipt-source-locator', str(meta['id']),
          [meta['path'], meta['fixed_ref'], meta['url']],
          [matching['locator']['repository_path'], matching['locator']['fixed_ref'], matching['locator']['fixed_URL']])
    if isinstance(meta['published_mapping'], dict):
        check('published-mapping-own-prior', str(meta['id']), meta['published_mapping'], old_map_by_path[meta['path']])
        expected = meta['published_mapping']['expected']
        check('published-mapping-body-fields', str(meta['id']),
              {k: identity(Path(meta['local_file']))[k] for k in expected}, expected)
check('receipt-count', 'complete normalized-body receipts', len(receipts['rows']), 12)
check('selected-mapping-count', 'exact previously read mappings', len(old_map_by_path), 8)

main_path = Path(initial['main']['path'])
main_lines = main_path.read_text(encoding='utf-8').splitlines()
tag_rows = []
for line_number, line in enumerate(main_lines, 1):
    found = re.search(r'\\tag\{BPT(\d+)', line)
    if found:
        tag_rows.append({'number': int(found.group(1)), 'tag_LF': line_number})
check('main-tag-text-inventory', 'labels only', [r['number'] for r in tag_rows], list(range(1, 30)))
coverage = (OUT / 'formula-and-request-coverage.md').read_text(encoding='utf-8')
coverage_tags = [(int(n), int(line)) for n, line in re.findall(r'^\| BPT(\d+) \| (\d+) \|', coverage, re.M)]
check('coverage-tag-locations', 'labels and locations only', coverage_tags, [(r['number'], r['tag_LF']) for r in tag_rows])
intervals = [(int(a), int(b)) for a, b in re.findall(r'^\| (\d+)–(\d+) \|', coverage, re.M)]
covered_lines = [n for a, b in intervals for n in range(a, b + 1)]
check('coverage-main-line-partition', 'no gaps or overlap', covered_lines, list(range(1, 334)))
req_lines = (AUTHOR / 'complete-independent-review-request.md').read_text(encoding='utf-8').splitlines()
reqs = [(int(m.group(1)), i) for i, line in enumerate(req_lines, 1) if (m := re.match(r'^## (\d+)\.', line))]
coverage_reqs = [(int(n), int(a), int(b)) for n, a, b in re.findall(r'^\| (\d+) \| (\d+)–(\d+) \|', coverage, re.M)]
check('request-coverage-ten-groups', 'original headings and covered groups', [(n, a) for n, a, b in coverage_reqs], reqs)
check('main-lines', 'actual EOF', len(main_lines), 333)

full_reads = {
    'analytical-selfcheck.md': [(1, 98, 'b575f8')],
    'bridge-conditioning-and-exponential-tails-of-original-path-roots.md': [(1,115,'09a50a'),(116,230,'2787bc'),(231,333,'469221')],
    'complete-independent-review-request.md': [(1,45,'828ab4'),(1,45,'598daf')],
    'execution-and-contact-ledger.md': [(1,46,'b978bc')],
    'final-readback.md': [(1,33,'061df9')],
    'formation-checkpoint.md': [(1,35,'06831e')],
    'source-reading-and-contributions.md': [(1,60,'503465')],
    'source-reading-register.json': [(1,260,'7faf4f'),(261,524,'707e19')],
    'opening-contact.json': [(1,19,'54bb0b')],
    'old-locator-direct-verification.json': [(1,16,'67df21')],
    'prefreeze-text-correction.json': [(1,48,'9526b0')],
    'preflight-verification.json': [(1,673,'d963f5')],
    'peer334-intake/reading-and-comparison-scope.md': [(1,44,'489935')],
    'peer334-intake/connector-body-receipts.json': [(1,153,'5df313')],
    'peer334-intake/intake-identities.json': [(1,390,'111bf7')],
    'candidate-freeze.json': [(1,423,'93478c')]
}
targeted = {
    'bcr-main': [[20,65,'0e7a0f'],[248,278,'0dcdf0']],
    'rpc-main': [[95,155,'46976b']],
    'bco-main': [[210,280,'93f52c']]
}
objects = []
all_rows = manifest['bound_objects'] + [{'path': str(manifest_path), **identity(manifest_path)}]
for index, row in enumerate(all_rows):
    path = Path(row['path'])
    item = {'index_one_based': index + 1, 'path': str(path), 'identity': identity(path)}
    if str(path) in by_source_path:
        source = by_source_path[str(path)]
        item.update(category='own_exact_old_source_scope_reuse', source_id=source['id'],
                    exact_prior_projection_path=str(OUT / 'prior-source-reading.json'),
                    exact_prior_record_index_zero_based=source['index_one_based'] - 1,
                    current_additional_literal_rereads=targeted.get(source['id'], []),
                    scope_not_enlarged_by_bytes=True)
    elif path.name == 'build-candidate-metadata.py':
        item.update(category='received_helper_inert_identity_only', semantic_body_read=False,
                    execution_import_source_adaptation=0)
    elif path.name == 'old-source-locators.json':
        item.update(category='own_preparation_complete_locator_reuse', semantic_full_read_in_preparation=True,
                    new_candidate_claims_in_locator=False)
    elif not path.is_relative_to(AUTHOR):
        item.update(category='old_authority_exact_identity_and_selected_member_scope',
                    descendant_guard_replay=False, source_of_personal_scope=str(PREP / 'source-scope.json'))
    else:
        rel = str(path.relative_to(AUTHOR))
        reading = full_reads[rel]
        actual_lines = sorted(set(n for a, b, chunk in reading for n in range(a, b + 1)))
        check('current-full-read-EOF-range', rel, actual_lines, list(range(1, item['identity']['LF'] + 1)))
        item.update(category='current_complete_candidate_or_metadata_read',
                    literal_read_intervals_and_tool_chunks=reading,
                    mathematics_in_metadata_inferred=False)
    if path.is_relative_to(AUTHOR):
        item['exact_received_copy'] = str(OUT / 'received-author' / path.relative_to(AUTHOR))
    objects.append(item)
check('complete-object-scope-count', 'direct candidate plus manifest', len(objects), 40)
check('current-full-object-count', 'sixteen complete current objects',
      sum(x['category'] == 'current_complete_candidate_or_metadata_read' for x in objects), 16)

errors = [r for r in checks if not r['equal']]
if errors:
    raise RuntimeError(json.dumps(errors, ensure_ascii=False, indent=2))
now = datetime.now(timezone.utc).isoformat()
source_rows = []
for old in old_scope['records']:
    source_rows.append({
        'id': old['id'], 'original_path': old['original_path'], 'identity': old['identity'],
        'exact_prior_record_index_zero_based': old['index_one_based'] - 1,
        'exact_prior_record_canonical_sha256': canonical(old),
        'prior_category': old['category'], 'complete_personal_body_scope': old['complete_personal_body_scope'],
        'prior_structured_scope': old['current_structured_scope'],
        'roles_and_temporal_boundary': old['roles_and_temporal_boundary'],
        'retained_contract': old['retained_contract'],
        'current_additional_literal_rereads': targeted.get(old['id'], []),
        'new_source_vote': 0, 'other_actor_reading_inherited': False
    })
scope = {
    'actor': '/root/source_response_route', 'created_utc': now,
    'kind': 'Entire BPT-v1 direct object and exact personal source-scope review',
    'author_manifest': {'path': str(manifest_path), 'identity': identity(manifest_path)},
    'prior_preparation_freeze': prior['prior_freeze'], 'prior_scope_identity': prior['scope_identity'],
    'current_complete_body_read_count': 16, 'old_source_scope_count': 20,
    'objects': objects, 'source_records': source_rows,
    'old_navigation_boundaries': {'ENTRY': 'LF1-40 of400 only', 'ledger': '18 requested top-level fields and eight exact mappings; not full104LF semantic reading'},
    'new_main_reread': [[1,145,'89ba75'],[145,333,'d05e31']],
    'source_search_scope': 'BCR targeted rg output954b4c locates reconstruction, cylinder and scope; it is not a second full source reading.',
    'author_and_reviewer_roles': {'sole_new_author': '/root/main_frontier_audit', 'current_review': '/root/source_response_route',
                                  'root': 'coordination/source locator/reception/publication; zero new BPT proof or vote',
                                  'reviewer_repair_or_new_theorem_contribution': 0},
    'deep_guard_replay': False, 'fresh_GETs': 0, 'mathematical_programs': 0,
    'received_helper_execution_import_source_adaptation': 0, 'old_or_peer_or_remote_writes': 0,
    'original_problem': 'OPEN'
}
verification = {
    'actor': '/root/source_response_route', 'checked_utc': now,
    'program': str(OUT / 'build_review_scope.py'), 'program_identity': identity(OUT / 'build_review_scope.py'),
    'program_scope': 'Self-authored bytes/UTF8/JSON/direct relations/canonical projections and textual label/range bookkeeping only.',
    'checks': checks, 'check_count': len(checks), 'differences': errors,
    'object_count': len(objects), 'source_count': len(source_rows),
    'author_direct_bindings': len(manifest['bound_objects']), 'received_copies': len(initial['copies']),
    'formula_tag_inventory_only': tag_rows, 'consecutive_main_intervals': intervals,
    'original_request_heading_lines': reqs,
    'old_authority_scope': 'Direct identity plus the already frozen personal selected-member evidence; no deep guard replay.',
    'mathematical_programs': 0, 'received_helper_execution_import_source_adaptation': 0,
    'candidate_modifications': 0
}
write_new(OUT / 'prior-projection-current-readback.json', prior_wrapper)
write_new(OUT / 'source-and-object-scope.json', scope)
write_new(OUT / 'direct-verification.json', verification)
print(json.dumps({'checked_utc': now, 'checks': len(checks), 'differences': len(errors),
                  'objects': len(objects), 'sources': len(source_rows), 'full_current_objects': 16}, ensure_ascii=False))
