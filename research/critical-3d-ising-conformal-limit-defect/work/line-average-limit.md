# Gaussian limit for a scalar line average

Research date: 2026-10-08. This is a consequence of the actual straight-twist [spatial folding theorem](replica-localization.md) and a classical theorem of Newman. It concerns long line averages of the fixed-lattice vector, with the central-limit normalization. It is not the proposed displacement normalization, and it does not imply a Gaussian bulk spin field.

## Statement

Fix one component \(i\in\{x,y\}\) of the straight critical twist vector, and write

\[
X_k=V_i(k),\qquad
v=\frac{\sinh(2\beta_c)}q,
\qquad
\chi_V=\sum_{n\in\mathbb Z}C(|n|).
\]

The folding and contact theorems prove

\[
0<\frac{v^2}{2}\le\chi_V
\le v^2\left(\frac12+\frac{2\pi^2K_{\rm IR}^2}{3}\right)<\infty.
\tag{1}
\]

Then

\[
\boxed{\quad
N^{-1/2}\sum_{k=1}^{N}X_k
\ \xrightarrow[N\to\infty]{\mathrm{law}}\
\mathcal N(0,\chi_V).
\quad}
\tag{2}
\]

More generally, for a real Schwartz function \(f\in\mathcal S(\mathbb R)\), define

\[
Y_a^{(i)}(f)=\sqrt a\sum_{k\in\mathbb Z}V_i(k)f(ak),
\qquad a\downarrow0.
\tag{3}
\]

For any fixed finite family of real Schwartz functions \(f_1,\ldots,f_m\),

\[
\boxed{\quad
(Y_a^{(i)}(f_1),\ldots,Y_a^{(i)}(f_m))
\ \xrightarrow{\mathrm{law}}\
\mathcal N_m\!\left(0,
\left[\chi_V\int_{\mathbb R}f_j(t)f_k(t)\,dt\right]_{j,k=1}^m\right).
\quad}
\tag{4}
\]

