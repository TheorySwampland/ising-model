"""Own metadata only: exact authorized source relations, no received code execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review-preparation')
intake = json.loads((HERE / 'old-source-intake.json').read_bytes())
records = {r['id']: r for r in intake['records']}
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
def identity(b):
    b.decode('utf-8')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def matches(row, expected):
    return all(row.get(k) == expected[k] for k in KEYS if k in expected)

direct = []
for r in intake['records']:
    original = Path(r['original_locator']['absolute_path']).read_bytes()
    copy = Path(r['local_copy']).read_bytes()
    actual = identity(copy)
    direct.append(dict(id=r['id'], original_equals_copy=original == copy,
                       identity_matches_initial=matches(actual,r['identity']), identity=actual))
assert all(x['original_equals_copy'] and x['identity_matches_initial'] for x in direct)

grc = Path(records['sources-09']['local_copy']).read_bytes()
parts = grc.splitlines(keepends=True)
prefix = b''.join(parts[:2])
raw = b''.join(parts[2:])
raw_id = identity(raw)
assert raw_id['sha256'] == '280422f2b177321c2ea9b682a6224660576ed0c87d5b8af46ea4ab160dd9110e'
assert raw_id['git_blob'] == '8446450998210312479edbe531ea356ed31ba6d4'
assert raw_id['bytes'] == 27988 and raw_id['LF'] == 367
canonical_relation = dict(canonical_identity=identity(grc), removed_prefix=prefix.decode(),
                          removed_prefix_identity=identity(prefix), raw_identity=raw_id,
                          operation='Remove only exact publication prefix LF1–2 in memory; no file modified.',
                          literal_inverse_equality=prefix+raw == grc)

pairs = []
for main, review in [(1,3),(2,4),(5,6),(7,8),(9,10),(11,12),(13,14)]:
    mid = raw_id if main == 9 else records[f'sources-{main:02d}']['identity']
    body = Path(records[f'sources-{review:02d}']['local_copy']).read_text()
    pairs.append(dict(main_id=f'sources-{main:02d}', review_id=f'sources-{review:02d}',
                      referenced_main_identity=mid, main_sha256_literal_present=mid['sha256'] in body,
                      main_blob_literal_present=mid['git_blob'] in body,
                      interpretation='Identity correspondence only; old author/reviewer role and proof reading not inherited.'))

coverage = json.loads((HERE / 'evidence/02-source-object-coverage.json').read_bytes())
external = json.loads((HERE / 'evidence/03-external-source-bindings.json').read_bytes())
freeze = json.loads((HERE / 'evidence/04-review-freeze.json').read_bytes())
math_ids = {records[f'sources-{i:02d}']['identity']['sha256']: f'sources-{i:02d}' for i in (11,12,13,14)}
all_authorized = {r['identity']['sha256']: r['id'] for r in intake['records']}
coverage_rows = [r for r in coverage['source_records'] if r.get('identity',{}).get('sha256') in math_ids]
external_rows = [r for r in external['bound_objects'] if r.get('sha256') in all_authorized]
freeze_rows = [r for r in freeze['bound_objects'] if r.get('sha256') in all_authorized]
direct_bindings = []
for container, rows in [('WPV_source_coverage', coverage_rows),('WPV_external_bindings',external_rows),('WPV_review_freeze',freeze_rows)]:
    for row in rows:
        ident = row.get('identity',row)
        rid = all_authorized[ident['sha256']]
        good = matches(ident, records[rid]['identity'])
        direct_bindings.append(dict(container=container,authorized_id=rid,
                                    path=row.get('path'),identity_fields_match=good))
assert all(r['identity_fields_match'] for r in direct_bindings)
assert matches(freeze['candidate_main_identity'], records['sources-11']['identity'])

projection = dict(kind='Selected direct WPV/PPD identity and role evidence, not full ancestor audit',
    created_utc=datetime.now(timezone.utc).isoformat(), actor='/root/source_response_route',
    current_UV_metadata_ordinal=3,
    raw_evidence_ranges_actually_displayed={'evidence-02':[[1,105]],'evidence-03':[[1,100]],'evidence-04':[[1,100]]},
    projection_scope='All noncollection top-level fields of the three authorized evidence objects plus only source/binding rows matching the explicitly authorized mathematics/evidence. No other referenced file is opened.',
    coverage_header={k:v for k,v in coverage.items() if k != 'source_records'},
    coverage_WPV_PPD_rows=coverage_rows,
    external_header={k:v for k,v in external.items() if k != 'bound_objects'},
    external_authorized_rows=external_rows,
    review_freeze_header={k:v for k,v in freeze.items() if k != 'bound_objects'},
    review_freeze_authorized_rows=freeze_rows,
    direct_binding_comparisons=direct_bindings,
    no_new_deep_child_execution=True, author_or_other_reviewer_reading_inherited=False,
    review_vote='WPV scoped PASS belongs to /root/main_frontier_audit; no new WPV or ACW vote here.',
    candidate_ACW_contact=False, mathematical_programs=0, received_helper_execution=0)

with (HERE / 'direct-evidence-projection.json').open('x',encoding='utf-8') as f:
    f.write(json.dumps(projection,ensure_ascii=False,indent=2)+'\n')
result = dict(kind='Direct old-source verification before ACW candidate delivery',
              completed_utc=datetime.now(timezone.utc).isoformat(),own_UV_metadata_ordinal=3,
              original_copy_checks=direct,canonical_GRC_raw_relation=canonical_relation,
              seven_main_review_identity_mentions=pairs,direct_evidence_relations=direct_bindings,
              current_new_source_body_LF=2639, personally_reused_complete_body_LF=886,
              candidate_contact=False, received_helper_execution=0, mathematical_programs=0,
              network_GET=0, remote_writes=0, differences=0,
              semantic_projection_readback='Projection has been created; actual displayed reading is a later event.')
with (HERE / 'direct-source-verification.json').open('x',encoding='utf-8') as f:
    f.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'time':result['completed_utc'],'direct_objects':len(direct),
                  'GRC_prefix':{'bytes':len(prefix),'LF':prefix.count(b'\n')},
                  'main_review_mentions':[(r['main_id'],r['review_id'],r['main_sha256_literal_present'],r['main_blob_literal_present']) for r in pairs],
                  'coverage_row_count':len(coverage_rows),'external_row_count':len(external_rows),
                  'freeze_row_count':len(freeze_rows),'direct_bindings':direct_bindings,
                  'projection_identity':identity((HERE/'direct-evidence-projection.json').read_bytes()),
                  'differences':0},ensure_ascii=False))
