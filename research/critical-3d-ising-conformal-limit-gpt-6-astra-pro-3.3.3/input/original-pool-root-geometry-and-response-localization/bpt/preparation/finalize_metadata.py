from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import sys

# This actor's new, standalone metadata-only closure. No other helper is imported.
OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/bpt-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
MANIFEST = OUT / 'preparation-freeze.json'

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def identity(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def fields(record):
    data = record.get('identity', record)
    return {key: data[key] for key in FIELDS}

def canonical(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(raw).hexdigest()

def dump_new(path, value):
    with Path(path).open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def old_members(path):
    doc = read(path)
    rows = doc.get('bound_objects', doc.get('bound_files'))
    result = []
    for row in rows:
        p = Path(row['path'])
        if not p.is_absolute():
            p = Path(path).parent / p
        result.append((str(p), row))
    return result

checks = []
def check(kind, label, actual, expected):
    row = {'kind': kind, 'label': label, 'equal': actual == expected}
    if actual != expected:
        row.update(actual=actual, expected=expected)
    checks.append(row)

mode = sys.argv[1]
if mode == 'postcheck':
    frozen = read(MANIFEST)
    for row in frozen['bound_objects']:
        check('frozen-binding', row['path'], identity(row['path']), fields(row))
    files = sorted(str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file())
    check('frozen-resident-set', 'files including manifest', files, frozen['resident_files_including_freeze'])
    differences = [r for r in checks if not r['equal']]
    print(json.dumps({'checked_utc': datetime.now(timezone.utc).isoformat(), 'checks': len(checks),
                      'differences': differences, 'manifest_identity': identity(MANIFEST),
                      'bindings': len(frozen['bound_objects']), 'resident_files': len(files)}, ensure_ascii=False))
    raise SystemExit(0 if not differences else 1)

locator = read(OUT / 'old-source-locators.json')
initial = read(OUT / 'initial-intake.json')
personal = read(OUT / 'personal-reading-projection.json')
ledger_projection = read(OUT / 'peer-ledger-requested-projection.json')
scope = read(OUT / 'source-scope.json')

if mode == 'verify':
    check('locator-original-copy', 'formal locator', identity(initial['locator']['path']), identity(OUT / 'old-source-locators.json'))
    check('formal-locator-identity', 'six fields', identity(OUT / 'old-source-locators.json'), initial['locator']['identity'])
    check('source-count', 'canonical old source paths', len(locator['source_objects']), 20)
    check('anchor-count', 'handed old identities', len(locator['old_identity_anchors']), 2)
    for source in locator['source_objects'] + locator['old_identity_anchors']:
        check('old-object-identity', source['id'], identity(source['absolute_path']), fields(source))
    sources = {r['id']: r for r in locator['source_objects']}
    for row in initial['copies']:
        check('source-copy', row['id'], identity(row['copy_path']), fields(sources[row['id']]))
    for relation in initial['authority_relations']:
        p, member = old_members(relation['authority'])[relation['member_index_zero_based']]
        expected = sources[relation['id']]
        check('direct-old-member', relation['id'], [p, member, fields(member)],
              [expected['absolute_path'], relation['member_record'], fields(expected)])
    anchor_by_family = {r['family']: r for r in personal['anchors']}
    for anchor in personal['anchors']:
        check('personal-old-scope-identity', anchor['family'], identity(anchor['scope_path']), anchor['scope_identity'])
        check('personal-old-freeze-identity', anchor['family'], identity(anchor['freeze_path']), anchor['freeze_identity'])
        p, row = old_members(anchor['freeze_path'])[anchor['scope_member_index_zero_based']]
        check('personal-scope-direct-member', anchor['family'], [p, fields(row)], [anchor['scope_path'], anchor['scope_identity']])
    for record in personal['records']:
        sid = record['source_id']
        original_record = read(record['scope_path'])['records'][record['record_index_zero_based']]
        check('personal-canonical-record', sid, [original_record, canonical(original_record)],
              [record['exact_personal_record'], record['record_canonical_sha256']])
        check('personal-copy-old-source-identity', sid, identity(record['personal_copy_path']), fields(sources[sid]))
        anchor = anchor_by_family[record['family']]
        p, row = old_members(anchor['freeze_path'])[record['copy_member_index_zero_based']]
        check('personal-copy-direct-member', sid, [p, fields(row)], [record['personal_copy_path'], fields(sources[sid])])
    ledger = read(ledger_projection['source_path'])
    check('ledger-identity', 'old handed ledger', identity(ledger_projection['source_path']), ledger_projection['source_identity'])
    check('ledger-requested-top-fields', 'eighteen complete selected fields',
          {k: ledger[k] for k in ledger_projection['top_level_requested_fields']}, ledger_projection['top_level_requested_fields'])
    for row in ledger_projection['mappings']:
        original = ledger['new_frozen_publication_mappings'][row['mapping_index_zero_based']]
        source = sources[row['id']]
        check('ledger-exact-publication-mapping', row['id'], original, row['exact_publication_mapping'])
        check('ledger-five-field-source-join', row['id'], [original['path'], original['expected']],
              [source['locator']['repository_path'], {k: source[k] for k in ('bytes', 'LF', 'CR', 'git_blob', 'sha256')}])
    check('scope-source-id-order', 'twenty canonical records', [r['id'] for r in scope['records']], list(sources))
    prior_by_id = {r['source_id']: r for r in personal['records']}
    for row in scope['records']:
        source = sources[row['id']]
        check('scope-handback-source-fields', row['id'],
              [row['original_path'], row['identity'], row['handed_locator'], row['reading_requirement'], row['use_class']],
              [source['absolute_path'], fields(source), source.get('locator'), source['reading_requirement'], source.get('use_class')])
        ranges = row['current_literal_body_ranges']
        check('scope-range-domain', row['id'], all(1 <= a <= b <= source['LF'] for a, b in ranges), True)
        if row['category'] == 'current_complete_body':
            covered = set()
            for a, b in ranges:
                covered.update(range(a, b + 1))
            check('current-full-line-coverage', row['id'], len(covered), source['LF'])
        elif row['id'] in prior_by_id:
            prior = prior_by_id[row['id']]
            ref = row['own_exact_prior_complete_reading']
            keys = ('family', 'scope_path', 'record_index_zero_based', 'record_canonical_sha256',
                    'personal_copy_path', 'copy_member_index_zero_based')
            check('scope-personal-reading-projection', row['id'], {k: ref[k] for k in keys}, {k: prior[k] for k in keys})
        check('scope-no-new-vote', row['id'], [row['reading_requirement_met'], row['new_source_review_votes'], row['no_other_actor_reading_or_vote_inherited']], [True, 0, True])
    cats = dict(Counter(r['category'] for r in scope['records']))
    check('classification', 'four actual categories', cats, {k: scope['classification'][k] for k in cats})
    check('limited-ENTRY', 'only LF1-40', next(r for r in scope['records'] if r['id'] == 'peer334-current-ENTRY')['current_literal_body_ranges'], [[1, 40]])
    check('original-problem-no-invented-ref', 'handed ref remains null', sources['original-problem']['locator']['repository_ref'], None)
    check('candidate-independent-state', 'no content or verdict', [scope['BPT_candidate_contact'], scope['BPT_verdict'], scope['new_BPT_votes']], [False, None, 0])
    differences = [r for r in checks if not r['equal']]
    output = {'actor': '/root/source_response_route', 'checked_utc': datetime.now(timezone.utc).isoformat(),
              'scope_identity': identity(OUT / 'source-scope.json'), 'check_count': len(checks),
              'checks': checks, 'differences': differences, 'source_objects': 20, 'handed_anchors': 2,
              'exact_source_copies': 14, 'old_direct_members': 8, 'personal_complete_records': 4,
              'personal_scope_anchors': 2, 'publication_mappings': 8,
              'deep_guard_replay': False, 'mathematical_programs': 0, 'received_helper_execution_import_source_adaptation': 0,
              'BPT_candidate_contact': False, 'BPT_verdict': None, 'original_problem': 'OPEN'}
    dump_new(OUT / 'final-verification.json', output)
    print(json.dumps({'checked_utc': output['checked_utc'], 'checks': len(checks), 'differences': differences,
                      'scope_identity': output['scope_identity']}, ensure_ascii=False))
    raise SystemExit(0 if not differences else 1)

if mode != 'freeze':
    raise ValueError('only verify, freeze and postcheck are defined')
verified = read(OUT / 'final-verification.json')
if verified['differences'] or verified['scope_identity'] != identity(OUT / 'source-scope.json'):
    raise ValueError('final source verification missing or stale')
for name in ('preparation.md', 'execution-and-contact.md', 'final-readback.md'):
    identity(OUT / name)
external = {initial['locator']['path']: 'handed old-source locator'}
for row in locator['source_objects'] + locator['old_identity_anchors']:
    external[row['absolute_path']] = 'handed old source or exact identity anchor'
for row in personal['anchors']:
    external[row['scope_path']] = 'own old scope: only exact selected records read'
    external[row['freeze_path']] = 'own old freeze: only direct membership used'
for row in personal['records']:
    external[row['personal_copy_path']] = 'own exact prior complete-source copy'
resident = sorted(p for p in OUT.rglob('*') if p.is_file() and p != MANIFEST)
bound = [{'path': str(p), 'category': 'resident preparation file', **identity(p)} for p in resident]
bound.extend({'path': p, 'category': why, **identity(p)} for p, why in sorted(external.items()))
frozen = {'actor': '/root/source_response_route', 'kind': 'BPT independent old-source preparation freeze',
          'frozen_utc': datetime.now(timezone.utc).isoformat(), 'status': 'Preparation complete; no candidate handoff or verdict',
          'bound_object_count': len(bound), 'resident_bound_count': len(resident), 'external_bound_count': len(external),
          'resident_files_including_freeze': sorted([str(p.relative_to(OUT)) for p in resident] + [MANIFEST.name]),
          'bound_objects': bound,
          'reading_scope': 'Twenty locator objects:14 current complete,2 own old complete plus current targeted,2 own old complete reuse,2 expressly limited. Exact own records4; no inherited reading or votes.',
          'metadata_scope': 'Direct identities/members, exact projection fields and literal line coverage only. No deep ancestor guard replay.',
          'current_failures': {'metadata_structure_display_clip': 1, 'own_metadata_schema_assertion': 1,
                               'ordinary_rg_no_match': 1, 'all_recovered': True},
          'candidate_contact': False, 'BPT_verdict': None, 'new_BPT_votes': 0, 'new_BPT_proof_contribution': 0,
          'mathematical_programs': 0, 'received_helper_execution_import_source_adaptation': 0,
          'new_remote_GETs': 0, 'old_or_other_unit_writes': 0, 'remote_writes': 0,
          'root_is_sole_publisher': True, 'original_problem': 'OPEN'}
dump_new(MANIFEST, frozen)
print(json.dumps({'frozen_utc': frozen['frozen_utc'], 'bindings': len(bound), 'resident_bound': len(resident),
                  'external_bound': len(external), 'files_including_freeze': len(resident) + 1,
                  'manifest_identity': identity(MANIFEST)}, ensure_ascii=False))
