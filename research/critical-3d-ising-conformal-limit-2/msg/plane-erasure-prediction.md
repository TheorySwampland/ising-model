# Plane erasure prediction and the clearing correction

Date: 2026-10-07. This note bounds the actual spin-prediction correction in the independent-mark experiment of [plane-vacuum-clearing.md](plane-vacuum-clearing.md). On its selected critical scales, fixed positive block or smooth sources transfer a uniform positive fraction of the clearing loss to cross-block prediction at every strength. At small strength the relative correction tends to zero. The proof uses the original spin law and retains its exact posterior; it assumes neither a power exponent nor a Gaussian branch. The [independent review](plane-erasure-prediction-review.md) passes all sixteen numbered displays and the complete limit and scope statements.

## Finite source comparison

Let \(G_H(x,y)=\langle\sigma_x\sigma_y\rangle_H\) on a finite zero-field ferromagnetic Ising graph \(H\), and take a nonnegative source \(U=\sum_xw_x\sigma_x\). Let \(\Pi\subset H\) be nonempty and finite. Independently of the spins, reveal each vertex of \(\Pi\) with probability \(p\in[0,1]\). The observation is the complete record \((B,\sigma_B)\), including its random mask. Write

\[
F_z=\mathbb E_H[U\sigma_z],\qquad
A_U=\sum_{z\in\Pi}F_z^2,\qquad
\kappa_\Pi=\max_{z\in\Pi}\sum_{\substack{v\in\Pi\\v\ne z}}G_H(z,v).
\tag{1}
\]

