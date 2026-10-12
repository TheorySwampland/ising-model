"""New reviewer-written metadata only. No author helper is executed or imported."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/rce-review')
CAND = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-cmu-positive-pool-response-route')
PREP = BASE.parent / 'rce-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def identify(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'), 'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def members(path):
    body = load(path)
    result = []
    for row in body.get('bound_objects', body.get('bound_files', body.get('bindings', []))):
        target = Path(row['path'])
        if not target.is_absolute():
            target = Path(path).parent / target
        ident = row.get('identity', row)
        result.append({'path': str(target), 'identity': {key: ident[key] for key in FIELDS if key in ident}})
    return result

def verify():
    candidate_path, preparation_path = CAND / 'candidate-freeze.json', PREP / 'preparation-freeze.json'
    candidate, preparation = load(candidate_path), load(preparation_path)
    source_register = load(CAND / 'source-reading-register.json')
    old = load(PREP / 'locator-verification.json')
    checks = []
    def check(label, equal):
        checks.append({'label': label, 'equal': bool(equal)})
    candidate_expected = {'bytes': 24977, 'LF': 696, 'CR': 0, 'final_LF': True, 'sha256': '41b7e29f91685198720d0b4a74dd2bcd5bfd2c183a7b13f1ce11dc56f92e47fd', 'git_blob': 'f254b488d44a9b302e6d499ec946d27f4eb49034'}
    prep_expected = {'bytes': 40342, 'LF': 1120, 'CR': 0, 'final_LF': True, 'sha256': '9c9628afc7f17296ee2d1c242cb96457f29418112249fa5cfd786ecc13b38e59', 'git_blob': '59c1dbd76883f34a23e2d8b25c227226bf248fe2'}
    check('handed candidate freeze', identify(candidate_path) == candidate_expected)
    check('own old preparation unchanged', identify(preparation_path) == prep_expected)
    main_path = Path(candidate['main_path'])
    check('handed full main', identify(main_path) == candidate['main_identity'] and candidate['main_identity']['sha256'] == '62cce17b104853339b9d007e6c985bf3ecfe6cdbfd029bfe4a78f84fd34bbd15')
    bound = []
    for row in candidate['bound_objects']:
        actual = identify(row['path'])
        equal = actual == row['identity']
        check('candidate bound ' + row['path'], equal)
        bound.append({'path': row['path'], 'residency': row['residency'], 'identity': actual, 'equal': equal})
    actual_set = sorted(str(path.relative_to(CAND)) for path in CAND.rglob('*') if path.is_file())
    check('candidate exact fifteen resident files', actual_set == candidate['resident_files_including_freeze'] and len(actual_set) == 15)
    check('candidate exactly fifty bindings', len(bound) == 50)
    main = main_path.read_text(encoding='utf-8')
    tags = re.findall(r'\\tag\{(RCE\d+)', main)
    check('all23 literal display labels', tags == ['RCE' + str(n) for n in range(1, 24)])
    request = (CAND / 'complete-independent-review-request.md').read_text(encoding='utf-8')
    requests = re.findall(r'(?m)^(\d+)\. ', request)
    check('all10 complete request labels', requests == [str(n) for n in range(1, 11)])
    prep_evidence = []
    for name in ['opening-contact.md', 'preparation-note.md', 'old-mathematical-contracts.md', 'source-reading-and-roles.md', 'execution-and-contact.md', 'final-readback.md', 'old-source-locators.json', 'locator-verification.json', 'personal-evidence-verification.json']:
        path = PREP / name
        matched = [row for row in preparation['bound_files'] if row['path'] == str(path)]
        actual = identify(path)
        equal = len(matched) == 1 and actual == matched[0]['identity']
        check('exact own preparation evidence ' + name, equal)
        prep_evidence.append({'path': str(path), 'identity': actual, 'equal': equal, 'scope': 'Own immediately preceding frozen complete preparation, with its original per-object fresh/reuse and role boundaries.'})
    joins = []
    for row in source_register['source_records']:
        previous = [entry for entry in old['source_objects'] if entry['id'] == row['id']]
        equal = len(previous) == 1 and previous[0]['path'] == row['absolute_path'] and previous[0]['identity'] == row['identity'] and identify(row['absolute_path']) == row['identity']
        check('own source preparation equality ' + row['id'], equal)
        matched = [entry for entry in members(row['old_identity_authority']) if entry['path'] == row['absolute_path']]
        member_equal = len(matched) == 1 and all(row['identity'][key] == value for key, value in matched[0]['identity'].items())
        check('actual old source member ' + row['id'], member_equal)
        joins.append({'id': row['id'], 'path': row['absolute_path'], 'identity': row['identity'], 'own_preparation_equal': equal, 'old_authority': row['old_identity_authority'], 'matching_member': matched, 'old_member_equal': member_equal, 'personal_scope': 'Exact own full reading/reuse item in frozen preparation source-reading-and-roles.md; author register reading counts are not inherited.'})
    evidence_joins = []
    for row in source_register['own_prior_evidence']:
        matched = [entry for entry in members(row['authority']) if entry['path'] == row['path']]
        equal = len(matched) == 1 and identify(row['path']) == row['identity'] and all(row['identity'][key] == value for key, value in matched[0]['identity'].items())
        check('author selected evidence identity/member ' + row['path'], equal)
        evidence_joins.append({'path': row['path'], 'identity': row['identity'], 'authority': row['authority'], 'matching_member': matched, 'equal': equal, 'author_stated_scope': row['scope'], 'reviewer_scope': 'Identity and current author-scope record only; no inheritance of that old actor semantic reading or deep verification.'})
    check('handed pure-old locator unchanged', identify(CAND / 'old-source-locators.json') == identify(PREP / 'old-source-locators.json'))
    report = {'actor': '/root/selected_spin_route', 'checked_utc': datetime.now(timezone.utc).isoformat(), 'kind': 'Independent current candidate/source/preparation identity verification only', 'candidate_freeze': {'path': str(candidate_path), 'identity': identify(candidate_path)}, 'own_preparation_freeze': {'path': str(preparation_path), 'identity': identify(preparation_path)}, 'candidate_header': {key: value for key, value in candidate.items() if key != 'bound_objects'}, 'candidate_bound_objects': bound, 'own_preparation_evidence': prep_evidence, 'source_joins': joins, 'author_evidence_joins': evidence_joins, 'literal_formula_labels': tags, 'complete_request_labels': requests, 'checks': checks, 'check_count': len(checks), 'differences': [row for row in checks if not row['equal']], 'mathematical_programs': 0, 'received_helper_execution_import_or_adaptation': 0, 'deep_ancestor_sets_replayed': False, 'verdict': None}
    target = BASE / 'candidate-and-source-verification.json'
    with target.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'checked_utc': report['checked_utc'], 'checks': len(checks), 'differences': report['differences'], 'identity': identify(target)}, ensure_ascii=False))
    if report['differences']:
        raise SystemExit(1)

def show(path, key, start, count):
    body = load(path)
    if key == '@header':
        print(json.dumps({k: v for k, v in body.items() if not isinstance(v, list)}, ensure_ascii=False, separators=(',', ':')))
        print(json.dumps({'list_keys': {k: len(v) for k, v in body.items() if isinstance(v, list)}}, ensure_ascii=False))
    elif isinstance(body[key], list):
        rows = body[key]
        print(json.dumps({'key': key, 'total': len(rows), 'slice': [start, min(start + count, len(rows))]}))
        for index in range(start, min(start + count, len(rows))):
            print(json.dumps({'index': index, 'value': rows[index]}, ensure_ascii=False, separators=(',', ':')))
    else:
        print(json.dumps(body[key], ensure_ascii=False, separators=(',', ':')))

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
