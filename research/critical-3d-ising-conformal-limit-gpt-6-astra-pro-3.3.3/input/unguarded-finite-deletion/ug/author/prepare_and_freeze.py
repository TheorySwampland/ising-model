"""UG document/source identity preparation only. No mathematical computation."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'unguarded-core-kl-followup'

def ident(path):
    b = path.read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def save(path, content):
    assert OUT in path.parents
    if path.exists():
        assert path.read_bytes() == content, f'refuse differing overwrite: {path}'
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

def dump(path, obj):
    save(path, (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode())

packets = {
    'CP': ('history-compensator-partition-followup', '68e12ef0f591d60c73cb036d6e2c59bd76d71ca008235aabae5cdd5189519f83'),
    'CO': ('core-reference-occupation-followup', '2c7b6270779d216bac08650b8762b1b37821dfaa551bafd690542dfe2dbab27d'),
    'CO-review': ('core-reference-occupation-review', 'd0b050551a2e7a4d0cfc0a10ef1f3aecef30d8cbfb4bc861ba86b0d1a50ed349'),
    'CK': ('core-kl-payment-followup', '22d3ca8a08173a6d14eab28dd8eeee4570db8e4f9ea7a4bf6390ce2d9230c576'),
    'CK-review': ('core-kl-payment-review', '66092d481aec453f3a6bc8d337a631b343146cc53b25c12cbf4c0f2f735ebcbf'),
    'BS': ('bulk-small-dose-quotient', 'b8a0b1794956d934ee0d57ffafc583746b7ed8e3f1dffbc9e8badc715e6346e6'),
}
checked = {}
bound = {}
for key, (directory, pin) in packets.items():
    root = BASE / directory
    fp = root / 'freeze.json'
    assert ident(fp)['sha256'] == pin, key
    obj = json.loads(fp.read_text())
    rows = obj.get('objects', obj.get('files'))
    assert isinstance(rows, list)
    bound[key] = {r['path']: r for r in rows}
    for row in rows:
        got = ident(root / row['path'])
        for field in ('bytes', 'LF', 'CR', 'sha256'):
            assert got[field] == row[field], (key, row['path'], field)
        assert got['git_blob'] == row.get('git_blob', row.get('blob')), (key, row['path'])
    save(OUT / 'provenance' / (key + '-freeze.json'), fp.read_bytes())
    checked[key] = {'source_freeze': str(fp), **ident(fp), 'bound_objects_verified': len(rows),
                    'semantic_scope': 'Metadata verification only; actual source reading is listed individually.'}

# key, local source, destination, fresh ranges, historical complete range, used scope
specs = [
    ('CP', 'target-core-partition-and-reciprocal-history.md', 'CP.md', [[70,230]], [1,271],
     'CP actual laws/consistent core, frozen historical pieces CP11, compensator CP12, source-square CP13 and actual critical passage. Earlier complete independent reviewer was foundation.'),
    ('CO', 'certified-core-reference-occupation.md', 'CO.md', [[1,170]], [1,236],
     'CO certified geometry, actual outside kernels and theta, original initial reference/FK occupation. Prior foundation author.'),
    ('CO-review', 'review-certified-core-reference-occupation.md', 'CO-review.md', [], [1,138],
     'Complete independent CO PASS/0 record previously read before CK freeze, not an UG review.'),
    ('CK', 'guarded-target-secants-and-core-kl-payment.md', 'CK.md', [[1,230]], [1,230],
     'Complete fresh reread of prior authored CK: target secant, ordinary loss submeasure and reference interpolation; its prospective guard is not imported into UG.'),
    ('CK-review', 'review-guarded-target-secants-and-core-kl-payment.md', 'CK-review.md', [[1,150]], [],
     'Entire independent CK PASS/0 read after actual notification, before UG drafting/freeze. No UG vote.'),
    ('CK', 'sources/P32-GI.md', 'P32-GI.md', [], [1,303],
     'Retained complete CK-stage read; reverse GKS, N1=cQ and ZGI=cZ, prospective guard boundary.'),
    ('CK', 'sources/P32-TP.md', 'P32-TP.md', [], [1,321],
     'Retained complete CK-stage read; two-answer density, convex-potential/overshoot frontier; no extra UG entropy conclusion.'),
    ('CK', 'sources/P32-review.md', 'P32-review.md', [], [1,132],
     'Retained complete CK-stage review reading; no ancestor vote or fresh primary audit.'),
    ('CP', 'sources/SFN.md', 'SFN.md', [], [1,206],
     'Retained complete prior authored proof and CK reread; local s-square r TV payment and ordinary loss, adopted through CP/CK.'),
    ('CP', 'sources/AD.md', 'AD.md', [], [1,405],
     'Retained complete CP-review read; one-gate actual source projection, Jeffreys identity and finite-deletion passage.'),
    ('CP', 'sources/NS.md', 'NS.md', [], [1,266],
     'Retained complete prior read; actual nominal two-color policy and finite-prefix construction.'),
    ('CP', 'sources/DH.md', 'DH.md', [], [1,208],
     'Retained complete prior authored proof; original Q, c, alpha and source reciprocal reference, used through CP.'),
    ('BS', 'sources/WS.md', 'WS.md', [[1,210]], [1,210],
     'Complete fresh read. Only all-real WS4–5 Gaussian covariance/marginal is used, not conditional power or weak-channel assertions.'),
    ('BS', 'sources/WS-review.md', 'WS-review.md', [[1,104]], [1,104],
     'Complete fresh canonical review; exact mathematical-freeze versus canonical metadata distinction retained.'),
]
sources = []
for key, rel, name, fresh, retained, scope in specs:
    assert rel in bound[key]
    src = BASE / packets[key][0] / rel
    dst = OUT / 'sources' / name
    save(dst, src.read_bytes())
    sources.append({'path': str(dst.relative_to(OUT)), 'copied_from': str(src),
                    'bound_by_source_freeze': key, **ident(dst),
                    'fresh_inclusive_read_ranges': fresh,
                    'retained_complete_read_range': retained, 'used_scope': scope})

ref = 'c6506b55584d44148c7f97f858cf67b098e45d0b'
tree = 'b2bcba993ce768d7cfec937b1b2521ecf66a4cef'
snapshot_path = BASE / 'core-occupation-cas-parent-1.json'
snapshot = json.loads(snapshot_path.read_text())
assert snapshot['head'] == ref and snapshot['commit']['tree']['sha'] == tree
assert snapshot['tree']['sha'] == tree and not snapshot['tree'].get('truncated', False)
leaves = {row['path']: row for row in snapshot['tree']['tree'] if row['type'] == 'blob'}
repo_prefix = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/'
p34 = [
    ('ns-two-answer-source-information.md', 161, 'a11d2ab6ad53d5939f3195611acd6aac533226b496537d004afae90566924620', '65d863e52f6dd26ceed10ade88b37bc8b19a2fd2'),
    ('review-p34-two-answer-source-information.md', 79, '76fa605500afb5150bd5f7fc7fcea4fb5cedbc651e8bca3150a3124bd8f6552c', 'd047bf15e1a7b9b06eb678124be98be5860e7c4b'),
]
membership = []
for name, lf, sha, blob in p34:
    src = BASE / 'current-source-information-intake' / 'sources' / 'P34' / name
    got = ident(src)
    assert (got['LF'], got['sha256'], got['git_blob']) == (lf,sha,blob)
    leaf = leaves[repo_prefix + name]
    assert leaf['sha'] == blob and leaf['size'] == got['bytes']
    dst = OUT / 'frontier-sources' / name
    save(dst, src.read_bytes())
    item = {'path': str(dst.relative_to(OUT)), 'copied_from': str(src), **got,
            'fixed_ref': ref, 'true_tree': tree, 'repository_path': repo_prefix + name,
            'fresh_inclusive_read_ranges': [[1,lf]], 'retained_complete_read_range': [],
            'used_scope': 'Complete fresh frontier comparison after UG derivation, before UG freeze. Not a theorem premise or another independent review. Deep IH/KS/CR not freshly read.',
            'acquisition': 'Actual fixed-ref GET by transport; foundation read complete exact local body and verified root snapshot membership. No fresh remote GET by foundation.'}
    sources.append(item)
    membership.append({'repository_path': repo_prefix + name, **got})
dump(OUT / 'provenance' / 'P34-tree-membership.json', {
    'fixed_ref': ref, 'true_tree': tree, 'source_snapshot': str(snapshot_path),
    'snapshot_identity': ident(snapshot_path), 'verified_leaves': membership,
    'not_claimed': 'No current main probe, no fresh P34 report or deep ancestor reading, no remote mutation.'})

full_fresh = sum(s['LF'] for s in sources if s['fresh_inclusive_read_ranges'] == [[1,s['LF']]])
selected_fresh = sum(sum(b-a+1 for a,b in s['fresh_inclusive_read_ranges'])
                     for s in sources if s['fresh_inclusive_read_ranges'] != [[1,s['LF']]])
assert full_fresh == 934 and selected_fresh == 331
dump(OUT / 'sources-and-scope.json', {
    'unit': 'Ising 3.3.3', 'label': 'UG author v1',
    'authors': ['/root', '/root/foundation_audit'], 'sources': sources,
    'verified_source_packets': checked,
    'fresh_complete_mathematical_source_LF': full_fresh,
    'fresh_selected_mathematical_source_LF': selected_fresh,
    'fresh_source_reading_count_excludes_metadata_and_manuscript': True,
    'retained_scope': 'All retained ranges were completely read in the earlier named tasks at unchanged exact bytes. Retained reads are not relabelled fresh; no new ancestor review vote.',
    'P33_context': 'CK original p33-sources packet was fully read before CK freeze, retained unchanged; no fresh P33 reread or adoption as an UG premise.',
    'own101_context': 'Only root report/audit reading notice received, and later transport source-intake notice; foundation did not open own101 AEC/TPC four bodies in this task. Not a premise.',
    'P34_chronology': 'Root metadata notice; transport full-main then full-review notice; foundation completed UG derivation and directly read exact main/review; bounded comparison added before author freeze. No proof step contributed by source intake.',
    'deep_ancestry': 'GKS/free-state/FK/NS adopted through exact listed interfaces. No fresh complete primary-paper, IH/KS/CR or other unlisted deep-source audit.',
    'roles': {
        'root': 'Substantive restoration/shell/discount/interpolation and Gaussian-rate candidate; joint author, not independent reviewer.',
        'foundation': 'Joint author: independent candidate check, virtual extension proof, constants, full-source tail, scope/limits/source audit. Prior SFN/DH/CO/CK author and CP reviewer.',
        'transport_review': 'KR author, CO/CK reviewer and current P34 intake provider; no UG proof step supplied.',
        'new_unit_intake': 'CP author; designated future UG reviewer; no contribution from it used in this proof. Reviewer to disclose its actual prior awareness.'},
    'mathematical_program_runs': 0, 'new_independent_review_votes': 0,
    'writes': 'This new scratch directory only. No old packet, repo, peer or remote modification.'})

main = OUT / 'ambient-core-restoration-and-discounted-kl.md'
assert ident(main)['CR'] == 0
objects = [{'path': str(path.relative_to(OUT)), **ident(path)}
           for path in sorted(OUT.rglob('*')) if path.is_file() and path.name != 'freeze.json']
dump(OUT / 'freeze.json', {
    'unit': 'Ising 3.3.3', 'label': 'UG author v1', 'date_UTC': '2026-10-09',
    'authors': ['/root', '/root/foundation_audit'],
    'main': main.name, 'status': 'author frozen; requires complete separate nonauthor review',
    'bound_count': len(objects), 'packet_count_including_freeze': len(objects)+1,
    'objects': objects, 'mathematical_program_runs': 0, 'new_independent_review_votes': 0,
    'verification': 'All six source packet freezes matched pins and all bound bytes; every copied source is bound by one verified freeze except P34, checked against supplied SHA/blob and fixed-ref true tree. Complete main author readback. Metadata only, no mathematical program.',
    'old_packets_repository_peer_and_remote_unchanged': True})
print(json.dumps({'packet_files': len(objects)+1, 'bound_files': len(objects),
                  'main': ident(main), 'freeze': ident(OUT/'freeze.json'),
                  'fresh_full_math_source_LF': full_fresh,
                  'fresh_selected_math_source_LF': selected_fresh}, indent=2))
