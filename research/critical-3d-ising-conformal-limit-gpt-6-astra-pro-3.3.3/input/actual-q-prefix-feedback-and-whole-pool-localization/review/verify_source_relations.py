"""Independently written direct-source metadata checks. No received code imports."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-review')
COPY = BASE / 'candidate'
PREP = BASE.parent / 'qpf-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def ident(path):
    data = path.read_bytes()
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())

def same_fields(actual, expected):
    tested = [k for k in FIELDS if k in expected]
    assert tested and all(actual[k] == expected[k] for k in tested), (actual, expected)
    return tested

def save(name, value):
    dest = BASE / name
    assert not dest.exists(), dest
    dest.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n')

source_table = json.loads((COPY / 'source-identities.json').read_text())
author_final = json.loads((COPY / 'source-final-verification.json').read_text())
new_rows = []
for r in source_table['remote_copies']:
    body = COPY / r['copied_path']
    wrapped = json.loads((COPY / r['get_evidence']).read_text())
    assert wrapped.get('isError') is False
    source = wrapped['structuredContent']
    actual = ident(body)
    assert source['encoding'] == 'utf-8'
    assert body.read_bytes() == source['content'].encode('utf-8')
    assert actual['git_blob'] == source['sha'] == r['returned_blob']
    same_fields(actual, r)
    assert source['display_url'] == r['display_url']
    final_rows = [x for x in author_final['remote_body_checks'] if x['get_evidence'] == r['get_evidence']]
    assert len(final_rows) == 1
    same_fields(actual, final_rows[0])
    new_rows.append({'copy': r['copied_path'], 'evidence': r['get_evidence'],
                     'identity': actual, 'returned_blob': source['sha'],
                     'display_url': source['display_url'], 'UTF8_and_blob_and_final_record_equal': True,
                     'scope': 'Saved author GET response checked directly; no reviewer network GET.'})

old_rows = []
authority_data = {}
for r in source_table['old_copies']:
    authority_path = Path(r['authority_freeze'])
    if str(authority_path) not in authority_data:
        authority = json.loads(authority_path.read_text())
        member_keys = [k for k in ('bound_objects', 'bound_files', 'files', 'bound')
                       if isinstance(authority.get(k), list)]
        assert len(member_keys) == 1, (authority_path, member_keys)
        authority_data[str(authority_path)] = (authority, member_keys[0])
    authority, key = authority_data[str(authority_path)]
    original = Path(r['original_path'])
    possible = []
    for member in authority[key]:
        p = Path(member['path'])
        normalized = p if p.is_absolute() else authority_path.parent / p
        if normalized.resolve() == original.resolve():
            possible.append(member)
    assert len(possible) == 1, (original, possible)
    actual = ident(original)
    fields = same_fields(actual, possible[0])
    same_fields(actual, r)
    copied = COPY / r['copied_path']
    assert copied.read_bytes() == original.read_bytes()
    final_rows = [x for x in author_final['old_member_and_copy_checks'] if x['copied_path'] == r['copied_path']]
    assert len(final_rows) == 1
    same_fields(actual, final_rows[0])
    old_rows.append({'copy': r['copied_path'], 'original': str(original),
                    'authority_freeze': str(authority_path), 'actual_member_key': key,
                    'actual_member': possible[0], 'compared_fields': fields,
                    'identity': actual, 'member_original_copy_final_equal': True,
                    'scope': 'Only this direct frozen member and authority identity; no whole ancestor package.'})

authority_rows = []
for r in source_table['old_authority_freeze_identities']:
    p = Path(r['path'])
    actual = ident(p)
    same_fields(actual, r)
    final_rows = [x for x in author_final['old_authority_identity_checks'] if x['path'] == str(p)]
    assert len(final_rows) == 1
    same_fields(actual, final_rows[0])
    authority_rows.append({'path': str(p), 'identity': actual,
                           'direct_member_key': authority_data[str(p)][1],
                           'selected_member_count': sum(x['authority_freeze']==str(p) for x in old_rows),
                           'identity_equal': True,
                           'scope': 'Identity and the listed direct members only. GCV main/roles/request not read.'})

old_scope = json.loads((PREP / 'source-scope.json').read_text())
prior_rows = []
for r in old_scope['records']:
    p = COPY / 'sources' / Path(r['authorized_original']).name
    actual = ident(p)
    same_fields(actual, r['identity'])
    assert p.read_bytes() == Path(r['retained_copy']).read_bytes()
    prior_rows.append({'index': r['index'], 'candidate_copy': str(p.relative_to(BASE)),
                       'own_scope_path': str(PREP / 'source-scope.json'),
                       'json_pointer': '/records/'+str(r['index']-1),
                       'own_preparation_category': r['category'],
                       'own_preparation_current_whole': r['current_whole_body_read'],
                       'own_earlier_whole': r['earlier_personal_whole_body_read'],
                       'same_identity_and_exact_bytes': True,
                       'roles_and_vote_scope': r['roles_and_vote_scope']})

checkpoint = json.loads((COPY / 'pre-b17-formation-freeze.json').read_text())
assert len(checkpoint['bound']) == 1
same_fields(ident(COPY / 'pre-b17-formation.md'), checkpoint['bound'][0])
assert checkpoint['frozen_utc'] == '2026-10-12T09:17:06.240116+00:00'

nav = []
body_evidence = {r['evidence'] for r in new_rows}
tree_records = []
for p in sorted((COPY / 'get-evidence').iterdir()):
    rel = str(p.relative_to(COPY))
    if rel in body_evidence:
        continue
    wrapped = json.loads(p.read_text())
    if isinstance(wrapped, list):
        nav.append({'path': rel, 'kind': 'sanitized directory metadata', 'row_count': len(wrapped),
                    'scope': 'Whole seven-row path/blob listing displayed; no underlying extra source read.'})
        continue
    assert wrapped.get('isError') is False
    top = wrapped['structuredContent']
    payload = json.loads(top['content'])
    duplicate = top.get('structuredContent')
    if duplicate is not None:
        assert duplicate['content'] == top['content']
    result = {'path': rel, 'saved_URL': top.get('url', top.get('display_url')),
              'payload_keys': list(payload), 'nested_duplicate_equal': duplicate is not None}
    if isinstance(payload.get('tree'), list):
        result.update(kind='tree metadata', tree_sha=payload['sha'], row_count=len(payload['tree']),
                      truncated=payload.get('truncated'),
                      scope='Parsed tree metadata and directly relevant source leaves; no reading of unlisted mathematical bodies.')
        for member in payload['tree']:
            for source in new_rows:
                if member.get('sha') == source['identity']['git_blob']:
                    tree_records.append({'tree': rel, 'tree_sha': payload['sha'],
                                         'tree_member': member, 'source_copy': source['copy'],
                                         'returned_blob_equal': True})
    elif 'ref' in payload:
        result.update(kind='saved ref', ref=payload['ref'], object=payload['object'],
                      scope='Saved author ref observation, not a fresh reviewer observation.')
    else:
        result.update(kind='saved commit', sha=payload['sha'], tree=payload['tree'],
                      parents=payload['parents'],
                      scope='Saved author commit metadata including displayed contextual commit message; no extra cited main adopted.')
    nav.append(result)

old_locator = (COPY / 'old-source-locators.json').read_bytes()
assert old_locator == (PREP / 'old-source-locators.json').read_bytes()
result = {'checked_utc': datetime.now(timezone.utc).isoformat(),
          'reviewer': '/root/source_response_route', 'operation': 'Self-written UV metadata #2',
          'saved_GET_body_count': len(new_rows), 'old_direct_member_count': len(old_rows),
          'authority_count': len(authority_rows), 'own_preparation_match_count': len(prior_rows),
          'navigation_objects': nav, 'saved_tree_source_relations': tree_records,
          'saved_GET_body_checks': new_rows, 'old_direct_member_checks': old_rows,
          'authority_identity_checks': authority_rows, 'own_prior_reading_links': prior_rows,
          'checkpoint_identity_checked': True, 'old_locator_identical_to_own_frozen_preparation': True,
          'differences': [], 'mathematical_programs': 0, 'received_helpers_execution_import_source': 0,
          'reviewer_new_GET': 0, 'whole_ancestor_packages_reverified': 0,
          'GCV_contact': 'First authorized byte/hash intake at UV1; selected BFV member metadata parsed here only after QPF handoff. Its main/formulas/roles/request remain unread.'}
save('direct-source-verification.json', result)
print(json.dumps({k:result[k] for k in ('checked_utc','saved_GET_body_count','old_direct_member_count','authority_count','own_preparation_match_count')}
                 | {'navigation_objects':len(nav),'saved_tree_source_relations':len(tree_records),'differences':0},ensure_ascii=False))
