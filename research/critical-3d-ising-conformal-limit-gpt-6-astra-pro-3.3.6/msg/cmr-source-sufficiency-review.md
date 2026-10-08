# Nonparticipant review of CMR source sufficiency

Unit: Ising 3.3.6. Reviewer: endpoint-bridge contributor. Author: root. Verdict: **PASS** for (CMR1)–(CMR14), the exact finite observation and normalization, and the stated actual critical and fixed summable-source extensions. No mathematical revision is requested.

Reviewed mathematical freeze of [cmr-source-sufficiency.md](../work/cmr-source-sufficiency.md): SHA-256 8882be6ef6d28c37598dcaed0b82d87fde98129c40b1a64ec75274d3700d41cf.

Final canonical manuscript SHA-256: 27f0adb470e3d75a9bd168a948acd30d036aa631107053e669e7778bdbd8b16a. The author subsequently changed only the closing review/provenance metadata; the mathematical content (CMR1)–(CMR14) and critical/summable scope remain the reviewed freeze.

The reviewer did not participate in the CMR manuscript's development. The review began only after freezing the separate endpoint-authored edge-response manuscript; that manuscript is not used to prove any CMR claim. The root's subsequently mentioned possible two-independent-FK-union identification is outside this review and is not an input. No numerical enumeration was needed.

## Primary-source and inherited-input audit

