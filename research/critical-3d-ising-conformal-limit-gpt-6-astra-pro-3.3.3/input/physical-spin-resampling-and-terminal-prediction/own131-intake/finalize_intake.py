from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'own131-natural-completed-loss-intake'

def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def load(path):
    return json.loads(path.read_text())

def write(name, obj):
    target = HERE / name
    assert not target.exists(), str(target)
    target.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

fixed = load(BASE / 'retained-selected-prefixes-and-proper-q-root-moments-upload1-parent.json')
leaves = {x['path']: x for x in fixed['tree']['tree'] if x['type'] == 'blob'}
rows = load(HERE / 'acquisition-identities.json')
assert len(rows) == 7
for row in rows:
    assert identity((HERE / row['copy_path']).read_bytes()) == {k: row[k] for k in identity(b'')}
    leaf = leaves[row['repository_path']]
    assert leaf['sha'] == row['git_blob'] and leaf['size'] == row['bytes']

pub = load(HERE / 'sources/publication-identities.json')
author = load(HERE / 'sources/author-metadata.json')
review = load(HERE / 'sources/review-metadata.json')
ancestor_rows = []
for row in pub['direct_source_rows']:
    leaf = leaves[row['path']]
    assert row['blob_sha'] == leaf['sha'] and row['bytes'] == leaf['size']
    ancestor_rows.append({k: row[k] for k in ['id', 'path', 'blob_sha', 'bytes', 'LF', 'sha256', 'used_contract']})
assert len(ancestor_rows) == 16

projection = {
    'status': 'selected semantic JSON projection, not full-source reading or new proof review',
    'author': {k: author[k] for k in ['subject', 'source_cutoff', 'author_and_contributions', 'chronology', 'primary_scope', 'remaining_original_obligations']},
    'review': {k: review[k] for k in ['verdict', 'subject_pair', 'review_main', 'author_and_review_chronology', 'independence', 'preserved_prior_boundaries']},
    'publication': {k: pub[k] for k in ['subject', 'adoption_scope', 'source_binding', 'root_review_actual_pair', 'sole_author_actual_acceptance', 'roles', 'immutable_maps', 'boundaries']},
    'direct_ancestor_identity_rows': ancestor_rows,
    'direct_ancestor_tree_binding': 'All sixteen paths/blobs/sizes checked against the present fixed c1ecca tree; their complete source bytes were not freshly fetched or fully reread in this intake.'
}
write('metadata-scope-projection.json', projection)

prep = BASE / 'input-image-record-interface-review/source-preparation'
prep_freeze = load(prep / 'freeze.json')
assert identity((prep / 'freeze.json').read_bytes())['sha256'] == '41ada17283bef1d5845d09ec58083d4340d90417ca8083c1103079e67000df7a'
for row in prep_freeze['objects']:
    actual = identity((prep / row['path']).read_bytes())
    assert actual == {k: row[k] for k in actual}
assert len(prep_freeze['objects']) == 32

write('reading-and-execution.json', {
    'agent': '/root/foundation_audit',
    'role': 'bounded published-source intake; zero new mathematical review votes',
    'source_ref': fixed['head'], 'true_tree': fixed['tree']['sha'],
    'new_full_sources': [
        {'path': 'sources/main.md', 'LF': 256, 'scope': '1-140 then141-256 full; subsequent1-145 reread overlaps'},
        {'path': 'sources/review.md', 'LF': 138, 'scope': 'full1-138'},
        {'path': 'sources/report.md', 'LF': 94, 'scope': 'full1-94'}],
    'fresh_distinct_full_LF': 488,
    'extra_overlapping_main_reread_LF': 145,
    'raw_author_main': 'Exact byte mapping only; complete semantic contents already in canonical main, not double-counted.',
    'metadata': {
        'author_selected_ranges': [[1,158],[665,700]],
        'review_selected_ranges': [[1,108],[439,466]],
        'publication_scope': 'identity/subject/source-binding/roles/immutable-maps/acceptance/concurrent-reading scope/boundaries and execution projected, not whole543LF read',
        'full_LF_claim': False,
        'projection': 'metadata-scope-projection.json'},
    'source_history_not_inherited': 'The publication actors\' 2573 ancestor LF, 954 subject LF and604 review-pair LF remain their reading history; none added to this intake or current parent.',
    'actor_identity_boundary': 'The other thread\'s /root label is not automatically the current parent actor.',
    'earlier_agent_roles': 'GN/NA/FKM/SNC/SRP author and RM/other prior reviewer; no new NWA authorship or independent review supplied.',
    'old_candidate_preparation': {'path': str(prep), 'freeze': identity((prep / 'freeze.json').read_bytes()), 'packet_count': 33, 'all32_bound_objects_rechecked': True, 'chronology': 'Frozen before first NWA body GET. NI IRI-v1 formal frozen identity arrived after complete NWA three-body reading and intake draft, before this final freeze; IRI body/request/ledger not opened or reviewed yet.'},
    'execution': {
        'immutable_fixed_GET_success': 7, 'immutable_fixed_GET_failures': 0,
        'uv_self_authored_metadata_invocations': 2, 'uv_metadata_failures': 0,
        'mathematical_programs': 0, 'enumerations': 0, 'received_helpers_executed': 0,
        'new_primary_retrievals': 0, 'new_review_votes': 0,
        'metadata_navigation_truncation': 'One overbroad rg key-navigation output truncated; not counted as complete semantic reading. Precise ranges/key projection used afterward.',
        'prefreeze_administrative_failures': 'One apply_patch exact-line mismatch, then one functions orchestration template syntax failure; neither wrote files. Actual line inspected and exact replacement then succeeded.',
        'new_writes_scope': 'only this new scratch directory',
        'repo_or_remote_mutations': 0, 'old_packet_mutations': 0,
        'Forum_or_AGENTS2_body_read': False}
})

objects = []
for path in sorted(HERE.rglob('*')):
    if path.is_file():
        assert path.name != 'freeze.json'
        objects.append({'path': str(path.relative_to(HERE)), **identity(path.read_bytes())})
write('freeze.json', {'status': 'bounded read-only NWA131 intake frozen; no new mathematical vote',
                      'source_ref': fixed['head'], 'true_tree': fixed['tree']['sha'],
                      'bound_count': len(objects), 'packet_count': len(objects)+1, 'objects': objects})
for name in ['intake.md', 'freeze.json']:
    print(json.dumps({'path': str(HERE/name), **identity((HERE/name).read_bytes())}, ensure_ascii=False))
print(json.dumps({'bound_count': len(objects), 'packet_count': len(objects)+1,
                  'fresh_full_distinct_LF': 488, 'ancestor_metadata_bindings': len(ancestor_rows)}))
