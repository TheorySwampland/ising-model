"""Self-written metadata only. No received module is loaded or executed."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/bfv-review')
SOURCE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/bcr-review-author-acceptance')
DEST = BASE / 'late-bcr-author-acceptance'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def identity(path):
    body = path.read_bytes()
    return dict(bytes=len(body), LF=body.count(b'\n'), CR=body.count(b'\r'),
                final_LF=body.endswith(b'\n'), sha256=hashlib.sha256(body).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest())

def write_new(path, value):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')

def update_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

assert not DEST.exists(), 'late destination must be new'
freeze_path = SOURCE / 'acceptance-freeze.json'
freeze_identity = identity(freeze_path)
assert freeze_identity['sha256'] == 'e894c8721c7712a040f74d6a992d4797228418ae6838896b8545565b04b0b1f5'
assert freeze_identity['bytes'] == 11060 and freeze_identity['LF'] == 249
packet = json.loads(freeze_path.read_text())
assert len(packet['bound_objects']) == 23
checked = []
resident = []
external = []
for entry in packet['bound_objects']:
    path = Path(entry['path'])
    actual = identity(path)
    assert all(actual[k] == entry[k] for k in FIELDS), path
    row = dict(original_path=str(path), **actual, resident=path.is_relative_to(SOURCE))
    checked.append(row)
    (resident if row['resident'] else external).append(row)
assert len(resident) == 5 and len(external) == 18
expected = {Path(row['original_path']).relative_to(SOURCE).as_posix() for row in resident}
expected.add('acceptance-freeze.json')
assert {p.relative_to(SOURCE).as_posix() for p in SOURCE.rglob('*') if p.is_file()} == expected
DEST.mkdir()
scope_path = BASE / 'final-source-object-coverage.json'
scope = json.loads(scope_path.read_text())
assert len(scope['records']) == 104 and len(scope['late_external_records']) == 49
old_records = list(scope['records'])
copies = []
new_records = []
for relative in sorted(expected):
    source = SOURCE / relative
    target = DEST / relative
    with target.open('xb') as stream:
        stream.write(source.read_bytes())
    ident = identity(target)
    assert ident == identity(source)
    name = Path(relative).name
    if name.endswith('.py'):
        category = 'received_helper_bytes_only'
        ranges = []
        use = 'Received author metadata helper retained as inert bytes only; not semantically read, executed, imported or sourced.'
    elif name == 'identity-verification.json':
        category = 'current_all_noncollection_fields_and_two_packet_headers_only'
        ranges = []
        use = ('Read every top field except retained_copy_checks, six_old_freeze_identity_checks, '
               'source_original_copy_checks and packets; then both packet headers excluding '
               'all_bound_rows_checked. A first projection unintentionally printed repeated check arrays and '
               'clipped; the complete intended noncollection fields and both actual headers were separately recovered. '
               'No raw full 2510-LF claim, and no author 134/37/22/6 checks inherited or rerun.')
    else:
        category = 'current_complete_raw_body'
        ranges = [[1, ident['LF']]]
        use = 'Complete late author acceptance, execution/contact or 249-LF freeze; author acceptance adds zero independent votes and preserves early pending histories.'
    record = dict(retained_path=target.relative_to(BASE).as_posix(), original_path=str(source), **ident,
                  category=category, actual_current_display_ranges=ranges,
                  actual_current_structured_scope_or_use=use, same_reader_prior_anchors=[],
                  original_alias_no_extra_raw_display_from_copy=True,
                  received_helper_execution_import_source=False, new_ancestor_votes=0)
    new_records.append(record)
    copies.append(dict(original_path=str(source), retained_path=record['retained_path'], **ident))
supplementary = []
for row in external:
    matches = [r for r in old_records if r['sha256'] == row['sha256']]
    assert matches, row['original_path']
    alias = matches[0]
    supplementary.append(dict(original_path=row['original_path'], **{k:row[k] for k in FIELDS},
        category='late_acceptance_external_exact_body_reuse', actual_current_display_ranges=[],
        same_current_review_scope_alias=alias['retained_path'],
        actual_current_structured_scope_or_use=('Exact previously retained body; only the personal current/old '
            'semantic scope explicitly recorded for the named alias is reused. No new raw display, proof or vote.'),
        same_reader_prior_anchors=[], received_helper_execution_import_source=False, new_ancestor_votes=0))
now = datetime.now(timezone.utc).isoformat()
receipt = dict(kind='BFV reviewer late BCR author acceptance receipt', reviewer='/root/source_response_route',
    checked_utc=now, formal_delivery_after_complete_BFV_math_review=True,
    source_actual_freeze_filename='acceptance-freeze.json', handoff_short_locator='freeze.json',
    freeze_identity=freeze_identity, destination_confirmed_absent_before_create=True,
    bound_count_checked=23, resident_bound=5, external_bound=18, resident_files_including_freeze=6,
    retained_copy_count=6, differences=0, checks=checked, copies=copies,
    accepted_author_disposition='PASS within stated scope; author objections/repairs/new votes all zero',
    BCR_nonauthor_vote_actor='/root/main_frontier_audit', my_new_BCR_votes=0,
    initial_BCR_pending_histories_and_early_receipts_unchanged=True,
    author_134_37_22_6_checks_reexecuted_or_inherited=False,
    author_metadata_reading='All noncollection fields and both packet headers excluding all_bound_rows_checked; not full raw 2510 LF.',
    own_receipt_reading='23 binding identities and six copies checked here; no deep child reexecution.',
    new_repository_or_primary_GET=0, received_helpers_execution_import_source=0,
    mathematical_programs=0, remote_writes=0, WPV_original_or_formula_access=False, original_problem='OPEN')
write_new(BASE / 'late-bcr-author-acceptance-reception.json', receipt)
scope['records'].extend(new_records)
scope['supplementary_external_records'] = supplementary
scope['retained_location_records'] = 110
scope['retained_late_BCR_acceptance_objects'] = 6
scope['supplementary_external_location_records'] = 18
scope['total_external_location_records'] = 67
scope['late_BCR_author_acceptance'] = dict(checked_utc=now, receipt='late-bcr-author-acceptance-reception.json',
    actual_source_filename='acceptance-freeze.json', bound=23, resident_files=6, external=18,
    differences=0, own_new_BCR_votes=0, author_new_votes=0,
    historical_pending_and_initial_receipts_unchanged=True)
scope['current_contact_roles']['BCR'] += ' Full BCR author acceptance arrived after this BFV report was drafted; now personally read and independently received as a separate late source, zero new votes.'
scope['own_current_top_metadata_scope']['late-bcr-author-acceptance-reception.json'] = 'Self-written direct23/6 check record; not inherited134 author checks. Full receipt headers and all 6 current plus18 alias scope fields read before final freeze.'
update_json(scope_path, scope)
failure_path = BASE / 'failure-and-recovery.json'
failure = json.loads(failure_path.read_text())
failure['display_clipping_episodes'].extend([
    dict(id=8, scope='First final readback batch: external records0:12 combined with prose and12:24',
         reported_total_tokens=11586, outer_limit=10000, visible_missing_tokens=1586,
         recovery='All external records0:12 displayed again completely;12:24 complete in first batch;24:36 and36:49 subsequently complete.', resolved=True),
    dict(id=9, scope='BCR acceptance identity projection included unintended all_bound_rows_checked; same batch current receipt schema display also clipped',
         reported_acceptance_original_tokens=14984, requested_acceptance_tokens=8000,
         visible_missing_tokens=6984, second_projection_visible_missing_tokens=1789,
         recovery='Complete intended author noncollection fields and both packets excluding actual all_bound_rows_checked separately read; current receipt selected metadata and final scope headers separately read. Repeated134 check rows deliberately not claimed full or rerun.', resolved=True)
])
failure['current_display_clipping_count'] = 9
failure['own_nonzero_command_exits'] = 3
failure['own_nonzero_shell_cells'] = 1
failure['own_semantic_schema_projection_misses'] = 2
failure['late_metadata_recoveries'] = [
    dict(kind='missing short locator', actual='Two jq commands tried handoff freeze.json; one shell cell exit2. rg actual inventory showed acceptance-freeze.json.',
         recovery='Read actual249 LF acceptance-freeze and check its handed SHA; no source mutation.', resolved=True),
    dict(kind='wrong prior registry key', actual='jq canonical_records[0]|keys failed because actual key is records; shell final command exited0, this jq error counted separately.',
         recovery='Complete top-level keys read; final verifier uses records. No reading inferred from failed projection.', resolved=True)
]
failure['nonzero_count_definition'] = 'Three explicitly erroring jq invocations in two episodes; one returned nonzero shell cell (exit2); self-written UV failures remain zero.'
update_json(failure_path, failure)
report_path = BASE / 'complete-independent-review.md'
report = report_path.read_text()
old = 'BCR 作者接受尚未正式交到本人。'
assert report.count(old) == 1
report = report.replace(old, 'BCR 作者接受在这次初收时尚未交付；完成本报告数学判断后另正式晚到，已完整读15 LF接受、37 LF执行、17 LF opening和249 LF freeze，并独立核23绑定/6副本全部0差异；其2510 LF核验只读全部noncollection字段及两packet headers，不继承134深查。详见 [后到作者接受](late-bcr-author-acceptance-reception.json)。')
report_path.write_text(report, encoding='utf-8')
source_path = BASE / 'source-reading-and-scope.md'
source = source_path.read_text()
source = source.replace('作者接受在本次源接收和本报告形成时尚未正式送达本人。',
    '作者接受在本次BCR初收和本报告数学判断形成时尚未送达；随后正式晚到，已完整读15/37/17/249 LF，独立核23绑定、6保留副本全部0差异。2510 LF identity仅完整读所有noncollection字段及两packet headers，排除all_bound_rows_checked等重复集合，不继承作者134/37/22/6检查。')
source = source.replace('Current objects包括104个retained locations和49个late external locations，',
    '初始104个retained和49个late external之后，另纳入6个BCR接受resident及18个精确旧alias external；最终110个retained locations和67个external locations，')
source_path.write_text(source, encoding='utf-8')
contact_path = BASE / 'contact-and-execution.md'
contact = contact_path.read_text().replace('本轮有7次明确显示裁剪，', '截至上述三次UV阶段有7次明确显示裁剪，')
contact += ('\n## 后到 BCR 作者接受与实际追加执行\n\n'
    f'在完成BFV全部数学判断及大部分最终读回后，root正式交付BCR作者接受。本人实际读取15 LF正文、37 LF执行、17 LF opening、249 LF freeze，以及2510 LF identity全部非集合字段和两packet headers（排除all_bound_rows_checked）。本次自写receive_late_bcr_acceptance.py于{now}成功，23直接绑定、6resident副本、18原地external，0差异；作者134等深查未重跑或继承。旧pending、initial null verdict以及旧freeze保持原样，BCR票仍只有main_frontier一张，本人新增0。\n\n'
    '在此之前06:54:26.129202 UTC的一次自写inline UV只澄清15份本人的未冻角色metadata，随后自己的writer源码同步该规则但没有重跑；数学字节、旧来源与旧引用记录未动。此次BCR接收是本目录第5次成功UV执行，UV失败0。最终verify/freeze仍待实际执行后记录。\n\n'
    '最终读回另有两次显示裁剪（现共9次），采用字段均已完整恢复。接受handoff简称freeze.json与实际acceptance-freeze.json不同，两次jq报不存在，所在shell cell退出2；另一次误用prior canonical_records键的jq报错但末条shell命令退出0。总计3个明确报错jq调用、1个非零shell cell、2次语义schema误选（含较早null projection），不影响数学或源字节。failure-and-recovery.json逐项保留，不写成零错误。\n')
contact_path.write_text(contact, encoding='utf-8')
print(json.dumps(dict(checked_utc=now, bound=23, copies=6, external=18, differences=0,
    final_retained_records=110, final_external_records=67, received_helper_execution=0,
    mathematical_programs=0, original_problem='OPEN'), ensure_ascii=False))
