# Critical compact occupation review

Review date: 2026-10-08. This is an independent audit of the complete [contact manuscript](fourth-monotone-contact.md), including the final fixed-scale free-box interpretation after (13). The reviewed target has SHA-256 `b35326e68daff96034132c80c2229ad7df539d7668cf3f8a24923676bc15eddb`. The repository HEAD verified during the audit was `4cb7417031d9f6c0af3560d7a3e21e99cf9a218e`. The reviewer did not author or modify the target manuscript.

**Verdict: pass.** Equations (2)–(13) follow with the stated constants and order of limit. They concern the original critical collision-component mixture of all four fixed source profiles. No convergence of internal current records or infinite-volume vacuum-current construction is required.

## Component reweighting

The complete-component identity is

\[
Q_J=\sum_K a_J(K)\frac{Z_{J,G\setminus K}^2}{Z_{J,G}^2}.
\]

Its intrinsic activity includes the factor two, the four independent source coordinates, their unchanged nonnegative weights, and two currents whose union support connects every vertex of \(K\). Softening an internal window edge multiplies its record weight by \(((\beta_c-s)/\beta_c)^{n_1+n_2}\). Consequently the exponent in (6) is exactly \(-\kappa(s)T_R\), with no factor two missing or added. An activity vanishing at the original positive couplings also vanishes after softening, so restricting the conditional record law to \(a_0(K)>0\) loses no term.

Substitution into the two component expansions gives (7) exactly. The full and complement partition functions use the same normalized current convention; vertex-count constants therefore cancel in each coupling ratio. Differentiating the logarithm gives the factor two and the sign displayed in (8): softening contributes minus the corresponding edge correlation to each log partition function, and the full graph term is subtracted from the complement term. Domain GKS bounds each retained complement correlation by the full graph correlation. For a deleted edge, only the nonnegative full graph term remains. The quotient starts at one and has nonnegative logarithmic derivative, so it is at least one. This proves (9) without any current positive-association input.

The normalization in this calculation is the original critical component law \(\nu_{0,G}\). The four source weights do not become a coupling-dependent choice of profiles or a different source normalizer. Their changed statistical contributions are already included in the exact activity and partition ratios.

## Conditional multiplicity

Conditioning on the source tuple, union edge support, and each color's edge parity fixes all source constraints and the connectedness condition. The remaining restrictions concern one edge at a time. Factorial current weights therefore make the remaining edge magnitude pairs independent, although the two magnitudes on an active even/even edge are not themselves independent after excluding their joint zero state.

For an active edge, the even/even partition sum is \(\cosh^2\beta-1=\sinh^2\beta\), and the odd/odd sum is also \(\sinh^2\beta\). In either case, differentiating its logarithm and multiplying by \(\beta\) gives the total-count mean \(2\beta\coth\beta\). Mixed parity gives partition sum \(\sinh\beta\cosh\beta\) and mean \(\beta(\coth\beta+\tanh\beta)\le2\beta\coth\beta\). Inactive edges contribute zero. These formulas cover every conditional fiber of positive probability.

Removing the conditioning cannot increase the uniform per-active-edge bound. Counting all induced window edges instead of only active ones also gives a valid upper bound. Every such edge has both endpoints in \(K\cap V_R\), and the degree-six lattice satisfies

\[
2\#\{e\in W_R:e\subseteq K\}\le6|K\cap V_R|.
\]

Thus the constant is exactly \(A_c=6\beta_c\coth\beta_c\). Independent mixing over source tuples preserves the estimate. A separate reviewer also reconstructed these conditional fibers and the degree count; no discrepancy was found.

The function \(x\mapsto e^{-\kappa(s)x}\) is convex and decreasing. Jensen first gives the lower bound by the exponential of the mean, and the upper bound on that mean gives the second lower bound in (11). Combining this with (9) yields the left inequality of (2) in the correct direction.

## Critical passage

The [escape theorem](../work/collision-component-escape.md), specifically its component-set construction and (14), applies to the same four fixed nonnegative smooth profiles and gives total-variation convergence at each fixed \(R\). The occupation \(N_R\) is bounded by the fixed finite quantity \(|V_R|\); its exponential therefore passes to the limit. Both fourth deficits are finite spin-moment combinations at this fixed scale, and the softened state is the unique normalized finite-local-tilt state established in the thermal-shell theorem. The limiting critical denominator is positive.

Only the finite-volume inequality after the multiplicities have been removed is passed to this limit. No distribution of those multiplicities, current colors, or complete infinite-volume records is needed. The source-excluding property of the vertex window is also valid: endpoint displacement from a midpoint is at most one lattice spacing, while the fixed physical shell has a positive gap from every source support.

## Tail and mean

On \(N_R\le u\), the exponential in (2) is at least \(e^{-A_c\kappa(s)u}\). This gives (3), including truncation of the upper bound at one. The second Jensen application gives \(e^{-A_c\kappa(s)\mathbb E N_R}\le\mathbb E e^{-A_c\kappa(s)N_R}\). Taking logarithms produces exactly the positive part in (4).

At the proved staircase, substituting the bound \(CR^{-4}\) gives the first inequality in (12) because the chosen threshold contributes the factor \(R^2\). The same logarithm gives \((4\log R-\log C)/(A_c\kappa_R)\) for the mean. Replacing the threshold coefficient two by a fixed coefficient below four gives \(CR^{a-4}\); a negative coefficient merely makes the occupation event empty at large \(R\).

## Clearing transform

Independent site clocks at rate \(A_c\kappa_R\) give conditional avoidance probability \(e^{-A_c\kappa_RN_R}\) at time one. Since \(s_R\to0\), their per-site rate tends to zero. To obtain (13), put \(X=e^{-A_c\kappa_RN_R}\). For fixed \(t>0\) and sufficiently large \(R\), the power \(p=t/\log R\) belongs to \((0,1)\). Concavity gives

\[
\mathbb E X^p\le(\mathbb E X)^p\le(CR^{-4})^{t/\log R}
=\exp\left(-4t+\frac{t\log C}{\log R}\right).
\]

This proves both displayed bounds in (13). In each finite outer box the exact vacuum-clearing identity identifies this transform with the averaged remaining deficit divided by its original deficit. Total-variation convergence of the component-set laws and convergence of the denominators give the stated fixed-\(R\) free-box limit. The manuscript's final wording correctly takes that limit before \(R\to\infty\), and does not infer a law of infinite-volume vacuum-current records.

## Scope

The proof establishes a compact occupation lower tail, its mean consequence, and a compact clearing transform for the actual critical component under the unchanged four-source mixture. The scale \(\log R/\kappa_R\) comes from the previously proved mass-based staircase. The argument supplies no comparison of this scale with \(R\), no conclusion that \(\mathfrak m(s)/s\) diverges, and no positive continuum fourth amplitude. These limitations are accurately retained in the manuscript.

The verification is analytic. No new asymptotic input, numerical experiment, source-profile modification, or manuscript correction was needed.
