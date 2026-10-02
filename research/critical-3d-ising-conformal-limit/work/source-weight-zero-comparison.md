# Source-weight Lee–Yang comparison

Written 2026-10-02. Increasing nonnegative observation weights, while keeping the Ising measure fixed, moves every ordered positive unnormalized Lee–Yang zero toward the origin. This gives a quantitative comparison of normalized scalar laws that is linear in an ordered-source variance deficit. A positive decomposition of zero velocities identifies the cancellation still needed for geometric normalization. Neither regular variation nor convergence of the constant amplitude is proved. No novelty claim is made.

The subsequent [local Lee–Yang response theorem](local-lee-yang-response.md) strengthens the infinite-state conclusion below: all finite-support real zeros are simple, nonzero nonnegative source increases give strict raw-zero ordering, and the zero-velocity formulas hold directly in the critical free state. Its constants depend on the support, so the scale-normalization gap remains.

The infinite-volume state throughout is the critical free state specified in [the problem](../input/problem.md). The finite-graph argument uses connected nearest-neighbor graphs with a common positive coupling and zero field. It does not use coupling monotonicity of Ursell functions or of Lee–Yang zeros; the dependency issue in [the cumulant audit](cumulant-monotonicity-audit.md) is therefore immaterial to this proof.

## Ordered zero

For finitely supported weights \(w_x\geq0\), not all zero, write

\[
S_w=\sum_xw_x\sigma_x,\qquad
V_w=\mathbb E S_w^2,\qquad
M_w(z)=\mathbb E e^{zS_w}.
\tag{1}
\]

Enumerate the positive imaginary zero distances of \(M_w\) as \(\rho_j(w)\), in nondecreasing order and with multiplicity. These are zeros for the unnormalized observable \(S_w\). The weighted Lee–Yang theorem and the boundedness of \(S_w\) give the canonical product

\[
M_w(z)=\prod_{j\geq1}\left(1+\frac{z^2}{\rho_j(w)^2}\right),
\qquad
2\sum_{j\geq1}\rho_j(w)^{-2}=V_w.
\tag{2}
\]

