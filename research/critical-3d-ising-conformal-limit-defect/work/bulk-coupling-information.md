# Information under a spatial coupling change

Research date: 2026-10-08. A coupling change on the full three-dimensional lattice has a quadratic information bound through the critical inverse-square energy kernel. Local two-spin conditioning gives a converse square-sum separation bound without a line-support assumption. For a nonnegative decrease from the homogeneous critical ferromagnet, the new local thermal comparison improves the upper information cost to a sum of \(3/2\)-powers. These sufficient and necessary conditions do not coincide in general dimension-three geometry.

The statements concern the complete physical spin laws. They identify neither a continuum energy field nor a non-Gaussian bulk scaling limit.

## Coupling field and quadratic budget

Orient each nearest-neighbor edge once as \(e=(x,x+\mathbf e_i)\), \(i=1,2,3\). For two deterministic zero-field coupling fields with
\[
|\kappa_e^0|,\ |\kappa_e^1|\le\beta_c,
\]
write \(\mu_0,\mu_1\) for their unique canonical Gibbs laws, whose existence and uniqueness are established in [thermodynamic-limit.md](thermodynamic-limit.md). Put
\[
d_e=\kappa_e^1-\kappa_e^0,\qquad
\mathcal S(d)=\sum_e d_e^2,
\]
\[
\begin{aligned}
\mathcal Q(d)
&=\sum_e d_e^2+
2K^2\sum_{\substack{e,f\\e\ne f}}
\frac{|d_ed_f|}{(1+\operatorname{dist}_\infty(e,f))^2},\\
\operatorname{dist}_\infty(e,f)
&=\min_{x\in e,\ y\in f}\|x-y\|_\infty .
\end{aligned}
\tag{1}
\]
The second sum is ordered. The standing constant \(K\ge1\) is enlarged so that \(G_c(x,y)\le K/(1+\|x-y\|_\infty)\), including coincident sites. All infinite sums in this note have nonnegative summands.

For every finitely supported real coefficient field \(a\), the existing [signed energy comparison](signed-energy-product.md) gives
\[
\operatorname{Var}_{\mu_\kappa}\!\left(\sum_ea_e\sigma_e\right)
\le\mathcal Q(a),\qquad |\kappa_e|\le\beta_c.
\tag{2}
\]
Indeed the diagonal variances are at most one, and each distinct-edge covariance is bounded by the two critical crossing products in (1). This remains true with shared endpoints.

If \(d\) has finite support, \(X=\sum_ed_e\sigma_e\) is a bounded local observable and
\(\psi(t)=\log\mu_0(e^{tX})\), \(0\le t\le1\), has
\(\psi''(t)\le\mathcal Q(d)\). The tilted law is the actual canonical Gibbs law with coupling \(\kappa^0+td\). Exact exponential-family identities therefore give
\[
\boxed{
D(\mu_1\Vert\mu_0),\ D(\mu_0\Vert\mu_1)
\le\tfrac12\mathcal Q(d),\qquad
\mathcal A(\mu_0,\mu_1)\ge e^{-\mathcal Q(d)/8}.
}
\tag{3}
\]
Here \(\mathcal A\) is Hellinger affinity and \(\operatorname{TV}=\frac12\|\mu_1-\mu_0\|_1\). The midpoint convexity-gap constant in (3) is \(1/8\).

## General finite-energy separation

Partition all oriented edges into the \(M=81\) classes
\[
(i,x\bmod3),\qquad i\in\{1,2,3\},\quad
x\bmod3\in\{0,1,2\}^3.
\tag{4}
\]
Each class is an induced matching: different edge pairs are disjoint, and no nearest-neighbor edge joins endpoints of two different pairs. For any finite subset \(I\) of one class, condition on every spin outside its endpoint pairs. Under either Gibbs law, the conditional law factors over the pairs.

