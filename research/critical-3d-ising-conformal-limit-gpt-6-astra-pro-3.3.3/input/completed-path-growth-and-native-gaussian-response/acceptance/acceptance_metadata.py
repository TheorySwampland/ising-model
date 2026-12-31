"""New selected-author PGR reception metadata only; no imported project helper.

This reads declared UTF-8 objects, compares identities and JSON relationships,
and inventories labels. It does not evaluate any mathematical statement.
Only this new acceptance directory may receive writes, always exclusively.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import re
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-selected-spin-route/pgr-review-author-acceptance'
REVIEW = BASE / 'oct11-main-frontier-audit/pgr-review'
AUTHOR = BASE / 'oct11-selected-spin-route/next-actual-contact-growth-comparison'
PREP = BASE / 'oct11-main-frontier-audit/pgr-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
PINS = {
    REVIEW / 'review-freeze.json': {
        'bytes': 74906, 'LF': 1981,
        'sha256': '3c33cbcd6fcaeff3c27ce2f90e5fdcd24451209feca5ae3ee77963026fdb5bfc',
        'git_blob': '74ac14844bc69e32c71e0daf62a6629df2513d21'},
    REVIEW / 'complete-independent-review.md': {
        'bytes': 26201, 'LF': 151,
        'sha256': '5f6c5c61ae4b99d6edb37d88c0aeb8521b5d719c48d75fa427e7dae85f5f437b',
        'git_blob': '588519aba3b7ddbd2eee5c062b5de783d8472462'},
    AUTHOR / 'pgr-freeze.json': {
        'bytes': 34827, 'LF': 1083,
        'sha256': '97817cd16de3edf165f212c67aae173dd346caf89830a2cb7b10440abba51107',
        'git_blob': '38f6fc2f428a89f6b5959faacd2f1b0374e67dde'},
    AUTHOR / 'completed-path-growth-and-native-gaussian-response.md': {
        'bytes': 27269, 'LF': 316,
        'sha256': '76b0f05bc45386a888d775fbb96f87b7978bc96efbc995ba1c65a1a4555cc6c3',
        'git_blob': '46d37995caa6a9059a88efefca1fbebb5a7ba203'},
    PREP / 'preparation-freeze.json': {
        'sha256': '2185f3b30a89c902cfa1bbece8ea94741ee7186214110799d38903135621e167'}}


def now():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def absolute(base, value):
    value = Path(value)
    return value if value.is_absolute() else base / value


def selected_identity(record):
    record = record.get('identity', record)
    return {k: record[k] for k in FIELDS if k in record}


def write_new(name, data):
    path = OUT / name
    if not path.parent.resolve().is_relative_to(OUT.resolve()):
        raise ValueError('Output outside this acceptance directory')
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


def audit():
    if (OUT / 'acceptance-freeze.json').exists():
        raise ValueError('Acceptance already frozen')
    checks = []
    guarded = {}

    def compare(category, label, actual, expected):
        row = {'category': category, 'item': str(label), 'equal': actual == expected}
        if not row['equal']:
            def printable(value):
                if isinstance(value, bytes):
                    return {'bytes': len(value), 'sha256': hashlib.sha256(value).hexdigest()}
                if isinstance(value, set):
                    return sorted(value)
                return value
            row.update(actual=printable(actual), expected=printable(expected))
        checks.append(row)

    def guard(category, path, expected):
        path = Path(path)
        actual = identity(path)
        guarded[str(path)] = actual
        expected = selected_identity(expected)
        compare(category, path, {k: actual[k] for k in expected}, expected)
        return actual

    for path, pin in PINS.items():
        guard('formal_pins', path, pin)
    rf = read_json(REVIEW / 'review-freeze.json')
    af = read_json(AUTHOR / 'pgr-freeze.json')
    pf = read_json(PREP / 'preparation-freeze.json')
    review_map = {str(absolute(REVIEW, r['path'])): r for r in rf['bound_objects']}
    author_map = {str(absolute(AUTHOR, r['path'])): r for r in af['bound_objects']}
    prep_map = {str(absolute(PREP, r['path'])): r for r in pf['bound_objects']}
    for name, root, frozen, members, file_key, expected_count in [
        ('review', REVIEW, rf, review_map, 'resident_files_including_this_freeze', 133),
        ('author', AUTHOR, af, author_map, 'resident_files_including_freeze', 94)]:
        compare(name + '_inventory', 'binding count', len(members), expected_count)
        compare(name + '_inventory', 'declared count', frozen['bound_count'], expected_count)
        for path, member in members.items():
            guard(name + '_binding', path, member)
        files = sorted(str(p.relative_to(root)) for p in root.rglob('*') if p.is_file())
        compare(name + '_inventory', 'complete resident fileset', files, sorted(frozen[file_key]))
    intake = read_json(REVIEW / 'candidate-intake-verification.json')
    objects = read_json(REVIEW / 'source-and-object-coverage.json')
    relations = read_json(REVIEW / 'source-relation-verification.json')
    prior = read_json(REVIEW / 'prefreeze-verification.json')
    sources = read_json(AUTHOR / 'source-identities.json')
    locator = read_json(AUTHOR / 'old-source-locators.json')
    prep_sources = read_json(PREP / 'source-reading-coverage.json')
    coverage = read_json(REVIEW / 'formula-and-claim-coverage.json')
    for row in intake['current_exact_top_level_copies']:
        guard('received_copy_identity', row['copy'], row['identity'])
        compare('received_copy_body', row['copy'], Path(row['copy']).read_bytes(),
                Path(row['original']).read_bytes())
    for row in intake['bound_objects']:
        original = author_map[row['path']]
        compare('intake_author_relation', row['path'], row['identity'], selected_identity(original))
        compare('intake_expected_relation', row['path'], row['expected_fields'], list(FIELDS))
    for row in objects['delivered_bound_objects']:
        compare('object_scope_identity', row['path'], row['identity'], selected_identity(author_map[row['path']]))
    compare('object_scope_inventory', 'paths', set(r['path'] for r in objects['delivered_bound_objects']), set(author_map))
    for row in objects['immutable_preparation_evidence']:
        guard('selected_preparation_identity', row['path'], row['identity'])
        if Path(row['path']).name != 'preparation-freeze.json':
            compare('selected_preparation_member', row['path'], row['identity'],
                    selected_identity(prep_map[row['path']]))
    source_map = {str(AUTHOR / r['path']): r for r in sources['fresh_copies'] + sources['retained_old_copies']}
    locator_map = {r['absolute_path']: r for r in locator['sources']}
    prior_source_map = {r['path']: r for r in prep_sources['source_records']}
    for row in objects['source_records']:
        path = row['path']
        guard('source_current_body', path, row['identity'])
        compare('source_manifest', path, row['identity'], selected_identity(source_map[path]))
        compare('source_locator', path, selected_identity(locator_map[path]),
                {k: row['identity'][k] for k in selected_identity(locator_map[path])})
        old = prior_source_map[path]
        compare('review_preparation_identity', path, row['identity'], old['identity'])
        compare('review_preparation_fields', path, row['original_locator_fields'], old['locator_fields'])
        scope = row['immutable_preparation_scope']
        expected = {
            'current_complete_body_read_in_preparation': old['current_complete_body_read'],
            'complete_read_evidence_in_preparation': old['current_complete_read_evidence'],
            'same_person_prior_complete_body_reused': old['same_person_prior_complete_body_reused'],
            'reuse_record_key': old['reuse_record_key'],
            'semantic_scope': old['current_semantic_scope'],
            'version_and_adoption_boundary': old['version_and_adoption_boundary'],
            'authority_locator_not_dereferenced_at_that_time': old['authority_path_is_locator_only_not_dereferenced']}
        compare('review_preparation_scope_projection', path, scope, expected)
    for row in intake['old_preparation_source_guards']:
        old = prior_source_map[row['path']]
        compare('intake_preparation_guard', row['path'],
                [row['identity'], row['same_actor_current_complete_read'], row['same_actor_prior_complete_reuse']],
                [old['identity'], old['current_complete_body_read'], old['same_person_prior_complete_body_reused']])
    for row in relations['fresh_saved_returned_bodies_and_blobs']:
        wrapper = read_json(row['saved_wrapper'])
        guard('saved_GET_wrapper', row['saved_wrapper'], row['wrapper_identity'])
        compare('saved_GET_body', row['key'], wrapper['content'].encode('utf-8'), Path(row['source']).read_bytes())
        compare('saved_GET_blob', row['key'], wrapper['sha'], identity(row['source'])['git_blob'])
        compare('saved_GET_return_fields', row['key'],
                [wrapper['encoding'], wrapper['sha'], wrapper['display_url'], wrapper['display_title']],
                [row['returned_encoding'], row['returned_blob'], row['display_url'], row['display_title']])
        if 'request' in wrapper:
            compare('saved_GET_request', row['key'], wrapper['request'], row['request'])
        else:
            compare('saved_GET_fixed_scalar', row['key'], wrapper['request_fixed_ref'], row['request']['ref'])
        source = source_map[row['source']]
        compare('saved_GET_source_request', row['key'],
                [row['request']['repository_full_name'], row['request']['path'], row['request']['ref']],
                ['TheorySwampland/ising-model', source['repo_path'], source['fixed_ref']])
    for row in relations['old_authority_identities']:
        guard('three_old_authority_identities', row['path'], row['identity'])
    for row in relations['old_copy_member_relations']:
        authority_path = Path(row['authority'])
        authority = read_json(authority_path)
        matches = [r for r in authority[row['authority_member_array']]
                   if absolute(authority_path.parent, r['path']) == Path(row['original_old_member'])]
        compare('selected_old_member_count', row['key'], len(matches), 1)
        if len(matches) == 1:
            compare('selected_old_member_row', row['key'], matches[0], row['selected_frozen_member'])
            compare('selected_old_member_identity', row['key'], selected_identity(matches[0]), row['identity'])
        compare('selected_old_copy_bytes', row['key'], Path(row['candidate_copy']).read_bytes(),
                Path(row['original_old_member']).read_bytes())
    publication = read_json(AUTHOR / 'sources/source17.json')['frozen_publication_identities']
    for row in relations['source17_publication_relations']:
        compare('publication_selected_metadata', row['key'], publication[row['repo_relative_path']], row['source17_identity'])
        compare('publication_current_triple', row['key'],
                {k: row['current_copy_identity'][k] for k in row['fields_checked']}, row['source17_identity'])
    for row in relations['original_old_locator_relations']:
        compare('review_locator_relation', row['path'], row['identity'], selected_identity(source_map[row['path']]))
    unit = read_json(AUTHOR / 'get-evidence/unit-get.json')['body']
    for row in relations['saved_tree_relations']:
        tree_wrapper = read_json(row['file'])
        body = tree_wrapper['body'] if 'body' in tree_wrapper else tree_wrapper['tree']
        compare('saved_tree_header', row['branch'], [body['sha'], body['truncated'], len(body['tree'])],
                [row['tree_sha'], row['truncated'], row['leaf_count']])
        compare('saved_tree_unit_link', row['branch'], [r['sha'] for r in unit if r['name'] == row['branch']], [row['tree_sha']])
        leaves = {r['path']: r for r in body['tree']}
        for match in row['relevant_bound_source_leaf_matches']:
            compare('saved_tree_selected_leaf', match['key'], leaves[match['leaf']['path']], match['leaf'])
            compare('saved_tree_source_identity', match['key'],
                    [match['leaf']['sha'], match['leaf']['size']],
                    [match['source_identity']['git_blob'], match['source_identity']['bytes']])
    h = read_json(AUTHOR / 'get-evidence/head-get.json')['body']
    p = read_json(AUTHOR / 'get-evidence/parent-get.json')['body']
    declared = relations['saved_head_parent_scope']
    compare('saved_commit_link', 'head/parent/tree',
            [h['sha'], h['tree']['sha'], h['parents'][0]['sha'], p['sha'], p['tree']['sha']],
            [declared['head'], declared['head_tree'], declared['parent'], declared['parent'], declared['parent_tree']])
    entry = source_map[str(AUTHOR / 'sources/peer-entry.md')]
    compare('saved_unit_entry', 'ENTRY.md',
            [[r['sha'], r['size']] for r in unit if r['name'] == 'ENTRY.md'],
            [[entry['git_blob'], entry['bytes']]])
    for row in prior['resident_inputs_before_this_result']:
        guard('review_prefreeze_resident_guard', row['path'], row['identity'])
    for row in prior['external_bound_objects']:
        compare('review_prefreeze_external_relation', row['path'], row, review_map[row['path']])
    compare('review_prefreeze_external_inventory', 'exact paths',
            set(r['path'] for r in prior['external_bound_objects']),
            set(p for p in review_map if not Path(p).is_relative_to(REVIEW)))
    main = (AUTHOR / 'completed-path-growth-and-native-gaussian-response.md').read_text(encoding='utf-8')
    tags = re.findall(r'\\tag\{(PGR\d+)\}', main)
    compare('coverage_inventory', '25 displayed labels', tags, ['PGR' + str(i) for i in range(1, 26)])
    compare('coverage_inventory', 'formula coverage labels', [r['tag'] for r in coverage['formula_records']], tags)
    compare('coverage_inventory', 'unnumbered identifiers', [r['id'] for r in coverage['unnumbered_claim_records']],
            ['U' + str(i).zfill(2) for i in range(1, 29)])
    compare('coverage_inventory', 'sections', [r['section'] for r in coverage['sections']], list(range(1, 9)))
    compare('coverage_inventory', 'requests', [r['group'] for r in coverage['request_groups']], list(range(1, 11)))
    compare('chronology', 'preparation before reviewer opening', pf['frozen_utc'] < read_json(REVIEW / 'opening-contact.json')['opened_utc'], True)
    summary = {'actor': '/root/selected_spin_route', 'role': 'PGR author reception; zero new independent votes',
               'verified_utc': now(), 'kind': 'Fresh self-written metadata audit, not mathematical testing',
               'review_bound_checked': 133, 'author_bound_checked': 94,
               'review_files': len(rf['resident_files_including_this_freeze']),
               'author_files': len(af['resident_files_including_freeze']),
               'exact_top_level_copies': len(intake['current_exact_top_level_copies']),
               'source_records': len(objects['source_records']), 'saved_GET_bodies': 24,
               'old_selected_copy_members': 14, 'old_authority_identities': 3,
               'publication_triples': 7, 'tree_selected_leaves': 18,
               'selected_reviewer_preparation_evidence': 9,
               'unique_guarded_files': len(guarded), 'checks': len(checks),
               'differences': sum(not r['equal'] for r in checks),
               'category_counts': dict(Counter(r['category'] for r in checks)),
               'received_helpers_run_import_source': 0, 'mathematical_programs': 0,
               'new_remote_GETs': 0, 'old_or_peer_or_remote_writes': 0,
               'root_or_reviewer_results_inherited': False,
               'deep_ancestor_packages_replayed': 0, 'original_problem': 'OPEN'}
    result = {'summary': summary, 'checks': checks,
              'guarded_objects': [{'path': path, 'identity': pin} for path, pin in sorted(guarded.items())]}
    write_new('metadata/author-verification.json', result)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if summary['differences']:
        print(json.dumps([r for r in checks if not r['equal']], ensure_ascii=False, default=str))
        return 1
    return 0


def freeze():
    audit_result = read_json(OUT / 'metadata/author-verification.json')
    if audit_result['summary']['differences']:
        raise ValueError('Cannot freeze an unresolved identity audit')
    external = [REVIEW / name for name in (
        'review-freeze.json', 'complete-independent-review.md', 'source-and-role-scope.md',
        'execution-and-contact.md', 'final-readback.md', 'formula-and-claim-coverage.json',
        'source-and-object-coverage.json', 'source-relation-verification.json',
        'candidate-intake-verification.json', 'prefreeze-verification.json',
        'failure-and-repair-log.json', 'review-formatting-repair.json',
        'opening-contact.json', 'late-coordination-contact.json')]
    external += [AUTHOR / name for name in (
        'pgr-freeze.json', 'completed-path-growth-and-native-gaussian-response.md',
        'source-reading-and-contributions.md', 'complete-independent-review-request.md',
        'execution-and-contact.md', 'author-readback.md', 'source-identities.json',
        'old-source-locators.json', 'opening-contact.json')]
    external += [PREP / 'preparation-freeze.json', PREP / 'source-reading-coverage.json']
    unchanged = []
    for row in audit_result['guarded_objects']:
        if identity(row['path']) != row['identity']:
            unchanged.append(row['path'])
    if unchanged:
        raise ValueError('Objects changed after actual audit: ' + repr(unchanged))
    resident = sorted(p for p in OUT.rglob('*') if p.is_file())
    records = [{'path': str(p.relative_to(OUT)), 'kind': 'resident', **identity(p)} for p in resident]
    records += [{'path': str(p), 'kind': 'external_exact_reused_object', **identity(p)} for p in external]
    data = {'actor': '/root/selected_spin_route', 'frozen_utc': now(),
            'kind': 'PGR post-review author acceptance; immutable separate late record',
            'author_response': 'Accept complete stated-scope PASS; no objection and no requested repair',
            'reviewer': '/root/main_frontier_audit', 'existing_PGR_nonauthor_votes': 1,
            'new_independent_votes': 0, 'candidate_modified': False, 'original_problem': 'OPEN',
            'bound_count': len(records), 'resident_bound_count': len(resident),
            'external_bound_count': len(external),
            'resident_files_including_this_freeze': sorted([str(p.relative_to(OUT)) for p in resident] + ['acceptance-freeze.json']),
            'all_previous_audit_objects_unchanged': True, 'previous_audit_unique_files': len(audit_result['guarded_objects']),
            'scope': 'Direct exact references reused; no old package copied or status rewritten',
            'mathematical_programs': 0, 'received_helpers_run_import_source': 0,
            'bound_objects': records, 'this_freeze_excludes_own_identity': True}
    write_new('acceptance-freeze.json', data)
    print(json.dumps({'freeze': identity(OUT / 'acceptance-freeze.json'), 'bound_count': len(records),
                      'resident_files': len(resident) + 1, 'frozen_utc': data['frozen_utc']}, indent=2))


def verify_frozen():
    p = OUT / 'acceptance-freeze.json'
    d = read_json(p)
    bad = [r['path'] for r in d['bound_objects'] if identity(absolute(OUT, r['path'])) != selected_identity(r)]
    actual_files = sorted(str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file())
    print(json.dumps({'verified_utc': now(), 'freeze': identity(p), 'bound_checked': len(d['bound_objects']),
                      'binding_differences': bad,
                      'fileset_equal': actual_files == d['resident_files_including_this_freeze']}, indent=2))
    return bool(bad or actual_files != d['resident_files_including_this_freeze'])


if __name__ == '__main__':
    commands = {'audit': audit, 'freeze': freeze, 'verify': verify_frozen}
    sys.exit(commands[sys.argv[1]]() or 0)