The product argument is recorded in [the earlier Lee–Yang note](lee-yang-route.md#observable-and-product). In particular, boundedness excludes a Gaussian factor. The zero set is infinite: a finite product would make the nondegenerate symmetric observable's mgf a polynomial, whereas \(M_w(t)\geq\mathbb P(S_w\geq a)e^{at}\) for some \(a>0\).

**Source comparison.** For two such weights,

\[
\boxed{0\leq w\leq v
\quad\Longrightarrow\quad
\rho_j(v)\leq\rho_j(w)\quad\text{for every }j.}
\tag{3}
\]

### Finite connected graph

Put

\[
F(\theta)=\mathbb E\exp\!\left(i\sum_x\theta_x\sigma_x\right).
\]

Spin-flip symmetry makes \(F\) real on real vectors. The multivariate Lee–Yang theorem makes it nonzero when all \(\operatorname{Im}\theta_x>0\), and likewise when all imaginary parts are negative.

At any real zero \(\theta^0\), every partial derivative \(\partial_xF(\theta^0)\) is nonzero. Here the strict finite-graph theorem matters. In fugacity variables \(z_x=e^{2i\theta_x}\), write the partition polynomial as \(Z=A_xz_x+B_x\). [Srivastava–Szegedy, Theorem 2 and Lemma 3](https://arxiv.org/abs/1407.5991v1), prove \(A_x\ne0\) when all fugacities have modulus one. Their argument removes vertex \(x\); every remaining connected component contains a neighbor of \(x\), whose fugacity is pushed strictly outside the unit circle by the pinned spin, so the strict Lee–Yang theorem applies in each component. At \(Z=0\), the derivative of the nonzero exponential prefactor in \(F\) contributes nothing, and \(\partial_xF\) is a nonzero multiple of \(z_xA_x\). The [archived three-page PDF](../input/arxiv/1407.5991v1/paper.pdf) and [retrieval metadata](../input/arxiv/1407.5991v1/metadata.json) preserve this input.

These real derivatives must all have the same sign. Otherwise choose a vector \(a\) with all \(a_x>0\) and \(a\cdot\nabla F(\theta^0)=0\). Fix one coordinate \(x\). For every other coordinate use \(\theta_y^0+i\varepsilon a_y\), and solve \(F=0\) for coordinate \(x\) by the complex implicit-function theorem. The solution is

\[
\theta_x=\theta_x^0+i\varepsilon a_x+O(\varepsilon^2).
\]

For sufficiently small positive \(\varepsilon\), all imaginary parts are positive, contradicting Lee–Yang nonvanishing.

Consequently every zero of the ray \(r\mapsto F(rw)\), for \(w\geq0\) and \(w\ne0\), is simple. Implicit differentiation at its positive zeros gives

\[
\frac{\partial\rho_j}{\partial w_x}
=-\rho_j\frac{\partial_xF(\rho_jw)}{w\cdot\nabla F(\rho_jw)}<0.
\tag{4}
\]

Zero coordinates of \(w\) are allowed; their derivatives are interpreted from the nonnegative side. Along the segment from \(w\) to \(v\), simple roots cannot cross. Each ordered positive root continues throughout the segment: it is nonincreasing, and the product bound \(\rho_1\geq\sqrt{2/V}\) keeps it away from zero on this compact weight segment. Thus (4) proves (3), with strict inequality if at least one weight increases, in a finite connected graph.

### Infinite free state

Exhaust the lattice by connected finite free boxes containing both supports. The joint probabilities of the finitely many observed spins converge, so \(M_w\) and \(M_v\) converge locally uniformly on the complex plane. Their limits equal one at zero. Rouché's theorem around the finitely many zero clusters in a bounded disk therefore gives convergence of every ordered zero, counting multiplicity. Passing the finite-box inequality proves (3). Only weak ordering is claimed after this passage; simplicity and strictness need not survive it.

## Variance deficit comparison

Assume \(w\leq v\), and abbreviate

\[
x_j=\rho_j(w)^{-2},\qquad y_j=\rho_j(v)^{-2}.
\]

Then \(x_j\leq y_j\), \(2\sum_jx_j=V_w\), and \(2\sum_jy_j=V_v\). For every real \(z\), integration of \(a\mapsto\log(1+z^2a)\), followed by summation, gives

\[
\frac{z^2(V_v-V_w)}{2(1+z^2V_v/2)}
\leq\log M_v(z)-\log M_w(z)
\leq\frac{z^2}{2}(V_v-V_w).
\tag{5}
\]

For the separately variance-normalized observables, define

\[
\widehat S_w=\frac{S_w}{\sqrt{V_w}},\qquad
u_j=\frac{x_j}{V_w},\qquad
\widetilde u_j=\frac{y_j}{V_v},\qquad
\delta=1-\frac{V_w}{V_v}.
\]

Both coefficient sequences have sum \(1/2\), and \(\widetilde u_j\geq(1-\delta)u_j\). Writing \(\widetilde u=(1-\delta)u+d\), with \(d\geq0\) and \(\sum_jd_j=\delta/2\), proves

\[
\boxed{\sum_j|\widetilde u_j-u_j|\leq\delta.}
\tag{6}
\]

This is a total-variation bound for the probability masses \(2u_j\). It is about normalized inverse-zero masses, not an ordering of the normalized zeros.

Let \(\widehat M_w(z)=M_w(z/\sqrt{V_w})\). The equality of the variances cancels the quadratic term and yields

\[
\left|\log\widehat M_v(z)-\log\widehat M_w(z)\right|
\leq\frac{z^4}{2+z^2}\,\delta
\qquad(z\in\mathbb R),
\tag{7}
\]

and the entire-function estimate

\[
\boxed{\left|\widehat M_v(z)-\widehat M_w(z)\right|
\leq e^{|z|^2/2}\min\!\left(|z|^2,\frac{|z|^4}{2}\right)\delta
\qquad(z\in\mathbb C).}
\tag{8}
\]

In particular, (8) controls characteristic functions by setting \(z=ir\).

To check both estimates, interpolate \(u_j(s)=(1-s)u_j+s\widetilde u_j\), and write \(a_j=\widetilde u_j-u_j\). Then \(\sum_ja_j=0\), \(\sum_ju_j(s)=1/2\), and \(\sum_j|a_j|\leq\delta\). For real \(z\),

\[
\frac{d}{ds}\sum_j\log(1+z^2u_j(s))
=-z^4\sum_j\frac{a_ju_j(s)}{1+z^2u_j(s)}.
\]

Since \(0\leq u_j(s)\leq1/2\), this gives (7). For complex \(z\), put \(P_s(z)=\prod_j(1+z^2u_j(s))\) and let \(P_{s,-j}\) omit factor \(j\). Absolute summability and compact uniform convergence justify

\[
\partial_sP_s(z)
=z^2\sum_ja_jP_{s,-j}(z)
=-z^4\sum_ja_ju_j(s)P_{s,-j}(z).
\]

The bound \(|P_{s,-j}(z)|\leq e^{|z|^2/2}\) proves both alternatives in (8). The interpolating products are used analytically; no probability law is asserted for every \(P_s\).

For completeness, every fixed even cumulant also obeys the explicit bound

\[
\left|\kappa_{2n}(\widehat S_v)-\kappa_{2n}(\widehat S_w)\right|
\leq (2n)!\,2^{1-n}\delta,
\qquad n\geq2.
\tag{9}
\]

Indeed, \(\kappa_{2n}=(-1)^{n-1}(2n)!\sum_ju_j^n/n\), and the power sum is \(n2^{1-n}\)-Lipschitz in the \(\ell^1\) norm on these sequences. Odd cumulants vanish and both second cumulants equal one. Cauchy's coefficient estimate applied to (8) likewise bounds each fixed moment difference by a constant times \(\delta\). Thus an ordered-source variance deficit controls the scalar normalized law and its fixed moments. These conclusions concern a single nonnegative source; they do not by themselves compare joint vectors with arbitrary signed coefficients.

## Positive velocity decomposition

There is a useful finite-graph interpretation of the cancellation in (7)–(8). Fix a finite set of positive weights; all other weights can remain zero. With \(G_{xy}=\mathbb E\sigma_x\sigma_y\), define

\[
\pi_j=\frac{2}{V_w\rho_j^2},\qquad
p_{j,x}=\frac{w_x\partial_xF(\rho_jw)}{w\cdot\nabla F(\rho_jw)},\qquad
q_x=\frac{w_x(Gw)_x}{V_w}.
\tag{10}
\]

Each \(p_j\) and \(q\) is a probability vector on the weighted sites, and \(\pi\) is a probability vector on the positive zeros. The same-sign derivative proof gives positivity of \(p_j\); GKS gives positivity of \(q\). Differentiating the variance identity in (2) with respect to \(\log w_x\) proves

\[
\boxed{q_x=\sum_j\pi_jp_{j,x}.}
\tag{11}
\]

Differentiation through the sum is justified locally by the root comparison: multiplying weights between \(e^{-\varepsilon}\) and \(e^{\varepsilon}\) compares every inverse-square root with the same scalar factors \(e^{\pm2\varepsilon}\). Formula (4) then dominates each differentiated summand by a constant times its summable inverse-square root.

For a differentiable path of these positive weights, set

\[
e_x=\frac{\dot w_x}{w_x},\qquad
\ell_j=-\frac{d}{dt}\log\rho_j,
\qquad k=\frac12\frac{d}{dt}\log V_w.
\]

Equations (4) and (11) imply

\[
\ell_j=\sum_xp_{j,x}e_x,\qquad
k=\sum_xq_xe_x=\sum_j\pi_j\ell_j,
\qquad
\boxed{\dot\pi_j=2\pi_j(\ell_j-k).}
\tag{12}
\]

Increasing weights makes all raw velocities \(\ell_j\) nonnegative. Variance normalization subtracts their common mean \(k\). Consequently the remaining motion has no sign. In terms of \(u_j=\pi_j/2\), the available estimate is only

\[
\sum_j|\dot u_j|
=\sum_j\pi_j|\ell_j-k|\leq2k
\qquad\text{when all }\dot w_x\geq0.
\tag{13}
\]

A summable bound on the centered dispersion in (13) would be useful. The present positivity argument does not give one. The derivative formulas are stated on finite graphs, where zeros are simple; no differentiable labeling of possibly multiple infinite-volume zeros is needed for (3) or (5)–(9).

## Geometric scale and scope

Take the smooth radial nonincreasing normalization bump \(\psi\) from [the scale-drift note](scale-drift.md), and put \(w_x(t)=\psi(e^{-t}x)\). For the actual infinite critical state, \(w(t)\) increases componentwise. Thus every raw zero is nonincreasing, and (6) gives, for \(h>0\),

\[
\sum_j|u_j(t+h)-u_j(t)|
\leq1-\frac{V(t)}{V(t+h)}
=1-\exp\!\left(-2\int_t^{t+h}k(s)\,ds\right).
\tag{14}
\]

Here \(k\) is exactly the existing geometric variance drift. Equation (14) and (8) provide local continuity of the normalized positive-test marginal. They provide no summable estimate as \(t\to\infty\). In particular, the new inward ordering of raw zeros does not prove convergence of \(k(t)\), regular variation, convergence of the normalized full field, or a finite amplitude integral \(\int^\infty(k(t)-\kappa)\,dt\).

This also separates finite-scale Lee–Yang information from a tangent-level axiom. Every Gaussian field has a zero-free mgf for each real linear probe, and its tilted third cumulants vanish. Thus the Gaussian mass-mixture and Riesz laws appearing in the [normalization comparison](normalization-cycle-obstruction.md) satisfy Lee–Yang nonvanishing and GHS with equality at the tangent level. Those limiting signs alone cannot eliminate the periodic orbit or logarithmic amplitude. A successful use of the exact Ising structure must retain a quantitative finite-scale comparison or cancellation beyond them.

The raw zero argument received two independent reviews before drafting. Two independent complete written reviews subsequently checked the strict Lee–Yang input, same-sign gradient argument, finite-root continuation, infinite-volume passage with multiplicity, the constants and cancellations in (5)–(9), and the positive decomposition (10)–(13). Separate analytic checks confirmed the product differentiation at complex zeros. The archived PDF was checked against the cited theorem and lemma; both file hashes and the recorded source-retrieval failure were verified. These checks retain the unnormalized-source ordering and the unresolved centered drift as distinct conclusions.
