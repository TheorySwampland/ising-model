# Review of native and augmented collision

Date: 2026-10-06. Reviewer: Lacia, independent native-geometry audit. Workspace baseline: 21bd629287e7ef777958af2a2f084d1c5c1f38ec. **Verdict: pass.** Lacia read the complete [native and augmented collision proof](native-augmented-collision.md), equations (1)–(23), the complete pinned [native-hole proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-controlled-native-hole-neutrality.md), its [adoption review](native-hole-adoption-review.md), and the relevant accepted decoration and boundary proofs.

The new finite theorem compares one original native component with one independent full-domain augmented component. The exact total-variation identity, improved native mass bound, endpoint logarithmic bound, and reoptimized boundary exponent all pass. No substantive correction is required, and no comparison of two augmented components is inferred.

## Source law and record ratio

The mixed fourth defect in (3) has the correct normalization \(2V_wV_v\). Its switching representation uses the two independent original endpoint laws, including repeated marks. The first complete native record retains its original law \(Q_w\); no surviving-variance bias is introduced.

For a fixed record with vertex set \(S\), the first exterior current is sourceless on \(D=H\setminus S\), and its crossing counts are independent even counts. The internal odd graph already connects all of \(S\), so the physical conditional meeting probability depends only on \(S\). On nonmeeting, the second source pair can be switched into the first current using only \(D\)-edges. The current weights, endpoint coefficients, and crossing counts are preserved, while the source normalizer changes from \(V_v\) to \(V_D\). The exact prefactor is therefore \(1-\ell=V_D/V_v\).

The complete augmented record retains both marked endpoints and both internal integer currents. In its raw weight, the endpoint correlation cancels the sourced-current correlation denominator. Consequently its only source-variance factor is \(1/V_D\) or \(1/V_v\), as displayed in (5). The two exterior current partitions give
\[
A_H(R)=(1-\ell)A_D(R)a_S(K)^2.
\]
The mixed \(D/H\) inside-record law has one factor \(a_S(K)\). Records whose marks lie in \(S\) belong to the full-domain escaping mass; they are not removed from \(A_H\).

The stronger inequality \(a_S\le b_S\) needs the even-partition comparison, rather than just current-partition log-supermodularity. For vertex insertion, the even-partition ratio is a sum of nonnegative edge monomials times old even-spin correlations. Domain enlargement increases each old correlation by GKS and adds nonnegative terms. This proves the required vertex log-supermodularity. For disjoint \(S,K\), the quotient of hyperbolic factors in
\[
\frac{Z_H Z_{H\setminus(S\cup K)}}{Z_{H\setminus S}Z_{H\setminus K}}
\]
is exactly the product of \(\cosh K_e\) over edges joining \(S\) to \(K\). Thus
\[
a_S(K)=\frac{b_S(K)}{R_{\rm ev}(S,K)},
\qquad R_{\rm ev}(S,K)\ge1,
\]
with no missing crossing factor. This proves \(0<a_S\le b_S\le1\), including zero-coupling edges.

## Collision and total variation

For a mixed component \(K\) that stays in \(D\), the additional even first-current crossing counts avoid \(S\) with probability \(b_S(K)\). The two exact identities are therefore
\[
1-\rho=(1-\ell)E_{A_D}(a_Sb_S),
\qquad
1-h=(1-\ell)E_{A_D}a_S^2.
\]
They retain the actual restricted source weights and all even crossing counts. They do not assert that switching identifies the laws on meeting configurations.

The inequality \(a_S\le b_S\) gives \(h\ge\rho\). The inequalities \(b_S\le1\) and \(Ea_S^2\ge(Ea_S)^2\) give
\[
1-h\ge\frac{(1-\rho)^2}{1-\ell}.
\]
This proves the complete conditional bound (9). Averaging and using \(E\rho^2\ge(E\rho)^2\) gives
\[
\delta_{w,v}\le\theta_{w,v}^{\rm na}
\le2\delta_{w,v}-\delta_{w,v}^2.
\]
Weighted Cauchy–Schwarz gives the sharper mean-loss denominator in (10). On \(\ell=1\), one also has \(\rho=1\), so defining that integrand to be zero is correct.

Inside \(D\), the full-domain record density is at most the deleted-domain density. Outside \(D\), only the full-domain law has mass. Hence, with the stated supremum-over-events convention, their conditional total variation is exactly \(h(S)\). Keeping the same first record in both experiments gives the exact joint identity (11). The full-domain augmented record in that experiment is independent of the first native record.

If \(V_D=0\), nonnegativity and the diagonal covariance \(G_D(x,x)=1\) show that every positive \(v\)-source coefficient lies in \(S\). Every full-domain marked component then hits \(S\). The cemetery convention gives \(\ell=\rho=h=1\) and conditional total variation one, so this branch is fully covered.

## Critical passage

