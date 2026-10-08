# Independent cavity compensation review

Review date: 2026-10-08. **Pass:** the complete frozen [cavity compensation source](cavity-retained-compensation.md), including (CV1)–(CV27), has no mathematical or scope defect found in this audit. No correction was requested. The result is an unconditional refinement of the signed compensation cap, with an original-law query bound for its linear part. The off-edge and matrix formulas remain interfaces; they do not establish an upper fraction of the actual entropy term or a positive continuum fourth deficit.

## Independence and audited source

Lacia performed this audit as a fresh nonparticipant after the source was frozen. Lacia did not develop the source, propose its formulas, edit its proof, or participate in its pre-freeze checks. The complete actual source file was read, and its SHA-256 matched the supplied freeze identifier:

    1eb52d8bc8aee96dc6eb1313919371a22f8be95b8494a104871c0bfafdb43984

The accepted interfaces inspected were the [retained-compensation theorem](../work/retained-cost-compensation.md), [prediction deletion bound](../work/boundary-prediction-deletion.md), [prediction screen](../work/boundary-prediction-screen.md), [clock response identity](../work/spatial-energy-response.md#clock-proof), [normalized clock comparison and replica identity](../work/signed-energy-product.md#normalized-clock-comparison), [critical stopping-entropy passage](../work/stopping-core-cost.md#actual-critical-stopping-entropy), [score and refund identity](../work/queried-edge-cost-refund.md#entropy-floor-and-refund), [local vacuum scalar](../work/local-vacuum-entropy.md#critical-local-scalar), and [original staircase conversion](../work/query-retained-cost.md#original-staircase-and-whole-correction). These accepted results were checked at the interfaces used here; this review does not claim a fresh audit of their entire dependency chains.

Only this new review file was written. The source, canonical proof, navigation, and peer files were not edited. No commit, numerical experiment, old proof execution, or verifier rerun was performed. No additional agent participated in this audit.

## Baseline and exact cavity response

**(CV1) passes.** The baseline full mean is the homogeneous \(v_c\), queried edges have deleted mean zero, and the exact split is \(\mathcal M_0=v_cN+\mathcal M_0^{\rm ret}\). The exposed degree satisfies \(0\le T\le2N\le2|W|\), including when the record contains queried zero residues. All thermal profiles \(m_e,\epsilon_e\) refer to the full background and are independent of the record. The accepted mean comparison gives the stated nonnegative losses and homogeneous modulus bound. It does not give monotonicity of the loss difference in cooling, and the source does not assume that stronger claim.

**(CV2)–(CV5) pass.** Squaring the single-edge even-subgraph polynomial gives a binomial degree with two trials and success parameter \(v/2\). Its tilted mean is exactly

\[
b_u(v)=\frac{ve^{-u}}{1-v/2+(v/2)e^{-u}}.
\]

For a retained edge, the cavity expression \(2tg/(1+tg)\) is increasing in both \(t\) and the cavity correlation \(g\). Cooling the other edges decreases \(g\) by GKS, yielding (CV3). At a queried edge its deleted mean and the argument of \(b_u\) are both zero. The finite-box argument uses that box's own baseline mean before the limit; no finite mean is compared directly with \(v_c\). The remainder \(r_e=b_u(v_c)-\nu_e(u)\) is consequently nonnegative and has precisely the stated additional-cooling interpretation for the full mean.

The restriction \(v\le v_c<1\) is used correctly. With \(x=e^{-u}\) and \(c=(1-x)/2\),

\[
1-cv\ge\frac{1+x}{2}\ge\sqrt x,
\qquad
b_u'(v)=\frac{x}{(1-cv)^2}\le1,
\qquad
b_u''(v)=\frac{2cx}{(1-cv)^3}\ge0.
\]

Thus \(s_u(v)=v-b_u(v)\) is increasing, \(b_u\) is convex, and \(b_u(v)\ge e^{-u}v\). These are separate statements about the scalar cavity function and the vacuum mean, with no covariance-monotonicity premise.

## Signed cap and affine comparison

**(CV6)–(CV8) pass.** For \(0\le z\le v_c\), the second branch of \(\widehat\eta_{e,u}\) is nonnegative because \(m_e(u)\ge s_u(v_c)\ge s_u(v_c-z)\), and its derivative is \(1-b_u'(v_c-z)\ge0\). Taking its minimum with \(z\) preserves monotonicity. At \(z=0\) the minimum is zero; at \(z=v_c\) it is \(m_e(u)\). Combining the cavity lower bound on \(\ell_e(u,F)\) with \(\ell_e(u,F)\ge0\) gives the first inequality in (CV7) with the displayed direction. Subtracting a nonnegative \(s_u(v_c-z)\) gives the second inequality. Summation and time integration give (CV8). The actual left side is signed and can be negative. On every queried edge it equals \(\epsilon_e\), as does the cavity cap.

**(CV9)–(CV11) pass.** For \(p_c=v_c/2\), differentiation gives

\[
b_u(v_c)=-2\partial_u\log(1-p_c+p_ce^{-u}),
\]

so the sign and factor in

\[
d_c(\tau)=v_c+\frac2\tau\log(1-p_c+p_ce^{-\tau})
\]

are correct. For finite \(\tau>0\), the averaged decrease is strictly between zero and \(v_c\); hence \(0<\alpha_\tau<1\). The lower bound \(b_u(v_c)\ge e^{-u}v_c\) gives \(\alpha_\tau\le A_\tau\le\tau/2\). The remainder \(\rho_e=\epsilon_e-d_c\) is nonnegative by (CV4).

Convexity gives the secant inequality \(b_u(v_c-z)\le(1-z/v_c)b_u(v_c)\). With \(\alpha(u)=s_u(v_c)/v_c\), this yields the pointwise upper branch \(\alpha(u)z+r_e(u)\). Its clipped time average is at most

\[
\min\left\{z,\frac1\tau\int_0^\tau[\alpha(u)z+r_e(u)]\,du\right\}
=\min\{z,\alpha_\tau z+\rho_e\}.
\]

This step uses concavity only of \(y\mapsto\min\{z,y\}\) for a fixed \(z\). It never uses concavity of the exact cavity envelope as a function of the loss. Such concavity is unavailable in general: when \(r_e(u)=0\), its second branch can have positive curvature \(b_u''(v_c-z)\). No Jensen step is applied to \(\widehat\eta\) or \(\widehat\psi\) at a random baseline loss, and no mean loss is substituted inside those functions. Finally, \(\alpha_\tau z+\rho_e\le\epsilon_e\) proves the upper comparison in (CV11). The value at \(v_c\) is exactly \(\epsilon_e\le v_c\).

**(CV12)–(CV15) pass.** Summing (CV11) gives (CV12), and separating queried edges gives (CV13). Their queried contribution remains exactly \(\sum_{e\in F\cap W}\epsilon_e\), since \(\rho_e\le(1-\alpha_\tau)v_c\). The accepted original-law score identity gives

\[
\mathbb E_{\zeta_0}\mathcal M_0
=\mathbb E_{\zeta_0}T-\delta_0
\le2\mathbb E_{\zeta_0}N,
\qquad
\alpha_\tau\mathbb E_{\zeta_0}\mathcal M_0
\le\tau\mathbb E_{\zeta_0}N.
\]

This controls the linear term without a hypothesis on the record and without changing its law. Enlarging the remaining clip gives the second line of (CV14). The source correctly notes that this enlarged line need not improve the full affine cap numerically. The exact identity \(\sum_e\epsilon_e=B_0^W(\tau)/\tau\) gives (CV15) by subtracting \(|W|d_c(\tau)\). No estimate of the remaining clipped sum relative to actual \(S\) follows from that identity alone.

## Observer and entropy certificate

**(CV16)–(CV19) pass.** The accepted edgewise deletion and distance estimates bound the actual baseline loss by the displayed \(z_e^D\) and \(z_e^{\rm dist}\), with the same baseline critical prediction kernel and the same finite enclosing sets. Capping either upper bound at \(v_c\) is valid. Every queried edge meets every admissible enclosure and has distance zero from \(U\). The distance expression then equals \(v_c\), since \(24a_cK_*\ge v_c\). The empty-record convention is compatible with identically zero losses.

For increasing nonnegative \(h_e\), applying its edgewise comparison before the sum, infimum, and outer minimum proves (CV17). The same operations preserve the pointwise ordering \(\widehat\psi\le\varphi\le\min\{z,\epsilon_e\}\), proving (CV18). The separate comparison \(\widehat\psi\le\psi\) also survives. Each queried summand is the same \(\epsilon_e\) for all four observers, independently of the enclosure; the common contribution therefore survives the infimum and minimum exactly. The inherited retained-observer and full-background bounds in (CV19) follow from the accepted averaged-cap observer. Replacing \(\rho_e\) by \(\epsilon_c-d_c\ge\rho_e\) gives the stated uniform version, still bounded by \(\min\{z,\epsilon_c\}\). No cooled-background comparison of prediction kernels is invoked.

**(CV20) passes.** The unchanged identity is \(\delta_0=S-\mathbb E_{\zeta_0}\mathcal C_\tau\), where \(S=[L+D_{\rm KL}(\zeta_0\Vert\zeta_\tau)]/\tau\) is the actual entropy term. Combining this equality with the observer upper bound and the independent fact \(\delta_0\ge0\) gives the first positive part; the observer ordering gives the second in the displayed direction. The cooled law occurs only in its prescribed role in the entropy, not as a replacement for the averaging law. The inherited saving from the former retained observer is valid, but does not establish positivity of either bracket or an upper fraction of \(S\) for the remaining correction.

## Off-edge differential interface

**(CV21)–(CV22) pass.** At each fixed \(u\), the deleted spin couplings are no larger than the full cooled couplings. The two positive clock-character increments \(\Delta c_\pm=c_\pm(G_u)-c_\pm(H_u)\) are nonnegative. The exact replica identities therefore imply

\[
|C_G-C_H|=|\Delta c_--\Delta c_+|
\le\Delta c_-+\Delta c_+=P_G-P_H.
\]

The coefficient is one. The accepted identity permits arbitrary pair probes, shared endpoints, and repeated labels. This controls the absolute difference of covariances; it does not assert that energy covariance is monotone or that \(C_G-C_H\ge0\). Mean monotonicity used earlier is not used as a substitute for this clock argument.

**(CV23) passes.** Differentiation with respect to the common cooling parameter is minus the covariance with the window degree. For distinct retained edges, the vacuum degree covariance is \(2a(u)^2C\), whereas the single-edge binomial law gives diagonal variance \(\nu(1-\nu/2)\). The difference of the two diagonal variances is

\[
[\nu_e-\nu_e^F]\left[1-\frac{\nu_e+\nu_e^F}{2}\right]
=\kappa_e\ell_e.
\]

The bounds \(0\le\nu_e^F\le\nu_e\le v_c<1\) give \(\kappa_e\in[1-v_c,1]\). For \(f\in Q\), the deleted degree is identically zero, so its derivative contribution is the full \(C_G(e,f;u)\). A spin energy probe across that deleted interaction can still have nonzero covariance in \(H_u\). The source correctly keeps this queried term separate and does not replace it by \(C_G-C_H\).

**(CV24) passes.** GKS makes the queried \(C_G\) nonnegative, and (CV22) bounds the retained covariance differences by \(\Gamma\). Consequently

\[
\ell'_e+\ell_e\ge-2a(u)^2\mathcal B_e.
\]

Multiplication by \(e^u\) and integration give

\[
\ell_e(u)\ge e^{-u}\ell_e(0)
-2\int_0^u e^{-(u-v)}a(v)^2\mathcal B_e(v,F)\,dv.
\]

Averaging in \(u\in[0,\tau]\) produces exactly the kernel \(k_\tau(v)=[1-e^{-(\tau-v)}]/\tau\), with \(\int_0^\tau k_\tau=A_\tau\). Adding the exact queried contribution gives (CV24), including its factor two. All integrations concern a fixed record; no positive-time record average is introduced.

## Matrix comparison and trace factor

**(CV25) passes.** For an arbitrary pair probe \(xy\), differentiation of \(D=G_u-H_u\) gives retained terms \(-a(u)(C_G-C_H)\) and queried terms \(-a(u)C_G\le0\). Dropping the latter in an upper bound is valid. Expanding each retained two-product difference gives, with \(f=zw\),

\[
\Gamma_{xy,f}
\le G(x,z)D(y,w)+D(x,z)G(y,w)
+G(x,w)D(y,z)+D(x,w)G(y,z).
\]

Summing over the unordered edges of \(W\) with symmetric adjacency \(A\) is precisely \((GAD+DAG)_{xy}\). The replacement \(a(u)\le a_c\) and domination \(G_u\le G\) have the correct direction. The linear map \(X\mapsto a_c(GAX+XAG)\) preserves the entrywise nonnegative cone. Variation of constants therefore gives \(D(u)\le E_uD(0)E_u^{\mathsf T}\), with \(E_u=\exp(a_cuGA)\). This proof does not require \(GA\) to be symmetric or \(D\) to be positive semidefinite.

**(CV26) passes, including the factor \(1/2\).** For any symmetric propagator matrix \(X\), each unoriented interaction edge appears twice in \(A\), and direct expansion gives

\[
\sum_{e,f\in W}P_X(e,f)=\frac12\operatorname{Tr}(AXAX).
\]

The edge-pair sum is ordered in \(e,f\). Substituting \(H_u=G_u-D\) and using cyclicity of trace gives exactly

\[
\frac12\operatorname{Tr}(AG_uAG_u-AH_uAH_u)
=\operatorname{Tr}(AG_uAD)-\frac12\operatorname{Tr}(ADAD).
\]

All entries of \(A,G_u,D\) are nonnegative. Thus the subtracted trace is nonnegative by its entrywise expansion, even though \(D\) need not be positive semidefinite. The remaining trace is monotone in each nonnegative entry, allowing \(G_u\le G\) and (CV25) to yield the final inequality. Nonnegativity of each \(\Gamma_{ef}\) permits enlargement from distinct retained pairs to all ordered pairs, including the diagonal.

**(CV27) passes.** The energy covariance bound gives \(C_G(e,f;u)\le P_c(e,f)\), so summing first over \(e\in K\) and then \(f\in Q\) gives at most \(J_WN\). The replacements \(a(u)^2\le a_c^2\) and \(\int k_\tau=A_\tau\) produce exactly the final queried allowance \(2a_c^2A_\tau J_WN\). The trace term is linear in \(D(0,F)\), and all other matrices are deterministic. Replacing this matrix by its original-law mean inside the trace is therefore an exact finite-dimensional expectation operation, not a Jensen estimate.

## Critical passage and staircase limitation

The fixed-\(R\) passage is valid for the full source. At fixed finite \(W,F,\tau\), deleting \(F\) and cooling \(W\) are bounded local spin tilts of the prescribed critical state. The cavity quantities, pair correlations, energy covariances, and their displayed finite-window derivatives are finite local-spin expressions. Their finite free-box limits preserve the comparisons. The single-edge formula uses continuity after the baseline mean converges. No infinite vacuum-flow law is constructed.

At fixed \(R,W,\tau\), \(N,T,\mathcal M_0,\mathcal C_\tau\) and all cap observers have uniform bounds depending only on the fixed window and parameter. The covariance sums have finitely many terms bounded independently of \(F\). The finite matrix \(D\) has entries in \([0,1]\), and \(E_u\) is deterministic and bounded on the fixed integration interval. Thus the accepted total-variation record convergence and bounded convergence suffice for every original-law average and integral here, without a moment of the full \(|F|\). If the policy has an independent seed, its same seed law and fixed record map are retained. The four source profiles, endpoint weights, normalization, original cooling window, complete policy, and queried zeros are unchanged throughout.

For the original diameter-\(O(R)\) window, the inverse-distance propagator bound gives a product kernel bounded by \(C(1+d(e,f))^{-2}\). Three-dimensional shell counting yields \(J_W\le CR\); the single propagator sum and bounded lattice degree give \(\|GA\|_\infty\le CR^2\). The matrix evolution consequently has the stated coarse exponential envelope \(\exp(CuR^2)\), and the queried allowance is at most \(C\tau R\,\mathbb E_{\zeta_0}N\).

The unchanged staircase satisfies \(n_R\le\lfloor R\rfloor\), hence \(s_R\ge\beta_c/(2R)\). Since

\[
s_R=\int_0^{\tau_R}a(u)\,du\le a_c\tau_R,
\]

the stated lower bound \(\tau_R\ge\beta_c/(2a_cR)\) is correct. In particular, the available upper coefficient \(C\tau_RR\) is not forced to tend to zero, and the coarse exponential estimate does not approach a small perturbation bound at that staircase. This is a limitation of these upper estimates. Neither the lower bound on \(\tau_R\) nor the upper bounds on \(J_W\) and \(\|GA\|_\infty\) give a lower bound on the actual queried interaction term, actual trace, signed compensation, or its error. No vanishing source-scale allowance, useful upper fraction of actual \(S\), positive compensated bracket, or nonzero continuum fourth deficit is inferred.

The complete frozen source passes within this stated scope. This review does not cover any later source edit or canonical consolidation.

## Final-file provenance addendum

Addendum date: 2026-10-08. **Pass:** the final [source](cavity-retained-compensation.md) has only the reported provenance and review-status change. Its SHA-256 is:

    0352f12fa3419133c7e5351ad4f34a38620cc400d36c8f3689e2ce007962a87a

Lacia read the actual final status paragraph and reconstructed the frozen file in memory by removing the newly added provenance paragraph and restoring the exact former pending-audit sentence. The reconstructed SHA-256 is exactly the audited freeze identifier:

    1eb52d8bc8aee96dc6eb1313919371a22f8be95b8494a104871c0bfafdb43984

The resulting exact diff removes only the sentence stating that the source awaits a fresh audit and adds one paragraph identifying the reported development contributions and completed review. All preceding text, every equation (CV1)–(CV27), and the mathematical scope sentences are byte-identical to the audited source.

The new paragraph distinguishes the hub and thermodynamic-limit development checks, and the research lead's single-edge cavity comparison and accepted clock-interface contribution, from this fresh nonparticipating audit. Those credits agree with the contribution history supplied for this addendum and do not identify a developer as the independent reviewer. The relative review link resolves to this actual file. Its stated pass of (CV1)–(CV27), listed checks, and absence of a required mathematical correction agree with the completed review above. The final status makes no stronger theorem or positivity claim.

Only this addendum was appended to the review. No source, canonical, navigation, or peer file was edited; no commit, numerical experiment, old proof execution, or verifier rerun was performed. The read-only reconstruction and hash comparison checked correspondence, not a new mathematical proof. This addendum covers the final source hash above and no later source revision or canonical consolidation.

## Canonical correspondence addendum

Addendum date: 2026-10-08. **Pass:** the complete canonical proof and both exact pointer changes correspond to the independently audited source, with no mathematical correction required. Lacia remained a nonparticipant in the promotion: the author completed and froze the three-file packet before this correspondence audit began. Only this addendum was appended to the existing review; the earlier review and provenance addendum are preserved.

The actual files read and hashes verified were:

| File | SHA-256 |
| --- | --- |
| [Canonical cavity proof](../work/cavity-retained-compensation.md) | f1d65f63a114d9b2777215b7db6bb20779d9c11668b985482b58bb7d2990406a |
| [Existing retained-compensation theorem](../work/retained-cost-compensation.md) | 9eb8729056dadb283b62e12e5afac430192ae27a7e2f6d437ca39f6e6fc0e145 |
| [Cavity source with canonical backlink](cavity-retained-compensation.md) | 44b0058cb804d367c46813012a8a5124e958c3562deb564b3cd19b9ddd4e9de0 |

The entire canonical file was read, including its proof-status and provenance paragraph. Its body through the mathematical scope sentences is byte-identical to the source after replacing the source's work-directory link prefix with the corresponding work-relative links. Every tag from (CV1) through (CV27) occurs exactly once and in the same order, with the complete equations and intervening proof preserved. The canonical provenance paragraph is the only further substitution.

The source's current mathematical body was tied back to the previously audited final file by reversing exactly its new provenance-tense sentence and removing exactly its appended canonical backlink paragraph. The reconstructed file has SHA-256 0352f12fa3419133c7e5351ad4f34a38620cc400d36c8f3689e2ce007962a87a, matching the preceding provenance addendum. Its earlier correspondence to the original freeze is already recorded above. Thus this audit did not substitute an unaudited current source for the independently checked proof.

The canonical version preserves the exact cavity formula and \(v_c<1\) derivative restriction, the signed cap, affine comparison, actual query contribution, original-law score, baseline observers, and entropy identity. It retains the absence of a Jensen step in the nonconcave exact envelope, the absence of positive-time record-law substitution, and the separate role of mean monotonicity and the clock bound on covariance differences. The diagonal degree variance, queried-\(f\) separation, integrating factor, trace coefficient, entrywise matrix comparison, fixed-\(R\) local-spin and record-law passages, and unchanged staircase limitation are all carried over without mathematical change. Its stated off-edge interfaces remain distinct from a completed source-scale upper budget.

The actual Git diff of the retained-compensation theorem contains exactly one added paragraph in its final scope section. Removing that paragraph reproduces the previous tracked file byte for byte. Its new link resolves to the submitted canonical cavity proof. The paragraph correctly says that the refinement sharpens the cap and baseline observers and bounds the mean linear compensation term by \(\tau\mathbb E_{\zeta_0}N\). The precise supported estimate is

\[
\alpha_\tau\mathbb E_{\zeta_0}\mathcal M_0
\le2\alpha_\tau\mathbb E_{\zeta_0}N
\le\tau\mathbb E_{\zeta_0}N.
\]

The remaining clipped \(\rho_e\) sum in (CV14) is not included in that linear-term bound. The pointer does not claim that the entire compensation is at most \(\tau\mathbb E N\), that the remaining correction is an upper fraction of actual \(S\), or that the entropy bracket is positive; its final clause explicitly keeps the remaining budget open. No existing equation, constant, old review statement, or other prose in that theorem was changed.

The exact source diff against the previously audited final file contains only the reported tense clarification and the added canonical backlink paragraph. The clarified sentence refers its no-canonical-edit statement specifically to source development and review, so it is consistent with the later authorized promotion. The appended paragraph accurately describes the full promotion, retained equations and scope, destination-relative links, and single new pointer in the earlier theorem. Its submission wording does not assert a canonical audit before this addendum.

All eight canonical relative links, including their supplied heading anchors, resolve to the intended accepted interface, source, or review. All eight source-relative links and supplied anchors also resolve. The canonical source and review links preserve the reported development credits, distinguish them from the independent reviewer, and accurately reference the earlier source pass and provenance addendum. This audit makes no additional attribution or novelty claim.

No source, canonical proof, navigation, peer file, or previous review was edited by this reviewer. No commit, numerical experiment, old proof execution, or verifier rerun was performed. The read-only hash, text, tag, diff, and link checks establish correspondence for the three frozen hashes above; later edits require their own scoped check.

## Final canonical status addendum

Addendum date: 2026-10-08. **Pass:** the final source and canonical proof differ from the preceding audited packet only in the two reported audit-status updates. The retained-compensation pointer file is unchanged. The final verified hashes are:

| File | SHA-256 |
| --- | --- |
| [Canonical cavity proof](../work/cavity-retained-compensation.md) | ea9f2e3d8271b9884ebdfd2c067ab753bf002716bca514ff20c0793d17332e6c |
| [Existing retained-compensation theorem](../work/retained-cost-compensation.md) | 9eb8729056dadb283b62e12e5afac430192ae27a7e2f6d437ca39f6e6fc0e145 |
| [Final cavity source](cavity-retained-compensation.md) | 4a4acbe466f60e3eace7183c7b721ba56b0d4e467cc64f1c86042ec4bc6d876a |

Lacia read both actual final provenance paragraphs and reconstructed the preceding audited files in memory. Replacing the source's new completed-audit sentence with its exact former pending-audit sentence reproduces SHA-256 44b0058cb804d367c46813012a8a5124e958c3562deb564b3cd19b9ddd4e9de0. Removing the canonical paragraph's one added audit-link sentence reproduces SHA-256 f1d65f63a114d9b2777215b7db6bb20779d9c11668b985482b58bb7d2990406a. The exact diffs contain no other change. All mathematical text, equations, assumptions, scope statements, development credits, and the previously audited narrow pointer therefore remain unchanged.

Both new relative links resolve to this review's existing canonical correspondence addendum. Their claims that the full transfer, source backlink, and exact single-pointer diff passed agree with that completed audit. The source's no-correction statement also agrees with the review. Neither update enlarges the mathematical result or changes the limitation on the remaining upper budget relative to actual \(S\).

This final check remained independent of the author edits. Only this addendum was appended; all earlier review text was preserved. No source, canonical, pointer, navigation, or peer file was edited by Lacia, and no commit, numerical experiment, old proof execution, or verifier rerun was performed. This pass covers the final hashes displayed above.
