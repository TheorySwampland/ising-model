"""Reviewer-authored file identity/provenance checks only; no mathematics.

Reads delivered immutable data. Never imports or executes received code.
Only writes this review's new relation record, with exclusive creation.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pgr-review')
CANDIDATE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-actual-contact-growth-comparison')
PREP = OUT.parent / 'pgr-review-preparation'
REF = 'f1c2534a665ed02c2f17a0fa83840830832c4842'
REPOSITORY = 'TheorySwampland/ising-model'
PREFIX = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def data(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def identity(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'),
                final_LF=raw.endswith(b'\n'), sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest())

def check_identity(path, declared):
    actual = identity(path)
    differences = {key: [declared[key], actual[key]] for key in FIELDS
                   if key in declared and declared[key] != actual[key]}
    assert not differences, (str(path), differences)
    return actual

def absolute(base, value):
    path = Path(value)
    return path if path.is_absolute() else base / path

manifest = data(CANDIDATE / 'source-identities.json')
assert manifest['fixed_ref'] == REF
fresh = []
for row in manifest['fresh_copies']:
    source = CANDIDATE / row['path']
    wrapper = CANDIDATE / row['get_evidence']
    item = data(wrapper)
    copied = check_identity(source, row)
    assert item['encoding'] == 'utf-8'
    assert source.read_bytes() == item['content'].encode('utf-8')
    assert copied['git_blob'] == item['sha'] == row['returned_blob']
    if 'request' in item:
        request = item['request']
        request_scope = 'Explicit saved request dictionary inspected; no new reviewer GET'
        assert request == {'repository_full_name': REPOSITORY, 'path': row['repo_path'], 'ref': REF, 'encoding': 'utf-8'}
    else:
        request = {'repository_full_name': REPOSITORY, 'path': row['repo_path'], 'ref': item['request_fixed_ref']}
        request_scope = 'Saved fixed-ref scalar and exact returned display URL inspected; original request dictionary is not present'
        assert item['request_fixed_ref'] == REF
    expected_url = 'https://github.com/' + REPOSITORY + '/blob/' + REF + '/' + row['repo_path']
    assert item['display_url'] == expected_url
    fresh.append({'key': row['key'], 'source': str(source), 'identity': copied,
                  'saved_wrapper': str(wrapper), 'wrapper_identity': identity(wrapper),
                  'request': request, 'request_scope': request_scope,
                  'returned_encoding': item['encoding'], 'returned_blob': item['sha'],
                  'display_url': item['display_url'], 'display_title': item['display_title'],
                  'returned_body_exact_copy': True, 'returned_blob_exact_copy': True,
                  'source_body_scope': 'Same-person complete old-source read/reuse fixed before PGR; duplicate escaped wrapper body not a second reading',
                  'differences': {}})
assert len(fresh) == 24

authorities = []
old_members = []
for authority_row in manifest['old_authority_identities']:
    authority = Path(authority_row['path'])
    aid = check_identity(authority, authority_row)
    obj = data(authority)
    array_key = next(key for key in ('bound_objects', 'bindings', 'objects') if isinstance(obj.get(key), list))
    wanted = [r for r in manifest['retained_old_copies'] if r['authority_path'] == str(authority)]
    for row in wanted:
        original = Path(row['original_path'])
        copy = CANDIDATE / row['path']
        found = [r for r in obj[array_key]
                 if r.get('path', r.get('absolute_path')) is not None
                 and absolute(authority.parent, r.get('path', r.get('absolute_path'))) == original]
        assert len(found) == 1, (str(original), len(found))
        oid = check_identity(original, found[0])
        assert check_identity(copy, row) == oid
        assert original.read_bytes() == copy.read_bytes()
        old_members.append({'key': row['key'], 'candidate_copy': str(copy), 'original_old_member': str(original),
                            'authority': str(authority), 'authority_member_array': array_key,
                            'selected_frozen_member': found[0], 'identity': oid,
                            'original_copy_member_match': True, 'differences': {}})
    authorities.append({'path': str(authority), 'identity': aid, 'selected_old_member_count': len(wanted),
                        'scope': 'Exact raw identity and only the expressly delivered old member rows; other bound payloads not opened or reverified',
                        'new_candidate_mathematical_body_read': False, 'deep_package_replay': False, 'differences': {}})
assert len(authorities) == 3 and len(old_members) == 14

source17 = data(CANDIDATE / 'sources/source17.json')['frozen_publication_identities']
publication = []
for row in manifest['publication7_comparison']:
    source = next(item for item in manifest['fresh_copies'] if item['key'] == row['key'])
    relative = source['repo_path'].removeprefix(PREFIX)
    old = source17[relative]
    current = check_identity(CANDIDATE / source['path'], old)
    assert all(current[key] == old[key] for key in ('bytes', 'sha256', 'git_blob'))
    assert row['source17_sha256'] == row['actual_sha256'] == current['sha256'] and row['equal'] is True
    publication.append({'key': row['key'], 'repo_relative_path': relative, 'source17_identity': old,
                        'current_copy_identity': current, 'fields_checked': ['bytes', 'sha256', 'git_blob'],
                        'current_compared_metadata_equal': True, 'historical_author_review_status_not_rewritten': True,
                        'new_proof_vote': False, 'differences': {}})
assert len(publication) == 7

locator = data(CANDIDATE / 'old-source-locators.json')
assert (CANDIDATE / 'old-source-locators.json').read_bytes() == (PREP / 'received-old-source-locators.json').read_bytes()
all_sources = {str(CANDIDATE / row['path']): row for row in manifest['fresh_copies'] + manifest['retained_old_copies']}
assert set(all_sources) == {row['absolute_path'] for row in locator['sources']}
locator_rows = []
for row in locator['sources']:
    source = Path(row['absolute_path'])
    sid = check_identity(source, row)
    declared = all_sources[str(source)]
    assert all(sid[key] == declared[key] for key in FIELDS)
    locator_rows.append({'path': str(source), 'identity': sid, 'candidate_manifest_and_old_locator_equal': True,
                         'scope': 'Same offered old body; no source-before-candidate chronology rewrite', 'differences': {}})
assert len(locator_rows) == 38

evidence = CANDIDATE / 'get-evidence'
head = data(evidence / 'head-get.json')
parent = data(evidence / 'parent-get.json')
unit = data(evidence / 'unit-get.json')
assert head['isError'] is False and parent['isError'] is False and unit['isError'] is False
assert head['body']['sha'] == REF
assert head['body']['parents'][0]['sha'] == parent['body']['sha'] == '2c2a32be776f7cb38c61e952ee1667ad3d2983d3'
assert unit['source_url'].endswith('?ref=' + REF)
unit_map = {row['name']: row for row in unit['body']}
assert unit_map['ENTRY.md']['sha'] == next(row['returned_blob'] for row in fresh if row['key'] == 'peer-entry')
tree_records = []
for name, branch in [('work-get.json', 'work'), ('msg-get.json', 'msg'), ('output-tree.json', 'output')]:
    wrapper = data(evidence / name)
    tree = wrapper['body'] if 'body' in wrapper else wrapper['tree']
    assert tree['truncated'] is False and tree['sha'] == unit_map[branch]['sha']
    leaves = {row['path']: row for row in tree['tree']}
    matches = []
    for row in fresh:
        request_path = row['request']['path']
        source_prefix = PREFIX + branch + '/'
        if not request_path.startswith(source_prefix):
            continue
        leaf = leaves[request_path[len(source_prefix):]]
        assert leaf['sha'] == row['identity']['git_blob'] and leaf['size'] == row['identity']['bytes']
        matches.append({'key': row['key'], 'leaf': leaf, 'source_identity': row['identity'], 'differences': {}})
    tree_records.append({'file': str(evidence / name), 'identity': identity(evidence / name),
                         'branch': branch, 'tree_sha': tree['sha'], 'truncated': tree['truncated'],
                         'leaf_count': len(tree['tree']), 'relevant_bound_source_leaf_matches': matches,
                         'unrelated_leaf_body_reading': False,
                         'scope': 'Full byte guard; header and selected actual old-source leaf fields read. No unrelated leaf payloads fetched.',
                         'differences': {}})

result = {
    'actor': '/root/main_frontier_audit', 'verified_utc': datetime.now(timezone.utc).isoformat(),
    'kind': 'Independent current PGR source relation check; metadata only, separate from mathematical review',
    'candidate_source_manifest': {'path': str(CANDIDATE / 'source-identities.json'), 'identity': identity(CANDIDATE / 'source-identities.json')},
    'fixed_ref': REF, 'fresh_saved_returned_bodies_and_blobs': fresh,
    'old_copy_member_relations': old_members, 'old_authority_identities': authorities,
    'source17_publication_relations': publication, 'original_old_locator_relations': locator_rows,
    'saved_head_parent_scope': {'head': REF, 'head_tree': head['body']['tree']['sha'],
                              'parent': parent['body']['sha'], 'parent_tree': parent['body']['tree']['sha'],
                              'head_parent_relation_checked': True, 'unit_entry_returned_identity_checked': True,
                              'read_scope': 'Saved metadata, including commit messages/titles; no new source proof payloads or live GET'},
    'saved_tree_relations': tree_records,
    'counts': {'fresh_saved_bodies': 24, 'explicit_saved_request_dictionaries': 21, 'saved_ref_and_returned_url_only': 3,
               'old_selected_members': 14, 'authority_raw_identities': 3, 'publication_triples': 7,
               'locator_objects': 38, 'head_parent_and_unit_wrappers': 3, 'selected_tree_wrappers': 3,
               'tree_bound_source_leaf_matches': sum(len(row['relevant_bound_source_leaf_matches']) for row in tree_records)},
    'new_remote_GETs': 0, 'new_primary_reading': False, 'deep_ancestor_replay': False,
    'received_helpers_executed_imported_sourced': 0, 'mathematical_programs': 0,
    'root_or_author_checks_inherited': False, 'original_frozen_remote_peer_writes': 0,
    'reviewer_metadata_execution_history': 'First attempt failed before any output write because the reviewer assumed a three-field saved request; all 21 actual requests also contain encoding=utf-8. The complete request fields were then inspected and the reviewer-owned assertion corrected. This is not a candidate/source repair.',
    'identity_or_relation_differences': 0, 'mathematical_verdict_implied': False
}
target = OUT / 'source-relation-verification.json'
with target.open('x', encoding='utf-8', newline='\n') as handle:
    handle.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'written': str(target), 'identity': identity(target), 'counts': result['counts'],
                  'identity_or_relation_differences': 0, 'mathematical_programs': 0}, ensure_ascii=False))
