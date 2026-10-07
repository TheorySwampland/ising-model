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
