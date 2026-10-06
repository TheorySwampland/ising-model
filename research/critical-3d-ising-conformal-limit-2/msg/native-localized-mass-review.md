# Review of native mass localization

Date: 2026-10-06. Author: Lacia, independent native-geometry review. The complete [new corollary](native-localized-mass.md) and the imported [native component localization proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md) pass this bounded analytic audit. The latter was read in full together with its self-review. Its two external critical inputs were checked directly in their primary sources. No historical finite checker was rerun, no old-unit file was edited, and no whole-unit or historical review status is imported.

The substantive change is a positive-probability native mass bound inside one fixed multiple of the source scale for every surviving power \(1<p\le3/2\). The remaining geometric gap concerns overlap, not escape of the whole component to an uncontrolled outer volume.

## Finite record comparison

The record includes both ordered marks, the full marked vertex set, and all its occupied internal parity edges. Its factorization is correct: crossing edges have zero occupation and the complement contributes its sourceless parity partition. This uses \(Z_{\rm ev}\), rather than the current partition with its additional cosh factors.

The vertex-insertion formula for \(Z_{\rm ev}(U\cup\{v\})/Z_{\rm ev}(U)\) has only even incident-edge subsets. Every term has a nonnegative coefficient times an even zero-field correlation. GKS increases the existing terms under enlargement of \(U\), while new terms are nonnegative. Thus the insertion ratio increases and \(Z_{\rm ev}\) is log-supermodular. Applying this to \(H\setminus C\) and \(D\) gives the stated ratio direction.

Consequently every inside record obeys

\[
Q_H(r)\le\frac{V_D}{V_H}Q_D(r)\le Q_D(r).
\]

All positive mass of \(Q_H-Q_D\) lies outside the domain. Its total is exactly the exit probability, proving the total-variation equality. On \(k\)-tuples the same sign holds whenever every record is inside, giving the product equality \(1-(1-e)^k\). Coincident marks remain marked singletons or components throughout. The own variance normalizer of each law is essential and is retained.

## Reflected screen

The reconstructed screen uses the correct boundary marginal proportional to \(q_\zeta Z(\zeta)^2\). The normalized boundary polynomials \(p_U\) and \(p_A-p_U\) have nonnegative Walsh coefficients: boundary-edge expansion, zero-field GKS, and the additional nonnegative cosh factors justify this even for a deleted subset. GKS on the boundary graph therefore gives

\[
\sum_\zeta q_\zeta p_U(p_A-p_U)\ge0,
\qquad
\mathbb E r_C^2\le r_{C,0}\mathbb E r_C.
\]

This is an averaged statement. The argument makes no unsupported pointwise comparison in signed fields.

The signed-field covariance expansion is also legitimate. Adding ghost currents and conditioning on the total current preserves its sign under switching; absolute convergence follows by replacing ghost rates by their absolute values. On the event that the marked component avoids the ghost, its internal coefficient is nonnegative and the outside sum is the square of the deleted-domain partition. This yields the common nonnegative component coefficients in the three formulas for \(g-Q\), \(K=g-H_{xy}(B)\), and \(g_0\).

Weighted Cauchy–Schwarz then gives \(g-Q\le\sqrt{g_0K}\). Since \(g_0\le g\), rearrangement yields

\[
H_{xy}(B)\le2Q-Q^2/g\le2Q.
\]

The zero-\(g_0\) case is correctly handled using the nonnegative component sums, without a division. Reflection identifies \(Q=G_H(x,\vartheta y)\). The construction uses both fixed planes of each torus reflection and performs all six face bounds in the same torus. Augmentation bounds escape only; it is not substituted for native intersection.

## Critical law and uniformity

The local parity-cylinder formula in the imported proof has the correct factors. Deleting the finitely observed edges produces a spin tilt \(\exp(-\sum_FK_e\sigma_e)\); converting the remaining partition back to parity cancels precisely the displayed \(\prod_{e\in F}\cosh K_e\). Its remaining spin product is the symmetric difference of the formal source boundary and the observed occupied-edge boundary. Thus it determines each fixed cylinder from local spin moments, including repeated marks.