For one pair, its conditional law has the form
\[
\pi_{A,B,J}(s,t)
=\frac{\exp(As+Bt+Jst)}
{\sum_{\varepsilon,\eta=\pm1}\exp(A\varepsilon+B\eta+J\varepsilon\eta)},
\quad |A|,|B|\le5\beta_c,\quad |J|\le\beta_c.
\tag{5}
\]
Every atom is at least \(\frac14e^{-22\beta_c}\). Put \(c_{\rm fe}=e^{-22\beta_c}\). The three characters \(s,t,st\) are orthonormal and centered for the uniform law on the four states. For every \(v\in\mathbb R^3\),
\[
\operatorname{Var}_{\pi_{A,B,J}}(v_1s+v_2t+v_3st)
\ge c_{\rm fe}|v|^2.
\tag{6}
\]
To see this, replace each probability in the variance by the lower atom bound and minimize the resulting sum over the subtracted constant. Its minimum is \(4|v|^2\).

The log normalizer in (5) is consequently uniformly strongly convex on this rectangular parameter domain. The two conditional parameter vectors differ in their internal coupling by \(d_e\), regardless of changes in their two exterior fields. Integrating the Hessian and using the midpoint gap gives, in both directions,
\[
D(\pi_1\Vert\pi_0)\ge\tfrac12c_{\rm fe}d_e^2,
\qquad
\mathcal A(\pi_0,\pi_1)\le e^{-c_{\rm fe}d_e^2/8}.
\tag{7}
\]
No cancellation of exterior field changes removes this internal-coupling contribution.

Conditional entropies add and conditional affinities multiply over \(I\). The entropy chain rule and affinity disintegration over the exterior therefore imply
\[
D(\mu_1\Vert\mu_0),\ D(\mu_0\Vert\mu_1)
\ge\tfrac12c_{\rm fe}\sum_{e\in I}d_e^2,
\qquad
\mathcal A(\mu_0,\mu_1)\le
\exp\!\left[-\tfrac18c_{\rm fe}\sum_{e\in I}d_e^2\right].
\tag{8}
\]
The DLR kernels in (5) are defined for every exterior configuration. These comparisons remain valid when the two exterior marginals have different null sets; their affinity measure then simply assigns zero mass to the singular part.

For any finite edge set, one of the 81 classes carries at least its average squared mass. Exhaustion gives the full-law bounds
\[
\boxed{
D(\mu_1\Vert\mu_0),\ D(\mu_0\Vert\mu_1)
\ge\frac{c_{\rm fe}}{162}\mathcal S(d),\qquad
\mathcal A(\mu_0,\mu_1)
\le e^{-c_{\rm fe}\mathcal S(d)/648}.
}
\tag{9}
\]
Extended values are allowed. In particular, \(\mathcal S(d)=\infty\) makes the complete laws mutually singular. This lower argument needs only bounded nearest-neighbor couplings and the DLR property.

The same conditioning proves the finite-score Fisher bound
\[
\operatorname{Var}_{\mu_\kappa}\!\left(\sum_ea_e\sigma_e\right)
\ge\frac{c_{\rm fe}}{81}\sum_ea_e^2.
\tag{10}
\]
Conditional on the complement of one induced matching, the score on each pair is a linear combination of \(s,t,st\), whose \(st\) coefficient is \(a_e\). Equation (6), the law of total variance, and the maximal class prove (10). Other score terms are either fixed or contribute to those two linear fields.

## Infinite quadratic-budget change

Suppose \(\mathcal Q(d)<\infty\). Restrict \(d\) to increasing finite edge sets and write \(\mu_n\) for the corresponding finite tilts of \(\mu_0\). The interpolation between any two truncations remains critically dominated. Equation (3) and Pinsker give
\[
\operatorname{TV}(\mu_n,\mu_m)
\le\tfrac12\sqrt{\mathcal Q(d^{(n)}-d^{(m)})}.
\tag{11}
\]
The right side tends to zero by convergence of the nonnegative double sum in (1). Thus the densities converge in \(L^1(\mu_0)\), and the spin laws converge in total variation. Passing each finite-region DLR identity identifies the limit with the canonical law \(\mu_1\).

Lower semicontinuity of both relative-entropy directions gives the two upper bounds in (3) for the infinite change. Finite reverse relative entropy proves reverse absolute continuity as well. Affinity is continuous under total variation, so its lower bound also passes. Combined with (9),
\[
\boxed{
\begin{gathered}
\mathcal Q(d)<\infty\ \Longrightarrow\ \mu_0\sim\mu_1,\\
\mathcal S(d)=\infty\ \Longrightarrow\ \mu_0\perp\mu_1.
\end{gathered}}
\tag{12}
\]
The theorem leaves the region \(\mathcal S(d)<\infty=\mathcal Q(d)\) undecided. The [line theorem](line-coupling-equivalence.md) closes that gap on its one-dimensional support because the inverse-square kernel is summable there; no such summability is asserted on the whole lattice.

