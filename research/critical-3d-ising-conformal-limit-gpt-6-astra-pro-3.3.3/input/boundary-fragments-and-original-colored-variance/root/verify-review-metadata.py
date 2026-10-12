"""Root-owned exact byte, JSON and path reception; no mathematical execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
REVIEW = ROOT / 'oct11-source-response-route/bfv-review'
AUTHOR = ROOT / 'oct11-selected-spin-route/next-boundary-pair-mass-budget'
OUT = ROOT / 'oct11-root-continuation/bfv-root-intake/review-verification.json'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
START = datetime.now(timezone.utc).isoformat()

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def readj(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def ident_from(row):
    return row.get('identity', row)

def check(path, expected):
    actual = identity(path)
    assert all(actual[k] == expected[k] for k in KEYS), ('identity mismatch', str(path))
    return {'path': str(Path(path).resolve()), 'identity': actual, 'differences': 0}

def bound_rows(j):
    keys = [k for k, v in j.items() if isinstance(v, list) and v
            and all(isinstance(r, dict) and 'path' in r
                    and all(q in ident_from(r) for q in KEYS) for r in v)]
    for preferred in ('bound_objects', 'bound_files', 'files', 'objects'):
        if preferred in keys:
            return j[preferred]
    assert len(keys) == 1, ('ambiguous bound schema', keys)
    return j[keys[0]]

def resolved(freeze, row):
    p = Path(row['path'])
    return p.resolve() if p.is_absolute() else (Path(freeze).parent / p).resolve()

def verify_freeze(freeze, expected_count, resident_count):
    freeze = Path(freeze).resolve()
    rows = bound_rows(readj(freeze))
    assert len(rows) == expected_count
    actual = [check(resolved(freeze, r), ident_from(r)) for r in rows]
    resident = {str(resolved(freeze, r)) for r in rows if resolved(freeze, r).is_relative_to(freeze.parent)}
    resident.add(str(freeze))
    fileset = {str(p.resolve()) for p in freeze.parent.rglob('*') if p.is_file()}
    assert fileset == resident and len(fileset) == resident_count, ('fileset mismatch', str(freeze))
    return {'freeze': str(freeze), 'freeze_identity': identity(freeze),
            'bound_checked': len(rows), 'resident_files_with_freeze': len(fileset),
            'bindings': actual, 'differences': 0}

def relation(path, freeze, expected):
    p, f = Path(path).resolve(), Path(freeze).resolve()
    check(p, expected)
    if p == f:
        return {'path': str(p), 'freeze': str(f), 'kind': 'freeze itself; no self-bound claim', 'differences': 0}
    matches = [r for r in bound_rows(readj(f)) if resolved(f, r) == p]
    assert len(matches) == 1, ('missing or duplicate explicit row', str(p), str(f))
    assert all(ident_from(matches[0])[k] == expected[k] for k in KEYS)
    return {'path': str(p), 'freeze': str(f), 'kind': 'explicit original bound row', 'differences': 0}

assert not OUT.exists(), 'Refuse to overwrite an earlier reception record'
review_freeze = REVIEW / 'review-freeze.json'
assert identity(review_freeze)['sha256'] == '9adba01d39697c21c5a9aab1c3b15d7c4c5af6970e5ec7dab5ae37ba3d51a995'
review = verify_freeze(review_freeze, 194, 128)
author = verify_freeze(AUTHOR / 'bfv-freeze.json', 46, 47)
coverage = readj(REVIEW / 'final-source-object-coverage.json')
intake = readj(REVIEW / 'candidate-reception.json')
retained = []
for r in coverage['records']:
    check(r['original_path'], r)
    copy = check(REVIEW / r['retained_path'], r)
    retained.append({'original': r['original_path'], 'retained': copy['path'],
                     'identity': copy['identity'], 'differences': 0})
assert len(retained) == 110
external = [check(r['original_path'], r) for r in coverage['late_external_records'] + coverage['supplementary_external_records']]
assert len(external) == 67
sources = []
for r in intake['source_records']:
    check(r['original_path'], r)
    check(AUTHOR / r['author_copied_path'], r)
    check(REVIEW / 'received-author' / r['author_copied_path'], r)
    sources.append(relation(r['original_path'], r['original_binding_freeze'], r))
assert len(sources) == 37
ordinary = sum(r['kind'] == 'explicit original bound row' for r in sources)
self_freeze = sum(r['kind'] == 'freeze itself; no self-bound claim' for r in sources)
assert (ordinary, self_freeze) == (34, 3)
old_headers = [check(r['path'], r) for r in coverage['author_old_eight_freeze_identity_scope']]
assert len(old_headers) == 8
out = {
    'kind': 'Root actual BFV complete independent review reception verification',
    'actor': '/root', 'started_utc': START, 'completed_utc': datetime.now(timezone.utc).isoformat(),
    'review': review, 'author': author, 'retained_original_copy_pairs': retained,
    'external_identity_checks': external, 'source_original_author_review_triples_and_original_relations': sources,
    'old_freeze_identity_checks': old_headers,
    'direct_current_bound_occurrences': 240, 'retained_pair_count': 110,
    'external_count': 67, 'source_triple_count': 37,
    'source_original_ordinary_member_count': ordinary, 'source_freeze_itself_count': self_freeze,
    'old_freeze_identity_count': 8, 'all_identity_and_fileset_differences': 0,
    'reviewer_200_occurrences_206_prior_projections_and_314_deep_checks_reexecuted_by_this_program': False,
    'received_helper_execution_import_source': 0, 'mathematical_programs': 0,
    'new_repository_GET_by_this_program': 0, 'remote_mutations': 0,
    'root_independent_BFV_votes_claimed': 0,
    'reviewer_final_verdict_received': 'PASS; 1 complete nonauthor BFV review; 0 new ancestor votes',
    'reviewer_proof_repair_or_mandatory_correction_or_blocker': 0,
    'own_UV_invocation_number_for_this_review_intake': 2,
    'own_prior_UV_launch_failures_for_this_review_intake': 1,
    'own_program_execution_number_for_this_review_intake': 1,
    'recovered_launch_failure': 'First UV invocation requested absent /usr/local/bin/python; exit 2 before helper execution. Repeated with the available uv run python selection; no source or old frozen object changed.',
    'root_display_clips_for_this_review_intake': [{'kind': 'structured coverage display', 'clipped_tokens': 632,
        'affected_current_records': [16, 17, 18, 19, 20], 'recovered_complete_same_projection': True}],
    'metadata_checks_are_not_semantic_reading_or_mathematical_tests': True,
    'original_problem': 'OPEN'
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'output': str(OUT), 'identity': identity(OUT), 'direct_bound_occurrences': 240,
                  'review_fileset': 128, 'author_fileset': 47, 'retained_pairs': 110,
                  'external': 67, 'source_triples': 37, 'ordinary_member_and_freeze_itself': [ordinary, self_freeze],
                  'old_freeze_identities': 8, 'differences': 0}, ensure_ascii=False))
