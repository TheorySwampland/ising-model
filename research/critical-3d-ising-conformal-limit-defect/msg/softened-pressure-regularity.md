# Softened pressure regularity result

Research date: 2026-10-08. The actual softened-seam pressure regularity question is resolved at second order. The canonical proof is [softened-pressure-regularity.md](../work/softened-pressure-regularity.md); its independent limit and constant audit is [softened-pressure-regularity-review.md](softened-pressure-regularity-review.md).

## Actual theorem

Let \(\mu_t\), \(0\le t\le1\), be the canonical critical signed state with the full source row \(e(k)=\{(1,0,k),(1,1,k)\}\) changed from coupling \(-\beta_c\) to \(\beta_c(2t-1)\). For \(X_k=\sigma_{(1,0,k)}\sigma_{(1,1,k)}\), put \(m(t)=\mu_tX_0\) and

\[
\chi(t)=\sum_{j\in\mathbb Z}
\operatorname{Cov}_{\mu_t}(X_0,X_j).
\]

The series converges uniformly, its sum is continuous, and the line pressure satisfies

\[
p\in C^2([0,1]),\qquad
p'(t)=2\beta_c m(t),\qquad
p''(t)=4\beta_c^2\chi(t).
\]

The endpoint derivatives are one-sided. With
\[
c_\beta=\operatorname{sech}^2(6\beta_c),\qquad
\chi_*=1+\frac{2\pi^2}{3}K_{\rm IR}^2,
\]
one has \(c_\beta\le\chi(t)\le\chi_*\). The finite-width pressures and the actual finite-segment pressures converge uniformly with their first two derivatives.

The earlier integrated susceptibility inequality improves to the exact identity

\[
\int_0^1\chi(t)\,dt=\frac{a_\beta}{\beta_c},
\qquad a_\beta=-m(0)=m(1)>0.
\]

The endpoint geometric symmetry remains \(p(t)=p(1-t)\), \(p(0)=p(1)=0\), and

\[
-2\beta_c^2\chi_*\,t(1-t)
\le p(t)
\le-2\beta_c^2c_\beta\,t(1-t).
\]

## Why the derivative limit is now justified

The all-background signed energy product theorem supplies
\[
|\operatorname{Cov}_\kappa(X_i,X_j)|
\le2K_{\rm IR}^2|i-j|^{-2}
\]
at every point of the admissible interpolation, uniformly in the finite free approximation. In a homogeneous longitudinal state, transfer positivity makes these covariances nonnegative. Uniqueness and locally convergent coupling fields give joint continuity in \(t\) and the transverse exhaustion. The uniform summable tail then prevents susceptibility mass from escaping to long distances or concentrating in the coupling parameter.

For the actual finite-segment pressure, no infinite Markov identity is needed. Truncate longitudinal separations, discard a fixed neighborhood of the two segment ends, compare the remaining local covariances to their homogeneous counterparts, and then take the limits in that order. The written proof gives an explicit error in terms of the known boundary modulus \(m_c(R)\). Its zeroth and first derivative anchors at \(t=0\) are exact.

## Fluctuation and fidelity interface

The independently checked [fluctuation theorem](softened-energy-fluctuation.md) proves a uniform-in-\(t\) Gaussian central limit theorem for
\[
N^{-1/2}\sum_{k=1}^N[X_k-m(t)],
\]
with variance \(\chi(t)\). Every moment converges uniformly, and real Laplace transforms converge uniformly on compact parameter intervals. A direct spatial fold gives association for all softened fields; endpoint stochastic-order comparisons and the original endpoint determinant bounds provide the exponential integrability missing from an outward dominated-coupling argument.

For full finite-source Gibbs laws, the relative-entropy and affinity rates are the corresponding Bregman and midpoint gaps of \(p\). In particular the unit source has both entropy rates \(2\beta_c a_\beta\) and affinity exponent \(-p(1/2)>0\).

These are full-configuration statements. The physical transfer Perron derivative instead requires the squared resolvent weight
\[
\beta_c^2\int
\left(\frac{1+\lambda}{1-\lambda}\right)^2d\rho_t(\lambda).
\]
The proved pressure curvature controls the first inverse-gap moment, not this second one. It therefore does not establish a positive translated Perron overlap, finite ground-state fidelity susceptibility, or a vector/displacement tangent. No regularity outside \(t\in[0,1]\) is asserted.

All work in this batch is confined to new proof and review files. No old checks, navigation edits, or commits were performed.
