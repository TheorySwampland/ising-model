"""Newly written OCM text identity recorder; no mathematical calculation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
PACKET = BASE / 'oct12-post-apq-adaptive-response-route'
SPEC = PACKET / 'direct-source-spec.json'
FIELDS = ('bytes', 'lf', 'cr', 'final_lf', 'sha256', 'git_blob')
EXPECTED_MEMBERS = sorted([
    'opening-and-formation.md',
    'ordinary-leaf-and-gaussian-common-mass-checkpoint.md',
    'post-acceptance-formation.md',
    'ordinary-completion-density-and-original-gaussian-common-mass.md',
    'author-selfcheck.md',
    'complete-independent-review-request.md',
    'sources-reading-and-contributions.md',
    'direct-source-spec.json',
    'ocm_text_metadata.py',
    'source-identities.json',
    'execution-record.md',
    'final-readback.md',
])


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def identity(location):
    item = Path(location)
    if not item.is_absolute() or BASE not in item.resolve().parents:
        raise ValueError('Only explicit workspace paths may be read')
    raw = item.read_bytes()
    raw.decode('utf-8')
    git_header = b'blob ' + str(len(raw)).encode('ascii') + b'\x00'
    return {'path': str(item), 'bytes': len(raw), 'lf': raw.count(b'\n'),
            'cr': raw.count(b'\r'), 'final_lf': raw.endswith(b'\n'),
            'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(git_header + raw).hexdigest()}


def compare(reference, actual):
    return [{'field': key, 'expected': reference[key], 'actual': actual[key]}
            for key in FIELDS if reference[key] != actual[key]]


def read_json(item):
    return json.loads(Path(item).read_text(encoding='utf-8'))


def save_once(filename, value):
    target = PACKET / filename
    with target.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    if read_json(target) != value:
        raise ValueError('Written JSON differs on immediate reread')
    return identity(target)


def inspect_sources():
    rows = read_json(SPEC)['sources']
    if len(rows) != 30 or len({row['path'] for row in rows}) != 30:
        raise ValueError('The explicit thirty-source inventory changed')
    if len({row['label'] for row in rows}) != 30:
        raise ValueError('Source labels must be distinct')
    output = []
    mismatches = []
    pinned_count = 0
    for row in rows:
        actual = identity(row['path'])
        pinned = row['sha256']
        if pinned is not None:
            pinned_count += 1
            if actual['sha256'] != pinned:
                mismatches.append({'label': row['label'], 'expected': pinned,
                                   'actual': actual['sha256']})
        output.append({'label': row['label'], 'role': row['role'],
                       'supplied_sha256': pinned, 'actual': actual})
    if pinned_count != 29:
        raise ValueError('Expected twenty-nine pins and one newly observed body')
    if mismatches:
        print(json.dumps(mismatches, ensure_ascii=False))
        raise SystemExit(1)
    return output


def capture_sources():
    observations = inspect_sources()
    report = {'candidate': 'OCM-v1', 'actor': '/root/positive_response_recovery',
              'created_utc': utc_now(), 'specification': identity(SPEC),
              'sources': observations, 'source_count': 30,
              'supplied_sha256_checks': 29, 'new_observed_acceptance_bodies': 1,
              'differences': [],
              'scope': 'Direct text bytes only; no transitive replay or new proof reading.'}
    result = save_once('source-identities.json', report)
    print(json.dumps({'action': 'capture', 'completed_utc': utc_now(),
                      'sources': 30, 'pinned_checks': 29, 'new_observed': 1,
                      'differences': 0, 'catalog': result}))


def seal_candidate():
    received = read_json(PACKET / 'source-identities.json')
    if compare(received['specification'], identity(SPEC)):
        raise ValueError('Source specification changed after capture')
    current = inspect_sources()
    if current != received['sources']:
        raise ValueError('Actual source identities changed after capture')
    resident = sorted(str(path.relative_to(PACKET))
                      for path in PACKET.rglob('*') if path.is_file())
    if resident != EXPECTED_MEMBERS:
        raise ValueError('Candidate files differ from the twelve declared members')
    members = [identity(PACKET / name) for name in EXPECTED_MEMBERS]
    book = {'candidate': 'OCM-v1', 'actor': '/root/positive_response_recovery',
            'created_utc': utc_now(), 'member_count': 12,
            'resident_files_including_freeze': 13, 'members': members,
            'external_binding_count': 30, 'external_bindings': current,
            'direct_six_field_rechecks': 30, 'differences': [],
            'nonauthor_review_votes': 0,
            'scope': 'Author candidate only; original signed response and limit remain open.',
            'self_identity': 'Emitted after writing; not recursively included.'}
    freeze = save_once('candidate-freeze.json', book)
    expected_final = sorted(EXPECTED_MEMBERS + ['candidate-freeze.json'])
    actual_final = sorted(str(path.relative_to(PACKET))
                          for path in PACKET.rglob('*') if path.is_file())
    if actual_final != expected_final:
        raise ValueError('Final candidate set changed')
    for member in members:
        if compare(member, identity(member['path'])):
            raise ValueError('A candidate member changed during sealing')
    print(json.dumps({'action': 'seal_and_readback', 'completed_utc': utc_now(),
                      'external_objects_rechecked': 30, 'members': 12,
                      'resident_files': 13, 'differences': 0, 'freeze': freeze}))


if len(sys.argv) != 2:
    raise SystemExit('usage: ocm_text_metadata.py capture|seal')
if sys.argv[1] == 'capture':
    capture_sources()
elif sys.argv[1] == 'seal':
    seal_candidate()
else:
    raise SystemExit('Only capture or seal is accepted')
