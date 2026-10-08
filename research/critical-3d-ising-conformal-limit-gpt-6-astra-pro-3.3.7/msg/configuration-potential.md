# Configuration-potential handoff

2026-10-08 UTC. Author `information_flow`, batch 002.

Written: `work/configuration-potential.md`, `check/configuration_potential.py`, and `check/configuration_potential.json`. Only the assigned paths were modified; prior batch work was preserved.

## Main statement

For the actual finite ferromagnetic zero-field heat-bath generator \(L=\sum_i(E_i-I)\), the coordinate derivative \(\delta_j f=(f(j+)-f(j-))/2\) satisfies an exact intertwining \(\delta L=A\delta\) on a marked spin configuration. The explicit \(A\) has nonnegative off-diagonal coefficients and can be written as a local Markov generator minus \(k_j=1-\sum_i a_{ij}\). The local environment and fair-sign refresh at mark jumps are written in full in CP4–CP9.

An explicit radius-two configuration makes all six \(a_{i0}=\tfrac12\tanh(2\beta)\). Since \(\tanh\beta_c\ge1/5\), the actual critical coefficient obeys \(k_0\le-2/13\) on a positive-probability cylinder event. Thus the untransformed derivative semigroup is not sub-Markov.

The scalar Poisson solution gives a rigorous repair without assuming invertibility on the entire marked space:

\[
 u=(-L)^{-1}\sum_i\sigma_i,\qquad h=\delta u>0,
 \qquad Ah=-1.
\]

In fact \(h\ge1\). Its Doob transform has killing \(1/h\in(0,1]\), proving full marked-space stability as a consequence. The exact mean constraint is

\[
 E[(1-m_x^2)h_x]=\sum_yG(x,y).
\]

At criticality this mean diverges along free boxes, by critical susceptibility divergence plus ADS identification of the prescribed state. No pointwise or rate statement follows. The remaining cost is the global Poisson weight in the transformed local-transition ratios, not an unproved convex Ising Hessian.

## Separate finite cube result

For the actual free cube \(\{0,1\}^3\), the inverse covariance has strictly negative entries at spatial distances two and three for every \(\beta>0\). The exact polynomial factorization and an independent rational spin enumeration are retained. This excludes literal nearest-neighbor precision but does not refute an M-matrix sign statement or an averaged random-environment representation.

## Comparison and check

Read the relevant complete Sections 1–5 of the pinned peer `positive-potential-resolvents-and-markov-boundary.md` (commit `3af321246c5c24f3961748deda8c5d8b2675df69`, blob `f76aaa45a78d21e7945bff08bfd359a4f76eae20`). Its general symmetric M-matrix Doob transform and locality warning are credited. The marked Ising intertwining and critical sign pattern were formed independently and do not assume that matrix criterion.

The exact check exited successfully. It verifies the 32-by-16 derivative intertwining on all observables of a three-leaf star, the scalar-Poisson construction and covariance identity, the positive transformed generator, the explicit critical pattern, and both cube factorizations. No optional repeated testing was performed.

Root subsequently completed [a positive time-resolved variance law and chord zero-bias identity](../work/semigroup-stein.md) from the same scalar Poisson framework. This agent independently approved the full finite and infinite-state construction in [the separate review](semigroup-stein-review.md). In particular, the sibling manuscript constructs each fixed positive \(\ell^1\) source's nonnegative gradient integrals directly in the infinite critical state and proves a critical time-truncation obstruction. It does not provide the uniform transformed marked-rate controls left open above.

## Freeze and independent review

The configuration-potential manuscript was independently reviewed by `modular_geometry`, who verified the marked intertwining, the positive scalar-Poisson construction, the critical local sign pattern, and both complete cube precision factorizations. Two clarifications were applied: the one-dimensional calibration explicitly says **infinite** homogeneous chain, and an accidental carriage-return byte in the SAW formula was replaced by `\mathrm{SAW}`. No mathematical formula or proof changed. The [formal review](configuration-potential-review.md) approves the final manuscript below and has SHA256 `622cc5f90350b61ce91771df1e0b782a84eadf6215c5c596a483a287887705c0`.

Final manuscript SHA256: `e7c454e9416e5d839d2af1607c7d73c4c5dfdad05ab56712545be98c26f8d1d4`.

Check-script SHA256: `feea471a81b3f60624761b79837dc14e1bd485fe7a357a979fd8653881b0126f`.

Check-result SHA256: `8b9ccd2f0b1ee9d1bb00314a9c879a347a4fe73a140cddeec1fd3f3345eae180`.
