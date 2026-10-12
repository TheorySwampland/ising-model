"""Own old-source reading-scope metadata, no mathematical computation."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/boundary-mass-review-preparation')
OWN = BASE.parent
BCR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-native-conditional-source-response')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
assert not (BASE / 'source-scope.json').exists()


def raw(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink()
    assert 'next-boundary-pair-mass-budget' not in path.parts
    data = path.read_bytes()
    data.decode('utf-8')
    return data


def ident(data):
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=sha256(data).hexdigest(),
                git_blob=sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


def load(path):
    return json.loads(raw(path))


def check(path, expected):
    actual = ident(raw(path))
    assert all(actual[k] == expected[k] for k in KEYS if k in expected), str(path)
    return actual


intake = load(BASE / 'old-source-intake.json')
author = load(BCR / 'bcr-freeze.json')
assert len(author['bound_objects']) == 46
for row in author['bound_objects']:
    check(BCR / row['path'], row)
for row in intake['source_relationships']:
    check(row['author_copied_path'], row['identity'])
    check(row['original_path'], row['identity'])
    assert raw(row['author_copied_path']) == raw(row['original_path'])
for row in intake['retained_copies']:
    check(BASE / row['retained_path'], row)
    assert raw(BASE / row['retained_path']) == raw(row['original_path'])

manifest_specs = [
    ('fnc-review/review-freeze.json', '2cb148225e87af2f29c88fa95740a302700146f4fd304fb7bad3f604202199b5'),
    ('fnc-review-preparation/preparation-freeze.json', '027ef3a589aea66cdaf935afc9157ce462aa746297561521c4a3f219595294b4'),
    ('ppd-review-preparation/preparation-freeze.json', '68f1609cf1d1964e1a7b4e7977ba817bd6481db60bf7e4aa22c6bfd03a363bd0'),
    ('mgc-review/review-freeze.json', '0c5ef6082ffdff85af156af0e88e37fe3143c75ffd9671d87775a2be5e20c361'),
]
own_manifests = []
own_rows = {}
for relative, expected_sha in manifest_specs:
    path = OWN / relative
    data = raw(path)
    assert sha256(data).hexdigest() == expected_sha
    obj = json.loads(data)
    rows = obj['bound_files']
    own_manifests.append(dict(path=str(path), identity=ident(data), original_bound_count=len(rows),
                              check_scope='freeze identity plus selected members actually listed below'))
    for row in rows:
        member = Path(row['path'])
        if not member.is_absolute():
            member = path.parent / member
        own_rows[str(member)] = (path, row)

selected_checks = {}


def own_bound(path):
    path = Path(path)
    manifest, expected = own_rows[str(path)]
    actual = check(path, expected)
    selected_checks[str(path)] = dict(path=str(path), manifest=str(manifest), **actual)
    return actual


for anchor in intake['personal_scope_sources']:
    own_bound(anchor['path'])
for row in intake['retained_copies']:
    path = Path(row['original_path'])
    if path.parent in (OWN / 'fnc-review', OWN / 'mgc-review') and path.name != 'review-freeze.json':
        own_bound(path)

source_links = {str(Path(row['author_copied_path']).relative_to(BCR)): row
                for row in intake['source_relationships']}
retained_by_sha = {}
for row in intake['retained_copies']:
    retained_by_sha.setdefault(row['sha256'], []).append(row['retained_path'])

current_ranges = {
    'sources/root-agents.md': [[1,30]],
    'sources/own-problem.md': [[1,18]],
    'sources/gm-main.md': [[1,95]],
    'sources/ppd-main.md': [[80,180]],
    'sources/mpc-main.md': [[290,367]],
    'sources/fcc-main.md': [[76,117]],
    'sources/fnc-main.md': [[150,204]],
    'sources/fcc-author-acceptance.md': [[1,13]],
    'sources/fcc-acceptance-freeze.json': [[1,32]],
}
use = {
    'root-agents':'Root exploration-only, no AGENTS2; uv and local unit constraints.',
    'own-problem':'Original full critical NN free Z3 pure-power/all-real-mesh/Schwartz/OS/non-Gaussian/Mobius target; OPEN.',
    'cfk':'Original double-current physical colored kernel; complete-root and fixed-hole localization; no new whole-primary claim.',
    'ssg':'Original density, physical source and certified block; selected sole new author, root coordinator; own historical reviewer.',
    'cms':'Old raw component square and root-color coefficient; selected/root old joint authorship; own historical reviewer.',
    'sp':'True queried parity padding, ordinary NS completion, live second source, fixed complete-root deletion and deficit.',
    'gm':'GM5 original Gaussian convolution and GM6 fixed physical two-hit identity with exterior square and repeated marks; no IIC substitution.',
    'mpc':'Original raw X fourth moment and all-real lambda^2/V ratio/rate; own complete source reader, no added MPC vote.',
    'ppd':'True original pool second mass moment, actual physical Y moment and original Gaussian noise units; own historical reviewer.',
    'fcc':'Original physical Y second moment and four-component non-reverse boundary; own full old source reader, no added FCC vote.',
    'lh':'Real answered source-hit loss, retained both residual-source factors and actual future; no auxiliary-law substitution.',
    'irm':'Exactly stipulated masks/cap/guard and fixed B; no arbitrary integer selector or fixed positive response manufacture.',
    'rpf':'Original full-K factorization and root flip/fusion lower route; pending at BCR formation, later full review/acceptance personally read in FNC stage.',
    'fnc':'Same original j joint-law C+M+Q and separate unselected colored-FK variance calibration; pending at BCR formation, own one full review later frozen.',
}
records = []
for row in author['bound_objects']:
    relative = row['path']
    record = dict(object_key='bcr/' + relative, original_path=str(BCR / relative),
                  retained_paths=retained_by_sha.get(row['sha256'], []),
                  **{key: row[key] for key in KEYS}, source_packet_supplier='/root/selected_spin_route',
                  current_new_review_votes=0, received_helper_execution_import_source=False)
    if relative.startswith('sources/'):
        link = source_links[relative]
        stem = Path(relative).stem
        prefix = stem.split('-')[0]
        record['role_and_use'] = use.get(prefix, 'Immutable old locator/role evidence only.')
        record['current_display_ranges'] = current_ranges.get(relative, [])
        record['current_displayed_alias'] = (
            str(OWN / 'fnc-review/received/sources/root-agents.md')
            if relative == 'sources/root-agents.md' else str(BCR / relative))
        record['prior_scope_reference'] = dict(
            intake='old-source-intake.json#source_relationships',
            original_source_path=link['original_path'],
            same_reader_exact_prior_matches=link['same_reader_exact_prior_matches'])
        if relative in ('sources/fcc-author-acceptance.md', 'sources/fcc-acceptance-freeze.json'):
            record['reading_category'] = 'current_first_personal_complete_old_source'
            record['prior_scope_reference']['prior_matching_scope_absent'] = True
            record['role_and_use'] += ' First actual personal acceptance contact in this prep; acceptance adds zero votes; its 1455-LF underlying integrity not read.'
        elif relative in ('sources/root-agents.md', 'sources/own-problem.md'):
            record['reading_category'] = 'prior_own_complete_with_current_complete_reread'
        elif record['current_display_ranges']:
            record['reading_category'] = 'prior_own_complete_with_current_targeted_reread'
        else:
            record['reading_category'] = 'prior_own_exact_scope_reused_no_new_full_display'
        if stem.endswith('freeze') or 'manifest' in stem:
            record['role_and_use'] += ' Locator/identity record; its nested member checks or semantic reading are not inherited.'
    else:
        record['role_and_use'] = 'Current BCR old-source intake, not a BCR independent review or next-candidate contribution.'
        if relative == 'bcr_metadata.py':
            record['reading_category'] = 'byte_identity_only_received_helper_not_retained'
            record['current_display_ranges'] = []
        elif relative == 'old-object-integrity.json':
            record['reading_category'] = 'current_structured_headers_only'
            record['current_display_ranges'] = []
            record['structured_fields_read'] = 'All fields outside checks; all six check objects except records arrays. Not full2050LF.'
        else:
            record['reading_category'] = 'current_complete_old_source_body_or_metadata'
            record['current_display_ranges'] = [[1,row['LF']]]
            if relative == 'boundary-cluster-pairs-in-the-actual-root-response.md':
                record['current_display_ranges'] = [[1,183],[184,365]]
            if relative == 'source-manifest.json':
                record['current_display_ranges'] = [[1,361],[362,722],[362,430]]
                record['recovery_note'] = 'Second half outer456-token clipping recovered by full362-430 reread; all37 records/headers complete.'
    records.append(record)

freeze_identity = intake['BCR_freeze']
records.append(dict(object_key='bcr/bcr-freeze.json', original_path=str(BCR / 'bcr-freeze.json'),
                    retained_paths=['received-bcr/bcr-freeze.json'],
                    **{key:freeze_identity[key] for key in KEYS},
                    reading_category='current_complete_old_source_metadata',
                    current_display_ranges=[[1,474]],
                    role_and_use='Author46 bindings plus freeze identity independently checked; BCR verdict still pending.',
                    current_new_review_votes=0))

known_sha = {row['sha256'] for row in records}
for row in intake['retained_copies']:
    if row['sha256'] in known_sha:
        continue
    name = row['retained_path']
    is_current = name == 'prior-own/mgc-source-scope.md'
    record = dict(object_key=name, original_path=row['original_path'], retained_paths=[name],
                  **{key:row[key] for key in KEYS},
                  reading_category=('prior_own_complete_with_current_complete_reread' if is_current
                                    else 'own_frozen_prior_exact_reading_scope_reused'),
                  current_display_ranges=[[1,row['LF']]] if is_current else [],
                  role_and_use='Personal old review/scope evidence; frozen stages preserved, no new ancestor vote.',
                  current_new_review_votes=0)
    if 'freeze' in name:
        record['reading_category'] = 'own_prior_freeze_identity_reused'
        record['role_and_use'] += ' Current identity only; no new whole raw manifest display claim.'
    records.append(record)
    known_sha.add(row['sha256'])

extras = [
    ('fnc-review/received/sources/ccs-main.md', 'CCS full289 in own FNC prep; joint colored-current source contract.'),
    ('fnc-review/received/sources/ccs-review.md', 'CCS full195 in own SSG and later personal old-source scope; no new whole display.'),
    ('fnc-review/late-rpf-review/complete-independent-review.md', 'RPF200 full in own FNC review, late source, one main_frontier RPF vote not mine.'),
    ('fnc-review/late-rpf-author-acceptance/selected-author-acceptance.md', 'RPF15 full in own FNC review; author acceptance zero votes and no pending backfill.'),
    ('mgc-review/received/uniform-pool-response-mass-gate-and-density-cost.md', 'Own complete MGC278 review, two full passes recorded; optional old density/gate boundary, not a BCR-author dependency.'),
    ('fnc-review-preparation/received-mgc-acceptance/author-acceptance.md', 'MGC11 root author acceptance personally full in FNC prep; source disposition only.'),
]
for relative, scope in extras:
    path = OWN / relative
    actual = own_bound(path)
    assert actual['sha256'] not in known_sha
    records.append(dict(object_key='extra-own-reuse/' + Path(relative).name,
                        original_path=str(path), retained_paths=[], **actual,
                        reading_category='prior_own_complete_reused_no_current_reread',
                        current_display_ranges=[], role_and_use=scope,
                        exact_own_member_binding=selected_checks[str(path)],
                        current_new_review_votes=0))
    known_sha.add(actual['sha256'])

assert len(records) == len(known_sha) == 60
assert len(intake['retained_copies']) == 18
result = dict(
    kind='Independent boundary-mass old-source preparation scope before any next-candidate content',
    reader='/root/source_response_route', compiled_utc=datetime.now(timezone.utc).isoformat(),
    next_candidate_topic_known=True, next_candidate_body_formula_roles_request_contact=False,
    BCR_as_old_source='Entire365LF/28formulas/unnumbered arguments personally read; no BCR review vote.',
    BCR_review_status_current='Pending formal independent report at current compilation.',
    BCR_formation_RPF_FNC_pending_history_preserved=True,
    own_FNC_review='One complete scoped PASS already frozen; root intake in progress, author acceptance not formally received.',
    RPF_later_disposition='Full review and author acceptance personally read during FNC review; publication message only, no new GET.',
    FCC_acceptance_first_personal_contact_current=True,
    MGC_role='Root sole new author; own completed prior reviewer. BCR author explicitly did not read MGC/MCE.',
    old_RG_contact='Indirect summary/formula contact from authorized old HV intake; no original RG bodies opened/hashed/copied/adopted.',
    BCR_before_this_prep='Name and pending label only via late RPF acceptance; first formal full old-source delivery now.',
    old_SWQ_SCPP_RP='SWQ/SCPP full read later in PPD review after earlier unread prep; RP original two bodies remain unread; no new adoption.',
    source_objects_distinct=60, retained_copies=18, records=records,
    own_scope_registry_identities=intake['personal_scope_sources'],
    own_four_freeze_identities=own_manifests,
    own_selected_member_checks=list(selected_checks.values()),
    own_selected_member_check_count=len(selected_checks),
    author_bound_rechecked=46, original_source_pairs_rechecked=37,
    author_six_ancestor_freeze_identity_checks=intake['six_author_ancestor_freeze_identities'],
    author_162_member_checks_inherited=False,
    new_BCR_or_next_candidate_votes=0, new_proof_contributions=0,
    mathematical_programs=0, received_helpers_executed_imported_sourced=0,
    new_repository_or_primary_GET=0, remote_writes=0, old_frozen_objects_modified=False,
    current_own_uv_invocations=2, current_own_command_nonzero=1,
    current_own_display_clipping_episodes=3,
    last_clipping_recovery='Broad old PPD FCC prefix query returned many unrelated old aliases and clipped; intended exact FCC main/review records reread by two SHA selections. No claim of whole1251LF returned.',
    all_adopted_semantic_fields_recovered=True, original_problem='OPEN', differences=[])
(BASE / 'source-scope.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(dict(compiled_utc=result['compiled_utc'], distinct=60, retained=18,
                      own_manifest_identities=len(own_manifests),
                      selected_own_members=len(selected_checks),
                      BCR46=46, BCR_sources=37,
                      scope_identity=ident(raw(BASE/'source-scope.json')),
                      differences=[], BCR_verdict=None), ensure_ascii=False))
