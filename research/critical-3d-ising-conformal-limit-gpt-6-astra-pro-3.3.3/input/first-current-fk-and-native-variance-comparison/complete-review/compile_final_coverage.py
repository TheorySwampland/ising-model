"""Own FNC review metadata. Serializes manual proof checks; does not prove them by code."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json
import re

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
assert not (BASE / 'formula-and-request-coverage.json').exists()
assert not (BASE / 'final-source-object-coverage.json').exists()


def raw(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink()
    data = path.read_bytes()
    data.decode('utf-8')
    return data


def ident(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': sha256(data).hexdigest(),
            'git_blob': sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def load(name):
    return json.loads(raw(BASE / name))


def write(name, obj):
    path = BASE / name
    assert not path.exists()
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


now = datetime.now(timezone.utc).isoformat()
main_data = raw(BASE / 'received/first-current-fk-completion-and-native-variance-comparison.md')
main_lines = main_data.decode().splitlines()
assert len(main_lines) == 336
manual = [
 ('FNC1', '原模型、两个 prior 与参数', '固定原Gaussian、V/lambda/delta及两个独立ordered priors；source只作a△b，physical repeats全留。p_D=t²,p1,p2与新coin用途分开；有限图lambda仅fixed positive comparison unit。', 'SP/IH/CFK/原problem', '任意有限图不借用homogeneous Gaussian常数。'),
 ('FNC2', '真实物理核、密度和观察', '原N/raw colors/augmentation/两physicalspins不变；实际d与LH clipped hit rate、IRM原masks在coarse parity field可测；初始sector B=K0固定，m未归一，WE=0无supported质量。', 'LH3–10, IRM12–17, RPF2, PPD', '任意integer-predictable或unexposed-current selector不在coarse定理内；无observer扩展。'),
 ('FNC3', 'single-current FK边缘', 'even-zero sech J加独立1-exp(-J) coin得t；cycle-space数与source-path双射给FK p1，source-event G只一次，原prior相消；隐藏marks为S/V，diagonal自动，n2和target只在此边缘积分1。', 'CFK F4及正文有限证明', '原两current joint保留；不以HV单EX替换history。'),
 ('FNC4', 'actual ordinary parity条件完成', 'SP在真ordinarycompletion给两residual vacua；first residual augmentation为phi_H；queried第一even magnitude和coins合成独立Ber(t)，second queriedparity不影响它。j在Hpar正atom抵消。', 'SP2–5, CFK F4, RPF2', '辅助图与物理核共享n1，未声称两者条件独立；零mass不除。'),
 ('FNC5', 'full integer record条件律', 'n1(e)>0全部forced，包含positive even；仅zero first-count边用独立Ber(1-exp(-J))，与fresh residual augmentation独立；原parity magnitude平均后才回到t。', 'SP factorization及独立coin构造', 'integer-sensitive completed weight仅用此核；t²是不同的双current union变量。'),
 ('FNC6', 'cluster sums与first-current cost单位', 'S/T包含isolated vertices；A1仅平均新coins，原A_N来自真实双current物理核。两base各自fair first signs给相同V与3ES²-2ET，但graphlaws不同。', 'CFK/CCS natural base与ordinary Edwards–Sokal', 'reference base不是selected physical experiment替代。'),
 ('FNC7', '同Z的exact weighted transport', 'Hpar-measurable Z使E[ZSminus]=E[ZV_H]；新coins给E[ZA1]=E[ZSwide]；加减得X=C+M-L。nonnegative weights加边只合并mass，M>=0。', 'FNC4及原current-coin joint', '没有把EZf换成EZ乘边缘mean；C没有符号。'),
 ('FNC8', '删根与C+M+Q', '完整K/internal two integers/zero boundary/marks重建Z；RPF root-flip与exterior double vacuum给E[Zr]=E[Z(Y-vK)]。所有queried edges碰K，H外K=G外K，GKS加vertices/edges/source得Q>=0。', 'RPF13–16及FNC7，实际已核root-flip证明', '只允许该complete-root可测权重；不作current-support FKG。'),
 ('FNC9', 'actual deficit与fixed gate', '0<=1-vK<=1,EP(1-vK)=delta；原PPD19 EPWE²/lambda²<=2/pD²与CS得sqrt2 B/pD sqrt(delta)。同gate Z<=BL直给BLdelta，取min。', 'SP8，GM原marks/外部square，PPD19', 'finite general graph保留exactmoments；fixedgate未必正mass或正response。'),
 ('FNC10', '两source-biased边缘的unselected校准', '两density均mean1；EPY=EB rho²，EPA1/V=Ephi rho²。cost为var差；M0=varphi+Eell，Q0=delta-Eell，和为varB+delta。', 'CFK F7–11，FNC3/4，RPF19，SP8', 'Z=1只此边缘校准；不主张真实IRM Z恒1，不删selected covariance。'),
 ('FNC11', '实际格点两FK law区别', 'alternate三边path使ordinary endpoints已接，edge条件p1；colored两原replicas沿path恒定使edgeeligible，独立coin仍p2。冗余edge toggle不改S/V，故各自原sourcebias仍同规则；finiteenergy给positive A。', 'CFK local two-spin construction及FK edge rule', '含actual infinite state的fixedpath条件；不是任意j-tilt结论，也不单凭此推variance sign。'),
 ('FNC12', 'C4 partition与two-point', 'vacuum parity empty/full给16 cosh⁴J(1+t⁴)；相邻一/三边paths、相对两条二边paths给两correlations；p1,p2按t重写正确。', '正文手工high-temperature expansion', 'C4自身free model、own V与priors。'),
 ('FNC13', 'C4 single/two-replica eligibility', '两constant configurations给a4；triple-sign indicator(1+pair sums)/4给a3；每triple含两nn与一opp；colored eligibility是independent replicas概率平方。', 'FNC12和binary-spin identity', '未遗漏2⁴partition因子。'),
 ('FNC14', '全部八个edge-event entries', '全环a4 p1⁴/ a4²p2⁴；spanningpath相应三次；adjacentpair a3p1²/ a3²p2²；path加closedfourth再乘1-p。代入全部八项吻合。', 'FNC13，independent eligible-edge coins', 'path已使第四边eligible，无额外cluster或conditional因子。'),
 ('FNC15', 'triple和four cluster events', 'fourconn=四个disjoint path+closed与fullcycle；tripleconn=short2path并两alternate3paths，交集全为fullcycle，故P2+2P3-2P4。逐项代入两列正确。', 'FNC14及手工inclusion-exclusion', '不是仅比较edge counts。'),
 ('FNC16', 'exact负因子', '通分后triple difference numerator -t⁴+2t⁵-2t⁷+t⁸=-t⁴(1-t)³(1+t)，four差为两倍；0<t<1给c>0。', 'FNC15手工代数', '无数值或symbolic program。'),
 ('FNC17', '所有重复marks与第四矩', '1/2distinct terms由相同pairconn消去；3distinct一个doubled有12orders，4distinct有24；DeltaT=-12c(W e3-4e4)-48ce4=-12cW e3。共同spin fourthmoment给DeltaS²=(2/3)DeltaT。', 'FNC16，faircluster signs fourthmoment', '没有四distinct近似；source repeats全保留。'),
 ('FNC18', 'finite unselected严格负成本', '两base firstmoment同为V_square，density variance差除V_square²得-8cW e3/V_square²；至少三positiveweights保证strict<0，targetprior总质量1保留。', 'FNC10, FNC17', '只否定universal finite unselected sign，不是positive-mass IRM平均反例。'),
 ('FNC19', '原Gaussian的有限square限制', '四positions的|z|²为0,1,2,1，故给定weights准确，每real R>=1全正；仍用有限图ownV与priors。', 'FNC1及实际四个physical coordinates', 'J取beta_c仍不把有限图变成无限critical模型。'),
]
assert len(manual) == 19
formulas = []
for tag, subject, proof, source, boundary in manual:
    found = [i for i, line in enumerate(main_lines) if ('\\tag{' + tag + '}') in line]
    assert len(found) == 1
    end = found[0]
    start = max(i for i in range(end + 1) if main_lines[i].strip() == '\\[')
    formulas.append({'formula': tag, 'display_LF': [start + 1, end + 2], 'tag_LF': end + 1,
                     'subject': subject, 'independent_manual_check': proof,
                     'source_contract': source, 'retained_boundary': boundary,
                     'conclusion': 'PASS within stated scope', 'mandatory_correction': False,
                     'mathematical_program': False})

parts = [
 (1,16,'Whole outcome / new-old roles / OPEN','Auxiliary same-experiment interface and unpaid signed cost are separated from actual J; finite calibration is expressly limited.'),
 (17,60,'Original experiment and exact information','Both ordered priors, true second residual source, proper cap/guard, actual j, original K_G and Gaussian observer checked; arbitrary integer masks excluded.'),
 (61,78,'Finite marginal normalization','Original integer parity weights, source path bijection, one G normalization, diagonal source and hidden-mark S/V checked.'),
 (79,93,'Parity conditional completion','Actual synchronous ordinary factorization, independent even magnitudes, no sharing-of-n1 independence shortcut, same j cancellation.'),
 (94,106,'Full integer kernel and HV boundary','Positive-even forced edges, zero counts with fresh 1-exp(-J) coins, different history geometry and no observer disclosure.'),
 (107,121,'Reference graph sums and moments','S/T include isolated vertices; colored base two-spin equivalence and shared physical moments do not identify graph laws.'),
 (122,135,'Weighted auxiliary remainder','Hpar conditioning and original Z/coin independence establish exact C+M-L; nonnegative masses establish M sign.'),
 (136,152,'Complete-K identity and Q sign','Pointwise root flip, exterior true double vacuum, complete integer/zero-boundary atom, actual induced graph relation checked.'),
 (153,169,'Budgets, gate and sufficient-only route','SP actual delta, GM/PPD actual pool moment, CS constants, fixed BL gate, finite arbitrary-graph limit and RPF direction.'),
 (170,190,'Unselected calibration','All five equalities retain own respective S/V biased marginals, original target mass one and actual two-current history.'),
 (191,204,'Actual local FK distinction','Alternate path, eligibility, conditional all-other-edge rule, positive event, source-bias invariance and no variance inference.'),
 (205,218,'Finite square model and partition','Own finite V and priors, vacuum/source parities, normalization and edge parameter algebra.'),
 (219,227,'Spin eligibility','Two constant configurations, triple indicator, independence of replicas and proper squares.'),
 (228,245,'Eight edge entries','All event rows including the fourth closed edge checked through eligible independent coins.'),
 (246,258,'Connectivity inclusion-exclusion','Four disjoint tree events plus cycle; all pairwise intersections of triple-path union exactly full cycle.'),
 (259,272,'Factored signs','Both differences and exact polynomial factorization checked manually.'),
 (273,288,'Repeated ordered marks and moment bridge','One/two distinct cancellation, 12/24 coefficients, e4 cancellation and common fourth moment checked.'),
 (289,307,'Finite sign / exact profile boundary','Strictness iff at least three positive weights in stated range; original restricted Gaussian and actual infinite counterexample expressly separated.'),
 (308,315,'Critical fixed-object construction','CFK complete root records, SP finite trace, ordinary FK finite clusters, fixed-pair bounded density and fixed-deletion positive atom; not bare cylinder connection passage.'),
 (316,323,'Critical disintegration / full priors','RPF fixed-hole physical proof, actual critical thresholds, deterministic source-tail bounds, fixed-scale source/history/prior restoration and local source-bias condition.'),
 (324,327,'All-real scale and observer','Every real R inequality; stipulated fixed B,pD collapse family only; no new existence or positive liminf; original Gaussian observer remains.'),
 (328,336,'Deduplication, credit and nonconclusions','Exact old source allocation, sole selected new author, RPF pending formation history, no helper/math programs, no paid J/native surplus/original limit.'),
]
covered = []
unnumbered = []
for index, (lo, hi, title, note) in enumerate(parts, 1):
    covered.extend(range(lo, hi + 1))
    unnumbered.append({'id': f'U{index:02d}', 'whole_body_LF': [lo, hi], 'subject': title,
                       'manual_check_including_unnumbered_proofs': note,
                       'entire_range_read': True, 'conclusion': 'PASS within stated scope',
                       'mandatory_correction': False})
assert covered == list(range(1,337))
requests = [
 (1,'Fixed experiment and parameters',['FNC1','FNC2'],['U02'],'All original law, prior, source, normalization, repeated-label, physical-kernel and noise-unit constraints preserved.'),
 (2,'Real selection information',['FNC2'],['U02','U04','U05'],'Actual IRM masks are parity measurable via integer magnitude cancellation; true live second source retained; broader selectors expressly excluded.'),
 (3,'Single-current marginal and two-current completion',['FNC3','FNC4'],['U03','U04'],'Source normalization/cycle count and actual two-current conditional factorization fully checked, not a marginal-to-joint substitution.'),
 (4,'Full integer conditioning and observation',['FNC4','FNC5'],['U04','U05','U21'],'Full versus parity laws and same-selection cancellation are distinct; auxiliary graph/latent colors never disclosed to observer.'),
 (5,'Weighted transport identity',['FNC6','FNC7','FNC8'],['U06','U07','U08'],'Same Z and shared n1 retained; complete-K RPF conditions hold; graph relation pays Q sign.'),
 (6,'Budgets and unselected calibration',['FNC9','FNC10'],['U09','U10'],'Exact SP/PPD constants and BL gate checked; both source-biased marginals remain distinct and calibration not transplanted to selection.'),
 (7,'Actual lattice graph-law distinction',['FNC11'],['U11','U20'],'Both base and source-biased rows follow from finite alternate path and independent eligible edge coin; no general j tilt or variance sign inferred.'),
 (8,'Complete finite-square algebra',[f'FNC{i}' for i in range(12,19)],['U12','U13','U14','U15','U16','U17','U18'],'Full analytic partition, eligibility, edge table, inclusion-exclusion, factorization, repeated-mark expansion and variance sign checked without any mathematical program.'),
 (9,'Profile, critical passage and all limits',['FNC19'],['U18','U19','U20','U21'],'Exact restricted original profile with own finite priors; complete roots, fixed deletion, full source/prior restoration and all-real limit order fully checked.'),
 (10,'Whole scope, credit and verdict',[],['U01','U22'],'Entire main/package/roles processed; HV old719 boundary and RPF formation-pending plus later actual review/acceptance preserved; sole new FNC vote; original OPEN.'),
]
request_rows = [{'group': n,'title': title,'formulas': tags,'whole_body_groups': groups,
                 'independent_check': note,'conclusion': 'PASS within stated scope','mandatory_correction': False}
                for n,title,tags,groups,note in requests]
formula_result = {
 'kind': 'FNC-v1 full nonauthor formula, unnumbered proof and complete-request coverage',
 'reviewer': '/root/source_response_route','compiled_utc': now,'candidate_main_identity': ident(main_data),
 'actual_full_main_read_ranges': [[1,168],[169,336]],'same_full_ranges_reread_before_final_conclusion': True,
 'formula_count': 19,'formulas': formulas,'continuous_whole_body_and_unnumbered_groups': unnumbered,
 'continuous_group_count': 22,'whole_body_LF_covered': 336,'request_group_count': 10,'request_groups': request_rows,
 'verdict': 'PASS within stated scope','mandatory_corrections': [],'blockers': [],'unresolved_math_objections': [],
 'candidate_repaired_or_modified': False,'new_FNC_proof_author_contribution': False,'new_FNC_complete_nonauthor_votes': 1,
 'new_ancestor_review_votes': 0,'mathematical_programs': 0,'received_helper_execution': False,
 'program_role': 'Only serializes already manually derived review judgments and verifies text/LF metadata; no mathematical computation.',
 'original_problem': 'OPEN',
}
write('formula-and-request-coverage.json', formula_result)

initial = load('received-objects.json')
stage = load('source-object-coverage.json')
identity_stage = load('independent-source-identity-check.json')
late = load('late-rpf-review-intake.json')
accept = load('late-rpf-author-acceptance-intake.json')
records = stage['author_records'] + stage['evidence_records']
assert len(records) == 48
all_copies = initial['copies'] + identity_stage['new_copies'] + late['copies'] + accept['copies']
assert len(all_copies) == 116
full_late = {
 'complete-independent-review.md': [[1,200]],
 'source-reading-and-scope.md': [[1,93]],
 'contact-and-execution.md': [[1,49]],
 'final-readback.md': [[1,40]],
 'formula-and-request-coverage.json': [[1,447],[448,894]],
 'source-object-coverage.json': [[1,466],[467,932],[933,1398],[1399,1863]],
 'opening-contact.json': [[1,17]],
 'execution-events.json': [[1,53]],
 'prefreeze-validation.json': [[1,257]],
 'review-freeze.json': [[1,636]],
}
for old in late['copies']:
    path = old['retained_path']
    subpath = str(Path(path).relative_to('late-rpf-review'))
    row = {key: old[key] for key in ('original_path','retained_path') + KEYS}
    row['new_ancestor_votes'] = 0
    row['received_helper_execution_or_import'] = False
    row['reading_actor'] = '/root/source_response_route'
    if subpath in full_late:
        row.update(category='current_complete_raw_body',actual_display_ranges=full_late[subpath],
                   scope='Whole late RPF review object actually read as a source; its reviewer role/reading/checks do not transfer to the FNC reviewer.')
    elif subpath == 'candidate-reception.json':
        row.update(category='current_selected_structural_fields',actual_display_ranges=[],
                   scope='All fields except candidate_files,candidate_sources,own_old_source_support,own_prior_evidence,six_old_freeze_checks read by exact jq projection. The complete related source/role coverage was independently read in source-object-coverage.json. Not entire1862-LF raw reading.')
    elif Path(subpath).suffix == '.py':
        row.update(category='received_helper_bytes_only',actual_display_ranges=[],
                   scope='Exact received helper bytes and identity retained; no semantic program audit, execution, import, source or mathematical adoption.')
    elif subpath.startswith('own-before-candidate-preparation/'):
        row.update(category='other_reviewer_preparation_evidence_bytes_only',actual_display_ranges=[],
                   scope='RPF reviewer prior evidence retained and byte-checked only. Current report/scope/coverage describe it; that does not give this FNC reviewer its raw reading or its72/197 child checks.')
    else:
        assert old['same_bytes_as_own_frozen_prep_canonical'] is not None or old['same_bytes_as_existing_fnc_review_copies']
        row.update(category='own_prior_exact_source_reuse',actual_display_ranges=[],
                   scope='Same exact source previously personally read in the declared own FNC preparation/current-source ranges. Receiving this alias adds no raw reread or vote.',
                   own_prior_scope_anchor=old['same_bytes_as_own_frozen_prep_canonical'],
                   own_prior_reading_category=old['own_frozen_prep_reading_category'],
                   same_existing_current_aliases=old['same_bytes_as_existing_fnc_review_copies'])
        if old['own_frozen_prep_reading_category'] == 'identity_or_metadata_only_no_current_complete_body_claim':
            row.update(category='own_prior_identity_metadata_reuse',
                       scope='Exact old metadata identity reused from own frozen preparation; no new whole raw-body reading, ancestor mathematical adoption or review vote. The earlier identity-only reading category remains controlling.')
    records.append(row)
for old in accept['copies']:
    row = {key: old[key] for key in ('original_path','retained_path') + KEYS}
    name = Path(old['retained_path']).name
    row.update(new_ancestor_votes=0, received_helper_execution_or_import=False,
               reading_actor='/root/source_response_route',scope=accept['actual_current_semantic_scope'][name])
    if name in ('selected-author-acceptance.md','acceptance-freeze.json','opening-contact.json'):
        row.update(category='current_complete_raw_body',actual_display_ranges=[[1,old['LF']]])
    elif name.endswith('.py'):
        row.update(category='received_helper_bytes_only',actual_display_ranges=[])
    else:
        row.update(category='current_selected_structural_fields',actual_display_ranges=[])
    records.append(row)
assert len(records) == 116
assert len({r['retained_path'] for r in records}) == 116
copy_map = {r['retained_path']: r for r in all_copies}
for row in records:
    expected = copy_map[row['retained_path']]
    actual = ident(raw(BASE / row['retained_path']))
    assert all(actual[key] == row[key] == expected[key] for key in KEYS), row['retained_path']

source_result = {
 'kind': 'Final FNC-v1 complete current-object scope with immutable earlier-stage contact history',
 'reviewer': '/root/source_response_route','compiled_utc': now,
 'author_bound_count': 32,'author_objects_including_freeze': 33,
 'total_retained_copy_objects': 116,'records': records,
 'record_source_history': 'First48 records retain their exact earlier scope; this final header supplies later RPF receipt/acceptance facts without editing the05:06:28 stage file.',
 'author_main_current_full': True,'author_roles_request_readback_current_full': True,
 'author_source_manifest_all466LF_and_execution_all926LF_read': True,
 'author_old_hv_prep15_source_contact61_freeze51_all_read': True,
 'candidate_has_one_new_complete_nonauthor_vote': True,
 'RPF_formation_and_own_prep_pending_history_preserved': True,
 'RPF_review_final_current': {'received': True,'reviewer':'/root/main_frontier_audit','review_freeze_sha256':late['late_source_manifest_identity']['sha256'],'its_own_complete_votes':1,'our_new_RPF_votes':0,'reported_verdict':'PASS within stated scope','scope':'Whole200/93/49/40/894/1863 plus17/53/257/636 actually read; reception selected nonrepeat fields only.'},
 'RPF_author_acceptance_current': {'received':True,'acceptance_freeze_sha256':accept['acceptance_freeze_identity']['sha256'],'new_votes':0,'own_checked_bound':13,'new_copies':5,'existing_exact_objects':9,'scope':accept['actual_current_semantic_scope']},
 'earlier_RPF_pending_stage_files_preserved': ['received-objects.json','independent-source-identity-check.json','source-object-coverage.json'],
 'PPD_author_acceptance_current': {'main_full_LF':11,'freeze_full_LF':34,'integrity_full1335LF_claim':False,'scope':'All non-verified_freezes fields including4 semantic-reading objects plus2 complete verification headers excluding checked_objects; no current122-child check claim.'},
 'source_original_checks_current': 23,'four_author_ancestor_manifest_bindings_current':45,
 'own_preparation_bindings_rechecked_current':161,
 'late_RPF_review_bindings_rechecked_current':62,'late_acceptance_bindings_rechecked_current':13,
 'RPF_reviewer_72_and197_or_author_acceptance_deep_checks_inherited':False,
 'role_boundary': {'FNC_sole_new_author':'/root/selected_spin_route','root':'coordination and post-derivation scope checks; no new FNC proof or independent vote','this_reviewer':'whole FNC nonauthor; no proof repair or candidate edits','SSG_old_role':'selected sole author, root coordination; unchanged','old_own_roles':'MSB author; SSG/CMS/FFB/TPG/MCE/PPD/MGC complete reviewer; QAC/MPC/FCC source reader; LPO first full read in FNC prep'},
 'RG': {'indirect_old_summary_formula_contact':True,'direct_body_read_hash_copy_or_adoption':False},
 'BCR': {'name_pending_label_contact_in_late_acceptance':True,'body_formula_hash_copy_adoption':False},
 'HV_733_and430_prior_own_full_read':True,'HV_old719_acquired_or_diffed':False,
 'new_primary_or_repository_GET':0,'received_helper_execution_import_source':0,'mathematical_programs':0,
 'own_uv_metadata_invocations_through_compile':6,'own_metadata_nonzero_exit_so_far':1,
 'own_current_display_clipping_episodes_so_far':2,'unrecovered_adopted_semantic_fields':[],
 'metadata_counts_not_mathematical_proof':True,'old_objects_modified':False,'remote_writes':0,
 'verdict':'PASS within stated scope','mandatory_corrections':[],'blockers':[],'original_problem':'OPEN',
}
write('final-source-object-coverage.json', source_result)
print(json.dumps({'compiled_utc':now,'formulas':19,'whole_body_groups':22,'requests':10,'body_LF':336,'retained_copy_records':116,'identity_differences':0,'mathematical_programs':0}))
