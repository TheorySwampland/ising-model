"""Author-written identity checks only. No mathematics or received code executes."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/rpf-review-author-acceptance')
REV = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/rpf-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-irm-minimum-hit-response')

def identity(path):
    body = Path(path).read_bytes()
    return dict(bytes=len(body), LF=body.count(b'\n'), CR=body.count(b'\r'),
                final_LF=body.endswith(b'\n'), sha256=hashlib.sha256(body).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest())

def compare(path, expected):
    actual = identity(path)
    differences = {key: [expected[key], actual[key]] for key in actual if key in expected and expected[key] != actual[key]}
    if differences:
        raise RuntimeError(json.dumps(dict(path=str(path), differences=differences)))
    return dict(path=str(path), **actual, differences=0)

def freeze_rows(path, expected=None):
    obj = json.loads(path.read_text())
    fields = [key for key in ('bound_objects', 'bound_files', 'files') if key in obj]
    assert len(fields) == 1, (path, fields)
    rows = obj[fields[0]]
    checked = []
    for row in rows:
        p = Path(row['path'])
        if not p.is_absolute():
            p = path.parent / p
        checked.append(compare(p, row))
    return dict(freeze=compare(path, expected or {}), bound_field=fields[0], bound_count=len(rows),
                bound_checks=checked, differences=0)

review = freeze_rows(REV/'review-freeze.json', {'sha256':'787ac448776afc2f5b2e779edd7792481b82dccb86e0570ee657047b3b18cf32'})
author = freeze_rows(AUTHOR/'rpf-freeze.json', {'sha256':'cbac80213f3db59e26ab2149b2abc5474ad92699416eab46453a30d7aab3bcd6'})
assert review['bound_count'] == 62 and author['bound_count'] == 37
scope = json.loads((REV/'source-object-coverage.json').read_text())
source_pairs = []
for row in scope['source_records'] + scope['own_support_records']:
    original = Path(row['original_source_path'])
    retained = REV / row['retained_copy']
    source_pairs.append(dict(id=row['id'], original=compare(original, row['identity']),
                             retained=compare(retained, row['identity']), exact_bytes=original.read_bytes()==retained.read_bytes()))
assert all(row['exact_bytes'] for row in source_pairs)
prior_only = [compare(Path(row['exact_old_bound_path']), row['identity']) for row in scope['explicit_prior_only_reuse']]
candidate_pairs = []
for row in scope['candidate_objects']:
    p = Path(row['original_path']); q = REV/row['retained_copy']
    candidate_pairs.append(dict(original=compare(p,row), retained=compare(q,row), exact_bytes=p.read_bytes()==q.read_bytes()))
assert len(candidate_pairs) == 38 and all(row['exact_bytes'] for row in candidate_pairs)
old_freezes = [freeze_rows(Path(row['freeze_path']),row) for row in scope['six_old_freezes_byte_checked']]
assert sum(row['bound_count'] for row in old_freezes) == 197
prep = freeze_rows(Path(scope['own_prior_preparation_check']['freeze_path']), scope['own_prior_preparation_check'])
assert prep['bound_count'] == 72
prep_copies = []
for row in scope['own_prep_evidence_copies']:
    p = Path(row['original_path']); q = REV/row['retained_copy']
    prep_copies.append(dict(original=compare(p,row), retained=compare(q,row), exact_bytes=p.read_bytes()==q.read_bytes()))
assert all(row['exact_bytes'] for row in prep_copies)
opening = json.loads((BASE/'opening-contact.json').read_text())
opening_checks = [compare(Path(row['path']),row) for row in opening['objects_at_opening']]
result = dict(kind='RPF author reception identity checks, not semantic review or proof',
              author='/root/selected_spin_route', checked_utc=datetime.now(timezone.utc).isoformat(),
              review=review, author_packet=author, source_pairs=source_pairs, prior_only_sources=prior_only,
              candidate_original_copy_pairs=candidate_pairs, old_freezes=old_freezes,
              reviewer_preparation=prep, preparation_evidence_pairs=prep_copies,
              opening_identity_checks=opening_checks, differences=0, received_helpers_executed_or_imported=0,
              mathematical_programs=0, remote_reads=0, remote_writes=0,
              semantic_scope='Only actual explicitly displayed readings enter author acceptance; byte checking old source bodies does not add semantic readings.')
out = BASE/'identity-verification.json'
assert not out.exists()
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(review_bound=62, author_bound=37, source_pairs=len(source_pairs),
                     prior_only=len(prior_only), candidate_pairs=len(candidate_pairs),
                     older_bound=197, reviewer_prep_bound=72, prep_evidence_pairs=len(prep_copies),
                     opening_checks=len(opening_checks), differences=0,
                     output=identity(out)),ensure_ascii=False,indent=2))
