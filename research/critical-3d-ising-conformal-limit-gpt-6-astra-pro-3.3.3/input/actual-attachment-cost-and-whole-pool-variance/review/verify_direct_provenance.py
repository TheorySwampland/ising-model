from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

base = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review')
author = base / 'received-author'
intake = json.loads((base / 'candidate-intake-corrected.json').read_text())
by_original = {row['original_path']: row for row in intake['rows']}

def identity(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def read_json(relative):
    return json.loads((author / relative).read_text())

checks = []
def check(label, passed, detail):
    checks.append({'relation': label, 'matches': bool(passed), 'detail': detail})

first_four = read_json('provenance/four-source-byte-identities.json')
navigation = read_json('provenance/fixed-tree-and-source-acquisition.json')
nav_sources = {item['request']['path']: item for item in navigation['sources']}
for entry in first_four:
    source = nav_sources[entry['path']]
    row = by_original[entry['local']]
    measured = identity(Path(row['received_copy']).read_bytes())
    check('fixed-four saved body and selected tree leaf',
          all(measured[k] == entry[k] for k in ['bytes','LF','sha256','git_blob'])
          and source['returned_sha'] == measured['git_blob'] == source['fixed_work_leaf']['sha']
          and source['fixed_work_leaf']['size'] == measured['bytes']
          and source['server_body_LF'] == measured['LF'],
          {'original_path': row['original_path'], 'fixed_ref': source['request']['ref'],
           'returned_blob': source['returned_sha'], 'current_identity': measured})

extra = read_json('provenance/additional-source-byte-identities.json')['objects']
extra_acquisition = {item['id']: item for item in read_json('provenance/additional-source-acquisition.json')['records']}
for entry in extra:
    row = by_original[entry['path']]
    measured = identity(Path(row['received_copy']).read_bytes())
    request = extra_acquisition[entry['id']]
    check('six additional saved source bodies and returned identities',
          measured['bytes'] == entry['bytes'] and measured['LF'] == entry['lf'] and measured['CR'] == entry['cr']
          and measured['sha256'] == entry['sha256'] and measured['git_blob'] == entry['git_blob']
          and measured['git_blob'] == request['returned_sha'] == entry['returned_sha']
          and request['saved_path'] == row['original_path'],
          {'original_path': row['original_path'], 'fixed_ref': request['request']['ref'], 'current_identity': measured})

commit_result = read_json('provenance/fixed-commit-tool-result.json')['result']['value']['structuredContent']
commit = json.loads(commit_result['content'])
check('saved commit response and selected navigation chain',
      commit_result['content'] == commit_result['structuredContent']['content']
      and commit['sha'] == navigation['fixed_commit']
      and commit['tree']['sha'] == navigation['true_commit_tree'] == navigation['navigation'][0]['returned_sha']
      and navigation['navigation'][0]['exact_selected_entries'][1]['sha'] == navigation['navigation'][1]['returned_sha']
      and navigation['navigation'][1]['exact_selected_entries'][0]['sha'] == navigation['navigation'][2]['returned_sha']
      and navigation['navigation'][2]['exact_selected_entries'][0]['sha'] == navigation['navigation'][3]['returned_sha'],
      {'scope': 'Consistency of handed saved records, not my fresh GET or reconstruction of undisplayed full trees.',
       'fixed_commit': commit['sha'], 'tree': commit['tree']['sha'], 'navigation_records': len(navigation['navigation'])})

agents = read_json('provenance/fixed-root-agents-tool-result.json')['result']['value']['structuredContent']
agents_data = (author / 'source/root-agents.md').read_bytes()
check('saved root instruction response decodes to exact bound source',
      agents['content'].encode() == agents_data and agents['sha'] == identity(agents_data)['git_blob'],
      {'current_identity': identity(agents_data), 'new_AGENTS2_or_Forum_body_read': False})

grc = read_json('provenance/grc-canonical-reviewed-body-identity.json')
canonical = (author / 'source/susceptibility-growth-and-completed-clock-powers.md').read_bytes()
lines = canonical.splitlines(keepends=True)
prefix = b''.join(lines[:2])
raw = b''.join(lines[2:])
raw_id = identity(raw)
review = (author / 'source/review-susceptibility-growth-and-completed-clock-powers.md').read_text()
check('GRC exact publication prefix and complete review body binding',
      len(prefix) == grc['prefix_bytes'] == 335 and prefix.count(b'\n') == grc['prefix_LF'] == 2
      and raw_id['bytes'] == grc['raw_bytes'] and raw_id['LF'] == grc['raw_LF']
      and raw_id['sha256'] == grc['raw_sha256'] and raw_id['git_blob'] == grc['raw_git_blob']
      and raw_id['sha256'] in review and raw_id['git_blob'] in review,
      {'prefix_bytes': len(prefix), 'prefix_LF': prefix.count(b'\n'), 'raw_identity': raw_id,
       'original_and_canonical_unchanged': True})

for entry in read_json('provenance/reused-source-identities.json')['objects']:
    row = by_original[entry['path']]
    measured = identity(Path(row['received_copy']).read_bytes())
    check('selected old leaf identity, without traversing old binding collection',
          all(measured[k] == entry[k] for k in measured) and measured['sha256'] == entry['expected_sha256'],
          {'original_path': row['original_path'], 'current_identity': measured,
           'prior_own_scope': row['old_preparation_relation']})

locators = read_json('old-source-preparation-locators.json')
for item in locators['mathematical_objects'] + locators['instruction_and_identity_objects']:
    row = by_original[item['absolute_path']]
    measured = row['identity']
    check('pure old locator exact current candidate member',
          all(measured[k] == item[k] for k in ['bytes','LF','sha256','git_blob']),
          {'original_path': item['absolute_path'], 'canonical_id': row['old_preparation_relation']['canonical_id']})

main = (author / 'actual-attachment-cost-and-whole-pool-variance.md').read_text()
request = (author / 'complete-independent-review-request.md').read_text()
tags = re.findall(r'\\tag\{(ACW\d+)\}', main)
items = re.findall(r'^(\d+)\. ', request, flags=re.M)
check('textual tag and request enumeration only', tags == [f'ACW{i}' for i in range(1,28)] and items == [str(i) for i in range(1,11)],
      {'tags': tags, 'request_items': items, 'mathematical_formulas_evaluated': False})

pairs = [(1,3),(2,4),(5,6),(7,8),(9,10),(11,12),(13,14)]
math_objects = locators['mathematical_objects']
for mi, ri in pairs:
    source = math_objects[mi-1]
    rev = math_objects[ri-1]
    review_text = Path(by_original[rev['absolute_path']]['received_copy']).read_text()
    expected_sha = raw_id['sha256'] if mi == 9 else source['sha256']
    expected_blob = raw_id['git_blob'] if mi == 9 else source['git_blob']
    check('main and its read complete review literal identity', expected_sha in review_text and expected_blob in review_text,
          {'main': source['absolute_path'], 'review': rev['absolute_path'], 'reviewed_main_sha256': expected_sha,
           'reviewed_main_blob': expected_blob, 'new_review_vote_for_source': 0})

record = {'kind': 'ACW independent direct provenance consistency verification',
          'actor': '/root/source_response_route', 'created_utc': datetime.now(timezone.utc).isoformat(),
          'own_current_UV_metadata_ordinal': 4, 'checks': checks,
          'check_count': len(checks), 'differences': [item for item in checks if not item['matches']],
          'scope': 'Only current 34 candidate members, their own recorded source relations and my immutable old preparation; no fresh network call, full old tree reconstruction or ancestor checker rerun.',
          'mathematical_programs': 0, 'received_helper_execution_import_source': 0,
          'remote_writes': 0, 'old_object_writes': 0}
(base / 'direct-provenance-verification.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'created_utc': record['created_utc'], 'checks': record['check_count'], 'differences': record['differences']}, ensure_ascii=False))
