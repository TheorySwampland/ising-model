from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import re

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-main-frontier-audit/acw-review-author-acceptance'
REVIEW = BASE / 'oct11-source-response-route/acw-review'
AUTHOR = BASE / 'oct11-main-frontier-audit/next-original-p-response-frontier'
REPORT = OUT / 'received-review-verification.json'
if REPORT.exists():
    raise SystemExit('Refusing to overwrite existing verification')

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def read_json(path):
    return json.loads(Path(path).read_bytes())

differences = []
def check(label, ok, detail=None):
    if not ok:
        differences.append({'check': label, 'detail': detail})
    return bool(ok)

review_freeze = REVIEW / 'review-freeze.json'
author_freeze = AUTHOR / 'acw-freeze.json'
rf, af = read_json(review_freeze), read_json(author_freeze)
check('formal review freeze hash', identity(review_freeze)['sha256'] == '7b4ec2dd818f3e7f77e6186ec4a674e0f277ea699885b0ca98e6b4090fbf3fc8')
check('formal report hash', identity(REVIEW / 'complete-independent-review.md')['sha256'] == '6da3bcb884812dbcb965ea4f265eab400dee574e18c4b141fbb2bc3a2f7a098c')
check('original author freeze hash', identity(author_freeze)['sha256'] == 'c6f8575cba5ced19ddf761deed5008bb301172e7d39f53c99b4988262a9869e3')

collections = []
for name, root, manifest, freeze in [('review', REVIEW, rf, review_freeze), ('author', AUTHOR, af, author_freeze)]:
    rows = []
    for i, row in enumerate(manifest['bound_objects'], 1):
        path = Path(row['path'])
        if not path.is_absolute() or not path.is_relative_to(BASE):
            raise SystemExit('Unexpected binding path')
        actual = identity(path)
        expected = {k: row[k] for k in actual}
        same = check(name + ' binding ' + str(i), actual == expected, str(path))
        rows.append({'index': i, 'kind': row['kind'], 'path': str(path), 'actual_identity': actual, 'matches_frozen_identity': same})
    paths = [r['path'] for r in rows]
    check(name + ' unique binding paths', len(paths) == len(set(paths)))
    expected_files = {str(Path(p).relative_to(root)) for p in paths if Path(p).is_relative_to(root)} | {freeze.name}
    actual_files = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    file_delta = {'missing': sorted(expected_files - actual_files), 'extra': sorted(actual_files - expected_files)}
    check(name + ' resident fileset', not any(file_delta.values()), file_delta)
    collections.append({'collection': name, 'freeze_path': str(freeze), 'freeze_identity': identity(freeze),
                        'bindings_checked': len(rows), 'resident_files_including_freeze': len(actual_files),
                        'kind_counts': dict(Counter(r['kind'] for r in rows)),
                        'fileset_differences': file_delta, 'records': rows})

scope = read_json(REVIEW / 'source-object-coverage.json')
initial = read_json(REVIEW / 'candidate-intake.json')
corrected = read_json(REVIEW / 'candidate-intake-corrected.json')
copy_rows = []
for row in scope['direct_bound_objects']:
    orig, copy = Path(row['original_path']), Path(row['received_copy'])
    same = check('current original-copy pair ' + str(row['candidate_index']), orig.read_bytes() == copy.read_bytes())
    actual = identity(orig)
    check('current source-scope identity ' + str(row['candidate_index']), actual == row['identity'])
    intake = corrected['rows'][row['candidate_index'] - 1]
    fields_match = (intake['original_path'] == str(orig) and intake['received_copy'] == str(copy)
                    and intake['identity'] == actual and intake['kind'] == row['kind'])
    check('corrected intake/source-scope row ' + str(row['candidate_index']), fields_match)
    copy_rows.append({'candidate_index': row['candidate_index'], 'original_path': str(orig),
                      'received_copy': str(copy), 'bytes_equal': same,
                      'current_scope_and_corrected_intake_match': fields_match,
                      'old_preparation_relation_reported_by_reviewer': intake['old_preparation_relation'],
                      'current_body_read_at_initial_intake_metadata_step': intake['current_body_read_at_this_metadata_step']})
