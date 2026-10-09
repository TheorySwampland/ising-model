"""SD complete review packet: identity and copying only, no mathematical test."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'native-unweighted-continuation-review'
AUTHOR = BASE / 'native-unweighted-followup'
PREP = BASE / 'native-unweighted-review/source-preparation'


def ident(b):
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest())


def put(rel, b):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    assert not p.exists(), str(p)
    b.decode('utf-8')
    p.write_bytes(b)
    return dict(path=rel, **ident(b))


def dump(rel, value):
    return put(rel, (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode())


def verify_and_copy(directory, prefix, freeze_sha, expected_bound):
    freeze_bytes = (directory / 'freeze.json').read_bytes()
    assert ident(freeze_bytes)['sha256'] == freeze_sha
    frozen = json.loads(freeze_bytes)
    assert len(frozen['objects']) == expected_bound
    checked = []
    for obj in frozen['objects']:
        b = (directory / obj['path']).read_bytes()
        actual = ident(b)
        for k, value in actual.items():
            assert obj[k] == value, (directory, obj['path'], k)
        copied = put(prefix + '/' + obj['path'], b)
        assert (OUT / copied['path']).read_bytes() == b
        checked.append(copied)
    listed = sorted(x['path'] for x in frozen['objects']) + ['freeze.json']
    actual_names = [str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file()]
    assert sorted(listed) == sorted(actual_names)
    checked.append(put(prefix + '/freeze.json', freeze_bytes))
    return dict(original_directory=str(directory), original_freeze=ident(freeze_bytes),
                bound_count=expected_bound, exact_copied_files=len(checked), objects=checked)


assert not (OUT / 'freeze.json').exists()
author = verify_and_copy(AUTHOR, 'author-packet',
                         '06380dc1cfb4071ce272f763989ddab4700678c81c755ac938f32a5cb9afe478', 19)
prep = verify_and_copy(PREP, 'source-preparation',
                      '7414dde8a638d10d766c0cd48dbfd6b9ec9d86b7f4352ccbcb6cbc73c00b01ac', 18)
equal_sources = []
for p in sorted((AUTHOR / 'sources').glob('*.md')):
    b = p.read_bytes()
    assert b == (PREP / 'sources' / p.name).read_bytes()
    equal_sources.append(dict(source=p.name, **ident(b)))
assert len(equal_sources) == 10 and sum(x['LF'] for x in equal_sources) == 2774
main = AUTHOR / 'spatial-deweighting-of-native-core-information.md'
assert ident(main.read_bytes()) == dict(
    bytes=15978, LF=207, CR=0,
    sha256='240db8db83f66e37da9687272bd01460c1d3c2979780133614a438f930a3496e',
    git_blob='7b60ba09e500c82dea9194229482f554521819db')

dump('read-scope.json', {
    'reviewer': '/root/transport_review', 'author': '/root/new_unit_intake',
    'main_complete_LF': 207, 'author_request_complete_LF': 14,
    'author_ledger_complete_LF': 17, 'author_source_ledger_complete_LF': 151,
    'author_helper_static_complete_LF': 126, 'author_helpers_executed': 0,
    'fresh_complete_source_LF': 2774,
    'source_reading': 'All ten exact source bodies in source-preparation/read-scope.json, before reading SD.',
    'new_source_acquisition_after_preparation': 0,
    'mathematical_review': 'All SD1-17 and unnumbered definitions, proofs, limits, roles and restrictions.',
    'source_boundaries': [
        'CT/GW supply the reviewed actual critical sliding input; no fresh primary ADC/MMS audit.',
        'CO/DG exact law and cost interfaces are read in full; deeper law ancestors are not freshly audited in full.',
        'CO review is this reviewer own older review, not a new independent review of CO or own KR.',
        'GW later propagation and scalar example are read for scope, not adopted as SD premises.',
        'No JPA, TIP, Gaussian posterior or WA0 theorem is a premise.'
    ],
    'independence': 'Root topic announcement and author exact old-source identities were received before freeze. No candidate main/ledger/request was read before separate source-preparation freeze. Reviewer supplied no new proof or repair.',
    'prior_roles': 'KR author; CO/CK/SFN reviewer. None creates an ancestor vote here.',
    'verdict': 'PASS', 'mandatory_corrections': 0,
    'new_independent_review_votes': 1, 'new_ancestor_review_votes': 0
})
dump('review-execution-ledger.json', {
    'mathematical_program_runs': 0, 'numerical_or_symbolic_checks': 0,
    'enumerations_scans_simulations_quadrature': 0,
    'received_helpers_executed': 0,
    'successful_uv_metadata_invocations_including_source_preparation': 2,
    'metadata_invocations': [
        'uv run --no-project python native-unweighted-review/source-preparation/prepare_sources.py',
        'uv run --no-project python native-unweighted-continuation-review/prepare_review.py'
    ],
    'nonmathematical_read_events': [
        'One bounded filename search returned no matches with exit code 1.',
        'One cat attempted nonexistent native-unweighted-followup/prepare_and_freeze.py; this was a wrong old helper-name guess, not execution. The actual prepare_packet.py named by the ledger was then fully read statically.',
        'Source and candidate full-body reads were not truncated.'
    ],
    'no_new_remote_fetch': True,
    'writes': 'Only independent native-unweighted-review/source-preparation and native-unweighted-continuation-review directories.',
    'old_author_and_preparation_objects': 'Verified unchanged; exact copies preserved.'
})
dump('identity-evidence.json', {
    'type': 'Identity and provenance only; not mathematical evidence.',
    'author_packet': author, 'prior_independent_source_preparation': prep,
    'ten_source_equalities': equal_sources,
    'author_main': ident(main.read_bytes()),
    'source_preparation_still_exact': True, 'author_packet_still_exact': True,
    'mathematical_program_runs': 0
})

review = OUT / 'review-spatial-deweighting-of-native-core-information.md'
assert review.read_bytes().count(b'\r') == 0
objects = [dict(path=str(p.relative_to(OUT)), **ident(p.read_bytes()))
           for p in sorted(OUT.rglob('*')) if p.is_file()]
assert len(objects) == 44, len(objects)
freeze = dump('freeze.json', {
    'unit': 'Ising 3.3.3', 'label': 'Complete nonauthor SD review',
    'date_UTC': '2026-10-09', 'reviewer': '/root/transport_review',
    'author': '/root/new_unit_intake',
    'main': review.name, 'verdict': 'PASS', 'mandatory_corrections': 0,
    'new_independent_review_votes': 1, 'new_ancestor_review_votes': 0,
    'author_main_sha256': ident(main.read_bytes())['sha256'],
    'author_freeze_sha256': author['original_freeze']['sha256'],
    'candidate_complete_LF': 207, 'fresh_complete_source_LF': 2774,
    'mathematical_program_runs': 0, 'received_helpers_executed': 0,
    'objects': objects
})
print(json.dumps(dict(review=ident(review.read_bytes()), freeze=freeze,
                     total_files=len(objects)+1, bound_objects=len(objects)), indent=2))
