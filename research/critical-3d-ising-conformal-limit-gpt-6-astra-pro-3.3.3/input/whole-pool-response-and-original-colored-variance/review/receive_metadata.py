"""Self-written WPV review intake: identities, text structure and source scope only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

WORK = Path('/workspace/scratch/028fc82c1e64')
BASE = WORK / 'oct11-main-frontier-audit/wpv-review'
AUTHOR = WORK / 'oct11-selected-spin-route/next-whole-pool-colored-variance'
PREP = WORK / 'oct11-main-frontier-audit/wpv-review-preparation'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def now():
    return datetime.now(timezone.utc).isoformat()


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def identity(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink(), str(path)
    body = path.read_bytes()
    body.decode('utf-8')
    return dict(bytes=len(body), LF=body.count(b'\n'), CR=body.count(b'\r'),
                final_LF=body.endswith(b'\n'), sha256=hashlib.sha256(body).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(body)).encode() + b'\0' + body).hexdigest())


def check(path, expected):
    actual = identity(path)
    assert all(k in expected and actual[k] == expected[k] for k in KEYS), str(path)
    return actual


def dump_new(path, value):
    with Path(path).open('x', encoding='utf-8', newline='\n') as out:
        out.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def frozen_rows(path):
    document = load(path)
    key = next(k for k in ('bound_objects', 'bound_files') if isinstance(document.get(k), list))
    rows = {}
    for row in document[key]:
        p = Path(row['path'])
        if not p.is_absolute():
            p = Path(path).parent / p
        rows[str(p.resolve())] = row
    return rows


started = now()
assert not (BASE / 'candidate-intake.json').exists()
assert not (BASE / 'received-wpv').exists()
author_freeze = AUTHOR / 'wpv-freeze.json'
assert identity(author_freeze)['sha256'] == '73d71693d0357960fa03fa0b7e22fd2bf360300ecd9330459413fb2a8d8752d0'
af = load(author_freeze)
assert af['bound_count'] == len(af['bound_objects']) == 45
candidate_checks = []
for row in af['bound_objects']:
    p = AUTHOR / row['path']
    candidate_checks.append(dict(path=str(p), identity=check(p, row), differences=0))
expected = {str(AUTHOR / r['path']) for r in af['bound_objects']} | {str(author_freeze)}
actual = {str(p) for p in AUTHOR.rglob('*') if p.is_file()}
assert expected == actual and len(actual) == 46

prep_freeze = PREP / 'freeze.json'
assert identity(prep_freeze)['sha256'] == '2b9fcb31fa48e48b586f85e05b1a47765aede9de12e6746a7c5345e5d0e48500'
pf = load(prep_freeze)
prep_rows = {r['path']: r for r in pf['bound_objects']}
for name in ('source-reading-coverage.json', 'source-intake.json', 'independent-source-preparation.md',
             'contact-and-execution.md', 'final-readback.md'):
    check(PREP / name, prep_rows[str(PREP / name)])
by_sha = {}
for row in pf['bound_objects']:
    by_sha.setdefault(row['sha256'], []).append(row)
prior_coverage = load(PREP / 'source-reading-coverage.json')

old = load(AUTHOR / 'old-object-integrity.json')
old_headers = []
header_map = {}
for row in old['checks']:
    p = Path(row['original_freeze'])
    iid = check(p, row['identity'])
    header_map[str(p)] = iid
    old_headers.append(dict(path=str(p), identity=iid, author_old_bound_count=row['bound_count'],
                            current_all_child_bodies_reexecuted=False, differences=0))
assert len(old_headers) == 7

math_names = {'cfk-main.md', 'cfk-review.md', 'ccs-main.md', 'ccs-review.md', 'sp-main.md',
              'sp-review.md', 'gm-main.md', 'gm-review.md', 'ppd-main.md', 'ppd-review.md',
              'lh-main.md', 'lh-review.md', 'irm-main.md', 'irm-review.md', 'rpf-main.md',
              'rpf-review.md', 'ssg-main.md', 'ssg-review.md', 'bfv-main.md'}
rereads = {'cfk-main.md': [[166, 350]], 'cfk-review.md': [[102, 181]],
           'ppd-main.md': [[1, 86], [145, 249]], 'sp-main.md': [[1, 130]],
           'rpf-main.md': [[1, 97]], 'gm-main.md': [[1, 80]], 'gm-review.md': [[21, 52]]}
uses = {
 'cfk': 'Exact original marked output, base two-replica physical law, complete raw/FK component passage and fixed summable-source restoration. No cylinder-only passage.',
 'ccs': 'Original two-replica Jensen and nonnegative-source Wick method. Full-field identity is checked directly in WPV, not transferred from a smaller conditioning field.',
 'sp': 'Actual parity-only ordinary trace, empty trace for repeated generating mark, independent genuine double-even padding and original terminal vacua.',
 'gm': 'Fixed physical-source polarized identity with every collision and bounded-descendant critical passage; homogeneous all-real Gaussian Fourier upper convolution only. No moving-root/IIC stage adopted.',
 'ppd': 'Unselected actual pool second moment from SP padding and fixed-source GM; legal original unit-noise statistic, denominator and Rayleigh direction.',
 'lh': 'Normalized auxiliary minimum-hit projection, retaining the original futures and actual second residual source.',
 'irm': 'Actual stipulated fixed corridor, original cap/guard, prospective-answer exclusion, retained crossing answer, late mask and bounded completed density.',
 'rpf': 'Actual whole-chi/min-hit formula and proven parity field; separate original J >= p_D^2 R >= 0 only, not a reverse upper comparison.',
 'ssg': 'True original integer conditional kernel, both residual source sets and unchanged Gaussian observations/profile.',
 'bfv': 'Old candidate full-field moment identities and k! budget, reproved in WPV13-16; pending full independent review at intake. No new BFV vote.',
 'root-formation': 'Current coauthor formation note; complete present reading after formal WPV handoff. No independent old-source identity or vote.',
 'fnc': 'Late author-acceptance status only, not a WPV mathematical premise.',
}
source_checks = []
manifest = load(AUTHOR / 'source-manifest.json')
for index, row in enumerate(manifest['records'], 1):
    cp = AUTHOR / row['copied_path']
    op = Path(row['original_readonly_path'])
    fp = Path(row['original_binding'])
    check(cp, row['identity']); check(op, row['identity'])
    assert cp.read_bytes() == op.read_bytes()
    if op.resolve() == fp.resolve():
        binding_kind = 'original freeze header identity itself, not a self-bound row'
    else:
        check(op, frozen_rows(fp)[str(op.resolve())])
        binding_kind = 'explicit original frozen row, resolved at its actual original root'
    assert str(fp) in header_map
    new_formation = cp.name.startswith('root-formation')
    old_evidence = []
    if not new_formation:
        options = by_sha.get(row['identity']['sha256'], [])
        assert options, cp.name
        prior = options[0]
        check(prior['path'], row['identity'])
        assert Path(prior['path']).read_bytes() == cp.read_bytes()
        old_evidence.append(dict(path=prior['path'], identity={k: prior[k] for k in KEYS},
                                 own_preparation_bound_row=True, current_differences=0))
        for collection in ('BFV_source_records', 'additional_original_pool_sources', 'own_frozen_evidence'):
            for old_record in prior_coverage[collection]:
                if old_record['identity']['sha256'] == row['identity']['sha256']:
                    old_evidence.append(dict(evidence=str(PREP / 'source-reading-coverage.json'),
                                             collection=collection, record_id=old_record.get('record', old_record.get('id', old_record.get('path'))),
                                             literal_historical_scope_reused=True,
                                             other_actor_reading_inherited=False))
    prefix = next((k for k in uses if cp.name.startswith(k)), None)
    mathematical = cp.name in math_names or cp.name == 'root-formation.md'
    source_checks.append(dict(record=index, path=str(cp), original=str(op), identity=row['identity'],
        original_freeze=str(fp), original_binding_kind=binding_kind, original_copy_binding_differences=0,
        mathematical_body=mathematical, current_complete_read=new_formation,
        current_selected_ranges=rereads.get(cp.name, []),
        current_semantic_scope=uses.get(prefix, 'Role/instruction/provenance metadata with its prior exact reading scope; not a mathematical proof or new vote.'),
        same_person_prior_complete_mathematical_read=mathematical and not new_formation,
        same_person_prior_evidence=old_evidence,
        metadata_reading_not_upgraded_to_math=True,
        inherited_fixed_locators=row.get('inherited_fixed_source_locators', []),
        locator_is_not_current_GET=True, no_deep_child_check_inheritance=True,
        author_reading_is_not_reviewer_reading=True,
        new_BFV_vote=0, WPV_verdict_at_intake=None))
assert len(source_checks) == 36
assert sum(bool(r['same_person_prior_evidence']) for r in source_checks) == 34

retained_dir = BASE / 'received-wpv'
retained_dir.mkdir()
retained = []
top_files = sorted(p for p in AUTHOR.iterdir() if p.is_file())
for original in top_files:
    dest = retained_dir / original.name
    with dest.open('xb') as out:
        out.write(original.read_bytes())
    retained.append(dict(original=str(original), retained=str(dest), identity=check(dest, identity(original)), differences=0))
assert len(top_files) == 10
(retained_dir / 'sources').mkdir()
for name in ('root-formation.md', 'root-formation-freeze.json'):
    original = AUTHOR / 'sources' / name
    dest = retained_dir / 'sources' / name
    with dest.open('xb') as out:
        out.write(original.read_bytes())
    retained.append(dict(original=str(original), retained=str(dest), identity=check(dest, identity(original)), differences=0))
tags = re.findall(r'\\tag\{(WPV\d+)\}', (AUTHOR / 'whole-pool-response-and-colored-fk-variance.md').read_text())
assert tags == [f'WPV{i}' for i in range(1, 35)]
coverage = dict(kind='WPV review source identity and actual personal reading scope', actor='/root/main_frontier_audit',
    created_utc=now(), source_records=source_checks, source_count=36,
    same_person_prior_source_objects=34, newly_read_coauthor_source_objects=2,
    current_old_selected_LF=sum(b-a+1 for ranges in rereads.values() for a,b in ranges),
    current_author_main_complete_LF=393, current_coauthor_formation_complete_LF=92,
    current_roles_complete_LF=65, current_request_complete_LF=23,
    current_execution_complete_LF=21, current_author_readback_complete_LF=11,
    current_author_opening_complete_LF=23, main_read_ranges=[[1,105],[106,205],[206,305],[306,393]],
    author_manifest_read_scope='All headers and all36 records/all fields in three complete structured displays; no raw-line-display claim.',
    author_integrity_read_scope='All nonrepeated headers and all7 packet headers only; 179 child records not newly read or reexecuted in full.',
    author_helper_scope='290LF bytes only; no semantic text reading and no execution/import/source.',
    BFV_complete_independent_review_formally_received=False, prep_immutable=True,
    other_reader_identity_inherited=False, future_candidate_access=False, original_problem='OPEN')
dump_new(BASE / 'source-object-coverage.json', coverage)
intake = dict(kind='WPV complete author packet actual intake verification, no preassigned verdict',
    actor='/root/main_frontier_audit', started_utc=started, completed_utc=now(),
    candidate_main_identity=identity(AUTHOR / 'whole-pool-response-and-colored-fk-variance.md'),
    candidate_freeze_identity=identity(author_freeze), own_preparation_freeze_identity=identity(prep_freeze),
    candidate_bound_checks=candidate_checks, candidate_bound_count=45, candidate_fileset_with_freeze=46,
    source_original_copy_and_explicit_binding_checks=36, own_prior_exact_source_matches=34,
    retained=retained, retained_count=len(retained), old_freeze_headers=old_headers,
    author_old179_child_checks_reexecuted=False, own_old_prep100_child_checks_reexecuted=False,
    own_preparation_top_evidence_checked=5, source_object_coverage_identity=identity(BASE / 'source-object-coverage.json'),
    formula_tags_metadata_only=tags, formula_count=34, differences=0,
    receipt_count_precision=dict(author_opening_actual_LF=23, parent_handoff_LF=24,
        frozen_author_row_already_correct=True, byte_mismatch=False, mathematical_problem=False,
        parent_notified=True, candidate_edit_required=False),
    current_command_failures=0, current_display_clipping=0, received_helpers_executed_imported_sourced=0,
    mathematical_programs=0, new_GET=0, remote_writes=0, old_frozen_objects_written=0,
    BFV_full_independent_review_formally_received=False, new_BFV_vote=0, WPV_verdict=None,
    review_reading_scope='Full current393/34 formulas and unnumbered arguments, request10 groups and all current roles/prose; independent analytic checking ongoing.',
    original_problem='OPEN')
dump_new(BASE / 'candidate-intake.json', intake)
print(json.dumps(dict(result='actual identity intake verified', utc=intake['completed_utc'],
    candidate45=45, fileset46=46, source36=36, prior34=34, retained12=12, old_headers7=7,
    current_old_selected_LF=coverage['current_old_selected_LF'], differences=0,
    source_coverage_identity=identity(BASE / 'source-object-coverage.json'),
    intake_identity=identity(BASE / 'candidate-intake.json')), ensure_ascii=False))
