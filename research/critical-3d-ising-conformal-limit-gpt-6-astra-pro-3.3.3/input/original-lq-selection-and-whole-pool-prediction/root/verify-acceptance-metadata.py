"""Root-owned direct LQP acceptance metadata checks; no mathematical program or received code."""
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
ACCEPT = BASE / 'oct11-source-response-route/lqp-review-author-response'
OLD = BASE / 'oct11-source-response-route/p64-lq-prediction-intake'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []

def read(path):
    return json.loads(Path(path).read_text())

def ident(path):
    p = Path(path).resolve()
    if not p.is_relative_to(BASE) or p.is_symlink():
        raise ValueError('Path outside workspace or symlink')
    b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def flat(row, folder=BASE):
    r = {'path': row['path'], **row['identity']} if 'identity' in row else dict(row)
    p = Path(r['path'])
    r['path'] = str((p if p.is_absolute() else folder / p).resolve())
    return {k: r[k] for k in ('path',)+FIELDS}

def check(group, name, actual, expected):
    checks.append(dict(group=group, name=name, actual=actual, expected=expected, equal=actual==expected))

def check_identity(group, row, folder=BASE):
    e = flat(row, folder)
    check(group, e['path'], ident(e['path']), e)

def bindings(manifest, folder):
    rows = manifest['bound_files'] if 'bound_files' in manifest else manifest['bound_objects']
    return [flat(row, folder) for row in rows]

def pointer(obj, ptr):
    for key in ptr.strip('/').split('/'):
        key = key.replace('~1', '/').replace('~0', '~')
        obj = obj[int(key)] if isinstance(obj, list) else obj[key]
    return obj

def digest(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':')).encode()).hexdigest()

specs = [
    (AUTHOR, 'candidate-freeze.json', '3984837b559599836ad6e3d0f7c974eb850507979ac9f1769411be5e1dc05eda', 38, 15),
    (PREP, 'preparation-freeze.json', '70af141a51bea6059b2888ff3d6bc82f9c8385a3534b26b94e8116b1ef49a6ae', 60, 9),
    (REVIEW, 'review-freeze.json', '45b591c137c41b1bf4851088b543742fd62b2fe0d79be306dfe09ce3c005f2cc', 89, 12),
    (ACCEPT, 'acceptance-freeze.json', 'b26f94538aac6ce26fce56203520e2545488471e9c42e29b06ae7b50c7975656', 103, 12),
]
packages = []
prior_union = {}
all_rows = {}
for folder, name, pin, count, resident_count in specs:
    path = folder / name
    manifest = read(path)
    rows = bindings(manifest, folder)
    all_rows[str(path)] = rows
    check('freeze_pin', name, ident(path)['sha256'], pin)
    check('binding_count', name, len(rows), count)
    for row in rows:
        check_identity('direct_'+name, row)
    actual = sorted(str(p.resolve()) for p in folder.rglob('*') if p.is_file())
    expected = sorted({str(path)} | {r['path'] for r in rows if Path(r['path']).is_relative_to(folder)})
    check('resident_set', name, actual, expected)
    check('resident_count', name, len(actual), resident_count)
    packages.append(dict(manifest=str(path), identity=ident(path), bindings=len(rows), resident_files=len(actual)))
    if folder != ACCEPT:
        for row in rows+[ident(path)]:
            if row['path'] in prior_union:
                check('prior_overlap_identity', row['path'], row, prior_union[row['path']])
            prior_union[row['path']] = row

fr = read(ACCEPT / 'acceptance-freeze.json')
scope = read(ACCEPT / 'reception-scope.json')
intake = read(ACCEPT / 'intake-verification.json')
pre = read(ACCEPT / 'prefreeze-verification.json')
coverage = read(ACCEPT / 'author-response-coverage.json')
guards = {r['path']: flat(r) for r in intake['guarded_objects']}
external = {r['path']: flat(r) for r in fr['bound_files'] if r['location'] != 'resident'}
extras = {r['path']: flat(r) for r in fr['bound_files'] if r['location'] == 'external_pause_or_prior_acceptance'}
check('original_union', 'unique three-packet union', len(prior_union), 90)
check('original_union', 'guard dictionary equals three-packet union', guards, prior_union)
check('original_union', 'two explicitly declared extra anchors', len(extras), 2)
check('original_union', 'acceptance external dictionary', external, {**prior_union, **extras})
for row in guards.values():
    check_identity('guard_actual', row)
check('received_check_status', 'intake explicit check count', len(intake['checks']), 576)
check('received_check_status', 'intake all equality results', all(r['equal'] is True for r in intake['checks']), True)
check('received_check_status', 'intake differences', intake['differences'], [])
check('received_check_status', 'prefreeze differences', pre['differences'], [])
check('prefreeze', 'guard count', pre['guarded_old_objects_rehashed'], 90)
check('prefreeze', 'copied text counts', pre['coverage_source_text_exact'], [34,10,10])
for row in pre['resident_identity_snapshot']:
    check_identity('prefreeze_resident_snapshot', row)
for package in intake['packages']:
    pp = Path(package['manifest'])
    check_identity('intake_manifest', {'path':str(pp), 'identity':package['identity']})
    saved = sorted(str(Path(r).resolve()) for r in package['resolved_members'])
    check('intake_resolved_members', str(pp), saved, sorted(r['path'] for r in all_rows[str(pp)]))
check('scope_paths', '90 actual canonical objects', len(scope['canonical_objects']), 90)
check('scope_paths', 'exact guard set', sorted(r['path'] for r in scope['canonical_objects']), sorted(guards))
for row in scope['canonical_objects']:
    check_identity('scope_actual_identity', row)

