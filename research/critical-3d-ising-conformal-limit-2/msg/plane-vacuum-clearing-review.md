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
