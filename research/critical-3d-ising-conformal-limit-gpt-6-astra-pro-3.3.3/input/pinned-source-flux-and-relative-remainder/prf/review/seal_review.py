"""Reviewer-written final metadata seal; does not execute any archived helper."""
from pathlib import Path
import difflib
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = Path(__file__).resolve().parent
NAME = 'same-sq-pinned-remainder-and-relative-source-flux.md'

def ident(p):
    b = p.read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def verify(root, pin):
    f = root / 'freeze.json'
    assert ident(f)['sha256'] == pin, (root, 'freeze')
    m = json.loads(f.read_text())
    expected = {x['path'] for x in m['objects']} | {'freeze.json'}
    found = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    assert found == expected, (root, found ^ expected)
    for e in m['objects']:
        got = ident(root / e['path'])
        assert all(got[k] == e[k] for k in got), (root, e['path'])
    return [dict(path=n, **ident(root/n)) for n in sorted(found)]

v1 = BASE / 'whole-defect-pinned-remainder-followup'
v2 = BASE / 'whole-defect-pinned-remainder-followup-v2'
prep = BASE / 'whole-defect-pinned-remainder-review/source-preparation'
pins = [
    (v1, 'author-v1', '5ef665bf83f64c85f3f5165f90ca4e14177a7880e094296cf02d1dfc1114cfc1'),
    (v2, 'author-v2', 'ea311794cf3afd0f08975a89bfee985714310c385f4713b7889c1abccb169044'),
    (prep, 'independent-source-preparation', '24fc628c02d7255489c424fc7293ac8df2615be9592be296ddd5daeaba715eb2'),
]
records = []
for root, archive, pin in pins:
    objects = verify(root, pin)
    if archive == 'author-v2':
        for e in objects:
            target = OUT / archive / e['path']
            target.parent.mkdir(parents=True, exist_ok=True)
            assert not target.exists(), target
            target.write_bytes((root / e['path']).read_bytes())
    assert verify(OUT/archive, pin) == objects
    for e in objects:
        assert (root/e['path']).read_bytes() == (OUT/archive/e['path']).read_bytes()
    records.append(dict(original=str(root), archive=archive, total_files=len(objects),
                        bound_count=len(objects)-1, freeze=ident(root/'freeze.json'), objects=objects))

a = (v1 / NAME).read_bytes()
b = (v2 / NAME).read_bytes()
old = br'\Pi_s^{\rm pin}\le(1-r_s)^{-1}\Pi_s^4,qquad'
new = br'\Pi_s^{\rm pin}\le(1-r_s)^{-1}\Pi_s^4,\qquad'
assert a.count(old) == 1 and b == a.replace(old, new)
offset = a.index(old) + old.index(b'qquad')
assert offset == 6572 and b == a[:offset] + b'\\' + a[offset:]
assert a[:offset].count(b'\n') + 1 == 97
diff = ''.join(difflib.unified_diff(a.decode().splitlines(True), b.decode().splitlines(True),
                                  fromfile='PRF-v1/'+NAME, tofile='PRF-v2/'+NAME))
assert diff.encode() == (v2/'v1-to-v2.diff').read_bytes()
c = json.loads((v2/'correction.json').read_text())
assert c['change']['zero_based_byte_offset'] == offset
assert c['main_v1'] == ident(v1/NAME) and c['main_v2'] == ident(v2/NAME)
version = dict(verdict='PASS for PRF-v2, one continuous complete nonauthor review',
    v1_mandatory_display_corrections=1, v1_mandatory_mathematical_corrections=0,
    outstanding_mandatory_corrections=0, v1_main=ident(v1/NAME), v2_main=ident(v2/NAME),
    v1_freeze=ident(v1/'freeze.json'), v2_freeze=ident(v2/'freeze.json'),
    original_main_other_bytes_unchanged=True, exact_author_diff_reconstructed=True,
    inserted_hex='5c', zero_based_byte_offset=offset, line=97,
    entire_v2_freshly_read_LF=153, unchanged_header='Version identified by separate correction record',
    new_PRF_review_votes=1, ancestor_votes_added=0)
