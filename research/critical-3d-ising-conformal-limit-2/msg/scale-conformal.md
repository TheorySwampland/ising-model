# Axial spectral route and its present obstruction

Date: 2026-10-06. Author: Lacia, scale/conformal route. Status: proved deductions conditional on the explicitly identified inherited radiality theorem; unconditional spectral estimates use the stated native Ising inputs. The original target is unresolved. No exact-model contradiction has been found.

## Result

For the exact critical free state in [the problem](../input/problem.md), write

\[
G(x)=\mathbb E\sigma_0\sigma_x,\qquad q(n)=G(ne_1).
\]

Also put \(\chi_N=\sum_{|x|_\infty\le N}G(x)\), where real \(N\) is interpreted by the displayed lattice cutoff.

For any fixed \(1<p<2\), the complete second-moment target with \(\Delta=p/2\) is equivalent to the single axial asymptotic

\[
q(n)\sim A n^{-p},\qquad A>0.
\tag{1}
\]

Here “complete second-moment target” means convergence for every pair of real Schwartz tests to the full covariance with kernel \(|x-y|^{-p}\), using the constant \(c=A^{-1/2}\). This is a covariance equivalence, not an existence or uniqueness theorem for the full law. In the reverse implication, the only substantial inherited analytic theorem is arbitrary-tangent radiality, recorded below.

More generally, axial regular variation \(q(\lfloor tn\rfloor)/q(n)\to t^{-p}\) suffices for a unique full covariance limit after normalization by \(q(n)\), and implies the uniform angular asymptotic

\[
\frac{G(x)}{q(\lfloor |x|_2\rfloor)}\longrightarrow1
\quad\text{as }|x|_2\to\infty.
\tag{2}
\]

The pure-power amplitude remains the additional scalar requirement \(n^p q(n)\to A\). This converse complements the inherited implication from a unique normalized field law to regular variation.

There is also a native one-dimensional spectral formulation. Let \(\mu\) be the axial transfer spectral measure, so

\[
Q(t)=\int_{[0,\infty)}e^{-ts}\,d\mu(s),\qquad Q(n)=q(n)\quad(n\ge1),
\qquad M(s)=\mu([0,s]).
\tag{3}
\]

Then (1) is equivalent to

\[
M(s)\sim\frac{A}{\Gamma(p+1)}s^p\qquad(s\downarrow0).
\tag{4}
\]

The actual Ising inputs presently give the weaker unconditional constraints

\[
\frac{c s^2}{[\log(1/s)]^2}\le M(s)\le Cs,
\qquad
\int_0^1\frac{M(s)^2}{s^4}\,ds=\infty,
\tag{5}
\]

for sufficiently small \(s>0\). Neither estimate establishes (4). The principal current-based two-point lower inequality also becomes asymptotically slack throughout \(1<p<3/2\), as quantified below. Thus this pass identifies a smaller exact-model input but does not supply it.

## Provenance

The following old-unit files were read from the current worktree and checked to have no difference from commit `5318328d10ccb2f469af4134f4d691abe71783bb`.

