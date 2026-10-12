"""New reviewer-authored metadata only. No proof, inequality, or simulation is evaluated."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import re
import sys

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/lqp-review')
CAND = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/lq-original-pool-prediction-route')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/lq-pool-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def stamp():
    return datetime.now(timezone.utc).isoformat()


def read(path):
    return json.loads(Path(path).read_text())


def ident(path):
    b = Path(path).read_bytes()
    b.decode('utf-8')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest())


def id_equal(a, b):
    return all(a[k] == b[k] for k in FIELDS if k in b)


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(',', ':')).encode()).hexdigest()


def pointer(value, address):
    for token in address.strip('/').split('/'):
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def new_json(name, value):
    with (OUT / name).open('x') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')


CURRENT_READS = {
    'author-proof-checklist.md': ['4a23e9:1-61'],
    'author-readback.md': ['1c9fa9:1-26'],
    'complete-independent-review-request.md': ['e8f539:1-17'],
    'execution-and-contact.md': ['eb4564:1-59'],
    'freeze_candidate.py': ['9d3c8d:1-229; text only, never executed/imported/sourced'],
    'make_old_source_locators.py': ['52b448:1-46; text only, never executed/imported/sourced'],
    'opening-and-formation.md': ['13623d:1-11'],
    'original-lq-selection-and-whole-pool-prediction.md': ['be2dcf:1-130', 'e2c88a:131-260', '27403d:261-362'],
    'prefreeze-inventory.json': ['c2da23:1-330'],
    'prepare_source_inventory.py': ['89b102:1-200; text only, never executed/imported/sourced'],
    'source-intake-verification.json': ['7f7ba9:1-168'],
    'source-reading-and-contributions.md': ['c1d024:1-70'],
    'source-scope.json': ['4906e5:1-300', 'da9872:301-600', '912e5d:601-898'],
    'candidate-freeze.json': ['7392e7:1-330', 'ea4385:331-634'],
}
PROVENANCE_READS = {
    'published-p64-p65-and-the-lq-prediction-interface.md': ['db1cca:1-117'],
    'execution-and-contact.md': ['37e2df:1-32'],
    'final-readback.md': ['cbe749:1-15'],
}
TARGETED_READS = {
    'p64-main': ['e10e63:75-160'],
    'ACW main': ['f11119:65-210'],
    'CFK main': ['3121d5:235-350'],
    'PPD main': ['aaea7b:25-70', 'ccdcf2:130-185'],
    'WPV main': ['a831be:keyword navigation only', 'cf96db:145-185'],
}


def audit():
    initial = read(OUT / 'initial-identity-verification.json')
    cand = read(CAND / 'candidate-freeze.json')
    prep = read(PREP / 'preparation-freeze.json')
    own_scope = read(PREP / 'source-reading-records.json')
    source_scope = read(CAND / 'source-scope.json')
    loc = read(CAND / 'old-source-locators.json')
    old_scope = read(loc['anchors'][0]['path'])
    old_freeze = read(loc['anchors'][1]['path'])
    source_ver = read(CAND / 'source-intake-verification.json')
    prefreeze = read(CAND / 'prefreeze-inventory.json')
    old_members = {r['path']: (i, r) for i, r in enumerate(old_freeze['bound_files'])}
    own_records = {r['path']: (i, r) for i, r in enumerate(own_scope['records'])}
    checks = []

    def chk(group, label, equal):
        checks.append(dict(group=group, label=label, equal=bool(equal)))

    for row in initial['guarded_objects']:
        chk('initial_guard_unchanged', row['path'], ident(row['path']) == row['identity'])
    for row in cand['bound_files']:
        chk('candidate_binding', row['path'], id_equal(ident(row['path']), row))
    for row in prep['bound_objects']:
        path = Path(row['path'])
        path = path if path.is_absolute() else PREP / path
        chk('preparation_binding', str(path), id_equal(ident(path), row))
    expected_cand = sorted([r['path'] for r in cand['bound_files'] if r['location'] == 'resident'] + [str(CAND / 'candidate-freeze.json')])
    chk('fileset', 'candidate 15', sorted(str(p) for p in CAND.rglob('*') if p.is_file()) == expected_cand)
    chk('fileset', 'preparation 9', sorted(str(p.relative_to(PREP)) for p in PREP.rglob('*') if p.is_file()) == prep['resident_files_including_this_freeze'])
    for key in ('main', 'complete_request', 'source_ledger', 'execution', 'author_readback', 'source_scope', 'immutable_pure_old_locator'):
        chk('candidate_header_identity', key, id_equal(ident(cand[key]['path']), cand[key]))
    chk('scope_count', '19 direct records', len(loc['objects']) == len(source_scope['source_records']) == 19)
    chk('scope_count', '29 personally prepared records', len(own_scope['records']) == 29)
    chk('actor', 'own prepared reader', own_scope['actor'] == '/root/selected_spin_route')
    relations = []
    for i, (entry, row) in enumerate(zip(loc['objects'], source_scope['source_records'])):
        path = row['identity']['path']
        actual = ident(path)
        prior = pointer(old_scope, row['personal_anchor_pointer'])
        old_index, old_member = old_members[path]
        own_index, own_record = own_records[path]
        chk('source_order', row['label'], row['label'] == entry['label'])
        for group, expected in [('source_locator_identity', entry['identity']), ('source_current_scope_identity', row['identity']),
                                ('source_author_prior_identity', prior['identity']), ('source_old_member_identity', old_member),
                                ('source_own_preparation_identity', own_record['identity'])]:
            chk(group, row['label'], id_equal(actual, expected))
        chk('source_author_record_digest', row['label'], digest(prior) == row['personal_anchor_record_sha256'])
        chk('source_author_record_projection', row['label'], {k: v for k, v in prior.items() if k != 'identity'} == row['prior_record_projection_without_identity'])
        chk('source_old_member_index', row['label'], old_index == row['direct_identity_check']['old_freeze_member_index'])
        chk('source_verification_record', row['label'], row['direct_identity_check'] == source_ver['source_identity_scope_member_checks'][i])
        chk('source_own_preparation_category', row['label'], own_record['reading_category'] in ('current_complete_body', 'same_actor_prior_complete_exact_reuse'))
        relations.append(dict(label=row['label'], path=path, identity=actual,
                              author_scope_pointer='/source_records/' + str(i),
                              author_old_anchor_pointer=row['personal_anchor_pointer'],
                              author_prior_record_sha256=digest(prior),
                              own_preparation_pointer='/records/' + str(own_index),
                              own_preparation_record_sha256=digest(own_record),
                              own_preparation_reading_category=own_record['reading_category'],
                              own_preparation_actual_reading=own_record['actual_reading'],
                              own_preparation_semantic_scope=own_record['semantic_scope'],
                              author_current_use_read_as_claim=row['current_use'],
                              current_targeted_reread=TARGETED_READS.get(row['label'], []),
                              current_review_use='Existing exact direct contract; old votes are not this review. New LQP steps are independently checked in the complete coverage.',
                              no_new_full_reread_claim=True))
    for i, row in enumerate(loc['anchors']):
        chk('old_anchor_identity', str(i), id_equal(ident(row['path']), row) and id_equal(ident(row['path']), source_scope['old_source_anchors'][i]))
    for row in source_scope['old_provenance_records']:
        path = row['identity']['path']
        old_index, old_member = old_members[path]
        chk('provenance_old_member', path, id_equal(ident(path), row['identity']) and id_equal(ident(path), old_member) and old_index == row['old_direct_member_index'])
    for row in prefreeze['current_resident_files_before_inventory_and_author_readback']:
        chk('prefreeze_resident_identity', row['path'], id_equal(ident(row['path']), row))
    chk('prefreeze_external_set', '24 paths', sorted(prefreeze['external_bound_paths']) == sorted(r['path'] for r in cand['bound_files'] if r['location'] == 'external'))
    main = Path(cand['main']['path']).read_text()
    tags = re.findall(r'\\tag\{(LQP[0-9]+)\}', main)
    wanted = ['LQP' + str(i) for i in range(1, 35)]
    chk('document_metadata', 'all 34 formula tags', tags == wanted == cand['formula_tags_in_text_order'] == prefreeze['formula_tags_in_text_order'])
    coverage = (OUT / 'formula-and-request-coverage.md').read_text()
    covered = re.findall(r'^### (LQP[0-9]+) — LF([0-9]+)$', coverage, re.M)
    tag_lines = [(m.group(1), str(main[:m.start()].count('\n') + 1)) for m in re.finditer(r'\\tag\{(LQP[0-9]+)\}', main)]
    chk('document_metadata', 'formula coverage and exact LF', covered == tag_lines)
    blocks = [(int(a), int(b)) for a, b in re.findall(r'^\| B[0-9]+ \| ([0-9]+)–([0-9]+) \|', coverage, re.M)]
    continuous = bool(blocks) and blocks[0][0] == 1 and blocks[-1][1] == cand['main']['LF']
    continuous = continuous and all(a <= b for a, b in blocks) and all(blocks[i - 1][1] + 1 == blocks[i][0] for i in range(1, len(blocks)))
    chk('document_metadata', '22 continuous body blocks', len(blocks) == 22 and continuous)
    requests = re.findall(r'^([0-9]+)\. \*\*', (CAND / 'complete-independent-review-request.md').read_text(), re.M)
    answers = re.findall(r'^([0-9]+)\. \*\*', coverage, re.M)
    chk('document_metadata', '10 request answers', requests == answers == [str(i) for i in range(1, 11)])
    opening = read(OUT / 'opening-contact.json')
    chk('chronology', 'own preparation before current candidate reading', prep['frozen_utc'] < opening['directory_created_utc'])
    summary = dict(actor='/root/selected_spin_route', checked_utc=stamp(), checks=len(checks),
                   differences=sum(not r['equal'] for r in checks), group_counts=dict(Counter(r['group'] for r in checks)),
                   unique_guarded_objects=len(initial['guarded_objects']), author_direct_sources=19,
                   own_prepared_sources=29, formulas=34, continuous_body_blocks=22, request_groups=10,
                   inherited_root_or_author_check_counts=False, mathematical_programs=0,
                   received_helpers_executed_imported_sourced=0, verdict_generated_by_program=False)
    result = dict(summary=summary, checks=checks, guarded_objects=initial['guarded_objects'])
    relation_by_path = {r['path']: r for r in relations}
    object_records = []
    all_objects = [dict(path=str(CAND / 'candidate-freeze.json'), location='resident', **ident(CAND / 'candidate-freeze.json'))] + cand['bound_files']
    for row in all_objects:
        path = Path(row['path'])
        record = dict(path=str(path), identity={k: row[k] for k in FIELDS}, location=row['location'])
        if row['location'] == 'resident':
            if path.name == 'old-source-locators.json':
                record.update(reading_category='same_actor_preparation_complete_exact_reuse',
                              actual_scope='All 346 LF fully read before preparation froze; exact unchanged body rechecked in this review.',
                              evidence=str(PREP / 'preparation-freeze.json'))
            else:
                record.update(reading_category='current_complete_body', actual_reading=CURRENT_READS[path.name],
                              actual_scope='Whole text and all fields at the stated complete LF; helper files are inert source text only.')
        elif str(path) in relation_by_path:
            record.update(reading_category='same_actor_complete_source_preparation_exact_reuse',
                          source_relation=relation_by_path[str(path)])
        elif row['role'] == 'old formation and execution provenance':
            record.update(reading_category='current_complete_old_provenance', actual_reading=PROVENANCE_READS[path.name],
                          actual_scope='Whole body first completely read by this reviewer after LQP handoff; formation/reading history only, no proof premise.',
                          no_backdating_to_preparation=True)
        else:
            record.update(reading_category='old_anchor_selected_metadata_scope',
                          actual_scope='Identity and selected 19 full author record projections or their exact member identities, plus three provenance member identities; not a new full semantic reading of every old nested object.',
                          author_history_not_inherited=True)
        object_records.append(record)
    reading = dict(actor='/root/selected_spin_route', created_utc=stamp(),
                   scope='All current candidate objects, exact own prior-source reading reuse, and precise additional old provenance. No borrowed vote or proof repair.',
                   candidate_objects=len(object_records), records=object_records,
                   direct_source_relations=relations,
                   direct_OV_MCE_MGC_RG_bodies_opened=False,
                   new_primary_opens=0, current_remote_GETs=0,
                   source_depth='Direct complete reviewed contracts, with the targeted checks recorded above; no exhaustive ancestor or novelty certification.')
    new_json('metadata-verification.json', result)
    new_json('source-object-reading.json', reading)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if summary['differences']:
        print(json.dumps([r for r in checks if not r['equal']], ensure_ascii=False, indent=2))
        return 1
    return 0


def freeze():
    audit_result = read(OUT / 'metadata-verification.json')
    if audit_result['summary']['differences']:
        raise ValueError('Unresolved metadata differences')
    for row in audit_result['guarded_objects']:
        if ident(row['path']) != row['identity']:
            raise ValueError('Old object changed: ' + row['path'])
    for name in ('complete-independent-review.md', 'reviewer-source-scope.md', 'execution-and-contact.md', 'final-readback.md'):
        if not (OUT / name).is_file():
            raise ValueError('Missing reviewer-authored completed object: ' + name)
    resident = sorted(p for p in OUT.rglob('*') if p.is_file())
    bound = [dict(path=str(p.relative_to(OUT)), location='resident', **ident(p)) for p in resident]
    bound += [dict(path=r['path'], location='external_immutable', **r['identity']) for r in audit_result['guarded_objects']]
    body = dict(actor='/root/selected_spin_route', frozen_utc=stamp(),
                kind='LQP-v1 complete independent nonauthor review freeze',
                verdict='PASS within stated scope', verdict_origin='Reviewer-authored analytic report; this program records rather than decides it.',
                mandatory_changes=0, mathematical_blockers=0, unresolved_mathematical_objections=0,
                proof_repairs=0, new_complete_independent_votes=1,
                candidate_freeze_sha256='3984837b559599836ad6e3d0f7c974eb850507979ac9f1769411be5e1dc05eda',
                candidate_main_sha256='5581021d96f89e6bb004c841449ce194d02394f32270118434558ba2b7d3d905',
                prior_preparation_freeze_sha256='70af141a51bea6059b2888ff3d6bc82f9c8385a3534b26b94e8116b1ef49a6ae',
                original_problem='OPEN', resident_bound_count=len(resident),
                external_bound_count=len(audit_result['guarded_objects']), bound_count=len(bound),
                resident_files_including_freeze=sorted([str(p.relative_to(OUT)) for p in resident] + ['review-freeze.json']),
                bound_objects=bound, all_guarded_old_objects_unchanged=True,
                mathematical_programs=0, received_helpers_executed_imported_sourced=0,
                old_peer_remote_writes=0, this_manifest_excludes_its_own_identity=True)
    new_json('review-freeze.json', body)
    print(json.dumps(dict(identity=ident(OUT / 'review-freeze.json'), frozen_utc=body['frozen_utc'],
                          bound_count=len(bound), resident_files=len(resident) + 1), indent=2))


def verify():
    frozen = read(OUT / 'review-freeze.json')
    bad = []
    for row in frozen['bound_objects']:
        p = Path(row['path'])
        p = p if p.is_absolute() else OUT / p
        if not id_equal(ident(p), row):
            bad.append(str(p))
    files = sorted(str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file())
    result = dict(checked_utc=stamp(), identity=ident(OUT / 'review-freeze.json'),
                  bound_checked=len(frozen['bound_objects']), differences=bad,
                  fileset_equal=files == frozen['resident_files_including_freeze'])
    print(json.dumps(result, indent=2))
    return bool(bad or not result['fileset_equal'])


if __name__ == '__main__':
    modes = {'audit': audit, 'freeze': freeze, 'verify': verify}
    sys.exit(modes[sys.argv[1]]() or 0)