## Nonlinear bound from the critical ferromagnet

Now specialize to
\[
\kappa^0_e=\beta_c,\qquad
\kappa^1_e=\beta_c-r_e,\qquad
0\le r_e\le\beta_c,
\]
initially with \(r\) finitely supported. Put
\[
R(x)=\sum_{i=1}^3r_{(x,x+\mathbf e_i)},\qquad
(\mathsf MR)(x)=
\sup_{L\ge0}\frac1{(2L+1)^3}
\sum_{\|y-x\|_\infty\le L}R(y).
\tag{13}
\]
The supremum uses integer radii. The accompanying [local vacuum entropy proof](../msg/local-vacuum-entropy.md) proves the physical correlation estimate
\[
0\le G_c(e)-G_{\beta_c-r}(e)
\le C\min\{1,\sqrt{\mathsf MR(x)}\},
\qquad e=(x,x+\mathbf e_i).
\tag{14}
\]
Its proof uses the critical finite-cube error \(C/L\), not a rate for plus-boundary magnetization. In a free cube centered at \(x\), interpolate only its decreased couplings. The signed energy comparison, here in a positive model, bounds the correlation change by
\[
C\sum_{g\subset\Lambda_L(x)}
\frac{r_g}{(1+\operatorname{dist}_\infty(e,g))^2}
\le CL\,\mathsf MR(x).
\]
The response-edge correlation in the actual decreased full model is at least its free-cube value by GKS. Optimizing \(C/L+CL\,\mathsf MR(x)\) proves (14), with a fixed cap for large maximal function. This comparison does not assert stochastic order of the spin laws or monotonicity of energy covariance.

For these actual physical spin laws the Jeffreys divergence is exactly
\[
J(\mu_c,\mu_{\beta_c-r})
=D(\mu_c\Vert\mu_{\beta_c-r})+
D(\mu_{\beta_c-r}\Vert\mu_c)
=\sum_er_e[G_c(e)-G_{\beta_c-r}(e)].
\tag{15}
\]
Combine (14), Hölder with exponents \(3/2,3\), and the strong \(\ell^{3/2}\) maximal bound proved in the accompanying note:
\[
\begin{aligned}
J(\mu_c,\mu_{\beta_c-r})
&\le C\sum_xR(x)\sqrt{\mathsf MR(x)}\\
&\le C\left(\sum_xR(x)^{3/2}\right)^{2/3}
\left(\sum_x(\mathsf MR(x))^{3/2}\right)^{1/3}\\
&\le C\sum_xR(x)^{3/2}
\le C\sum_er_e^{3/2}.
\end{aligned}
\tag{16}
\]
The constant is uniform in the support, its diameter, and the amplitudes in the stated interval. Thus
\[
\boxed{
J(\mu_c,\mu_{\beta_c-r})
\le \min\{\mathcal Q(r),\,C\sum_er_e^{3/2}\}.
}
\tag{17}
\]
Both individual entropies have the same nonlinear upper bound and the quadratic upper bound \(\mathcal Q(r)/2\). The midpoint convexity gap is at most one quarter of the endpoint derivative difference, so
\[
\mathcal A(\mu_c,\mu_{\beta_c-r})
\ge \exp\!\left[-\tfrac14 C\sum_er_e^{3/2}\right],
\qquad
\operatorname{TV}(\mu_c,\mu_{\beta_c-r})
\le\tfrac12\sqrt{C\sum_er_e^{3/2}}.
\tag{18}
\]
The total-variation estimate follows by adding Pinsker in the two directions. The constants can be chosen consistently with (16). These are physical-spin information bounds, distinct from the positive-coefficient vacuum transform.

## Infinite positive decrease

If \(\sum_er_e^{3/2}<\infty\), the same nonlinear information bounds hold for the canonical full-lattice law with all the decreased couplings present, and it is mutually absolutely continuous with \(\mu_c\).

