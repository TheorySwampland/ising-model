"""Own FEP review packet inventory and freezing. UTF-8 metadata only."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review')
CAND = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review-preparation')
FREEZE = BASE / 'review-freeze.json'
IDENTITY_FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def identify(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'), 'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}


def save_new(name, value):
    with (BASE / name).open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


CURRENT_SCOPES = {
    'finite-energy-coercivity-and-original-physical-source-projection.md': 'Complete 337 LF read in three ranges and then as an entire numbered body; all FEP1-28 and all unnumbered arguments independently analyzed.',
    'complete-independent-review-request.md': 'Complete 23 LF, all ten request groups; later entire numbered reread.',
    'source-reading-and-contributions.md': 'Complete 64 LF; current/old roles, formation order, adopted and unadopted sources.',
    'execution-and-contact.md': 'Complete 45 LF; exact author-stage execution and separated earlier failures/pauses.',
    'author-proof-checklist.md': 'Complete 40 LF; author self-check only, not inherited independent reasoning or verdict.',
    'author-readback.md': 'Complete 19 LF; actual author readback/execution statements as source chronology, not reviewer reading.',
    'opening-and-formation.json': 'Complete 13 LF and all fields.',
    'post-closure-formation.md': 'Complete 25 LF; later TV and restricted common-q formation.',
    'source-identity-and-scope.json': 'All 30 current source records and every field, complete nonduplicate header, six closure and nine history records. External plan exactly checked equal to their union and to the manifest; no raw 1812-line or deep ancestral reading claim.',
    'prefreeze-verification.json': 'Complete nonduplicate header and all 165 check labels/results, text-tag inventory; author checks are not reviewer checks.',
    'prepare_candidate_metadata.py': 'Complete 178 LF read only as inert text; never executed/imported/sourced/adapted.',
    'freeze_candidate_metadata.py': 'Complete 72 LF read only as inert text; never executed/imported/sourced/adapted.',
    'candidate-freeze.json': 'Complete nonarray header, all 57 direct binding records, full 13-file inventory and own independent byte checks.',
}


def history_scope(path):
    name = path.name
    if name == 'formation-before-peer338.md':
        return 'Complete 49 LF; pre-peer author formation actually read after formal FEP handoff, not a review repair.'
    if name == 'pause-checkpoint.md':
        return 'Complete checkpoint body: PCR 19 LF or LQP 41 LF, at the exact identity; both actual author-response pauses and pending history retained.'
    if name == 'formation-prefix-verification.json':
        return 'Complete 28 LF and both old prefix identities; both prefixes independently rehashed. Full current peer formation bodies read in own prior preparation.'
    if name == 'source-reading-completion.md':
        return 'Complete 63 LF, source-closure chronology, complete versus bounded reading, primary limits and author roles.'
    if name == 'final-readback.md':
        return 'Complete 17 LF of the author source closure; its earlier field-read claims are not reviewer reads.'
    if name == 'resumption.json':
        return 'Complete 13 LF and all fields; closing stage begins after the separately frozen LQP response.'
    if name == 'completed-source-scope.json':
        return 'Header/initial scope navigation plus exact 30 selected current-source canonical record identities and copied scope/stage/anchor fields verified; no new complete reading of all 48 records or all 2417 raw lines.'
    if name == 'old-source-locators.json':
        return 'Entire exact 30-object locator previously fully read in own independent preparation; exact current identity reused and compared.'
    if name == 'own-reuse-projection.json':
        return 'Exact whole-byte identity and complete header/three anchor fields; not a new full reading of its twelve nested author records or 186 checks.'
    if name == 'preparation-freeze.json':
        return 'Source-closure manifest header and direct scope; all 67 members independently rehashed, without a deep descendant execution/reading claim.'
    if name in ('pause-freeze.json', 'acceptance-freeze.json'):
        return 'Exact whole-byte identity and all nonarray chronology/role fields; no full response manuscript or descendant review reading is claimed.'
    raise ValueError('Unclassified explicit candidate history object: ' + str(path))


def guards_and_reading():
    candidate = load(CAND / 'candidate-freeze.json')
    prior = load(PREP / 'preparation-freeze.json')
    own = load(BASE / 'own-source-reuse.json')
    own_sources = {row['candidate_path']: row for row in own['records']}
    guards = {}
    for row in candidate['bound_files']:
        guards[row['path']] = {'path': row['path'], 'identity': row['identity'], 'binding_reason': 'Direct immutable FEP candidate member'}
    guards[str(CAND / 'candidate-freeze.json')] = {'path': str(CAND / 'candidate-freeze.json'), 'identity': identify(CAND / 'candidate-freeze.json'), 'binding_reason': 'Exact reviewed candidate manifest'}
    for row in prior['bound_objects']:
        if row['binding_kind'] == 'resident':
            path = PREP / row['path']
            guards[str(path)] = {'path': str(path), 'identity': {key: row[key] for key in IDENTITY_FIELDS}, 'binding_reason': 'Exact own pre-candidate preparation resident'}
    guards[str(PREP / 'preparation-freeze.json')] = {'path': str(PREP / 'preparation-freeze.json'), 'identity': identify(PREP / 'preparation-freeze.json'), 'binding_reason': 'Exact own independent preparation manifest'}
    reading = []
    for path_string, bound in sorted(guards.items()):
        path = Path(path_string)
        record = dict(bound)
        if path.parent == CAND:
            record.update({'reading_kind': 'current received candidate', 'actual_reading': CURRENT_SCOPES[path.name], 'proof_role': 'FEP author is source_response_route; current reader is independent nonauthor reviewer'})
        elif path.parent == PREP:
            record.update({'reading_kind': 'exact own frozen preparation reuse', 'actual_reading': 'My earlier complete field/body or explicitly bounded preparation scope is reused at its exact immutable identity; current direct bytes and file set checked. No received or old saved helper was executed.', 'proof_role': 'Own preparer and current reviewer; preparation has zero candidate contact and zero votes'})
        elif path_string in own_sources:
            old = own_sources[path_string]
            record.update({'reading_kind': 'exact own prepared old source', 'actual_reading': old['personal_reading_scope'], 'personal_relation_record': old['own_preparation_record_index'], 'review_stage_additional_ranges': [[137, 185]] if old['label'] == 'CCS main' else ([[105, 160]] if old['label'] == 'lts-main' else []), 'proof_role': old['personal_reading_scope']['prior_role'], 'source_vote_added': 0})
        else:
            record.update({'reading_kind': 'direct author formation/chronology metadata', 'actual_reading': history_scope(path), 'proof_role': 'Source author history only; no author reading or vote inherited'})
        reading.append(record)
    return guards, reading


def check_guards(guards):
    checks = []
    for path, record in sorted(guards.items()):
        observed = identify(path)
        checks.append({'path': path, 'equal': observed == record['identity']})
    return checks


def prepare():
    if FREEZE.exists():
        raise SystemExit('Review already frozen')
    guards, reading = guards_and_reading()
    checks = check_guards(guards)
    coverage = (BASE / 'formula-and-request-coverage.md').read_text(encoding='utf-8')
    formulas = [(int(a), int(b), int(c)) for a, b, c in re.findall(r'^\| FEP(\d+) \| (\d+)–(\d+) \|', coverage, re.M)]
    blocks = [(int(a), int(b), int(c)) for a, b, c in re.findall(r'^\| B(\d+) \| (\d+)–(\d+) \|', coverage, re.M)]
    requests = [int(value) for value in re.findall(r'^### R(\d+) ', coverage, re.M)]
    line_inventory = [line for _, start, end in blocks for line in range(start, end + 1)]
    checks.extend([
        {'path': 'text inventory: formula rows FEP1-28', 'equal': [row[0] for row in formulas] == list(range(1, 29))},
        {'path': 'text inventory: continuous main LF1-337', 'equal': line_inventory == list(range(1, 338))},
        {'path': 'text inventory: all ten request headings', 'equal': requests == list(range(1, 11))},
    ])
    stamp = datetime.now(timezone.utc).isoformat()
    ledger = {'actor': '/root/selected_spin_route', 'recorded_utc': stamp, 'kind': 'Actual reviewer reading scope of every directly bound candidate/preparation object', 'records': reading, 'record_count': len(reading), 'source_author_reading_not_inherited': True, 'all_other_ancestor_objects': 'Only the exact direct guard checks already stated in verification reports; no new whole deep-ancestor reading or received-helper execution is claimed.'}
    verification = {'actor': '/root/selected_spin_route', 'checked_utc': stamp, 'kind': 'Pre-freeze identities and text-coverage inventory only; not a mathematical program', 'external_guards': list(guards.values()), 'external_guard_count': len(guards), 'formula_text_rows': formulas, 'continuous_main_text_rows': blocks, 'request_heading_numbers': requests, 'checks': checks, 'check_count': len(checks), 'differences': [row for row in checks if not row['equal']], 'deep_ancestor_recursion': False, 'mathematical_programs': 0}
    save_new('object-reading-ledger.json', ledger)
    save_new('final-object-verification.json', verification)
    print(json.dumps({'checked_utc': stamp, 'external_guards': len(guards), 'checks': len(checks), 'differences': verification['differences'], 'ledger': identify(BASE / 'object-reading-ledger.json'), 'verification': identify(BASE / 'final-object-verification.json')}, ensure_ascii=False))
    if verification['differences']:
        raise SystemExit(1)


def freeze():
    if FREEZE.exists():
        raise SystemExit('Refuse to overwrite a frozen review')
    if not (BASE / 'final-readback.md').is_file():
        raise SystemExit('Actual completed final readback record required')
    validation = load(BASE / 'final-object-verification.json')
    if validation['differences']:
        raise SystemExit('Unresolved metadata differences')
    bindings = []
    resident_paths = sorted(path for path in BASE.rglob('*') if path.is_file())
    for path in resident_paths:
        bindings.append({'path': str(path), 'location': 'resident', 'identity': identify(path)})
    for guard in validation['external_guards']:
        if identify(guard['path']) != guard['identity']:
            raise SystemExit('External object changed: ' + guard['path'])
        bindings.append({'path': guard['path'], 'location': 'external', 'identity': guard['identity']})
    main = BASE / 'complete-independent-review.md'
    body = {'actor': '/root/selected_spin_route', 'frozen_utc': datetime.now(timezone.utc).isoformat(), 'kind': 'FEP-v1 complete independent nonauthor review', 'verdict': 'PASS within stated scope', 'mandatory_changes': 0, 'mathematical_blockers': 0, 'unresolved_objections': 0, 'reviewer_candidate_repairs': 0, 'new_complete_nonauthor_votes': 1, 'candidate_proof_author': '/root/source_response_route', 'root_proof_steps_or_prescribed_verdict': 0, 'original_problem': 'OPEN', 'main': {'path': str(main), 'identity': identify(main)}, 'target_candidate': {'path': str(CAND / 'candidate-freeze.json'), 'identity': identify(CAND / 'candidate-freeze.json')}, 'old_independent_preparation': {'path': str(PREP / 'preparation-freeze.json'), 'identity': identify(PREP / 'preparation-freeze.json')}, 'resident_bound_count': len(resident_paths), 'external_bound_count': len(validation['external_guards']), 'bound_count': len(bindings), 'resident_files_including_freeze': sorted([str(path.relative_to(BASE)) for path in resident_paths] + [FREEZE.name]), 'bound_files': bindings, 'source_scope': 'Complete current candidate and requests; exact own old-source reuse and specifically bounded chronology/identity-only ancestors in object-reading-ledger.json', 'current_metadata_display_clips': 1, 'clip_recovery': 'Entire affected direct-check indexes150-265 reread alone', 'failed_metadata_commands': 0, 'received_helpers_executed_imported_sourced_or_adapted': 0, 'mathematical_programs': 0, 'old_peer_remote_writes': 0, 'self_identity_not_bound': True}
    save_new(FREEZE.name, body)
    print(json.dumps({'freeze': identify(FREEZE), 'bindings': len(bindings), 'resident_files': len(body['resident_files_including_freeze']), 'main': identify(main)}, ensure_ascii=False))


def verify():
    manifest = load(FREEZE)
    differences = []
    for record in manifest['bound_files']:
        if identify(record['path']) != record['identity']:
            differences.append(record['path'])
    names = sorted(str(path.relative_to(BASE)) for path in BASE.rglob('*') if path.is_file())
    if names != manifest['resident_files_including_freeze']:
        differences.append('resident file set')
    print(json.dumps({'mode': 'read only', 'checked_utc': datetime.now(timezone.utc).isoformat(), 'bindings': len(manifest['bound_files']), 'resident_files': len(names), 'differences': differences, 'freeze': identify(FREEZE)}, ensure_ascii=False))
    if differences:
        raise SystemExit(1)


parser = argparse.ArgumentParser()
parser.add_argument('action', choices=['prepare', 'freeze', 'verify'])
args = parser.parse_args()
if args.action == 'prepare':
    prepare()
elif args.action == 'freeze':
    freeze()
else:
    verify()
