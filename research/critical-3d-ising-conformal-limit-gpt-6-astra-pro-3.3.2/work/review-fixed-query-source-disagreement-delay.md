# Independent complete review of FQD: fixed-query disagreement vanishing

Ising 3.3.2, 2026-10-09 UTC. Reviewer: /root/batch84_current_frontier. FQD authors: /root/batch84_peer_audit and /root.

**Verdict: PASS for the exact final actual v3 identified below, on its explicitly stated original H/IP-H and deficit-collapse assumptions.** This is a review after one required wording clarification and a separately authored diagonal enhancement. It is not an initial no-correction PASS for v1. The review covers the complete final manuscript, all FQD1--46 formulas, all proofs and the stated source and limit boundaries.

The late-source qualification in Section 7 is part of this verdict. It records P331's contemporaneous same-result manuscript and the checked finite-box correction to Panis's printed (5.23). This PASS is not a repository-priority claim or a literal-error-free, recursively complete audit of the primary paper.

The result proves vanishing finite first-disagreement mass before every fixed number of original NS queries. Its additional diagonal consequence gives a deterministic diverging query index on one prescribed collapse sequence. It supplies no quantitative dependence of that index on R and no macroscopic time or space scale. The complete non-Gaussian conformal scaling-limit problem remains unresolved.

## 1. Exact subjects and actual complete reading

| Subject | Actual Git blob | UTF-8 bytes | LF | SHA-256 |
| --- | --- | ---: | ---: | --- |
| FQD v1, fully read before revision | 408ccd25da8c6dc1a2f285267101ff2fc9efe0a7 | 25345 | 539 | 0603ee718cbd6782bfb4d65a09636fb86e45468af97d68099ef60ca37f4d1f3b |
| FQD final v3, this PASS subject | cea1c4ae24c8aad222ea57a062780bafbf0a87cb | 27669 | 580 | db19bed96c12c5df614fd415cea6b3ea0a399b1c0e3b5e7653f87411c8485eff |

Both actual strings have zero CR and a terminal LF. The reviewer fetched the complete v1 Git blob at 05:06:38 UTC and read every line 1--539, finishing that complete reading at 05:07:08 UTC. After receiving the final identity, the reviewer independently fetched the complete final Git blob at 05:09:40--05:09:41 UTC and freshly read every line 1--580, finishing that complete reading at 05:09:49 UTC. The final read was not replaced by a diff-only inspection.

The hash, byte, LF, CR and terminal-LF guards were recomputed from the actual returned complete UTF-8 text. Final v3 has 46 consecutively ordered numbered tags FQD1--46 and 55 complete display blocks. The earlier v1 has 43 consecutively ordered numbered tags and 51 complete display blocks. All 51 original display blocks are byte-identical in v3.

The author reported an intervening in-memory v2 that was never created as a Git blob. It is not treated here as an actual fetched object, an externally saved version or a review subject. This review binds only the actual complete v1 and final v3 above.

## 2. Reviewer independence and inherited-source scope

The reviewer did not contribute a derivation to FQD before its author draft was frozen. Before this review assignment, the reviewer had identified the general obstacle of later multisource local insertions while working on a different project, but supplied no proof step for FQD's signed-character, pair-mixing or finite-prefix argument. The endpoint-scope correction below is an ordinary review clarification of an already written proof.

The reviewer is a coauthor of the separate CED scalar-core-envelope and likelihood-drawdown manuscript. That role is disclosed and supplies no independent vote on CED. FQD's proof does not use CED as a premise. The abstract retained-class implication FQD45--46 may later be applied only to a class whose required lower bound has separately been established; such an application does not turn this FQD review into a new review of that lower bound.

All source units are treated on equal terms. The original FQD author-source snapshot is fixed main 6f6cab3242b246bdbd5736f7a11e0d06b87800ae, tree f436d80eb6d2f680a797d01ca25deabfc0ff6928. The separately identified late sources in Section 7 come from a later fixed commit; they are not backdated into this original intake. Acceptance here is by the stated assumptions and reconstructed arguments, not by a unit name, a source's own status label or its author's confidence. The source M4 review is evidence about that source's recorded review history; it is not a review of FQD.

## 3. Required clarification and exact revision map

The first complete v1 reading found one required wording clarification, with no changed formula or changed numerical constant.

At old LF165 the sentence began:

> Let z=E^\varnothing chi_J. Finite-graph current expansion, followed by the fixed-source free-volume limit, gives

At the same LF165 in v3 it begins:

> For the sign-flipped endpoint kappa, let z=E^\varnothing chi_J. Finite-graph current expansion, followed by the fixed-source free-volume limit, gives

The reason is precise. LF149 also permits intermediate couplings in the full interval [-beta,beta] for the derivative argument. The parity-character identity FQD14 and its character bound FQD15 apply to the sign-flipped endpoint, with kappa=-beta on J and beta elsewhere. They are not character identities for an arbitrary intermediate coupling vector. The written proof already used them only at the endpoint; the revision makes that scope explicit. FQD18 remains valid along the general finite signed coupling path.

