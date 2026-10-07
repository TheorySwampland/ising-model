# Review of line coupling equivalence

Research date: 2026-10-08. Reviewer: `finite_audit`, with an independent conditional-measure check by `finite_audit/contact_skeptic`. **Pass** for the complete [canonical theorem](../work/line-coupling-equivalence.md), equations (1)–(18), including the subsequently adopted Fisher lower bound (6a), strengthened curvature bound (8), and finite-midpoint consequence. The established signed energy theorem is used as an input, not reaudited here. No numerical test is needed.

## Quadratic constant and finite tilt

The row's distinct edge endpoints have longitudinal separation \(|i-j|\). Its covariance kernel is bounded by one on the diagonal and by \(2K_{\rm IR}^2/|i-j|^2\) off the diagonal. Its absolute row sum is precisely

\[
C_*=1+2K_{\rm IR}^2\sum_{n\ne0}n^{-2}
=1+\frac{2\pi^2}{3}K_{\rm IR}^2.
\]

The quadratic upper bound is therefore valid for every finitely supported real coefficient sequence, including alternating signs, throughout every admissible coupling interpolation.

For a finite coupling difference \(X=\sum_jd_j\sigma_{e_j}\), the exact local-tilt identity identifies \(e^{tX}/\mu_0(e^{tX})\) with the canonical interpolating field. Thus \(\psi''(t)\le C_*S\) on the full interval. The two entropy identities integrate the same second derivative with weights \(t\) and \(1-t\), yielding \(C_*S/2\) in each direction. The midpoint interpolation gap gives the lower affinity \(e^{-C_*S/8}\). No centering is required.

## Infinite square-summable passage

The finite-truncation comparison applies between every pair of truncations, with a constant independent of the intervening background. Pinsker's inequality gives exactly

\[
\operatorname{TV}(\mu_n,\mu_m)
\le\frac{\sqrt{C_*}}2
\left(\sum_{m<|j|\le n}d_j^2\right)^{1/2}.
\]

The corresponding likelihoods are Cauchy in \(L^1(\mu_0)\), so their limit is a probability density. Each finite-region Gibbs specification stabilizes as the row truncation grows. Passing its bounded DLR identity identifies the limit with a Gibbs measure for the final deterministic field. The already established uniqueness of that signed specification is essential for identifying it with \(\mu_1\), and is explicitly retained.

Relative entropy is jointly lower semicontinuous in the pair of measures under total-variation convergence. For example, every finite measurable partition gives a lower semicontinuous finite-dimensional entropy, and their supremum equals relative entropy. This applies when either slot varies, so it proves both directional upper bounds, including \(D(\mu_0\Vert\mu_1)<\infty\). Together with the density construction, this establishes mutual absolute continuity. Affinity is continuous under total variation by the square-root-density inequality, so its lower bound also passes to the limit.

## Finite conditional disintegration

The proof uses only a finite set of endpoints chosen from one parity of row indices. These endpoints form an independent set, and the row bonds are disjoint. Conditional on the entire complement, the finite DLR kernel is therefore exactly a product of Bernoulli spin kernels. The formulas for those kernels define versions on every complementary configuration, even when the two complementary marginal laws have different null sets.

The field difference at the selected endpoint is exactly \(d_j\omega_{y_j}\); no other changed row bond is incident to it. Both endpoint fields lie in \([-6\beta_c,6\beta_c]\), so \(f(h)=\log\cosh h\) has second derivative at least \(c_*=\operatorname{sech}^2(6\beta_c)\) throughout the connecting interval. The Bernoulli Bregman and midpoint gaps consequently give the constants

\[
D(\pi_{h_1}\Vert\pi_{h_0})\ge\frac{c_*}2(h_1-h_0)^2,
\qquad
\mathcal A(\pi_{h_1},\pi_{h_0})
\le e^{-c_*(h_1-h_0)^2/8}.
\]

The entropy chain rule is valid in its extended-value form. If a complementary marginal is not absolutely continuous in the required direction, the full entropy is already infinite; otherwise the explicit kernels give the asserted conditional lower bound.

For affinity, take \(\lambda=\mu_0^{\rm ext}+\mu_1^{\rm ext}\). Disintegration reads

\[
\mathcal A(\mu_0,\mu_1)
=\int
\sqrt{\frac{d\mu_0^{\rm ext}}{d\lambda}
\frac{d\mu_1^{\rm ext}}{d\lambda}}
\,\mathcal A(K_0(\omega),K_1(\omega))\,d\lambda(\omega).
\]

Singular parts of the complementary marginals contribute zero. The integral of the remaining prefactor is at most one, so the uniform conditional bound yields canonical equation (16). A parity carrying at least half of each finite interval's squared mass supplies the factors \(c_*/4\) for entropy and \(c_*/16\) for negative log affinity. Exhaustion proves these bounds for finite or infinite total squared mass. Infinite mass forces zero full affinity, which is exactly mutual singularity. No infinite conditional product assertion or infinite exponential insertion is needed.

## Fisher lower bound

The proposed strengthening also holds in every admissible field. For a finite real sequence \(a\), choose one parity carrying at least half of \(\sum_ja_j^2\), and condition on the complement of those endpoints. Every unselected score term is fixed under this conditioning, while the selected terms are independent. Consequently,

\[
\begin{aligned}
\operatorname{Var}_\kappa\!\left(\sum_ja_j\sigma_{e_j}\right)
&\ge\mathbb E_\kappa
\operatorname{Var}_\kappa\!\left(\sum_ja_j\sigma_{e_j}\mid\text{complement}\right)\\
&\ge c_*\sum_{j\text{ selected}}a_j^2
\ge\frac{c_*}{2}\sum_ja_j^2.
\end{aligned}
\]

Together with the upper bound, this is a uniform equivalence of the finite row-energy Fisher quadratic form with the \(\ell^2\) norm. It also gives the finite-tilt lower entropy and upper affinity constants directly by curvature. The conditional argument remains useful for the infinite-norm necessity statement.

## Detection scale and scope

The total-variation equivalences in (18) follow from \(1-\mathcal A\le\operatorname{TV}\le\sqrt{1-\mathcal A^2}\) and the uniform two-sided affinity bounds. In particular, any bounded subsequence of \(S_N\) keeps total variation uniformly below one; this proves the necessity direction in the second equivalence. The first equivalence follows because total variation tending to zero forces affinity to one, and its upper bound then forces \(S_N\to0\).

The comparison with physical-slab restrictions is correctly kept separate: singular complete-configuration laws can have absolutely continuous, even close, slab marginals. The illustrative final paragraph now correctly specifies infinitely many **full-strength flips of the straight \(\pm\beta_c\) rung background** when asserting \(S=\infty\). Infinitely many sign flips of arbitrary softened couplings need not have divergent squared differences. The adopted wording retains this distinction.
