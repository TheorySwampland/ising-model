# Review of the higher plane susceptibility moment

Review date: 2026-10-08. **PASS for the complete saved source (1)–(28).** The `tilted_slab_gluing` reviewer read the actual [higher-moment source](plane-susceptibility-higher-moment.md) in full and independently reconstructed its new conditional-exponential estimate, tail argument, normalization, finite-observation passage, and mixed-law consequence. The established outward row covariance and logarithmic-moment interfaces were checked in their source; the earlier plane fourth-cumulant, variance-coercivity, and mixed Rényi proofs were used as accepted inputs. No correction was needed. This verdict covers the saved core only; the announced separate endpoint-density theorem and any subsequent endpoint addendum are not included in this audit.

## Two-parameter real estimate

The raw coefficient vector for \(sY_++tY_-\) has squared Euclidean norm \(s^2+t^2\). On the stated square \(|s|,|t|\le\rho/2\), that norm is at most \(\rho^2/2\), so the accepted outward covariance bound applies at every point of the square, not only along its diagonal. The mixed derivative in (7) is therefore bounded by \(8b^2z_N/N\). The centered logarithmic moment in (8) follows from the same real variance bound along the radial line to \((s,t)\), with zero first derivative at the origin.

In a reflected finite free box, the two normalized half scores have identical conditional distributions and are conditionally independent given the full central plane. This gives both second-moment identities in (9). Their ratio is at least one by variance nonnegativity. Integrating the mixed derivative over the rectangle with corners \((0,0)\) and \((s,s)\) proves the asserted bound on \(\Delta(s)\), including negative \(s\).

The normalization constants are exact: \(A_*a^2=1/32\), \(A_*a^2/2=1/64\), and \(8b^2a^2=2b^2\rho^2\). Hence \(\operatorname{Var}M_{\pm a}\le\varepsilon_N\) with the coefficient in (10). Taking the average of the two centered random variables gives \(\operatorname{Var}W\le\varepsilon_N\); its mean is at most \(e^{1/64}\). No independence between \(M_a\) and \(M_{-a}\) is assumed.

## Positive tail and real moment

The power series of \(x\mapsto\cosh(a\sqrt x)\) has nonnegative coefficients and is convex on \([0,\infty)\), so conditional Jensen gives \(W\ge\cosh(a\sqrt r)\). The threshold satisfies \(r_0/A_*=32[\log(4M_0)]^2>1\). On its upper tail, \(W-\mu W\ge e^{a\sqrt r}/4\). Maximizing \(x^pe^{-2a\sqrt x}\) at \(\sqrt x=p/a\) yields exactly \(C_p^{\rm tail}=16(p/(ea))^{2p}\) for every real \(p\ge2\). Thus (14) controls the entire upper-tail moment by the variance from (11).

In (15), division of the accepted physical fourth-cumulant bound by \((2\beta)^4N^2\) gives \(R_N/N+8K^4z_N^2/N^2\). Likewise division of the physical cross-half covariance by \(4\beta^2N\) gives \(c_N=2K^2z_N/N\). These factors are correct.

For \(r\le r_0\), both \(r\) and its mean \(v\) lie in \([0,r_0]\), so the bounded part of the centered \(p\)-moment is controlled by \(r_0^{p-2}\operatorname{Var}r\). Above the threshold, \(|r-v|\le r\). The second inequality in (16) uses \(g^2\le r\), and its lower part is bounded by \(r_0^{p-1}\mu g^2\). This proves both claims without restricting \(p\) to integers. After taking roots, the fixed threshold contributes only model constants and \((C_p^{\rm tail})^{1/p}=O_{\beta,K}(p^2)\), uniformly over \(p\ge2\). The logarithmic powers and the \(N^{-1/p}\) factors in (17) follow.

## Projection and canonical limit

The physical normalization in (18) is \(U_{\rm fin}=8\beta^2N(r-g^2)\). With \(H_{p,N}=4\beta^2N A_{p,N}^{1/p}\) and \(B_{p,N}=4\beta^2N G_{p,N}^{1/p}\), this gives precisely (19). The full observed score is \(A_0+4\beta\sqrt N\,g\), so its \(L^{2p}\) norm squared is bounded by \((4\beta+2\sqrt{B_{p,N}})^2\), as in (20).

The tower decomposition (21) retains the nonnegative conditional variance of the full-plane score. Its \(L^p\) norm is at most the squared \(L^{2p}\) norm just obtained. Thus the explicit sum \(\mathcal T_{p,N}\) in (22) is sufficient for every finite observed subset, with no observation-size factor.

The limit order is sound: fix the bounded source and the finite observation first, use canonical local convergence and positive finite-energy denominators, and then exhaust the plane. Bounded-source conditional first and second moments converge in every finite moment; their conditional variances consequently converge in \(L^p\). This passes the estimate without asserting conditional independence across a canonical infinite plane. The centered bound in (23) correctly keeps the factor two for general \(p\). The deterministic central term is uniformly absorbed using \(N^{1-1/p}\ge\sqrt N\) and \(1+\log(2N)=O(\sqrt N)\), establishing the prefactor uniformity claimed in (1).

