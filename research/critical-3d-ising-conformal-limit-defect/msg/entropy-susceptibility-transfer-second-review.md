# Second review of entropy susceptibility transport

Review date: 2026-10-08. **PASS for the complete actual source (1)–(25).** The `tilted_slab_gluing` reviewer read [entropy-susceptibility-transfer.md](entropy-susceptibility-transfer.md) in full and independently reconstructed the exponential-square estimate, conditional entropy inequality, interior refinement, slab rate, and endpoint amplitude windows. The accepted weighted concentration, matching-law fluctuation, and endpoint entropy interfaces were checked at their stated formulas; their old proofs were not rerun. No correction was needed. This separate review does not edit or replace the primary reviewer's note.

## Physical score square

The physical coefficient vector has value \(2\beta\) on \(m=2N+1\) rungs. Its accepted Hilbert–Schmidt bound gives \(H(d)\le4\beta bq\sqrt m\), while the exact finite-row Schur sum gives \(r(d)\le4\beta b\mathfrak h_N\). The two constants in (5) have the correct endpoint-label and physical-energy factors.

With the chosen minimum defining \(t\), the two parts \(H(d)\sqrt t\) and \(r(d)t\) are each at most \(x/2\). The tail in (6) thus gives the first line of (7). On the possible physical range \(x\le4\beta m\), the linear exponent is at least \(x^2/(32\beta^2bm\mathfrak h_N)\). Also \(\mathfrak h_N\ge1\) and \(C_{\rm sq}=64\beta^2b^2q^2\ge32\beta^2b\), so both terms in the minimum dominate \(x^2/(C_{\rm sq}m\mathfrak h_N)\). Beyond that range the event is empty. This proves the global square tail, rather than extending a local Bernstein quadratic range without justification.

For \(Y=\mathsf X^2/(C_{\rm sq}m\mathfrak h_N)\), integrating \(P(Y>y)\le2e^{-y}\) yields
\(Pe^{Y/2}\le1+\tfrac12\int_0^\infty e^{y/2}2e^{-y}\,dy=3\).
The denominator and constant in (8) are therefore correct. This calculation concerns the bounded finite physical source in its actual canonical background.

## Conditional exponential and entropy direction

The exact conditional-variance identity gives \(0\le U\le\mu(\mathsf X^2\mid\mathscr O)\). Because \(\mathcal V\ge v_0m\) and \(\lambda_N=v_0/(4C_{\rm sq}\mathfrak h_N)\), the exponent \(2\lambda_N/\mathcal V\) is at most \(1/(2C_{\rm sq}m\mathfrak h_N)\). Conditional Jensen therefore passes (8) to the stated exponential moment of \(U/\mathcal V\). The bound \(|Z|\le U/\mathcal V+1\) then proves (11).

The scalar inequality \(e^y-1\le ye^y\), followed by Cauchy–Schwarz, gives
\(\log Pe^{\lambda_N|Z|}\le\lambda_N\|Z\|_2(Pe^{2\lambda_N|Z|})^{1/2}\),
including the factor \(\sqrt3e^{\lambda_N}\) in (12). Dividing the entropy variational inequality by \(\lambda_N\) gives exactly (13). The comparison entropy is \(D(Q\Vert P)\), and the susceptibility function remains computed in the defining \(P\)-law. All variables are bounded for fixed \(N\), so this step needs no unproved uniform-integrability or observation-factorization assertion.

## Interior amplitude

For a defining amplitude \(s\in[\delta,1-\delta]\), every physical tilt parameter \(|a|\le\delta\) stays admissible. Integrating the accepted row variance bound gives (14). Chernoff optimization at \(a=\min\{x/(C_Em),\delta\}\), in both signs, yields the stated minimum of a quadratic and a linear exponent.

On \(x\le4\beta m\), the latter is at least \(\delta x^2/(8\beta m)\), so \(C_\delta=\max\{2C_E,8\beta/\delta\}\) is sufficient for a global square tail. Repeating the previous conditional argument with \(\lambda_\delta=v_0/(4C_\delta)\) proves (16). Only the defining amplitude needs room for two-sided physical tilts in one transport direction. The source correctly requires both endpoints to be interior when applying that estimate in both directions.

## Plane and logarithmic slab

The imported matching-law comparison is to the deterministic unconditional variance, so (17) and (18) bound precisely \(\omega=\|U/\mathcal V-1\|_2\). Substituting the actual opposite endpoint law into (13) proves (19) and the plane statement (1), without changing the susceptibility's defining amplitude.

For \(h\le\gamma\log m\), the first term of the accepted slab constant is at most a model constant times \(m^{1/2+4\beta\gamma}(1+\log m)^{3/2}\). Its Fisher term is \(O_\gamma(\log m)\), and its projected-score term is \(O_\gamma(\sqrt m(1+\log m)^{3/2})\). Dividing by \(v_0m\) proves (21). The strict condition \(\gamma<1/(8\beta)\) is exactly what makes the displayed power negative. The original integer conditions \(0\le h<N\) remain in force; no comparison-law thickness cost is inserted into this matching-law remainder.

## Actual endpoint entropy input and window

Equation (22) agrees exactly with the accepted endpoint entropy theorem, including its original \(W_{N,h}\), the definition \(A=2C_Emd^2\), coefficients \(8,5,4\), and smallness assumptions. It bounds the sum of the two entropy directions, so it can upper-bound either directed entropy needed in (19). No replacement Fisher constant or inferred entropy inequality is used.

In the logarithmic-thickness regime, \(W_{N,h}=O_{\beta,K,\gamma}(\log m)\). Condition (23) implies \(d_N^2\log m=o(m^{-1/2})\), hence \(\varepsilon_{\rm inf}=o(m^{-1/2})\). The entropy logarithm is harmless: for sufficiently small \(x\), \(x\log(1/x)\) is increasing, so an upper bound \(\varepsilon_{\rm inf}\le m^{-1/2}\) gives \(\varepsilon_{\rm inf}\log(1/\varepsilon_{\rm inf})\log m=O(m^{-1/2}(\log m)^2)\to0\). The mixed term is \(\varepsilon_{\rm inf}A\log m=O(md_N^4(\log m)^2)\to0\). The remaining term and both entropy smallness conditions follow as stated. This proves both actual absolute transported limits (24), uniformly over smaller amplitude separations.

For interior defining amplitudes, (16) removes the extra harmonic factor. The accepted entropy window (25) then suffices directly; requiring both baselines interior gives both directions. The plane reformulations of the two amplitude windows have the correct powers of \(N\) and \(\log N\).

All twenty-five equations, constants, transport directions, and asymptotic claims pass. The result reaches the actual opposite endpoint in a wider shrinking window than the order-two density criterion, while retaining the established entropy theorem as an input. It does not enlarge that entropy theorem's window, establish fixed-strength endpoint transport, or turn the relative error into an absolute logarithmic error. Only this second review note was written; no canonical theorem, navigation file, numerical scan, or commit was changed.