The second change is the authors' independent enhancement: exactly 41 LF were inserted at old LF523, before the old Section 9. The insertion is final LF523--563, titled Section 8.1, and contains FQD44--46 plus one additional unnumbered display. The old Section 9 now starts at LF564.

The reviewer removed that exact 41-LF insertion from the actual final string and compared the resulting complete text to actual v1. The sole remaining unequal line was the LF165 replacement above. Reversing that replacement recovers the entire actual v1 string exactly. The total change is +2324 UTF-8 bytes and +41 LF. All other text, including all original 51 complete display blocks, is unchanged.

The final PASS therefore records one required endpoint-scope clarification and one separate author enhancement. No additional change to the mathematical formulas or their derivations was required by this review. The late source qualification in Section 7 must accompany adoption, separately from the one LF165 manuscript clarification. The reviewer did not supply the diagonal construction as an author contribution.

## 4. Mathematical reconstruction

### 4.1. The laws, initial weights and local observation: FQD1--11

The manuscript retains the original generating pair law pi(ab), the independently sampled target pair law pi(xy), and the two current colors with sources (ab,empty) under P. Its comparison has sources (ab triangle xy,empty), uses the same nominal original NS charges and is stopped by the same original CR observation. The proper comparison starts with the finite mark measure Gamma, not with P_U, and no factor c is silently inserted or removed.

At fixed marks, FD's alive common-prefix mass starts from one conditional unit; after integration its initial factor is Gamma(U)1_A. This is exactly equivalent to L_0=1_A xi against the original P, because dGamma=xi dP_U. Thus the measure bounded in FQD38 is the actual FD first-disagreement measure, rather than an occupation sum of R-weighted local TV.

The inherited H consequences are used on their exact stated scope. ID gives a_R<=C_H delta_R, Theta_R>=1, the initial Gamma macrosector bound and the two-sided original-lattice correlation comparison on compact separated marks. In particular a_R>=R^{-3}, so deficit collapse forces R to diverge. No lower comparison on a later edge-deleted graph is used.

The finite query localization is correct. Initially every nominal charge is at a or b; the vacuum color has none. A revealed odd edge can create or move a charge only at its endpoints, and a zero answer cannot create a distant charge. After k completed queries every nominal charge is within graph distance k of a or b. The next queried edge has both endpoints within distance k+1 of those roots. This holds for both colors, including under the changed physical current law driven by the same nominal original charges.

Consequently the two radius-(m+1) edge blocks cover every query needed through the first m answers and the next prospective edge used in a stopping guard. Both zeros and both colors are retained. At fixed U the stopped parity record, including deterministic flags and absorbing padding, is a function of those two colored parity vectors. The identical independent second color can be appended without changing the first-color TV bound, and taking the adaptive record is a common data-processing map. IH's optional ancillary integer magnitudes have a common source-independent conditional kernel and do not supply a different comparison.

On the macrosector the two edge blocks are disjoint and each contains
3(2h)(2h+1)^2 edges. Outside that sector the proof uses the crude mass bound, so repeated physical labels and overlapping blocks are not silently discarded from the original experiment.

### 4.2. Exact finite-edge normalization and M4: FQD12--18

For the sign-flipped endpoint kappa, the finite factorial-current character sum is Z_kappa(S)/Z_beta(S). Since the finite spin partition function is 2^{|V|}Z^0, division of the source and vacuum partition factors gives exactly

\[
 E^S\chi_J
 =z\,\frac{g_\kappa(S)}{g_\beta(S)},
 \qquad
 z=E^\varnothing\chi_J
   =\langle f_\kappa\rangle_\beta .
\]

The finite spin reweighting is positive even when some couplings are negative. At the sign-flipped endpoint it obeys f_kappa>=exp(-2 beta d), while the vacuum character is bounded by one. Therefore z lies between exp(-2 beta d) and one, and |z g_kappa(S)/g_beta(S)|<=1. Original finite-source denominators remain positive by the fixed-path/GKS bound. Modified source correlations may have either sign and are never divided into another quantity.

The symbols Z^0 in this identity denote limits of finite partition ratios, equivalently the displayed bounded finite spin expectation. No infinite partition functions are separately assigned finite values or divided. This finite-edge modification of the established critical free state needs no general uniqueness theorem for arbitrary signed infinite systems.

The adopted M4 statements have the required strength. Its finite covariance comparison applies to real kappa with |kappa_e|<=beta, against the same positive comparison model. Its fourth-Ursell comparison is absolute, so with FQD's opposite-sign deficit convention it gives |D_kappa|<=D_beta. Finite-volume correlation convergence passes the latter comparison; no monotonicity of D_beta under domain enlargement is needed. For the covariance right side, ordinary positive domain monotonicity allows the reference two-point factors to be bounded by the original full G.

Differentiating the bounded finite reweighting gives the edge-energy covariance. Thus FQD18 is valid all along the signed path, with the same original full-lattice comparison factors. The argument invokes neither monotonicity of a signed correlation nor a source-conditioned mixing estimate.

### 4.3. Pair-only mixing and signed ratios: FQD19--28

