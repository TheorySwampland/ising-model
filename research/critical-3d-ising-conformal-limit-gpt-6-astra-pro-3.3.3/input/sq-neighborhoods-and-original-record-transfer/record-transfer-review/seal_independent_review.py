from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'input-image-record-interface-continuation-review'
AUTHOR = BASE / 'input-image-record-interface-followup'
PREP = BASE / 'input-image-record-interface-review/source-preparation'

def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def read_json(path):
    return json.loads(path.read_text())

def write_json(path, obj):
    assert not path.exists(), str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

def copy_bound_packet(source, destination, expected_sha, objects_key, expected_count):
    freeze = source / 'freeze.json'
    freeze_id = identity(freeze.read_bytes())
    assert freeze_id['sha256'] == expected_sha
    obj = read_json(freeze)
    rows = obj[objects_key]
    assert len(rows) + 1 == expected_count
    assert {str(p.relative_to(source)) for p in source.rglob('*') if p.is_file()} == {r['path'] for r in rows} | {'freeze.json'}
    results = []
    for row in rows:
        data = (source / row['path']).read_bytes()
        actual = identity(data)
        assert actual == {k: row[k] for k in actual}, row['path']
        out = destination / row['path']
        assert not out.exists(), str(out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
        results.append({'path': row['path'], **actual})
    target = destination / 'freeze.json'
    assert not target.exists()
    target.write_bytes(freeze.read_bytes())
    return {'source': str(source), 'copy': str(destination.relative_to(HERE)),
            'freeze': freeze_id, 'packet_count': expected_count, 'bound_rows': results,
            'all_bytes_unchanged': True}

author_check = copy_bound_packet(
    AUTHOR, HERE / 'author-snapshot',
    '06cb2df029e6557d02885f82b0040d9dc63a22fb5b7dffdb7aa1b9272242b3f8',
    'files', 37)
prep_check = copy_bound_packet(
    PREP, HERE / 'independent-source-preparation',
    '41ada17283bef1d5845d09ec58083d4340d90417ca8083c1103079e67000df7a',
    'objects', 33)
subject = identity((AUTHOR / 'whole-record-gaussian-scale-transfer.md').read_bytes())
assert subject['sha256'] == 'd016f836cd4dc9040cb3461dcbfa4c7dab86375dc50fe29ca5f8420e5a3e24be'
assert subject['bytes'] == 18214 and subject['LF'] == 184 and subject['CR'] == 0

formal_ranges = {
    'GW.md': [[1,155]],
    'GW-review.md': [[1,125]],
    'SSW.md': [[16,72],[200,293]],
    'SNC-v2.md': [[30,177]],
    'SQE.md': [[1,145]],
    'LH.md': [[95,209]],
    'PQ.md': [[1,88],[122,222]],
    'SP.md': [[1,85]],
    'CD.md': [[83,168]]
}
formal = []
for name, ranges in formal_ranges.items():
    path = AUTHOR / 'source-preparation/sources' / name
    data = path.read_bytes()
    assert max(b for a,b in ranges) <= data.count(b'\n')
    formal.append({'path': 'author-snapshot/source-preparation/sources/' + name,
                   'reading_ranges': ranges, 'distinct_formal_LF': sum(b-a+1 for a,b in ranges),
                   'scope': 'selected mathematical reading; no whole-body claim beyond these ranges',
                   **identity(data)})
assert sum(x['distinct_formal_LF'] for x in formal) == 1199

write_json(HERE / 'identity-evidence.json', {
    'subject': subject,
    'author_packet_verification': author_check,
    'reviewer_independent_preparation_verification': prep_check,
    'metadata_only': True, 'author_or_received_script_execution': False
})
write_json(HERE / 'reading-and-execution.json', {
    'reviewer': '/root/foundation_audit',
    'verdict': 'PASS unchanged IRI-v1; mandatory0 outstanding0; one complete IRI review, zero ancestor votes',
    'candidate_full_read': {'main_LF': 184, 'request_LF': 14, 'author_ledger_LF': 13, 'author_preparation_prose': 'full'},
    'independent_preparation': {'packet_count': 33, 'freeze_sha256': prep_check['freeze']['sha256'],
                                'old_texts': 18, 'full_scope_LF': 3779, 'fresh_distinct_LF': 1486,
                                'personally_retained_disjoint_LF': 2293},
    'formal_source_rechecks': formal,
    'formal_distinct_displayed_LF': 1199,
    'formal_overlap_with_preparation_LF': 919,
    'formal_additional_GW_selected_LF': 280,
    'display_repair': 'One combined four-source functions return truncated at the SQE/LH join; SQE51-145 and LH95-106 separately displayed untruncated to complete those declared ranges. No missing text counted from the first output.',
    'independence': {
        'prior_preparation_before_candidate': True,
        'new_proof_contribution_or_repair': False,
        'old_roles': 'SNC/SRP and neighboring source/kernel author; prior NPF/RM and other history/geometry/posterior reviewer. Not a new ancestor vote.',
        'root_role': 'Direction, source navigation and scope checks as disclosed by the author; no new proof credited.',
        'intervening_published_NWA_intake': 'The NWA131 bounded intake was read and sealed after independent old preparation. IRI formal handoff arrived before its final freeze but the IRI body/request/ledger were first opened only afterward. NWA is not an IRI proof premise, and neither preparation nor author history is backfilled.',
        'separate_NWA_freeze': '50364d2ac9564570788aa0f45b2874133308f43125456a00103f4aff7f95d45e'
    },
    'proof_coverage': [
        'IRI1-3 original one-pair plus vacuum, proper first-shift, unchanged fixed orders and actual residual colors',
        'IRI4-6 exact countable marked disintegration, all physical repetitions, N and Q normalizers, full ordinary versus proper output domains',
        'IRI7 same event/numeric cap/guard/complete functional, no future compensator substitution or Q continuation',
        'IRI8 GW4 homogeneous Fourier proof and exponent12, no finite-box or deleted-domain dilation',
        'IRI9 SQE original fixed corridor/image and backward scalar comparison, no arbitrary real collapse placement',
        'IRI10-12 bounded old A_s within full original P_u, positive-part sign, full-lifetime transfer then only input early subtraction',
        'IRI13 full-prior potential derived before early subtraction, selected image moment only, liminf2-log3',
        'IRI14 LH actual input minimum lift with all source/resummation factors, no w_s kernel transplant',
        'IRI15 density<=K on input completed record, pointwise terminal score and original mean, m>0 normalization only',
        'IRI16 original input mask discard retained, no image mask or assumed mark-tail payment',
        'Every unnumbered statement, contract table, fixed-source/free-volume/full-source/scale limit and degeneracy'
    ],
    'execution': {'self_authored_uv_metadata_runs': 1, 'uv_failures': 0,
                  'mathematical_programs': 0, 'received_helpers_executed': 0,
                  'new_GET': 0, 'new_primary': 0, 'enumeration_or_simulation': 0,
                  'writes': 'only new independent review directory',
                  'author_and_preparation_unchanged': True,
                  'repo_remote_old_packet_mutations': 0}
})

for original, check in [(AUTHOR, author_check), (PREP, prep_check)]:
    assert identity((original/'freeze.json').read_bytes()) == check['freeze']
    for row in check['bound_rows']:
        assert identity((original/row['path']).read_bytes()) == {k:row[k] for k in identity(b'')}

objects = []
for path in sorted(HERE.rglob('*')):
    if path.is_file():
        assert path.name != 'freeze.json' or path.parent != HERE
        objects.append({'path': str(path.relative_to(HERE)), **identity(path.read_bytes())})
freeze = {'status': 'complete independent nonauthor review PASS; unchanged IRI-v1; zero mandatory/outstanding',
          'frozen_actual_utc': datetime.now(timezone.utc).isoformat(),
          'bound_count': len(objects), 'packet_count': len(objects)+1, 'objects': objects}
write_json(HERE/'freeze.json', freeze)
for name in ['review-whole-record-gaussian-scale-transfer.md', 'freeze.json']:
    print(json.dumps({'path': str(HERE/name), **identity((HERE/name).read_bytes())}, ensure_ascii=False))
print(json.dumps({'bound_count': len(objects), 'packet_count': len(objects)+1, 'author_unchanged': 37, 'independent_prep_unchanged': 33}))
