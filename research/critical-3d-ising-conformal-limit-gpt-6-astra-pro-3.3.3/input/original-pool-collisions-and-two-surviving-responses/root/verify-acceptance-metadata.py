from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import re

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-root-continuation/pcr-root-intake'
ACCEPT = BASE / 'oct11-source-response-route/pcr-review-author-response'
AUTHOR = BASE / 'oct11-source-response-route/qpf-geometric-response-route'
REVIEW = BASE / 'oct11-main-frontier-audit/pcr-review'
PREP = BASE / 'oct11-main-frontier-audit/pcr-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []

def read(path):
    return json.loads(Path(path).read_text())

def identity(path):
    p = Path(path)
    b = p.read_bytes()
    b.decode('utf-8', errors='strict')
    return {'path': str(p), 'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def check(group, label, ok, **evidence):
    checks.append({'group': group, 'label': label, 'equal': bool(ok), **evidence})

def flat(row, folder=BASE):
    r = {'path': row['path'], **row['identity']} if 'identity' in row else dict(row)
    p = Path(r['path'])
    p = p if p.is_absolute() else folder / p
    assert p.is_relative_to(BASE) and not p.is_symlink(), str(p)
    return {'path': str(p), **{k: r[k] for k in FIELDS}}

def verify(group, row, folder=BASE):
    expected = flat(row, folder)
    actual = identity(expected['path'])
    check(group, expected['path'], actual == expected, actual=actual)
    return actual

def members(path):
    p = Path(path)
    f = read(p)
    rows = f['bound_files'] if 'bound_files' in f else f['bound_objects']
    out = {}
    for row in rows:
        rec = flat(row, p.parent)
        assert rec['path'] not in out, rec['path']
        out[rec['path']] = rec
    return out

def actual_files(folder):
    return sorted(str(p) for p in folder.rglob('*') if p.is_file())

freeze_path = ACCEPT / 'acceptance-freeze.json'
freeze = read(freeze_path)
check('pin', 'acceptance freeze', identity(freeze_path)['sha256'] ==
      'a9c2242a7c8c6d7c3c24401610019d1eec014dccb3e502fb416ea14968691cc1')
check('pin', 'root completed review verification', identity(OUT / 'review-verification.json')['sha256'] ==
      '4e3730451473be7b228dd1391a08ff086ff3d9fb61087f2f37483464e8a8fe5c')
accept_members = members(freeze_path)
check('count', 'acceptance bindings', len(accept_members) == 140, actual=len(accept_members))
for row in accept_members.values():
    verify('acceptance_binding', row)
expected_accept_files = sorted({str(freeze_path)} | {p for p in accept_members if Path(p).is_relative_to(ACCEPT)})
check('fileset', 'acceptance exact resident set', actual_files(ACCEPT) == expected_accept_files,
      actual=actual_files(ACCEPT), expected=expected_accept_files)
check('count', 'acceptance resident files', len(actual_files(ACCEPT)) == 12)
for key in ('main_response', 'readback'):
    verify('acceptance_header_identity', freeze[key])

intake = read(ACCEPT / 'review-intake-verification.json')
specs = {
    'review': ('c4c6452b1ce5f565124fcebef498855b29536934c94db4097b99a6554bdf69b8', 81, 36),
    'original_candidate': ('320862619ac0a8f44915dab2ffbc4772a7d2ac98978785ad9c646f800a5a951c', 41, 20),
    'author_source_checkpoint': ('076e16918c90654bd07d5b802f7ead3eb1174790ec5a09994d27be055c8d846c', 28, 6),
    'independent_preparation': ('586ceeebf2d114c89e63cad56c19d4451ee2c699b63163e75bd990c0e46e953a', 71, 20),
}
external = {}
manifest_sets = {}
for received in intake['manifests']:
    label = received['label']
    digest, count, file_count = specs[label]
    path = Path(received['path'])
    verify('direct_manifest', received)
    check('direct_manifest_pin', label, identity(path)['sha256'] == digest)
    direct = members(path)
    manifest_sets[label] = direct
    recorded = {r['path']: flat(r) for r in received['direct_bindings']}
    check('direct_manifest_record', label, direct == recorded)
    check('direct_manifest_count', label, len(direct) == count == received['binding_count'])
    check('direct_manifest_flags', label, all(r['matched'] is True for r in received['direct_bindings']))
    for row in direct.values():
        verify(label + '_binding', row)
    expected = sorted({str(path)} | {p for p in direct if Path(p).is_relative_to(path.parent)})
    actual = actual_files(path.parent)
    check('fileset', label, actual == expected, actual=actual)
    check('fileset_record', label, actual == sorted(str(path.parent / p) for p in received['files_including_freeze']))
    check('count', label + ' files', len(actual) == file_count)
    external.update(direct)
    external[str(path)] = identity(path)
check('count', 'four direct memberships with duplicates', sum(len(s) for s in manifest_sets.values()) == 221)
check('count', 'distinct four-manifest external union', len(external) == 127, actual=len(external))
precheck = read(ACCEPT / 'prefreeze-response-verification.json')
pause_root = BASE / 'oct11-source-response-route/original-positive-response-route/pause-for-pcr-review'
pause_pins = {
    str(pause_root / 'pause-checkpoint.md'): '42007a4e6897079e742ffe8030c6a422e33303866f364b6e4bab18e038fb7f16',
    str(pause_root / 'pause-freeze.json'): '6b5ba9e113088725ecf4e053623b0dbb226bb63d29138ca63422f6392a2d35a7',
}
additional = [r for r in precheck['external_objects'] if r['path'] not in external]
check('pause_scope', 'exact two additional pause objects', sorted(r['path'] for r in additional) == sorted(pause_pins))
for row in additional:
    rec = verify('pause_identity', row)
    check('pause_pin', row['path'], rec['sha256'] == pause_pins[row['path']])
    external[row['path']] = rec
check('count', 'distinct external union including separate pause evidence', len(external) == 129, actual=len(external))
frozen_external = {r['path']: flat(r) for r in freeze['bound_objects'] if r['residency'] == 'external'}
check('external_union', 'acceptance frozen direct union and two pause objects', external == frozen_external)
check('external_union', 'prefreeze direct union and two pause objects', external == {r['path']: flat(r) for r in precheck['external_objects']})
for row in precheck['resident_before_final_readback']:
    verify('prefreeze_resident', row)
check('count', 'prefreeze resident snapshots', len(precheck['resident_before_final_readback']) == 9)

for row in intake['exact_candidate_copies']:
    original = verify('original_copy_source', {'path': row['original_path'], 'identity': row['identity']})
    copy = verify('candidate_copy', {'path': row['copy'], 'identity': row['identity']})
    check('copy_bytes', row['copy'], Path(original['path']).read_bytes() == Path(copy['path']).read_bytes() and row['matched'] is True)
check('count', 'exact original/copy pairs', len(intake['exact_candidate_copies']) == 20)
prep_scope = read(PREP / 'source-reading-coverage.json')
prepared = {r['record']: r for r in prep_scope['records']}
for row in intake['old_source_preparation_joins']:
    verify('old_source', row)
    prior = prepared[row['preparation_record']]
    check('preparation_join', row['label'], flat(row) == flat(prior) and row['matched'] is True and
          row['reading_of_other_actor_inherited'] is False)
check('count', 'source/preparation joins', len(intake['old_source_preparation_joins']) == 19)
for row in intake['direct_old_authorities']:
    verify('old_authority', row)
check('count', 'old authorities', len(intake['direct_old_authorities']) == 3)

scope = read(ACCEPT / 'reception-scope.json')
for name, folder, count in [('review_resident_records', REVIEW, 36),
                            ('independent_preparation_resident_records', PREP, 20)]:
    records = scope[name]
    check('scope_set', name, sorted(r['path'] for r in records) == actual_files(folder) and len(records) == count)
    for row in records:
        verify('scope_identity', row)
        check('scope_actor', row['path'], row['other_actor_reading_inherited'] is False)
own_scope_path = AUTHOR / 'source-preparation/source-scope.json'
verify('author_anchor', {'path': str(own_scope_path), 'identity': scope['own_author_source_scope_identity']})
own_sources = {r['identity']['path']: r for r in read(own_scope_path)['source_objects']}
check('scope_set', 'author own nineteen sources', sorted(r['path'] for r in scope['own_old_source_records']) == sorted(own_sources))
for row in scope['own_old_source_records']:
    source = own_sources[row['path']]
    verify('own_source', row)
    check('own_source_anchor', row['path'], flat(row) == flat(source['identity']) and
          row['author_personal_full_reading_anchor'] == str(own_scope_path) and row['author_prior_full_reading_retained'] is True)

coverage = read(ACCEPT / 'author-response-coverage.json')
review_coverage = read(REVIEW / 'formula-prose-request-coverage.json')
verify('coverage_anchor', coverage['review_coverage'])
verify('coverage_anchor', coverage['main'])
main_lines = Path(coverage['main']['path']).read_text().splitlines()
for response, reviewed, literal in zip(coverage['formula_responses'], review_coverage['formulas'], intake['literal_formula_checks'], strict=True):
    tag = reviewed['tag']
    start, end = reviewed['start_LF'], reviewed['end_LF']
    check('formula_response', tag, response['tag'] == tag == literal['tag'] and response['main_LF'] == [start, end] and
          response['review_analysis'] == reviewed['independent_analysis'] and response['objection'] is None and response['candidate_change'] is False)
    check('literal_formula', tag, '\n'.join(main_lines[start-1:end]) == reviewed['actual_display'] and literal['literal_match'] is True)
check('count', 'formula responses', len(coverage['formula_responses']) == 27)
for response, reviewed in zip(coverage['complete_prose_blocks'], review_coverage['continuous_prose_blocks'], strict=True):
    check('complete_prose_response', response['section'], {k: response[k] for k in reviewed} == reviewed)
covered = [n for r in coverage['complete_prose_blocks'] for n in range(r['start_LF'], r['end_LF'] + 1)]
check('complete_main_coverage', 'all numbered and unnumbered LF', covered == list(range(1, 311)))
check('count', 'continuous prose blocks', len(coverage['complete_prose_blocks']) == 10)
request_path = Path(read(AUTHOR / 'candidate-freeze.json')['complete_review_request']['path'])
requests = {int(n): s for n, s in re.findall(r'^(\d+)\. (.*)$', request_path.read_text(), re.MULTILINE)}
for response, reviewed, literal in zip(coverage['complete_request_responses'], review_coverage['complete_requests'], intake['complete_request_checks'], strict=True):
    group = response['group']
    check('complete_request_response', str(group), group == reviewed['group'] == literal['group'] and
          response['complete_original_request'] == reviewed['full_request'] == requests[group] and
          response['complete_reviewer_response'] == reviewed['independent_response'] and literal['literal_match'] is True)
check('count', 'complete request responses', len(coverage['complete_request_responses']) == 10)
check('acceptance_scope', 'no author objections, candidate changes or new votes', coverage['author_objections'] ==
      coverage['candidate_changes'] == coverage['new_independent_votes'] == 0 and freeze['original_candidate_unchanged'] is True)
check('chronology', 'initial reception before completed acceptance', intake['verified_utc'] < precheck['verified_utc'] < freeze['frozen_utc'])
check('received_counts', 'guard counts unchanged between precheck and freeze', precheck['guard_counts'] == freeze['guard_counts'])

result = {'actor': '/root', 'verified_utc': datetime.now(timezone.utc).isoformat(),
          'kind': 'Root self-written metadata-only complete PCR author response reception',
          'checks_count': len(checks), 'group_counts': dict(Counter(r['group'] for r in checks)),
          'differences': [r for r in checks if not r['equal']], 'checks': checks,
          'mathematical_programs': 0, 'received_helpers_executed_imported_sourced': 0,
          'new_independent_votes': 0, 'original_problem': 'OPEN',
          'recovered_root_verifier_failure': 'Initial run 1b8393 omitted two explicitly declared separate exploration-pause objects when building the expected external union. The four direct manifests have 127 unique objects; the pause prose and freeze make 129. Initial source and 755-check/three-flag result are preserved; all actual identity checks had passed. No candidate, review, response or pause object changed.',
          'scope': 'All 140 acceptance and 221 four-manifest bindings including duplicates, exact five resident sets, distinct 127 direct objects plus two declared pause objects, nine prefreeze residents, twenty exact copies, nineteen source/preparation and author-history joins, seventy-five semantic record identities, twenty-seven formula responses, ten complete prose and request responses. No program determines mathematical correctness.'}
target = OUT / 'acceptance-verification.json'
with target.open('x') as stream:
    stream.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'checks': len(checks), 'differences': len(result['differences']), 'result': identity(target)}, ensure_ascii=False))
if result['differences']:
    raise SystemExit(1)