check('initial and corrected intake rows unchanged', initial['rows'] == corrected['rows'])
check('author freeze exact copy', author_freeze.read_bytes() == (REVIEW / 'author-freeze.json').read_bytes())
check('initial correction preserved hash', identity(REVIEW / 'candidate-intake.json')['sha256'] == corrected['count_correction']['initial_record_sha256'])
check('actual corrected kinds', dict(Counter(r['kind'] for r in corrected['rows'])) == corrected['count_correction']['actual_kind_names_and_counts'])

clarification = read_json(REVIEW / 'scope-label-clarification.json')
inverse = json.loads(json.dumps(scope))
inverse.pop('previous_scope_field_policy')
renamed = 0
for row in inverse['direct_bound_objects']:
    if 'prior_prep_retained_contract' in row:
        replaced = {}
        for k, v in row.items():
            replaced[{'prior_prep_retained_contract': 'adopted_contract',
                      'prior_prep_excluded_expansion': 'excluded_expansion'}.get(k, k)] = v
        row.clear()
        row.update(replaced)
        renamed += 1
inverse_bytes = (json.dumps(inverse, ensure_ascii=False, indent=2) + '\n').encode()
inverse_sha = hashlib.sha256(inverse_bytes).hexdigest()
check('scope label exact inverse', inverse_sha == clarification['initial_scope_sha256'])
check('scope label count', renamed == clarification['rows_with_two_labels_clarified'])

coverage = read_json(REVIEW / 'formula-and-request-coverage.json')
main = AUTHOR / 'actual-attachment-cost-and-whole-pool-variance.md'
text = main.read_text()
tags = re.findall(r'\\tag\{(ACW\d+)\}', text)
check('formula labels exact', tags == [r['tag'] for r in coverage['all_tagged_formulas']])
expected_start = 1
for r in coverage['all_main_prose']:
    check('consecutive prose group starting ' + str(expected_start), r['range'][0] == expected_start)
    expected_start = r['range'][1] + 1
check('entire main line coverage', expected_start - 1 == identity(main)['LF'] == coverage['all_main_LF_covered'])
request_lines = (AUTHOR / 'complete-independent-review-request.md').read_text().splitlines()
for r in coverage['complete_request_groups']:
    check('exact original request ' + str(r['group']), request_lines[r['request_LF'] - 1] == r['complete_original_request'])

report = {
    'kind': 'Own ACW author reception direct identity verification; no mathematical computation',
    'actor': '/root/main_frontier_audit', 'completed_utc': datetime.now(timezone.utc).isoformat(),
    'self_written_program': str(Path(__file__)), 'collections': collections,
    'current_direct_author_copy_relations': copy_rows,
    'copy_pair_count': len(copy_rows), 'author_freeze_copy_pairs': 1,
    'initial_and_corrected_intake_rows_unchanged': initial['rows'] == corrected['rows'],
    'scope_label_exact_inverse': {'rows': renamed, 'reconstructed_initial_sha256': inverse_sha,
                                 'matches_recorded_initial': inverse_sha == clarification['initial_scope_sha256']},
    'text_coverage': {'formula_tags': len(tags), 'prose_groups': len(coverage['all_main_prose']),
                      'main_LF': identity(main)['LF'], 'complete_requests': len(coverage['complete_request_groups']),
                      'formulas_evaluated': False},
    'reading_boundary': 'Byte checks do not assert body reading. All current report/coverage semantic domains are separately personally read. The six received helpers are byte-only and not executed or text-reviewed. Five reviewer preparation anchors are directly hashed as bindings; their complete historical nested sets are not rerun.',
    'no_inherited_parent_or_reviewer_checks': True,
    'new_primary_or_remote_GETs': 0, 'received_helper_execution_import_source': 0,
    'mathematical_programs': 0, 'remote_writes': 0, 'old_object_writes': 0,
    'differences': differences
}
REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'completed_utc': report['completed_utc'], 'review_bindings': len(rf['bound_objects']),
                  'author_bindings': len(af['bound_objects']),
                  'review_resident_files': collections[0]['resident_files_including_freeze'],
                  'author_resident_files': collections[1]['resident_files_including_freeze'],
                  'copies': len(copy_rows), 'author_freeze_copy': 1,
                  'scope_inverse': report['scope_label_exact_inverse'], 'text_coverage': report['text_coverage'],
                  'differences': differences, 'report_identity': identity(REPORT)}, ensure_ascii=False, indent=2))
if differences:
    raise SystemExit('Differences require explicit follow-up')
