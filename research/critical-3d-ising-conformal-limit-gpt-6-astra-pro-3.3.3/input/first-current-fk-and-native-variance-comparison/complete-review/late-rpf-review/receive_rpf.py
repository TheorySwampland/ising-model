"""Own RPF receipt: exact copies, frozen identities and reading-provenance matching only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HOMEBASE = Path('/workspace/scratch/028fc82c1e64')
BASE = HOMEBASE / 'oct11-main-frontier-audit/rpf-review'
AUTHOR = HOMEBASE / 'oct11-selected-spin-route/next-irm-minimum-hit-response'
PREP = HOMEBASE / 'oct11-main-frontier-audit/rpf-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def info(path):
    b = path.read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def check(path, expected):
    actual = info(path)
    for key in FIELDS:
        if key in expected:
            assert actual[key] == expected[key], (str(path), key)
    return actual


def copy(path, relative, expected):
    meta = check(path, expected)
    out = BASE / relative
    assert out.is_relative_to(BASE)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open('xb') as dst:
        dst.write(path.read_bytes())
    assert out.read_bytes() == path.read_bytes()
    return {'original_path': str(path), 'retained_copy': relative, **meta}


def verify_freeze(path, expected):
    meta = check(path, expected)
    packet = load(path)
    key = next(k for k in ('bound_objects', 'bound_files', 'files') if k in packet)
    for leaf in packet[key]:
        p = Path(leaf['path'])
        if not p.is_absolute():
            p = path.parent / p
        assert 'next-hv-weighted-variance-response' not in p.parts
        check(p, leaf)
    return {'freeze_path': str(path), **meta, 'bound_checked': len(packet[key]), 'differences': 0}


assert not (BASE / 'candidate-reception.json').exists()
author_freeze = verify_freeze(AUTHOR / 'rpf-freeze.json', {'sha256': 'cbac80213f3db59e26ab2149b2abc5474ad92699416eab46453a30d7aab3bcd6'})
packet = load(AUTHOR / 'rpf-freeze.json')
received = [copy(AUTHOR / row['path'], 'received-rpf/' + row['path'], row) for row in packet['bound_objects']]
received.append(copy(AUTHOR / 'rpf-freeze.json', 'received-rpf/rpf-freeze.json', author_freeze))
source_manifest = load(AUTHOR / 'source-manifest.json')
old_freezes = [verify_freeze(Path(row['path']), row['identity']) for row in source_manifest['old_frozen_integrity']]
own_prep = verify_freeze(PREP / 'freeze.json', {'sha256': 'edaa10f4b23540192a1d6827608b1ae543a0442c735762e48fcb0b8ea6ddf32c'})
prior = load(PREP / 'source-reading-coverage.json')
prior_by_sha = {row['sha256']: row for row in prior['records']}
sources = []
for row in source_manifest['records']:
    original = Path(row['original_readonly_path'])
    actual = check(AUTHOR / row['local_path'], row['identity'])
    check(original, row['identity'])
    assert original.read_bytes() == (AUTHOR / row['local_path']).read_bytes()
    matched = prior_by_sha.get(actual['sha256'])
    sources.append({'candidate_source_path': row['local_path'], 'original_source_path': str(original),
                    **actual, 'source_copy_differences': 0,
                    'own_before_candidate_source_record': matched,
                    'own_prior_reading_not_inferred_from_author_ledger': True})
own_evidence = []
for name in ['freeze.json', 'source-reading-coverage.json', 'source-intake-and-reuse.json',
             'independent-source-preparation.md', 'contact-and-execution.md', 'final-readback.md']:
    own_evidence.append(copy(PREP / name, 'own-before-candidate-preparation/' + name, info(PREP / name)))
support = []
for name in ['IH-main', 'OC-main', 'CD-main', 'CD-review']:
    support.append(copy(PREP / 'sources' / (name + '.md'), 'own-old-source-support/' + name + '.md', info(PREP / 'sources' / (name + '.md'))))
support.append(copy(PREP / 'received-PPD-review/complete-independent-review.md',
                    'own-old-source-support/PPD-complete-review.md', info(PREP / 'received-PPD-review/complete-independent-review.md')))
result = {'reviewer': '/root/main_frontier_audit', 'received_and_checked_utc': datetime.now(timezone.utc).isoformat(),
          'candidate_version': 'RPF-v1', 'formal_handoff_preceded_all_current_candidate_reads': True,
          'own_preparation_immutable_and_predates_receipt': True, 'candidate_files': received,
          'candidate_freeze_check': author_freeze, 'candidate_sources': sources,
          'six_old_freeze_checks': old_freezes, 'six_old_bound_total_checked': sum(r['bound_checked'] for r in old_freezes),
          'own_prep_freeze_check': own_prep, 'own_prior_evidence': own_evidence, 'own_old_source_support': support,
          'candidate_main_actual_first_full_ranges': [[1,150],[151,294]],
          'candidate_roles_actual_full_LF': 73, 'candidate_request_actual_full_LF': 27,
          'candidate_author_readback_actual_full_LF': 11,
          'candidate_source_manifest_actual_read_scope': 'All headers/end fields, all32 complete records and all6 predecessor-freeze rows structurally read; no continuous692-LF raw-display claim.',
          'source_copy_differences': 0, 'current_reviewer_remote_GET': 0,
          'mathematical_programs': 0, 'received_helpers_executed_or_imported': False,
          'MGC_MCE_FNC_HV_new_source_contact': False, 'verdict': None}
with (BASE / 'candidate-reception.json').open('x', encoding='utf-8') as out:
    out.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'received_utc':result['received_and_checked_utc'],'candidate_bound':author_freeze['bound_checked'],
                  'candidate_files_including_freeze':len(received),'source_copies':len(sources),
                  'sources_matching_own_prior_prep':sum(r['own_before_candidate_source_record'] is not None for r in sources),
                  'six_old_bound_total':result['six_old_bound_total_checked'],'own_prep_bound':own_prep['bound_checked'],
                  'differences':0,'verdict':None},ensure_ascii=False))
