# Review of the consolidated endpoint susceptibility theorem

Review date: 2026-10-08. **PASS for the complete actual canonical file.** The `tilted_slab_gluing` reviewer read [work/endpoint-susceptibility-transfer.md](../work/endpoint-susceptibility-transfer.md) in full, including all forty-six equation labels: (E1)–(E25), (D1)–(D18), and (D8a)–(D8c). Both complete proofs were then compared with their previously audited sources. The consolidation retains the full entropy and density arguments, with only equation prefixes, a unified harmonic-factor notation, relative links, and connecting scope and attribution prose. No mathematical or editorial correction was needed.

The source audits precede this canonical audit: the entropy source passed the [primary review](entropy-susceptibility-transfer-review.md) and [independent second review](entropy-susceptibility-transfer-second-review.md); the density source and its subsequent refinement passed the [complete density review](endpoint-density-susceptibility-transfer-review.md). Their accepted input theorems were used at the already checked interfaces. No old underlying proof or numerical verification was rerun.

## Complete proof and equation reference

After removing the E and D prefixes and accounting for the declared \(h_N\mapsto\mathfrak h_N\) notation change in the density section, each complete proof body agrees with its reviewed source. This comparison includes the prose between displays, not only the numbered formulas. Both the entropy proof's direct canonical argument and the density proof's bounded-source limiting argument are present in full.

Every one of the forty-six labels occurs exactly once, and every internal prefixed equation reference resolves to the intended formula. External references retain the numbering of their cited input theorems. In particular, the references to the old entropy theorem's (6)–(7), weighted comparison's (2)–(9) and (16), and plane and slab fluctuation inputs remain external references rather than being incorrectly prefixed. The repeated physical notation is consistent: \(m=2N+1\), \(\mathfrak h_N=2H_{N+1}-1\), and \(v_N^{\min}=v_0m\).

## Entropy proof

The physical row constants in (E5)–(E8) remain \(H\le4\beta bq\sqrt m\), \(r\le4\beta b\mathfrak h_N\), \(C_{\rm sq}=64\beta^2b^2q^2\), and exponential-square moment at most three. The passage from the Bernstein tail to the global square tail still explicitly uses \(|\mathsf X|\le4\beta m\). The conditional-variance inequality and conditional Jensen then give the exponential moment with \(\lambda_N=v_0/(4C_{\rm sq}\mathfrak h_N)\). The small remainder in (E12) keeps the factor \(\lambda_N\omega\), so division by \(\lambda_N\) in the entropy inequality yields exactly (E13).

The direction is \(D(Q\Vert P)\), with the susceptibility still computed under \(P\). Substitution of the actual opposite endpoint therefore proves the claimed transported absolute first moment. The interior argument retains admissibility of every tilt \(|a|\le\delta\), the constant \(C_\delta=\max\{2C_E,8\beta/\delta\}\), and the requirement on the defining baseline only for a one-direction statement. Both defining amplitudes must be interior for the corresponding two-direction conclusion.

The actual plane and slab matching-law norms enter with their deterministic unconditional variance, not their mean conditional variance. At \(h\le\gamma\log m\), the relative slab remainder has exponent \(-1/2+4\beta\gamma\), so the strict threshold \(\gamma<1/(8\beta)\) in (E20) is correct. All integer restrictions and \(h<N\) remain explicit.

Equation (E22) imports exactly the original \(W_{N,h}\), \(\varepsilon_{\rm inf}=W_{N,h}d^2\), \(A=2C_Emd^2\), and the entropy sum \(\varepsilon_{\rm inf}[8+5A+4\log(1/(4\varepsilon_{\rm inf}))]\), with its original smallness assumptions. No new Fisher constant is substituted into that accepted theorem. The universal condition \(md_N^4(\log m)^2\to0\) makes the harmonic factor times this bound vanish; the interior refinement removes that factor and permits \(md_N^4\log m\to0\). Both limits in (E24) are consequently genuine opposite-endpoint absolute first-moment statements with the correct uniformity.

## Density proof

The doubled-row Schur and Hilbert–Schmidt bounds in (D6) retain their exact factors. The Rényi integration kernels have normalized mass \(\alpha/2\), giving (D8), and normalized first moment \(\alpha(\alpha+1)/6\), giving (D8b). The condition \(\eta_N(d)\le1/4\) still implies the weighted third-derivative hypothesis for every auxiliary parameter through two. Thus the variance expansion and both observed upper budgets have the same constants as the reviewed source.

The auxiliary outward models remain finite-volume tools. Canonical passage evaluates bounded fixed-source exponentials in an original admissible baseline, including saturated amplitudes; it does not construct a canonical law at amplitude \(2t-s\). The two-sided expansion (D8b) is explicitly restricted to the complete physical laws. Restriction retains only the upper bound (D8c), and does not replace the unconditional variance by observed Fisher information. The reverse expansion uses its own baseline variance.

The subsequent density pairings preserve \(U_{N,s}\) under \(P_t\), and retain the matching-law Fisher loss in (D13). The order-two and refined coefficient windows, the relative-error normalization, and the slab criterion \(8\beta h+\mathfrak D_N(d)\le(1-\epsilon)\log m\) are unchanged. Their density exponent remains of order \(Nd^2\), as the canonical scope states.

## Companion distinction and destination

The final transport comparison correctly separates the broader entropy-based \(L^1\) window from the narrower all-finite-\(L^r\) conclusion. The latter uses the independently reviewed higher-moment companion, \(md_N^2\le\gamma\log m\) with \(\gamma<2/C_E\), and a fixed density exponent satisfying \(\alpha C_E\gamma/2<1\). It is not asserted throughout the broader first-moment window. Neither argument supplies fixed-strength endpoint transport, a logarithmic bound on the absolute unnormalized susceptibility error, or a homogeneous infinite-source density.

All dependency and review file destinations in the consolidated theorem exist and point to the appropriate material. The later dependency update in [work/plane-susceptibility-higher-moment.md](../work/plane-susceptibility-higher-moment.md#opposite-uniform-endpoint) was also read in its actual file: its endpoint-density link now resolves to this theorem's `variance-refinement` section, and the wording correctly refers to the theorem's observed upper bound. That edit changes no mathematics and completes the canonical dependency without a circular proof: the consolidated density argument does not use the higher-moment companion, which is referenced only for its subsequent application.

All forty-six formulas, both complete proof bodies, equation references, final comparison, and scope pass. Only this independent canonical review note was written; no canonical theorem, navigation file, old pointer, numerical scan, or commit was changed by the reviewer.

## Opening pointer audit

**PASS.** The two subsequently saved opening paragraphs in [the plane fluctuation theorem](../work/plane-susceptibility-fluctuation.md) and [the slab fluctuation theorem](../work/slab-susceptibility-fluctuation.md) were read in their actual files. Their dependency links, actual opposite-endpoint direction, normalized absolute-error description, universal and interior amplitude windows, and slab condition \(h\le\gamma\log(2N+1)\), \(0\le\gamma<1/(8\beta)\), agree with the audited results. The use of \(N\) and \(\log(2N)\) in the asymptotic windows is equivalent to the theorem's \(m=2N+1\) notation. Both paragraphs retain the unresolved fixed-strength or logarithmic target as stated. No correction was needed; no proof was rerun and only this review addendum was written.

The final plane-pointer clarification was also read after saving: it explicitly restricts the matching-law statement to finite \(p\ge2\) and the mixed-law moment convergence to \(8\beta^2K^2|t-s|^2<1\). Both qualifications agree with the higher-moment theorem and pass; the separately stated endpoint windows are unchanged.
