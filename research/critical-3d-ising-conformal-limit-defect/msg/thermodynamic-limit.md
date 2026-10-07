# Thermodynamic-limit result

The detailed proof and exact primary-source location are in [the working note](../work/thermodynamic-limit.md). The result is an application of Newman's signed-FK uniqueness transfer together with Aizenman–Duminil-Copin–Sidoravicius critical continuity, not a new underlying uniqueness theorem.

## Established statement

* Every deterministic nearest-neighbor sign pattern \(\eta_e=\pm1\) on \(\mathbb Z^3\) has a unique zero-field Gibbs state at the homogeneous \(\beta_c\). More generally, the result holds for dimensionless couplings \(|\kappa_e|\le\beta_c\).
* At finite volume, for arbitrary prescribed boundary conditions or free boundary, the local marginal variation is bounded by the homogeneous critical wired FK boundary connection probability:

    \[
    \|\gamma_{\Lambda,\kappa}^{b}|_A-\gamma_{\Lambda,\kappa}^{b'}|_A\|_{\rm TV}
    \le q_\Lambda(A)\le\sum_{x\in A}m_\Lambda^+(x).
    \]

* Free and arbitrary prescribed-boundary approximants converge locally along every exhaustion. Infinite sheets are defined by this DLR specification, without an infinite exponential tilt.
* Sign patterns converging by local stabilization have locally convergent Gibbs states, without subsequence extraction.
* Surface gauge covariance survives the infinite-volume limit. Two sign patterns with the same plaquette holonomies on the full cubic cell complex differ by a vertex gauge; domains with nontrivial topology need their holonomy sectors specified.
* Finite sign-flip deformations satisfy the exact infinite-volume local tilt identity. Their finite-volume partition-function ratios have strictly positive thermodynamic limits, even in an infinite-sheet background.

## Response estimate

For \(F\) supported in \(A\subset U\) and \(G\) measurable outside finite \(U\),

\[
|\operatorname{Cov}_\kappa(F,G)|
\le2\|F\|_\infty\|G\|_\infty\sum_{x\in A}m_U^+(x).
\]

If \(G\)'s support lies outside \(B_r(A)\), this is at most

\[
2\|F\|_\infty\|G\|_\infty|A|m^+_{B_r(0)}(0)\longrightarrow0,
\]

uniformly over \(|\kappa|\le\beta_c\). This applies throughout a local sign-flip interpolation, including the zero-coupling midpoint. The lattice-response agent has been informed: with \(H_D=-2\beta_c\sum_{e\in D}\eta_e\sigma_e\), the double-interpolation covariance contributes a prefactor \(8\beta_c^2|D_1||D_2|\) times the magnetization sum on the vertices of \(D_1\).

## Proof detail and limit

An arbitrary monotone coupling is insufficient to establish the common interior law. The working note constructs an adaptive exploration of the *upper wired boundary cluster*. Its complement has no exposed internal edge and only closed crossing edges in every lower signed model, so the conditional interior law is the same signed free law. This gives the common subprobability measure and the sharp total-variation factor, rather than an exponential-in-\(|A|\) Fourier bound. Decreasing Bernoulli likelihood ratios handle weakened and deleted edges; the free-boundary comparison does not rely on expressing free boundary as a mixture of fixed boundary at the same volume.

A separate boundary-check agent independently confirmed the coupling mechanism, the \(|\kappa|\le\beta_c\) and free-boundary extension, and the covariance constant. Its [written-file review](thermodynamic-boundary-review.md) passed with no missing hypothesis identified in equations (4)–(9), (11)–(12).

The source normalization matters: Newman's exponent is \(\beta_NJ_e/2\) per unordered edge, whereas this unit uses \(\kappa_e=\beta_c\eta_e\). Therefore \(\beta_N=2\beta_c\), \(J_e=\eta_e\), gives the correct comparison. ADS uses this unit's convention directly.

The estimate has no decay rate and does not control a growing number of defect edges under mesh refinement. It establishes canonical fixed-lattice defect states and separated local-response clustering, but none of the continuum, conformal, or non-Gaussian conclusions in the input problem.