For a deterministic observed set \(B\), use the exact quantities inherited from [current-hit-prediction.md, (12)–(15)](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md#nonnegative-linear-target-and-union):

\[
P_U(B)=\mathbb E_H[\mathbb E_H(U\mid\sigma_B)^2],\qquad
H_U(B)=w^{\mathsf T}\bigl(G_H-\mathbb E_H^{0,0}G_{D(B)}\bigr)w,
\qquad S_U(B)=H_U(B)-P_U(B)\ge0.
\tag{2}
\]

Here \(D(B)\) is obtained by clearing every component of two independent full sourceless currents that touches \(B\), as in the companion note; missing source coefficients are zeroed. The current expectation defining \(H_U(B)\) is separate from the actual spin observation defining \(P_U(B)\). A bar denotes averaging over the independent mask, for example \(\overline P_U=\mathbb E_B P_U(B)\). The inverse-partition remainder in the inherited identity is retained in \(S_U\); it is not set to zero.

The finite comparison is

\[
\boxed{
\frac{pA_U}{1+p\kappa_\Pi}
\le\overline P_U\le\overline H_U\le pA_U,
\qquad
0\le\overline S_U
\le\frac{p\kappa_\Pi}{1+p\kappa_\Pi}\,\overline H_U
\le\frac{p^2\kappa_\Pi A_U}{1+p\kappa_\Pi}.
}
\tag{3}
\]

In particular, \(\overline P_U\ge\overline H_U/(1+p\kappa_\Pi)\). All statements concern averages of masses; no bound on a random ratio or on every realized mask is asserted.

To prove the new lower bound, use the actual record-measurable variable

\[
T=\sum_{z\in\Pi}\mathbf1_{\{z\in B\}}F_z\sigma_z.
\]

Its exact mixed moment and second moment satisfy

\[
\mathbb E[UT]=pA_U,
\qquad
\mathbb E[T^2]
=pA_U+p^2\sum_{\substack{z,v\in\Pi\\z\ne v}}F_zF_vG_H(z,v)
\le pA_U(1+p\kappa_\Pi).
\tag{4}
\]

The last inequality follows from symmetry, nonnegative correlations, and \(2F_zF_v\le F_z^2+F_v^2\). Put \(X=\mathbb E[U\mid B,\sigma_B]\). Independence of the mask gives \(\mathbb E X^2=\overline P_U\), while record measurability gives \(\mathbb E XT=\mathbb E UT\). Cauchy–Schwarz proves the lower bound in (3). The inherited singleton identity \(H_U(\{z\})=F_z^2\) and current union bound give \(\overline H_U\le pA_U\). Combine this with \(P_U=H_U-S_U\), including entrywise nonnegativity of its original remainder, to obtain the rest of (3). If \(pA_U=0\), the nonnegative union bound makes all three averaged masses zero, so no division is needed.

## Cross-source remainder

Let \(U^\pm=\sum_xw_x^\pm\sigma_x\), where both coefficient arrays are nonnegative, and put \(U=U^++U^-\). Define

\[
P_{+-}(B)=\mathbb E_H\bigl[
\mathbb E_H(U^+\mid\sigma_B)\mathbb E_H(U^-\mid\sigma_B)\bigr],
\quad H_{+-}(B)=(w^+)^{\mathsf T}(G_H-\mathbb E^{0,0}G_{D(B)})w^-,
\quad S_{+-}(B)=H_{+-}(B)-P_{+-}(B).
\tag{5}
\]

The inherited remainder is entrywise nonnegative and symmetric. Therefore

\[
0\le S_{+-}(B)\le\tfrac12 S_U(B),
\qquad
\boxed{
\overline S_{+-}
\le\frac{p^2\kappa_\Pi A_U}{2(1+p\kappa_\Pi)}.
}
\tag{6}
\]

Indeed, \(S_U=S_{++}+S_{--}+2S_{+-}\), and every term is nonnegative for these source arrays. No positive-semidefinite assertion for the remainder matrix is used. In particular, a positive clearing lower bound can transfer to the cross predictor once it dominates the explicit error in (6).

## Selected critical scale

Use the critical free state and the selected radii \(R_j\) of the companion theorem. Its notation is

\[
\Pi_R=\{0\}\times[-R,R]^2,\quad
A_R^\pm=\pm3Re_1+\Lambda_R,\quad
a_R=\frac{R+1}{\chi_R},\quad
p_R(\lambda)=1-e^{-\lambda a_R},\quad
\delta_\lambda=c_*(1-e^{-b\lambda}).
\tag{7}
\]

Only vertices of the finite patch \(\Pi_R\) are marked. The companion's contact input is the peer [square-root plane-contact proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md): SQ14 provides \(h_j>0\) with \(\chi_R\asymp(R+1)^3h_j\), and SQ13 bounds the full plane row sum \(\chi^{\rm pl}_{2R}\). Since differences of points in \(\Pi_R\) stay within that plane patch, these give

\[
\kappa_{\Pi_R}\le C(R+1)^2h_j,
\qquad p_R(\lambda)\kappa_{\Pi_R}\le C\lambda
\tag{8}
\]

for every \(\lambda\ge0\), uniformly on these radii. Consequently every finitely supported nonnegative source satisfies

\[
\boxed{
\overline P_U\ge\frac{\overline H_U}{1+C\lambda},
\qquad
0\le\overline S_U\le\frac{C\lambda}{1+C\lambda}\,\overline H_U.
}
\tag{9}
\]

Whenever \(\overline H_U>0\), the ratio \(\overline P_U/\overline H_U\) tends to one as \(\lambda\downarrow0\), uniformly over the selected radii and finitely supported nonnegative sources. This is a ratio of the averaged masses. Formula (9) alone gives no uniform comparison constant as strength tends to infinity; the fixed source shapes below permit a stronger cross comparison.

For the cross conclusion, take either the two block sources \(w_R^\pm=\mathbf1_{A_R^\pm}\), or fixed nonnegative, nonzero smooth profiles \(w_R^\pm(x)=f^\pm(x/R)\) with \(f^\pm\in C_c^\infty(\pm3e_1+(-1,1)^3)\). Reflection matching is unnecessary. Let

\[
V_R=\operatorname{Var}(U_R^++U_R^-),\qquad
C_R=\operatorname{Cov}(U_R^+,U_R^-).
\]

The companion proof, including its smooth-source extension, gives the following bounds for all sufficiently large selected radii:

\[
V_R\asymp_f R^6h_j,\qquad
C_R\ge c_fV_R,\qquad
\sup_{z\in\Pi_R}F_{U_R}(z)\le C_fR^3h_j,
\qquad
A_{U_R}\le C_fV_R(R+1)^2h_j.
\tag{10}
\]

For completeness, the two source masses are comparable to \(R^3\), by counting or positive-profile Riemann sums. Every endpoint-to-plane and cross-block correlation is comparable to \(h_j\) on these scales. This gives the cross and potential bounds. Each self-variance is bounded above by its fixed supremum squared times \(|\Lambda_R|\chi_{2R}\le C R^6h_j\); Cauchy–Schwarz bounds the total variance above, and the cross covariance bounds it below. Summing the squared potential over \(|\Pi_R|=O(R^2)\) proves the last estimate.

Combining (6), (8), and (10) gives

\[
\overline S_{+-}\le C_f\lambda^2V_R.
\tag{11}
\]

On the other hand, the companion's clearing theorem gives \(\overline H_{+-}\ge\delta_\lambda C_R\). Concavity yields \(1-e^{-b\lambda}\ge(1-e^{-b})\lambda\) for \(0\le\lambda\le1\). Thus, for one \(d_f>0\),

\[
\overline H_{+-}\ge d_f\lambda V_R
\qquad(0\le\lambda\le1).
\tag{12}
\]

There are constants \(K_f<\infty\) and \(\lambda_f>0\), independent of the selected radius, such that

\[
\boxed{
\overline P_{+-}
\ge(1-K_f\lambda)\overline H_{+-}
\ge\tfrac12\overline H_{+-}
\ge\tfrac12d_f\lambda V_R
\qquad(0<\lambda\le\lambda_f).
}
\tag{13}
\]

One may take \(\lambda_f=\min\{1,(2K_f)^{-1}\}\). Common positive normalization of both sources preserves (13); in particular, divide them by \(\sqrt{V_R}\) to obtain a positive lower bound \(d_f\lambda/2\) for the normalized cross prediction. For the normalized total source, (9) and the companion's variance loss also give positive explained variance at every fixed strength. The cross transfer (13) is the stronger small-strength conclusion and depends on the fixed source shapes through its constants.

## Uniform cross fraction at every strength

For deterministic \(B\) and a further observed site \(z\), condition on \(\sigma_B\). Put \(v_z=\operatorname{Var}(\sigma_z\mid\sigma_B)\) and let \(d_z^\pm\) be half the difference between the conditional means of \(U^\pm\) when \(\sigma_z=+1\) and \(\sigma_z=-1\). On a zero-variance event set both slopes to zero. The conditioned Ising law has its original nonnegative pair couplings and the actual, possibly signed, fields from the pins. FKG gives \(d_z^\pm\ge0\) for these nonnegative coefficient arrays. The exact binary conditional-mean formula gives

\[
P_{+-}(B\cup\{z\})-P_{+-}(B)
=\mathbb E[v_zd_z^+d_z^-]\ge0.
\tag{14}
\]

Thus the cross prediction is monotone under deterministic set inclusion. Coupling the independent masks by common uniforms makes \(\overline P_{+-}(\lambda)\) nondecreasing in \(\lambda\), without changing any of its marginal observation laws.

Fix \(\lambda_0=\lambda_f>0\). For \(\lambda\ge\lambda_0\), (13) and this monotonicity give \(\overline P_{+-}(\lambda)\ge d_f\lambda_0V_R/2\). Nonnegative free correlations on the remaining graph imply \(\overline H_{+-}(\lambda)\le C_R\le V_R/2\). Combining this with (13) for \(0\le\lambda\le\lambda_0\), choose \(\eta_f=\min\{1/2,d_f\lambda_0\}>0\) to obtain

\[
\boxed{
\overline P_{+-}(\lambda)\ge\eta_f\overline H_{+-}(\lambda),
\qquad
0\le\overline S_{+-}(\lambda)
\le(1-\eta_f)\overline H_{+-}(\lambda)
\qquad(\lambda\ge0).
}
\tag{15}
\]

One constant works for every strength and every sufficiently large selected radius, for the stated fixed block or smooth source shapes. This is an annealed comparison, with both sources retaining their original coefficients. It does not imply that the relative correction tends to zero at large strength, or that the remaining conditional covariance tends to zero.

## Actual posterior and ordered limit

The observation in this note is an exact spin reveal. For every deterministic finite \(B\), its actual cross predictor has the finite sum

\[
P_{+-}(B)
=\sum_{\eta\in\{-1,1\}^B}
\frac{\mathbb E[U^+\mathbf1_{\{\sigma_B=\eta\}}]
      \mathbb E[U^-\mathbf1_{\{\sigma_B=\eta\}}]}
{\mathbb P(\sigma_B=\eta)}.
\tag{16}
\]

This retains the actual marginal denominator, and therefore the partition denominator and all signed fields induced by the observed spins. The proof of (3) bounds this true posterior by an admissible linear statistic; it does not replace the posterior by that statistic.

First fix \(R\), both finite source supports, and \(B\). Finite free spin marginals converge to their prescribed critical state. Every limiting finite spin atom in (16) is positive by finite energy, so its finite sum converges; the scalar version follows identically. The clearing quantities pass by the complete closed-component exhaustion already proved in the companion. Therefore \(S=H-P\) passes as well. At fixed \(R\), averaging over the finitely many masks and source sites commutes with the passage. The finite monotonicity (14) passes with these same predictor limits. Only then apply the estimates uniformly along the selected radii. Alternatively, the elementary projection proof itself works directly for the infinite spin state with these finite records. No outer-box rate uniform in \(R\), adaptive-current-history limit, or strength-limit interchange is used.

## Novelty and scope

The inherited [erasure increment bound](product-record-stability.md#erasure-increment) supplies the upper dose \(\sum_zp_zF_z^2\), even after an arbitrary native baseline. It does not give the reverse comparison (3). The older current note supplies \(P\le H\), the exact partition-ratio remainder, and the singleton and union identities. Its separate deterministic reflected-plane comparison concerns observing a complete separating plane. The new deduction here is the quantitative annealed correction bound for an independent mask, followed by the actual critical cross-loss transfer (13) and its uniform fractional extension (15). The elementary linear predictor is the device proving this bound, not a Gaussian-law approximation.

The correction comparison applies to this independent mask under the original zero-field spin law. It is not a statement for every mask, an adaptive mask, an arbitrary conditioned baseline, or arbitrary signed source arrays. For the fixed positive source shapes, (15) gives a positive fraction at every strength, while (13) makes the relative correction vanish at small strength. Neither conclusion gives full recovery of the microscopic boundary or saturation of the source predictor. The general-source estimate (9) deteriorates at large strength, and the fixed-shape improvement (15) still leaves a possibly positive correction there. Neither a Gaussian contradiction nor a positive lower bound for the distinct fixed-source deletion history follows. The obstruction in companion (17)–(24) remains valid.

The source pin is 9ccd912169dcdf14bf5fb48f6a79394d5b63acee. The companion clearing blob is 49c7577146e50ba4f9d28378ed368ce17712f7f0; its peer square-root contact input, including SQ13–SQ15, has blob 77a199ed444beac95363118679e9e1748b455c94. The erasure-increment blob is d3a5a322ddc9643785e978e8b65a79f1179cc671; the inherited current-prediction blob is 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da. The companion and the square-root contact main text were already reviewed completely. This bounded investigation reopened only the relevant finite prediction, remainder, union, erasure-increment, and reflected-plane comparison statements. No historical checker or simulation was rerun.

## Baseline erasure supplement, 2026-10-07

This supplement proves a quantitative increment after a nonzero independent erasure baseline. It retains the actual residual covariances and applies to the finite plane patch; it requires no reconstruction of the complete separating plane. The critical consequence is local in total observation strength. The [dated independent review](plane-erasure-prediction-review.md#baseline-erasure-supplement-review-2026-10-07) passes (17)–(25). The original sixteen-display proof and its historical review snapshot are unchanged.

Keep the finite zero-field ferromagnetic graph, nonnegative source, and finite patch of (1). Let \(G_\Pi=(G_H(z,v))_{z,v\in\Pi}\), put \(K=1+\kappa_\Pi\), and write \(\mathcal P_U(p)\) for the averaged prediction from an independent probability-\(p\) mask. For its actual baseline record \(Y=(B,\sigma_B)\), define

\[
c_z(Y)=\operatorname{Cov}(U,\sigma_z\mid Y),\qquad
v_z(Y)=\operatorname{Var}(\sigma_z\mid Y),\qquad
L=\sum_{z\in\Pi}F_z\sigma_z,
\quad F_z=\mathbb E[U\sigma_z],\quad A_U=\sum_{z\in\Pi}F_z^2.
\tag{17}
\]

The conditional measure retains every pin and its induced signed field. FKG and the native signed-field covariance comparison give \(0\le c_z(Y)\le F_z\); at pinned sites \(c_z=v_z=0\). The covariance comparison first uses the unpinned graph and then its ordinary domain comparison with \(H\).

Total covariance and the original erasure upper doses give

\[
\begin{aligned}
\mathbb E\sum_zF_zc_z(Y)
&=A_U-\mathbb E[\mathbb E(U\mid Y)\mathbb E(L\mid Y)]
\ge(1-pK)A_U,\\
\boxed{\quad
\mathbb E\sum_zc_z(Y)^2\ge(1-pK)_+^2A_U.
\quad}
\end{aligned}
\tag{18}
\]

Here the doses bound the two explained variances by \(pA_U\) and \(p\|G_\Pi F\|_2^2\), respectively. Since \(G_\Pi\) is symmetric with nonnegative row sums bounded by \(K\), its operator norm is at most \(K\). Cauchy–Schwarz bounds their mixed prediction by \(pKA_U\). A second Cauchy–Schwarz inequality, now against the deterministic vector \(F\), proves (18); nonnegativity supplies the positive part. If \(A_U=0\), all assertions with this source are immediate.

Add a fresh independent probability-\(q\) mask on the same patch, with \(0\le q\le1\), and keep both masks and every revealed spin. Their union has probability \(r=p+q-pq\). The complete mask flags are ancillary given the union and its spins, so its terminal posterior is the ordinary probability-\(r\) erasure posterior. In particular,

\[
\boxed{
\mathcal P_U(p+q-pq)-\mathcal P_U(p)
\ge\frac{q(1-pK)_+^2 A_U}{1+q\kappa_\Pi}.
}
\tag{19}
\]

To check the conditional step, center the fresh statistic at the actual baseline means:

\[
T_Y=\sum_z\mathbf1_{\{z\text{ freshly marked}\}}
       c_z(Y)(\sigma_z-\mathbb E[\sigma_z\mid Y]).
\]

Writing \(A_Y=\sum_zc_z(Y)^2\), its conditional moments satisfy

\[
\operatorname{Cov}(U,T_Y\mid Y)=qA_Y,
\qquad
\operatorname{Var}(T_Y\mid Y)\le q(1+q\kappa_\Pi)A_Y.
\tag{20}
\]

The diagonal uses \(v_z\le1\); the off-diagonal uses the signed-field comparison with the original \(G_H\). Conditional projection onto the new record gives an explained-variance increment at least \(qA_Y/(1+q\kappa_\Pi)\). Average and apply (18). Previously pinned coordinates contribute zero even if freshly marked again. Thus neither mask overlap nor signed conditioning is discarded.

For a fixed rate \(a>0\), set \(p_\lambda=1-e^{-a\lambda}\). Apply (19) with \(q=1-e^{-a\,d\lambda}\) and let \(d\lambda\downarrow0\). The finite mask average is a polynomial in \(p\), so

\[
\frac{d}{d\lambda}\mathcal P_U(p_\lambda)
\ge a A_U(1-Kp_\lambda)_+^2.
\tag{21}
\]

The factor in (18)–(21) is substantive only while the original overlap scale \(pK\) stays below one. The estimate cannot be restarted at a large baseline by replacing the original covariance with a realized conditional covariance without a new argument.

For two nonnegative sources, reflection matching can be dispensed with. Write \(F_z^\pm=\mathbb E[U^\pm\sigma_z]\), \(A_\pm=\sum_z(F_z^\pm)^2\), \(c_z^\pm(Y)=\operatorname{Cov}(U^\pm,\sigma_z\mid Y)\), and define

\[
J=\sum_zF_z^+F_z^-,\qquad
Q=(F^+)^{\mathsf T}G_\Pi F^-,\qquad
\boxed{
\mathbb E\sum_zc_z^+(Y)c_z^-(Y)
\ge[J-2pQ]_+
\ge[J-2pK\sqrt{A_+A_-}]_+.
}
\tag{22}
\]

Indeed, \(0\le c_z^\pm\le F_z^\pm\) gives
\(c_z^+c_z^-\ge F_z^+c_z^-+F_z^-c_z^+-F_z^+F_z^-\).
After summation and expectation, total covariance subtracts the two baseline mixed predictions between \(U^-\) and \(L^+=\sum_zF_z^+\sigma_z\), and between \(U^+\) and \(L^-=\sum_zF_z^-\sigma_z\). Entrywise \(P\le H\), the singleton identity, and the current union bound give each mixed prediction an upper bound \(pQ\). All coefficient arrays are nonnegative, including those of \(L^\pm\). Finally \(Q\le K\sqrt{A_+A_-}\). This proof uses no positive-semidefinite remainder assertion.

Let \(\mathcal P_{+-}(p)\) denote the averaged cross predictor. Independent exponential reveal clocks give the exact finite generator, with pinned terms defined as zero:

\[
\boxed{
\frac{d}{d\lambda}\mathcal P_{+-}(p_\lambda)
=a\,\mathbb E\sum_{z:v_z(Y)>0}
       \frac{c_z^+(Y)c_z^-(Y)}{v_z(Y)}
\ge a[J-2p_\lambda Q]_+.
}
\tag{23}
\]

The equality is the conditional binary increment (14), since its two slopes are \(c_z^\pm/v_z\). Every unpinned vertex has reveal rate \(a\); there is no extra survival factor outside the expectation, as the conditional covariances already vanish at pinned sites. The inequality uses \(v_z\le1\) and (22). This directly controls a cross-prediction increment after the nontrivial baseline, with its actual conditional law intact.

Return to the fixed positive block or smooth source shapes of (10), take \(a=a_R\), and use the selected critical radii. SQ13–SQ15 and the same source-mass bounds used there imply

\[
a_RK\le C,\qquad
a_RJ\ge c_fV_R,\qquad
\frac{J}{\sqrt{A_+A_-}}\ge\vartheta_f>0.
\tag{24}
\]

The potentials \(F_z^\pm\) are uniformly comparable to their fixed source masses times \(h_j\); hence \(J\asymp_f\sqrt{A_+A_-}\asymp_f V_R(R+1)^2h_j\). This verifies both source-dependent bounds. Since \(p_\lambda\le a_R\lambda\), choose one \(\lambda_f^*>0\) so that \(2p_\lambda Q\le J/2\) for \(0\le\lambda\le\lambda_f^*\). Equations (23)–(24) give, for every sufficiently large selected radius,

\[
\boxed{
\mathcal P_{+-}(p_{\lambda_2})-\mathcal P_{+-}(p_{\lambda_1})
\ge c_f'(\lambda_2-\lambda_1)V_R
\quad\text{if }0\le\lambda_1\le\lambda_2\le\lambda_f^*.
}
\tag{25}
\]

The baseline may therefore have any nonzero strength in this fixed small interval, provided the final strength stays inside it. Under common normalization by \(\sqrt{V_R}\), the right side is \(c_f'(\lambda_2-\lambda_1)\). Equivalently, the averaged actual conditional cross covariance decreases by at least this amount, by total covariance. Reflection matching and a full-plane observation are unnecessary.

All finite statements precede the free-box passage. At fixed \(R\), the source supports and patch are finite, and the exact posterior sums (16) converge. Their finite mask averages are polynomials in \(p\), so both the union comparison and the integrated cross increment pass at this fixed scale. Covariance domination and fixed-source convergence supply the bounds in (24) with uniform constants on the sufficiently large outer-box tail. Only then vary the selected radius; no exhaustion rate uniform in radius or observation strength is asserted. This finite-patch result has no omitted outside-plane tail because it concerns its own prediction increment, rather than recovery of the complete plane conditional mean.

The new input is the retained original influence (18) and its cross version (22), not just the elementary conditional projection bound (20). It provides a local strength interval of actual residual-prediction growth. When the baseline overlap becomes large, these lower bounds can become zero. The result does not prove an all-strength residual coercivity estimate, full boundary saturation, a Gaussian contradiction, or positive loss under the separate fixed-source current-query law. A full-separator response argument still returns the older unproved half-space sensitivity criterion; that argument is not duplicated here. This investigation adds only this dated supplement and its independent review.

## Resolvent baseline supplement, 2026-10-07

This supplement extends scalar influence retention to every finite independent erasure baseline. Reflection then gives a critical cross-prediction increment at every finite baseline for matched positive sources. Its lower bound decays with the baseline strength and supplies no coercivity in the remaining covariance. The original proof through (25) and the corresponding historical review are unchanged. The [dated independent review](plane-erasure-prediction-review.md#resolvent-baseline-supplement-review-2026-10-07) passes the complete new section, including (26)–(31).

Keep the finite graph and notation of (17), including \(G_\Pi\), \(K=1+\kappa_\Pi\ge1\), \(F\ge0\), and \(A_U=\|F\|_2^2\). For \(A_U>0\), introduce a deterministic nonnegative plane source before any observation:

\[
r=\left(I-\frac{G_\Pi}{2K}\right)^{-1}F,
\qquad L_r=\sum_{z\in\Pi}r_z\sigma_z,
\qquad
r\ge F,\quad \|r\|_2\le2\sqrt{A_U},\quad
G_\Pi r=2K(r-F)\le2Kr.
\tag{26}
\]

The Neumann series proves nonnegativity and \(r\ge F\); the symmetric row-sum bound \(\|G_\Pi\|_{2\to2}\le K\) proves the norm estimate. All vector inequalities are coordinatewise. The case \(A_U=0\) will have zero right-hand sides and requires no division.

The necessary bound is on the native binary slope, including its conditional variance denominator. Given an actual erasure record \(Y\), remove the pinned vertices and retain their induced signed fields on the remaining graph \(D\). For an unpinned \(z\), put \(c_z^{L_r}=\operatorname{Cov}(L_r,\sigma_z\mid Y)\) and retain \(v_z\) from (17). Then

\[
0\le d_z(L_r):=
\frac12\left(\mathbb E[L_r\mid Y,\sigma_z=+1]
             -\mathbb E[L_r\mid Y,\sigma_z=-1]\right)
=\frac{c_z^{L_r}}{v_z}
\le (G_\Pi r)_z.
\tag{27}
\]

Here finite energy makes \(v_z>0\). To justify the last inequality, hold all other fields fixed and retune only the field at \(z\). If \(Z_+\) and \(Z_-\) are the two conditional partition sums excluding the factor \(e^{h_z\sigma_z}\), choose \(h_z^*=\frac12\log(Z_-/Z_+)\). The retuned law has \(\mathbb E_*(\sigma_z)=0\) and \(\operatorname{Var}_*(\sigma_z)=1\). Neither conditional law given \(\sigma_z=\pm1\) changes, so the binary slope is unchanged and equals \(\operatorname{Cov}_*(L_r,\sigma_z)\). Apply the native signed-field covariance comparison used in [product-record-stability.md, (6)](product-record-stability.md) to this retuned law. Since \(r\ge0\), the result is at most \(\sum_{v\in\Pi\cap D}r_vG_D^0(v,z)\), where \(G_D^0\) is the zero-field correlation on the remaining graph. Zero-field domain comparison bounds this by \((G_\Pi r)_z\). Pinned summands of \(L_r\) are constants. FKG supplies the nonnegative slope. This argument applies covariance domination after retuning; dividing the covariance bound in the original conditional law by \(v_z\) would not prove (27).

Use the exponential reveal clocks with rate \(a>0\), write \(Y_\lambda\) for their complete record at strength \(\lambda\), and set \(p_\lambda=1-e^{-a\lambda}\). Define

\[
\begin{aligned}
B_r(\lambda)
&=\mathbb E\operatorname{Cov}(U,L_r\mid Y_\lambda)
 =\mathbb E\sum_zr_zc_z(Y_\lambda),\\
-B_r'(\lambda)
&=a\,\mathbb E\sum_{z:v_z>0}
       c_z(Y_\lambda)\frac{c_z^{L_r}(Y_\lambda)}{v_z(Y_\lambda)}
 \le2aK B_r(\lambda),\\
B_r(\lambda)&\ge(F^{\mathsf T}r)e^{-2aK\lambda}
 \ge A_Ue^{-2aK\lambda}.
\end{aligned}
\tag{28}
\]

The equality for the derivative is the exact generator (23), applied to the two nonnegative sources \(U,L_r\), followed by total covariance. Formula (27) and (26) prove its upper bound. Conditional FKG gives \(c_z\ge0\), and pinned coordinates are zero. Thus Gronwall applies starting from \(B_r(0)=F^{\mathsf T}r\). This keeps the actual posterior at every baseline.

The known survival probability of each mask coordinate improves the next Cauchy–Schwarz estimate. On the joint space of the random record and the site index, use \(c_z=0\) at pinned sites to obtain

\[
\begin{aligned}
B_r(\lambda)^2
&\le\left(\mathbb E\sum_zr_z^2\mathbf1_{\{z\text{ unpinned at }\lambda\}}\right)
       \left(\mathbb E\sum_zc_z(Y_\lambda)^2\right)
 =e^{-a\lambda}\|r\|_2^2\,
       \mathbb E\sum_zc_z(Y_\lambda)^2,\\
\boxed{\quad
\mathbb E\sum_zc_z(Y_\lambda)^2
\ge\frac{A_U}{4}e^{-a(4K-1)\lambda}
\qquad(0\le\lambda<\infty).
\quad}
\end{aligned}
\tag{29}
\]

No independence between \(c_z\) and its survival flag is used. Only the marginal survival probability \(e^{-a\lambda}\) enters the first factor. The survival factor therefore strengthens, rather than duplicates, the pin convention in the generator.

For a further strength \(t\ge0\), let \(q_t=1-e^{-at}\). Apply the conditional projection (20) after \(Y_\lambda\) and average (29). The ancillary flags and union identity from (19) identify the terminal posterior with the strength-\(\lambda+t\) record, including overlap. Consequently

\[
\boxed{
\begin{aligned}
\mathcal P_U(p_{\lambda+t})-\mathcal P_U(p_\lambda)
&\ge\frac{A_U}{4}e^{-a(4K-1)\lambda}
       \frac{q_t}{1+q_t\kappa_\Pi}\\
&\ge\frac{aA_U}{4}e^{-a(4K-1)\lambda}
       \frac{t}{1+aKt}
\qquad(0\le\lambda,t<\infty).
\end{aligned}
}
\tag{30}
\]

Indeed, \(q_t/(1+q_t\kappa_\Pi)=(e^{at}-1)/(1+K(e^{at}-1))\ge at/(1+aKt)\). The function \(s/(1+Ks)\) is increasing for \(s\ge0\), and \(e^{at}-1\ge at\). When \(t=0\) or \(A_U=0\), (29)–(30) are immediate. In particular, no smallness condition on \(p_\lambda K\) remains.

For the cross consequence, suppose the finite graph and couplings are invariant under a reflection \(\theta\) fixing every vertex of \(\Pi\), and take \(U^-=\theta U^+\) with nonnegative coefficients. Every realized plane record is fixed by \(\theta\). Hence its two actual conditional means agree, and \(\mathcal P_{+-}(p)=\mathcal P_{U^+}(p)\) at every \(p\). No conditional independence across the plane is required. In the critical setting, use symmetric outer free boxes, \(\Pi_R\) of (7), and either the matched block sources or \(f^-=f^+\circ\theta\) for a fixed nonzero nonnegative smooth profile in the stated opposite cubes. With \(A_+=\sum_{z\in\Pi_R}(F_z^+)^2\) and \(V_R=\operatorname{Var}(U_R^++U_R^-)\), (24) gives \(a_RK\le C\) and \(a_RA_+\ge c_fV_R\), because \(F^+=F^-\) and \(J=A_+\). Thus (30) yields constants \(c_f,C_f>0\) such that

\[
\boxed{
\frac{\mathcal P_{+-}(p_{\lambda+t})-\mathcal P_{+-}(p_\lambda)}{V_R}
\ge c_f e^{-C_f\lambda}\frac{t}{1+C_ft}
\qquad(0\le\lambda,t<\infty)
}
\tag{31}
\]

on every sufficiently large selected radius. The constants depend on the fixed source profile but are independent of \(R,\lambda,t\). In particular, the increment is uniformly positive on every compact baseline interval when \(t>0\) is fixed. By total covariance, the actual averaged conditional cross covariance decreases by the same amount.

A limited unmatched extension follows if the two coefficient arrays dominate a common reflected positive subsource: \(w^+\ge\alpha u\) and \(w^-\ge\beta\theta u\), with \(\alpha,\beta>0\) and \(u\ge0\). Conditional FKG then bounds the two residual influences below by \(\alpha c_z^{U_u}\) and \(\beta c_z^{\theta U_u}=\beta c_z^{U_u}\). Integrating the exact generator (23) gives a cross increment at least \(\alpha\beta\) times the scalar increment for \(U_u\). A fixed nonzero smooth subprofile in the overlap of the reflected profiles therefore gives a version of (31), with constants depending on that subprofile and the original normalization. Arbitrary unmatched profiles need not have such an overlap, and separate lower bounds on their squared influence norms do not control their cross inner product.

All slope, generator, and projection arguments are first finite-volume arguments with the actual signed fields. At fixed \(R,\lambda,t\), take the symmetric free-box exhaustion. The exact finite posterior sums (16), including their positive atom denominators, pass with the finite spin marginals and mask averages. The deterministic matrix \(G_\Pi\), its row bound \(K\), the source potentials, and the resolvent in (26) converge, since the resolvent's Neumann-series ratio is at most \(1/2\). The scalar increment and its reflected cross version therefore pass at this fixed scale. Then apply the selected-radius bounds used in (24); no joint limit in radius, strength, or outer-box size is taken. The observation remains the same finite plane patch throughout.

The new retention estimate is positive at every finite baseline, but its strength dependence is integrable. It refers to the original influence mass \(A_U\), not a function of the remaining conditional cross covariance. Neither the fresh increment nor its reflected critical consequence proves residual coercivity or convergence of that remaining covariance to zero as \(\lambda\to\infty\). There is still no boundary-saturation theorem, Gaussian contradiction, or bridge to the separate fixed-source current-query history. The dependency snapshot for this dated extension is 4ed9ab75e9af1c18a3b1684746be01d52e81bcf6; the previous proof and review hashes retain their historical meaning.

## Complete-plane linear recovery, 2026-10-08

This supplement gives a natural-scale reconstruction bound for the complete-plane linear component of a fixed bulk source. It does not prove positivity of its regression coefficients or control its nonlinear prediction deficit. The density-case spectral comparison and regression multiplier are inherited from [the peer linear-plane proof, LP11 and LP23](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/linear-plane-projection.md), at commit 5901f692423399169b4cf01182a8df4ebdf4fbbd, blob 30228b0357c27b2d89bfae101f172be9f104b99b. That proof and [CP2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/cubic-boundary-extension.md#2-exact-inherited-setup) identify complete microscopic regression limits under additional power and Riesz hypotheses. The layerwise coefficient-cost inequality is already an immediate corollary of the peer multiplier in its density setting. The deduction here extends it without those hypotheses and supplies the explicit erasure bound. The spectral-measure argument below also avoids assuming an absolutely continuous plane spectrum. The [dated independent review](plane-erasure-prediction-review.md#complete-plane-linear-recovery-review-2026-10-08) passes the complete supplement, including (32)–(38).

Work in the original translation-invariant critical free state. Write a site as \((n,z)\in\mathbb Z\times\mathbb Z^2\), and let \(P=\{0\}\times\mathbb Z^2\) be the complete plane. Take a finitely supported nonnegative source \(U=\sum_{n,z}w_n(z)\sigma_{(n,z)}\) strictly on its positive side, and let \(U^-\) be its reflection. Set

\[
\mathcal H_P=\overline{\operatorname{span}\{\sigma_{(0,z)}:z\in\mathbb Z^2\}}^{L^2},
\quad L=\operatorname{Proj}_{\mathcal H_P}U,
\quad \Phi=\mathbb E L^2,
\quad C=\mathbb E[UU^-],
\quad B_w=\sum_n\|w_n\|_{\ell^2(\mathbb Z^2)}.
\tag{32}
\]

For a finite real plane coefficient array \(b\), write \(L_b=\sum_zb_z\sigma_{(0,z)}\). The key assertion is that there exist such arrays \(b^{(j)}\) with

\[
\boxed{
L_{b^{(j)}}\longrightarrow L\quad\text{in }L^2,
\qquad
\lim_{j\to\infty}\|b^{(j)}\|_2^2\le B_w^2.
}
\tag{33}
\]

Here is a self-contained spectral justification. Let \(m(dk)=(2\pi)^{-2}dk\) be normalized Haar measure on the two-dimensional torus. Tangential stationarity of the spins on layers \(n,0\), in that order, gives a positive matrix-valued spectral measure whose diagonal measures both equal the plane spectral measure \(\mu_0\). Define its cross measure \(\mu_n\) by \(\mathbb E[\sigma_{(n,z)}\sigma_{(0,y)}]=\int e^{ik\cdot(z-y)}\,d\mu_n(k)\). The matrix measure's quadratic form on trigonometric polynomials is precisely the covariance quadratic form of two finite layer sums. Positivity implies that \(\mu_n\) vanishes wherever \(\mu_0\) does. Taking Radon–Nikodym derivatives of the matrix measure then gives

\[
\begin{pmatrix}1&r_n(k)\\\overline{r_n(k)}&1\end{pmatrix}\succeq0
\quad\mu_0\text{-almost everywhere},
\qquad
\mu_n=r_n\mu_0,\qquad |r_n|\le1.
\tag{34}
\]

Extend these multipliers measurably to the torus with the same bound. Choose conjugate-symmetric versions, so that real sources retain real spatial coefficients. With \(\widehat w_n(k)=\sum_zw_n(z)e^{ik\cdot z}\), put \(\varphi=\sum_nr_n\widehat w_n\). It is bounded, since only finitely many finite layer sums occur. Its plane-energy representative satisfies the normal equations

\[
\mathbb E[U L_b]=\int\varphi\,\overline{\widehat b}\,d\mu_0,
\qquad
\|\varphi\|_{L^2(m)}
\le\sum_n\|\widehat w_n\|_{L^2(m)}=B_w.
\tag{35}
\]

Trigonometric polynomials are dense in \(L^2(\mu_0+m)\): continuous functions are dense for this finite regular measure, and uniform trigonometric approximation handles continuous functions. Conjugate symmetrization gives approximants with real spatial coefficients. They converge both in plane energy and in coefficient \(\ell^2\) norm. The normal equations identify their plane-energy limit with \(L\), while Parseval and (35) prove (33). This is simultaneous approximation in two norms; arbitrary hard spatial truncation is not being asserted. If the spectral measure has a singular part, a literal \(\ell^2\) coefficient series alone need not identify its plane-energy representative. Statement (33) is the required reconstruction-cost formulation. Neither coefficient positivity nor positivity of the individual multipliers is needed.

Reveal every site of the complete plane independently with probability \(p\in(0,1]\), retaining all flags and revealed spins in \(Y_p\). Let \(\mathcal P^{P}_{+-}(p)=\mathbb E[\mathbb E(U\mid Y_p)\mathbb E(U^-\mid Y_p)]\). For each finite array \(b\), the record-measurable unbiased statistic
\(T_b=p^{-1}\sum_z\mathbf1_{\{z\text{ revealed}\}}b_z\sigma_{(0,z)}\)
satisfies

\[
\begin{aligned}
\mathbb E|L-T_b|^2
&=\mathbb E|L-L_b|^2+\frac{1-p}{p}\|b\|_2^2,\\
2\mathbb E[UT_b]-\mathbb E T_b^2
&=\Phi-\mathbb E|L-L_b|^2-\frac{1-p}{p}\|b\|_2^2,\\
\boxed{\quad
\mathbb E\operatorname{Var}(L\mid Y_p)\le\frac{1-p}{p}B_w^2,
\qquad
0\le C-\mathcal P^{P}_{+-}(p)
\le C-\Phi+\frac{1-p}{p}B_w^2.
\quad}
\end{aligned}
\tag{36}
\]

Conditioning on the spins makes the mask noise centered, with variance \((1-p)\|b\|_2^2/p\); this proves the first line. Orthogonality of \(U-L\) to every \(L_b\) proves the second. Reflection fixes every plane record, so the two actual source predictors agree. The variational projection bound \(\mathbb E\mathbb E(U\mid Y_p)^2\ge2\mathbb E[UT_b]-\mathbb E T_b^2\), followed by (33), proves the upper bound. Conditional FKG gives the lower bound, first for finite records and then by martingale convergence. The same argument with complete finite spin records gives \(\Phi\le C\). No infinite-plane conditional-independence assertion is used. All observations retain their actual signed pins and conditional law.

Return to the matched fixed block or smooth shapes of (31), before normalization, and use \(V_R=\operatorname{Var}(U_R+U_R^-)\). At a selected radius \(R=R_j\), write \(h_R=h_j\) for the correlation scale in (10). There are \(O_f(R)\) occupied normal layers, and \(\sum_{n,z}w_{R,n}(z)^2\le C_fR^3\). The selected-scale variance comparison and susceptibility normalization give

\[
\boxed{
\frac{B_{w_R}^2}{V_R}
\le\frac{C_fR\sum_{n,z}w_{R,n}(z)^2}{V_R}
\le\frac{C_fR^4}{R^6h_R}
\le C_f a_R.
}
\tag{37}
\]

Put \(p_\lambda=1-e^{-a_R\lambda}\), and define the nonnegative complete-plane linear cross deficit \(N_R=(C_R-\Phi_R)/V_R\). Since \((1-p_\lambda)/p_\lambda=1/(e^{a_R\lambda}-1)\le1/(a_R\lambda)\), (36) becomes

\[
\boxed{
\frac{\mathbb E\operatorname{Var}(L_R\mid Y_{p_\lambda})}{V_R}
\le\frac{C_f}{\lambda},
\qquad
0\le\frac{C_R-\mathcal P^{P}_{+-}(p_\lambda)}{V_R}
\le N_R+\frac{C_f}{\lambda}
\quad(\lambda>0).
}
\tag{38}
\]

The constants are independent of the selected radius and strength. The first statement recovers the entire plane-linear component; the second bounds the actual cross residual by its original linear deficit plus this explicit error. It does not bound \(N_R\). In a true finite box with its full separating plane, the analogous deficit is the variance of the nonlinear regression residual by reflection and conditional independence. No such identification is required for (38) in the infinite state.

For the order of passage, fix the source scale, the reveal probability, a finite approximating array, and a finite record patch first. The corresponding true finite free-box moments and posterior sums converge to the prescribed state, with positive finite spin atoms. Then enlarge the finite patches to exhaust the plane and take the approximants in (33); conditional expectations converge in \(L^2\). Only after this fixed-scale construction apply the selected-radius estimate (37). This argument never optimizes over all plane sites of a changing outer box and makes no claim that its resulting finite-box regression coefficients converge; that is a separate conclusion of the peer LP theorem under its additional hypotheses.

The supports of the approximants are finite but may grow with the source scale and desired error. No uniform observation patch of radius \(O(R)\), coefficient localization, or finite mark budget is supplied. The spectral comparison belongs to the original translation-invariant law, not to an individual pinned posterior. The uncontrolled nonlinear deficit remains the obstacle to residual screening, full boundary saturation and a Gaussian contradiction. This dated supplement preserves the preceding text through (31); its dependency checkpoint is d0b5edf84505528d7f834175029911a9065673c9.

## Initial cubic plane response, 2026-10-08

This supplement gives a quantitative bound for the entire initial cubic response tensor on the selected critical scales, and then for all cubic predictors in a finite Gaussian site-observation experiment. It uses neither a power-law premise nor a spin-field scaling limit. The peer [weak-noise certificate](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/weak-noise-cubic-certificate.md), WN11–WN20, and [weak-noise transfer](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/weak-noise-transfer.md), WT15–WT19, at peer checkpoint 439fcf14a0e6d729b29bc23f4e132f2abed93787 supply the fixed-probe motivation. The calculation below bounds every microscopic cubic coefficient array, rather than assuming a positive signal for a fixed probe. The corrected marked cubic tensor was already identified in [matched reference, (10)](matched-reference.md#a-source-specific-sufficient-remainder). See the [independent review of both supplements](plane-erasure-prediction-review.md#initial-cubic-response-and-native-restart-review-2026-10-08).

Let \(w_R(x)=f(x/R)\) be one fixed nonzero nonnegative compact smooth bulk source, or one of the fixed block sources already covered above. Use the original critical state, the finite patch \(\Pi_R\), and the selected scales. In this section normalize by the variance of this source itself:
\[
X=\frac{U_R}{\sqrt{V}},\quad V=E U_R^2,\quad
\delta=\frac{\mathcal D(U_R,U_R,U_R,U_R)}{2V^2},\qquad
P=\frac{\sum_{i\in\Pi_R}\sigma_i}{\sqrt{V_p}},\quad
V_p=E\left(\sum_{i\in\Pi_R}\sigma_i\right)^2.
\]
Write \(\mathcal D=-\kappa_4\), \(h=h_R\), and \(a=a_R\). The retained selected-scale comparisons and the sharpened trace estimate [covariance flow, (53)](plane-clearing-covariance-flow.md#adapted-ridge-and-mean-prediction-gap-2026-10-08) give
\[
\begin{gathered}
V\asymp R^6h,\qquad V_p\asymp R^4h,\qquad
a\asymp(R^2h)^{-1},\qquad
\sup_{i\in\Pi_R}\{E[X\sigma_i],E[P\sigma_i]\}\le C\sqrt h,\\
0<ch\le\delta\le1,\qquad h\ge cR^{-3/2},\qquad
\mathcal D(P,P,P,P)\le C\delta^{1/7},\\
\mathcal B_3(Z):=
a^3\sum_{i,j,k\in\Pi_R}\mathcal D(Z,\sigma_i,\sigma_j,\sigma_k)^2.
\end{gathered}
\tag{39}
\]
All ordered triples, including repeated sites, occur in this definition. The new estimates are
\[
\boxed{\quad
\mathcal B_3(X)\le C\delta^{1/7},\qquad
\mathcal B_3(P)\le C\delta^{2/35}.
\quad}
\tag{40}
\]

Here is the spatial calculation. The four-spin current minimum-pair bound, also used in [matched reference, (14)](matched-reference.md#fourth-and-sixth-degree-on-a-plane), gives, for \(Z=X\) or \(P\),
\[
\begin{aligned}
0\le T^Z_{ijk}:=\mathcal D(Z,\sigma_i,\sigma_j,\sigma_k)
&\le2\min\{E[Z\sigma_i]G(j,k),E[Z\sigma_j]G(i,k),E[Z\sigma_k]G(i,j)\}\\
&\le C h^{3/2}
\left(\frac{R}{1+d_{ijk}}\right)^{3/2},\qquad
d_{ijk}=\max\{|i-j|_\infty,|i-k|_\infty,|j-k|_\infty\}.
\end{aligned}
\tag{41}
\]
The first line follows by summing the original four-spin switching bound against the nonnegative coefficients of \(Z\). For a repeated label it follows from \(\sigma_i^2=1\) and the same two-point GKS inequalities. In the second line choose a longest pair, use (39), and use the selected past-scale envelope \(G(i,j)\le Ch[R/(1+|i-j|_\infty)]^{3/2}\). The onsite bound is included; no covariance of a conditioned or cleared state is substituted here.

For fixed \(i\), the number of ordered pairs \((j,k)\) with diameter in the unit shell at \(r\) is at most \(C(1+r)^3\). Squaring (41), summing over \(O(R^2)\) first sites, and using \(a^3\asymp R^{-6}h^{-3}\) bounds the part with \(d_{ijk}\le\varepsilon R\) by \(C(\varepsilon+R^{-1})\). On its complement use (41) for one factor and positivity for the other. Since \(\sum T^Z_{ijk}=V_p^{3/2}\mathcal D(Z,P,P,P)\), this proves, for \(R^{-1}\le\varepsilon\le1\),
\[
\boxed{\quad
\mathcal B_3(Z)\le C\left[
\varepsilon+R^{-1}
+\varepsilon^{-3/2}\mathcal D(Z,P,P,P)\right].
\quad}
\tag{42}
\]
The positive-source fourth-root inequality gives
\(\mathcal D(X,P,P,P)\le\mathcal D(X,X,X,X)^{1/4}\mathcal D(P,P,P,P)^{3/4}\le C\delta^{5/14}\).
For clarity, this inequality is the same one proved in peer WT19: zero-field covariance maximality in every signed field direction makes the Hessian of \(\mathcal D(w,w,w,w)\) nonnegative on the positive source cone. Convexity and fourth-degree homogeneity make its fourth root subadditive there; differentiate that triangle inequality along \(P+tX\). Zero cases follow by continuity. Choose \(\varepsilon=\delta^{1/7}\) for \(X\) and \(\varepsilon=\delta^{2/35}\) for \(P\), increasing the choices to \(R^{-1}\) when needed. Equation (39) absorbs every resulting \(R^{-1}\) term into the claimed powers. This proves (40).

There is a consequence for a whole polynomial space, not just fixed smooth tests. Set \(\xi_i=\sqrt a\,\sigma_i\), \(K=E[\xi\xi^{\mathsf T}]\), \(f_0=E[X\xi]\), and observe
\(Y=\eta+\sqrt\alpha\,\xi\), where \(\eta\) is an independent standard Gaussian vector and \(\alpha>0\). These are diagonal site observations, with their actual Ising posterior. Put
\[
\begin{gathered}
u_\alpha=(I+\alpha K)^{-1}f_0,\quad
\ell_\alpha=\sqrt\alpha\,u_\alpha^{\mathsf T}Y,\quad
Q_R(\alpha)=E\ell_\alpha^2
=\alpha f_0^{\mathsf T}(I+\alpha K)^{-1}f_0,\\
\mathcal G_3(R,\alpha)
=\sup_{\deg H\le3}\{2E[XH(Y)]-E H(Y)^2\}-Q_R(\alpha),\\
\boxed{\quad
0\le\mathcal G_3(R,\alpha)
\le C\alpha^3\left[
\delta^{1/7}+\alpha^2(1+\alpha)^4\delta^{2/35}\right].
\quad}
\end{gathered}
\tag{43}
\]
The supremum includes all polynomial coefficients on the growing microscopic patch; they may depend on \(R,\alpha\). Spin-flip symmetry of \((X,Y)\) makes its even polynomial part orthogonal to the target and odd part, so only linear and cubic terms can improve the score.

To prove (43), use a symmetric ordered coefficient tensor \(A\) for the cubic part, and subtract its projection onto the entire linear span of \(Y\). This subtraction leaves its independent Gaussian degree-three part \(\sum_{i,j,k}A_{ijk}:\eta_i\eta_j\eta_k:\) unchanged, with variance \(6\|A\|_{\rm HS}^2\). All other Gaussian degrees are orthogonal to it, even after averaging the spins. The residual \(X-\ell_\alpha\) is orthogonal to every linear record. Wick ordering at the actual covariance \(I+\alpha K\) therefore gives its covariance with this cubic as the contraction of \(-\alpha^{3/2}A\) against
\(\mathcal D(X-\alpha u_\alpha\cdot\xi,\xi,\xi,\xi)\).
Pair terms cancel by linear orthogonality; the independent noise has zero fourth cumulant. Cauchy–Schwarz and optimization over the cubic coefficients yield the exact finite upper bound
\[
\mathcal G_3(R,\alpha)
\le\frac{\alpha^3}{6}
\left\|\mathcal D(X-\alpha u_\alpha\cdot\xi,\xi^{\otimes3})\right\|_{\rm HS}^2.
\tag{44}
\]
No invertibility estimate for a raw linear-plus-cubic spin Gram matrix is used.

The uniform smoothing calculation [covariance flow, (54)–(55)](plane-clearing-covariance-flow.md#adapted-ridge-and-mean-prediction-gap-2026-10-08), applied to the original covariance, gives for every \(\alpha>0\)
\[
\|u_\alpha\|_\infty\le C(1+\alpha)^2/R,
\qquad
\sqrt a\,|(u_\alpha)_i|
\le\frac{C(1+\alpha)^2}{\sqrt{V_p}}.
\tag{45}
\]
Indeed the resolvent expansion in that proof gives \(\|(K+sI)^{-1}f_0\|_\infty\le C(s^{-1}+s^{-2}+s^{-3})/R\); put \(s=1/\alpha\) and divide by \(\alpha\). Entrywise positivity of the original fourth tensor then dominates the absolute tensor of \(u_\alpha\cdot\xi\) by \(C(1+\alpha)^2\) times that of \(P\). Apply (40) and \(\|A-B\|^2\le2\|A\|^2+2\|B\|^2\) in (44), proving (43). No sign of the regression coefficients is assumed.

Consequently, on a branch with \(\delta_R\to0\), every microscopic cubic gain vanishes whenever \(\alpha_R=o(\delta_R^{-2/315})\). For example \(\alpha_R=\delta_R^{-1/315}\) gives \(\mathcal G_3=O(\delta_R^{1/35})\). This is an upper bound on a fixed polynomial degree under Gaussian site observations. It is distinct from the covariance-flow theorem for the full erasure posterior. The peer Gaussian/erasure polynomial comparison, SO25, requires a fixed finite test list and does not transfer (43)'s whole cubic class to mask-dependent predictors. Higher degrees, later conditional tensors, the complete infinite plane and \(N_R\) remain uncontrolled by this supplement.

All tensors in (39)–(42) concern the prescribed infinite state with finite source and plane supports. Their finite free-box moments converge with those supports fixed. The positive trace and ridge inputs have the ordered finite-box passage already established in the covariance-flow note; hence (43) also holds on the sufficiently large outer-box tail, with uniform constants, before varying selected \(R\) and \(\alpha\). No Gaussian scaling hypothesis or convergence of a full nonlinear posterior is used.

## Linear mask comparison after actual fields, 2026-10-08

The peer [sparse-observation comparison, SO3–SO7](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sparse-observation-equivalence.md#2-a-finite-relative-bound-for-the-complete-mask-dependent-linear-class), at checkpoint 439fcf14a0e6d729b29bc23f4e132f2abed93787, already proves the zero-field relative bound for arbitrary nonuniform masks. The following is a uniform extension after arbitrary finite signed site fields and hard pins. It includes actual finite erasure and independent Gaussian site-record baselines. Standardizing by the conditional variances is essential; no positive lower bound for those variances is assumed uniformly over the fields.

Work first in a finite free critical nearest-neighbor box. Condition on a baseline record \(Y_0\) whose likelihood factors over sites. Remove its pinned vertices and retain the resulting finite signed fields \(h_i\) on the remaining graph. All pair couplings remain the original nonnegative nearest-neighbor couplings. In particular independent Gaussian site observations have this form, since their likelihood's spin-square term is constant. Let \(I\subset\Pi_R\) consist of the unpinned observed sites. Write
\[
m_i=E[\sigma_i\mid Y_0],\quad
C_{ij}=\operatorname{Cov}(\sigma_i,\sigma_j\mid Y_0),\quad
v_i=C_{ii},\quad D_v=\operatorname{diag}(v_i),\quad
c_i=\operatorname{Cov}(U,\sigma_i\mid Y_0).
\]
Here \(U\) is a fixed real spin linear source, independent of the fresh mask below. Pinned parts are removed by centering. Every \(v_i>0\) at finite fields. Put \(S=D_v^{-1/2}CD_v^{-1/2}\) and \(\eta_{\rm rel}=\tfrac12e^{-24\beta_c}\). The uniform assertions are
\[
\boxed{\qquad
S\succeq\eta_{\rm rel}I,\qquad S_{ii}=1,
\qquad 0\le S_{ij}\le G_H(i,j),
\qquad S_2:=\max_{j\in I}\sum_{i\in I\setminus\{j\}}G_H(i,j)^2
\le C_0\log(2+R).
\qquad}
\tag{46}
\]
To prove the matrix assertion, write the marginal mean at \(i\) as \(\tanh(h_i+b_i)\). The effective cavity field \(b_i\) is half the logarithm of the two partition sums with \(\sigma_i\) fixed, excluding \(h_i\). Their pointwise Boltzmann-weight ratio lies between \(e^{-12\beta_c}\) and \(e^{12\beta_c}\), so \(|b_i|\le6\beta_c\). Thus \(v_i=\operatorname{sech}^2(h_i+b_i)\). After fixing all other spins, the remaining neighbor sum \(s_i\) also satisfies \(|s_i|\le6\beta_c\). The inequality \(\cosh x/\cosh y\le e^{|x-y|}\) gives
\[
\operatorname{Var}(\sigma_i\mid\hbox{all other spins},Y_0)
=\operatorname{sech}^2(h_i+s_i)\ge e^{-24\beta_c}v_i.
\]
Conditioning outside either checkerboard class leaves its active spins independent. Applying total variance to \(\sum_i b_i'(\sigma_i-m_i)/\sqrt{v_i}\) gives a lower bound \(e^{-24\beta_c}\) times the coefficient square sum in that class. Adding the two bounds proves \(S\succeq\eta_{\rm rel}I\).

The normalized entry bound uses the one-site field-retuning argument already given in (27). The binary slope
\[
\frac{C_{ij}}{v_i}
=\tfrac12\left(E[\sigma_j\mid\sigma_i=+1,Y_0]
              -E[\sigma_j\mid\sigma_i=-1,Y_0]\right)
\]
does not depend on \(h_i\). Retune only that field to \(-b_i\). Its marginal variance is then one, so the same slope is the retuned covariance. FKG and [DSS Corollary 1.3](https://arxiv.org/html/2107.09243v3), followed by zero-field domain comparison after pin removal, bound it between zero and \(G_H(i,j)\). Interchanging \(i,j\) gives \(C_{ij}\le G_H(i,j)\min(v_i,v_j)\), hence \(0\le S_{ij}\le G_H(i,j)\). Finally the same infrared input used in peer SO27 gives \(G_H\le G_\infty\le C/(1+|i-j|_\infty)\); the planar square sum is logarithmic. Every constant in (46) is independent of the field magnitudes, baseline strength, pin pattern and outer box.

Independently of the conditional spins and of the baseline, reveal each site of \(I\) with a fresh probability \(q\in(0,1)\), retaining the fresh mask \(B\). Define
\[
\begin{gathered}
M_q=(1-q)D_v+qC,\quad u=M_q^{-1}c,\quad
T_B=\sum_{i\in B}u_i(\sigma_i-m_i),\quad
q_{\rm lin}=q\,c^{\mathsf T}M_q^{-1}c,\\
E[(U-E[U\mid Y_0])T_B\mid Y_0]
=E[T_B^2\mid Y_0]=q_{\rm lin},\qquad
q_{\rm lin}=q(1-q)\sum_i v_i u_i^2+q^2u^{\mathsf T}Cu.
\end{gathered}
\tag{47}
\]
All coefficients may depend on the complete baseline. Let
\(L_B=c_B^{\mathsf T}C_B^{-1}(\sigma_B-m_B)\)
be the optimal centered linear predictor for each fresh mask, and let
\(Q_{\rm mask}(Y_0,q)=E_B[c_B^{\mathsf T}C_B^{-1}c_B]\).
This class permits arbitrary coefficient dependence on the entire fresh mask, but not additional dependence on its revealed values. A mask-only intercept cannot improve the centered score because the fresh mask is independent of the spins.

For \(r_B=c_B-C_Bu_B\), the diagonal in (47) cancels exactly. Conditional on \(i\in B\),
\[
\begin{aligned}
r_i&=\sum_{j\ne i}(q-\mathbf1_{\{j\in B\}})C_{ij}u_j,\\
E_B\sum_{i\in B}\frac{r_i^2}{v_i}
&=q^2(1-q)\sum_j v_j u_j^2\sum_{i\ne j}S_{ij}^2,\\
Q_{\rm mask}(Y_0,q)-q_{\rm lin}
&=E[|L_B-T_B|^2\mid Y_0]
=E_B[r_B^{\mathsf T}C_B^{-1}r_B].
\end{aligned}
\tag{48}
\]
Independence of the other fresh mask bits proves the weighted second line; completing the square separately for every mask proves the third. Since \(C_B^{-1}=D_{v,B}^{-1/2}S_B^{-1}D_{v,B}^{-1/2}\), equations (46)–(48) give
\[
\boxed{\quad
0\le Q_{\rm mask}(Y_0,q)-q_{\rm lin}
\le\eta_{\rm rel}^{-1}qS_2\,q_{\rm lin}
\le Cq\log(2+R)\,q_{\rm lin}.
\quad}
\tag{49}
\]
The first inequality uses \(q(1-q)\sum_jv_ju_j^2\le q_{\rm lin}\). If \(c=0\), both scores vanish. At \(q=0\) the mask is empty and both scores are zero; at \(q=1\) the full mask is deterministic and the two predictors coincide. An empty active set likewise contributes zero. No division by any vanishing conditional prediction score is required.

Thus a fresh exponential-clock increment \(q=1-e^{-a_Rt}\) has relative error at most \(Ca_Rt\log(2+R)\), uniformly after every such native baseline. In particular it vanishes uniformly for \(0\le t\le T_R\) whenever \(a_RT_R\log R\to0\); the selected bound \(a_R\le CR^{-1/2}\) supplies the sufficient window \(T_R=o(\sqrt R/\log R)\). This is a comparison of two complete conditional linear prediction problems, centered at the actual baseline means. It gives no lower bound on either score in terms of the remaining nonlinear variance. The random optimizer and subsequent conditional tensors are not controlled by (49).

For exhaustion, fix the source, the finite support of the baseline record, its field and pin realization, and the observing patch before taking free outer boxes. Finite spin atoms and their fixed finite-field tilts converge; each limiting active variance is positive. Equation (46) bounds the standardized inverses uniformly, while the raw inverses need only converge at that fixed realization. There are finitely many fresh masks at this stage. The two conditional prediction energies lie between zero and \(\operatorname{Var}(U\mid Y_0)\le\|U\|_\infty^2\). Hence averaging finite Gaussian site-record or erasure baselines also passes: each output law is a finite mixture of fixed channel laws whose weights are converging spin probabilities. Their sum supplies a common integrable bound, and the bounded energies and pointwise convergence permit dominated convergence. Only then vary the selected source scale. No infinite Gaussian-plane conditioning or infinite baseline history is passed through this argument. General Gaussian linear measurements that alter pair interactions are outside its stated scope.

The new inputs in these two supplements are the selected-scale initial tensor bound (40), its complete Gaussian cubic consequence (43), and the uniform native-conditioning restart (49). The unconditioned relative mask bound is inherited from SO7; the variance standardization and growing-strength application supply its conditional extension here. The earlier proof through (38) and every historical review paragraph remain unchanged. No full-plane nonlinear recovery, all-degree posterior approximation or non-Gaussianity conclusion is asserted.
