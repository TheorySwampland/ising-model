# Independent review of the running bilinear estimate

Reviewed 2026-10-06. Scope: the full `work/running-bilinear-vector-bound.md`, equations (1)–(32), including its final Schwartz extension, as a statement about the prescribed infinite critical free Ising state. The reviewed text has SHA-256 `cc6dc982aa44ab5af2b35f79f88a86ac759cbe174bab30ade78f79b349c3bf98`.

## Verdict

The universal bound (6), its conditional vanishing statements, native equivalence (23), and Schwartz bound (30) are justified by the displayed proof. No hidden support-radius restriction or small-displacement assumption was found. Two scope corrections should be made before presenting the combined unit: the impossible power-envelope branch identified below, and the Wightman-domain wording in the separate source audit. Neither changes the universal bilinear inequality.

## Exact checks of the proof

* **Source scope, (2)–(3).** Independently reopened [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.1 and Eqs. (3.6)–(3.11), and [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Eq. (1.1), the free exhaustion convention after Eq. (1.2), and footnote 1 after Eq. (1.5). The needed MMS statement is dimension-independent and valid at every positive inverse temperature; the finite switching identity is not a four-dimensional triviality theorem. The repeated-site extensions in the note are correct.
* **Arbitrary offsets, (8)–(15).** The translated-cube rearrangement is valid because superlevel sets of the decreasing cube-radial majorant are nested centered cubes. Summation by parts has the correct shift sign. The difference of endpoint test values is supported on two endpoint cubes, regardless of the length of the interpolation segment. The derivative bound is global. Thus no factor proportional to support diameter or displacement has been lost beyond the explicitly retained displacement-weighted budget \(L_a\).
* **Constants.** Each Wick cross product contributes at most \(2\widetilde B_N\) after Cauchy–Schwarz; the two products and the two possible support cubes give the factor 8 in (14). The cardinality bound is \(a^4|Q_{\lceil R/a\rceil}|\le a(2R+3)^3\). The shell identity in (17) is correct; its comparison follows from \(480m^2-432m-32\ge0\) for integers \(m\ge1\). The initial 125-site block and partial final block are both accounted for.
* **Equivalence (23).** All three implications work with the actual nonnegative two-point function and MMS. In particular the susceptibility-to-axis direction uses \(m=\lfloor N/3\rfloor\), so every point of \(Q_m\) has \(\ell^1\) distance at most \(N\). Neither infrared regularity nor existence of an exponent is being smuggled in.
* **Running normalization, (27)–(29).** The three shell regimes and all strict little-o budgets are arithmetically correct. The estimate applies to the chosen representation and its budget; it does not assert a uniform result for arbitrary rescalings with no budget. Mixed insertions are controlled only when the second factor has uniformly bounded ordinary \(L^2\) norm, exactly as stated.
* **Schwartz extension, (30)–(32).** The product rule and \(1+|k|_\infty\le2(1+|x|_\infty)\) on the support of \(\psi(x-k)\) give (31). Rounding \(k/a\) leaves a cube of radius at most \(1/a+1\le2/a\), uniformly in \(k\). The weights \((1+|k|_\infty)^{-4}\) are summable in dimension three. Nonnegativity of the partition makes the fixed-mesh interchange absolutely convergent; the same sum converges in \(L^2\) by Minkowski. There is no unproved distribution-space convergence step.
* **Order of limits.** At fixed mesh all compact-test supports are finite, even if enormous. Free-box covariance bounds pass through the infinite-state majorant. Finite-box means need not vanish; the proof uses covariance there and obtains exact centering after the infinite free limit. The proof does not incorrectly assume finite-free-box translation invariance.

## Source-scope correction: the branch above three quarters

Section 5 assumes the envelope \(G(z)\le C(1+|z|_\infty)^{-2\Delta}\) for \(1/2<\Delta<1\). Its branch \(\Delta>3/4\) would make the infinite bubble \(\sum_zG(z)^2\) finite. For the actual critical three-dimensional model this contradicts Duminil-Copin–Panis Theorem 1.8, whose proof is given in Eqs. (1.35)–(1.41). That source proves bubble divergence without assuming an exponent.

The branch is algebraically correct for a general covariance obeying the preceding bounds, but it is vacuous for this paper's prescribed critical Ising state. Recommended amendment: retain it only as an abstract shell-sum case and explicitly say it cannot occur here, or restrict the model-specific application to \(\Delta\le3/4\). This does not rule out \(B_N=o(N)\): divergence and sublinear divergence are compatible.

## Raw random fields versus reconstructed local operators

The bilinear note does not conflate them: its theorem is an ordinary Euclidean \(L^2\) statement about the explicit real random variables (5), with stated coefficient budgets. Its conclusion against other insertions uses bounded ordinary \(L^2\) norm. This alone neither classifies every OS-local operator nor rules out different contact extensions, singular counterterms, or approximants outside the budget. The final scope paragraph correctly retains those missing links.

The separate `virial-source-audit.md` also keeps its quartic matching coefficient kinematic and its reflected-channel contraction hypothetical. Its claim that a coefficient can occur at order \(a^2W_i\) must continue to mean compatibility of separated matching data, not existence of the corresponding raw dimension-two random-field smear. Non-tightness of a raw local smear does not by itself exclude a renormalized Wightman operator.

One sentence in that source audit needs a technical correction. The wording “a stress tensor with finite Wightman matrix elements” is unsuitable for [Dütsch–Rehren, arXiv:math-ph/0209035](https://arxiv.org/pdf/math-ph/0209035), §3. Their constructed quadratic form has finite matrix elements on the Wightman domain, while its vacuum norm/fluctuations diverge. Replace that phrase by “a local stress tensor that is a Wightman operator-valued distribution with the vacuum in its domain.”

For complete precision, its reflected-channel definition should also say that \(R\) is an integer lattice separation and the support of \(F_a\) lies in one half-space of the reflection plane (as is eventually automatic for probes centered at the origin whose physical support radius tends to zero). Mere disjointness of an observable and its reflection is not, by itself, the reflection-positivity support hypothesis. This clarification leaves its conditional contraction proof unchanged.

No changes were made to the reviewed proof or the separate source audit during this review.
