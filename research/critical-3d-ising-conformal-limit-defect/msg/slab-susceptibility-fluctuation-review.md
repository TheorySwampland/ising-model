# Review of complete-slab susceptibility fluctuation

Review date: 2026-10-08. **PASS for the complete source (1)–(24).** The `tilted_slab_gluing` reviewer read the complete actual [slab source](slab-susceptibility-fluctuation.md), after completing the separate [plane-core audit](plane-susceptibility-fluctuation-review.md), and independently reconstructed the new boundary comparison, finite-observation passage, constants, and mixed-law transport. No mathematical or editorial correction was needed. The earlier Fisher, source-moment, canonical-stability, lower-variance, and outgoing Rényi proofs were used as established inputs, without rerunning them.

## Same conditional variance and density change

At finite transverse width, the complete observed slab separates the two exterior half-lines. The central score is measurable, and each exterior conditional variance depends only on its adjoining physical boundary slice. This gives (8) without any assertion that the two boundary slices are independent.

For the upper boundary, the reference source interval \([2h-N,N]=[h-n,h+n]\) has exactly \(2n+1\) rungs and is reflected about \(h\). The actual source adds precisely \(2h\) rungs below it. Since each physical rung energy has magnitude \(2\beta\), the added score has absolute value at most \(4\beta h\). Its normalized exponential tilt is therefore bounded above by \(e^{8\beta uh}\le e^{8\beta h}\), as in (10).

Both actual and reference laws have identical upper-half couplings, including their boundary interaction. The extra source lies strictly below that boundary. The same function \(v_+\) is thus their upper conditional variance. Under the reflected reference, the corresponding plane susceptibility is exactly \(2v_+\); its centered \(L^2\) bound is \(T_n\). Changing the boundary distribution costs the square root of the density bound, giving \(\operatorname{sd}_{\mu_{N,u}}v_+\le e^{4\beta h}T_n/2\).

The lower reference on \([-N,N-2h]\) has the matching properties. The triangle inequality in the actual law gives \(e^{4\beta h}T_n\) for the standard deviation of their sum. This verifies (11)–(13), including the factors two and the exponent. No conditional variance is compared pointwise between different exterior specifications.

## Fisher and fourth-moment contribution

The explicit \(F_{N,h}\) in (3) matches the accepted uniform finite-width Fisher constant, including \(M_*=48e^{1/16}(2\beta/\rho)^4\) and \(C_B^*=\sqrt{d_*e^{d_*}M_*}\). The exact total-variance identity gives
\(\mu U_{N,h,u}^{\rm strip}=\mathcal V_{N,u}-I_{N,h}^{\rm strip}(u)\).
Combining this mean displacement with the standard deviation bound proves (15); it does not set the mean conditional variance equal to the unconditional variance.

The full centered physical source has \(2N+1\) row terms. Its imported \(L^{p_N}\) bound therefore has factor \(2\beta\sqrt{2N+1}/\rho\), exactly as in \(\mathcal W_N\). Conditional Jensen transfers it to the slab score. Interpolation with squared \(L^2\) norm at most \(F_{N,h}\) gives \(\|\ell_{\rm slab}\|_4^2\le J_{N,h}\), with the displayed exponent \(\vartheta_N\).

For the asymptotic bound, \(F_{N,h}=O(h+\log(2N))\) and \(F_{N,h}\ge C_E>0\) uniformly in both thickness regimes. The residual factor \((\mathcal W_N/F_{N,h})^{1/(p_N-2)}\) is bounded because \(p_N-2\ge2\log(2N)+2\). This proves (19) and all three terms in (6). At fixed thickness the first and third terms have order \(\sqrt N(1+\log(2N))^{3/2}\). When \(h=o(\log N)\), \(n\sim N\) and the exponential thickness factor is \(N^{o(1)}\), giving the claimed \(N^{1/2+o(1)}\) bound. No uniform polynomial thickness claim is made.

## Actual complete-slab passage

For any finite observed set \(D\) within the slab, (17) is the exact conditional-variance decomposition. The expectation of the full-slab conditional variance contracts in \(L^2\), after subtracting the same unconditional variance. The additional conditional variance of the slab score is bounded in \(L^2\) by its fourth norm squared. Thus (15)–(17) give precisely
\(e^{4\beta h}T_n+F_{N,h}+J_{N,h}\), with no observation-cardinality factor.

The transverse limit is taken at fixed source, thickness, and finite observed set. Only finitely many joint probabilities and bounded-source moments occur; their conditional denominators stay positive by finite energy. The canonical finite-observation law consequently inherits (18). Exhausting the physical slab then uses bounded-source martingale convergence of the conditional first and second moments, including their squares in \(L^2\). This proves the first norm in (5); minimizing distance to constants gives the centered norm. The finite-strip boundary decomposition is not asserted in the canonical infinite-width law.

