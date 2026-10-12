"""New self-written metadata freezer for this old-source preparation only."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/rce-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
RESIDENT = [
    'execution-and-contact.md', 'final-readback.md', 'freeze_preparation.py',
    'locator-verification.json', 'old-mathematical-contracts.md',
    'old-source-locators.json', 'opening-contact.md',
    'personal-evidence-verification.json', 'preparation-note.md',
    'preparation_metadata.py', 'source-reading-and-roles.md',
    'verify_personal_evidence.py',
]

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def identify(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'), 'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def inputs():
    earlier = read(BASE / 'locator-verification.json')
    personal = read(BASE / 'personal-evidence-verification.json')
    if earlier['differences'] or personal['differences']:
        raise ValueError('Prior direct metadata checks have differences')
    paths = {}
    def include(path, expected, role):
        if path in paths:
            if paths[path]['identity'] != expected:
                raise ValueError('Conflicting identities for ' + path)
            if role not in paths[path]['roles']:
                paths[path]['roles'].append(role)
        else:
            paths[path] = {'path': path, 'location': 'external', 'roles': [role], 'identity': expected}
    include(earlier['locator']['path'], earlier['locator']['identity'], 'Only handed RCE old-source locator; no other new author-directory contact')
    for row in earlier['source_objects']:
        include(row['path'], row['identity'], 'Old source ' + row['id'] + '; actual full or exact personal reuse in source-reading-and-roles.md')
    for row in earlier['anchor_headers']:
        include(row['path'], row['identity'], 'Handed old anchor ' + row['id'] + '; identity/header/direct source members only')
    for row in earlier['personal_evidence']:
        include(row['path'], row['identity'], 'Own exact previous reading evidence; only stated personal selected fields and direct members')
    for row in earlier['personal_reuse_relations']:
        include(row['old_path'], row['identity'], 'Exact earlier personally read source bytes ' + row['id'])
    for row in personal['source_reuse']:
        for matched in row['matching_own_member']:
            include(matched['path'], row['identity'], 'Exact own accepted author/review source ' + row['id'])
    differences = []
    for row in paths.values():
        if identify(row['path']) != row['identity']:
            differences.append(row['path'])
    return earlier, personal, list(paths.values()), differences

def freeze():
    earlier, personal, external, differences = inputs()
    actual_files = sorted(str(path.relative_to(BASE)) for path in BASE.rglob('*') if path.is_file())
    if actual_files != sorted(RESIDENT):
        raise ValueError('Unexpected resident file set: ' + repr(actual_files))
    if differences:
        raise ValueError('Changed direct old objects: ' + repr(differences))
    resident = [{'path': str(BASE / name), 'location': 'resident', 'roles': ['Exact handed locator copy, entire original read and identity reused' if name == 'old-source-locators.json' else 'Self-written current preparation record or metadata projection; fully read before freeze'], 'identity': identify(BASE / name)} for name in sorted(RESIDENT)]
    result = {
        'actor': '/root/selected_spin_route',
        'frozen_utc': datetime.now(timezone.utc).isoformat(),
        'kind': 'Independent pure old-source preparation before RCE candidate handoff',
        'unit': 'Ising3.3.3', 'original_problem': 'OPEN',
        'candidate_body_request_freeze_formation_contact': False,
        'candidate_verdict': None, 'new_proofs': 0, 'new_review_votes': 0,
        'topic_blindness_claim': False,
        'whole_core_objects': 26, 'fresh_complete_core_reads': 12,
        'exact_personal_complete_reading_reuses': 14,
        'fresh_core_ids': ['agents', 'original-problem', 'IRM-main', 'IRM-review', 'rpc-main', 'rpc-review', 'bco-main', 'bco-review', 'qsr-main', 'qsr-review', 'PCR-main', 'PCR-own-review'],
        'old_locator_anchor_count': 5,
        'personal_evidence_objects': 11,
        'direct_prior_check_counts': [earlier['check_count'], personal['check_count']],
        'final_direct_external_object_checks': len(external),
        'identity_differences': 0,
        'deep_ancestor_set_replay': False,
        'failed_shell_or_UV_commands': 0,
        'display_clippings_recovered': 1, 'unresolved_reading_gaps': 0,
        'new_remote_or_primary_GETs': 0, 'remote_writes': 0,
        'old_or_peer_writes': 0, 'mathematical_programs': 0,
        'received_helpers_executed_imported_sourced_or_adapted': 0,
        'resident_bound_count': len(resident), 'external_bound_count': len(external),
        'bound_count': len(resident) + len(external),
        'resident_files_including_freeze': sorted(RESIDENT + ['preparation-freeze.json']),
        'paths_are_absolute': True, 'freeze_excludes_itself': True,
        'postfreeze_rule': 'Only read-only verification and delivery; later candidate contact is a separately recorded stage.',
        'bound_files': resident + sorted(external, key=lambda row: row['path']),
    }
    target = BASE / 'preparation-freeze.json'
    with target.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'frozen_utc': result['frozen_utc'], 'freeze_identity': identify(target), 'bound_count': result['bound_count'], 'resident_files': len(result['resident_files_including_freeze']), 'direct_external_checks': len(external), 'differences': 0}, ensure_ascii=False))

def check():
    target = BASE / 'preparation-freeze.json'
    manifest = read(target)
    differences = []
    for row in manifest['bound_files']:
        if identify(row['path']) != row['identity']:
            differences.append(row['path'])
    actual_files = sorted(str(path.relative_to(BASE)) for path in BASE.rglob('*') if path.is_file())
    if actual_files != manifest['resident_files_including_freeze']:
        differences.append('resident file set')
    print(json.dumps({'checked_utc': datetime.now(timezone.utc).isoformat(), 'freeze_identity': identify(target), 'bound_objects_checked': len(manifest['bound_files']), 'resident_files_checked': len(actual_files), 'differences': differences, 'write_operations': 0}, ensure_ascii=False))
    if differences:
        raise SystemExit(1)

parser = argparse.ArgumentParser()
parser.add_argument('mode', choices=['freeze', 'check'])
args = parser.parse_args()
if args.mode == 'freeze':
    freeze()
else:
    check()
