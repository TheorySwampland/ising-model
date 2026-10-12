"""Join this reader's semantic specification to exact old identities; document metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review-preparation')
OWN = ROOT.parent


def readj(path):
    return json.loads(path.read_text(encoding='utf-8'))


def ident(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def writej(path, value):
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


spec = readj(ROOT / 'source-reading-specification.json')
locator = readj(ROOT / 'old-source-locators.json')
verified = readj(ROOT / 'locator-and-object-verification.json')
personal = readj(ROOT / 'personal-evidence-verification.json')
relations = {row['index']: row for row in personal['personal_source_relations']}
assert len(spec['sources']) == len(locator['objects']) == len(verified['objects']) == 30
records = []
for index, scope in enumerate(spec['sources']):
    offered = locator['objects'][index]
    checked = verified['objects'][index]
    assert scope['index'] == index and scope['label'] == offered['label'] == checked['label']
    actual = ident(Path(offered['path']).read_bytes())
    assert actual == checked['actual']
    records.append({'index': index, 'label': scope['label'], 'path': offered['path'],
                    'identity': actual, 'locator_fields': offered,
                    'personal_reading_scope': scope,
                    'personal_exact_relation': relations.get(index),
                    'source_author_reading_not_inherited': True})
manifest_path = OWN / 'post-b27-prefix-response-intake/intake-freeze.json'
manifest = readj(manifest_path)
assert ident(manifest_path.read_bytes())['sha256'] == '927448d52ac0dc162af130ce0f7e4987b3cdac45fd9298e724cf24989d8b6b33'
members = {}
for row in manifest['bound_objects']:
    path = Path(row['path'])
    if not path.is_absolute():
        path = manifest_path.parent / path
    members[str(path)] = row
additional = []
for pair in spec['additional_old_source_pairs']:
    for relative in pair['paths']:
        path = OWN / relative
        row = members[str(path)]
        actual = ident(path.read_bytes())
        assert actual == {key: row[key] for key in actual}
        additional.append({'label': pair['label'].replace(' main/review', '') + (' main' if '-main.' in path.name else ' review'),
                           'path': str(path), 'identity': actual,
                           'old_freeze': str(manifest_path), 'exact_member': row,
                           'personal_scope': pair})
writej(ROOT / 'additional-source-verification.json', {
    'actor': '/root/selected_spin_route', 'verified_utc': datetime.now(timezone.utc).isoformat(),
    'core_source_identities_rechecked': len(records), 'specification_rows_exactly_joined': len(records),
    'additional_direct_old_members': len(additional), 'old_freeze_identity_checked': ident(manifest_path.read_bytes()),
    'identity_mismatches': 0, 'mathematical_reading_inferred_by_code': False,
    'additional_objects': additional})
writej(ROOT / 'source-reading-records.json', {
    'actor': spec['actor'], 'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'stage': spec['stage'], 'method': spec['method'], 'sources': records,
    'additional_old_sources': additional,
    'personal_evidence_paths': [row['path'] for row in personal['personal_reading_evidence']],
    'authority_paths': [row['path'] for row in personal['authorities']],
    'unopened_or_unadopted': spec['unopened_or_unadopted'],
    'candidate_contact': False, 'candidate_verdict': None, 'new_votes': 0, 'original_problem': 'OPEN'})
print(json.dumps({'core_sources': len(records), 'additional_old_sources': len(additional),
                  'source_reading_is_human_authored': True, 'mismatches': 0}))
