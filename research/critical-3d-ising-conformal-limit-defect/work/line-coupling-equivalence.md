# Equivalence and singularity under a line coupling change

Research date: 2026-10-08. The general signed energy comparison gives an exact square-summability criterion for changing couplings on one row of disjoint transverse bonds. The criterion concerns the law of the complete spin configuration. A physical slab can retain absolute continuity even when this complete-configuration law becomes singular, as the [infinite sparse-profile theorem](sparse-shape-localization.md) already shows.

The later [sparse physical observation theorem](sparse-observation-line-transfer.md) gives a separate distinction: although two different homogeneous line amplitudes have singular complete-configuration laws, their restrictions to an infinite quadratic transverse ray are mutually absolutely continuous, with both finite-order Rényi divergences bounded by \(O_\alpha(|t-s|^2/R^2)\). The source change remains homogeneous; the sparse set is the physical observation, and no dense-plane or complete-slab equivalence is asserted.

## Statement

Let \(\kappa^0,\kappa^1\) be deterministic nearest-neighbor coupling fields on \(\mathbb Z^3\), with \(|\kappa_e^r|\le\beta_c\), zero external field, and canonical Gibbs laws \(\mu_r\), \(r=0,1\). Suppose the two fields agree except on the disjoint bonds

\[
e_j=\{x_j,y_j\},\qquad
x_j=(0,0,j),\quad y_j=(1,0,j),\qquad j\in\mathbb Z.
\tag{1}
\]

Translation, cubic coordinate permutation, and a common spin gauge give the same result for the rung row used in this unit. Set

\[
d_j=\kappa^1_{e_j}-\kappa^0_{e_j},\qquad
S=\sum_{j\in\mathbb Z}d_j^2\in[0,\infty],
\]

\[
c_*=\operatorname{sech}^2(6\beta_c),\qquad
C_*=1+\frac{2\pi^2}{3}K_{\rm IR}^2.
\tag{2}
\]

Here \(G_c(z)\le K_{\rm IR}/(1\vee\|z\|_\infty)\). Write \(\mathcal A(P,Q)=\int\sqrt{dP\,dQ}\) for affinity and use \(\operatorname{TV}(P,Q)=\frac12\|P-Q\|_1\).

**Theorem.** If \(S<\infty\), the two complete-configuration laws are mutually absolutely continuous, and each entropy direction obeys

\[
\boxed{\qquad
\frac{c_*}{4}S
\le D(\mu_1\Vert\mu_0),\ D(\mu_0\Vert\mu_1)
\le\frac{C_*}{2}S.
\qquad}
\tag{3}
\]

Their affinity satisfies

\[
\boxed{\qquad
\exp\!\left(-\frac{C_*S}{8}\right)
\le\mathcal A(\mu_1,\mu_0)
\le\exp\!\left(-\frac{c_*S}{16}\right).
\qquad}
\tag{4}
\]

If \(S=\infty\), the two laws are mutually singular. Thus square summability is necessary and sufficient for mutual absolute continuity in this specified line geometry. No translation invariance of either coupling field is assumed.

The constants are uniform in both backgrounds. This statement does not identify the equivalence or overlap of their restrictions to a single physical slice.

## Uniform quadratic response

For any canonical field \(|\kappa_e|\le\beta_c\), the [signed energy product theorem](signed-energy-product.md) gives, for \(i\ne j\),

\[
\left|\operatorname{Cov}_{\kappa}(\sigma_{e_i},\sigma_{e_j})\right|
\le\frac{2K_{\rm IR}^2}{|i-j|^2},
\qquad
\operatorname{Var}_{\kappa}(\sigma_{e_i})\le1.
\tag{5}
\]

Both factors in each reference crossing product span longitudinal distance \(|i-j|\). For any finitely supported real sequence \(a\), Young's inequality for the summable kernel, or \(2|a_i a_j|\le a_i^2+a_j^2\), yields

\[
\begin{aligned}
\operatorname{Var}_{\kappa}\left(\sum_j a_j\sigma_{e_j}\right)
&\le\sum_j a_j^2
+2K_{\rm IR}^2\sum_{i\ne j}\frac{|a_i a_j|}{|i-j|^2}\\
&\le C_*\sum_j a_j^2.
\end{aligned}
\tag{6}
\]

The factor in (2) uses \(\sum_{n\ne0}n^{-2}=\pi^2/3\). The inequality holds throughout any coordinatewise linear interpolation between two allowed fields, because the interval \([-\beta_c,\beta_c]\) is convex.

There is a matching finite-energy lower bound:

\[
\boxed{\qquad
\frac{c_*}{2}\sum_j a_j^2
\le\operatorname{Var}_{\kappa}\left(\sum_j a_j\sigma_{e_j}\right)
\le C_*\sum_j a_j^2.
\qquad}
\tag{6a}
\]

