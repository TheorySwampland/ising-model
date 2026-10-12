"""Own metadata only; received acceptance helpers are copied as inert bytes."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/boundary-mass-review-preparation')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fnc-review-author-acceptance')
OWN_REVIEW = BASE.parent / 'fnc-review'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def raw(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink()
    assert 'next-boundary-pair-mass-budget' not in path.parts
    data = path.read_bytes()
    data.decode('utf-8')
    return data


def ident(data):
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=sha256(data).hexdigest(),
                git_blob=sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


scope_path = BASE / 'source-scope.json'
before = raw(scope_path)
assert sha256(before).hexdigest() == 'afacdaa14c3b135343cde5453f7517c0c9dacad23fc879445810edff4135c99a'
scope = json.loads(before)
assert len(scope['records']) == 62 and scope['retained_copies'] == 20
assert not (BASE / 'late-fnc-author-acceptance').exists()
assert not (BASE / 'late-fnc-author-intake.json').exists()
assert not (BASE / 'preparation-freeze.json').exists()
freeze_data = raw(AUTHOR / 'acceptance-freeze.json')
assert sha256(freeze_data).hexdigest() == '87f0a8b072d5a4a7550d1dcbbb54d9d0a1b97f3ab0776365f720bb4815e6c337'
freeze = json.loads(freeze_data)
assert len(freeze['bound_objects']) == 18
binding_checks = []
for row in freeze['bound_objects']:
    path = Path(row['path'])
    assert path.is_absolute()
    actual = ident(raw(path))
    assert all(actual[key] == row[key] for key in KEYS)
    binding_checks.append(dict(path=str(path), **actual, retained_here=path.parent == AUTHOR))
resident_names = {Path(row['path']).name for row in freeze['bound_objects'] if Path(row['path']).parent == AUTHOR}
assert resident_names == {'opening-contact.json', 'verify_fnc_reception_metadata.py',
                          'identity-verification.json', 'author-reading-and-execution.md',
                          'selected-author-acceptance.md'}
assert {path.name for path in AUTHOR.iterdir() if path.is_file()} == resident_names | {'acceptance-freeze.json'}

# Exact old text comparison, not mathematical execution or inherited author checking.
initial = json.loads(raw(OWN_REVIEW / 'source-object-coverage.json'))
final = json.loads(raw(OWN_REVIEW / 'final-source-object-coverage.json'))
initial_rows = initial['author_records'] + initial['evidence_records']
assert len(initial_rows) == 48
assert initial_rows == final['records'][:48]

now = datetime.now(timezone.utc).isoformat()
copied = []
known = {record['sha256']:record for record in scope['records']}
destination_dir = BASE / 'late-fnc-author-acceptance'
destination_dir.mkdir()
for name in sorted(resident_names | {'acceptance-freeze.json'}):
    source = AUTHOR / name
    data = raw(source)
    identity = ident(data)
    assert identity['sha256'] not in known
    relative = 'late-fnc-author-acceptance/' + name
    (BASE / relative).write_bytes(data)
    assert raw(BASE / relative) == data
    copied.append(dict(original_path=str(source), retained_path=relative, **identity))
    record = dict(object_key='late-fnc-author/' + name,
                  original_path=str(source), retained_paths=[relative], **identity,
                  source_actor='/root/selected_spin_route',
                  current_new_review_votes=0, received_helper_execution_import_source=False)
    if name == 'verify_fnc_reception_metadata.py':
        record.update(reading_category='byte_identity_only_received_helper_retained_inert',
                      current_display_ranges=[],
                      role_and_use='Received metadata helper copied as inert bytes; never opened for semantic reading, executed, imported or sourced.')
    elif name == 'identity-verification.json':
        record.update(reading_category='current_all_nonrepeated_contracts_and_declared_headers_only',
                      current_display_ranges=[],
                      structured_fields_read='All fields excluding packet_checks/retained_pair_checks/source_triple_checks/historical_freeze_identity_checks/frozen_later_author_histories; then all three packet headers except checks; all eight historical-freeze records and both later-freeze identity records. No full5961LF or child-array reading.',
                      role_and_use='Author execution report only. Its 327 member checks,116 pair checks,23 triples are not rerun or inherited. BFV locator/hash metadata encountered indirectly here; no BFV file dereferenced.')
    else:
        record.update(reading_category='current_first_personal_complete_late_old_source_disposition',
                      current_display_ranges=[[1,identity['LF']]],
                      role_and_use='Late FNC author acceptance/reading/opening/freeze in full; no new vote or repair and no change to earlier pending histories.')
    scope['records'].append(record)
    known[identity['sha256']] = record

external_links = []
for row in binding_checks:
    if Path(row['path']).parent == AUTHOR:
        continue
    digest = row['sha256']
    if digest not in known:
        name = Path(row['path']).name
        record = dict(object_key='late-fnc-acceptance-external/' + name,
                      original_path=row['path'], retained_paths=[],
                      **{key:row[key] for key in KEYS},
                      source_actor='/root/source_response_route',
                      current_new_review_votes=0,
                      current_display_ranges=[],
                      reading_category='own_prior_complete_reused_no_current_full_reread',
                      role_and_use='Own immutable FNC review object already personally fully read at its stated prior stage; no author-reading inheritance.')
        if name == 'final-readback.md':
            record['reading_category'] = 'own_prior_complete_with_current_complete_reread'
            record['current_display_ranges'] = [[1,48]]
        elif name == 'source-object-coverage.json':
            record['reading_category'] = 'current_nonrecord_fields_plus_exact_own_prior_record_reuse'
            record['structured_fields_read'] = 'All fields except author_records/evidence_records now actually returned; 33+15 records independently compared field-for-field with own fully read final prefix of48, all exact. Not a new full1484LF display.'
        elif name == 'formula-and-request-coverage.json':
            record['prior_actual_reading'] = 'Own FNC final-readback.md records complete754LF in1-377/378-754.'
        elif name == 'final-source-object-coverage.json':
            record['prior_actual_reading'] = 'Own FNC final-readback.md records complete2892LF in six482-line intervals plus corrected two complete metadata records.'
        elif name == 'final-verification.json':
            record['prior_actual_reading'] = 'Own FNC final-readback.md records complete469LF wholecat.'
        else:
            raise AssertionError('Unexpected previously unlisted external: ' + name)
        scope['records'].append(record)
        known[digest] = record
    external_links.append(dict(path=row['path'], canonical_object_key=known[digest]['object_key'],
                               **{key:row[key] for key in KEYS}, copied_again=False))

assert len(scope['records']) == len(known) == 73
scope['source_objects_distinct'] = 73
scope['retained_copies'] = 26
scope['own_FNC_review'] = 'One unchanged complete scoped PASS; root review intake and later selected author acceptance actually read; no new vote or repair.'
scope['late_FNC_author_acceptance'] = dict(
    actual_intake_utc=now, formerly_pending_at_opening_and_previous_intake=True,
    author_acceptance_full13=True, author_reading_execution_full37=True,
    opening_full18=True, freeze_full178=True,
    identity5961_scope='All nonrepeated contracts plus3 packet headers,8 historical freeze records,2 later identity records; no child arrays.',
    resident_copies=6, bindings_independently_checked=18, external_paths_reused_in_place=13,
    initial_48_records_exactly_equal_own_prior_complete_final_prefix=True,
    author_objections=0, repairs=0, new_independent_votes=0,
    additional_root_author_acceptance_receipts='Formally mentioned but not opened, hashed, copied or adopted in this preparation; unnecessary duplicate disposition.',
    BFV_indirect_metadata='Opening and later-freeze fields exposed BFV freeze path/name/SHA256/blob/bytes/LF; not dereferenced. No BFV body/formula/roles/request contact.',
    earlier_pending_history_unchanged=True)
scope['current_own_uv_invocations'] = 5
scope['current_own_display_clipping_episodes'] = 5
scope['late_execution_recoveries'].append('Fifth clipping: assumed records key while querying own initial FNC scope; actual author_records/evidence_records arrays remained, clipping1484LF. Read actual keys, returned all non-array fields with correct exclusions, and independently reused the exact48-record already fully read final prefix. No new whole1484LF claim.')
scope['final_scope_readback_pending_at_this_intake'] = True
scope_path.write_text(json.dumps(scope, ensure_ascii=False, indent=2) + '\n')
receipt = dict(kind='Own late FNC author-acceptance old-source intake before BFV content',
               reader='/root/source_response_route', actual_utc=now,
               acceptance_freeze=dict(path=str(AUTHOR/'acceptance-freeze.json'), **ident(freeze_data)),
               binding_checks=binding_checks, bindings_checked=18,
               retained_copies=copied, copies_created=6,
               external_links=external_links, external_objects_reused=13,
               initial48_exact_own_prior_record_equalities=48,
               source_scope_before=ident(before), source_scope_after=ident(raw(scope_path)),
               distinct_source_records=73, retained_copies_total=26,
               semantic_scope='See final scope records:13/37/18/178 full; identity5961 structured nonrepeated/header scope; received helper byte-only.',
               BFV_indirect_metadata_contact=True, BFV_original_file_access=False,
               BFV_content_contact=False, BCR_independent_review='pending formal delivery',
               own_uv_through_this_intake=5, own_uv_failures=0, own_jq_failures=2,
               own_JS_orchestration_syntax_failures=1, own_display_clippings=5,
               received_helper_execution_import_source=0, mathematical_programs=0,
               author_child_checks_inherited=False, old_frozen_objects_modified=False,
               original_problem='OPEN', differences=[])
(BASE/'late-fnc-author-intake.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(actual_utc=now, author_bindings_checked=18, resident_copies=6,
                      external_reuse=13, exact_initial48=True, distinct=73, retained=26,
                      scope_identity=ident(raw(scope_path)), differences=[]), ensure_ascii=False))
