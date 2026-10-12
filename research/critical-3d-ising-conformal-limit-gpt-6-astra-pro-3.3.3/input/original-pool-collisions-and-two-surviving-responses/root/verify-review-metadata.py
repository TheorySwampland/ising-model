"""Root-written exact PCR review reception metadata only; no received code runs."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

W = Path('/workspace/scratch/028fc82c1e64')
D = W/'oct11-main-frontier-audit/pcr-review'
A = W/'oct11-source-response-route/qpf-geometric-response-route'
P = W/'oct11-main-frontier-audit/pcr-review-preparation'
O = W/'oct11-root-continuation/pcr-root-intake'
K = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []

def data(path):
    return json.loads(Path(path).read_bytes())

def ident(path):
    b = Path(path).read_bytes()
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def check(ok, label, **detail):
    assert ok, label
    checks.append(dict(label=label, **detail))

def verify(row, label, path=None):
    p = Path(path or row['path']).resolve()
    check(p.is_relative_to(W) and not p.is_symlink(), label+' path scope', path=str(p))
    expected = row.get('identity', row)
    actual = ident(p)
    check(all(actual[k] == expected[k] for k in K), label+' exact bytes', path=str(p), identity=actual)
    return actual

def member_index(freeze, base):
    out = {}
    for row in freeze.get('bound_objects', freeze.get('bound_files', [])):
        p = Path(row['path'])
        p = p.resolve() if p.is_absolute() else (base/p).resolve()
        assert str(p) not in out, str(p)
        out[str(p)] = row.get('identity', row)
    return out

def member_equal(row, members, label, path=None):
    p = str(Path(path or row['path']).resolve())
    i = row.get('identity', row)
    check(p in members and all(members[p][k] == i[k] for k in K), label, path=p)

rf = data(D/'review-freeze.json')
af = data(A/'candidate-freeze.json')
pf = data(P/'preparation-freeze.json')
sf = data(A/'source-preparation/preparation-freeze.json')
pins = [
    (D/'review-freeze.json', 'c4c6452b1ce5f565124fcebef498855b29536934c94db4097b99a6554bdf69b8'),
    (A/'candidate-freeze.json', '320862619ac0a8f44915dab2ffbc4772a7d2ac98978785ad9c646f800a5a951c'),
    (P/'preparation-freeze.json', '586ceeebf2d114c89e63cad56c19d4451ee2c699b63163e75bd990c0e46e953a'),
    (A/'source-preparation/preparation-freeze.json', '076e16918c90654bd07d5b802f7ead3eb1174790ec5a09994d27be055c8d846c')
]
for path, sha in pins:
    check(ident(path)['sha256'] == sha, 'formal freeze SHA pin', path=str(path), sha256=sha)
check(len(rf['bound_objects']) == rf['bound_count'] == 81, 'review binding count')
for row in rf['bound_objects']:
    verify(row, 'review direct binding')
actual_files = sorted(str(p.relative_to(D)) for p in D.rglob('*') if p.is_file())
check(actual_files == sorted(rf['resident_relative_paths_including_freeze']) and len(actual_files) == 36,
      'review exact resident file set', files=actual_files)
check(sum(r['residency'] == 'resident' for r in rf['bound_objects']) == 35 and
      sum(r['residency'] == 'external' for r in rf['bound_objects']) == 46, 'review residency counts')
for key in ('main_review', 'candidate_freeze', 'own_preparation_freeze'):
    verify(rf[key], 'review named '+key)
for f, base, total, count, files_key, freeze_name in [
    (af, A, 41, 20, 'resident_relative_paths_including_freeze', 'candidate-freeze.json'),
    (sf, A/'source-preparation', 28, 6, 'resident_files_including_freeze', 'preparation-freeze.json')
]:
    check(len(f['bound_objects']) == total, 'author direct binding count', directory=str(base))
    for row in f['bound_objects']:
        verify(row, 'author direct binding')
    actual = sorted(str(p.relative_to(base)) for p in base.rglob('*') if p.is_file())
    check(actual == sorted(f[files_key]) and len(actual) == count, 'author exact resident set',
          directory=str(base), files=actual)
    check(freeze_name in actual, 'author freeze resident')
am = member_index(af, A)
pm = member_index(pf, P)
intake = data(D/'candidate-intake-verification.json')
meta = data(D/'received-metadata-verification.json')
objs = data(D/'source-and-object-coverage.json')
coverage = data(D/'formula-prose-request-coverage.json')
own_records = data(P/'source-reading-coverage.json')['records']
author_scope = data(A/'source-preparation/source-scope.json')
check(len(intake['candidate_bindings']) == 41, 'reviewer candidate intake count')
for row in intake['candidate_bindings']:
    member_equal(row, am, 'reviewer candidate identity joins original freeze')
check(intake['candidate_resident_files'] == sorted(af['resident_relative_paths_including_freeze']),
      'reviewer candidate resident record')
check(len(intake['exact_candidate_copies']) == 20, 'reviewer exact copy count')
for row in intake['exact_candidate_copies']:
    verify(row, 'reviewer received candidate copy', path=row['copy'])
    check(Path(row['source']).read_bytes() == Path(row['copy']).read_bytes(),
          'received copy equals original full body', source=row['source'], copy=row['copy'])
check(len(intake['own_selected_preparation_evidence']) == 3, 'reviewer selected preparation evidence count')
for row in intake['own_selected_preparation_evidence']:
    verify(row, 'reviewer own evidence')
    member_equal(row, pm, 'reviewer own evidence exact preparation member')
check(len(meta['checkpoint_bindings']) == 28, 'reviewer source checkpoint count')
for row in meta['checkpoint_bindings']:
    member_equal(row, am, 'reviewer source checkpoint candidate membership')
    check(row['candidate_member_equal'] is True, 'reviewer recorded checkpoint member flag')
check(meta['checkpoint_resident_files'] == sorted(sf['resident_files_including_freeze']),
      'reviewer source checkpoint exact file list')
check(len(objs['candidate_objects']) == 20, 'source coverage complete candidate count')
for row in objs['candidate_objects']:
    verify(row, 'source coverage candidate', path=row['original_path'])
    check(Path(row['received_copy']).read_bytes() == Path(row['original_path']).read_bytes() and
          str(Path(row['original_path']).relative_to(A)) == row['relative_path'] and
          row['received_helper_execution'] is False, 'source coverage candidate exact copy and role')
check(len(own_records) == len(objs['old_sources']) == len(intake['same_person_old_source_joins']) ==
      len(meta['author_source_to_own_preparation_joins']) == len(author_scope['source_objects']) == 19,
      'nineteen exact same-person source joins')
authorities = {}
for row in objs['old_authorities']:
    verify(row, 'old direct authority')
    authorities[row['path']] = member_index(data(row['path']), Path(row['path']).parent)
check(len(authorities) == 3, 'three selected old authorities only')
for i, (prior, obj, join, join2, original) in enumerate(zip(
        own_records, objs['old_sources'], intake['same_person_old_source_joins'],
        meta['author_source_to_own_preparation_joins'], author_scope['source_objects']), 1):
    verify(obj, 'covered old source')
    check(prior['record'] == obj['own_preparation_record'] == join['prior_reading_record'] ==
          join2['own_prior_record'] == i, 'same-person preparation record number', record=i)
    check(prior['path'] == obj['path'] == join['path'] == join2['path'] ==
          original['identity']['path'], 'same-person source exact path', record=i)
    check(all(prior['identity'][k] == obj['identity'][k] == join['identity'][k] ==
              original['identity'][k] for k in K), 'same-person source exact identities', record=i)
    check(prior['label_as_received'] == obj['label'] == join['label'] ==
          join2['source_name'] == original['name'], 'same-person source labels', record=i)
    check(obj['own_preparation_evidence'] == str(P/'source-reading-coverage.json') and
          prior['same_actor_complete_body_understanding'] is True and
          obj['prior_complete_same_person_reading'] is True and join['same_person_preparation_join'] is True and
          join2['exact_identity_equal'] is True and join2['author_reading_not_inherited'] is True,
          'actual declared same-person reading relation', record=i)
    authority = obj['old_authority']
    check(authority == join['old_direct_authority'] == original['own_direct_authority'],
          'same selected source authority path', record=i)
    member_equal(obj, authorities[authority], 'old selected direct source member')
verify(coverage['candidate_main'], 'coverage candidate main')
verify(coverage['review_main'], 'coverage review main', path=rf['main_review']['path'])
main = Path(coverage['candidate_main']['path']).read_text()
lines = main.splitlines()
check(len(lines) == 310 and re.findall(r'\\tag\{(PCR\d+)\}', main) ==
      ['PCR'+str(i) for i in range(1, 28)], 'actual candidate 310 lines and 27 ordered formula tags')
check(len(coverage['formulas']) == len(meta['literal_formulas']) == 27, 'review full formula count')
for i, (row, literal) in enumerate(zip(coverage['formulas'], meta['literal_formulas']), 1):
    check(row['tag'] == literal['tag'] == 'PCR'+str(i) and
          row['start_LF'] == literal['start_LF'] and row['end_LF'] == literal['end_LF'] and
          row['actual_display'] == '\n'.join(lines[row['start_LF']-1:row['end_LF']]) and
          literal['literal_display_equal'] is True, 'literal reviewed formula equals actual main', tag=row['tag'])
end = 0
for row, other in zip(coverage['continuous_prose_blocks'], meta['continuous_sections']):
    check(row['start_LF'] == end+1 and row['end_LF'] >= row['start_LF'] and
          all(row[k] == other[k] for k in ('start_LF', 'end_LF', 'section')),
          'continuous review body block', first=row['start_LF'], last=row['end_LF'])
    end = row['end_LF']
check(end == 310 and len(coverage['continuous_prose_blocks']) == len(meta['continuous_sections']) == 10,
      'continuous entire candidate proof coverage')
requests = re.findall(r'^(\d+)\.\s+(.*)$', (A/'complete-independent-review-request.md').read_text(), re.M)
check(len(requests) == len(coverage['complete_requests']) == meta['complete_request_groups'] == 10,
      'ten entire requests')
for (number, body), row in zip(requests, coverage['complete_requests']):
    check(int(number) == row['group'] and body == row['full_request'], 'exact full request text', group=int(number))
final = data(A/'final-verification.json')
check(len(meta['phase_history_comparison']) == len(final['phase3_to_current_core']) == 6,
      'six preserved author phase relationships')
for row, source in zip(meta['phase_history_comparison'], final['phase3_to_current_core']):
    check(row['name'] == source['name'] and row['earlier_LF'] == source['phase_identity']['LF'] and
          row['current_LF'] == source['current_identity']['LF'] and
          row['changed_before_candidate_freeze'] == source['authorized_prefreeze_change'],
          'preserved exact historical/current phase metadata', name=row['name'])
    verify(source['current_identity'], 'current phase body')
pre = data(D/'prefreeze-verification.json')
check(len(pre['resident_snapshot']) == 33, 'prefreeze resident snapshot count')
for row in pre['resident_snapshot']:
    verify(row, 'prefreeze still-current resident')
check(rf['independent_whole_PCR_votes'] == coverage['independent_whole_review_votes'] == 1,
      'exactly one main-frontier complete nonauthor review')
check(all(rf[k] == 0 for k in ('required_changes', 'optional_changes', 'blockers', 'unresolved_objections',
      'candidate_repairs', 'new_ancestor_votes', 'mathematical_programs', 'received_helpers_executed_imported_sourced')),
      'zero requested repairs and no inherited execution/votes')
result = dict(actor='/root', verified_utc=datetime.now(timezone.utc).isoformat(),
              kind='Root PCR complete review reception metadata; no independent proof vote',
              review_freeze=ident(D/'review-freeze.json'), review_bindings=81, review_files=36,
              candidate_bindings=41, candidate_files=20, source_checkpoint_bindings=28,
              source_checkpoint_files=6, same_person_source_joins=19, selected_old_authorities=3,
              literal_formulas=27, continuous_main_LF=[1, 310], full_requests=10,
              prefreeze_resident_guards=33, checks_count=len(checks), differences=[], checks=checks,
              root_review_metadata_UV_attempt=2, root_review_metadata_failed_commands=1,
              metadata_failure_recovery='Attempt1 assumed path in pathless coverage.review_main identity; exact initial source and actual traceback retained. Actual schema was inspected; explicit immutable review-main path supplied. No received object changed.',
              root_review_metadata_display_incidents=1,
              display_recovery='13:10 outer diagnostic exceeded 10000 tokens; all nonbinding freeze fields, role categories, schema fields and phase semantics redisplayed separately. Repeated identities are verified here. No proof text was lost.',
              current_review_new_whole_ancestor_replay=False, received_helper_execution_import_source=0,
              mathematical_programs=0, new_root_proof=False, new_root_vote=False,
              original_problem='OPEN')
target = O/'review-verification.json'
with target.open('x') as stream:
    stream.write(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(path=str(target), identity=ident(target), checks=len(checks), differences=0)))