* [Two-point regularity](https://github.com/TheorySwampland/ising-model/blob/5318328d10ccb2f469af4134f4d691abe71783bb/research/critical-3d-ising-conformal-limit/work/two-point-regularity.md): the actual critical-state additive gradient bound \(|G(x\pm e_i)-G(x)|\le16q(\lfloor |x|_\infty/4\rfloor)/|x|_\infty\).
* [Arbitrary-tangent radiality](https://github.com/TheorySwampland/ising-model/blob/5318328d10ccb2f469af4134f4d691abe71783bb/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md): a nonnegative locally integrable covariance, continuous off zero, bounded by \(C/|x|\) at infinity, with cubic symmetry and the coordinate/diagonal reflection positivities is radial. Its original complete independent review is recorded there. This note imports that theorem; it does not independently certify its long complex-analysis proof.
* [Exponent obstruction](https://github.com/TheorySwampland/ising-model/blob/5318328d10ccb2f469af4134f4d691abe71783bb/research/critical-3d-ising-conformal-limit/work/exponent-obstruction.md): the target already forces \(p\le3/2\), and its specified covariance implies (1) by separated smearing and MMS.
* [Scale drift](https://github.com/TheorySwampland/ising-model/blob/5318328d10ccb2f469af4134f4d691abe71783bb/research/critical-3d-ising-conformal-limit/work/scale-drift.md) and [radial mass representation](https://github.com/TheorySwampland/ising-model/blob/5318328d10ccb2f469af4134f4d691abe71783bb/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md): already separate regular variation, amplitude convergence, and law convergence. No claim here replaces those missing estimates.

The native input is MMS, \(c(1+n)^{-2}\le q(n)\le C(1+n)^{-1}\), and critical bubble divergence, as stated in [Duminil-Copin–Panis, 2404.05700v2](https://arxiv.org/html/2404.05700v2), equations (1.6)–(1.7), footnote 1 and Theorem 1.8. Its Theorem 1.3 supplies the nonlinear inequality used below. Axial spectral positivity is supplied by [Aizenman–Duminil-Copin, 1912.07973v4, Section 5](https://arxiv.org/html/1912.07973v4#S5), with the critical free-state passage described in the inherited gradient and scale-drift files. These are three-dimensional auxiliary inputs; no four-dimensional Gaussian-limit result is imported.

## Axial regular variation determines the covariance

Assume axial regular variation at an exponent \(1<p<2\). For large real \(N\), use \(q_N=q(\lfloor N\rfloor)\), and at lattice mesh points define

\[
H_N(x/N)=\frac{G(x)}{q_N}.
\tag{6}
\]

Extend by multilinear interpolation. Choose \(\varepsilon>0\) with \(p+\varepsilon<3\) and \(p-\varepsilon>1\). Regular variation and monotonicity give the elementary power envelope

\[
\frac{q(n)}{q_N}\le C_\varepsilon
\begin{cases}
\big((n+1)/N\big)^{-p-\varepsilon},&0\le n\le N,\\
\big((n+1)/N\big)^{-p+\varepsilon},&n\ge N.
\end{cases}
\tag{7}
\]

One proof uses \(q(2n)/q(n)\to2^{-p}\), iterates the resulting two-sided bound on dyadic scales, and absorbs the finitely many small indices into the constant. The shift by one handles \(q(0)=1\); regular variation also gives \(N^3q_N\to\infty\).

MMS gives \(G(x)\le q(|x|_\infty)\). The inherited additive gradient bound, together with the fixed-ratio regular-variation bounds, therefore gives local equiboundedness and equi-Lipschitz continuity of (6) on every compact subset of \(\mathbb R^3\setminus\{0\}\). Every sequence \(N\to\infty\) has an off-origin locally uniform subsequential limit \(H\).

The nonnegative covariance measures

\[
\nu_N=\frac{1}{N^3q_N}\sum_xG(x)\delta_{x/N}
\tag{8}
\]

have uniformly small mass near zero:

\[
\nu_N(B_r)\le C_\varepsilon r^{3-p-\varepsilon}+o_N(1)
\quad(0<r\le1).
\tag{9}
\]

This follows by summing (7) over cubic shells; the central cell contributes \((N^3q_N)^{-1}\to0\). Therefore the subsequential measure limit is exactly \(H(x)\,dx\), with no contact mass. The same shell estimate gives local integrability, while (7) gives \(H(x)\le C|x|^{-p+\varepsilon}\le C/|x|\) for \(|x|\ge1\).

Stationarity, cubic symmetry, ordinary covariance positivity, and reflection positivity for coordinate and diagonal mirrors pass from (8) to the limit. For reflection positivity, first use compact tests at positive distance from the plane, approximate by lattice tests in the corresponding lattice half-space, and pass by covariance convergence; no lattice-boundary value enters. The inherited radiality theorem now applies to \(H\).

On the positive first coordinate axis, regular variation gives

\[
H(te_1)=\lim_N\frac{q(\lfloor tN\rfloor)}{q_N}=t^{-p}.
\tag{10}
\]

Interpolation errors vanish by the same gradient bound. Radiality hence identifies every subsequential limit as \(H(z)=|z|_2^{-p}\). Compactness and uniqueness imply convergence of the full family, locally uniformly off zero and weakly as tempered covariance measures. Choosing \(N=|x|_2\) yields (2).

To state the field covariance consequence, set

\[
\Psi_N(f)=\frac{N^{-3}}{\sqrt{q_N}}\sum_x\sigma_xf(x/N).
\tag{11}
\]

For compact tests, the double Riemann sum converges away from its collision diagonal by the locally uniform kernel convergence; (9) bounds the collision contribution. The Schwartz extension can be checked in the displacement variable: set \(A_N(z/N)=N^{-3}\sum_x f(x/N)g((x+z)/N)\). Discrete Schwartz convolution bounds give \(|A_N(z/N)|\le C_m(1+|z|/N)^{-m}\) uniformly in \(N\ge1\), for every fixed \(m\), and ordinary Riemann sums give its locally uniform limit \(A(w)=\int f(u)g(u+w)\,du\). The covariance is \(\int A_N\,d\nu_N\). Equations (7)–(9) control its small-displacement and large-displacement tails uniformly, so the compact Riemann-sum limit extends to all Schwartz tests. This gives

\[
\lim_{N\to\infty}\mathbb E\Psi_N(f)\Psi_N(g)
=\iint f(u)g(v)|u-v|^{-p}\,du\,dv
\tag{12}
\]

for all real Schwartz \(f,g\). These estimates hold for real \(N\), so the conclusion covers the full mesh \(a\downarrow0\), not just reciprocal integers. Signed tests follow by absolute domination, not a positivity assumption on \(f,g\).

If (1) holds, \(N^{-3}q_N^{-1/2}\sim A^{-1/2}N^{-3+p/2}\), proving the pure-power covariance implication. Conversely, the separated positive-bump/MMS argument in the pinned exponent-obstruction file gives \(c^2n^pq(n)\to1\) from the required Riesz covariance. This reverse direction needs no pointwise convergence assumption.

One further quantitative consequence of the same argument is

\[
\chi_N\sim I_p N^3q_N,\qquad
I_p=\int_{[-1,1]^3}|u|_2^{-p}\,du.
\tag{13}
\]

Its proof is the measure convergence (8), because the cube boundary has zero limiting mass. Regular variation determines this shape constant even when \(N^pq(N)\) fails to converge.

## Spectral threshold equivalence

The axial representation can first be written as \(q(n)=\int_{[0,1]}u^n\,d\rho(u)\), with \(\rho\) a probability measure. Push its restriction to \((0,1]\) forward by \(s=-\log u\). This gives (3) with total mass at most one; a possible atom at \(u=0\) is irrelevant for \(n\ge1\). The infrared bound makes \(\mu(\{0\})=0\). Since \(Q\) decreases and agrees with \(q\) at the positive integers, (1) is equivalent to \(Q(t)\sim At^{-p}\) for real \(t\to\infty\).

Here is a self-contained proof of the equivalence with (4). If (4) holds, integration by parts gives

\[
Q(t)=t\int_0^\infty e^{-ts}M(s)\,ds.
\tag{14}
\]

After \(u=ts\), the small-\(s\) bound \(M(s)\le Cs^p\) supplies domination, and the complementary tail is exponentially small. Thus \(t^pQ(t)\to A\).

Conversely suppose \(Q(t)\sim At^{-p}\), and define \(\lambda_t(B)=t^p\mu(B/t)\). Its Laplace transform at every \(r>0\) tends to \(Ar^{-p}\). On each compact interval,

\[
\lambda_t([0,R])\le e^R t^pQ(t),
\]

so it is vaguely precompact on \([0,\infty)\). Moreover,

\[
\int_R^\infty e^{-ru}\,d\lambda_t(u)
\le e^{-rR/2}t^pQ(rt/2),
\tag{15}
\]

which makes the Laplace tail uniformly negligible. Every vague limit therefore has Laplace transform \(Ar^{-p}\), and uniqueness of the Laplace transform identifies it as

\[
\frac{A}{\Gamma(p)}u^{p-1}\,du.
\]

Its mass on \([0,1]\) is \(A/\Gamma(p+1)\), and its endpoints have zero mass. Hence \(t^pM(1/t)\to A/\Gamma(p+1)\), proving (4). Uniqueness here can be seen by exponentially damping two candidate measures and applying ordinary finite-measure Laplace uniqueness; no unproved regularity of \(M\) is used.

A genuine remainder estimate would remove the amplitude problem: if

\[
M(s)=Bs^p+O(s^{p+\omega}),\qquad B,\omega>0,
\tag{16}
\]

then (14) gives \(q(n)=B\Gamma(p+1)n^{-p}+O(n^{-p-\omega})\). This supplies the axial amplitude, but the radiality/compactness argument by itself supplies no quantitative rate for its angular error. No estimate of the form (16) has been obtained for this Ising spectral measure.

## What the native estimate actually gives

From \(Q(t)\le C/t\), valid for large real \(t\) by monotonicity between integers,

\[
M(s)\le eQ(1/s)\le Cs.
\tag{17}
\]

For the lower estimate, use \(Q(t)\ge c/t^2\) and split its spectral integral at \(s\):

\[
Q(t)\le M(s)+e^{-ts/2}Q(t/2).
\tag{18}
\]

Choose \(t=K\log(1/s)/s\), for any fixed \(K>2\). The second term is at most \(Cs^{1+K/2}/\log(1/s)\), while the lower bound for the left side is \(cs^2/[\log(1/s)]^2\). The former is negligible, proving the first inequality in (5). Taking \(t=1/s\) would fail: its tail upper bound is order \(s\), larger than the available order-\(s^2\) lower bound. The logarithmic loss records that missing scale separation.

Bubble divergence has an exact scalar spectral expression. By MMS and shell counting,

\[
\sum_xG(x)^2=\infty
\quad\Longleftrightarrow\quad
\sum_{n\ge1}n^2q(n)^2=\infty.
\tag{19}
\]

For the lower comparison use \(G(x)\ge q(3n)\) on a cubic shell of radius \(n\); monotonicity shows that passing from \(q(n)\) to the subsequence \(q(3n)\) does not change convergence of the weighted series. Tonelli and the geometric-series identity give

\[
\sum_{n\ge1}n^2q(n)^2
=\iint\frac{e^{-(s+t)}(1+e^{-(s+t)})}
{(1-e^{-(s+t)})^3}\,d\mu(s)d\mu(t).
\tag{20}
\]

The kernel is comparable to \((s+t)^{-3}\) near zero and is bounded on every region \(s+t\ge\delta>0\). Since \(\max(s,t)\le s+t\le2\max(s,t)\), divergence is equivalent to

\[
\int_{(0,1]}r^{-3}\,d[M(r)^2]=\infty.
\]

The layer-cake identity for \(r^{-3}=1+\int_r^1 3u^{-4}\,du\), applied by Tonelli, makes this exactly equivalent to the integral in (5). This proves (5) for the actual spectral measure, without constructing an auxiliary process.

Finally, the critical specialization of Duminil-Copin–Panis Theorem 1.3 is

\[
q(n)\left[\chi_{4n}
+n\sum_{0\le k\le4n}(k+2)q(k)\right]\ge c_*>0.
\tag{21}
\]

This is more exact-model input than spectral positivity alone. It still does not fix the desired asymptotic. Indeed, conditionally inserting (1), using (13), and summing the power law gives

\[
q(n)\left[\chi_{4n}
+n\sum_{0\le k\le4n}(k+2)q(k)\right]
\sim A^2\left[4^{3-p}I_p+\frac{4^{2-p}}{2-p}\right]n^{3-2p}.
\tag{22}
\]

Every \(A>0\) and every \(1<p<3/2\) makes (22) diverge, so (21) is then satisfied with increasing slack. At \(p=3/2\), it imposes only a lower constraint on the amplitude; \(p>3/2\) is impossible. This calculation is a precise obstruction to treating (21) as an asymptotically saturated equation for the physical exponent or amplitude. It is not a disproof of another use of the underlying current identity, and does not claim these powers are realized by the exact model.

## Conformal consequence and remaining task

The conditional covariance limit in (12) is already covariant under every permitted Möbius map, by the elementary distance identity. That establishes only the second-order portion of the conformal demand. It says nothing about the special-conformal response of the connected four-point function or the higher hierarchy.

The inherited angular Ward analysis already identifies the missing fourth-order statement as invariance of the actual covariance-normalized current connection probability under the four vertex-rescaling directions, with one direction supplied by scale covariance. That is a different input from (4). No implication from the positive transfer spectral measure, (17)–(21), or covariance uniqueness to those current identities has been established.

The exact-model next step in this route would be a spectral threshold asymptotic or a summable deviation from it. The known lower inequality (21) and bounds (5) are too slack to produce one by direct substitution. Even a proof of (4) would still leave full-law uniqueness, non-Gaussianity, and higher conformal covariance to be proved.

The subsequent [logarithmic growth theorem](axial-logarithmic-growth.md), with [independent review](axial-logarithmic-review.md), combines the same transfer representation with the native sliding infrared comparison to strengthen the recorded lower envelope: \(n^2q(n)/\log n\to\infty\) and \(M(s)\log(1/s)/s^2\to\infty\). This improves the lower side of (5), without changing the threshold-asymptotic or full-limit requirements.

The later [endpoint adoption review](endpoint-gaussianity-review.md) verifies the predecessor's conditional Gaussianity theorem at \(G(x)\asymp(1+|x|)^{-3/2}\). The complete non-Gaussian target therefore requires the strict interval \(1<p<3/2\), improving the inherited non-strict bound in the provenance above. The second-moment equivalence proved here retains its stated wider conditional scope; the new exclusion uses higher moments and supplies no missing spectral asymptotic within the strict interval.

The [compensated source dipole](compensated-dipole.md), with [independent review](compensated-dipole-review.md), now represents the source-displacement part of the Ward operator by exact finite ferromagnetic coupling perturbations. Its positive added chord cancels the two-bond contact term before taking a limit. The resulting response is pointwise on coordinate-generic configurations under the inherited derivative theorem, and weak on every separated source region. The accompanying flux identity retains a macroscopic thermal sum and its cutoff terms. Their cancellation against the primary scaling contribution remains missing; a local source-displacement formula is not a symmetry of the full field law.

## Review

An independent reviewer read the complete proof and passed the regular-variation compactness implication, contact estimate, Schwartz extension, threshold equivalence, native spectral envelope, exact bubble-integral conversion, and DCP asymptotic constant. A separate spectral reviewer also checked the spectral formula and the critical specialization of DCP Theorem 1.3 against its primary source. Wording about the spectral kernel's boundedness, the discrete Schwartz convolution, and the real-scale susceptibility notation was clarified during review. The [review record](conformal-audit.md) states the precise scope. The inherited radiality theorem retains its original review scope and is not silently recertified here.
