"""Self-written RCE preparation metadata only; never execute received code."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/rce-review-preparation')
OWN = BASE.parent
LOCATOR = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-cmu-positive-pool-response-route/old-source-locators.json')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def identify(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'), 'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def save_new(name, value):
    with (BASE / name).open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def members(manifest, parent):
    rows = manifest.get('bound_objects', manifest.get('bound_files', manifest.get('bindings', [])))
    out = []
    for row in rows:
        path = Path(row['path'])
        if not path.is_absolute():
            path = parent / path
        identity = row.get('identity', row)
        out.append({'path': str(path), 'identity': {key: identity[key] for key in FIELDS if key in identity}})
    return out

def verify():
    source = load(LOCATOR)
    checks = []
    def check(label, ok):
        checks.append({'label': label, 'equal': bool(ok)})
    got = identify(LOCATOR)
    expected = {'bytes': 30871, 'LF': 517, 'CR': 0, 'final_LF': True, 'sha256': 'c756f5812baf6ef7e7778a6ac7cab92932f33ebf3be34df76c97b5a086b26920', 'git_blob': 'a8a8b57ddf13484617cf8e5e60cb25a5b6d33830'}
    check('locator exact identity', got == expected)
    check('source count26', len(source['source_objects']) == 26)
    check('anchor count5', len(source['old_identity_anchors']) == 5)
    anchors = {}
    headers = []
    objects = []
    for row in source['old_identity_anchors']:
        path = Path(row['absolute_path'])
        exp = {key: row[key] for key in FIELDS}
        actual = identify(path)
        check('anchor bytes ' + row['id'], actual == exp)
        body = load(path)
        anchors[str(path)] = members(body, path.parent)
        headers.append({'id': row['id'], 'path': str(path), 'identity': actual, 'header': {key: value for key, value in body.items() if key not in ('bound_objects', 'bound_files', 'bindings', 'resident_relative_paths_including_freeze')}, 'reading_scope': 'Identity and nonmember header only; direct selected source membership checked, no deep descendant replay or inherited actor reading.'})
    for row in source['source_objects']:
        path = Path(row['absolute_path'])
        expected = {key: row[key] for key in FIELDS}
        actual = identify(path)
        check('source bytes ' + row['id'], actual == expected)
        matches = [item for item in anchors[row['old_identity_authority']] if item['path'] == str(path)]
        check('direct anchor member ' + row['id'], len(matches) == 1 and all(expected.get(key) == value for key, value in matches[0]['identity'].items()))
        objects.append({'id': row['id'], 'path': str(path), 'identity': actual, 'locator': row['locator'], 'old_identity_authority': row['old_identity_authority'], 'matching_member': matches, 'reading_requirement': row['reading_requirement']})
    evidence_names = [
        'rpf-review-author-acceptance/selected-author-acceptance.md',
        'rpf-review-author-acceptance/acceptance-freeze.json',
        'bcr-review-author-acceptance/selected-author-acceptance.md',
        'bcr-review-author-acceptance/author-reading-and-execution.md',
        'bcr-review-author-acceptance/acceptance-freeze.json',
        'next-irm-minimum-hit-response/source-reading-and-contributions.md',
        'next-irm-minimum-hit-response/author-readback.md',
        'next-irm-minimum-hit-response/source-manifest.json',
        'next-irm-minimum-hit-response/rpf-freeze.json',
        'fep-review/own-source-reuse.json',
        'fep-review/review-freeze.json',
    ]
    evidence = [{'path': str(OWN / name), 'identity': identify(OWN / name)} for name in evidence_names]
    personal = []
    prior_rpf = OWN / 'next-irm-minimum-hit-response'
    previous = load(prior_rpf / 'source-manifest.json')
    for target in objects:
        if target['id'] in ('IRM-main', 'IRM-review', 'GM-main', 'GM-review', 'SP-main', 'SP-review'):
            matched = [r for r in previous['records'] if r['identity']['sha256'] == target['identity']['sha256']]
            check('exact own RPF source record ' + target['id'], len(matched) == 1)
            old_path = prior_rpf / matched[0]['local_path']
            old_identity = identify(old_path)
            check('exact own RPF source bytes ' + target['id'], old_identity == target['identity'])
            personal.append({'id': target['id'], 'evidence': str(prior_rpf / 'source-reading-and-contributions.md'), 'old_path': str(old_path), 'identity': old_identity, 'source_manifest_record': matched[0], 'scope': 'Exact earlier personal complete reading in the fully read RPF ledger; no inheritance of another actor.'})
    newer = load(OWN / 'fep-review/own-source-reuse.json')
    for target in objects:
        if target['id'] in ('WPV-main', 'WPV-own-review', 'CFK-main', 'CFK-review', 'SSG-main', 'SSG-review'):
            matched = [r for r in newer['records'] if r['identity']['sha256'] == target['identity']['sha256']]
            check('exact own FEP reuse record ' + target['id'], len(matched) == 1)
            old_path = Path(matched[0]['candidate_path'])
            check('exact own FEP old source bytes ' + target['id'], identify(old_path) == target['identity'])
            personal.append({'id': target['id'], 'evidence': str(OWN / 'fep-review/own-source-reuse.json'), 'old_path': str(old_path), 'identity': target['identity'], 'personal_reading_scope': matched[0]['personal_reading_scope'], 'scope': 'Only this same reader prior full source reading at equal bytes; source-author roles remain explicit.'})
    report = {'actor': '/root/selected_spin_route', 'checked_utc': datetime.now(timezone.utc).isoformat(), 'kind': 'Direct old-source bytes, named anchor membership and exact own reading relations; metadata only', 'locator': {'path': str(LOCATOR), 'identity': got}, 'source_objects': objects, 'anchor_headers': headers, 'personal_evidence': evidence, 'personal_reuse_relations': personal, 'checks': checks, 'check_count': len(checks), 'differences': [r for r in checks if not r['equal']], 'candidate_contact': False, 'verdict': None, 'deep_ancestor_checks': False, 'mathematical_programs': 0, 'received_helper_execution': 0}
    save_new('locator-verification.json', report)
    with (BASE / 'old-source-locators.json').open('xb') as stream:
        stream.write(LOCATOR.read_bytes())
    print(json.dumps({'checked_utc': report['checked_utc'], 'checks': len(checks), 'differences': report['differences'], 'report': identify(BASE / 'locator-verification.json')}, ensure_ascii=False))
    if report['differences']:
        raise SystemExit(1)

def show(path, key, start, count):
    body = load(path)
    if key == '@header':
        print(json.dumps({k: v for k, v in body.items() if not isinstance(v, list)}, ensure_ascii=False, separators=(',', ':')))
        print(json.dumps({'list_keys': {k: len(v) for k, v in body.items() if isinstance(v, list)}}, ensure_ascii=False))
    else:
        value = body[key]
        if isinstance(value, list):
            print(json.dumps({'key': key, 'total': len(value), 'slice': [start, min(start + count, len(value))]}))
            for index in range(start, min(start + count, len(value))):
                print(json.dumps({'index': index, 'value': value[index]}, ensure_ascii=False, separators=(',', ':')))
        else:
            print(json.dumps(value, ensure_ascii=False, separators=(',', ':')))

parser = argparse.ArgumentParser()
parser.add_argument('mode', choices=['verify', 'show'])
parser.add_argument('path', nargs='?')
parser.add_argument('key', nargs='?')
parser.add_argument('--start', type=int, default=0)
parser.add_argument('--count', type=int, default=10)
args = parser.parse_args()
if args.mode == 'verify':
    verify()
else:
    show(args.path, args.key, args.start, args.count)
