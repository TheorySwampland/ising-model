"""New metadata-only verification of this preparer's exact old reading evidence."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/rce-review-preparation')
OWN = BASE.parent
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def identity(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'), 'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def members(path):
    body = load(path)
    rows = body.get('bound_objects', body.get('bound_files', body.get('bindings', [])))
    result = []
    for row in rows:
        target = Path(row['path'])
        if not target.is_absolute():
            target = Path(path).parent / target
        data = row.get('identity', row)
        result.append({'path': str(target), 'identity': {key: data[key] for key in FIELDS if key in data}})
    return result

old = load(BASE / 'locator-verification.json')
checks = []
def check(label, equal):
    checks.append({'label': label, 'equal': bool(equal)})

for evidence in old['personal_evidence']:
    check('evidence bytes unchanged ' + evidence['path'], identity(evidence['path']) == evidence['identity'])

relations = [
    ('rpf-review-author-acceptance/acceptance-freeze.json', 'rpf-review-author-acceptance/selected-author-acceptance.md'),
    ('bcr-review-author-acceptance/acceptance-freeze.json', 'bcr-review-author-acceptance/selected-author-acceptance.md'),
    ('bcr-review-author-acceptance/acceptance-freeze.json', 'bcr-review-author-acceptance/author-reading-and-execution.md'),
    ('next-irm-minimum-hit-response/rpf-freeze.json', 'next-irm-minimum-hit-response/source-reading-and-contributions.md'),
    ('next-irm-minimum-hit-response/rpf-freeze.json', 'next-irm-minimum-hit-response/author-readback.md'),
    ('next-irm-minimum-hit-response/rpf-freeze.json', 'next-irm-minimum-hit-response/source-manifest.json'),
    ('fep-review/review-freeze.json', 'fep-review/own-source-reuse.json'),
]
evidence_members = []
for authority_name, evidence_name in relations:
    authority, target = OWN / authority_name, OWN / evidence_name
    matches = [row for row in members(authority) if row['path'] == str(target)]
    actual = identity(target)
    equal = len(matches) == 1 and all(actual[key] == value for key, value in matches[0]['identity'].items())
    check('own frozen reading evidence member ' + evidence_name, equal)
    evidence_members.append({'authority': str(authority), 'path': str(target), 'identity': actual, 'matching_member': matches, 'equal': equal})

source_authorities = [
    ('RPF-main', 'rpf-review-author-acceptance/acceptance-freeze.json'),
    ('RPF-own-review', 'rpf-review-author-acceptance/acceptance-freeze.json'),
    ('bcr-main', 'bcr-review-author-acceptance/acceptance-freeze.json'),
    ('bcr-review', 'bcr-review-author-acceptance/acceptance-freeze.json'),
]
source_reuse = []
for source_id, authority_name in source_authorities:
    source = next(row for row in old['source_objects'] if row['id'] == source_id)
    authority = OWN / authority_name
    matches = [row for row in members(authority) if row['identity'].get('sha256') == source['identity']['sha256']]
    equal = len(matches) == 1 and identity(matches[0]['path']) == source['identity'] and all(source['identity'][key] == value for key, value in matches[0]['identity'].items())
    check('exact own complete reading source ' + source_id, equal)
    source_reuse.append({'id': source_id, 'offered_path': source['path'], 'identity': source['identity'], 'own_acceptance_authority': str(authority), 'matching_own_member': matches, 'equal': equal, 'scope': 'This same preparer previously read the whole author manuscript or entire matching review, as stated in the currently fully read own acceptance evidence; no other actor reading transferred.'})

report = {'actor': '/root/selected_spin_route', 'checked_utc': datetime.now(timezone.utc).isoformat(), 'kind': 'Only direct same-person frozen evidence and RPF/BCR source joins', 'evidence_members': evidence_members, 'source_reuse': source_reuse, 'checks': checks, 'check_count': len(checks), 'differences': [row for row in checks if not row['equal']], 'scope': 'The earlier 84 checks remain separately recorded; these checks do not replay any deep ancestor set or adopt another actor mathematical reading.', 'candidate_contact': False, 'new_proofs': 0, 'new_votes': 0, 'mathematical_programs': 0, 'received_helpers_executed_imported_or_adapted': 0}
target = BASE / 'personal-evidence-verification.json'
with target.open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'checked_utc': report['checked_utc'], 'checks': len(checks), 'differences': report['differences'], 'identity': identity(target)}, ensure_ascii=False))
if report['differences']:
    raise SystemExit(1)
