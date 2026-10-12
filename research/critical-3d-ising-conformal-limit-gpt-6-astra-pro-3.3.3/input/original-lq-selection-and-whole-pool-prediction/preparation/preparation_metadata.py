"""New metadata-only old-source preparation; no received helper is imported.

All old objects are read only. Writes are exclusive and confined to this stage.
The source semantics below describe actually read existing papers, not a new
candidate. No mathematical computation or candidate verdict is performed.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-selected-spin-route/lq-pool-review-preparation'
LOC = BASE / 'oct11-source-response-route/lq-original-pool-prediction-route/old-source-locators.json'
PEER = BASE / 'oct11-source-response-route/p64-lq-prediction-intake'
PEER_OLD = BASE / 'oct11-source-response-route/peer331-p62-p63-intake'
OWN = BASE / 'oct11-selected-spin-route/next-peer331-p62-intake'
PGR = BASE / 'oct11-selected-spin-route/pgr-review-author-acceptance/acceptance-freeze.json'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
SEMANTICS = {
    'P64': 'Entire original-pool optimal nonlinear energy on a beta-measurable source-mass gate; relative global phases for the diagonal and old absolute-color pair posterior for the other summand. Pre-color bounded j, two original priors, same actual integer history and Gaussian doses. Pointwise alpha-squared bound with fixed or explicit B,L costs; unscaled gate-removal tail and conditional full-versus-pool P63 innovation remain distinct.',
    'P63': 'Bounded actual physical density versus the original independent spin reference, weighted Lee-Yang small-ball and selected second-moment floor at fixed positive mass and cap. Corrected finite-graph scope only for Sections1-3; full Gaussian response in Section4 uses the original homogeneous critical source. No actual-pool lower bound or constructed collapse family.',
    'P65': 'Deduplication and scope context only: actual specified BCR selectors, complete raw-root field and true double-vacuum exterior. Upper budget removes pairs with one entire exterior component in a root neighborhood; actual far fixed-cut mass remains. Not an optimal-prediction premise, not a whole-response upper bound and not a positive-mass theorem.',
    'P62': 'Complete OPP1-26: same original two-prior/current/physical law and beta plus two pool Gaussian observers; bounded pre-color density, exact enlarged pair posterior, source-biased moments, full unscaled nonlinear upper, particular observable whole-chi/min-hit transfer and its mass/alpha costs. No unbounded-density or uniform alpha-squared ungated theorem.',
    'CFK': 'Complete actual integer-current to fair raw-q to equal-q augmentation to fair augmented first-sign kernel; full-source output rho bias is a marginal only. Fixed-mark complete-component critical passage and summable-source extension keep their actual source and count boundaries.',
    'PPD': 'Complete original queried-pool and genuine coarse-parity padding law before selection, both original source priors and actual counts. Unit-noise mixed coefficient and actual pool norm retain original normalization; no selected product-padding replacement or optimal-energy reversal.',
    'WPV': 'Complete original whole mixed coefficient, four-sign reduction, colored-base identities and factorial/source-biased cutoff. Bounds on J are not upper bounds on every nonlinear predictor. Root and selected are old proof coauthors; their own acceptance adds no new nonauthor vote.',
    'SSG': 'Complete actual selected physical posterior, original current restoration, binary Gaussian identity and full-site probe; full-site signal cannot be pushed down to the actual pool. Selected is its old author, and source_response its old nonauthor reviewer; those roles are not a new candidate vote.',
    'ACW': 'Complete reviewed direct contract only: same-P Lq actual attachment density and higher actual pool norms bound the whole mixed coefficient. Root/pool and xi moments are on the precise strict-record E_eta family; cap/allocation cost and positive normalized mass costs remain. No automatic family intersection, pointwise bound from Lq, or nonlinear optimal-energy bound. Deeper OPRM/ICT/RGT/PRT/GRC papers are not freshly audited here.'
}
READS = {
    'p64-main': ['7ce0e7:1-150', '23a085:151-274'],
    'p64-review': ['023b25:1-120', '0c4e58:121-223'],
    'p64-source': ['bcb148:all165'],
    'p64-adoption': ['a311fd:all190'],
    'p64-report': ['fd4855:all115; fully visible before later outer clipping'],
    'P63 main': ['1c8431:all210'],
    'P63 complete review': ['c473d1:1-110', '69e3bb:111-203'],
    'P63 frozen source': ['23ecfb:all95'],
    'P63 source adoption': ['45e0f5:all121'],
    'P63 report and adoption': ['8c5394:all128'],
    'p65-main': ['e9fde4:1-180', '830649:181-329'],
    'p65-review': ['308226:1-145', '0dc897:146-278'],
    'p65-source': ['4f5bea:all69'],
    'p65-adoption': ['0f99e3:all139'],
    'p65-report': ['4f8444:all76']
}


def stamp():
    return datetime.now(timezone.utc).isoformat()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def fields(row):
    row = row.get('identity', row)
    return {k: row[k] for k in FIELDS if k in row}


def absolute(root, path):
    p = Path(path)
    return p if p.is_absolute() else root / p


def write_new(name, data):
    p = OUT / name
    if not p.parent.resolve().is_relative_to(OUT.resolve()):
        raise ValueError('Outside preparation stage')
    with p.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')


def family(label):
    return label.split()[0].split('-')[0].upper()


def audit():
    if (OUT / 'preparation-freeze.json').exists():
        raise ValueError('Already frozen')
    checks, guarded, records = [], {}, []

    def compare(category, item, actual, expected):
        row = {'category': category, 'item': str(item), 'equal': actual == expected}
        if actual != expected:
            row.update(actual=actual, expected=expected)
        checks.append(row)

    def guard(category, path, expected=None):
        path = Path(path)
        current = identity(path)
        guarded[str(path)] = current
        if expected is not None:
            expected = fields(expected)
            compare(category, path, {k: current[k] for k in expected}, expected)
        return current

    guard('formal_locator', LOC, {'bytes': 18312, 'LF': 346,
        'sha256': '424566e0031c20a44bf71d9b09a29f43c1b016af6fe667a1c4346ff48cd095c0',
        'git_blob': 'b330157ae7b4a18b0d40a52ac2b086d0d0d83b29'})
    locator = read(LOC)
    for a in locator['anchors']:
        guard('offered_old_anchor', a['path'], a)
    peer_freeze = read(PEER / 'intake-freeze.json')
    peer_map = {r['path']: r for r in peer_freeze['bound_files']}
    peer_scope = read(PEER / 'source-scope.json')
    own_freeze = read(OWN / 'intake-freeze.json')
    guard('personal_old_freeze', OWN / 'intake-freeze.json',
          {'sha256': 'a54eab5126552f611a9e6c26fff95576875a320c86cd3933c095f0a7f75a41c7'})
    own_map = {str(absolute(OWN, r['path'])): r for r in own_freeze['bound_objects']}
    own_sources = read(OWN / 'source-identities.json')['objects']
    own_by_sha = {r['identity']['sha256']: r for r in own_sources}
    for name in ('source-reading-and-role-ledger.md', 'source-identities.json',
                 'p62-original-pool-intake-and-interface-comparison.md'):
        guard('personal_read_evidence', OWN / name, own_map[str(OWN / name)])
    guard('completed_PGR_priority_stage', PGR,
          {'sha256': 'c2993663448657a0338222c30a784bfe07ec9828256440a54d3478b4ce03758e'})
    p63f = PEER_OLD / 'intake-freeze.json'
    guard('P63_old_authority', p63f, peer_scope['old_anchor']['freeze'])
    p63map = {r['path']: r for r in read(p63f)['bound_files']}
    offered = locator['objects']
    additional = [r for r in peer_scope['prior_complete'] if r['label'].startswith('P63 ')]
    additional += [r for r in peer_scope['current'] if r['label'] in
                   {'p65-main', 'p65-review', 'p65-source', 'p65-adoption', 'p65-report'}]
    compare('inventory', 'offered sources', len(offered), 19)
    compare('inventory', 'additional P63/P65 complete context', len(additional), 10)
    for source in offered + additional:
        label, pin = source['label'], source['identity']
        path = Path(pin['path'])
        actual = guard('current_source_body', path, pin)
        compare('old_direct_authority_member', label, fields(peer_map[str(path)]), actual)
        old_family = family(label)
        row = {'label': label, 'path': str(path), 'identity': actual,
               'offered_locator_member': source in offered,
               'semantic_scope': SEMANTICS[old_family], 'new_candidate_premise_adopted': False,
               'new_candidate_verdict': None, 'new_independent_votes': 0}
        if label in READS:
            row.update(reading_category='current_complete_body',
                       actual_reading=READS[label], same_actor_prior_reading_reused=False)
            if old_family == 'P63':
                compare('P63_direct_member', label, fields(p63map[str(path)]), actual)
            else:
                anchor = next(r for r in peer_scope['current'] if r['label'] == label)
                row['fixed_ref_as_declared_by_old_intake'] = peer_scope['fixed_ref']
                row['repository_path'] = anchor['repository_path']
        else:
            old = own_by_sha[actual['sha256']]
            old_path = absolute(OWN, old['identity']['path'])
            old_actual = guard('own_prior_body', old_path, old['identity'])
            compare('personal_frozen_member', label, fields(own_map[str(old_path)]), old_actual)
            compare('same_actor_exact_body', label, old_actual, actual)
            compare('same_actor_byte_equality', label,
                    hashlib.sha256(old_path.read_bytes()).hexdigest(),
                    hashlib.sha256(path.read_bytes()).hexdigest())
            row.update(reading_category='same_actor_prior_complete_exact_reuse',
                       same_actor_prior_reading_reused=True, actual_reading=[],
                       personal_copy=str(old_path), personal_identity=old_actual,
                       personal_evidence=str(OWN / 'source-reading-and-role-ledger.md'),
                       personal_source_record=old)
            if old_family == 'ACW' and label.endswith('main'):
                row['actual_reading'] = ['dfbac3:72-233', '5677da:234-310']
                row['current_partial_reread_not_a_new_complete_read'] = True
        records.append(row)
    compare('inventory', 'complete current', sum(r['reading_category']=='current_complete_body' for r in records), 15)
    compare('inventory', 'personal exact reuse', sum(r['same_actor_prior_reading_reused'] for r in records), 14)
    compare('prior_actor', 'reader', own_freeze['reader'], '/root/selected_spin_route')
    compare('chronology', 'PGR freeze before new opening',
            read(PGR)['frozen_utc'] < read(OUT / 'opening-contact.json')['created_utc'], True)
    summary = {'actor': '/root/selected_spin_route', 'verified_utc': stamp(),
               'kind': 'Own new metadata validation, not mathematical testing',
               'checks': len(checks), 'differences': sum(not r['equal'] for r in checks),
               'category_counts': dict(Counter(r['category'] for r in checks)),
               'sources': len(records), 'current_complete_bodies': 15,
               'same_actor_prior_complete_reuses': 14, 'old_authority_full_packages_replayed': 0,
               'guarded_unique_files': len(guarded), 'new_candidate_contact': False,
               'new_candidate_verdict': None, 'new_independent_votes': 0,
               'received_helpers_run_import_source': 0, 'mathematical_programs': 0,
               'current_remote_GETs': 0, 'old_or_peer_or_remote_writes': 0}
    result = {'summary': summary, 'checks': checks,
              'guarded_objects': [{'path': p, 'identity': i} for p, i in sorted(guarded.items())]}
    scope = {'actor': '/root/selected_spin_route', 'created_utc': stamp(),
             'scope': 'Existing sources only, complete own reading or exact personal reuse',
             'records': records, 'offered_author_history_is_not_this_reader_history': True,
             'source_reviews_not_new_candidate_votes': True, 'new_candidate_verdict': None}
    write_new('metadata-verification.json', result)
    write_new('source-reading-records.json', scope)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if summary['differences']:
        print(json.dumps([r for r in checks if not r['equal']], ensure_ascii=False))
        return 1
    return 0


def freeze():
    previous = read(OUT / 'metadata-verification.json')
    if previous['summary']['differences']:
        raise ValueError('Unresolved metadata difference')
    external = previous['guarded_objects']
    for r in external:
        if identity(r['path']) != r['identity']:
            raise ValueError('Old source changed: ' + r['path'])
    resident = sorted(p for p in OUT.rglob('*') if p.is_file())
    bound = [{'path': str(p.relative_to(OUT)), 'kind': 'resident', **identity(p)} for p in resident]
    bound += [{'path': r['path'], 'kind': 'external_exact_source_or_personal_evidence', **r['identity']} for r in external]
    data = {'actor': '/root/selected_spin_route', 'frozen_utc': stamp(),
            'kind': 'Independent old-source preparation before formal candidate handoff',
            'new_candidate_contact': False, 'new_candidate_verdict': None,
            'new_proofs': 0, 'new_independent_votes': 0, 'original_problem': 'OPEN',
            'resident_bound_count': len(resident), 'external_bound_count': len(external),
            'bound_count': len(bound),
            'resident_files_including_this_freeze': sorted([str(p.relative_to(OUT)) for p in resident]+['preparation-freeze.json']),
            'all_guarded_old_bytes_unchanged': True, 'bound_objects': bound,
            'received_helpers_run_import_source': 0, 'mathematical_programs': 0,
            'remote_writes': 0, 'old_or_peer_writes': 0,
            'future_review': 'Await complete formal handoff in a different new directory; no verdict is preassigned.',
            'this_freeze_excludes_own_identity': True}
    write_new('preparation-freeze.json', data)
    print(json.dumps({'identity': identity(OUT / 'preparation-freeze.json'),
                      'bound_count': len(bound), 'files': len(resident)+1,
                      'frozen_utc': data['frozen_utc']}, indent=2))


def verify():
    p = OUT / 'preparation-freeze.json'
    data = read(p)
    bad = [r['path'] for r in data['bound_objects']
           if identity(absolute(OUT, r['path'])) != fields(r)]
    files = sorted(str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file())
    print(json.dumps({'verified_utc': stamp(), 'freeze': identity(p),
                      'bound_checked': len(data['bound_objects']), 'differences': bad,
                      'fileset_equal': files == data['resident_files_including_this_freeze']}, indent=2))
    return bool(bad or files != data['resident_files_including_this_freeze'])


if __name__ == '__main__':
    commands = {'audit': audit, 'freeze': freeze, 'verify': verify}
    sys.exit(commands[sys.argv[1]]() or 0)
