"""CK source identity preparation only; no mathematical computation."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'core-kl-payment-followup'

def identity(p):
    b = p.read_bytes()
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def save_new(p, b):
    assert OUT in p.parents
    if p.exists():
        assert p.read_bytes() == b, f'refuse differing overwrite: {p}'
    else:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b)

def dump(p, obj):
    save_new(p, (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode())

PACKETS = {
    'P32-intake': BASE / 'p32-history-intake',
    'CP': BASE / 'history-compensator-partition-followup',
    'CO': BASE / 'core-reference-occupation-followup',
    'CO-review': BASE / 'core-reference-occupation-review',
    'IF-v1': BASE / 'initial-source-feasibility-diagnostic',
}
PINS = {
    'CP': '68e12ef0f591d60c73cb036d6e2c59bd76d71ca008235aabae5cdd5189519f83',
    'CO': '2c7b6270779d216bac08650b8762b1b37821dfaa551bafd690542dfe2dbab27d',
    'CO-review': 'd0b050551a2e7a4d0cfc0a10ef1f3aecef30d8cbfb4bc861ba86b0d1a50ed349',
}
verified = {}
bound = {}
for key, directory in PACKETS.items():
    fp = directory / 'freeze.json'
    fi = identity(fp)
    if key in PINS:
        assert fi['sha256'] == PINS[key], (key, fi)
    frozen = json.loads(fp.read_text())
    rows = frozen.get('objects', frozen.get('files'))
    assert isinstance(rows, list)
    bound[key] = {r['path']: r for r in rows}
    for row in rows:
        got = identity(directory / row['path'])
        for fld in ('bytes', 'LF', 'CR', 'sha256'):
            assert got[fld] == row[fld], (key, row['path'], fld)
        assert got['git_blob'] == row.get('git_blob', row.get('blob')), (key, row['path'])
    verified[key] = {'source': str(fp), **fi, 'bound_objects_verified': len(rows)}
    save_new(OUT / 'provenance' / (key + '-freeze.json'), fp.read_bytes())

# Every copied source is present in an exact source freeze checked above.
specs = [
    ('P32-GI.md', 'P32-intake', 'sources/work/ns-covariance-guarded-information-bound.md', 'fresh complete mathematical', [[1,303]], 'GI1–29 and full actual laws/limits; CK uses reverse GKS, prospective guard and proper law translation.'),
    ('P32-TP.md', 'P32-intake', 'sources/work/ns-rare-answer-tail-information.md', 'fresh complete mathematical', [[1,321]], 'TP1–27, exact post-answer ratios, real overshoot and finite-KL frontier; no tail-rate upgrade.'),
    ('P32-review.md', 'P32-intake', 'sources/work/review-p32-guarded-information.md', 'fresh complete mathematical', [[1,132]], 'Complete GI/TP review and precise historical source scope; no new ancestor review.'),
    ('P32-intake.md', 'P32-intake', 'intake.md', 'fresh complete bounded intake', [[1,212]], 'Original proper versus normalized laws, guarded versus HC overshoot, source frontier.'),
    ('SFN.md', 'CP', 'sources/SFN.md', 'fresh complete mathematical; own prior author', [[1,206]], 'All SFN1–15, actual local minor and source-normalizer cancellation, SP loss l.'),
    ('IM.md', 'IF-v1', 'sources/initial-gaussian-source-response.md', 'fresh complete mathematical', [[1,303]], 'Full IM1–24; only original Gaussian IM4/7 and original same-H lower envelope IM13 used.'),
    ('AD.md', 'CP', 'sources/AD.md', 'fresh selected; retained previous complete', [[190,340]], 'Exact actual detour, Jeffreys identity and source-denominator boundary; all 405 LF retained from CP review.'),
    ('CP.md', 'CP', 'target-core-partition-and-reciprocal-history.md', 'retained previous complete', [[1,271]], 'CP law, projected core, exact source-square payment and actual critical passage; author previously reviewed CP.'),
    ('CO.md', 'CO', 'certified-core-reference-occupation.md', 'retained complete; own prior author', [[1,236]], 'Complete certified-core reference; only its reviewed restricted geometry and occupation theorem used.'),
    ('CO-review.md', 'CO-review', 'review-certified-core-reference-occupation.md', 'fresh complete mathematical', [[1,138]], 'Complete nonauthor PASS received after CK derivation and P33 intake, before CK freeze; no CK proof contribution.'),
]
sources = []
for name, key, rel, mode, ranges, scope in specs:
    assert rel in bound[key], (key, rel)
    src = PACKETS[key] / rel
    dst = OUT / 'sources' / name
    save_new(dst, src.read_bytes())
    sources.append({'path': str(dst.relative_to(OUT)), 'copied_from': str(src),
                    'source_freeze_key': key, **identity(dst), 'read_mode': mode,
                    'inclusive_read_ranges': ranges, 'used_scope': scope})

# Fixed-ref remote bodies were freshly GET-read before this metadata run.
parent_snapshot = BASE / 'core-occupation-initial-parent.json'
snap = json.loads(parent_snapshot.read_text())
ref = '54c00422ec49feb9ffc016ab7e60c7b707b82b2d'
tree_sha = '7c8652a9a133f3b5901995802e5406db8f7ea59a'
assert snap['head'] == ref and snap['commit']['tree']['sha'] == tree_sha
assert snap['tree']['sha'] == tree_sha and not snap['tree'].get('truncated', False)
leaves = {e['path']: e for e in snap['tree']['tree'] if e['type'] == 'blob'}
prefix = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/'
p33 = [
    ('work/ns-high-covariance-target-information.md', 'fresh complete mathematical', 318, 'P33-HC1–29; complete frontier comparison, not a CK premise.'),
    ('work/ns-source-annihilation-information.md', 'fresh complete mathematical', 244, 'SA1–21; original-law incident sector and separate TIP policy scope, not a CK premise.'),
    ('work/review-p33-information-payments.md', 'fresh complete mathematical', 117, 'Full independent SA/HC review; no extra review vote or deep-primary read inferred.'),
    ('output/ns-high-covariance-information-payments-2026-10-09.md', 'fresh complete bounded report', 206, 'Complete report, historical prepublication prose and exact remaining O1–5 boundary.'),
]
membership = []
for rel, mode, count, scope in p33:
    p = OUT / 'p33-sources' / Path(rel).name
    ident = identity(p)
    leaf = leaves[prefix + rel]
    assert ident['git_blob'] == leaf['sha'] and ident['bytes'] == leaf['size']
    assert ident['LF'] == count and ident['CR'] == 0
    url = f'https://api.github.com/repos/TheorySwampland/ising-model/contents/{prefix}{rel}?ref={ref}'
    item = {'path': str(p.relative_to(OUT)), 'repository_path': prefix + rel,
            'fixed_ref': ref, 'true_tree': tree_sha, 'retrieval_url': url,
            'retrieval': 'Actual read-only GitHub contents GET; complete UTF-8 body restored to exact leaf bytes.',
            **ident, 'read_mode': mode, 'inclusive_read_ranges': [[1,count]], 'used_scope': scope}
    sources.append(item)
    membership.append({'repository_path': prefix + rel, 'git_blob': leaf['sha'], 'bytes': leaf['size']})
dump(OUT / 'provenance' / 'P33-snapshot-membership.json', {
    'source_snapshot': str(parent_snapshot), 'snapshot_identity': identity(parent_snapshot),
    'fixed_ref': ref, 'true_tree': tree_sha, 'snapshot_entries': len(snap['tree']['tree']),
    'fresh_remote_reads': 'Only four listed contents GETs; full tree was root-acquired, locally membership-checked.',
    'leaves': membership,
})

fresh_math = sum(s['LF'] for s in sources if s['read_mode'].startswith('fresh complete mathematical'))
fresh_context = sum(s['LF'] for s in sources if s['read_mode'].startswith('fresh complete bounded'))
assert (fresh_math, fresh_context) == (2082, 418)
dump(OUT / 'sources-and-scope.json', {
    'unit': 'Ising 3.3.3', 'label': 'CK author v1', 'author': '/root/foundation_audit',
    'sources': sources, 'verified_source_packets': verified,
    'fresh_complete_mathematical_source_LF': fresh_math,
    'fresh_selected_mathematical_source_LF': 151,
    'fresh_complete_report_and_intake_LF': fresh_context,
    'retained_complete_proofs': {'AD': 405, 'CP': 271, 'CO': 236},
    'CO_status_at_CK_freeze': 'Complete nonauthor PASS, zero mandatory changes; complete 138-LF review freshly read and separately bound.',
    'chronology': 'P32/IM/SFN reads and CK deduction; P33 actual publication notice, fixed-ref retrieval and complete four-body intake; CO PASS receipt and full review read; final CK freeze.',
    'P33_comparison': 'Large full shifted source and high-G unweighted sectors remain credited. CK nominal-core square and ordinary loss submeasure are distinct; no full-repository priority or universal-improvement claim.',
    'deep_sources': 'No fresh full primary paper, TIP or magnetic-saturation-original audit. Those P33 ancestors are comparison context only and not new CK premises.',
    'roles': {'CK_author': '/root/foundation_audit', 'root': 'Direction and notifications only; no proof step.',
              'transport_review': 'CO reviewer and KR author; no CK derivation supplied; later assigned CK nonauthor review.',
              'new_unit_intake': 'P32 intake and CP author; no CK derivation supplied.',
              'author_prior': 'SFN/DH/CO author, CP nonauthor reviewer; none is an independent CK vote.'},
    'mathematical_program_runs': 0, 'new_independent_review_votes': 0,
})
objects = [{'path': str(p.relative_to(OUT)), **identity(p)}
           for p in sorted(OUT.rglob('*')) if p.is_file() and p.name != 'freeze.json']
dump(OUT / 'freeze.json', {'unit': 'Ising 3.3.3', 'label': 'CK author v1',
                         'author': '/root/foundation_audit',
                         'main': 'guarded-target-secants-and-core-kl-payment.md',
                         'status': 'author-frozen; requires complete separate nonauthor review',
                         'bound_count': len(objects), 'packet_count_including_freeze': len(objects)+1,
                         'objects': objects, 'mathematical_program_runs': 0,
                         'new_independent_review_votes': 0,
                         'old_packets_repository_and_remote_unchanged': True})
print(json.dumps({'packet_files':len(objects)+1,'bound_files':len(objects),
                  'main':identity(OUT/'guarded-target-secants-and-core-kl-payment.md'),
                  'freeze':identity(OUT/'freeze.json'),
                  'fresh_full_math_source_LF':fresh_math,
                  'fresh_selected_math_LF':151, 'fresh_context_LF':fresh_context}, indent=2))
