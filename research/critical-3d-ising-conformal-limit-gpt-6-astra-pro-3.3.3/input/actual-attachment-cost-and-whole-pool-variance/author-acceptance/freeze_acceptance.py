from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-main-frontier-audit/acw-review-author-acceptance'
REVIEW = BASE / 'oct11-source-response-route/acw-review'
AUTHOR = BASE / 'oct11-main-frontier-audit/next-original-p-response-frontier'
TARGET = OUT / 'acceptance-freeze.json'
if TARGET.exists():
    raise SystemExit('Acceptance already frozen; refusing write')

def identity(p):
    b = Path(p).read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def load(p):
    return json.loads(Path(p).read_bytes())

verification = load(OUT / 'received-review-verification.json')
assert not verification['differences']
guarded = 0
for c in verification['collections']:
    assert identity(c['freeze_path']) == c['freeze_identity']
    for row in c['records']:
        assert identity(row['path']) == row['actual_identity'], row['path']
        guarded += 1
    root = REVIEW if c['collection'] == 'review' else AUTHOR
    expected = {str(Path(r['path']).relative_to(root)) for r in c['records'] if Path(r['path']).is_relative_to(root)}
    expected.add(Path(c['freeze_path']).name)
    actual = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert expected == actual

scope = load(OUT / 'author-uptake-and-reading-scope.json')
assert len(scope['formulas']) == 27
assert len(scope['complete_prose_scopes']) == 20
assert len(scope['complete_request_groups']) == 10
assert not scope['objections'] and scope['new_independent_review_votes'] == 0
for row in scope['current_received_reading'] + scope['exact_own_previous_source_reuse']:
    assert identity(row['path']) == row['identity'], row['path']

external = {row['path'] for row in scope['current_received_reading']}
external.update([str(AUTHOR / 'acw-freeze.json'), str(REVIEW / 'author-freeze.json')])
for row in load(REVIEW / 'review-freeze.json')['bound_objects']:
    if row['kind'] == 'external-own-frozen-preparation-anchor':
        external.add(row['path'])
external.add(str(BASE / 'oct11-main-frontier-audit/next-actual-geometry-variance-gap/pause-for-acw-author-response.json'))

assert (OUT / 'final-readback.md').is_file()
resident = sorted(p for p in OUT.rglob('*') if p.is_file())
rows = []
for p in resident:
    rows.append({'kind': 'resident-self-written-helper-inert-for-recipient' if p.suffix == '.py' else 'resident-author-acceptance-record',
                 'path': str(p), **identity(p)})
for p in sorted(external):
    rows.append({'kind': 'external-immutable-review-author-or-contact-anchor', 'path': p, **identity(p)})
assert len({r['path'] for r in rows}) == len(rows)

record = {
    'freeze_id': 'ACW-v1-sole-author-acceptance-of-complete-independent-review',
    'frozen_utc': datetime.now(timezone.utc).isoformat(),
    'actor': '/root/main_frontier_audit',
    'role': 'sole ACW new-proof author, not a current independent reviewer',
    'decision': 'Accept PASS within stated scope',
    'mathematical_objections': 0, 'source_or_role_objections': 0,
    'required_or_optional_candidate_revisions': 0, 'candidate_repairs': 0,
    'new_independent_review_votes': 0,
    'existing_independent_ACW_review': '/root/source_response_route one complete scoped review',
    'author_main_sha256': 'd473115c78a028e7922e7a6e0fa96a18fa5929082df3bd70a29efc7e43c44e3c',
    'author_freeze_sha256': 'c6f8575cba5ced19ddf761deed5008bb301172e7d39f53c99b4988262a9869e3',
    'review_main_sha256': '6da3bcb884812dbcb965ea4f265eab400dee574e18c4b141fbb2bc3a2f7a098c',
    'review_freeze_sha256': '7b4ec2dd818f3e7f77e6186ec4a674e0f277ea699885b0ca98e6b4090fbf3fc8',
    'acceptance_main': str(OUT / 'author-acceptance.md'),
    'actual_readback': str(OUT / 'final-readback.md'),
    'actual_scope': str(OUT / 'author-uptake-and-reading-scope.json'),
    'own_verification': str(OUT / 'received-review-verification.json'),
    'own_repeated_guard_before_freeze': {'review_bindings': 93, 'author_bindings': 34,
        'total_direct_records': guarded, 'review_and_author_filesets': [54, 28],
        'current_and_reused_scope_identity_rows': 35, 'differences': []},
    'reading_boundary': 'Complete current review, formula/prose/request, source/role/provenance semantic domains were personally read; exact old own source reading reused only as recorded. No inheritance of another actor reading or deep checks, no new complete old nested-manifest audit.',
    'own_prefreeze_record_precision_edits': ['Reviewer-relative Own PPD label made actor-explicit.',
        'Recovery description corrected to actual final section 9; recovered LF unchanged.'],
    'execution': {'self_written_UV_metadata_only': True, 'received_helper_execution_import_source': 0,
        'mathematical_programs': 0, 'failed_shell_or_UV_operations': 0,
        'recovered_current_author_display_incidents': 1, 'unresolved_incidents': 0,
        'remote_GETs_or_writes': 0, 'old_frozen_or_peer_writes': 0},
    'geometry': 'Separate author exploration paused through this freeze; no geometry draft body is bound or adopted here.',
    'original_problem': 'OPEN',
    'binding_policy': 'Exact absolute direct objects; this manifest excludes itself. Existing current review/author/old preparation/contact anchors are bound without copying their full transitive collections. All helper bodies are inert for recipients.',
    'resident_bound_count': len(resident),
    'resident_files_including_this_freeze': len(resident) + 1,
    'external_bound_count': len(external), 'bound_count': len(rows), 'bound_objects': rows
}
TARGET.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
for row in rows:
    assert identity(row['path']) == {k: row[k] for k in identity(row['path'])}
assert {p.name for p in OUT.iterdir() if p.is_file()} == {p.name for p in resident} | {TARGET.name}
print(json.dumps({'freeze_path': str(TARGET), 'freeze_identity': identity(TARGET),
                  'frozen_utc': record['frozen_utc'], 'post_write_guard_utc': datetime.now(timezone.utc).isoformat(),
                  'bound_count': len(rows), 'resident_bound_count': len(resident),
                  'external_bound_count': len(external), 'resident_files_including_freeze': len(resident) + 1,
                  'repeated_old_direct_guard': guarded, 'differences': [],
                  'resident_objects': [{'file': p.name, **identity(p)} for p in resident]}, ensure_ascii=False, indent=2))