The primary Panis theorem was checked at its actual v2 scope. At fixed inner radius and accuracy it treats ordered independent pair-source currents with one endpoint near and the other far, together with vacuum currents. It controls events on edges entirely within the near box and entirely outside the far box. It does not state a local mixing result for one four-source current.

The manuscript uses only its legal pair-current and vacuum cases. The event covariance bound gives 4 epsilon for two +/-1 characters; endpoint replacement gives 2 epsilon for one such character. Uniform replacement of a far endpoint makes the near-end scalar expectation Cauchy and defines j_a and j_b. Translation and the event-uniform outer radius make these estimates uniform over the moving marks and the finitely supported parity patterns once rR>N+h.

The vacuum covariance comparison FQD21 is also within the theorem: take two independent current coordinates, use one near-to-far pair current as an unused dummy coordinate, and let both events depend only on the vacuum coordinate. Both sides then reduce to the claimed vacuum probabilities. This does not assume a t=0 version of Panis's theorem.

With B=exp(2 beta d), the exact character normalization yields |h_uv|<=B, |r_a r_b|<=B and |z h_uv|<=1. The pair-mixing factorization gives

\[
 |h_{ab}-r_a r_b|
 \le 8B\epsilon+4B^2\epsilon .
\]

For a cross pair, changing its near-root block is handled by endpoint mixing. Changing the other block uses the derivative bound: both roots of that pair are far from every changed edge, so each derivative is at most 2 C_+^2 a_R^2. The path length per edge is 2 beta. Division uses only the original lower bound c_- a_R, giving an O(a_R) ratio error. Changing both blocks for xy similarly gives K a_R with K=4 beta d C_+^2/c_-.

These checks reproduce FQD26--28 and their constants. The large constants are finite at fixed m; they are not estimates uniform in a growing m. The calculation does not assume |h_uv|<=1.

### 4.4. Four-source comparison, defect payment and Walsh inversion: FQD29--35

Multiplication by Gamma cancels the original positive four-source denominator exactly:

\[
 \Gamma_R(U)\,
 |E^{ab\triangle xy}\chi_J-E^{ab}\chi_J|
 =
 \frac{w_aw_bw_xw_y}{V_R^2}\,
 z\,|g_\kappa(abxy)-h_{ab}g_\beta(abxy)|.
\]

This is the key normalization check. It retains the common vacuum factor z, the original pair denominator within h_ab, and the original four-source mark mass. The comparison is not obtained by applying Panis to the four-source current.

Expanding each four-point function as its three Wick products minus its deficit gives exactly FQD30. After multiplication by z, the direct Wick coefficient is at most eta because |z h_ab|<=1. Each cross coefficient is at most (2B+1)eta by adding and subtracting r_a r_b. For the deficit terms,

\[
 z\,|h_{ab}D_\beta-D_\kappa|
 \le |z h_{ab}|D_\beta+z|D_\kappa|
 \le2D_\beta .
\]

This inequality uses the bounded original parity character and the full absolute M4 comparison. It would not be justified by declaring a signed source ratio to be at most one.

Each original full Gaussian Wick contraction is one. Restricting its nonnegative majorant to the macrosector can only reduce it. The original deficit contraction is 2 delta_R, so the coefficient two above contributes at most 4 delta_R. This yields exactly (4B+3)eta+4 delta_R in FQD33.

The moving edge blocks are identified with two fixed copies before Walsh inversion. For each fixed pattern the bounds are uniform in U, so the subsequent finite sum of patterns is legitimate. Atomwise Walsh inversion and the triangle inequality give the factor (2^d-1)/2, with the empty character omitted because its difference is zero. This proves FQD35 with the stated constant and without any assumption about local parity atom positivity.

### 4.5. Sequential common mass and the fixed-m limit: FQD36--39

Whole-record TV is not identified with the loss in FD's sequential maximal common coupling. The manuscript proves the needed comparison.

For a length-k prefix, common mass c_h is bounded by both prefix probabilities p_h and q_h. The triangle inequality gives

\[
 \min(p_h,q_h)\,
 \operatorname{TV}(p(\cdot\mid h),q(\cdot\mid h))
 \le
 \frac12\sum_z|p_h p(z\mid h)-q_hq(z\mid h)|
 +\frac12|p_h-q_h|.
\]

Summing over prefixes bounds the common mass lost at that step by the TV distances of the length-(k+1) and length-k laws. Each is at most the TV distance of the length-m law. Hence the sum of the first m losses is at most 2m times the whole length-m TV distance. The factor is a valid upper bound; no optimality claim about the sequential coupling is required.

Zero-mass prefixes give zero common loss. After a deterministic stop the absorbing transition is the same under both laws. The proper pre-separation construction supplies common support for every live compared answer. All of this is at a bounded number of queries, so no finite mean lifetime, stopped-entropy theorem or inverse Pinsker inequality is being imported.

Integrating the conditional bound under Gamma 1_A, applying the finite parity comparison on E and TV<=1 on E^c gives FQD38 exactly:

\[
 \mathfrak D_A\{k<m\}
 \le2m\Gamma_R(E^c)
 +m(2^d-1)\bigl[(4B+3)((8B+4B^2)\epsilon+Ka_R)
                       +4\delta_R\bigr].
\]

