"""Self-written identity/copy/declared-reading metadata only; no mathematics."""
from pathlib import Path
import hashlib, json
from datetime import datetime, timezone

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/even-overlap-review-preparation')
OLD = BASE.parent / 'bfv-review'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def identity_bytes(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def identity(path):
    return identity_bytes(path.read_bytes())

def exact(record, actual, label):
    for field in FIELDS:
        assert record[field] == actual[field], (label, field, record[field], actual[field])

def write_new(path, data):
    with path.open('xb') as file:
        file.write(data)

freeze_path = OLD / 'review-freeze.json'
freeze_id = identity(freeze_path)
assert freeze_id['sha256'] == '9adba01d39697c21c5a9aab1c3b15d7c4c5af6970e5ec7dab5ae37ba3d51a995'
freeze = json.loads(freeze_path.read_text())
members = {row['path']: row for row in freeze['bound_objects']}
scope_path = OLD / 'final-source-object-coverage.json'
exact(members[str(scope_path)], identity(scope_path), str(scope_path))
old_scope = json.loads(scope_path.read_text())
locators = json.loads((BASE/'received-old-source-locators.json').read_text())
by_key = {}
for pair in locators['sources']:
    by_key[pair['id']] = pair['main']
    by_key[pair['id']+'-review'] = pair['review']
new_records = []
for receipt_name in ('source-intake-stage1.json', 'source-intake-stage2.json'):
    receipt = json.loads((BASE/receipt_name).read_text())
    for row in receipt['records']:
        actual = identity(BASE/row['source_path'])
        exact(row, actual, row['key'])
        locator = by_key[row['key']]
        assert locator['blob'] == actual['git_blob']
        assert locator['path'] == row['request']['path']
        new_records.append({'key': row['key'], 'actual_current_read_LF': [1, actual['LF']],
                            'receipt': receipt_name, 'source_path': row['source_path'],
                            'repository_locator_match': True, **actual})

reused = []
for name in ('CFK', 'CCS', 'IRM'):
    for suffix, old_suffix in (('', 'main'), ('-review', 'review')):
        key = name+suffix
        retained = 'received-author/sources/'+name.lower()+'-'+old_suffix+'.md'
        original = OLD/retained
        actual = identity(original)
        exact(members[str(original)], actual, str(original))
        assert by_key[key]['blob'] == actual['git_blob']
        old_rows = [(i, row) for i, row in enumerate(old_scope['records']) if row['retained_path']==retained]
        assert len(old_rows) == 1
        index, old_row = old_rows[0]
        exact(old_row, actual, key+' old scope')
        target = BASE/'sources'/(key+'.md')
        write_new(target, original.read_bytes())
        assert target.read_bytes() == original.read_bytes()
        reused.append({'key': key, 'source_path': str(target.relative_to(BASE)),
                       'original_path': str(original), 'fixed_locator': by_key[key],
                       'own_BFV_freeze_member': members[str(original)],
                       'own_BFV_scope_record_index_zero_based': index,
                       'own_BFV_scope_record': old_row,
                       'prior_reader': '/root/source_response_route',
                       'other_actor_reading_inherited': False, **actual})

rules = []
for name in ('root-agents.md', 'own-problem.md'):
    original = OLD/'received-author/sources'/name
    actual = identity(original)
    exact(members[str(original)], actual, name)
    target = BASE/'sources'/name
    write_new(target, original.read_bytes())
    assert target.read_bytes() == original.read_bytes()
    rules.append({'source_path': str(target.relative_to(BASE)), 'original_path': str(original),
                  'own_BFV_freeze_member': members[str(original)], **actual})

sui = (BASE/'sources/SUI.md').read_bytes()
parts = sui.splitlines(keepends=True)
assert parts[0].startswith(b'> Publication status') and parts[1] == b'\n'
historical = b''.join(parts[2:])
historical_id = identity_bytes(historical)
assert historical_id['bytes'] == 18859 and historical_id['LF'] == 250
assert historical_id['sha256'] == '81d136da0475ebafe88b26b8bbd295252b6eba0b967bea6612b82e99d000261d'
assert historical_id['git_blob'] == '4799efb01bfae7358963d76dbc23d8c866fe4149'
sui_relation = {'current_path': 'sources/SUI.md', 'current_identity': identity_bytes(sui),
                'removed_exact_initial_LF': [1, 2], 'prefix_utf8': b''.join(parts[:2]).decode(),
                'prefix_identity': identity_bytes(b''.join(parts[:2])),
                'remainder_LF_in_current': [3, 252], 'remainder_identity': historical_id,
                'matches_review_exact_historical_author_identity': True,
                'historical_blob_separately_fetched': False,
                'no_source_or_review_file_modified': True}

evidence = []
for name in ('received-author/boundary-fragments-and-the-original-colored-fk-variance-budget.md',
             'complete-independent-review.md', 'source-reading-and-scope.md',
             'contact-and-execution.md', 'final-readback.md', 'final-source-object-coverage.json'):
    path = OLD/name
    actual = identity(path)
    exact(members[str(path)], actual, name)
    evidence.append({'path': str(path), 'own_BFV_freeze_member': members[str(path)], **actual})
evidence.append({'path': str(freeze_path), 'freeze_itself': True, **freeze_id})

out = {'kind': 'Current source-pair identity and same-reader prior-scope verification',
       'reader': '/root/source_response_route', 'checked_utc': datetime.now(timezone.utc).isoformat(),
       'new_current_full_sources': new_records, 'new_current_full_source_count': len(new_records),
       'same_reader_reused_source_pairs': reused, 'same_reader_reused_count': len(reused),
       'rule_and_problem_copies': rules, 'SUI_current_to_reviewed_historical_relation': sui_relation,
       'same_reader_BFV_evidence_locations': evidence,
       'own_BFV_freeze_identity': freeze_id,
       'BFV_deep_packet_reverification_scope': 'Only the displayed six source records and listed direct members/freeze identity; no rerun of all 194 BFV bindings or deeper checks.',
       'direct_source_pair_locator_comparisons': len(new_records)+len(reused),
       'new_original_copy_pairs': len(reused)+len(rules), 'differences': 0,
       'mathematical_programs': 0, 'received_helpers_execution_import_source': 0,
       'next_candidate_verdict': None, 'new_ancestor_votes': 0, 'original_problem': 'OPEN'}
write_new(BASE/'reuse-and-source-verification.json', (json.dumps(out,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps({'checked_utc': out['checked_utc'], 'current_full_sources': len(new_records),
                  'reused_sources': len(reused), 'new_copies': len(reused)+len(rules),
                  'source_locator_matches': len(new_records)+len(reused),
                  'SUI_historical_exact_match': True, 'differences': 0}))
