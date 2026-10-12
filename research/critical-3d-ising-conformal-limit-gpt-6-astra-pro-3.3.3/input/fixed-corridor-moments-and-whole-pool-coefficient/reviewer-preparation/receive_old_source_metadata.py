"""Fresh CMU source-intake metadata; no received helper or mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path(__file__).resolve().parent

def ident(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def equal(actual, stated):
    return all(actual[k] == stated[k] for k in actual if k in stated)

locator = json.loads((HERE / 'old-source-locators.json').read_text())
authorities = {}
authority_records = []
checks = []
for obj in locator['old_authority_objects']:
    path = Path(obj['absolute_path'])
    body = json.loads(path.read_text())
    member_key = 'bound_objects' if 'bound_objects' in body else 'bound_files'
    members = {}
    for index, item in enumerate(body[member_key], 1):
        p = Path(item['path'])
        p = p if p.is_absolute() else path.parent / p
        members[str(p)] = (index, item)
    authorities[str(path)] = members
    actual = ident(path)
    checks.append({'kind': 'explicit old authority identity', 'id': obj['id'], 'equal': actual == obj['identity']})
    authority_records.append({'id': obj['id'], 'path': str(path), 'identity': actual,
                              'member_key': member_key, 'declared_members': len(members),
                              'scope': 'Authority bytes and exact required direct members only; no full deep descendant verification or reading inheritance.'})

new_source_ids = {'bco-main', 'bco-review', 'qsr-main', 'qsr-review'}
(HERE / 'new-sources').mkdir(exist_ok=True)
records = []
for obj in locator['source_objects']:
    path = Path(obj['absolute_path'])
    actual = ident(path)
    checks.append({'kind': 'source identity at handed path', 'id': obj['id'], 'equal': equal(actual, obj)})
    mi, member = authorities[obj['old_identity_authority']][str(path)]
    checks.append({'kind': 'exact handed-authority direct member', 'id': obj['id'], 'equal': equal(actual, member)})
    copy = None
    if obj['id'] in new_source_ids:
        copy = HERE / 'new-sources' / (obj['id'] + '.md')
        copy.write_bytes(path.read_bytes())
        checks.append({'kind': 'new old-source local copy', 'id': obj['id'], 'equal': ident(copy) == actual})
    records.append({'id': obj['id'], 'original_path': str(path), 'identity': actual,
                    'new_local_copy': str(copy) if copy else None,
                    'locator': obj.get('locator'), 'handed_authority': obj['old_identity_authority'],
                    'direct_authority_member_index': mi,
                    'reading_requirement': obj['reading_requirement'],
                    'semantic_reading_status_at_intake': 'not increased by this byte-intake operation; own exact prior reading is assessed separately',
                    'locator_own_language_is_another_actors_provenance': True})
body = {'actor': '/root/source_response_route', 'created_utc': datetime.now(timezone.utc).isoformat(),
        'kind': 'CMU pure old-source reception, before any new candidate handoff',
        'sources': records, 'source_count': len(records), 'authorities': authority_records,
        'checks': checks, 'check_count': len(checks), 'differences': [c for c in checks if not c['equal']],
        'new_complete_mathematical_readings_claimed_by_this_metadata': 0,
        'new_old_source_copies': len(new_source_ids), 'mathematical_programs': 0,
        'received_helper_execution_import_source': 0, 'remote_GET': 0, 'remote_writes': 0,
        'CMU_new_body_formula_roles_request_contact': False, 'CMU_review_vote': 0,
        'original_problem': 'OPEN'}
(HERE / 'initial-intake.json').write_text(json.dumps(body, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'source_count': len(records), 'authority_count': len(authority_records),
                  'checks': len(checks), 'differences': body['differences'], 'new_old_source_copies': len(new_source_ids)}))
if body['differences']:
    raise SystemExit('old-source identity differences need explicit resolution')