I independently opened the [fixed CMR arXiv v1 PDF](https://arxiv.org/pdf/cond-mat/9806312v1), and read the zero-field representation on printed pages 4–6, equations (5)–(11), including the edge expansion, parity constraint, finite free-graph component count, and blue/red occupation probabilities. Their couplings have been translated correctly into the manuscript convention that \(J_e\) already includes inverse temperature. The finite CMR construction and count are explicitly credited as classical. No grey-percolation theorem or spin-glass result is required.

The original-current coupling and complete blue-component passage are inherited at the separately reviewed scope of [current-fk-completion.md](../work/current-fk-completion.md), canonical SHA-256 7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5. The sharper information input is [fk-source-information-sharpening.md](../work/fk-source-information-sharpening.md), canonical SHA-256 1f4d525ac80ac392a80e4d21e242d5db32076ad2cb3620afc8353f355166453f. This review does not reclassify those inputs as new CMR contributions or repeat their integer-current exhaustion proof.

## Independent edge and component reconstruction

Put \(a=\sigma_u\sigma_v\), \(b=\tau_u\tau_v\). The three possibilities give
\[
\begin{array}{c|c|c}
(a,b)&q_uq_v&\text{original edge weight}\\ \hline
(1,1)&1&e^{2J}\\
(1,-1)\text{ or }(-1,1)&-1&1\\
(-1,-1)&1&e^{-2J}.
\end{array}
\]
With \(B=e^{4J}-1\), \(R=e^{2J}-1\), the proposed expansion is respectively
\[
e^{-2J}(1+B)=e^{2J},\qquad
e^{-2J}(1+R)=1,\qquad e^{-2J}.
\]
Thus, conditional on the spins, blue and red occupation probabilities are \(B/(1+B)=1-e^{-4J}\) and \(R/(1+R)=1-e^{-2J}\) on their mutually exclusive eligible cases. Red eligibility depends only on \(q\), so its same conditional product kernel may be appended after \((q,\Omega)\) is known. There is no missing closed-edge factor.

For a fixed disjoint red/blue pair, blue edges impose equality of both replicas; a red edge imposes only a reversal of \(q\). One can assign \(q\) if and only if the number of red edges around every occupied cycle is even. On a compatible pair there are exactly \(2^{k_g}\) such overlap assignments. For every one of them, \(\sigma\) may be chosen independently on each blue component, giving \(2^{k_b}\) assignments, and \(\tau=q\sigma\) is then determined. Thus the exponent in (CMR5) is \(k_g+k_b\), including isolated vertices. Red edges impose no additional relation between these blue-component first-spin choices.

Summing the edge expansion and then the spins yields the original \(Z_J^2\). Two elementary independent checks retain the absolute normalizer. With no edges and \(n\) vertices, \(k_g=k_b=n\), giving \(4^n=Z_0^2\). On the graph consisting of one edge, the empty, blue and red contributions before the common exponential factor are
\[
16,\qquad4(e^{4J}-1),\qquad8(e^{2J}-1).
\]
Their sum is \(4(e^{2J}+1)^2\), and multiplication by \(e^{-2J}\) gives \(16\cosh^2J=Z_J^2\). This verifies (CMR3)–(CMR5) with the manuscript's actual finite free-boundary convention.

## Source law, sufficiency and hidden marks

Let \(K_R(dR\mid q,\Omega)\) denote the normalized red kernel. The inherited marked output identity becomes exactly
\[
\mathcal Q^\sharp(dx,dy,dq,d\Omega,dR)
=\frac{w_xw_y}{C}\,1_{\{x\leftrightarrow y\text{ in }\Omega\}}\,
\mathcal B(dq,d\Omega)K_R(dR\mid q,\Omega).
\]
Summing the ordered marks, including \(x=y\), produces \(U/C=\rho(\Omega)\). Thus the density on the complete augmented observed record is unchanged, proving (CMR6). There has been no replacement of the original mark law \(w_xw_yG_J(x,y)/C\), no extra source normalizer and no additional vacuum current.

Since \(\rho\) is measurable with respect to the blue graph alone, disintegration gives
\[
\mathcal Q^\sharp(dq,dR\mid\Omega)
=\mathcal B^\sharp(dq,dR\mid\Omega)
\]
on the stated full source-measure set. Integrating \(\rho\log\rho\) proves every entropy equality in (CMR8); the marginal distributions of \(\rho\) also remain identical for all the cited moment bounds. This proves statistical sufficiency only for the unforced observed source comparison with marks and currents hidden. It does not turn the marked or integer-current observation into a free refinement.

Conditioning the marked identity on the complete uncoloured pair \(\mathcal G\), its connectivity indicator is already known, and the denominator is \(U\). This gives exactly (CMR9). In particular the component choice has weight \(W_D^2/U\), followed by the product of the two normalized within-component weights. The diagonal contributes \(w_x^2/U\) on every background, so the posterior has no undefined zero denominator at a fixed nonzero source.

## Marked sign and uncoloured geometry

The original construction assigns a fair sign to the marked current component. The blue augmentation contains this component and preserves its allocation sign. The joint density of \(S=\pm1\) and the observed record is therefore \(\rho_\pm/2\), not \(\rho_\pm\). This supplies the normalization needed for both the forced-sign comparison and its posterior.

The global transformation \(\tau\mapsto-\tau\) changes \(q\) to \(-q\) and preserves both spin-edge products of the second replica. It leaves blue eligibility, red eligibility and every fixed coin outcome unchanged. The base law is invariant. Under it
\[
\eta=\frac1C\sum_Dq_DW_D^2
\]
is odd, while \(\mathcal G\) and \(\rho\) are invariant. Consequently \(E(\eta\mid\mathcal G)=0\) and each forced density projects to \(\rho\). This proves both equality of the two conditional geometric laws and independence of \(S\) from the entire uncoloured geometry, (CMR11)–(CMR12).

Bayes' formula gives
\[
\mathcal Q^\sharp(S=\pm1\mid q,\mathcal G)
=\frac{\rho\pm\eta}{2\rho},\qquad
E(S\mid q,\mathcal G)=\frac{\eta}{\rho}.
\]
The red kernel is independent of \(S\) after \(q,\Omega\) are fixed, so
\[
I(S;\mathcal G)=0,\qquad
I(S;q,\Omega,R)=I(S;q,\Omega)\le H(S)=\log2.
\]
These prove (CMR13)–(CMR14). The manuscript correctly does not infer independent overlap signs on blue components after conditioning only the blue graph. The finite independent overlap choices used in the component count are on grey components after the full pair is fixed.

## Actual critical and fixed summable-source scope

The new infinite-volume step is a normalized countable product kernel appended to already identified actual measures. For any bounded measurable test, integrating against the common kernel directly preserves the original Radon–Nikodym density. Standard Borel disintegration then proves the full conditional and entropy statements. It is unnecessary to identify a new quenched Gibbs specification or to select orientations on infinite grey components.

For comparison with the original finite free-box construction, a new red cylinder has a bounded conditional expectation depending on finitely many allocation variables and the already retained original cylinder. This passes through the established local limit. Countable-cylinder generation identifies the complete augmented law. The nonlocal blue numerator and marked connectivity use the separately proved complete blue root-component passage, not a claim that finite red cylinders determine eventual grey components in total variation.

Global flip invariance passes in the actual spin/coin construction. Testing bounded geometry functions proves its conditional symmetry on the full infinite observation, so the fixed-sign geometry and posterior arguments remain valid without a grey finiteness hypothesis.

For a fixed nonnegative summable \(w\), the same-background truncated source is the original experiment conditioned on both retained marks lying in \(A\). Appending the common red kernel leaves this conditioning identity intact. With the marks still observed, the total-variation distance is exactly \(1-C_A/C\), because the conditioning event is measurable in that record. After marks are hidden, contraction gives the corresponding upper bound; the manuscript makes this distinction correctly.

Finally, \(U-U_A\le W^2-W_A^2\), and the positive diagonal lower bound persists once \(A\) contains one positive weight. The normalized densities, posterior denominators and their logarithms therefore pass at this fixed source. The order is the inherited finite-source critical limit followed by \(A\uparrow\mathbb Z^3\); no estimate uniform in a later diverging real scale is asserted. The finite \(2^{k_b+k_g}\) count is not interpreted as an infinite partition product.

The source identities, exact sufficient observation and sign-independence claim are accepted. They do not establish a nonnegative physical-loss telescope, grey nonpercolation, an inverse current/FK containment estimate, or a positive macroscopic fourth-deficit amplitude. Those limitations are accurately stated in the reviewed manuscript.