Indeed, choose the parity of indices carrying at least half of \(\sum_j a_j^2\), and condition on the complement of those row endpoints. The selected spins are conditionally independent, every unselected score term is fixed, and each selected spin has conditional variance at least \(c_*\). The law of total variance proves the lower bound. The full local conditional calculation is given in (12)–(14) below. Thus the energy Fisher quadratic form along the row is uniformly equivalent to the usual \(\ell^2\) norm, even when the surrounding coupling field is inhomogeneous and frustrated.

Suppose first that \(d\) has finite support. Put \(X=\sum_jd_j\sigma_{e_j}\) and

\[
\psi(t)=\log\mu_0(e^{tX}),\qquad 0\le t\le1.
\tag{7}
\]

The bounded local tilt is the unique canonical Gibbs law with coupling field \(\kappa^0+t(\kappa^1-\kappa^0)\). Hence

\[
\frac{c_*}{2}S\le\psi''(t)=\operatorname{Var}_{\kappa(t)}X\le C_*S.
\tag{8}
\]

The finite tilt gives the exact entropy identities

\[
\begin{aligned}
D(\mu_1\Vert\mu_0)
&=\psi'(1)-\psi(1)
=\int_0^1t\psi''(t)\,dt,\\
D(\mu_0\Vert\mu_1)
&=\psi(1)-\psi'(0)
=\int_0^1(1-t)\psi''(t)\,dt.
\end{aligned}
\tag{9}
\]

Also

\[
\log\mathcal A(\mu_1,\mu_0)
=\psi(1/2)-\tfrac12\psi(1).
\tag{10}
\]

The midpoint interpolation error for a function satisfying (8) puts the negative of (10) between \(c_*S/16\) and \(C_*S/8\). Together with (9), this proves all entropy and affinity estimates for a finite change, without a source centering assumption.

## Infinite square-summable change

Let \(d^{(n)}\) be the restriction to \(|j|\le n\), and let \(\mu_n\) be the corresponding finite tilt of \(\mu_0\). For \(n\ge m\), the same estimate applies between \(\mu_m\) and \(\mu_n\); their interpolating couplings remain admissible. In particular,

\[
\operatorname{TV}(\mu_n,\mu_m)
\le\frac{\sqrt{C_*}}2
\left(\sum_{m<|j|\le n}d_j^2\right)^{1/2}.
\tag{11}
\]

When \(S<\infty\), these laws are Cauchy in total variation. Their densities relative to \(\mu_0\) are Cauchy in \(L^1(\mu_0)\), so the limit has a probability density. The local Gibbs specifications converge to those of \(\kappa^1\); passing each finite-region DLR identity identifies the limit as a Gibbs law for \(\kappa^1\). The established critical signed-state uniqueness then identifies it with \(\mu_1\).

Relative entropy is lower semicontinuous under this convergence in either slot. One can see this directly from its supremum over finite measurable partitions, whose probabilities converge in total variation. Applying (9) to the truncations proves both upper bounds in (3). In particular \(D(\mu_0\Vert\mu_1)<\infty\), so absolute continuity holds in the reverse direction as well.

Affinity is continuous under total variation: square-root densities converge in \(L^2\) with respect to a common dominating measure. Passing (10) therefore proves the lower bound in (4). No infinite exponential insertion is defined or required.

## Conditional finite-energy separation

The opposite inequalities use local finite energy, rather than the critical propagator. Choose any finite subset \(I\) of the even indices, or any finite subset of the odd indices, and observe the spins at \(X_I=\{x_j:j\in I\}\). No two vertices of \(X_I\) are adjacent. Conditional on all complementary spins \(\omega\), the DLR law under either \(\mu_r\) is a product of Bernoulli spin laws

\[
\pi_{h_j^r(\omega)}(s)
=\frac{e^{h_j^r(\omega)s}}{2\cosh h_j^r(\omega)},
\qquad s\in\{-1,1\}.
\tag{12}
\]

The two local fields satisfy

\[
|h_j^r(\omega)|\le6\beta_c,
\qquad
h_j^1(\omega)-h_j^0(\omega)=d_j\omega_{y_j}.
\tag{13}
\]

Only the rung incident to \(x_j\) changes; all its other incident couplings agree. Formula (12) defines a valid conditional version for every complementary configuration, so comparisons do not require the two complementary marginals to have the same null sets.

Let \(f(h)=\log\cosh h\). On the field interval, \(f''(h)=\operatorname{sech}^2h\ge c_*\). The Bernoulli entropy is the corresponding Bregman remainder, while its affinity is the exponential of the negative midpoint convexity gap. Consequently, in either direction,

\[
D(\pi_{h_1}\Vert\pi_{h_0})
\ge\frac{c_*}{2}(h_1-h_0)^2,
\qquad
\mathcal A(\pi_{h_1},\pi_{h_0})
\le\exp\!\left(-\frac{c_*}{8}(h_1-h_0)^2\right).
\tag{14}
\]

