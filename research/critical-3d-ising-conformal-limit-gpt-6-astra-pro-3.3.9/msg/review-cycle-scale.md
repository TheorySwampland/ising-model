# Independent cycle-scale review

Unit: **Ising 3.3.9**. Batch 08. Reviewer: patch_response. Date: 2026-10-09 UTC.

**Verdict: PASS. No mathematical correction required.**

The reviewer read the entire frozen [cycle-scale.md](../work/cycle-scale.md), including the new CS14a and CS24a--CS24b conditional fluctuation/pressure comparison. The checked version is:

- UTF-8 bytes: 28,744.
- LF count: 486.
- SHA256: 1a41661b73582a2ee553d63866ea2264610aff17b232cea72b425776097511fb.
- Git blob: c2b96eafc86eca0f32854a6834abc84174f35ee7.

The reviewer is not an author of the cycle manuscript and did not edit it. No program was run as mathematical evidence; uv-run Python was used only to verify the frozen file identity.

## Finite proof

1. **Arbitrary real field on the forest.** Integrating branches off a tree path produces real effective fields. The exact binary transition coefficient in CS7 lies between zero and \(\tanh J\) for every such field. The Markov-chain covariance factorization includes the initial spin variance; its bound by one gives CS8, including coincident vertices. Distinct forest components remain independent. Thus CS9 has the asserted nonnegative-source scope, with the stated absolute-source fallback for signed weights.

2. **Feedback-pin sensitivity.** Replacing repeated incidences of one feedback spin by individually fixed leaves is only an interpolation between the two actual conditional laws. At every intermediate step the unfixed graph is still the same forest with real fields. The leaf-path contraction gives the coefficient \(2\tanh J_{su}G_F(u,x)\), and summing the direct source plus all incident contributions gives exactly CS1 and CS12. No full-graph two-point function is substituted for the forest kernel in that identity.

3. **FKG variance compression.** CS12 makes both \(\ell+g_{\mathbf b}\) and \(\ell-g_{\mathbf b}\) increasing. The actual marginal of the ferromagnetic model at arbitrary real fields inherits FKG. Its covariance of those two functions is precisely \(\operatorname{Var}\ell-\operatorname{Var}g_{\mathbf b}\), since the cross terms cancel. Combining this with conditional variance gives CS2. The proof does not need any general loopy-graph covariance domination at signed fields.

4. **Conditional pressure and fluctuation.** At zero field \(g_0\) is odd and has a symmetric law. Comparing a pin configuration to its global flip by the single-coordinate bound proves \(|g_0|\le\sum_s a_s\). At each fixed pin configuration, the conditional centered source has susceptibility at most the zero-field free-forest variance along every real source field. Integrating gives the conditional MGF upper bound; Jensen gives its lower bound one. Averaging after multiplication by \(e^{h g_0}\) proves CS14 and the two-sided CS14a. These formulas retain the zero-field marginal of the feedback spins and keep \(g_0\) fixed.

The cases of an empty feedback set, empty forest, isolated vertices, zero edges and vanishing retained source have the stated conventions.

## Cubic scale estimate

The reviewer checked CS15--CS29 directly.

- The unique forest path has length at least its ambient \(\ell^1\) distance, and \(\tanh J_e\le\tau<1\). Thus the summable lattice kernel \(k(z)=\tau^{\|z\|_1}\) is a valid uniform envelope. The constant 7 in CS17 correctly includes the direct source and at most six boundary incidences. The \(\ell^1\), \(\ell^2\) and pointwise bounds in CS18 follow by positive convolution.
- CS19 reverses the positive source sum before counting remote feedback vertices. Its tail is independent of the number of distant vertices, which is essential for arbitrary outer graph size.
- In CS21 the block convolution is at least \((r+1)^3\) on the centered cube. Reflection of one block variable changes the displayed \(u+v\) convolution into the covariance of two translates. Cauchy--Schwarz and exact translation invariance then give the factor \(8\chi_{2r}\). The argument is valid for every position of the second block and hence proves a whole-space row bound.
- CS23 correctly combines that row bound with the source convolution envelope. The subsequent estimate \(v_H\le C_fN^3+C_f\chi_n\mathcal A(S)\) preserves the original infinite-state variance in its denominator. No pointwise finite-free lower estimate is needed.
- CS25 counts feedback vertices within a fixed lattice enlargement of the actual source support. Selecting the enlargement first and then using \(\chi_n\to\infty\) gives the claimed extensive count without a regular-scale or boundary-regularity assumption.
- Removing one endpoint from each non-tree edge makes a feedback set of size at most the cycle rank, including disconnected graphs and isolated vertices. For CS28 the set consisting of that local feedback set plus every vertex outside the enclosing window has a forest complement. The outside part is paid by the exponential source-distance tail, so remote cycles cannot satisfy the local lower requirement.
- The componentwise \(\ell^2\) estimate in CS29 has a single factor \(r_j\), not \(r_j^2\): \((\sum_{s\in S_j}a_s)^2\le |S_j|\sum a_s^2\). Summation over components retains only the source's squared mass. Therefore arbitrarily many separate components of bounded cycle rank still have the vanishing variance fraction in CS30.

The original source is restricted explicitly if the retained graph does not contain it. The constants are independent of the outer graph and all scale statements keep real \(N\) with the stated integer rounding.

## Conditional approximation and magnetic scope

For CS24a, \(Y=E_H(X\mid\sigma_S)\), so the residual second moment is the conditional variance and is bounded by \(V_F/V_N\). The pressure bracket is the normalized CS14a, with no differentiation of its inequality.

For CS24b, both \(X\) and its conditional expectation \(Y\) have the same variance-\(q_{N,H}\) Gaussian MGF proxy: the latter follows by conditional Jensen. Hölder controls every convex combination in the exponential interpolation, giving the factor \(e^{q_{N,H}(\operatorname{Re}z)^2}\). The final use of \(q_{N,H}\le1\) is in the valid direction. This proves the displayed complex estimate for the actual nonlinear predictor.

No Lee--Yang property is asserted for that predictor. It is also not substituted for the field-dependent conditional expectation used to prove CS2 at nonzero field. CS31 concerns the actual tilted feedback marginal and the fixed sensitivity coefficients \(a_s\), which is the correctly stated interface.

CS32 follows from the retained source's positive Ising law in the original normalization. When the variance fraction goes to zero, its raw source law genuinely collapses in that normalization. CS33 uses \(0\le K_H\le2\) and the inverse-square Lee--Yang sum \(q_{N,H}/2\); its lower bound \(\sqrt{V_N}\rho_{1,H}\ge\sqrt{2/q_{N,H}}\) has the correct normalization. It bounds the retained graph's certificate and does not bound the original graph's fourth deficit.

The high-temperature affine cycle-space count in CS34 is valid: every odd-boundary subgraph contains the marked path, there are exactly \(2^r\) such subgraphs in the connected component, and the denominator is at least one. The radius cutoff in CS35 then yields a cubic bound in \(r+1\); its weaker role relative to the weighted forest compression is stated correctly.

## Source and conclusion boundary

The adopted original-model interfaces are the previously reviewed BS variance/scale comparison and critical susceptibility divergence. This review checked their use and retained their fixed source and state hypotheses; it does not claim a fresh audit of every primary ancestor.

The result is a necessary extensive local cycle condition for source-variance retention, together with a rigorous conditional forest fluctuation compression. It does not provide a dense-cycle positive fourth amplitude, nor prove sufficiency of the cycle count. The manuscript's complete-target limitations and its distinction between actual source laws and nonlinear conditional predictors are accurate.
