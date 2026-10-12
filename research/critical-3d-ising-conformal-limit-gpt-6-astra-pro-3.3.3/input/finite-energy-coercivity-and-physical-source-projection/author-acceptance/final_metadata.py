from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

# Freshly authored for this response. Metadata and literal text only.
# No received helper, imports from received files, or mathematical execution.
BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-source-response-route/fep-review-author-response'
REV = BASE / 'oct11-selected-spin-route/fep-review'
NOTE = BASE / 'oct11-selected-spin-route/fep-review-postfreeze-reading-note'
CAND = BASE / 'oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate'
PREP = BASE / 'oct11-selected-spin-route/fep-review-preparation'
FREEZE = OUT / 'acceptance-freeze.json'

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

def ident(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def stamp():
    return datetime.now(timezone.utc).isoformat()

def save_new(path, obj):
    with path.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

def check(rows, kind, label, actual, expected):
    item = {'kind': kind, 'label': str(label), 'equal': actual == expected}
    if actual != expected:
        item.update(actual=actual, expected=expected)
    rows.append(item)

def direct_guard():
    first = read_json(OUT / 'direct-intake-verification.json')
    external = {}
    checks = []
    packages = []
    for package in first['packages']:
        path = Path(package['freeze_path'])
        frozen = read_json(path)
        key = 'bindings' if package['label'] == 'note' else 'bound_files'
        current_map = {r['path']: r['identity'] for r in frozen[key]}
        old_map = {r['path']: r['identity'] for r in package['direct_objects']}
        check(checks, 'original-direct-member-map', path, current_map, old_map)
        names = sorted(str(p.relative_to(path.parent)) for p in path.parent.rglob('*') if p.is_file())
        check(checks, 'original-resident-file-set', path.parent, names, package['resident_files'])
        all_members = [dict(path=str(path), identity=package['freeze_identity'])] + package['direct_objects']
        for member in all_members:
            if member['path'] in external and external[member['path']] != member['identity']:
                raise ValueError('inconsistent old identities: ' + member['path'])
            external[member['path']] = member['identity']
        packages.append({'label': package['label'], 'freeze_path': str(path),
                         'freeze_identity': package['freeze_identity'],
                         'bound_count': len(current_map), 'resident_file_count': len(names)})
    for path, expected in sorted(external.items()):
        check(checks, 'original-unique-byte-guard', path, ident(Path(path)), expected)
    for pair in first['copies']:
        check(checks, 'resident-copy-unchanged', pair['copy'], ident(Path(pair['copy'])), pair['identity'])
    return external, checks, packages

mode = sys.argv[1]
if mode == 'verify':
    external, checks, packages = direct_guard()
    response_text = (OUT / 'formula-and-request-response.md').read_text(encoding='utf-8')
    formula_rows = re.findall(r'^\| FEP(\d+) \| (\d+)–(\d+) \|', response_text, re.M)
    block_rows = re.findall(r'^\| B(\d+) \| (\d+)–(\d+) \|', response_text, re.M)
    request_rows = re.findall(r'^\| R(\d+) \| (\d+) \|', response_text, re.M)
    check(checks, 'formula-number-inventory', 'response28', [int(r[0]) for r in formula_rows], list(range(1, 29)))
    check(checks, 'prose-block-inventory', 'response16', [int(r[0]) for r in block_rows], list(range(1, 17)))
    covered = [line for r in block_rows for line in range(int(r[1]), int(r[2]) + 1)]
    check(checks, 'continuous-main-line-coverage', 'LF1-337', covered, list(range(1, 338)))
    request_text = (CAND / 'complete-independent-review-request.md').read_text(encoding='utf-8')
    original_request_rows = [(int(m.group(1)), n) for n, line in enumerate(request_text.splitlines(), 1)
                             if (m := re.match(r'^(\d+)\. \*\*', line))]
    check(checks, 'complete-request-line-inventory', 'all10',
          [(int(a), int(b)) for a, b in request_rows], original_request_rows)
    author_text = (OUT / 'author-response.md').read_text(encoding='utf-8')
    heading_ids = [int(n) for n in re.findall(r'^### R(\d+) —', author_text, re.M)]
    check(checks, 'ten-full-response-sections', 'author-response', heading_ids, list(range(1, 11)))
    check(checks, 'unchanged-main-line-count', 'candidate main', ident(CAND / 'finite-energy-coercivity-and-original-physical-source-projection.md')['LF'], 337)
    openings = []
    for path, length in [(REV / 'opening-contact.md', 11),
                         (PREP / 'opening-contact.md', 13),
                         (CAND / 'opening-and-formation.json', 13)]:
        measured = ident(path)
        check(checks, 'separate-opening-line-count', path, measured['LF'], length)
        check(checks, 'opening-direct-binding', path, external[str(path)], measured)
        openings.append({'path': str(path), 'identity': measured})
    review_line = (REV / 'final-readback.md').read_text(encoding='utf-8').splitlines()[4]
    check(checks, 'preserved-review-readback-precision-error', 'LF5', 'opening13 LF' in review_line, True)
    prior_author = read_json(CAND / 'source-identity-and-scope.json')
    own_scope = read_json(OUT / 'author-source-scope.json')
    check(checks, 'own-source-record-count', 'author30', len(own_scope['records']), 30)
    for now, old in zip(own_scope['records'], prior_author['records']):
        actual = [now['path'], now['identity'], now['author_old_scope'], now['author_old_stage'],
                  now['personal_anchor'], now['personal_anchor_pointer'], now['role_and_credit'], now['retained_use']]
        expected = [old['path'], old['identity'], old['exact_old_actual_read_scope'], old['old_stage'],
                    old['personal_anchor'], old['personal_anchor_pointer'], old['roles'], old['current_use']]
        check(checks, 'own-source-exact-semantic-projection', now['label'], actual, expected)
    grouped = {}
    for item in checks:
        group = grouped.setdefault(item['kind'], {'checks': 0, 'differences': 0})
        group['checks'] += 1
        group['differences'] += int(not item['equal'])
    differences = [r for r in checks if not r['equal']]
    if differences:
        raise RuntimeError(json.dumps(differences, ensure_ascii=False, indent=2))
    report = {'actor': '/root/source_response_route', 'recorded_utc': stamp(),
              'kind': 'Final unchanged direct objects, source projection and literal coverage; no mathematical testing',
              'packages': packages, 'unique_external_count': len(external), 'copy_count': 18,
              'formula_rows': formula_rows, 'continuous_prose_blocks': block_rows,
              'request_rows': request_rows, 'opening_objects': openings,
              'preserved_review_readback_LF5': review_line,
              'check_count': len(checks), 'check_groups': grouped,
              'difference_count': len(differences), 'checks': checks,
              'mathematical_programs': 0, 'received_helper_execution': 0}
    save_new(OUT / 'final-verification.json', report)
    print(json.dumps({k: v for k, v in report.items() if k not in ('checks', 'opening_objects', 'preserved_review_readback_LF5')}, ensure_ascii=False, indent=2))
elif mode == 'freeze':
    if FREEZE.exists():
        raise FileExistsError(str(FREEZE))
    external, checks, packages = direct_guard()
    if any(not item['equal'] for item in checks):
        raise RuntimeError('direct guard changed before author-response freeze')
    files = sorted(p for p in OUT.rglob('*') if p.is_file())
    entries = [{'path': str(p), 'location': 'resident', 'identity': ident(p)} for p in files]
    entries.extend({'path': p, 'location': 'external', 'identity': i} for p, i in sorted(external.items()))
    freeze = {'actor': '/root/source_response_route', 'frozen_utc': stamp(),
              'kind': 'FEP-v1 complete author response to one independent review plus separate postfreeze count note',
              'author_disposition': 'Accept one complete independent PASS within stated scope; original candidate unchanged',
              'reviewer': '/root/selected_spin_route', 'independent_votes_received': 1,
              'new_independent_votes': 0, 'author_objections': 0, 'required_changes': 0,
              'mathematical_blockers': 0, 'unresolved_objections': 0, 'candidate_repairs': 0,
              'original_problem': 'OPEN', 'received_packages': packages,
              'main_author_response': {'path': str(OUT / 'author-response.md'), 'identity': ident(OUT / 'author-response.md')},
              'formula_request_response': {'path': str(OUT / 'formula-and-request-response.md'), 'identity': ident(OUT / 'formula-and-request-response.md')},
              'complete_reading_scope': 'reception-scope.md; all30 own fields in author-source-scope.json; actual final-readback.md',
              'count_note_disposition': 'Separate immutable note accepted: actual review opening11, distinct candidate/preparation openings13; no math repair or new vote',
              'current_display_clipping_count': 1, 'failed_commands': 0,
              'mathematical_programs': 0, 'received_helper_execution_import_source_adaptation': 0,
              'remote_or_old_object_writes': 0, 'root_role': 'Sole publication coordinator, zero FEP proof/repair/vote',
              'bound_count': len(entries), 'resident_bound_count': len(files), 'external_bound_count': len(external),
              'resident_files_including_freeze': sorted([str(p.relative_to(OUT)) for p in files] + [FREEZE.name]),
              'bound_files': entries}
    save_new(FREEZE, freeze)
    print(json.dumps({'frozen_utc': freeze['frozen_utc'], 'freeze_path': str(FREEZE), 'identity': ident(FREEZE),
                      'bound_count': len(entries), 'resident_bound_count': len(files), 'external_bound_count': len(external),
                      'resident_file_count': len(files) + 1, 'main': freeze['main_author_response']}, ensure_ascii=False, indent=2))
elif mode == 'postcheck':
    frozen = read_json(FREEZE)
    checks = []
    for record in frozen['bound_files']:
        check(checks, 'frozen-direct-identity', record['path'], ident(Path(record['path'])), record['identity'])
    actual = sorted(str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file())
    check(checks, 'frozen-resident-set', OUT, actual, frozen['resident_files_including_freeze'])
    errors = [c for c in checks if not c['equal']]
    print(json.dumps({'verified_utc': stamp(), 'freeze_identity': ident(FREEZE),
                      'check_count': len(checks), 'differences': errors,
                      'bound_count': frozen['bound_count'], 'resident_file_count': len(actual)}, ensure_ascii=False, indent=2))
    if errors:
        raise RuntimeError('postfreeze identity mismatch')
else:
    raise ValueError(mode)