Entropy adds and affinity multiplies for these conditional product measures. The entropy chain rule, including its extended-value form, then gives

\[
D(\mu_1\Vert\mu_0),\ D(\mu_0\Vert\mu_1)
\ge\frac{c_*}{2}\sum_{j\in I}d_j^2.
\tag{15}
\]

For affinity, disintegration over the complementary spins gives

\[
\mathcal A(\mu_1,\mu_0)
=\int\sqrt{d\mu_1^{\rm ext}\,d\mu_0^{\rm ext}}\,
\mathcal A(\mu_1(\cdot\mid\omega),\mu_0(\cdot\mid\omega))
\le\exp\!\left(-\frac{c_*}{8}\sum_{j\in I}d_j^2\right).
\tag{16}
\]

The integral of the complementary affinity measure is at most one. This identity also covers mutually singular complementary marginals, when that integral vanishes.

For any finite interval of indices, one parity carries at least half its squared mass. Apply (15)–(16) to that parity and then exhaust the line. This proves the lower bounds in (3), the upper bound in (4), and affinity zero when \(S=\infty\). Zero affinity is equivalent to mutual singularity. The necessity argument needs only bounded nearest-neighbor couplings and this row geometry; criticality and uniqueness enter the sufficiency proof.

## Complete configuration versus slab

For any sequence of allowed pairs of backgrounds, let \(S_N\) be their squared coupling difference along the row. Combining (4) with

\[
1-\mathcal A\le\operatorname{TV}\le\sqrt{1-\mathcal A^2}
\tag{17}
\]

proves the precise dichotomies

\[
\operatorname{TV}(\mu_1^{(N)},\mu_0^{(N)})\to0
\quad\Longleftrightarrow\quad S_N\to0,
\]

\[
\operatorname{TV}(\mu_1^{(N)},\mu_0^{(N)})\to1
\quad\Longleftrightarrow\quad S_N\to\infty.
\tag{18}
\]

The equivalences use the constants uniform in the backgrounds; a bounded subsequence of \(S_N\) keeps total variation uniformly below one. For a length-\(2N+1\) geometric rung softening of amplitude \(\theta_N\), one has \(S_N=4\beta_c^2(2N+1)\theta_N^2\). Thus the complete-state detection scale is exactly \(N^{-1/2}\), without a central limit theorem or an assumption about the limiting variance.

In contrast, the [finite-amplitude slab theorem](finite-amplitude-slab-response.md) shows that the complete midpoint plane has vanishing total variation whenever \(\theta_N^2\log(2N)\to0\). Throughout the range \(N\theta_N^2\to\infty\) and \(\theta_N^2\log(2N)\to0\), the complete states become perfectly distinguishable while this whole plane becomes asymptotically indistinguishable. Likewise, infinitely many full-strength rung flips from \(-\beta_c\) to \(+\beta_c\) in the straight background have \(S=\infty\) and singular complete laws, although sufficiently sparse offsets give absolutely continuous slab laws with arbitrarily small total variation. Flips of arbitrarily weak baseline couplings have different amplitudes and must be assessed by their actual squared differences.

These are information and Gibbs-measure statements for the prescribed lattice model. They do not prove a continuum defect field, a finite entire-line Perron overlap, or bulk non-Gaussianity.

## Review

The subsequent [line-continuity theorem](line-response-continuity.md) gives a logarithmic Lipschitz modulus for this Fisher covariance operator, constructs the centered infinite exponential density for square-summable increments, and proves Gaussian likelihood limits for increments with vanishing sup norm and bounded square norm. The [signed third-response theorem](signed-spatial-third-response.md) strengthens the modulus to a Lipschitz bound. The [weighted line theorem](weighted-line-response.md) proves that each such density has every real power integrable and identifies both finite-order Rényi limits for diffuse changes. These are full-configuration response statements; they do not identify a bulk Gaussian field or a projected slab overlap.

The later [spatial coupling theorem](bulk-coupling-information.md) treats arbitrary edge sets. An inverse-square quadratic budget suffices for complete-law equivalence, while a divergent square sum forces singularity by conditioning on separated two-spin pairs. These conditions leave a gap in general three-dimensional geometry. For nonnegative coupling decreases from the homogeneous critical ferromagnet, it also proves a nonlinear information bound by the sum of the \(3/2\)-powers and passes that bound to infinite summable decreases. The exact square-sum classification above retains its specified line scope.

The [independent review](../msg/line-coupling-equivalence-review.md) passed the full proof, including the two entropy constants, affinity disintegration, infinite square-summable passage, reverse absolute continuity, Fisher lower bound, and both total-variation equivalences. A separate conditional-measure audit reached the same conclusion. The final example was clarified to distinguish full-strength straight-background flips from flips of arbitrarily weak couplings. No numerical test or re-audit of the established energy comparison was needed.