Here is a passage that does not posit an infinite residue measure or an infinite exponential density. Finite-support truncations converge locally to this canonical law: any weak subsequential limit on the compact spin configuration space satisfies the limiting finite-range DLR specification, and critical domination gives uniqueness. For each finite spin observation, relative entropy is continuous because every pattern has positive limiting probability. Applying data processing to the sum of the two directed entropies and using (17) bounds its finite-observation Jeffreys divergence by \(C\sum_er_e^{3/2}\). Increasing finite spin observations generates the whole sigma-field, and each directed relative entropy is the supremum of its finite-observation entropies. Both full relative entropies are therefore finite, and their sum obeys the same nonlinear bound with the same constant.

For the affinity bound in (18), finite-observation affinity decreases to the full affinity. Each such marginal is the limit of the finite-support marginals and inherits the same lower bound by data processing. Total variation similarly is the supremum over finite spin observations. Thus both inequalities pass without requiring total-variation convergence of the truncations in this argument.

In this general spatial setting the conclusion is sufficient, not a classification:
\[
\sum_er_e^{3/2}<\infty\ \Longrightarrow\ \mu_c\sim\mu_{\beta_c-r},
\qquad
\sum_er_e^2=\infty\ \Longrightarrow\ \mu_c\perp\mu_{\beta_c-r}.
\tag{19}
\]
No assertion is made in the intervening regime. Equations (9) and (19) also distinguish finite entropy from the broader property of absolute continuity; only affinity zero is used for the singularity conclusion.

## Window scaling and scope

For a finite window of \(V\) edges cooled by a common physical amount \(s\in[0,\beta_c]\), (17) gives \(J\le CVs^{3/2}\). The old quadratic bound remains available and can be smaller at very weak amplitude. For a box or the fixed macroscopic collar of diameter \(R\) and volume \(O(R^3)\), the two allowances are
\[
J\le C\min\{s^2R^4,\ s^{3/2}R^3\}.
\tag{20}
\]
Hence complete physical spin laws become indistinguishable if \(s_RR^2\to0\). Conversely the local separation bound makes them mutually distinguishable with affinity tending to zero whenever \(s_R^2V_R\to\infty\). These sufficient regimes leave a gap and do not identify a critical thermal exponent.

The new nonlinear bound concerns decreases from the homogeneous critical ferromagnet. It is not asserted for arbitrary signed baselines or as a bound depending only on the difference of two inhomogeneous decreases. The quadratic result has the larger signed domain. All laws are complete physical laws; no complete-plane or slab conclusion is obtained by reversing data processing.

The original four-source thermal response problem still needs cancellation between source and vacuum contributions at its prescribed staircase. A small coefficient, an information upper bound, or finite entropy alone gives no positive fourth-deficit amplitude. Full-mesh convergence and conformal covariance remain separate obligations.

## Review

The subsequent [spatial score theorem](spatial-score-concentration.md) strengthens the finite-\(\mathcal Q\) conclusion: the centered infinite energy score has every real exponential moment, its normalized exponential is the actual complete-law density, and both Rényi orientations are finite at every finite positive order. Its labelled endpoint kernel also gives a determinant concentration bound on arbitrary edge supports, including shared endpoints, and entropy transport for finite-support bond scores built from sums or products of finitely many replicas. The infinite single-score statements retain the finite-\(\mathcal Q\) condition and do not classify the remaining \(\mathcal S<\infty=\mathcal Q\) region or determine a thermal scaling exponent.

The signed energy comparison, canonical uniqueness, finite local tilt, and critical finite-cube error are established inputs. The local maximal comparison and its self-contained maximal inequality passed the [complete helper review](../msg/local-vacuum-entropy-review.md). The [independent actual-file review](../msg/bulk-coupling-information-review.md) passed all twenty equations, the induced-matching constants, both infinite-law passages, and the signed-versus-positive domains without mathematical correction. It also checked the final same-constant Jeffreys passage and the correlation-only GKS wording. No old numerical verifier or completed proof has been rerun.

This canonical version preserves the [complete source](../msg/bulk-coupling-information.md), with destination-relative links adjusted. Its [separate promotion review](../msg/bulk-coupling-information-review.md#canonical-promotion-review) passed the complete saved file and the line-coupling continuation pointer without correction.
