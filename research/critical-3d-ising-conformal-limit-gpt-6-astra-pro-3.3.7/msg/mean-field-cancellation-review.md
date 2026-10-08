# Independent review of the mean-field Gaussian input

Unit Ising 3.3.7, batch 003. Reviewer: zero_spectrum. Date: 2026-10-08 UTC.

Reviewed the full [mean-field-cancellation.md](../work/mean-field-cancellation.md).

**Reviewed SHA256:** f6f85b57f8e9770bfc9e306e7b1c40c7c397c11820aafa667ff9570626895fd4.

**Result: PASS.** The Gaussian distribution and all-moment limits, the exponential absolute-moment bound, the two first-order moment corrections, and the normalized fourth deficit are proved for the exact declared coupling. No correction is required.

This is an independent review of the root's binomial proof. The reviewer developed the companion FK/zero-bias argument, which uses the Gaussian proposition as an input, but did not develop this binomial derivation. The FK conclusions are not used as premises of the Gaussian proof.

## Exact coupling and leading scale

For \(J_{ij}=\beta_n/n\),
\[
\sum_{i<j}J_{ij}\sigma_i\sigma_j
=\frac{\beta_n}{2n}(M_n^2-n).
\]
Thus (MC5) is the correct exact magnetization weight; no approximation from a \(\tanh J\) convention enters. With \(s_n=\sqrt{n/\delta_n}\), \(x=m/s_n\) and \(u=m/n\),
\[
u=\frac{x}{\sqrt{n\delta_n}},\qquad
\frac{\delta_nm^2}{2n}=\frac{x^2}{2}.
\]
The parameter window is used correctly: \(\alpha<1/2\) pays for the Gaussian quartic perturbation, while the stronger lower restriction \(\alpha>1/3\) belongs to the companion FK geometry. The first-correction mesh estimate in this particular proof additionally needs \(\alpha>1/5\), which is satisfied by the declared window.

## Stirling formula and global domination

On \(|u|\le1/2\), both lower factorial arguments are at least \(n/4\). Uniform Stirling remainders are therefore \(O(n^{-1})\), and the prefactor is exactly
\[
C_n(1-u^2)^{-1/2},\qquad C_n=2^n\sqrt{2/(\pi n)}.
\]
The prefactor divided by \(C_n\) is uniformly bounded. The entropy series has nonnegative coefficients beyond \(u^2/2\), giving the uniform Gaussian envelope used in (MC7).

For \(|u|>1/2\), the entropy remainder satisfies
\[
I(u)-u^2/2\ge u^4/12>1/192.
\]
The binomial entropy bound consequently proves (MC8), including the endpoints \(m=\pm n\). Multiplication by a fixed power of \(|m|/s_n\), or by \(e^{t|m|/s_n}\), does not spoil the exponential smallness because
\(n/s_n=\sqrt{n\delta_n}=o(n)\). The outer-tail estimate is uniform over all admissible magnetizations.

The mesh is \(2/s_n\). The two possible parity shifts give the same Gaussian Riemann-sum limit. The normalization calculation is also correct:
\[
C_n(s_n/2)\sqrt{2\pi}=2^n\delta_n^{-1/2}.
\]
These bounds prove the distributional and all fixed absolute-moment convergence independently of any fourth-moment criterion. They also give the claimed fixed-\(t\) exponential absolute-moment bounds and convergence.

## The global error in (MC11)

This is the main potentially delicate step. Set
\[
B=\eta_nx^4/12,\qquad
R=n\{I(u)-u^2/2\}-B,\qquad
P=(1-u^2)^{-1/2}(1+O(n^{-1})).
\]
For all \(|u|\le1/2\),
\[
0\le R\le C\theta_nx^6,\quad
|P-1|\le C(\zeta_nx^2+n^{-1}),\quad P\le C.
\]
The following decomposition confirms that no unbounded factor \(B\) is accidentally attached to the prefactor error:
\[
P e^{-B-R}-(1-B)
=(P-1)e^{-B-R}
 +(e^{-B-R}-e^{-B})
 +(e^{-B}-1+B).
\]
For \(B,R\ge0\), the three terms have absolute values bounded by
\[
C(\zeta_nx^2+n^{-1}),\qquad
R,\qquad B^2/2,
\]
respectively. Multiplying by \(e^{-x^2/2}\) gives exactly (MC11). The bound is valid on the entire central interval, including places where \(\eta_nx^4\) is large. It is not only a fixed-\(x\) Taylor estimate.

Each weighted Gaussian error sum is \(o(\eta_n)\), since
\[
\frac{\zeta_n}{\eta_n}=\delta_n,\quad
\frac{n^{-1}}{\eta_n}=\delta_n^2,\quad
\frac{\theta_n}{\eta_n}=\frac1{n\delta_n},\quad
\frac{\eta_n^2}{\eta_n}=\eta_n
\]
all vanish. Gaussian-weighted fixed polynomials have integrable absolute derivatives. Their Riemann-sum error is \(O(s_n^{-1})\), and
\[
\frac{s_n^{-1}}{\eta_n}
=n^{(1-5\alpha)/2}\longrightarrow0.
\]
Both the physical tail from (MC8) and the removed Gaussian tail beyond \(n/(2s_n)\) are negligible at this order. This validates the global use of (MC12).

## Coefficients and variance renormalization

The unnormalized first-order Gaussian integrals are
\[
1-\eta_n/4,\qquad
1-5\eta_n/4,\qquad
3-35\eta_n/4
\]
for the partition normalization, second moment numerator, and fourth moment numerator. Division gives
\[
EX_n^2=1-\eta_n+o(\eta_n),\qquad
EX_n^4=3-8\eta_n+o(\eta_n).
\]
The final variance normalization is essential and is done correctly:
\[
\frac{3-8\eta_n+o(\eta_n)}
     {(1-\eta_n+o(\eta_n))^2}
=3-2\eta_n+o(\eta_n).
\]
Hence \(D_n\sim2/(n\delta_n^2)\), with the original declared coupling retained.

The conditional Jensen bound in (MC13) is also valid:
\[
(E[Y_n^2\mid\omega])^k\le E[Y_n^{2k}\mid\omega].
\]
It gives the moment control needed by the companion FK proof without importing an FK moment estimate. The manuscript appropriately leaves the giant-component theorem and its parameter verification to that companion.

## Scope and provenance

The result is an asymptotic family of finite complete-graph pair ferromagnets. It does not establish a Gaussian limit for the original cubic critical system. Its attribution to the earlier Ising 3.3.5 Gaussian method is appropriate, and it does not import that peer's native/current component results or its stronger process regime.

No numerical or repeated finite test was needed for this review: the exact weight, global domination, error decomposition, mesh exponent and moment coefficients determine the conclusion.