Critical uniqueness for the present nearest-neighbor model follows from [Aizenman–Duminil-Copin–Sidoravicius, arXiv:1311.1937v3, Corollary 1.4/1.5 and Proposition B.1](https://arxiv.org/pdf/1311.1937v3). Local torus limits and free-box limits therefore coincide. Exit from a fixed box is detected at the first boundary hit using finitely many edges. The torus bound can consequently be passed before any whole-component finiteness assertion.

The sliding inequality has the stated dimension and temperature scope: [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, (5.24)](https://arxiv.org/html/1912.07973v4) applies in \(d>2\), at every \(\beta\le\beta_c\), and all \(s\ge r\ge1\). At \(\beta_c\) its fixed factor is absorbed into \(K\).

The remaining estimates check directly. Cauchy–Schwarz against the radius-\(2N\) spin sum gives

\[
V\ge\frac{W^2\chi_N}{2000KN^3}.
\]

MMS and the cube-volume estimate give \(g(s)\le27\chi_s/s^3\), hence \(g(s)\le27K\chi_N/(sN^2)\) for \(s\ge N\). Substitution of \(s=2(R-N)\) into the six-face bound produces \(324000K^2N/(R-N)\), with no source diffuseness assumption. The resulting bound first proves finiteness at fixed source, then permits the countable complete-record comparison. The source scale and boundary radius remain fixed during each outer-volume limit. Uniformity follows from the displayed inequality, not an exchange of limits.

The imported auxiliary moment-transfer formulas also pass an algebra check: merging FK clusters preserves even incidence; an upper-admissible but lower-inadmissible tuple has at least one upper Wick pairing and no lower one. This gives its moment comparison. With \(R=S-Q\), \(0\le R\le S\), Hölder gives the stated exponent \((m-k)/(m-1)\), and the true finite variance supplies the fourth-defect normalization correction. These auxiliary conclusions are not required for the local mass corollary.

## Local mass consequence

Let \(A_N=\{|\xi|\ge c m_N\}\), for which the reviewed offcritical theorem gives \(Q_N(A_N)\ge1/2\). Then

\[
Q_N(A_N,\ C\subset D_{LN})
\ge\frac12-e_{N,L}\ge\frac12-\rho_L.
\]

Summing the stronger inside-record domination gives exactly the factor \(V_N/V_{N,L}\) in the free-box lower bound. Choosing a fixed integer \(L\) with \(\rho_L\le1/4\) is allowed before \(N\) tends to infinity. The degree-six conversion \(|\xi|\le3|C|\) then gives both local vertex-mass quantiles and local mean mass of order \(m_N\), under the original infinite law and the correctly normalized free-box law.

The attenuation check is independent and correct. Its numerator is at most the globally weakened infinite-volume variance \(V_N/8\), whereas its denominator is at least \((1-\rho_L)V_N\). The ratio is therefore at most \(1/[8(1-\rho_L)]\le1/6\). It concerns all edges of the finite free box, as stated; it does not weaken only that box in the infinite system.

## Defect calculation and remaining gap

For the diffuse source under the two-sided critical power assumption, the infinite-law local mean gives an additional direct consequence of [native-capacity.md, (13)](native-capacity.md#what-the-critical-estimate-would-require). For \(1<p<3/2\),

\[
L_{D_{LN}}\gtrsim N^p,\qquad
\chi_N\asymp N^{3-p},\qquad B_{D_{LN}}\lesssim N^{3-2p},
\]

so

\[
\delta_N\ge\theta_{N,\mathrm{odd,int}}
\gtrsim\frac{N^{4p}}{N^3N^{6-2p}N^{3-2p}}
=N^{8p-12}.
\]

At \(p=3/2\), the mass loss \((\log N)^{-1}\) and bubble factor \(\log N\) instead reproduce \(\delta_N\gtrsim(1+\log N)^{-5}\). These estimates use the infinite-law localized mass directly; they do not transfer a vanishing finite-box bound through an additive total-variation error. The power estimate improves on the inherited GHS bound \(\delta_N\gtrsim N^{-p}\) only for \(p>4/3\).

All these bounds still tend to zero. The local mean alone supplies an overlap first-moment lower bound of order \(N^{2p-3}\), or \((\log N)^{-2}\) at the endpoint. The product-law approximation has an additive error. Neither fact forces a positive limiting native meeting probability. The corollary correctly removes whole-component localization as an additional missing premise, while preserving the native overlap problem.
