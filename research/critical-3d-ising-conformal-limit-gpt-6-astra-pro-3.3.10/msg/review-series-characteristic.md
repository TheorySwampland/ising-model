# Narrow independent review: SD33a and SD33b

Date: 2026-10-09. Reviewer: /root/weyl_contact. Scope: only §6 of [series-decoration.md](../work/series-decoration.md), especially the newly added joint characteristic response SD33b. The reviewer read the definitions SD25–SD30 and the previously established bounds SD10/SD12 to check their use, but did not independently re-review those earlier bounds, other chapters, or finite checks.

## Verdict and uniformity

Status after author revision: the reviewer read back the three requested clarifications in §6. The common s-neighborhood bounds, direct conditional-kernel differentiation for noncylinder old probes, and the bounded measurable H convention are now explicit. The quantifier issue is closed; no additional change is requested by this review.

The SD33a source derivative and the SD33b characteristic response estimate are correct under the stated real-Schwartz-test, fixed-normalization and bounded-tangent hypotheses, interpreted locally uniformly along the parameter path. More explicitly: on a common open s interval, let every θ_x(s) be differentiable, with

$$
\varepsilon\le\theta_x(s)\le1-\varepsilon,\qquad
|\partial_s\theta_x(s)|\le B
$$

uniformly in x and in the meshes under consideration. Let b_a and the test functions be independent of s. These conditions imply uniform q_x^{-1}, q_x and \partial_sq_x bounds by the explicit smooth function q(θ) in SD25–SD26. They also justify the exchange of the infinite sum/product with the s derivative. A bound on the derivatives only at one isolated parameter value would not by itself justify that exchange. The initial recommendation to make the common-neighborhood uniformity explicit has been implemented and read back.

The old-spin multiplier H may be any measurable function of the old configuration, may depend on a, is independent of s, and satisfies |H|≤1. In particular it includes every fixed finite joint characteristic multiplier of old fields, with fixed real Fourier parameters. No moment estimate for those old fields is needed here.

## 1. SD33a is the derivative of the conditional mean

Write

$$
r_x=(1-\theta_x)\sigma_x+\theta_x\sigma_{x+e_1},
\quad z_x=a(x+\theta_xe_1),\quad c_x=b_af(z_x).
$$

The old-spin marginal is independent of s and the calibrated conditional mean is r_x. Thus, with any fixed old-spin F for which the pairing is integrable,

$$
\partial_s\mathbb E[\Psi_a^{\rm dec}(f)F]
=\mathbb E\!\left[F\,\partial_s\sum_xc_xr_x\right].
$$

Now \dot r_x=\dot\theta_x(\sigma_{x+e_1}−\sigma_x) and
\dot c_x=b_aa\dot\theta_x\partial_1f(z_x). This gives SD33a exactly. It includes the explicit 1/q_x derivative because it differentiates the calibrated mean, not the uncalibrated new spin.

For the first term, the edge flow has coefficients b_a\dot\theta_x f(z_x), whose squared sum is O(b_a²a^{-3}) uniformly in the microscopic θ pattern. SD10 therefore supplies its L^p bound C|b_a|a^{-3/2}.
For the second term, collecting the endpoint coefficients gives a possibly rough signed source of size at most C|b_a|a(1+|ax|)^{-8}; there are at most two contributing edges per site. SD12 gives the same L^p bound. In particular

$$
\left\|\partial_s\sum_xc_xr_x\right\|_1
\le C_f|b_a|a^{-3/2}.
$$

No external field moments enter this last bound. Hölder with the stated F then gives SD33a's paired estimate.

## 2. The one-site characteristic remainder

Conditionally on the old spins, τ_x has mean q_xr_x and ζ_x=τ_x/q_x. Hence exactly

$$
m_x=\mathbb E[e^{ic_x\zeta_x}\mid\sigma]
=\cos u_x+i q_xr_x\sin u_x,\qquad u_x=c_x/q_x.
$$

For real c_x, |m_x|≤1 because it is an actual characteristic function. For sufficiently small |b_a| (depending on the fixed test and q lower bound), |m_x−1|≤C|c_x|. Differentiating explicitly gives

$$
\begin{aligned}
\dot m_x-i\partial_s(c_xr_x)
={}&-\sin u_x
 \left(\frac{\dot c_x}{q_x}
       -\frac{c_x\dot q_x}{q_x^2}\right)\\
