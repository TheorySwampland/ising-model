from pathlib import Path
import hashlib
import json
import shutil

B = Path(__file__).resolve().parent
W = B.parent
author = W / 'physical-spin-natural-kernel-followup'
prep = W / 'physical-spin-natural-kernel-review/source-preparation'

def ident(p):
    raw = p.read_bytes()
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def verify_packet(p, pin, total):
    assert ident(p / 'freeze.json')['sha256'] == pin
    freeze = json.loads((p / 'freeze.json').read_text())
    members = freeze['objects']
    files = {str(q.relative_to(p)) for q in p.rglob('*') if q.is_file()}
    assert files == {x['path'] for x in members} | {'freeze.json'}
    assert len(files) == total
    for x in members:
        actual = ident(p / x['path'])
        for k in ('bytes', 'LF', 'CR', 'sha256', 'git_blob'):
            assert actual[k] == x[k], (p, x['path'], k)
    return {str(q.relative_to(p)): ident(q) for q in sorted(p.rglob('*')) if q.is_file()}

ap = '76a165360f7c42d79e4946db906ad2ca27c50582f4b56aeb84ade25c9a1dfbe4'
pp = 'eb0c8f453c7636238356278b2da95160659e82352917230d4b36d0496ba41cea'
author_ids = verify_packet(author, ap, 35)
prep_ids = verify_packet(prep, pp, 29)
assert ident(author / 'physical-spin-parity-and-whole-record-approximation.md')['sha256'] == 'ebfb3d5635647afaad515aa2b71bbaebb8eb39efc4b56cf600e1de8485b1c506'
assert ident(author / 'source-preparation/freeze.json')['sha256'] == 'e5bdace7f448044b79682a3273ff8518ec3d46986dedb2b3b2bf9e16c8bd9ec6'
for q in (prep / 'sources').glob('*.md'):
    other = author / 'source-preparation/sources' / q.name
    assert q.read_bytes() == other.read_bytes(), q.name

for source, name, ids in ((author, 'author-packet', author_ids), (prep, 'independent-preparation', prep_ids)):
    target = B / name
    assert not target.exists()
    shutil.copytree(source, target)
    for name_rel, expected in ids.items():
        assert ident(target / name_rel) == expected
        assert (source / name_rel).read_bytes() == (target / name_rel).read_bytes()

evidence = {
    'unit': 'Ising 3.3.3', 'reviewer': 'transport_review', 'verdict': 'PASS',
    'mandatory_corrections': 0, 'original_problem': 'OPEN',
    'main_scope': {'path': 'author-packet/physical-spin-parity-and-whole-record-approximation.md', 'LF': [1, 146], 'equations': 'PSK1-14 plus all unnumbered prose and limits', 'review_request_items': 10},
    'independence': {'preparation_frozen_before_candidate': True, 'new_proof_contribution': False, 'author': 'foundation_audit', 'root_role': 'question and coordination, no proof', 'reviewer_prior_roles': ['GN reviewer', 'AR/GM/BI/MI/LM/HR author', 'CO and other disclosed ancestor reviewer'], 'new_review_votes': 1, 'ancestor_review_votes': 0},
    'author_packet_origin': str(author), 'author_packet_freeze_sha256': ap,
    'author_packet_objects': author_ids,
    'independent_preparation_origin': str(prep), 'independent_preparation_freeze_sha256': pp,
    'independent_preparation_objects': prep_ids,
    'source_rereads_after_candidate': {'GN': [[1, 170]], 'NFK': [[35, 110]], 'NA': [[1, 60]], 'FKM': [[88, 165]], 'PCC': [[1, 90]]},
    'source_reread_LF_after_candidate': 474,
    'prior_preparation_scope': {'fresh_reread_LF': 218, 'retained_disjoint_LF': 3005, 'do_not_add_fresh_counts': 'current rereads overlap prior preparation; exact former source identities/ranges archived unchanged'},
    'candidate_and_ancillary_full_reads': {'main': 146, 'request': 14, 'analytic_self_check': 11, 'author_history': 11, 'ancillary_reading_json': 16},
    'source_identity_check': 'all 20 text copies equal author archived copies; semantic scope remains own prior ledger plus actual rereads',
    'display_history': 'one batched display truncated; standalone GN1-87/GN88-170 and FKM88-165/PCC1-90 completed the declared ranges; not a mathematical failure',
    'not_newly_read_or_adopted': ['author SCC1-100 side reading', 'SG primary proof', 'new arbitrary-source current disintegration', 'new nonlocal connectivity limit'],
    'execution': {'mathematical_programs': 0, 'received_helpers_executed': 0, 'new_GETs': 0, 'new_primary_retrievals': 0, 'self_written_uv_metadata_successes_this_review': 1, 'metadata_failures_this_review': 0, 'remote_mutations': 0, 'repository_edits': 0, 'old_packet_edits': 0},
    'author_execution_separate': {'math_programs': 0, 'received_helpers': 0, 'new_GETs': 0, 'metadata_successes': 2, 'navigation_failures': 1},
    'analytical_checks': ['actual positive spin projection and source support', 'original eta duplicate-replica moment with conditional sigma-field respected', 'empty and repeated source cases', 'same common Q-exact probability kernel on proper whole record', 'original Gaussian mark normalization and sector TV', 'GN Z_R direct positive-sum bound at all real R', 'certificate quarter distinguished from error or optimum lower bound', 'infinite-law and full-source limits', 'source attribution and no ancestor vote']
}
(B / 'evidence.json').write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n')
assert verify_packet(author, ap, 35) == author_ids
assert verify_packet(prep, pp, 29) == prep_ids
objects = [{'path': str(p.relative_to(B)), **ident(p)} for p in sorted(B.rglob('*')) if p.is_file() and p != B / 'freeze.json']
assert len(objects) == 67
freeze = {'unit': 'Ising 3.3.3', 'version': 'PSK-v1 complete nonauthor review', 'verdict': 'PASS', 'mandatory_corrections': 0,
          'original_problem': 'OPEN', 'new_review_votes': 1, 'ancestor_review_votes': 0,
          'math_programs': 0, 'received_helpers': 0, 'new_GETs': 0, 'self_written_uv_metadata_successes': 1,
          'total_files': len(objects) + 1, 'bound_count': len(objects), 'objects': objects}
(B / 'freeze.json').write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + '\n')
assert len([p for p in B.rglob('*') if p.is_file()]) == 68
for obj in objects:
    assert ident(B / obj['path']) == {k: v for k, v in obj.items() if k != 'path'}
print(json.dumps({'review': ident(B / 'review-physical-spin-parity-and-whole-record-approximation.md'), 'freeze': ident(B / 'freeze.json'), 'total_files': 68, 'bound_count': 67, 'original_author_unchanged': 35, 'original_preparation_unchanged': 29}, ensure_ascii=False, indent=2))
