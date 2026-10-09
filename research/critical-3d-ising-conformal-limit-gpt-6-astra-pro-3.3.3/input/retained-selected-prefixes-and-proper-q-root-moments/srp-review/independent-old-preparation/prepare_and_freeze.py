from pathlib import Path
import hashlib, json, shutil
from datetime import datetime, timezone

R = Path('/workspace/scratch/028fc82c1e64')
A = R / 'selected-sector-retained-mask-followup/source-preparation'
D = R / 'selected-sector-retained-mask-review/source-preparation'

def ident(b):
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'), 'sha256': hashlib.sha256(b).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def dump(p, obj):
    assert not p.exists(), p
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

def checked(p, expected):
    b = p.read_bytes()
    z = ident(b)
    for k, v in z.items():
        assert expected[k] == v, (str(p), k)
    return b

def copy_new(relative, b):
    p = D / relative
    assert not p.exists(), p
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)

assert not (D / 'freeze.json').exists()
assert {str(p.relative_to(D)) for p in D.rglob('*') if p.is_file()} == {'preparation.md'}
af_raw = (A / 'freeze.json').read_bytes()
assert ident(af_raw)['sha256'] == '661e028a02319edd3c85394ca5578e1367590bc458b8cbbb35577b6d835f8a7b'
af = json.loads(af_raw)
old = {x['path']: checked(A / x['path'], x) for x in af['objects']}
assert set(old) | {'freeze.json'} == {str(p.relative_to(A)) for p in A.rglob('*') if p.is_file()}
assert len(old) == 21
srcs = json.loads(old['identities-and-reading.json'])['sources']
retained = {'TH.md', 'TH-review.md', 'SNC-v2.md', 'SNC-review.md'}
rows, bindings, original_checks = [], {}, []
snapshot_path = R / 'minimal-source-hit-and-late-chi-lift-preparation-parent.json'
snapshot_raw = snapshot_path.read_bytes()
snapshot = json.loads(snapshot_raw)
assert snapshot['head'] == 'c32d247a473ce3c0b93639282cd39a6ce75cb67a'
assert snapshot['tree']['sha'] == snapshot['commit']['tree']['sha'] == '41597f6773c4cdf7d1bc1ece895295b11558c2b2'
assert not snapshot['tree']['truncated']
leafmap = {x['path']: x for x in snapshot['tree']['tree']}
for s in srcs:
    b = checked(A / s['path'], s)
    origin = Path(s['origin'])
    assert origin.read_bytes() == b
    role = 'retained complete personal reading' if s['alias'] in retained else 'fresh complete personal reading'
    binding = dict(s['binding'])
    if 'binding_path' in binding:
        bp = Path(binding['binding_path'])
        bb = checked(bp, binding['binding_identity'])
        dest = 'upstream-bindings/' + binding['binding_identity']['git_blob'] + '.json'
        bindings[dest] = bb
        binding['archived_binding'] = dest
    else:
        leaf = binding['tree_leaf']
        assert leafmap[leaf['path']] == leaf
        assert leaf['sha'] == s['git_blob'] and leaf['size'] == len(b)
        binding['independent_existing_tree_identity'] = ident(snapshot_raw)
    copy_new('sources/' + s['alias'], b)
    rows.append({'alias': s['alias'], 'path': 'sources/' + s['alias'], 'original_path': str(origin), **ident(b), 'complete_personal_coverage': True, 'range': [1, s['LF']], 'reading': role, 'fresh_LF': 0 if s['alias'] in retained else s['LF'], 'retained_disjoint_LF': s['LF'] if s['alias'] in retained else 0, 'upstream_binding': binding})
    original_checks.append({'path': str(origin), **ident(b)})
assert len(rows) == 16 and sum(x['LF'] for x in rows) == 3049
assert sum(x['fresh_LF'] for x in rows) == 2437
assert sum(x['retained_disjoint_LF'] for x in rows) == 612
assert len(bindings) == 8
for p, b in bindings.items(): copy_new(p, b)
for p, b in old.items():
    if p.startswith('acquisition/'):
        copy_new(p, b)
copy_new('prepare_and_freeze.py', Path(__file__).read_bytes())
dump(D / 'read-scope-and-identities.json', {'reader': '/root', 'new_candidate_received_before_freeze': False, 'source_count': 16, 'complete_source_LF': 3049, 'fresh_source_LF': 2437, 'retained_source_LF': 612, 'new_ancestor_votes': 0, 'sources': rows, 'roles': {'current_root': 'research question, coordination and old source reading; no candidate proof contribution', 'TH': 'prior current-root complete nonauthor review, retained without another vote', 'SNC': 'current-root complete final-main/review publication reception, zero extra review vote', 'historical_actor_names': 'kept separate, no cross-thread identity inference'}, 'read_incidents': [{'initial_combined_display': 'SIE main/review and FD main/review overflow: 2631-token SIE omission and separate omitted FD item', 'resolved': True, 'repairs': {'SIE.md': [[1,250],[251,499]], 'SIE-review.md': [[1,188]], 'FD.md': [[1,150],[151,333]], 'FD-review.md': [[1,94]]}, 'missing_lines_counted_as_read': 0}], 'unadopted': ['new SRP candidate, request, contribution or proof outline', 'deeper unlisted ancestors and primary papers', 'RUI-based H-family cubic clock tail as a new proof premise', 'SA standalone manuscript from the shared HC review']})
dump(D / 'verification.json', {'author_old_preparation': {'path': str(A), 'freeze': ident(af_raw), 'files': 22, 'all_bound_files_exact': True}, 'source_originals': original_checks, 'FD_actual_fixed_tree': {'path': str(snapshot_path), 'identity': ident(snapshot_raw), 'head': snapshot['head'], 'true_tree': snapshot['tree']['sha'], 'two_exact_leaves_checked': True, 'fresh_remote_observation': False}, 'originals_unchanged': True})
dump(D / 'execution.json', {'frozen_at': datetime.now(timezone.utc).isoformat(), 'self_written_uv_metadata_reads_success': 2, 'self_written_uv_copy_hash_freeze_success': 1, 'uv_metadata_failures': 0, 'mathematical_programs': 0, 'received_helpers': 0, 'new_GETs': 0, 'inherited_FD_fixed_GET_receipts': 2, 'new_primary_reads': 0, 'repo_mutations': 0, 'remote_mutations': 0, 'candidate_before_preparation': False})
for p, b in old.items(): assert (A / p).read_bytes() == b
assert (A / 'freeze.json').read_bytes() == af_raw
objects = [{'path': str(p.relative_to(D)), **ident(p.read_bytes())} for p in sorted(D.rglob('*')) if p.is_file()]
dump(D / 'freeze.json', {'status': 'independent old-source preparation before new candidate exposure; no review verdict', 'bound_count': len(objects), 'packet_count': len(objects)+1, 'objects': objects})
print(json.dumps({'path': str(D), 'files': len(objects)+1, 'bound_count': len(objects), 'preparation': ident((D/'preparation.md').read_bytes()), 'freeze': ident((D/'freeze.json').read_bytes()), 'fresh_LF': 2437, 'retained_LF': 612, 'candidate_exposed': False, 'old_author_22_files_unchanged': True}))
