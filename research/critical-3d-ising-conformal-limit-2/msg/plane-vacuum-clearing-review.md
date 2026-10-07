# Independent review of plane-vacuum clearing

Date: 2026-10-07. Verdict: **PASS for the stated independent-mark, double-vacuum clearing experiment on the selected critical scales.** This is a fresh mathematical review of [plane-vacuum-clearing.md](plane-vacuum-clearing.md), including every numbered display (1)–(16), the smooth-source extension after (16), the exhaustion argument, and every scope and limit statement. No unresolved mathematical issue remains in that claim.

## Read boundary

The author snapshot was read completely, reread completely after its exhaustion paragraph was clarified, and read completely again after the smooth-source extension was added. The final reviewed snapshot, including its review link, has SHA-256 `4a92466a26b8de3463f98ff60cd2bfde7e993960633e9bc8ca11f730f1254f41`.

The source pin is `c8122636e77087a92b4aa7dbf967804f406776ad`. The review read the complete [square-root contact note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md), blob `77a199ed444beac95363118679e9e1748b455c94`, including its selected-scale construction, SQ14–SQ19, infinite-volume qualification, and scope. It directly checked the clearing argument and conditional rank-one proof in [current-hit-prediction.md](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md#clearing-the-observed-current-component), blob `3c3876178ed92e47961d7ee0aaa6c2ab057ca9da`, with the current and covariance definitions and the predictor remainder needed here. The clearing displays at this pin are (15b) and (15c); there is no (15d).

This review did not reopen the broad archive, the peer boundary-gluing note or its review collection, or the older native-capacity and auxiliary-record notes. Their detailed attribution is the author's read record. The mathematical verdict below uses the exact clearing factorization and the stated SQ input, and independently verifies the new deductions from them. No finite checker or current simulation was run.

## Mathematical check

* **Clearing factorization.** Fixing all complete marked-component records forces every crossing occupation to be zero. Their remaining weight is exactly \((\mathcal Z_D^\varnothing)^2\). Multiplication by the zero-extended covariance converts this to \(\mathcal Z_D^{\{x,y\}}\mathcal Z_D^\varnothing\), giving precisely the sourced-plus-vacuum configurations whose source component avoids the marks. Isolated marks must be included, as the note requires. Zero correlations are handled without dividing by their normalizer. For diagonal matrix entries the parity source is empty but the labelled vertex must survive; the inherited matrix identity retains this convention.

* **Mark average and contact scale.** Conditional on a sourced component, independent site marking gives avoidance probability \(\prod_{z\in C_x\cap\Pi_R}(1-p_z)\). The choice \(p_z=1-e^{-\lambda a_R}\) therefore gives exactly \(e^{-\lambda a_RM_R}\), not an approximation. With \(s_R=(R+1)^2h_j\), SQ14 implies \(a_Rs_R\asymp1\). SQ17 then gives positive lower and finite upper bounds for \(E(a_RM_R)\), and a uniform upper bound for its second moment. Paley–Zygmund proves (7). The \(\sqrt R\) contact threshold alone would not retain this susceptibility-dependent scale.

* **Strength, mixture, and budget.** On the event \(a_RM_R\ge b\), the Laplace loss is at least \(1-e^{-b\lambda}\); everywhere it is at most \(\lambda a_RM_R\) and at most one. This proves (10) with the same constants for all \(\lambda\ge0\). The exact \(G\)-weighted source mixture in (4) proves (11) for deterministic nonnegative arrays. The mark count in (12) is exact before its upper bound. Its asymptotic equivalence is correctly restricted to fixed \(\lambda>0\), since \(a_R\to0\); the bound \(a_R\le C(R+1)^{-1/2}\) gives the stated sparse density and \(O_\lambda(R^{3/2})\) expected mark budget. The budget does not control the deleted volume.

* **Sequential query.** After revealing complete components, the complement contains two fresh independent sourceless currents on its induced graph. The singleton identity gives conditional covariance decrement \(v_jv_j^{\mathsf T}\). Telescoping proves (13), and summing against the fixed nonnegative cross coefficients proves (14). This is an exact cumulative statement within one mark batch despite its successive punctures. It does not reuse the homogeneous contact estimate on any punctured graph.

* **Macroscopic normalization.** The SQ past-scale envelope also gives \(\chi_{2R}\le C(R+1)^3h_j\), so \(\Gamma_R^2\le C(R+1)^6h_j\). The cross-block numerator is at least \(c|A_R^+||A_R^-|h_j\), hence \(c_R\ge c_0>0\). Translation invariance and Cauchy–Schwarz give \(c_R\le1\). The coefficient normalization in \(W_R\) is fixed before clearing. Its two self-variance losses are nonnegative and its doubled cross loss is at least \(2\delta_\lambda c_R\). Consequently

    \[
    1-\mathbb E\operatorname{Var}_{D_R(\lambda)}(W_R)
    \ge\frac{\delta_\lambda c_R}{1+c_R}
    \ge\frac{c_0}{2}\delta_\lambda,
    \]

    which proves (16) as an actual normalized bulk-variance loss.

* **Smooth source.** Each fixed nonnegative, nonzero profile has a positive integral, so its lattice Riemann sum is at least a profile-dependent positive constant times \(R^3\) for sufficiently large \(R\). Its sampled support lies inside the corresponding block, and its supremum is fixed. SQ15 therefore bounds the cross covariance below by \(c_fR^6h_j\). Each self-variance is at most \(\|f^\pm\|_\infty^2|A_R^\pm|\chi_{2R}\le C_fR^6h_j\); Cauchy–Schwarz then gives the same upper order for the total variance. By (11), its unnormalized total-variance loss is at least \(2\delta_\lambda\operatorname{Cov}(L_R^+,L_R^-)\). Dividing by the original total variance gives the asserted \(\kappa_f\delta_\lambda\) lower bound, with one positive \(\kappa_f\) independent of radius and strength. Reflection matching is unnecessary, and the normalization remains fixed throughout clearing.

* **Ordered exhaustion.** For fixed \(R,B\) and \(K\), each event \(S(B)=S\subset\Lambda_K\) is a cylinder event: its internal components all meet \(B\), and every edge leaving \(S\) has zero occupation in both currents. There are only finitely many such vertex sets. For each fixed set, \(G_{H_N\setminus S}(x,y)\) converges to the free covariance on \(\mathbb Z^3\setminus S\). Thus the restricted expectation converges. The escape probability converges at fixed \(K\) and then vanishes as \(K\to\infty\), by the retained almost-sure finiteness input. Applying the same argument to the fixed sourced component passes its avoidance event. Finite mark and endpoint averaging commute with these limits. The sequential matrix sum has at most \(|\Pi_R|\) terms and each entry is bounded by \(|\Pi_R|\), which also controls its truncation error. No bound uniform in growing \(R\) is needed. The author removed a potentially ambiguous alternative expectation-bound argument and retained this sufficient deterministic bound.

## Scope

The new result is the quantitative combination of an inherited exact clearing identity with the SQ contact quantile. It concerns two full integer currents and an independent mark batch. It gives no native single-parity clearing theorem, no lower bound for a fixed-source adaptive deletion horizon, and no iteration theorem on the resulting random punctured graph.

The predictor obstruction is correctly stated: \(P=H-S\), with entrywise \(S\ge0\), does not turn the positive lower bound on \(H\) into a predictor lower bound. The note also correctly avoids every-radius control, probability tending to one, vanishing remaining covariance at increasing strength, microscopic boundary saturation, and a non-Gaussianity conclusion. Subject to these explicit limits and the pinned SQ input, all sixteen numbered displays and the smooth-source extension pass this review.

## Fixed-source query supplement, 2026-10-07

Verdict: **PASS for the fixed-source query obstruction, equations (17)–(24), with its stated conditional-law and limit restrictions.** This is a fresh review of the added subsection. The reviewer reconstructed the proposed bounds before reading the saved subsection, then read the complete updated author note, including the clarification that independence concerns the padded component and domain sequence \((K_j,A_j)\), not the retained marks or stopping flags. The preceding review and its historical SHA-256 remain unchanged.

The final inspected author snapshot has SHA-256 `ca3ad0c594de7f1e99e796555ec76eb453ffdc2c65d728e807d2eb74b89fa4e5`.

The dependency check read the finite identities in [visited deletion loss](visited-deletion-loss.md), particularly (3), (8), and (9); the actual-query definition and cumulative loss proof through (16) in [annealed defect deletion](annealed-defect-deletion.md); and the direct fixed-factor susceptibility proof in [contact covariance](anisotropic-contact-covariance.md#susceptibility-and-bubble-comparison), equation (64). These are the precise inherited inputs used below. No numerical checker or simulation was run, and the supplement does not reopen the earlier contact theorem or certify an additional contact estimate.

* **Retained seed and padding.** At every active step the conditional component kernel, given the entire prior record and the mark set \(B\), is exactly \(Q_{w,A_j}\). After a mark-dependent stopping decision, extending the history with that same kernel preserves this property; after source extinction the cemetery kernel is deterministic and also independent of \(B\). Induction therefore makes the padded sequence \((K_j,A_j)_{j\le m}\) independent of \(B\). The actual stopped union is a subset of the padded union. The variance threshold \(\tau\) depends only on the domain sequence, so its stopped union is likewise independent of the marks. A marginal query-law assertion without conditioning on \(B\) would not suffice for this step.

* **Finite coverage estimate.** For \(j<\tau\), the denominator is \(V_j\ge V/2>0\), while ordinary GKS gives \(F_{A_j}(z)\le F_H(z)\). Thus the exact one-visit probability is at most \(2F_H(z)^2/V\). Sum over the at most \(m\) queries included in the variance-stopped union; its component sets are disjoint, including the component that first crosses the threshold. Independence of the mark seed then gives exactly the expectation bound in (19). For \(M=p|\Pi|\), the Bernoulli lower-tail bound is \(P(|B|<M/2)\le e^{-M/8}\). On its complement, coverage of an \(\varepsilon\)-fraction costs at least \(\varepsilon M/2\) hits, so Markov's inequality supplies the second term in (18), with constant \(4\) and with \(p\) canceled. Outside \(\{\tau\le m\}\), the variance-stopped and padded unions agree. Finally, the inherited mean loss bound \(E(1-V_m/V)\le2m\delta\) gives \(P(\tau\le m)\le4m\delta\). This proves (18), also for any allowed earlier stopping rule. Zero-source remainders require no division by zero.

* **Original defect lower bound.** On the positive source support, \(F_H(x)>0\). The inherited endpoint profile satisfies \(m_x\ge p_x=F_H(x)^2/V\) and \(\delta=\sum_xw_xF_H(x)m_x/V\). Hence

    \[
    \delta\ge\frac{\sum_xw_xF_H(x)^3}{V^2}.
    \]

    Jensen's inequality with weights \(w_x/W\), equivalently weighted Hölder, gives \(\sum_xw_xF_H(x)^3\ge(\sum_xw_xF_H(x))^3/W^2=V^3/W^2\). This proves (20) with constant one. The defect, variance, source mass, and endpoint potentials all belong to the original finite graph. No normalized-defect monotonicity is used.

* **Bulk-source scale.** The block source and the stipulated fixed smooth profiles are bounded, have support in a fixed multiple of the scale box, and have source mass comparable to \(R^3\). A fixed positive plateau contains a smaller cube; retaining overlapping pairs there gives \(V_R\ge cR^3\chi_{cR}\). The directly verified fixed-factor susceptibility comparison turns this into \(cR^3\chi_R\). The support diameter gives the matching variance upper bound and \(F_R(z)\le C\chi_R\) for \(z\in\Pi_R\). Thus

    \[
    \frac1{|\Pi_R|}\sum_{z\in\Pi_R}\frac{F_R(z)^2}{V_R}
    \le C\frac{\chi_R}{R^3},\qquad
    \delta_R\ge\frac{V_R}{(W_R^{\rm mass})^2}
    \ge c\frac{\chi_R}{R^3}.
    \]

    This verifies (21)–(22). A common positive scalar normalization cancels from both the query law and every displayed ratio. The argument concerns these fixed source shapes; it does not silently extend the estimate to arbitrary scale-dependent coefficient arrays.

* **Ordered finite-box passage.** At fixed \(R\), the source support is finite. In all sufficiently large free outer boxes, covariance domination bounds the potentials by their original-state values and variance convergence gives \(V_{R,H}\ge V_R/2\). Equation (20) holds in each such box with its own original \(\delta_{R,H}\), so the constants in (22) are uniform there. Fixed-source fourth-moment convergence then gives \(\delta_{R,H}\to\delta_R\). Apply the finite probability bound first and take the outer-box limit superior at fixed \(R,m,p\); this proves (23). The argument needs no limit law for the entire component history, no uniform exhaustion rate in \(R\) or \(m\), and no identification of different randomly punctured models.

* **Mark budget and conclusion.** At fixed \(\lambda>0\), the selected-scale input gives \(a_R\to0\), hence \(p_R(\lambda)\sim\lambda a_R\) and \(M\asymp\lambda R^3/\chi_R\). The native infrared bound \(\chi_R\le CR^2\) forces \(M\to\infty\). Both terms in (23) therefore vanish whenever \(m_R\delta_R\to0\), proving (24) for every fixed positive \(\varepsilon\). The explicit event \(B\ne\varnothing\) avoids treating an empty mark set as successful coverage; its complement has probability at most \(e^{-M}\) in this limit.

The obstruction has exactly the claimed scope. The double-vacuum clearing union contains every retained mark, so reproducing or containing that union under the specified joint experiment would force the forbidden full mark coverage. Grouping many marks within one complete query component does not evade the bound. The proof does not exclude arbitrary recouplings with hidden or resampled marks, a changed source distribution, or clearing a smaller subset selected for its covariance-loss contribution. It supplies neither the missing spin-posterior correction nor a non-Gaussianity conclusion. No unresolved mathematical issue remains in (17)–(24) under these restrictions.

## Contact selection supplement, 2026-10-07

Reviewer: Lacia. Verdict: **PASS for equations (25)–(30), including the block-source comparison, the bound uniform over all positive mark strengths, and the stated order of limits.** The complete revised [main proof](plane-vacuum-clearing.md), including (1)–(30), was read at SHA-256 `2ba269d91de5db55359f2480413b8ff1b0f77e0ac159227f4a95263879c83eb3`. The subsequent three-sentence clarification of the fixed-radius contact-quantile passage was read exactly. The final frozen manuscript reviewed here has SHA-256 `3fef4c8df4a4a680ad813e8a185cd0cbdddd0a743483ff7a945da24f10835d39`. No mathematical correction is required.

The complete preceding review was read and is retained verbatim, including its historical manuscript hashes. The new deductions were independently reconstructed before the appendix was written. Their inherited inputs are the finite conditional-loss theorem and compact spatial estimate in [visited deletion loss](visited-deletion-loss.md), equations (3), (8), and (16), together with the selected-scale contact bounds and source comparisons already retained in the main proof. The positive-source fourth-root norm and its finite translation cover were checked in §§1–2 of the cited [defect-norm proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-norm-spatial-converse.md). This supplement does not claim a fresh primary-paper audit of the earlier contact theorem. No finite checker, simulation, or numerical extrapolation was used.

* **Mixture and finite loss.** With disjoint source supports, the ordered cross-pair weights sum to exactly \(2C_H/V\). Reversing the pair leaves both the current boundary and its marked complete component unchanged, because its two distinct source marks belong to the same component. The remaining weights are the same-support mixture. This proves (25) without a factor-two ambiguity. The loss \(\ell_H\) in both components of the mixture remains the variance loss of the full original source \(w^++w^-\), with its original \(V\).

    For every \(z\) with \(F_H(z)>0\), the visited-loss theorem gives
    \[
    E_{Q_{w,H}}[\ell_H\mathbf1_{\{z\in K\}}]
    =p_zL_z\le2p_zm_z
    =\frac{F_H(z)U_H(z)}{V^2}.
    \]
    The left side is zero when \(F_H(z)=0\), so the unconditioned inequality remains valid there. Summing over the plane and using nonnegativity in the exact mixture proves (26). Both denominators are original-source normalizers. No conditional loss is formed on a zero-probability visit.

* **Spatial comparison for both source choices.** For the smooth two-block source, the compact estimate (16) bounds \(U_R(z)\) on any fixed observation box, even when the positive source plateau is elsewhere. Its use on the source-free plane is therefore valid. The proof does not require a lower bound for \(F_R(z)\) on that plane.

    For block indicators, choose fixed smooth nonnegative profiles \(h,g\) with a nonzero bump \(h\) contained in one block and an envelope \(g\) above both blocks. At every sufficiently large lattice scale, \(h_R\le w_R\le g_R\). Positivity of the fourth-cumulant tensor gives \(U_{w_R}(z)\le U_{g_R}(z)\) and \(D(h_R)\le D(w_R)\). The smooth-source spatial estimate gives \(U_{g_R}(z)\le C D(g_R)/R^3\) throughout the plane. The inherited fourth-root Minkowski inequality and a finite translate cover of \(g\) by a smaller positive plateau of \(h\), with a margin for integer rounding, give \(D(g_R)\le C D(h_R)\). Thus the claimed bound \(U_{w_R}(z)\le C D_R/R^3\) follows for block indicators as well. This uses source-coefficient positivity and translation in the original state, not fourth-cumulant monotonicity under a deleted domain.

    Multiplying by \(F_R(z)\le C\chi_R\), summing \(O(R^2)\) plane sites, and dividing by \(V_R^2\) gives \(C\delta_R\chi_R/R\). For \(R\ge1\), this is bounded by a fixed constant times \(\delta_Rt_R\). The definition \(t_R=\chi_R/(R+1)\) retains the exact identity \(a_Rt_R=1\) and does not redefine the earlier \(s_R\).

* **Cross mass and contact selection.** For the indicator source, \(\alpha_R=c_R/(1+c_R)\ge c_0/2\). For the smooth source, the earlier cross-covariance lower bound and total-variance upper bound give the same positive lower bound with profile-dependent constants. Averaging the uniform endpoint contact estimates in (6) under the actual cross-pair weights gives \(E_{Q_{\times,R}}M_R\asymp t_R\). The density in (28) is therefore normalized and nonnegative. Its loss mean is exactly \(E_{Q_{\times,H}}[\ell_HM_R]/E_{Q_{\times,H}}M_R\), which proves (28). The defect on the right belongs to the original bulk spin source; it is not a new defect assigned to the selected component law.

* **One finite-volume tail for every strength.** At fixed selected \(R\), the source support and the plane are finite. Original moment convergence gives the required limits of \(F_H,U_H,V_H,D_H,C_H\). The limiting original defect is strictly positive at this fixed scale, so enlarging the outer box transfers the bound in (27) to \(C\delta_Ht_R\) with uniform constants. No monotonicity of the finite-box quartic tensor is needed for that transfer.

    The retained closed-component exhaustion also gives convergence in law of \(M_R\), which takes values in the finite set \(\{0,\ldots,|\Pi_R|\}\), under the finite endpoint mixture. In particular its mean converges. After decreasing the contact-quantile constants by fixed factors, there is one outer-box threshold, depending on \(R\), for which \(P(a_RM_R\ge b)\ge c_*\). The event in this last statement does not involve \(\lambda\), so the same threshold works for all strengths. This verifies the explicit clarification in the final manuscript.

* **Uniform conditional bound.** Independent marking gives hit probability \(q_\lambda(K)=1-e^{-\lambda a_RM_R(K)}\) conditional on the entire component. Averaging the marks therefore gives precisely the density in (29). For every \(\lambda>0\), its denominator is positive on the finite-volume tail just described. The two estimates in (26), (27), and \(a_Rt_R=1\) give
    \[
    E_{Q_{\times,H}}[\ell_Hq_\lambda]
    \le C\delta_H\min\{1,\lambda\}.
    \]
    On the fixed contact-quantile event, \(q_\lambda\ge1-e^{-b\lambda}\). Concavity on \([0,1]\) and monotonicity above one imply
    \[
    E_{Q_{\times,H}}q_\lambda
    \ge c_*(1-e^{-b\lambda})
    \ge c_*(1-e^{-b})\min\{1,\lambda\}.
    \]
    The cancellation proves (29) with one constant for every positive \(\lambda\), including arbitrarily small strengths and strengths depending on the outer box or radius. The excluded value \(\lambda=0\) would have a zero conditioning probability and is correctly absent.

* **Ordered limit and scope.** Both bounds hold on one fixed-\(R\) finite-volume tail before taking a supremum over strengths. Consequently taking the supremum first and then the outer-box limit superior gives (30) directly from \(\delta_H\to\delta_R\); no interchange of a pointwise strength limit with a supremum is assumed. The outer-box threshold may depend on \(R\), and the radius varies only after exhaustion. The argument needs no limiting adaptive history.

The appendix proves that these two explicit selections still have vanishing mean bulk variance loss on a branch with \(\delta_R\to0\). It correctly distinguishes this conclusion from the positive loss of the independent-mark, double-vacuum clearing experiment. The displayed densities change the component selection, while the original source coefficients, couplings, and variance normalizer remain fixed. The proof neither constructs containment between the two experiments nor rules out arbitrary event tilts, other couplings, or a different selection based on covariance loss. All claims in (25)–(30) pass within that stated scope.

## Whole-plane localization supplement, 2026-10-07

Reviewer: Lacia. Verdict: **PASS for equations (31)–(36), including the finite-current passage, the uniform \(C/L\) patch error, and the stated scope.** The complete new supplement and its adjoining context were read in the frozen [main proof](plane-vacuum-clearing.md), SHA-256 `19ac1fb9092f4318e236609504a173e1bc3758f0d0f0e6fe220f434a3846a349`, Git blob `e39f83ea54d14ea2c8072afc47f96e87500d5aed`. The argument was independently reconstructed before the saved supplement was reviewed. No mathematical correction is required.

The complete preceding review was read and its 22,291 bytes are retained verbatim, including every historical manuscript hash. At source pin `798800a892c483a45ca525bf6913567e4c29ba20`, the complete reflected-screen, white-source-occupation, and SQ notes were read. The precise reused inputs are the finite reflection proof and common-torus passage, white-source equations (7)–(10), and SQ14–SQ15. The current convention and identities (1)–(7) were checked in the cited current-hit note. The primary [Aizenman–Duminil-Copin paper](https://arxiv.org/html/1912.07973v4#S5.SS3) was directly checked for MMS, Proposition 5.1, (5.4), and the sliding infrared bound, Theorem 5.6, (5.24), also against the archived TeX. The native-localization comparison was checked through its equations (18)–(23); its distinct parity-law theorem is not imported here. No numerical checker or simulation was used.

* **Finite screen.** The inherited avoidance expansion retains the exact square \((Z_{H\setminus S}/Z_H)^2\). Adding exterior edges decreases each ratio by GKS while increasing the full covariance, hence increases the unnormalized hitting mass. Embedding in a common even torus and retaining its companion reflection planes proves (32) after critical-state passage. This applies to the complete sourced-plus-vacuum component, including attached vacuum paths, and uses no white-tangent premise.

* **Cylinder passage.** Removing the fixed edge set \(F\) from the current expansion gives exactly (33): the spin expectation with \(e^{-\sum_FJ_e\sigma_u\sigma_v}\) is the remaining source partition divided by the original sourceless partition. Its denominator is the original \(E_H\sigma_A\). The displayed first-count moment gives uniform tightness on the finite set of edges, since the sourced denominator tends to \(G(x-y)>0\). Pointwise convergence and tightness on the countable count space imply total-variation convergence; independence gives the same for the pair. Escape is witnessed by the first path to the external boundary using only \(F\), so (32) passes before any component-finiteness assertion.

* **Uniform spatial estimate.** MMS gives \(q(s)\le\chi_s/|\Lambda_{\lfloor s/3\rfloor}|\le C\chi_s/s^3\). The primary sliding bound applies at \(\beta_c\) in dimension three and gives \(\chi_s\le C(s/R)^2\chi_R\). These prove (34). Every reflected displacement has infinity norm at least \(LR\). Taking \(s=\lfloor LR/3\rfloor\ge R\) and applying MMS bounds its covariance by \(q(s)\le Ch_j/L\). The denominator is at least \(h_j\) by SQ15. Thus the first bound in (35) has one constant for all selected radii and endpoints.

* **Finiteness and contact comparison.** At fixed endpoints and radius, the escape bound tends to zero as \(L\to\infty\), proving that the full source component is finite almost surely. Finite-component parity then forces it to contain both sources. A nearest-neighbor path between their opposite blocks meets the entire separating plane. On the original common sample, the two counts agree whenever \(C_x\subset\Lambda_{LR}\), so their total variation is at most \(\rho_L\). This compares observables of the same current experiment; it is not a replacement by a fresh finite-box current law.

* **Strength, threshold, and scope.** Since \(M_{R,L}\le M_{R,\infty}\), both differences in (36) have the displayed sign. Each integrand or event indicator agrees off the escape event and is bounded by one, proving the bounds simultaneously for every strength and threshold, including zero. The zero-contact bound uses \(M_{R,\infty}\ge1\). Uniformity in endpoints passes to every deterministic endpoint mixture. The normalization stays \(a_R=(R+1)/\chi_R\), with no factor depending on patch size.

The resulting patch error remains valid before a strength or threshold limit, and hence permits \(L\to\infty\) after the source-scale limit. It does not establish a lower tail away from zero for \(a_RM_{R,\infty}\), vanishing of its limiting Laplace transform at increasing strength, or interchange of those two limits. All claims in (31)–(36) pass with these restrictions.

## Adjacent-plane comparison supplement, 2026-10-08

Reviewer: Lacia. Verdict: **PASS for equations (37)–(42), including the conditional support law, adaptive exploration, exponential bound, original-law passage, and iteration limit.** The complete updated [main proof](plane-vacuum-clearing.md), including all preceding text and equations (1)–(42), was read at SHA-256 `8d80f7cf3aca270092181ac4cd76d2e8f17105500ac48ffd18a300f51e3ee19e`, Git blob `f82e86916031952d559b9c0ed3f1ef12d5e70412`. The new argument was independently checked from the finite current weights before reviewing the saved proof. No mathematical correction is required.

The complete preceding review was read and its 26,984 bytes are retained verbatim, including every historical manuscript hash. This supplement freshly audits the adjacent-plane lemma and its deductions. Its infinite-state passage uses the already reviewed full-count convergence and localization in (32)–(35), which were reread in the complete manuscript. No new external theorem, numerical checker, or simulation was used.

* **Parity-conditioned support, (38).** Once both complete parity fields are fixed, the remaining current weights factor independently over edges and current colors. The normalizers are exactly \(\cosh\beta\) for even counts and \(\sinh\beta\) for odd counts. An odd count forces its edge open. When both counts are even, their probability of both being zero is \(\cosh^{-2}\beta\), so the union-support bit is Bernoulli with parameter \(q=\tanh^2\beta\). These bits are independent on all nonforced edges. Revealing every nonmatching support bit therefore leaves the nonforced matching bits independent with the same parameter. This retains every positive even occupation and the original source constraints.

* **Complete exploration and matching count, (39).** Closing the discovered set under all known open edges, then testing a fresh matching edge leaving that set, reveals exactly the marked component when exploration ends. An untested edge with both endpoints already discovered cannot add a vertex. The rectangular-box hypothesis supplies a distinct lower mate for every upper slice vertex and conversely.

    If a reached upper vertex has no lower mate in the final component, its matching edge cannot be forced open or previously tested from a reached lower endpoint. It must have generated one counted upper-initiated test, necessarily a failure. Every remaining reached upper vertex injects into the final lower contact set. Hence \(M_{j+1}^H\le N+M_j^H\). Each counted success reaches a distinct lower mate, proving \(S\le M_j^H\). The proof does not assume that the final contact set was chosen independently of the tests.

* **Adaptive martingale and exponent, (37), (40).** The next edge and its initiating side are selected before its outcome is exposed. In the full exploration filtration, a counted test multiplies \(Z\) by \(2^{-X}/(1-q/2)\), whose conditional expectation is one. Other tests leave \(Z\) unchanged. There are at most \(|\mathcal E_j|\) tests, and keeping the martingale constant afterward handles the random terminal count.

    On the stated bad event, the two matching inequalities imply
    \[
    N\ge(1-\alpha)n,\qquad
    S\le\frac{\alpha}{1-\alpha}N=\frac q2N.
    \]
    Therefore \(Z_{\rm final}\ge e^{c_q(1-\alpha)n}\). The nonnegative-martingale maximal inequality proves the advertised bound. The sign is strict because
    \[
    c_q=-\log(1-q/2)-(q/2)\log2
    >(q/2)(1-\log2)>0.
    \]
    The constants are uniform over the conditioned parity fields and revealed nonmatching support, so averaging gives the original \(P_H^{xy,0}\) inequality. Exchanging the two slices gives the reverse bound without changing the source pair or introducing another current.

* **Original infinite law, (41).** Fix the selected radius, endpoints, adjacent heights, and a localization cube containing them. On the event that the complete component stays in that cube, the two contact counts are determined by finitely many edge counts, including the closed component boundary. Equation (33) passes these count laws in total variation. The finite screen and (34) bound the escape error uniformly on an eventual tail of outer boxes; the original infinite law has the same \(O(1/L)\) localization bound. First exhausting the outer box and then increasing the localization cube consequently gives total-variation convergence of the pair of full-plane contact counts. It passes (37) exactly. The constants remain uniform in the original endpoints, so deterministic endpoint mixtures inherit the same result. No current law on a newly sampled localization box is substituted.

* **Iteration and scope, (42).** If every adjacent comparison along \(d\) layers succeeds, the terminal count exceeds \(\alpha^d\) times the starting count. The event in (42) therefore has a first failed comparison. After \(k\) preceding successes its upper count is at least \(\alpha^k n\); the unconditional bound (41), with the ceiling of that threshold, bounds this failure. No independence or conditional restart between layers is needed. Summing over the \(d\) possible first failures gives the first bound in (42), and its largest term gives the second.

The supplement proves an exponential microscopic contact comparison under the actual full sourced-plus-vacuum law. Its factor \(\alpha^d\) deteriorates with distance, so the stated iteration does not give a source-scale normalized lower tail, reciprocal-contact uniform integrability, or an unbiased restart. The normalization \(a_R\) remains unchanged. All claims in (37)–(42) pass within this scope.

## Translated-plane modulus supplement, 2026-10-08

Reviewer: Lacia. Verdict: **PASS for equations (43)–(52), including repeated labels, the original cross-source mixture, the two-plane quartic bound, the finite-patch mean-square modulus, and the whole-plane probability modulus.** The complete updated [main proof](plane-vacuum-clearing.md), including its preserved text through (42), was read at SHA-256 `f428d09f1bc01755906882f711b9405f23e9240a2fd1b32838daa501f7dc2223`, Git blob `c7b1df99b9ac8bb1242bdc237bb007f8dc987a7f`. Its first 44,069 bytes agree exactly with the manuscript at `d0b5edf84505528d7f834175029911a9065673c9`. No mathematical correction is required.

The complete preceding review was read and its 32,632 bytes are retained verbatim, including every historical manuscript hash. The reviewer did not participate in deriving this supplement. The finite identities and both normalized estimates were independently reconstructed before reading the saved append. The dependency audit checked [covariance flow](plane-clearing-covariance-flow.md), equations (1)–(4), (8)–(13); the positive-form and source-cover arguments in §§1–2 and the native additive gradient in §3, equation (13), of [defect-norm spatial converse](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-norm-spatial-converse.md); and SQ9–SQ19 of [square-root plane contact](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md). The earlier finite-current convergence and localization were reread in the complete main manuscript. This is a fresh audit of the new deduction from those inputs, without reopening their primary-paper proofs. No numerical checker or simulation was used.

* **Exact two-hit identity, (43).** Complete-component factorization makes clearing the two fixed marks equivalent to successive rooted deletions from the same original double-vacuum record. If the second mark is already deleted, its query is skipped. The zero-extended quadratic identity remains valid in that case because both of its potential factors vanish. Inclusion–exclusion therefore gives exactly
    \[
    G_{xy}P^{xy,0}(z,z'\in C_x)
    =G_{xz'}G_{yz'}-E_{z,H}[G'_{xz'}G'_{yz'}].
    \]
    Expanding the last product and applying the singleton decrement identity to each linear term produces the two chain terms and the negative product-decrement remainder in (43), with coefficient one. The same argument handles \(z=z'\): the second rooted query is skipped and the remainder equals \(G_{xz}G_{yz}\), recovering the one-hit formula. If an observation label equals a source label, zero extension likewise retains the correct identity. No distinctness beyond the stated source pair is needed.

* **Polarization and the original mixture, (44)–(45).** Apply flow (3) to the nonnegative source \(u+\lambda v\), for \(\lambda\ge0\), and compare the coefficient of \(2\lambda\). This yields precisely
    \[
    E_z[\Delta F_u(z')\Delta F_v(z')]
    +E_z[\Delta C(u,v)\mathbf1_{\{z'\in K_z\}}]
    =G(z,z')\mathcal D(u,v,e_{z'},e_z).
    \]
    GKS makes both expectations nonnegative. Summing (43) against \(u_xv_y\) contracts its remainder into the first expectation above. The source factor \(G_H(x,y)\) on the left is exactly the factor in the endpoint-mixture density, so its normalizer is \(C_H\), without an extra factor two. Disjoint source supports ensure that every contributing pair is distinct. The auxiliary rooted deletion is an identity for the original mixture's two-hit probability; its law is not substituted for that mixture.

* **Source normalization and the quartic estimate, (46)–(47).** Each smooth source is bounded below by a positive constant on a fixed subbox and has finite support inside its respective opposite block. The selected-scale cross lower bound and fixed-shape variance bounds give \(C_R\asymp V_R\asymp R^6h\). The compact response estimate applies throughout the entire fixed observation box, including planes outside either source support. Coefficientwise fourth-tensor positivity bounds \(\mathcal D(u_R,v_R,e_z,e_{z'})\) by \(\mathcal D(w_R,w_R,e_z,e_{z'})\).

    The positive-form estimates provide two controls: \(2F(z)F(z')\) near the diagonal, and \(C\sqrt{D_RhG(z,z')}\) away from it. The latter follows by inserting the cubic response and potential bounds into the second inequality following (47). For a union of two planes, every max-norm ball of radius \(r\) contains at most \(C(r+1)^2\) vertices, uniformly in the normal offset. Dyadic annuli consequently prove the stated near sum and the far \(G^{3/2}\) sum. This avoids assigning an incorrect \(O(r)\) cardinality to the first shell intersecting an offset plane. The diagonal is retained, and the selected envelope extends to any fixed \(O(R)\) range with a constant depending on that range.

    After summing over \(O_{A,L}(R^2)\) roots and multiplying by \(a_R^2/C_R\asymp R^{-10}h^{-3}\), the two contributions are respectively \(C_{A,L}\rho^{1/2}\) and \(C_{A,L}\sqrt{\delta_R}\rho^{-1/4}\). The inherited lower bound \(\delta_R\ge cR^{-3/2}\) absorbs the lattice cutoff when \(\rho=\max\{R^{-1},\delta_R^{2/3}\}\). Thus both contributions are \(O_{A,L}(\delta_R^{1/3})\). The original bulk defect remains the defect in this estimate.

* **Absolute kernel translation, (48).** For lateral separation at most \(2d\), the selected envelope bounds each row sum of the two covariances by \(ChR^{3/2}d^{1/2}\). At larger separation, each point on the normal telescoping path stays at distance comparable to that lateral separation. The native additive-gradient estimate therefore gives a row sum bounded by
    \[
    C d\,hR^{3/2}\sum_{r>2d}r^{-3/2}
    \le C hR^{3/2}d^{1/2}.
    \]
    Multiplying by the \(O_L(R^2)\) possible first lateral coordinates proves (48). The nearest sites and onsite contribution fit the same bound because \(hR^{3/2}\ge c\) and \(d\ge1\). The calculation bounds absolute differences and does not assume a favorable sign for every covariance difference.

* **Smooth coefficient translation and the signed sum, (49)–(50).** Translation invariance in the original state moves the height displacement onto the fixed smooth source coefficients. Their difference is bounded by \(C d/R\) on one fixed enlarged source box. The original susceptibility comparison then gives the asserted potential difference \(C_{A,L}R^3h(d/R)\). This is a computation of the deterministic weights, not a change to the source mixture.

    With weights frozen at height \(s\), the spin-difference variance equals twice the corresponding weighted covariance-difference sum. Bounding the weights by \(CR^3h\) and using (48) gives \(CR^{10}h^3(d/R)^{1/2}\). The remaining coefficient-error variance is at most \(CR^{10}h^3(d/R)^2\). The elementary variance bound for their sum proves (49), since \(d\le R\). Matched lateral coordinates are essential to this decomposition.

    Contracting the two-hit identity with the signed difference of plane indicators gives exactly \(2E[A_{u_R}A_{v_R}]\) for the leading term. Cauchy–Schwarz and (49) control its absolute value. The remainder cannot be discarded merely from its entrywise sign, because this contraction has signed coefficients; its absolute value is instead bounded by the positive union sum in (47). The factor \(a_R^2/C_R\) cancels \(R^{10}h^3\), proving (50). The case \(s=t\) is identically zero. This calculation requires the smooth source average and makes no uniform fixed-endpoint assertion.

* **Finite-box passage and whole-plane scope, (51)–(52).** At fixed source scale, patches and source supports are finite. The earlier finite-count convergence and localization pass the actual component law, hence all bounded patch-count products, under the finite endpoint mixture. Its weights and positive normalizer converge through original spin moments. Formula (45) then defines the limiting remainder and passes both its sign and quartic bound. The translation and gradient estimates are applied only in the resulting original state. No finite-box translation invariance or punctured-graph gradient estimate is assumed.

    On the single event \(C_x\subset\Lambda_{LR}\), both whole-plane counts equal the corresponding patch counts. Its complement has probability at most \(C/L\), uniformly before source averaging. Chebyshev applied to (50) proves (51); the same argument with a non-strict threshold proves the stated transport-event bound at \(b-\varepsilon>0\). For fixed \(L\), the constants are uniform over all allowed heights. Taking the selected branch limit with \(\delta_R\to0\), then shrinking \(\eta\), and finally increasing \(L\), proves (52). This is a supremum of pairwise probabilities, with no union bound over all heights hidden in the argument.

The new result controls finite-patch differences in mean square and whole-plane differences in probability, under the unchanged source-averaged full-current law. Localization alone does not control second moments of the rare escaping component. The final statement correctly avoids a whole-plane mean-square bound, simultaneous uniform control over all heights, exclusion of a zero atom, reciprocal-contact uniform integrability, and non-Gaussianity. All claims in (43)–(52) pass within the stated source, scale, and limit restrictions.