## Mixed-law direction and scope

Equation (25) is Hölder with the density \(dQ/dP_u\) in \(L^2(P_u)\) and the susceptibility fluctuation in \(L^{2r}(P_u)\). The latter is still the susceptibility computed in the original \(u\)-law. Dividing the moment bound by the lower variance \(v_N^{\min}\asymp N\) and raising it to the \(r\)-th power produces \(N^{-1/2}(1+z_N)^{3/2}\), independently of fixed \(r\) in the exponent. The outgoing physical mixed-law density then contributes exactly \(e^{L_Nd^2/2}\).

The resulting power of \(N\) is \(-1/2+4\beta^2K^2d^2\), giving the strict threshold and fixed-margin statement in (27)–(28). Absolute polynomial moments are controlled, not merely a signed expectation. Both endpoint susceptibilities can be used because the same mixed law has the two required outgoing density estimates. None of these steps substitutes an opposite uniform endpoint for the mixed law.

All twenty-eight saved equations and the stated scope pass. Only this independent review note was written; no canonical theorem, navigation file, numerical scan, or commit was changed.

## Actual endpoint addendum audit

**PASS for the subsequently saved (29)–(34) and updated scope.** The complete actual source was read again after the endpoint section was saved. Its underlying [endpoint-density theorem and variance refinement](endpoint-density-susceptibility-transfer-review.md#variance-refinement-audit) had first received a separate complete actual-file audit, including all orders \(1<\alpha\le2\). The present verdict covers the resulting full higher-moment source (1)–(34).

The imported constants in (29) and observed upper budget in (30) agree exactly with the audited density refinement. In particular, the baseline-variance expansion is not imported as an observed Fisher expansion; only its valid upper bound is used after restriction to the plane. Both endpoint orientations, saturated admissible amplitudes, and the condition \(\eta_N(d)\le1/4\) are retained.

For \(\kappa_\alpha=(\alpha-1)/\alpha\), the density has \(L^\alpha\) norm \(\exp(\kappa_\alpha D_\alpha)\), and its Hölder conjugate is \(1/\kappa_\alpha\). Applying that conjugate to the \(r\)-th power of the fluctuation requires the susceptibility moment \(p=r/\kappa_\alpha\). Because \(1<\alpha\le2\), this is at least \(2r\ge2\), within the already proved real-moment range.

The normalized \(p\)-moment contributes \(N^{-r/p}(1+\log(2N))^{3r/p}\). Since \(r/p=\kappa_\alpha\) and \(m=2N+1\) is comparable to \(N\), this is exactly the power and logarithm in (31). The remaining fixed \(p^2\) factor is legitimately absorbed into a constant depending on \(r,\alpha\). The density multiplies this by \(\exp(\kappa_\alpha\widehat{\mathfrak D}_{N,\alpha})\). Criterion (32) therefore gives \(m^{-\kappa_\alpha\epsilon}(1+\log m)^{3\kappa_\alpha}\), as in (33). The source correctly distinguishes this moment from its \(r\)-th-root norm.

For every fixed \(0\le\gamma<2/C_E\), there is a fixed \(1<\alpha\le2\) satisfying \(\alpha C_E\gamma/2<1\). Under (34), \(\eta_N(d_N)\to0\) and \(md_N^3\to0\), with the displayed logarithmic rates. The leading density coefficient is consequently \(\alpha C_E\gamma/2<1\), supplying a positive margin in (32). The same fixed exponent works for every fixed finite \(r\); only the harmless moment constant changes. This proves the claimed uniform convergence under actual \(P_t\), and reversing the roles uses the separately established reverse density bound.

The function transported is always \(U_{N,s}\), normalized by its defining \(s\)-law variance. The separate fixed-amplitude mixed-law result remains distinct. The improved coefficient \(2/C_E\) concerns the same shrinking amplitude scale and is not advertised as an improvement of endpoint entropy continuity or as a fixed-strength endpoint result. All six new equations and the revised scope pass without correction.

## Canonical actual-file review

**PASS for the complete actual canonical file (1)–(34).** After the complete source and its additions had passed the written audits above, the reviewer read [work/plane-susceptibility-higher-moment.md](../work/plane-susceptibility-higher-moment.md) in full and compared it with the reviewed source. All thirty-four equations, constants, proof steps, real-moment uniformity, finite-observation limit order, mixed-law consequence, actual endpoint Hölder exponents, amplitude window, and scope agree.

The four dependency paths correctly resolve from the canonical location, including the separately reviewed endpoint-density source and its variance-refinement anchor. The remaining changes concern source and review attribution. No mathematical or editorial correction was needed. This is an independent audit of the actual promoted file, distinct from the source author's promotion-equivalence check. No old input proof was rerun, and only this existing review note was changed.
