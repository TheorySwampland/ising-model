from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import re

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-root-continuation/lqp-root-intake'
AUTHOR = BASE / 'oct11-source-response-route/lq-original-pool-prediction-route'
PREP = BASE / 'oct11-selected-spin-route/lq-pool-review-preparation'
REVIEW = BASE / 'oct11-selected-spin-route/lqp-review'
OLD = BASE / 'oct11-source-response-route/p64-lq-prediction-intake'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []

def read(path):
    return json.loads(Path(path).read_text())

def identity(path):
    p = Path(path)
    b = p.read_bytes()
    return {'path': str(p), 'bytes': len(b), 'LF': b.count(b'\n'),
            'CR': b.count(b'\r'), 'final_LF': b.endswith(b'\n'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def check(group, label, actual, expected):
    checks.append({'group': group, 'label': label, 'actual': actual,
                   'expected': expected, 'equal': actual == expected})

def flat(row, folder):
    r = {'path': row['path'], **row['identity']} if 'identity' in row else dict(row)
    p = Path(r['path'])
    r['path'] = str(p if p.is_absolute() else folder / p)
    return {k: r[k] for k in ('path',) + FIELDS}

def check_identity(group, row, folder=BASE):
    expected = flat(row, folder)
    check(group, expected['path'], identity(expected['path']), expected)

def bindings(manifest, folder):
    key = 'bound_files' if 'bound_files' in manifest else 'bound_objects'
    return [flat(row, folder) for row in manifest[key]]

def pointer(obj, ptr):
    for key in ptr.strip('/').split('/'):
        key = key.replace('~1', '/').replace('~0', '~')
        obj = obj[int(key)] if isinstance(obj, list) else obj[key]
    return obj

def canonical_digest(value):
    b = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    return hashlib.sha256(b).hexdigest()

specs = [
    (AUTHOR, 'candidate-freeze.json', '3984837b559599836ad6e3d0f7c974eb850507979ac9f1769411be5e1dc05eda', 38, 15),
    (PREP, 'preparation-freeze.json', '70af141a51bea6059b2888ff3d6bc82f9c8385a3534b26b94e8116b1ef49a6ae', 60, 9),
    (REVIEW, 'review-freeze.json', '45b591c137c41b1bf4851088b543742fd62b2fe0d79be306dfe09ce3c005f2cc', 89, 12),
]
all_bindings = {}
for folder, name, digest, count, files in specs:
    path = folder / name
    manifest = read(path)
    rows = bindings(manifest, folder)
    all_bindings[name] = rows
    check('freeze_pin', name, identity(path)['sha256'], digest)
    check('binding_count', name, len(rows), count)
    for row in rows:
        check_identity(name, row)
    actual = sorted(str(p) for p in folder.rglob('*') if p.is_file())
    expected = sorted({str(path)} | {r['path'] for r in rows if Path(r['path']).is_relative_to(folder)})
    check('resident_set', name, actual, expected)
    check('resident_count', name, len(actual), files)

check('root_prior', 'completed root candidate/preparation verification',
      identity(OUT / 'intake-verification.json')['sha256'],
      '5939e804378c100ebab659e629409fedaf05c0764dbb665736cb38ce34504207')
review_freeze = read(REVIEW / 'review-freeze.json')
candidate_freeze = read(AUTHOR / 'candidate-freeze.json')
prep_freeze = read(PREP / 'preparation-freeze.json')
initial = read(REVIEW / 'initial-identity-verification.json')
verification = read(REVIEW / 'metadata-verification.json')
initial_guards = {r['path']: flat(r, BASE) for r in initial['guarded_objects']}
final_guards = {r['path']: flat(r, BASE) for r in verification['guarded_objects']}
external = {r['path']: flat(r, REVIEW) for r in review_freeze['bound_objects']
            if r['location'] == 'external_immutable'}
check('guard_count', 'initial unique', len(initial_guards), 78)
check('guard_count', 'final unique', len(final_guards), 78)
check('guard_relation', 'initial/final exact dictionaries', final_guards, initial_guards)
check('guard_relation', 'freeze external dictionary', external, final_guards)
for row in final_guards.values():
    check_identity('actual_guard', row)
for label, obj, expected in [('initial', initial, 102), ('final', verification, 420)]:
    check('received_checks', label + ' count', len(obj['checks']), expected)
    check('received_checks', label + ' all explicit equal', all(r['equal'] is True for r in obj['checks']), True)
    check('received_checks', label + ' reported differences', obj['summary']['differences'], 0)
check('received_checks', 'reported final group counts', dict(Counter(r['group'] for r in verification['checks'])),
      verification['summary']['group_counts'])

scope = read(REVIEW / 'source-object-reading.json')
author_scope = read(AUTHOR / 'source-scope.json')
prep_scope = read(PREP / 'source-reading-records.json')
old_bindings = {r['path']: r for r in bindings(read(OLD / 'intake-freeze.json'), OLD)}
check('reading_objects', 'exact number', len(scope['records']), 39)
expected_sources = {r['path'] for r in all_bindings['candidate-freeze.json']} | {str(AUTHOR / 'candidate-freeze.json')}
check('reading_objects', 'exact candidate object set', sorted(r['path'] for r in scope['records']), sorted(expected_sources))
for row in scope['records']:
    check_identity('reading_object_identity', row)
relations = scope['direct_source_relations']
embedded = {r['path']: r['source_relation'] for r in scope['records'] if 'source_relation' in r}
check('source_relation', 'separate and embedded entire records', {r['path']: r for r in relations}, embedded)
check('source_relation', 'record count', len(relations), 19)
for n, rel in enumerate(relations):
    name = rel['label']
    current = pointer(author_scope, rel['author_scope_pointer'])
    check('source_author_order', name, current, author_scope['source_records'][n])
    prior = pointer(read(current['personal_anchor_path']), rel['author_old_anchor_pointer'])
    prepared = pointer(prep_scope, rel['own_preparation_pointer'])
    rec = flat(rel, BASE)
    check('source_current_identity', name, flat(current['identity'], BASE), rec)
    check('source_prior_identity', name, flat(prior['identity'], BASE), rec)
    check('source_preparation_identity', name, flat(prepared, BASE), rec)
    check('source_old_member', name, old_bindings[rec['path']], rec)
    check('source_prior_pointer', name, rel['author_old_anchor_pointer'], current['personal_anchor_pointer'])
    check('source_prior_digest', name, canonical_digest(prior), rel['author_prior_record_sha256'])
    check('source_author_digest', name, rel['author_prior_record_sha256'], current['personal_anchor_record_sha256'])
    check('source_prior_projection', name, {k: v for k, v in prior.items() if k != 'identity'},
          current['prior_record_projection_without_identity'])
    check('source_preparation_digest', name, canonical_digest(prepared), rel['own_preparation_record_sha256'])
    check('source_preparation_category', name, prepared['reading_category'], rel['own_preparation_reading_category'])
    check('source_preparation_reading', name, prepared['actual_reading'], rel['own_preparation_actual_reading'])
    check('source_preparation_scope', name, prepared['semantic_scope'], rel['own_preparation_semantic_scope'])
    check('source_current_use', name, current['current_use'], rel['author_current_use_read_as_claim'])
for row in author_scope['old_source_anchors']:
    check_identity('old_anchor', row)
for row in author_scope['old_provenance_records']:
    rec = flat(row['identity'], BASE)
    check_identity('old_provenance', rec)
    check('old_provenance_member', rec['path'], old_bindings[rec['path']], rec)

main_path = Path(candidate_freeze['main']['path'])
main = main_path.read_text()
coverage = (REVIEW / 'formula-and-request-coverage.md').read_text()
formula_rows = re.findall(r'^### (LQP\d+) — LF(\d+)$', coverage, re.MULTILINE)
check('document_coverage', 'formula order', [r[0] for r in formula_rows], candidate_freeze['formula_tags_in_text_order'])
for tag, line in formula_rows:
    check('literal_formula_location', tag, '\\tag{' + tag + '}' in main.splitlines()[int(line) - 1], True)
blocks = [(int(a), int(b)) for a, b in re.findall(r'^\| B\d+ \| (\d+)–(\d+) \|', coverage, re.MULTILINE)]
check('document_coverage', 'continuous block count', len(blocks), 22)
covered = [n for a, b in blocks for n in range(a, b + 1)]
check('document_coverage', 'complete contiguous main', covered, list(range(1, 363)))
check('document_coverage', 'actual main LF', identity(main_path)['LF'], 362)
request = Path(candidate_freeze['complete_request']['path']).read_text()
check('document_coverage', 'original request numbering', re.findall(r'^(\d+)\. ', request, re.MULTILINE), [str(n) for n in range(1, 11)])
check('document_coverage', 'review response numbering', re.findall(r'^(\d+)\. ', coverage, re.MULTILINE), [str(n) for n in range(1, 11)])
check('manifest_relation', 'candidate freeze pin', review_freeze['candidate_freeze_sha256'], identity(AUTHOR / 'candidate-freeze.json')['sha256'])
check('manifest_relation', 'candidate main pin', review_freeze['candidate_main_sha256'], identity(main_path)['sha256'])
check('manifest_relation', 'preparation freeze pin', review_freeze['prior_preparation_freeze_sha256'], identity(PREP / 'preparation-freeze.json')['sha256'])
opening = read(REVIEW / 'opening-contact.json')
check('chronology', 'preparation before review opening before review freeze',
      prep_freeze['frozen_utc'] < opening['directory_created_utc'] < review_freeze['frozen_utc'], True)

result = {'actor': '/root', 'verified_utc': datetime.now(timezone.utc).isoformat(),
          'kind': 'Root self-written metadata-only LQP complete review reception; no program-derived mathematical verdict',
          'checks_count': len(checks), 'group_counts': dict(Counter(r['group'] for r in checks)),
          'differences': [r for r in checks if not r['equal']], 'checks': checks,
          'mathematical_programs': 0, 'received_helper_execution_import_source': 0,
          'new_independent_votes': 0,
          'current_root_review_phase_incidents': [{'kind': 'read-only missing guessed filename',
              'chunk': 'b4e4d5', 'exit_code': 1, 'missing': 'lq-pool-review-preparation/source-reading-coverage.json',
              'recovery': 'rg actual inventory 8e75f9; actual source-reading-records.json fully received'}],
          'scope': 'Direct three frozen manifests and exact sets; both guard ledgers; all 39 candidate object identities; all 19 direct source record, historical projection and same-reader preparation joins; three old provenance memberships; literal tags and complete document/request coverage. Mathematical and semantic reading is a separate root reception record.'}
target = OUT / 'review-verification.json'
with target.open('x') as stream:
    stream.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'checks': len(checks), 'differences': len(result['differences']), 'result': identity(target)}, ensure_ascii=False))
if result['differences']:
    raise SystemExit(1)