The component \(i\) is fixed throughout each assertion (4). The separate [all-order moment theorem](line-moment-bound.md) upgrades (4) to convergence of every mixed Schwartz moment, and the subsequent [distribution-space theorem](line-distribution-limit.md) proves scalar convergence in \(\mathcal S'(\mathbb R)\). A joint Gaussian law combining both vector components and a path-space functional invariance principle are not asserted.

## Association of the scalar probe

Use the exact spatial fold of [replica-localization.md](replica-localization.md). At \(p_k=(0,0,k)\), \(q_k=(0,1,k)\) in the folded half graph, the original cross-plane bond products are

\[
\omega_{0,0,k}\omega_{1,0,k}=\sigma_{p_k}\tau_{p_k},
\qquad
\omega_{0,1,k}\omega_{1,1,k}=-\sigma_{q_k}\tau_{q_k}.
\]

For the allocation set \(A=\{a:\sigma_a=\tau_a\}\), one has \(\sigma_a\tau_a=2\mathbf1_A(a)-1\). Substituting into the exact formula for \(V_y\) gives

\[
\boxed{\quad
V_y(k)=v[\mathbf1_A(p_k)+\mathbf1_A(q_k)-1].
\quad}
\tag{5}
\]

This is an increasing function of the allocation variable, because \(v>0\). The finite-volume allocation law is FKG even though its on-site fields have mixed signs. Therefore, for any finite family of indices, the vector of corresponding \(V_y\) values is associated: bounded coordinatewise increasing functions of those values have nonnegative covariance.

The normalization \(v\) can be held fixed at its infinite-state value in the finite symmetric boxes used in the folding proof. Their local limit is the actual unique straight-twist state. Association passes to this limit. In this case there is no issue with discontinuous monotone test functions: every scalar value lies in the same finite set \(\{-v,0,v\}\), so every function of a fixed finite family is a function on a fixed finite space.

The limiting scalar process is stationary under longitudinal translation and has zero mean. It is bounded by \(v\). Its covariance is \(C(|n|)\), which is nonnegative and summable by the folding theorem. Thus all four hypotheses of the theorem below hold. The transverse gauge-compensated quarter-turn identifies the entire scalar process law of \(V_x\) with that of \(V_y\), up to an immaterial overall sign if the opposite rotation convention is used. Global reversal of all coordinates preserves association as well, because two decreasing functions have the same nonnegative covariance property as their negatives. Consequently the conclusion applies separately to either component.

## Primary-source theorem and application

C. M. Newman, [“Normal fluctuations and the FKG inequalities”](https://doi.org/10.1007/BF01197754), *Communications in Mathematical Physics* **74** (1980), 119–128, Theorem 2, printed p. 122, states the following in arbitrary lattice dimension: a stationary associated random field with finite second moments and finite covariance sum has jointly convergent normalized disjoint equal-size block sums; the limit consists of independent centered Gaussians with variance equal to that covariance sum. The original article was read in this [scan of the published paper](https://scispace.com/pdf/normal-fluctuations-and-the-fkg-inequalities-f62ngj1qgx.pdf), including the theorem's hypotheses A–D and its finite-dimensional conclusion. No separate ergodicity assumption appears among those hypotheses.

Take dimension one and \(X_k=V_y(k)\). Boundedness verifies finite variance; the established line symmetry verifies stationarity; (5) verifies association; and (1) verifies finite susceptibility. The single-block conclusion gives (2). More precisely, for every fixed finite collection of integers \(j\), the variables

\[
Z_{m,j}=m^{-1/2}\sum_{k=jm}^{(j+1)m-1}X_k
\tag{6}
\]

converge jointly, as \(m\to\infty\), to independent \(\mathcal N(0,\chi_V)\) variables. A common block-origin shift makes (6) equivalent to the source's convention by stationarity. This joint conclusion, not merely the separate scalar CLT for each block, is used in the next step. It also handles arbitrary real coefficients in finite linear combinations of the blocks.

## Schwartz smearing

Here is an explicit passage from (6) to (4), so no functional central limit theorem is required.

First fix a compactly supported step function on a uniform mesh,

\[
g(t)=\sum_{j\in J}b_j\mathbf1_{[j\delta,(j+1)\delta)}(t),
\qquad \delta>0,\quad J\subset\mathbb Z\text{ finite},
\quad b_j\in\mathbb R.
\]

Put \(m(a)=\lfloor\delta/a\rfloor\). The set of sample indices selected by the \(j\)-th physical interval differs from \(\{jm(a),\ldots,(j+1)m(a)-1\}\) in a bounded number of sites for each fixed \(j\), independently of sufficiently small \(a\). Since \(|X_k|\le v\), their contribution to the \(\sqrt a\)-normalized sum tends to zero. Consequently

\[
Y_a^{(i)}(g)
=\sqrt{a m(a)}\sum_{j\in J}b_j Z_{m(a),j}+o(1),
\tag{7}
\]

where the error even tends to zero uniformly over the spin configuration. The joint block limit in (6) and \(a m(a)\to\delta\) give

\[
Y_a^{(i)}(g)\ \xrightarrow{\mathrm{law}}\
\mathcal N\left(0,\chi_V\delta\sum_{j\in J}b_j^2\right)
=\mathcal N(0,\chi_V\|g\|_2^2).
\tag{8}
\]

The coefficients \(b_j\) may have either sign; independence of the limiting block vector is the justification for (8).

For any square-summable real sequence \((b_k)\), nonnegative summable covariance and \(2|b_kb_l|\le b_k^2+b_l^2\) imply

\[
\operatorname{Var}\left(\sum_k b_kX_k\right)
\le\chi_V\sum_k b_k^2.
\tag{9}
\]

Finite sums prove this first; the same bound makes the extension converge in \(L^2\). For a Schwartz \(f\), the series (3) is also absolutely convergent pointwise by boundedness of \(X_k\). If \(g\) is as above, (9) yields

\[
\operatorname{Var}(Y_a^{(i)}(f)-Y_a^{(i)}(g))
\le\chi_V a\sum_k|f(ak)-g(ak)|^2
\longrightarrow\chi_V\|f-g\|_2^2
\tag{10}
\]

with the arrow referring to the deterministic expression on the right. The Riemann-sum limit follows because \(g\) has compact support and finitely many jumps, while \(f\) is smooth with rapidly decreasing tails. Compact uniform-mesh step functions approximate \(f\) in \(L^2\). Apply (10) to bound the difference of characteristic functions, use (8), and then let \(\|f-g\|_2\to0\). This proves the single-smear normal limit with variance \(\chi_V\|f\|_2^2\).

For a fixed family \(f_1,\ldots,f_m\), every real linear combination of the random variables in (4) is the single smear at \(\sum_j t_jf_j\). Cramér–Wold therefore proves (4), with the displayed covariance matrix. This argument concerns one fixed component and does not use an unproved association property of the two-component process.

## Contact-scale interpretation

The covariance limit associated with (4) is local in the line coordinate: it is \(\chi_V\delta(z-z')\), in the distributional sense of the bilinear form \(\chi_V\int fg\). The parent analysis in [vector-contact-response.md](vector-contact-response.md) treats that covariance limit and its subtraction directly. The present note adds convergence in law for each scalar component and its finitely many smears.

The Gaussian field in (4) describes the leading coarse line fluctuation at the normalization \(\sqrt a\sum_kV_i(k)f(ak)\). The candidate displacement smear would instead involve \(a^{-1}\sum_kV_i(k)f(ak)\), before appropriate local subtraction and operator matching. These normalizations differ by \(a^{-3/2}\). Thus a Gaussian contact limit here neither identifies the separated displacement correlations nor establishes Gaussianity or non-Gaussianity of the critical bulk spin field.

Weak convergence alone does not imply moment convergence. The [folded exponential bound](line-moment-bound.md) supplies the additional uniform integrability that proves all mixed moments in (4). The original bulk full-sequence, all-moment, OS, and conformal requirements remain unchanged.

## Review

The reviewer `graphical_estimate/even_fk_audit` independently checked (5), association through the finite allocation law and its local limit, stationarity and nondegeneracy, and the scalar-process transfer by the transverse symmetry. The original source's shared-block theorem, rather than an assumption of independence of distant blocks, supplies (6). The same reviewer independently checked the shared-block passage, the bounded endpoint-rounding error, the Schwartz-tail Riemann sum, the order of the approximation limits, and the one-component Cramér–Wold step.
