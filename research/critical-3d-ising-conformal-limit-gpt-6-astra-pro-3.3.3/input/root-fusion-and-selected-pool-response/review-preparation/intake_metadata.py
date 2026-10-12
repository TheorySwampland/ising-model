"""Self-authored RPF old-source intake: identities and exact copies only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HOMEBASE = Path('/workspace/scratch/028fc82c1e64')
OWN = HOMEBASE / 'oct11-main-frontier-audit'
BASE = OWN / 'rpf-review-preparation'
PPD = HOMEBASE / 'oct11-source-response-route/ppd-review'
LP = OWN / 'lpo-review-preparation'
LR = OWN / 'lpo-review'
FP = OWN / 'fcc-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def info(path):
    b = path.read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def check(path, expected):
    got = info(path)
    for key in FIELDS:
        if key in expected:
            assert got[key] == expected[key], (str(path), key, got[key], expected[key])
    return got


def copy(path, rel, expected=None):
    got = check(path, expected or {})
    dest = BASE / rel
    assert dest.is_relative_to(BASE)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open('xb') as out:
        out.write(path.read_bytes())
    check(dest, got)
    return {'original_path': str(path), 'retained_copy': rel, **got}


def write_new(rel, obj):
    with (BASE / rel).open('x', encoding='utf-8') as out:
        out.write(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


def freeze_check(path):
    obj = read(path)
    rows = obj.get('files', obj.get('bound_files', obj.get('bound_objects')))
    assert isinstance(rows, list)
    for row in rows:
        p = Path(row['path'])
        if not p.is_absolute():
            p = path.parent / p
        check(p, row)
    return {'freeze_path': str(path), **info(path), 'bound_checked': len(rows), 'differences': 0,
            'new_semantic_reading_from_hash': False}


assert not (BASE / 'source-intake-and-reuse.json').exists()
check(PPD / 'review-freeze.json', {'sha256': 'f319eb7c27e230637e725b731011b8f632e4814703a25fa85f5513246c2598fd'})
check(PPD / 'complete-independent-review.md', {'sha256': '5c52c1cca49f39895d3eb5f5d04ea7d9e24fc878ceda582d95b816cdb4a607ad'})
check(LR / 'review-freeze.json', {'sha256': 'd4f3a13ff8d64459c9e972e4c7519c5c55b9891b9170f4395ba200d04db078b1'})
check(LP / 'freeze.json', {'sha256': '6738346c9feca86d54f86896d97c9b70fefe573c29c83ab396be332cd25f7da2'})
fchecks = [freeze_check(p) for p in [PPD / 'review-freeze.json', LR / 'review-freeze.json', LP / 'freeze.json', FP / 'freeze.json', OWN / 'same-pool-physical-preparation/freeze.json']]
ppd_rows = {row['path']: row for row in read(PPD / 'review-freeze.json')['bound_files']}
ppd_retained = []
for name in ['complete-independent-review.md', 'source-reading-and-scope.md', 'contact-and-execution.md',
             'final-readback.md', 'formula-and-request-coverage.json', 'source-object-coverage.json',
             'posthandoff-source-intake.json', 'coverage-stage-receipt.json', 'review-freeze.json']:
    ppd_retained.append(copy(PPD / name, 'received-PPD-review/' + name, ppd_rows.get(name)))
sources = []
old_lpo = read(LP / 'source-reading-coverage.json')
for row in old_lpo['records']:
    rec = copy(LP / row['retained_copy'], 'sources/' + row['id'] + '.md', row)
    rec.update({'id': row['id'], 'prior_personal_full': row.get('cumulative_personal_complete_body', row['object_kind'] != 'mathematical_main_or_complete_review'),
                'prior_own_scope_record': row, 'scope_record_origin': str(LP / 'source-reading-coverage.json'),
                'current_source_status': 'prior personal complete source reused; current targeted scope recorded separately'})
    sources.append(rec)
for row in read(FP / 'source-reading-coverage.json')['records']:
    if row['id'] in ['CCS-main', 'CCS-review', 'CMS-main', 'CMS-review', 'NPF-main', 'NPF-review']:
        rec = copy(FP / row['retained_copy'], 'sources/' + row['id'] + '.md', row)
        rec.update({'id': row['id'], 'prior_personal_full': row['cumulative_complete_body_understanding'],
                    'prior_own_scope_record': row, 'scope_record_origin': str(FP / 'source-reading-coverage.json'),
                    'current_source_status': 'prior personal complete source reused; no inherited reviewer vote'})
        sources.append(rec)
for id_, name in [('PPD-main', 'genuine-padding-pool-mass-and-response-certificate-decay.md'),
                  ('PPD-role-ledger', 'ppd-source-reading-and-contributions.md')]:
    row = next(x for x in old_lpo['PPD_records'] if x['retained_copy'].endswith('/' + name))
    rec = copy(LP / row['retained_copy'], 'sources/' + id_ + '.md', row)
    rec.update({'id': id_, 'prior_personal_full': True, 'prior_own_scope_record': row,
                'scope_record_origin': str(LP / 'source-reading-coverage.json'),
                'current_source_status': 'PPD candidate source fully read before LPO; actual independent PPD review now separately received after LPO freeze'})
    sources.append(rec)
for id_, rel, scope in [('LPO-main', 'received-lpo/actual-one-answer-lh-hit-and-vanishing-pool-observation.md', 'Entire230 LF and all formulas personally reviewed before current preparation'),
                        ('LPO-own-review', 'complete-independent-review.md', 'My completed full210-LF independent LPO review, frozen and delivered before this preparation'),
                        ('LPO-role-ledger', 'received-lpo/source-reading-and-contributions.md', 'Entire43-LF author ledger personally read during LPO')]:
    rec = copy(LR / rel, 'sources/' + id_ + '.md')
    rec.update({'id': id_, 'prior_personal_full': True, 'prior_own_scope_record': scope,
                'scope_record_origin': str(LR / 'review-freeze.json'), 'current_source_status': 'Own previous completed LPO reading; no RPF candidate contact or vote'})
    sources.append(rec)
retrieval = read(BASE / 'fixed-retrieval.json')
for src in retrieval['source_returns']:
    oldname = 'SP.md' if src['id'] == 'SP-main' else 'SP-review.md'
    origin = PPD / 'received/sources' / oldname
    b = src['content'].encode('utf-8')
    assert b == origin.read_bytes(), src['id']
    check(origin, {'git_blob': src['git_blob']})
    rec = copy(origin, 'sources/' + src['id'] + '.md')
    rec.update({'id': src['id'], 'prior_personal_full': False,
                'current_source_status': 'First personal whole source reading in this RPF preparation; independent complete fixed10ca GET matched exact bytes',
                'fixed_locator': {'ref': retrieval['ref'], 'url': src['url'], 'git_blob': src['git_blob']},
                'actual_current_complete_ranges': [[1, 145], [146, 278]] if src['id'] == 'SP-main' else [[1, 125], [126, 239]]})
    sources.append(rec)
evidence = []
for basedir, names in [(LP, ['freeze.json', 'source-reading-coverage.json', 'source-identity-and-reuse.json', 'prior-primary-scope-clarification.json']),
                       (LR, ['review-freeze.json', 'source-object-coverage.json', 'source-scope-and-contributions.md', 'contact-and-execution.md']),
                       (FP, ['freeze.json', 'source-reading-coverage.json']),
                       (OWN / 'same-pool-physical-preparation', ['freeze.json', 'source-coverage.json'])]:
    for name in names:
        evidence.append(copy(basedir / name, 'own-prior-evidence/' + basedir.name + '/' + name))
ppd_new_review = next(x for x in ppd_retained if x['retained_copy'].endswith('/complete-independent-review.md'))
ppd_new_review.update({'id': 'PPD-complete-review', 'first_personal_whole_read_this_preparation': True,
                       'actual_complete_ranges': [[1, 105], [106, 197]], 'new_review_vote': False,
                       'reviewer_readings_inherited': False, 'contact_relative_to_LPO': 'after LPO review freeze and formal delivery'})
result = {'preparer': '/root/main_frontier_audit', 'recorded_after_source_reads_utc': datetime.now(timezone.utc).isoformat(),
          'RPF_body_formulas_roles_request_received_or_read': False, 'topic_known': True,
          'source_objects': sources, 'new_PPD_review_source': ppd_new_review,
          'retained_PPD_review_evidence': ppd_retained, 'own_prior_evidence': evidence,
          'immutable_freeze_checks': fchecks, 'mismatches': 0, 'received_helpers_executed_or_imported': False,
          'mathematical_programs': 0, 'remote_writes': 0, 'new_source_or_candidate_review_votes': 0,
          'current_reading_is_not_inferred_from_hashing': True,
          'new_source_scope_warning': 'The new PPD review is another reviewer original work. Its reading/primary scopes are not this preparer reading. SP P21 review includes EJ/SR whose full main bodies are not adopted from that review alone.'}
write_new('source-intake-and-reuse.json', result)
print(json.dumps({'recorded_utc': result['recorded_after_source_reads_utc'], 'source_objects': len(sources),
                  'PPD_review_evidence_retained': len(ppd_retained), 'own_prior_evidence_retained': len(evidence),
                  'freeze_checks': fchecks, 'SP_get_body_matches': 2, 'mismatches': 0}, ensure_ascii=False))