## Mixed-law orientation and bulk normalization

The outgoing cost \(C_{\rm out}=16\beta\max\{s,t\}h+L_n d^2\) is the accepted bound on \(D_2(Q_{s,t}\Vert P_{N,h,s})\), and similarly toward endpoint \(t\). Pairing its centered density with the susceptibility centered under that same endpoint gives (21), with \(\sqrt{e^{C_{\rm out}}-1}\). The susceptibility function itself remains computed under the stated endpoint law.

The lower bound (22) has the correct physical normalization: the raw row variance lower bound is multiplied by \((2\beta)^2\), yielding \(2\beta^2\operatorname{sech}^2(6\beta)(2N+1)\). Pairing the deterministic-variance comparison in (5) directly with the uncentered density gives \(e^{C_{\rm out}/2}\), proving (23).

If \(h=o(\log N)\), the thickness factors from both the fluctuation bound and the outgoing density comparison contribute \(N^{o(1)}\). The logarithmic part of the density cost contributes \(N^{4\beta^2K^2d^2}\). Thus the normalized error has exponent \(-1/2+4\beta^2K^2d^2+o(1)\), exactly (24). The strict threshold and its uniform-gap version follow. This is transport to the actual mixed complete-slab law, not to the opposite uniform endpoint law.

## Scope verdict

All twenty-four equations, constants, order-of-limit statements, and claimed regimes pass. The extension proves an averaged complete-slab fluctuation bound and a normalized bulk cancellation under an actual mixed law for the stated thickness and amplitude ranges. It retains the unresolved uniform-endpoint transport and does not claim logarithmic endpoint entropy. Only this independent review note was written; no canonical file, navigation file, numerical scan, or commit was changed.

## Canonical actual-file review

**PASS.** The complete [canonical slab theorem](../work/slab-susceptibility-fluctuation.md) was subsequently read in full and compared with the reviewed source, after the source audit had preceded promotion. All twenty-four equations, source intervals, density and moment constants, conditional-variance identities, finite-observation passage, normalized mixed-law cancellation, and scope are unchanged. Its canonical plane input was also independently read in full and passed. Only dependency paths and source, review, and author-promotion attribution differ from the source.

No mathematical or editorial correction to the actual canonical file was needed. This is the independent reviewer's complete canonical audit in addition to the source audit above, distinct from the author's equivalence check.

## Logarithmic thickness addendum review

**PASS for the actual source and canonical additions (25)–(27).** Both saved versions were read, together with the explicit integer domains newly supplied in (1). Their new equations and arguments agree. The established core (1)–(24) was used as the input to this narrow audit, without rerunning its proof.

For fixed \(\gamma\ge0\), the assumptions \(N\ge1\), \(0\le h<N\), and \(h\le\gamma\log N\) give \(1\le n\le N\). In (6), replacing \(n\) by \(N\) in increasing factors and absorbing \(h\) into \(\log(2N)\) bounds the first term by the right side of (25); the Fisher and interpolated moment terms satisfy that bound as well. This requires no comparison \(n\asymp N\). At \(N=1\), the thickness condition forces \(h=0\), so every displayed logarithm and source length remains valid.

Writing \(m=\max\{s,t\}\), the fluctuation factor contributes \(e^{4\beta h}\), and half the outgoing density cost contributes \(e^{8\beta mh}\). The source logarithm contributes \(N^{4\beta^2K^2d^2}\), while the variance denominator contributes \(N^{-1}\). Their product gives exactly the exponent
\(-1/2+4\beta^2K^2d^2+(4\beta+8\beta m)\gamma\)
in (26), for either stated endpoint susceptibility. The remaining factors are uniformly bounded using \(d\le1\) and \(L_n\le L_N\). The ensuing strict convergence condition is therefore correct.

Finally, \(m\le1\) makes the sufficient uniform-margin condition in (27) precisely \(8\beta^2K^2d^2+24\beta\gamma\le1-\varepsilon\), with the asserted rate \(N^{-\varepsilon/2}[1+\log(2N)]^{3/2}\). The explicit requirement \(\varepsilon>0\) is sufficient; values making the parameter set empty cause no exceptional case. All transport remains to the actual mixed law \(Q_{s,t}\), and no opposite-endpoint susceptibility or logarithmic entropy estimate is inferred.

The two authorized opening pointers were also read in their actual files. The [sparse observation opening](../work/sparse-observation-line-transfer.md) accurately points to the dense cube result and retains its sparse-union scope. The [mixed slab entropy opening](../work/mixed-slab-entropy.md) correctly links both fluctuation results, states the logarithmic-thickness sufficient condition, and retains the unresolved endpoint transport and logarithmic entropy. No correction was needed.
