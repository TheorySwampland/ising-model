# Curvature source check and the unavailable boundary rate

Unit: Ising 3.3.8. Date: 2026-10-08 UTC. This addendum records a targeted source search after the main curvature manuscript was frozen for review. It changes none of that manuscript's claims.

## Original continuity source

The original source underlying Section 7's vanishing plus-boundary magnetization was opened directly:

Michael Aizenman, Hugo Duminil-Copin, Vladas Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://arxiv.org/pdf/1311.1937), *Communications in Mathematical Physics* 334 (2015), 719--742.

Theorem 1.2 supplies the continuity criterion and uniqueness at criticality. The nearest-neighbor reflection-positive example is identified in Section 1.4, and Corollary 1.5 covers reflection-positive ferromagnetic Ising models in dimension greater than two. Its model assumptions and the relevant theorem statements were inspected. The full infinite-current proof was not rederived here. This is a direct primary-source check of the input already cited through Panis in the frozen manuscript.

## A tempting rate is still missing from the checked source

The investigation then asked whether a known polynomial upper bound on plus-boundary magnetization could turn `m_r ->infinity` into a useful quantitative lower bound. The checked recent source was:

Diederik van Engelenburg, Christophe Garban, Romain Panis, Franco Severo, [One-arm exponents of the high-dimensional Ising model, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), dated 16 December 2025.

Its Theorem 1.1 provides a **lower** bound on the wired one-arm probability. The mean-field matching upper estimates apply in dimensions at least four. After Theorem 1.12, the paper explicitly lists a polynomial upper bound on either the free infinite-volume or the wired finite-volume one-arm probability in dimension three as an open problem. Its three-dimensional Theorem 1.12 is a lower bound conditional on existence of the exponent eta. None of these statements provides the upper boundary rate needed below. This is a version-specific source boundary, not an assertion that an exhaustive search of all later work was completed.

## Exact estimate exposing the missing rate

Use the notation of `work/curvature-batch-02.md`. Let `m_ell^+` be the plus-boundary magnetization at the center of the cube of radius `ell`. For integers `R,ell>=1`, put

\[
\theta_{r,\ell,R}
=\left(\frac{[r-1-2(\ell+R)]_+}{r}\right)^3.
\]

The same conditional-mean identity as in the manuscript gives the actual-model lower bound

\[
m_r\ge\theta_{r,\ell,R}
\left[\chi_R-(2R+1)^3(m_\ell^+)^2\right].
\]

Indeed, sum `q_r(u,u+z)>=G(z)-(m_ell^+)^2` over `|z|_infinity<=R` and over the sites whose every coordinate is between `ell+R+1` and `r-ell-R-1`. Both sites then lie at least `ell+1` steps from the exterior. This is a subset of the nonnegative covariance sum defining `r^3 m_r`, so the bound follows directly.

For fixed `R`, first making `ell` large and then `r` large recovers the proved divergence. Choosing `R` as a growing power of `r` requires quantitative control of the upper error involving `m_ell^+`. The available lower one-arm bounds have the wrong direction for this purpose. No polynomial boundary rate was inserted into the curvature proof, and no such rate is used in its all-sublinear Poisson/contact estimate.