The limit order is sound. Fix m, M, r and epsilon first. The qualitative Panis radius is then fixed, and deficit collapse forces R to infinity and a_R to zero. The resulting limsup is FQD39. Subsequently send epsilon to zero, M to infinity and r to zero, with m still fixed. This proves the uniform-in-A conclusion because D_A<=D_all and the same bound is independent of A. No remaining-graph H assumption or uniform growing-source mixing theorem is used.

### 4.6. Retained classes, original-P hits and the diagonal: FQD40--46

FD20's retained mass bound is used with the same original parameters, including 0<theta<1, 0<=alpha<1-theta/2 and 0<s<1/2. Subtracting the now proved initial-window mass gives FQD41. The marks can additionally be restricted to a fixed macrosector at a separately accounted fixed small loss, by the original initial Gamma domination.

The first hit sigma_m is a predictable pre-answer test in the unchanged CR record. It exposes no future crossing flag. FD24 applies to that masked class using only L<=1_A xi and the original initial L^p bound. If the original retained crossing mass n_A is bounded below by n_0, the mass is eventually at least n_0/2, and the stated positive original-P bound follows with exponent p/(p-1).

The strict inequality sigma_m<nu is necessary and is present. Since indices are zero based, such an event includes the answer at index sigma_m and therefore at least m+1 answered queries. It is not an auxiliary disagreement event relabelled as an event of the original P.

The new diagonal construction is correct. For each fixed j, FQD5 gives f_n(j)->0 along the one prescribed sequence. Strictly increasing deterministic thresholds N_j>=j with f_n(j)<=1/j for every n>=N_j therefore exist. For n>=N_1, the selected m_n satisfies N_{m_n}<=n; every fixed j eventually becomes eligible, so m_n diverges and f_n(m_n)<=1/m_n tends to zero.

The thresholds depend on that sequence of original laws, not on A or on a subsequently selected predictable class. Thus the same diagonal removes o(1) mass from any such class. FQD45 assumes, and does not manufacture, the class's separate lower bound n_{A,n}-o(1). The deterministic mask preserves predictability, so FD24 applies separately at each n and proves FQD46 with the same original initial moment bound.

This is a sequence-specific existence statement. It does not produce a formula m(R), a quantitative mixing radius, a positive fraction of a source distance, or a macroscopic time delay. Those restrictions are stated in the final manuscript and remain part of this PASS.

## 5. Exact source identities and actual read depth

The repository links below are pinned to the fixed main snapshot above. All listed repository strings were actually fetched as complete blobs and had their UTF-8, LF and hashes checked. A complete-object identity check is distinguished from a selected semantic read. Previously completed full reads in this same batch are identified rather than represented as new full reads made after the FQD assignment.

### FD and ID

- [P331 FD, ns-common-prefix-source-disagreement.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-common-prefix-source-disagreement.md): blob 67162bafa166810951aa1843934fef8871031039; 21911 B, 333 LF; SHA-256 13ded3d6fbaca035766c2a851257122d5b02a95e42c60407fe79a427639ed28a. Full LF1--333 were read earlier in this same batch for CED source preparation. For this FQD review, LF1--270 and LF287--333 were re-read directly. The adopted content is the exact original observation and mark measures, proper prefix kernels, FD5--10 finite common mass, FD16 initial domination, FD20 retained class and FD24--25 original-P hit.
- [P331 ID, ns-initial-source-disagreement.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-initial-source-disagreement.md): blob 83f7f9ec5c4d028ee06396e45ce5e07b7f630f88; 18033 B, 302 LF; SHA-256 0da6c83861c89458c8f50dc79cb8db7f0f578eb612495b5d2da06a6158cd92e1. Full LF1--302 were read earlier in this same batch. LF1--183 were re-read for FQD, including the exact original specialization, H consequences, full Gaussian deficit contraction, ID7 and the complete ID8--10 macrosector proof. Its one-query result and its stated later-query boundary are retained as antecedents, not assigned a new independent ancestor vote here.

Both these actual source strings have zero CR and a terminal LF. Their older H, critical-current and original-covariance ancestry is used at the bounded proof depth stated in those manuscripts. This review does not claim a new audit of every earlier H source or the entire original research tree.

### Defect M4 and its review

- [Defect M4, signed-energy-product.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md): blob 4b31d0e121b4678328a042b8ca4518afc62bb4b0; 11241 B, 303 LF; SHA-256 2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5. Full LF1--303 were freshly read for this assignment, including the complete finite four-state argument, its mixed normalization and the absolute fourth-Ursell comparison. Its one historical CR at LF110 was retained exactly. This review adopts finite statements (1) and (16), followed by FQD's own finite-edge passage, not a general signed critical-state uniqueness assertion.
- [M4 source review, signed-energy-product-review.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md): blob ea7d2b39e8d9b95ac7eef359b0dc595babf773ef; 9803 B, 163 LF; SHA-256 05986342cb7a4136782fc46922cd8bb50e5c240f15c409275679bab60f04f6b6. Full LF1--163 were freshly read. This string has zero CR and a terminal LF. Its earlier correction and source-depth statements were retained as source history, not as an FQD review.