&+i r_x\dot q_x(\sin u_x-u_x\cos u_x)\\
&+i q_x\dot r_x(\sin u_x-u_x)
 +i r_x\dot c_x(\cos u_x-1).
\end{aligned}
$$

The real line is bounded by C(|c_x\dot c_x|+c_x²). The imaginary lines are bounded by C(|c_x|³+c_x²|\dot c_x|), hence by the same displayed bound when c_x is uniformly small. This proves

$$
|\dot m_x-i\partial_s(c_xr_x)|
\le C(c_x^2+|c_x\dot c_x|).
$$

The replacement actually needed in the product is slightly different:

$$
\dot m_x
=i\partial_s(c_xr_x)m_x+\epsilon_x.
$$

Its additional error has size at most
|\partial_s(c_xr_x)|\,|m_x−1|
≤C(|c_x\dot c_x|+c_x²).
Therefore the claimed bound on ε_x is correct. Crucially this replacement never divides by m_x; zeros of an individual characteristic factor cause no problem.

## 3. Product derivative, bounded multipliers and the final rate

For any finite set of new vertices,

$$
\partial_s\prod_xm_x
=i\left(\partial_s\sum_xc_xr_x\right)\prod_xm_x
+\sum_x\epsilon_x\prod_{y\ne x}m_y.
$$

All product factors have modulus at most one. Multiplication by H retains that bound. Therefore

$$
\left|\partial_s\mathbb E\!\left[H\prod_xm_x\right]\right|
\le\left\|\partial_s\sum_xc_xr_x\right\|_1
+C\sum_x(c_x^2+|c_x\dot c_x|).
$$

The leading term is controlled by the unweighted L¹ estimate in §1, even though H\prod m depends on σ and on s. No weighted Gaussian-domination assertion is used. The remaining deterministic sums satisfy

$$
\sum_xc_x^2\le C_f b_a^2a^{-3},\qquad
\sum_x|c_x\dot c_x|
\le C_f b_a^2a\,a^{-3}\le C_f b_a^2a^{-3}
$$

for 0<a≤1, by bounded physical displacement and Schwartz summability. This proves SD33b with precisely
C_f(|b_a|a^{-3/2}+b_a²a^{-3}).
It is a direct derivative estimate, not a differentiation of a previously obtained O-error.

For several decorated fields of this same model/path, fixed real Fourier parameters replace f by their fixed real linear combination. For any finite set of old fields, take
H=exp(iΣ_jt_jΨ_a(g_j)).
It has modulus one and is independent of s. Thus the theorem gives the full finite joint characteristic response involving old fields and the decorated fields, with a constant depending on those fixed Fourier parameters/tests. No uniformity over unbounded Fourier parameters is asserted or needed.

## 4. Differentiation and infinite-volume order

At each fixed a, uniformly in σ and in the common s neighborhood,

$$
\sum_x|c_x|<\infty,\qquad
\sum_x(|c_x|+|\dot c_x|)<\infty.
$$

The bounds follow from the same Schwartz envelope, since θ and \dotθ are uniformly bounded. Consequently \prod_xm_x converges uniformly in σ and s. The differentiated product series also converges uniformly: |\dot m_x|≤C(|c_x|+|\dot c_x|) is summable and every other factor has modulus at most one. Standard dominated differentiation then identifies the derivative of the infinite product with the displayed series at fixed a.

The clean formulation for arbitrary bounded measurable H is to keep the original infinite free law μ fixed and use the conditionally independent new-spin product kernel. The preceding uniform domination allows both its expectation and its derivative to pass to the infinite new-spin set. This does not require weak convergence of finite-box laws against an arbitrary nonlocal measurable H.

For the particular finite old characteristic multipliers in the statement, their Schwartz spin sums also converge uniformly under finite spatial truncation at fixed a. One may therefore derive the formula in finite free boxes, pass first to the prescribed old free state with the finite truncated probes, and remove the truncations by the same domination. This agrees with the conditional-kernel construction.

These exchanges are all at fixed a. The subsequent a-uniform Gaussian error estimate comes from SD10/SD12 as used in §1. The review does not introduce a simultaneous volume/mesh limit, a moment assumption for the characteristic multipliers, or pathwise differentiation of the added spins.