The proof fixes the finite sources before free-volume exhaustion. The adopted full-component theorem supplies finiteness and complete-record total-variation convergence. For each fixed finite hole and each feasible fixed source pair, the conditioning event that all incident counts vanish has a positive outer-volume-uniform lower bound. A fixed positive-coupling path in \(D\) gives the source-correlation part of that bound; repeated marks use the empty path. Infeasible pairs have zero raw source weight.

Conditioning both currents constructs the selected \(D/D\) augmented law. The complete-record argument appends the finitely many conditioned counts, uses local current convergence and factorial tails for point probabilities, and uses finiteness for total mass one. Discrete Scheffé therefore gives the needed total variation. This does not assume total-variation convergence from weak convergence alone.

For each fixed first record, the conditional comparisons pass. Their boundedness and the countable first-record law justify integration. The selected \(V_D\) and the original finite-spin mixed defect also converge. This establishes the claimed critical versions of the conditional inequalities, exact joint total variation, and mean-loss refinement. No conditioning bound uniform over growing holes or uniqueness of arbitrary punctured Gibbs states is required.

## Native mass and endpoint

For the unchanged smooth source, the two-sided power bounds give \(V\asymp N^3\chi\) and \(F_x\asymp\chi\) throughout the fixed observation box. The exact full augmented visit probability is therefore at least \(c_LN^{-p}\). Independence of the native and fresh augmented records gives
\[
EX\ge c_LN^{-p}m_N.
\]
The native two-visit probability is bounded by the augmented two-visit probability of its own corresponding augmentation. Applying the same-domain upper bound to the two independent factors in \(EX^2\), including coincident query sites, gives
\[
EX^2\le C_LN^{3-2p}B_N.
\]
Together with \(P(X>0)\le2\delta_N\), Cauchy–Schwarz yields exactly
\[
m_N\le C_L\sqrt{\delta_NN^3B_N}.
\]
This is \(C_L\sqrt{\delta_N}\chi\) for \(1<p<3/2\), and \(C_L\sqrt{\delta_N\log(2+N)}\chi\) at the endpoint.

The cited [localized decoration quantile](native-decoration-capacity.md), equation (9c), does put the whole native component inside one fixed larger box with fixed positive probability, while giving size at least \(c\chi/B_N\). Thus it implies the mean lower bound used here. Combining the two bounds gives \(N^{-2(3-2p)}\) below the endpoint and \([\log(2+N)]^{-3}\) at the endpoint. The latter uses its own logarithmic calculation and does not take a limit of constants in \(p\).

## Boundary exponent

The [existing boundary certificate](native-boundary-interaction.md) retains the actual deleted covariance. Its potential quantile and filling inequality remain applicable; the improved mass bound supplies the required small mass ratio for a fixed sufficiently small defect threshold.

With \(\alpha=(3-2p)/(3-p)\) and \(\gamma=p/(3-2p)\), the new mass bound permits the deterministic cutoff
\[
R=N\delta_N^{1/(3-p)}.
\]
The inherited pinned-GHS lower bound ensures \(R\gtrsim N^{(3-2p)/(3-p)}\to\infty\), while \(\delta_N\le1\) ensures \(R\le N\). Thus the near-energy estimate is valid for all sufficiently large \(N\). Markov's inequality and the potential event give a common event of fixed positive probability on which
\[
|S|\le C\sqrt{\delta_N}\chi,\qquad
E_\partial\le C\chi B\delta_N^\alpha.
\]
Both terms in the near/far split have exactly this order. Filling then gives \(P(S)\ge c\chi\delta_N^{-\gamma/2}\), and hence
\[
\mathcal C_D\ge c\frac{\chi}{B}\delta_N^{-(\gamma+\alpha)}.
\]
Using the physical certificate and \(V\asymp N^3\chi\) proves
\[
\delta_N^{1+\gamma+\alpha}\ge cN^{-(6-2p)},
\qquad
r_*(p)=\frac{6-2p}{1+\gamma+\alpha}
=\frac{2(3-2p)(3-p)^2}{5p^2-18p+18}.
\]
The finite-exhaustion passage uses the concrete quotient \(P^2/E_\partial\) on finitely many localized sets. It does not interchange an unbounded supremum with a limit. The large-defect branch is handled by reducing the constant, and retaining the pinned-GHS estimate gives the minimum with \(p\) in (2).

The new exponent is strictly smaller than the former boundary exponent. It is also smaller than \(2(3-2p)\), since the relevant denominator exceeds \((3-p)^2\) by \((2p-3)^2\). Every fixed strict-branch exponent remains positive. Thus the proof improves the quantitative obstruction without establishing a positive limiting collision probability or any part of the claimed non-Gaussian conformal limit.

This review used the exact finite identities and analytic bounds. No finite enumeration or numerical fit was used as proof, no peer file was edited, and the completed rooted-thermal proof was left unchanged.
