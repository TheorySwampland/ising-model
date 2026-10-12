from pathlib import Path
import json
import hashlib
from datetime import datetime, timezone

base = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review')
path = base / 'source-object-coverage.json'
initial = path.read_bytes()
scope = json.loads(initial)
renaming = {'adopted_contract':'prior_prep_retained_contract', 'excluded_expansion':'prior_prep_excluded_expansion'}
changed = 0
for index,row in enumerate(scope['direct_bound_objects']):
    if 'prior_own_scope_anchor' in row:
        scope['direct_bound_objects'][index] = {renaming.get(key,key):value for key,value in row.items()}
        changed += 1
scope['previous_scope_field_policy'] = 'The prior_prep_* fields retain my earlier full-source understanding and exclusions verbatim. They do not say every old optional result is an ACW premise. Current ACW uptake is the analytic formula coverage, report and checked author source ledger; in particular quoted MCE/MGC consequences remain unused.'
final = (json.dumps(scope,ensure_ascii=False,indent=2)+'\n').encode()
inverse = json.loads(final)
inverse.pop('previous_scope_field_policy')
reverse = {value:key for key,value in renaming.items()}
for index,row in enumerate(inverse['direct_bound_objects']):
    if 'prior_own_scope_anchor' in row:
        inverse['direct_bound_objects'][index] = {reverse.get(key,key):value for key,value in row.items()}
inverse_bytes = (json.dumps(inverse,ensure_ascii=False,indent=2)+'\n').encode()
assert inverse_bytes == initial
path.write_bytes(final)
record = {'kind':'Own prefreeze source-scope label clarification only',
          'created_utc':datetime.now(timezone.utc).isoformat(),'own_current_UV_metadata_ordinal':6,
          'path':str(path),'initial_scope_sha256':hashlib.sha256(initial).hexdigest(),
          'final_scope_sha256':hashlib.sha256(final).hexdigest(),
          'initial_LF':initial.count(b'\n'),'final_LF':final.count(b'\n'),
          'rows_with_two_labels_clarified':changed,'renaming':renaming,
          'all_prior_field_values_unchanged':True,'exact_inverse_restores_initial_bytes':True,
          'initial_identity_record_retained':'coverage-build-verification.json',
          'reason':'Prevent prior preparation understanding, including unused optional source results, from being mislabeled as current theorem uptake.',
          'author_or_old_frozen_changes':0,'mathematical_programs':0,'received_helper_execution_import_source':0}
(base/'scope-label-clarification.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(record,ensure_ascii=False))