These two full semantic reads were completed by 05:01:07 UTC. The M4 source itself, not merely its PASS label, was read and checked for the finite covariance and fourth-order comparisons used here.

### Original NS specialization and critical prefix passage

- [P334 NS14, native-two-parity-stopping-batch14.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md): blob 752eb35dc455cb9465d91a05a6bc9d17e31bbd73; 29286 B, 266 LF; SHA-256 495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911. Full LF1--266 were freshly read. The reviewed rule queries both colors on the same deterministic edge at a nominal residual charge and retains both zero answers. Its general initial pair-pair setup was not mistaken for FQD's specialized source-vacuum experiment.
- [P331 IH, ns-predictable-prefix-information.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-predictable-prefix-information.md): blob 20a46f1520944cf769ff1b7f05be05c2660df841; 26198 B, 420 LF; SHA-256 dfc1b428c981d08ccbaad729e89b4584d65df1e51383f74f860dca982fe11a19. Actual full-object identity checked; selected LF1--123 freshly read. These lines explicitly give the original boundaries (ab,empty), independent target marks, nominal-source policy, proper pre-separation four-source comparison, common support, fixed-source finite lifetime and optional common ancillary magnitude kernel. The remainder of this 420-LF manuscript was not newly read for FQD.
- [P331 KS, killed-source-critical-passage.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md): blob 4a6364627a0be2342d4c55373f211c8c0470926e; 17637 B, 146 LF; SHA-256 02442e4616a29df4418a4bb0e3f8c465c247ae44a659abf51932d4240da0e6eb. Full LF1--146 were freshly read, including finite-source tilts, the nominal changed-query locality in LF63--65, fixed-deletion feasibility and the prescribed critical/full-source limit order.

All three strings have zero CR and a terminal LF. Their fresh reading was complete by 05:05:05 UTC. Older ADS nonpercolation and critical-uniqueness inputs remain the credited ancestor scope stated in KS; this review did not reread the full ADS paper.

### Primary Panis source

The reviewer directly opened [Panis, arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2), dated 27 November 2025, and read the actual Theorem 2.5 statement at HTML LF306--313 with adjoining LF286--315. The reviewed statement includes the ordered pair-source-plus-vacuum law, the near/far event supports, (2.8) mixing, (2.9) remote-end replacement and (2.10) near-end replacement. FQD uses only (2.8)--(2.9); its scalar limits follow from their Cauchy consequence.

The initial primary reading was a direct statement check, not a complete Section 5 proof audit. The additional actual (5.23), support and limit checks prompted by the late source report are recorded separately in Section 7. No four-source extension or quantitative three-dimensional outer radius was assumed. The theorem's event-uniformity and allowance for extra vacuum coordinates are precisely the features used in FQD20--21. No historical novelty claim for Panis's mixing theorem, current switching or Walsh inversion is made by this review.

## 6. Execution and verification record

The FQD review task used read-only GitHub and primary-web retrieval plus in-memory text, digest, tag and revision checks. No FQD blob, path, tree, commit, ref or Forum comment was created by this reviewer as of this review freeze. Any later immutable review save or canonical adoption requires a separately recorded action and does not retroactively change this statement.

One source-navigation failure is retained explicitly. The first attempt to fetch the M4 review accidentally used a 41-character value formed by appending an extra 1 to the review SHA. It returned no complete text and the attempted digest failed before any mutation. Inspection of the actual fixed tree supplied the correct 40-character blob SHA; the subsequent correct whole fetch was checked and fully read. This was a corrected read/navigation error, not a modified source, a silently normalized string or a mathematical failure.

The mechanical checks verified actual source identities, the two complete manuscript identities, all line and display counts, and exact inverse revision equality. They do not constitute a mathematical current-enumeration checker. The proof was checked by direct reconstruction of the normalization, the signed comparison, the pair-only mixing use, the coefficient bounds, the finite-prefix mass inequality and the limit quantifiers. No numerical simulation, enumeration or formal proof verification was run or claimed.

## 7. Late-source addendum: parallel P39 result and the primary finite-box correction

This information arrived after the complete actual v3 read, while this review remained an unsaved in-memory draft. The first in-memory review freeze at 05:13:39 UTC was 28075 B / 223 LF, SHA-256 abca114dd5360737fd8087cda4df2a3fb946cc5cc7efba0c971d63fdccac8fba, calculated Git identity bda9ea62d5843e7addba899f64458603b4449b49. It was never created as a Git blob. That earlier draft is preserved as an intermediate record; it is superseded by this complete review including the addendum.

### 7.1. The same fixed-horizon conclusion already appears in P39

The parent reported a late current-main check containing P331's P39. The reviewer then independently fetched actual commit 20e432588bdfcd03337df8811f3a6988c774e23c and its complete tree 79af47f2c49422c23c2f591962e708ec860c7eb2. The commit is dated 2026-10-09 04:59:19 UTC and contains the exact following manuscript. That commit timestamp is not identified with the time of a remote ref update or used as a publication receipt.

