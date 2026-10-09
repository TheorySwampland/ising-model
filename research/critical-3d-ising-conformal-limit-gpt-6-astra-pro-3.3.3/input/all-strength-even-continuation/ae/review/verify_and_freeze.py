"""Reviewer-authored provenance checks only. No mathematical computation.

Uses __file__ relative paths for the complete copied packets. Historical originals
are additionally compared when present. Never imports or executes copied helpers.
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent

def identity(path):
    b = path.read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def write_json(path, value):
    encoded = (json.dumps(value, ensure_ascii=False, indent=2)+'\n').encode()
    if path.exists():
        assert path.read_bytes() == encoded, 'Refusing changed existing output: '+str(path)
    else:
        path.write_bytes(encoded)

packets = []
for copied, original, expected_freeze, expected_count in [
    ('author-packet', 'all-strength-even-followup',
     '36c05a2ab0a3fa3b2f12f6e198460c3b0380e094e707735e1bbc1e2cbc3320d5',29),
    ('source-preparation', 'all-strength-even-review/source-preparation',
     'bbb051e29b55a7aa92891a2b7f85f4c5488b0c01a85dea34224b1c70872ca370',21)]:
    folder = HERE/copied
    freeze = folder/'freeze.json'
    assert identity(freeze)['sha256'] == expected_freeze
    obj = json.loads(freeze.read_text())
    entries = obj.get('objects', obj.get('files'))
    assert isinstance(entries,list)
    paths = {e['path'] for e in entries}
    actual = {str(p.relative_to(folder)) for p in folder.rglob('*') if p.is_file()}
    assert actual == paths | {'freeze.json'}
    assert len(actual) == expected_count
    for e in entries:
        got = identity(folder/e['path'])
        assert all(got[k] == e[k] for k in got), (copied,e['path'])
    original_dir = BASE/original
    original_checked = original_dir.is_dir()
    if original_checked:
        actual_original = {str(p.relative_to(original_dir)) for p in original_dir.rglob('*') if p.is_file()}
        assert actual_original == actual
        for rel in actual:
            assert (folder/rel).read_bytes() == (original_dir/rel).read_bytes(), rel
    packets.append(dict(path=copied, original_historical_path=str(original_dir),
                        original_present_and_all_bytes_equal=original_checked,
                        files=expected_count,bound=expected_count-1,
                        freeze=identity(freeze),
                        objects=[dict(path=rel,**identity(folder/rel)) for rel in sorted(actual)]))

shared = []
for p in sorted((HERE/'source-preparation/sources').glob('*.md')):
    q = HERE/'author-packet/sources'/p.name
    assert p.read_bytes() == q.read_bytes()
    shared.append(p.name)
assert len(shared) == 9

sources = json.loads((HERE/'author-packet/sources-and-scope.json').read_text())['sources']
byblob = {e['git_blob']: e for e in sources}
acquisitions = []
for name in ['ut-acquisition.json','own104-105-acquisition.json']:
    for row in json.loads((HERE/'author-packet'/name).read_text()):
        b = row['api_content_utf8'].encode()
        blob = hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        assert blob == row['git_blob']
        item = byblob[blob]
        assert (HERE/'author-packet'/item['path']).read_bytes() == b
        acquisitions.append(dict(acquisition=name,ref=row['ref'],true_tree=row['true_tree'],
                                 canonical_path=row['path'],git_blob=blob,
                                 exact_stored_response_matches_source=True,
                                 reviewer_fresh_remote_retrieval=False))
assert len(acquisitions) == 6

retained_matches = []
for name in ['WS.md','WS-review.md']:
    old = BASE/'native-unweighted-followup/sources'/name
    new = HERE/'author-packet/sources'/name
    assert old.read_bytes() == new.read_bytes()
    retained_matches.append(dict(source=name,historical_path=str(old),**identity(new)))

scope_entries = []
pre_names = set(shared)
for source in sources:
    path = source['path']
    name = Path(path).name
    if name in pre_names:
        scope = 'fresh_complete_before_candidate_freeze'
        ranges = [[1,source['LF']]]
    elif name in ['RH.md','RH-review.md']:
        scope = 'fresh_selected_after_candidate_freeze'
        ranges = [[1,125 if name == 'RH.md' else 90]]
    elif name in ['WS.md','WS-review.md']:
        scope = 'retained_complete_previous_SD_source_read'
        ranges = [[1,source['LF']]]
    else:
        scope = 'fresh_complete_after_candidate_freeze'
        ranges = [[1,source['LF']]]
    scope_entries.append(dict(path='author-packet/'+path,label=source['label'],
                              identity=identity(HERE/'author-packet'/path),
                              read_type=scope,ranges_inclusive=ranges,
                              LF_read=sum(b-a+1 for a,b in ranges),
                              new_independent_source_review_votes=0))
totals = {}
for e in scope_entries:
    totals[e['read_type']] = totals.get(e['read_type'],0)+e['LF_read']
assert totals == {'fresh_complete_before_candidate_freeze':2250,
                  'fresh_complete_after_candidate_freeze':1062,
                  'fresh_selected_after_candidate_freeze':215,
                  'retained_complete_previous_SD_source_read':314}
write_json(HERE/'read-scope.json',dict(
    reviewer='new_unit_intake',candidate_complete_LF=273,
    candidate_numbered_statements='AE1–27 and every unnumbered argument',
    administrative_full_reads={'review-request.md':16,'author-reading-and-execution.md':15,
                               'sources-and-scope.json':354,'freeze.json':239},
    source_totals=totals,source_objects=scope_entries,
    excluded_from_claims=['unread RH main LF126–232','unread RH review LF91–205',
                          'fresh primary DSS reading','deeper UT/AH/PAT ancestry fresh whole reads',
                          'truncated navigation search results as complete reading'],
    notes=['Retained reading is not fresh reading.',
           'Repeated displays do not increase distinct LF totals.',
           'Metadata equality is not mathematical verification.']))
write_json(HERE/'identity-evidence.json',dict(
    verdict='PASS',mathematical_program_runs=0,new_AE_nonauthor_review_votes=1,
    new_ancestor_review_votes=0,checked_packets=packets,
    identical_shared_source_names=shared,acquisition_source_checks=acquisitions,
    retained_source_byte_matches=retained_matches,
    source_identity_count=19,mandatory_corrections=0,
    metadata_execution_note='This reviewer-authored script checks bytes/JSON/scope sums only; no received helper is run.'))

ledger = '''# Reviewer role, reading and execution ledger

Reviewer: new_unit_intake. AE author: foundation_audit. One new complete nonauthor AE review; zero new ancestor reviews. No AE proof contribution, construction or repair was supplied by this reviewer. The pre-freeze source-preparation packet remains unchanged. Root's question/navigation/risk notices and reception of the frozen main are disclosed but are not this independent review.

Prior author roles include GP/MQ/PTA/PB/BQ/CP/HC and SD; prior review roles include NCS/UG and other earlier tasks. They are separate from the current AE proof. Foundation's earlier RG/BS/RH/AH reviewer roles do not count as reviews of AE. Root and transport have no new AE mathematical contribution in the recorded author chronology.

All mathematical verification is analytic: original covariance/projection normal equations, signed-direction MGF, spectral proxy, sixth-moment Cauchy–Schwarz, full-label cumulant contraction, polynomial and large-strength limits, and actual quotient towers. Mathematical program executions, scans, numerical integrations, simulations, checker replays and received-helper executions: 0.

Provenance execution history in this formal review: (1) one initial inline uv-run metadata operation verified/copied the 29-file author packet and 21-file frozen preparation; (2) one uv-run inline operation printed only acquisition/source-ledger JSON keys; (3) this newly reviewer-written verify_and_freeze.py invocation checks all bytes, creates scope/evidence/this ledger, freezes the new packet and verifies its completed bindings. All Python execution uses uv run --no-project python. The earlier source-preparation execution history remains in its separate unchanged ledger; it is not silently counted as a mathematical program here. Shell text reads and apply_patch artifact writes are not Python executions.

The first complete candidate body read preceded the first full packet metadata verification, but both concerned the precise unchanged frozen main identity. Later reads and the final byte checks did not alter it. An attempted read of the guessed author-execution-ledger.md failed; the actual author-reading-and-execution.md was then located/read. A navigation search produced truncated output and is not used to enlarge semantic reading scope. There was no new remote retrieval or mutation in this review.

The verifier is self-contained for checking the copied author/preparation packets and uses __file__ relative paths. It additionally compares historical original locations when those directories exist; the WS retained-read byte check currently uses the historical sibling native-unweighted-followup source location and therefore that extra historical check needs the supplied sibling archive or a documented path adaptation after migration. This provenance convenience is not a mathematical hypothesis. Copied author/preparation scripts are archived only and are never run.

Original author files, source-preparation files, repository files, other units and remote refs remain unchanged. The original problem remains open. Full and selected reading scopes and source identities are in read-scope.json and identity-evidence.json; another person's reading is not inherited as this reviewer's reading.
'''
p = HERE/'reviewer-ledger.md'
if p.exists():
    assert p.read_text() == ledger
else:
    p.write_text(ledger)

objects = [dict(path=str(p.relative_to(HERE)),**identity(p))
           for p in sorted(HERE.rglob('*')) if p.is_file() and p != HERE/'freeze.json']
freeze = dict(unit='Ising 3.3.3',version='AE-v1-complete-nonauthor-review',
              reviewer='new_unit_intake',date_utc='2026-10-09',verdict='PASS',
              main='review-all-strength-even-quadratic-prediction.md',
              mandatory_mathematical_corrections=0,mandatory_scope_corrections=0,
              mathematical_program_runs=0,new_review_votes=1,new_ancestor_review_votes=0,
              bound_files=len(objects),total_files_including_freeze=len(objects)+1,
              objects=objects)
write_json(HERE/'freeze.json',freeze)
for e in json.loads((HERE/'freeze.json').read_text())['objects']:
    assert identity(HERE/e['path']) == {k:e[k] for k in identity(HERE/e['path'])}
assert {str(p.relative_to(HERE)) for p in HERE.rglob('*') if p.is_file()} == {e['path'] for e in objects}|{'freeze.json'}
print(json.dumps(dict(status='PASS_METADATA_ONLY',files=len(objects)+1,bound=len(objects),
    main=identity(HERE/'review-all-strength-even-quadratic-prediction.md'),
    freeze=identity(HERE/'freeze.json'),source_LF_totals=totals,
    mathematical_program_runs=0),indent=2))