(OUT/'version-evidence.json').write_text(json.dumps(version, indent=2)+'\n')
scope_path = OUT/'read-scope-and-request-coverage.json'
scope = json.loads(scope_path.read_text())
scope['complete_candidate_reading'].extend([
    dict(path='author-v2/'+NAME, ranges=[[1,153]], coverage='complete v2 reread; same mathematical content'),
    dict(path='author-v2/correction.json', ranges=[[1,37]], coverage='complete precise version record'),
    dict(path='author-v2/v1-to-v2.diff', ranges=[[1,11]], coverage='complete literal diff'),
    dict(path='author-v2/execution-ledger.json', ranges=[[1,18]], coverage='complete execution record'),
    dict(path='author-v2/identity-check.json', ranges=[[1,270]], coverage='complete identity record, metadata only'),
    dict(path='author-v2/freeze.json', ranges=[[1,49]], coverage='complete frozen inventory')
])
scope['revision_status'] = 'PRF-v2 PASS; v1 display mandatory 1 resolved by exact 1-byte insertion; no outstanding correction; one continuous review'
scope_path.write_text(json.dumps(scope, indent=2)+'\n')
(OUT/'final-identity-evidence.json').write_text(json.dumps(dict(
    packets=records, all_original_and_archive_inventories_match=True,
    original_packets_unchanged=True, all_identity_fields_verified=True), indent=2)+'\n')
execution = dict(
    reviewer='new_unit_intake', mathematical_programs=0, received_helpers=0,
    new_GETs=0, fresh_primary_requests=0, remote_writes=0, repository_mutations=0,
    review_self_written_uv_metadata_successes=2, review_self_written_uv_metadata_failures=0,
    separate_preparation_uv_metadata_successes=1, separate_preparation_uv_metadata_failures=0,
    operations=[
        'audit_packet.py: exact author-v1 37 and pre-candidate preparation 20 verification and archival',
        'seal_review.py: v2 6 verification, exact one-byte/diff reconstruction, original/archive rechecks, evidence and final freeze'
    ],
    failed_navigation=[dict(command='cat whole-defect-pinned-remainder-review/source-preparation/read-scope.json',
        exit_code=1, reason='filename absent; actual source-identities-and-reading.json located with rg --files and read',
        classification='read-only filename lookup, not mathematical or metadata validation failure')],
    source_displays='Untruncated full candidate v1 and v2; complete request/author ledger/identity and v2 records; old source scope preserved',
    unrelated_parallel_coordination='Only old physical-spin source locators/pins supplied after root request; no candidate formula or proof sent before independent preparation',
    old_packet_mutations=0,
    replay_note='Scripts are archived evidence, not an instruction to rerun or count metadata as mathematical testing')
(OUT/'execution-ledger.json').write_text(json.dumps(execution, indent=2)+'\n')
for root, archive, pin in pins:
    assert verify(root, pin) == verify(OUT/archive, pin)
objects = [dict(path=p.relative_to(OUT).as_posix(), **ident(p))
           for p in sorted(OUT.rglob('*')) if p.is_file() and p != OUT/'freeze.json']
assert not (OUT/'freeze.json').exists()
freeze = dict(status='Complete nonauthor review PASS for PRF-v2; one resolved v1 display correction; original scope retained',
    reviewer='new_unit_intake', candidate_author='transport_review',
    root_role='question and coordination, no proof contribution',
    reviewer_antecedent_role='RF sole author; disclosed, no PRF proof contribution',
    new_review_votes=1, ancestor_votes_added=0, outstanding_mandatory_corrections=0,
    bound_count=len(objects), total_files=len(objects)+1, objects=objects)
(OUT/'freeze.json').write_text(json.dumps(freeze, indent=2)+'\n')
assert {p.relative_to(OUT).as_posix() for p in OUT.rglob('*') if p.is_file()} == {o['path'] for o in objects}|{'freeze.json'}
for e in objects:
    got=ident(OUT/e['path'])
    assert all(got[k]==e[k] for k in got)
print(json.dumps(dict(total_files=len(objects)+1, bound_count=len(objects),
                     main=ident(OUT/'review-same-sq-pinned-remainder-and-relative-source-flux.md'),
                     freeze=ident(OUT/'freeze.json'), verdict='PASS PRF-v2, one resolved display correction'), indent=2))
