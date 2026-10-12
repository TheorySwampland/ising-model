"""Self-authored text/identity metadata only; no mathematical computation."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit')
OUT = ROOT / 'pgr-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def differences(actual, expected):
    return {k: {'actual': actual[k], 'expected': expected[k]} for k in FIELDS
            if k in expected and actual[k] != expected[k]}

def load(path):
    return json.loads(Path(path).read_text())

def write_new(name, value):
    with (OUT / name).open('x') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

locator_path = OUT / 'received-old-source-locators.json'
locator = load(locator_path)
assert identity(locator_path)['sha256'] == 'db411db6c33134fd43a0f83c4eb23429f045e448d2b0665ec0e6a80648d2abb1'
freeze_specs = {
    'LTS': ('next-actual-geometry-variance-gap/lts-freeze.json', 'bbf4198a1572ebd7f7010e81ea5ba2b0d9ae63a1c655861abd4081333a66aeb5'),
    'WPV': ('wpv-review/review-freeze.json', '8208b91d158c6b4dfcda71a30256821c061101a550699de257f1f3962c44cc3d'),
    'MPC': ('mpc-review/review-freeze.json', 'bea7b2c8b4c64db420866855a0e7090a790c581fb583ee89dc51fa47d4374c0b')}
freezes = {}
anchors = []
for name, (rel, sha) in freeze_specs.items():
    path = ROOT / rel
    actual = identity(path)
    assert actual['sha256'] == sha
    freezes[name] = (path, load(path))
    anchors.append({'name': name, 'path': str(path), 'identity': actual,
                    'current_scope': 'Exact freeze identity and selected member/role/reading fields only; no full old payload reexecution.'})

def member_guard(freeze_name, path, expected=None):
    fp, fd = freezes[freeze_name]
    members = fd.get('bound_objects', fd.get('files', []))
    matches = []
    for entry in members:
        mp = Path(entry['path'])
        if not mp.is_absolute():
            mp = fp.parent / mp
        if mp == Path(path):
            matches.append(entry)
    assert len(matches) == 1, (freeze_name, path, len(matches))
    actual = identity(path)
    diff = differences(actual, matches[0])
    if expected is not None:
        diff.update(differences(actual, expected))
    assert not diff, (path, diff)
    return {'freeze': str(fp), 'member_path': str(path), 'identity': actual,
            'compared_fields': list(FIELDS), 'differences': diff,
            'deep_nested_payload_sets_reexecuted': False}

evidence_specs = [
    ('LTS', ROOT / 'next-actual-geometry-variance-gap/source-identity-and-reuse.json',
     'dba059e8931edacbdfe431181a76a723d4686be0ed8eb655405dc68f2c3fed9e',
     'Six source_records for governance, CFK pair and SSG pair; all fields displayed in 310a3d. Other LTS mathematics is not a PGR preparation premise.'),
    ('WPV', ROOT / 'wpv-review/source-object-coverage.json',
     '7c197f1a6fce146def2a5f3eabe57d662dc81323c0a7f88211aa2f8c38196630',
     'SP pair records7/8, PPD pair11/12, IRM pair18/19 in full selected fields; roles records13/29 also inspected, then their current source bodies fully reread. Not the whole1911LF raw JSON.')]
evidence = []
for fname, path, sha, scope in evidence_specs:
    assert identity(path)['sha256'] == sha
    evidence.append({'path': str(path), 'identity': identity(path),
                     'current_read_domain': scope, 'member_guard': member_guard(fname, path)})

reuse = {}
old_lts = load(evidence_specs[0][1])
lookup = {Path(x['absolute_path']).name: x for x in old_lts['source_records']}
for current, old in [('cfk-main.md','cfk-main.md'), ('cfk-review.md','cfk-review.md'),
                     ('ssg-main.md','ssg-main.md'), ('ssg-review.md','ssg-review.md'),
                     ('agents.md','root-agents.md'), ('own-problem.md','own-problem.md')]:
    record = lookup[old]
    guard = member_guard('LTS', record['absolute_path'], record['identity'])
    reuse[current] = {'same_person_prior_complete_LF': record['same_actor_prior_complete_LF'],
        'exact_prior_alias': record['absolute_path'], 'member_guard': guard,
        'reading_evidence_path': str(evidence_specs[0][1]), 'reading_evidence_label': record['label'],
        'current_PGR_body_read_ranges': [], 'prior_complete_scope': record['current_adoption_scope'],
        'historical_reading_record': record['same_actor_prior_reading_record'],
        'inherited_fixed_locators': record['inherited_fixed_repository_locators']}
old_wpv = load(evidence_specs[1][1])
for record in old_wpv['source_records']:
    if record['record'] not in (7, 8, 11, 12, 18, 19):
        continue
    assert record['same_person_prior_complete_mathematical_read']
    current = Path(record['path']).name
    reuse[current] = {'same_person_prior_complete_LF': record['identity']['LF'],
        'exact_prior_alias': record['path'], 'member_guard': member_guard('WPV', record['path'], record['identity']),
        'reading_evidence_path': str(evidence_specs[1][1]), 'reading_evidence_record': record['record'],
        'current_PGR_body_read_ranges': [], 'prior_complete_scope': record['current_semantic_scope'],
        'historical_reading_record': record['same_person_prior_evidence'],
        'inherited_fixed_locators': record['inherited_fixed_locators']}

mpc_path, mpc = freezes['MPC']
for current, sha in [('mpc-main.md','9872a0964316f3ec0c58a83824c70b9fc2e930f4880533144520e4aa0fb8a9f7'),
                     ('mpc-review.md','7c27b837a2d6c5c2307b305e326850ce061c8ace2cf6f1141e8f2707a19961d9')]:
    entries = [e for e in mpc['files'] if e['sha256'] == sha]
    assert len(entries) == 1
    path = mpc_path.parent / entries[0]['path']
    reuse[current] = {'same_person_prior_complete_LF': entries[0]['LF'],
        'exact_prior_alias': str(path), 'member_guard': member_guard('MPC', path),
        'reading_evidence_path': str(mpc_path), 'reading_evidence_fields': ['candidate_main','semantic_readback','reviewer','candidate_author'],
        'current_PGR_body_read_ranges': [],
        'prior_complete_scope': 'Own complete MPC nonauthor review of all390LF and own complete298LF report: actual mixed-source same-pool information, true completed j, physical kernel, original Gaussian profile, complete critical passage and current-certificate decay. No new MPC vote.',
        'historical_reading_record': {'reviewer': mpc['reviewer'], 'candidate_author': mpc['candidate_author'],
                                      'semantic_readback': mpc['semantic_readback']},
        'inherited_fixed_locators': []}
assert len(reuse) == 14

full_reads = {
 'peer-entry.md': ['e8c943:1-67'], 'ctr-main.md': ['3017a1:1-179'], 'ctr-review.md': ['85df5d:1-110'],
 'cc-main.md': ['88ca3e:1-245','2b3c5c:246-489'],
 'cc-review.md': ['e0a7b1:1-132 prior to combined outer omission','6db79b:123-157 recovery'],
 'cc-handoff.md': ['combined original result:16-192 after omission','11b5e3:1-35 recovery'],
 'osr-main.md': ['0146fe:1-218','fa89d4:219-417'], 'osr-review.md': ['a81de9:1-210','5a07ea:211-391'],
 'osg-main.md': ['4e427b:1-225','48ef36:226-423'], 'osg-review.md': ['b87a4e:1-312'],
 'ghsc-main.md': ['e8270c:1-586'], 'ghsc-review.md': ['bc48c2:1-115'],
 'real-main.md': ['1d3d98:1-362'], 'real-review.md': ['721294:1-258'],
 'cpg-main.md': ['543026:1-294'], 'cpg-review.md': ['b37ac6:1-231'],
 'relative-scout.md': ['b785fc:1-300'], 'relative-main.md': ['ad3723:1-156'], 'relative-review.md': ['b267d3:1-132'],
 'intake-17.md': ['9fc145:1-110'], 'batch17-report.md': ['4d218d:1-190'], 'source17.json': ['a8bc6f:1-149 all fields'],
 'ssg-roles.md': ['3b8fcc:1-36'], 'ppd-roles.md': ['77fc3b:1-46']}

scopes = {
 'agents.md': 'Governing original30LF: uv-only Python and session restrictions; no AGENTS2 or Forum access.',
 'own-problem.md': 'Complete original18LF conjunction, including actual critical free nearest-neighbor Z3, fixed pure power, all-real-mesh S-prime, all Schwartz mixed moments, non-Gaussianity, OS/clustering and full Mobius. OPEN.',
 'peer-entry.md': 'Complete peer governance/target; broader navigation permissions do not override current session exclusions.',
 'ctr': 'Exact full marked factorial current/occurrence/root law, shape disintegration, shifted-lattice Gaussian center, contact event and relative barycenter bound; no endpoint/attachment floor.',
 'cc': 'Both distinct parity/complete-support conditional laws, actual half-coupling source denominator, even-decoration locality, source-aware path budget, separated-odd-group implication, singleton obstruction, complete single-current critical finiteness and full conditional passage.',
 'osr': 'Actual one-source denominator, confinement/escape, occurrence versus odd-incidence Palm, fixed-ratio intact core, full-Schwartz original normalization, distinct field windows, and fixed-source physical/ghost law construction.',
 'osg': 'Exact actual ghost/odd-source marginals, quadratic repeat cost, distinct Lee-Yang count products, same-scale Poisson-pair TV/entropy with actual pressure cost, original fixed-count lists and finite physical-current sectors, precise marginal infinite scope.',
 'ghsc': 'Complete current published main and old review understood. Pair-source Gaussian envelope/widening is distinct from fourth-defect-weighted geometry; reverse exact auxiliary heat comparison, radial transport and unpaid amplitude retained. No law substitution.',
 'real': 'Complete current published response body and earlier-review contract: FKG then nonnegative-field GHS comparator, all-zero lower response, optimization, actual critical boundary/susceptibility scope, separation and unpaid boundary-to-bulk amplitude.',
 'cpg': 'Exact repeated-root J4 subseries and one-half factor, actual connected two-source current, genuine initial path vertices, pair endpoint localization/separation, all-real explicit growth and subevent-only ceiling. Optional reviewer IR-C separately encountered, not presumed adopted.',
 'relative': 'CRB/CRS complete proofs: isolated finite-energy subevent, original-edge two-source strengthening, both marking factors and J2 subtraction, whole-record moment plus shape center bound, paid relative occurrence radius; no path containment or positive amplitude.',
 'intake-17.md': 'Full old intake including indirect peer-report formulas and section7 unreviewed stronger subevent upper suggestion; none upgrades those reported bodies to a current personal read or a reviewed PGR premise.',
 'batch17-report.md': 'Full later adoption chronology and exact three-main/two-review scope, scratch openings retained, retired authors not assigned later reading; optional IR-C and intake7 excluded.',
 'source17.json': 'All149LF metadata fields read; later adopter scope and seven publication identities compared to explicitly delivered current copies. Publication/GET claims belong to source author.',
 'cfk': 'Same-person complete350/211LF reuse: original pair-source and source-bias factors, full integer-current/color/FK/spin law, exact natural physical density, full-K disintegration, critical complete-component and summable-source passage. No arbitrary graph/current law substitution.',
 'ssg': 'Same-person complete421/261LF reuse plus current36LF roles: original source prior, actual selected kernel and completed j, monochromatic certified-block Gaussian sufficient statistic, original lambda and profile, unnormalized moments/mass and exact response bounds.',
 'ppd': 'Same-person complete296/197LF reuse plus current46LF roles: parity-only genuine padding, unselected pool moments, actual unit-noise observation, original physical kernel, current-versus-pool bounds and unpaid weighted response. Historical pending source stages retained.',
 'mpc': 'Same-person complete390/298LF own prior nonauthor review reused: legal same-pool side information and posterior, original current/source law and j, complete critical passage, all-real original profile and certificate decay; prior vote not reissued.',
 'sp': 'Same-person complete278/239LF reuse: ordinary parity trace, repeated-mark empty trace, genuine independent double-even queried padding and original residual vacua. Complete review covers EJ/SR/SP, not all their unread primary ancestry.',
 'irm': 'Same-person complete198/95LF reuse: original fixed xi corridor and cap schedule, pre-answer guard, retained crossing answer, actual whole completion, late mask/minimum hit and bounded true j. No prospective compensator or universal sector substitution.'}

version_boundaries = {
 'ctr': 'Review names prior175LF core SHAa623136a..., current179LF main directly read; reported opening-only publication difference not independently raw-diffed here.',
 'ghsc': 'Review names earlier586LF SHA0a35de9a..., current published586LF SHA43ce0e3c... directly read; no earlier raw-body diff claimed.',
 'real': 'Review names earlier SHA2c48eff4..., current362LF main directly read. Current1/8 elementary cutoff and later magnetic-scale pointer not covered merely by earlier1/9 review wording.',
 'osg': 'Complete review binds final423LF and records two prior scope repairs: bounded upper v for positive activity and finite-only physical-current sector.',
 'cpg': 'Complete review binds exact delivered main; its IR-C1-5 is separate conditional reviewer work, excluded by later adoption.',
 'relative': 'Complete review binds both exact delivered manuscripts. Its discrete finite-edge passage clarification is retained in later adopter records; scratch openings not rewritten.',
 'intake-17.md': 'Section7 is expressly an unreviewed later suggestion, not the accepted batch theorem.',
 'batch17-report.md': 'Later adopter accepts original exact main/review objects; no retired-author reception invented.',
 'source17.json': 'Same later adoption and excluded optional work; no current remote publication check inferred.'}

records = []
for i, loc in enumerate(locator['sources'], 1):
    path = Path(loc['absolute_path'])
    name = path.name
    actual = identity(path)
    diff = differences(actual, loc)
    assert not diff, (path, diff)
    group = name.split('-')[0]
    scope = scopes.get(name, scopes.get(group))
    assert scope is not None, name
    prior = reuse.get(name)
    assert prior is not None or name in full_reads, name
    if prior:
        assert actual == identity(prior['exact_prior_alias'])
        assert prior['same_person_prior_complete_LF'] == actual['LF']
    records.append({'record': i, 'name': name, 'path': str(path), 'identity': actual,
        'locator_fields': loc, 'locator_identity_differences': diff,
        'complete_scope_available_to_this_same_actor': True,
        'current_complete_body_read': name in full_reads,
        'current_complete_read_evidence': full_reads.get(name, []),
        'same_person_prior_complete_body_reused': prior is not None,
        'reuse_record_key': name if prior else None,
        'current_semantic_scope': scope,
        'version_and_adoption_boundary': version_boundaries.get(name, version_boundaries.get(group, 'Exact current copy identified; no other reader or review vote inherited.')),
        'current_new_primary_body_read': False, 'current_new_remote_GET': False,
        'authority_path_is_locator_only_not_dereferenced': True,
        'new_independent_source_or_PGR_votes': 0})
assert len(records) == 38
assert sum(x['current_complete_body_read'] for x in records) == 24

source17 = load(next(x['path'] for x in records if x['name'] == 'source17.json'))
publication_guards = []
by_sha = {x['identity']['sha256']: x for x in records}
for repo_path, expected in source17['frozen_publication_identities'].items():
    current = by_sha[expected['sha256']]
    diff = differences(current['identity'], expected)
    assert not diff
    publication_guards.append({'repo_path': repo_path, 'delivered_path': current['path'],
                               'compared_fields': list(expected), 'differences': diff})

write_new('source-reading-coverage.json', {
    'kind': 'Independent PGR candidate-before-handoff old-source preparation coverage',
    'actor': '/root/main_frontier_audit', 'created_utc': datetime.now(timezone.utc).isoformat(),
    'pure_locator_identity': identity(locator_path), 'source_count': 38,
    'current_complete_objects': 24, 'same_person_complete_reused_objects': 14,
    'source_records': records,
    'current_direct_primary_scope': 'No new primary body acquired or read. Named classical inputs remain precisely limited source contracts; direct analytic finite-law/current proofs in the listed complete bodies were read.',
    'forbidden_candidate_objects_read': False, 'PGR_candidate_verdict': None,
    'LTS_role': 'Sole author; finished and frozen before PGR locator opened; LTS proof not imported as a preparation source.',
    'prior_roles': 'ACW sole author and completed review response; MPC/WPV/GCV and other disclosed earlier complete nonauthor reviews retain their historical roles only.',
    'current_unreviewed_optional_contact': ['CPG review IR-C1-5','intake-17 section7'],
    'other_actor_reading_or_deep_check_inherited': False, 'original_problem': 'OPEN'})
write_new('reuse-and-identity-verification.json', {
    'kind': 'Selected exact same-person reuse and byte guards, not deep ancestor replay',
    'actor': '/root/main_frontier_audit', 'checked_utc': datetime.now(timezone.utc).isoformat(),
    'old_freeze_identity_guards': anchors, 'current_evidence_objects': evidence,
    'reuse_records': reuse, 'source17_publication_member_guards': publication_guards,
    'source_copy_identity_checks': len(records), 'reused_alias_byte_and_member_checks': len(reuse),
    'selected_evidence_member_checks': len(evidence), 'old_freeze_identity_checks': len(anchors),
    'identity_differences': 0, 'whole_old_payload_collection_rechecks': 0,
    'remote_GET': 0, 'received_helper_execute_import_source': 0, 'mathematical_programs': 0,
    'source_body_reading_inferred_from_hashes': False})
print(json.dumps({'sources': len(records), 'current_complete': 24, 'same_person_complete_reused':14,
    'current_complete_LF': sum(x['identity']['LF'] for x in records if x['current_complete_body_read']),
    'reused_complete_LF':sum(x['identity']['LF'] for x in records if x['same_person_prior_complete_body_reused']),
    'source17_publication_guards':len(publication_guards),'differences':0}, ensure_ascii=False))