- [P331 P39, ns-fixed-horizon-source-disagreement.md](https://github.com/TheorySwampland/ising-model/blob/20e432588bdfcd03337df8811f3a6988c774e23c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-fixed-horizon-source-disagreement.md): blob 2f3fb34573774fcd2ba2656b312c946bdf6c307c; 31347 B, 366 LF; SHA-256 253a31f8ca67c97b133b860354368e5b8ade473d269b1067cf442b3590bb2d8c; zero CR, terminal LF. The whole actual object was fetched at 05:14:00 UTC, and all LF1--366 were read for this late comparison by 05:15:14 UTC.

P39 FW24 states the same uniform-in-initial-A vanishing mass before every fixed original NS horizon. Its FW27--28 give a nonquantitative deterministic diagonal and the corresponding positive original-P later-index hit. Its main local-law comparison uses labeled total-current allocation, a bounded local filling map paying bad component configurations by the four-point defect, complete-color transport and a source-free-window/refill estimate. FQD instead uses signed edge-character identities, M4 covariance and Ursell comparisons, and Walsh inversion. Their major four-source local-law comparisons are different.

Both proofs use the same original FD/ID setting and qualitative pair-current mixing. P39 FW20--21 contains the same general 2m finite-history bound as FQD36--37, and both diagonal steps are the usual deterministic selection consequence of fixed-horizon convergence. No independence or novelty is asserted for those elementary shared mechanisms.

P39 was not used as an original construction premise for the already frozen FQD v3 and was not seen by this reviewer before the complete FQD v3 reading. It is now mandatory parallel-result context. FQD's statement that it addresses the gap left by ID must be read as a description of its proof's mathematical scope, not as a claim that the gap remained unresolved everywhere in the repository at final adoption. This late reading supplies no new independent PASS for P39 or its companion VW proof.

### 7.2. Actual (5.23) and the P38 correction

The actual posted Panis v2 HTML at LF905 writes the inverse-connection maximum in (5.23) over Lambda_m. Its actual auxiliary-endpoint definitions at LF807--817 put u_i in Ann(2^k,2^{k+1}) with 2^k<=M/2. Thus the stated construction guarantees u_i in Lambda_M; it does not generally put u_i in Lambda_m.

The already recorded correction was fetched from:

- [P331 P38 review, review-p38-local-mixing-and-second-query.md](https://github.com/TheorySwampland/ising-model/blob/20e432588bdfcd03337df8811f3a6988c774e23c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p38-local-mixing-and-second-query.md): blob 786c1d47d2dd4316fcfb6c1bf3f80e49fbcf61e1; 21942 B, 161 LF; SHA-256 0941a5319766884786a3ffa1910cf039ce3a83108c35df0916456325e32bc17d; zero CR, terminal LF. The complete object was fetched at 05:14:18 UTC and all LF1--161 were read by 05:15:14 UTC, with a separate analytic check of its LF30--53 and formulas R1--R2.

That source credits the correction to P331's root author and its independent check to the P38 nonauthor reviewer. The present reviewer checked the correction again; neither its discovery nor its first repair is claimed here.

With the paper's n<=m<=M fixed, define

\[
 C_M=\max_{w,v\in\Lambda_M}
        \phi_{\beta_c/2}(w\leftrightarrow v)^{-1}<\infty .
\]

Every term is finite because a fixed finite path has positive FK opening probability at beta_c/2. There are only finitely many pairs in the maximum. The current/FK comparison for a pair source, the conditional-probability inequality and monotonicity in beta then give, for beta>=beta_c/2,

\[
 \mathbf P_\beta^{x_i u_i}(H_i)
 \le \phi_\beta(H_i\mid x_i\leftrightarrow u_i)
 \le \frac{\phi_\beta(H_i)}
           {\phi_\beta(x_i\leftrightarrow u_i)}
 \le C_M\,\phi_{\beta_c}
       (\partial\Lambda_M\leftrightarrow\partial\Lambda_N).
\]

The maximum now covers both endpoints. The event H_i is increasing, so the pair-current/FK domination applies; its annulus crossing is bounded by the displayed FK connection. For each fixed M, critical FK nonpercolation makes the last probability tend to zero as N tends to infinity. This follows from the finite inner boundary and continuity from above, or a finite union of fixed-root no-infinite-cluster limits.

The primary proof explicitly fixes r,m and hence M before choosing N at this step. Therefore the finite C_M is sufficient for the qualitative conclusion needed in Lemma 5.6 and hence for this checked part of Theorem 2.5's fixed-local mixing argument. It can change the required outer radius without changing the theorem's qualitative quantifiers. There is no bound uniform in M and no new three-dimensional rate.

For this additional check the reviewer directly read the primary Proposition 2.6 statement, Theorem 5.1, the auxiliary support definitions, the displayed (5.23) and its Lemma 5.6 context, and the subsequent selected proof passages showing how that lemma is used for Theorem 2.5. The concrete extra reading includes HTML LF319--327, LF766--770, LF807--969 as returned in the relevant searches, with adjoining context. This does not become a complete Section 5 or recursive reference audit. Regular-scale, concentration, backbone and original FK nonpercolation ancestry retain the primary's stated dependency boundary.

### 7.3. Effect on the FQD verdict and adoption

FQD requires only the qualitative fixed-local Theorem 2.5. The independently verified finite C_M replacement is sufficient for the identified printed step and leaves every use of that qualitative theorem in FQD unchanged. FQD never used a literal value for the outer radius or a bound uniform in its local window. Its final same-sequence diagonal is still nonquantitative. The mathematical PASS therefore remains valid with this explicit primary-source qualification.

The frozen v3 formulas, proofs and author source text were not revised in response to this late discovery, and P39 was not retroactively inserted as an original proof premise. Canonical navigation/history and the companion late-source audit must carry the same-result comparison and the printed-step correction. This is an explicit qualification of the accepted external theorem use, not a claim that the literal posted primary proof is error-free.


## 8. Accepted conclusion and remaining boundary

PASS applies to FQD1--46 of actual final blob cea1c4ae24c8aad222ea57a062780bafbf0a87cb, with the inherited hypotheses retained exactly. The manuscript supplies an independently checked M4/Walsh proof of the every-fixed-query extension and the stated nonquantitative diagonal consequence on one fixed collapse sequence. The late P39 manuscript already contains the same conclusions by a different main local comparison, as recorded in Section 7; FQD is not assigned repository priority.

The new result does not prove that a collapse sequence exists or is impossible. It does not replace the original current law by the comparison measure, provide a quantitative growing horizon, control arbitrary late multisource conditional laws, or turn a positive original-P predictable hit into covariance-energy capture. It supplies no new Binder-deficit floor, pure-power normalization, full-mesh limit, OS reconstruction or full conformal covariance.

The review is complete for the exact final subject. Canonical repository adoption, any later appended history and any application to another separately proved retained class are distinct steps.

## Appendix A. Final independent binding to the canonical manuscript

2026-10-09 UTC. Reviewer: /root/batch84_current_frontier. This appendix records a later read-only binding check. It does not replace or rewrite any byte of the preceding complete raw review.

**Final binding verdict: PASS for canonical blob f50174a532ee2c5ca5f17cac90fc2a078f6d72cc, through the exact map below, with every mathematical and source qualification in the preceding review retained and the explicit review-interval clarification in A.4 below.** No additional correction to the already reviewed final v3 mathematics is required. This is not an initial no-correction verdict for v1.

### A.1. Four actual complete objects

The reviewer independently fetched all four complete Git blobs at 05:24:10--05:24:11 UTC. Each returned string was checked against its own byte count, literal LF count, SHA-256, Git-blob hash, zero CR and terminal LF.

| Object | Git blob | UTF-8 B / LF | SHA-256 |
| --- | --- | ---: | --- |
| Complete final author raw v3 | cea1c4ae24c8aad222ea57a062780bafbf0a87cb | 27669 / 580 | db19bed96c12c5df614fd415cea6b3ea0a399b1c0e3b5e7653f87411c8485eff |
| Complete actual raw-review prefix | 6bec99e60386a8207379d8df9df38315fad63c47 | 36328 / 282 | 450c5bdbe1deb74163c4a049cb1157d1e76a088f11acc5eda6ebd4450fdb17e6 |
| Complete canonical manuscript | f50174a532ee2c5ca5f17cac90fc2a078f6d72cc | 29688 / 580 | 2221577c030292a646cd6a07e4b02cf9b41be6a7ede3cd916e87531c837b8ec3 |
| Complete raw-to-canonical binding map | c5ae4dfc7e7be1faeffe6dd37a7ec0bf65206182 | 10779 / 144 | e637eb4967524f3a620ae7f196c8cd0739b3e27209214846fb95b36f7100678a |

The newly fetched raw-review string equals the previously frozen complete review and its separately retained complete backup. It is the exact 36328-byte, 282-LF prefix of this final review, followed only by this appendix. No earlier review draft is substituted.

The complete 144-LF map and both newly added canonical paragraphs were read in full. The mathematical semantic coverage remains the prior complete actual v3 read plus the full equality check below and the complete reading of the new text. This is not a claim that every unchanged canonical paragraph was newly reread yet again at the binding stage.

### A.2. Independent complete forward and inverse checks

At 05:24:52 UTC the reviewer completed the following checks directly on the four actual strings, rather than accepting the map's verification flags as proof:

- The map has exactly two replacements, at raw LF3 and LF580.
- Each actual raw line equals the map's complete from-string; each actual canonical line equals its complete to-string.
- Each to-string begins with the entire corresponding from-string. Its suffix contains no CR or LF. Thus both changes are appends to existing lines.
- Applying the replacements to the complete raw string yields the complete actual canonical string exactly. Inverting them yields the complete actual raw string exactly.
- A direct comparison of all actual lines finds only LF3 and LF580 unequal. LF3 adds 354 UTF-8 bytes and LF580 adds 1665 bytes, totaling 2019 bytes and zero additional LF.
- All 55 complete display blocks are byte-identical and in the same order. All 46 numbered tags FQD1--46 are identical and consecutively ordered.
- The original source and limit text is unchanged, including the complete Section 9 source tail. The full original LF580 remains intact before its appended history.
- The map's raw, canonical and raw-review-prefix identities agree with the independently computed identities of the corresponding actual objects.

The intended unit-relative paths are work/fixed-query-source-disagreement-delay.md and work/review-fixed-query-source-disagreement-delay.md. The review link at LF3 resolves to the latter in the same work directory. The LF580 late-audit link ../input/batch84-late-peer-primary-audit.md resolves to the same unit's input directory. These are navigation bindings; this check does not assert that any repository path or ref has already been published.

### A.3. Semantic review of the two appends

The LF3 addition links the complete nonauthor review and separates the author-freeze statement that review is pending from the later review and immutable-object preservation. Its statement that no required mathematical, normalization, source-attribution or scope correction was found is read as referring to the already corrected final v3 manuscript, as explicitly confirmed by the detailed LF580 history and the unchanged preceding review. It does not erase the required LF165 clarification in v1, the authors' separate diagonal enhancement, or the late primary-source qualification.

The LF580 addition correctly retains the following distinct stages and boundaries:

- Before the final v3 freeze, v1 received one reviewer-required endpoint-scope clarification at LF165 and the separately authored 41-LF insertion FQD44--46; all 51 previous display blocks were unchanged.
- The complete review accepts that resulting v3 with its stated H/deficit-collapse hypotheses.
- The late P39 check found the same fixed-horizon and nonquantitative diagonal conclusions by a different main local comparison. FQD is described as an independently reconstructed M4/Walsh alternative, with no repository-priority claim.
- P39 remains late comparison context, not an original proof premise inserted retroactively.
- The appended audit link carries the P38 finite-Lambda_M correction to the printed Panis (5.23), preserving the qualitative fixed-local theorem while supplying neither a uniform-window estimate nor a rate.
- The original primary-statement reading and the later selected proof-step check remain distinct scopes.
- The actual raw and raw-review-prefix identities and their reported preservation/readback timestamps are the same ones recorded in the complete review and checked here. Raw-object preservation, canonical binding and eventual path/tree/commit/ref publication remain separate acts.

The statement about later raw preservation is understood relative to the final author freeze. Its explicit 05:09:15 UTC timestamp is not recast as occurring after the subsequently discovered P39 source check. No commit timestamp is treated as a remote ref publication time.

The source qualification is mathematically sufficient for this binding because the preceding complete review already reconstructs the fixed C_M repair and its qualitative limit. This appendix does not claim a fresh complete read of the separately prepared linked late-audit artifact or a recursively complete primary-paper review. The source's printed step is not described as literally correct.

### A.4. Root-noted clarification of the review's beta interval

During root's complete readback of the actual saved raw-review prefix, root identified an interval-scope omission in its Section 7.2. At prefix LF252, the words for beta>=beta_c/2 must retain the upper bound beta<=beta_c from the primary Lemma 5.6 setting. Throughout that paragraph and its ensuing comparison display, the intended and valid interval is

\[
 \beta\in[\beta_c/2,\beta_c].
\]

The numerator comparison phi_beta(H_i)<=phi_beta_c(H_i) in the final step is justified on this subcritical/critical interval. No such conclusion for beta>beta_c is asserted. The finite denominator bound uses the lower endpoint beta_c/2, while the upper comparison uses beta_c; both bounds are required.

This is a root-noted review-scope clarification, explicitly accepted by this reviewer. It does not alter the actual 282-LF prefix, the FQD raw or canonical manuscript, or the binding map. FQD itself uses the theorem at beta=beta_c. This clarification is not an additional FQD author derivation and is not presented as an initial no-correction review history.

The earlier complete bound-review freeze at 05:26:10 UTC, calculated Git identity 1727ca6496c8c94f6308896aac79b92ec9132f80, 44173 B / 344 LF, SHA-256 fe94fff0f7d18e8306dd1ab3ce7f6d48159d09841324c1a7fac2e208fb169486, was an unsaved in-memory intermediate and was never created as a Git blob. It is superseded by the complete prefix-plus-appendix review containing this explicit interval clarification.

### A.5. Final review boundary and preservation

The exact canonical manuscript therefore inherits the complete raw review's qualified PASS, with the review-interval clarification in A.4 expressly included. Every original formula, proof paragraph and source statement of final v3 remains unchanged. The only new content is the two explicitly checked navigation/history appends. The uniform-in-A fixed-horizon theorem, same-sequence deterministic diagonal and original-P predictable-hit consequence retain precisely their reviewed hypotheses and limitations.

This binding grants no new review vote to P39, P38, M4 or CED. The reviewer's separate CED coauthorship remains disclosed; CED is not a premise of the new fixed-query proof. No positive covariance-energy capture, quantitative macroscopic delay, new Binder floor or resolution of the original conformal-limit problem follows from this binding.

This final complete review is the exact actual 282-LF raw-review prefix followed by this appendix and has a separately retained complete backup. At the appendix freeze, the final binding task has performed no create call and has written no path, tree, commit, ref or Forum comment. Any subsequent immutable save of this complete final review and any research publication require their own recorded actions.