author_scope = read(AUTHOR / 'source-scope.json')
review_scope = read(REVIEW / 'source-object-reading.json')
prep_scope = read(PREP / 'source-reading-records.json')
old_manifest = read(OLD / 'intake-freeze.json')
old_rows = bindings(old_manifest, OLD)
relations = intake['source_relations']
check('source_relation', '19 complete direct relationships', len(relations), 19)
for n, row in enumerate(relations):
    current = author_scope['source_records'][n]
    rel = review_scope['direct_source_relations'][n]
    prior = pointer(read(current['personal_anchor_path']), current['personal_anchor_pointer'])
    prepared = pointer(prep_scope, rel['own_preparation_pointer'])
    saved_scope = next(r for r in scope['canonical_objects'] if r['path']==row['path'])
    check('source_own_record', row['label'], row['own_full_old_record'], current)
    check('source_reviewer_record', row['label'], row['reviewer_relation'], rel)
    check('source_current_identity', row['label'], flat(current['identity']), flat(row))
    check('source_prior_digest', row['label'], digest(prior), row['own_prior_record_digest'])
    check('source_prepared_digest', row['label'], digest(prepared), row['reviewer_prepared_record_digest'])
    check('source_old_member', row['label'], old_rows[row['old_member_index']], flat(row))
    check('scope_current_digest', row['label'], digest(current), saved_scope['own_author_scope_record_digest'])
    check('scope_prior_projection', row['label'], current['prior_record_projection_without_identity'], saved_scope['complete_old_scope'])
    check('scope_prior_pointer', row['label'], current['personal_anchor_pointer'], saved_scope['original_personal_pointer'])
    check('scope_current_use', row['label'], current['current_use'], saved_scope['current_LQP_use'])

candidate_fr = read(AUTHOR / 'candidate-freeze.json')
main_path = Path(candidate_fr['main']['path'])
main_lines = main_path.read_text().splitlines()
review_text = (REVIEW / 'formula-and-request-coverage.md').read_text()
request_text = Path(candidate_fr['complete_request']['path']).read_text()
answer_text = (ACCEPT / 'author-response.md').read_text()
check_identity('main_pin', {'path':str(main_path),'identity':coverage['main_identity']})
check_identity('review_pin', {'path':str(REVIEW/'complete-independent-review.md'),'identity':coverage['review_identity']})
check('coverage', 'tag order', [r['tag'] for r in coverage['formula_responses']], candidate_fr['formula_tags_in_text_order'])
for row in coverage['formula_responses']:
    tag, line = row['tag'], row['main_tag_LF']
    check('literal_tag', tag, '\\tag{'+tag+'}' in main_lines[line-1], True)
    check('copied_review_check', tag, row['review_check'] in review_text, True)
blocks = coverage['continuous_main_blocks']
check('coverage', '22 contiguous main blocks', len(blocks), 22)
check('coverage', 'all 362 main lines', [n for r in blocks for n in range(r['LF'][0],r['LF'][1]+1)], list(range(1,363)))
for row in blocks:
    check('copied_block_scope', row['block'], row['review_scope'] in review_text, True)
check('coverage', 'ten original groups', [r['group'] for r in coverage['request_responses']], list(range(1,11)))
for row in coverage['request_responses']:
    label = str(row['group'])
    check('copied_original_request', label, row['full_original_request'] in request_text, True)
    check('copied_reviewer_answer', label, row['full_reviewer_answer'] in review_text, True)
    normalized = row['author_answer']['text'].replace('\\\\', '\\')
    check('own_author_answer', label, normalized in answer_text, True)
for key in ['author_objections','candidate_edits','proof_repairs','new_independent_votes']:
    check('acceptance_disposition', key, coverage[key], 0)
check('root_prior_pin', 'root complete review verification', ident(OUT/'review-verification.json')['sha256'],
      '3fac3871a5f11e9fb1381c81b8c7797283742240ce34348063d4cc6d0351030e')
check('root_prior_pin', 'root candidate/preparation verification', ident(OUT/'intake-verification.json')['sha256'],
      '5939e804378c100ebab659e629409fedaf05c0764dbb665736cb38ce34504207')
for row in extras.values():
    check_identity('extra_anchor', row)
check('acceptance_pin', 'main identity', ident(ACCEPT/'author-response.md')['sha256'],
      '69d59c20ed2c19b68887006335ea5f45a71a4f15390b18db6245555f22059355')
check('acceptance_chronology', 'review freeze before acceptance', read(REVIEW/'review-freeze.json')['frozen_utc'] < fr['frozen_utc'], True)

result = dict(actor='/root', verified_utc=datetime.now(timezone.utc).isoformat(),
              kind='Root direct LQP full acceptance reception metadata; analytic disposition recorded separately',
              packages=packages, checks_count=len(checks), group_counts=dict(Counter(r['group'] for r in checks)),
              differences=[r for r in checks if not r['equal']], checks=checks,
              extras=list(extras.values()), original_union_count=len(prior_union),
              acceptance_external_count=len(external), canonical_scope_count=90, source_relations=19,
              literal_tags=34, continuous_blocks=22, request_groups=10,
              received_check_count_not_inherited=576, mathematical_programs=0,
              received_helpers_executed_imported_sourced=0, new_independent_votes=0,
              root_acceptance_display_clips_recovered=1,
              source_scope='All90 canonical semantic records read; old own/current/reviewer relationships rechecked at19 direct records. Two extra anchors remain history/identity only. No full ancestor replay or new proof reading from byte access.',
              original_problem='OPEN')
target = OUT / 'acceptance-verification.json'
with target.open('x') as stream:
    stream.write(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(checks=len(checks), differences=len(result['differences']), result=ident(target)), ensure_ascii=False))
if result['differences']:
    raise SystemExit(1)

