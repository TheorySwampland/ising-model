# Independent reporting-scope review of the fifteenth-batch synthesis

Research date: 2026-10-06 UTC. Reviewer: interaction branch of unit 3.3.2. This is a separate review of the root synthesis, with independent equation checks against the frozen main manuscripts. It is not a new proof of the original conformal-limit proposition.

## 1. Reviewed object, correction, and decision

The complete initial scope report was read:
batch15-root-scope-review.md, 25,731 bytes, 329 lines, SHA256
06a804a5ab071b0e4a3b62130c6300d14ce978cab898b38feb9fcf195f4e101c.
The reviewer identified one omitted reporting qualifier in its summary of the PF27 aggregate estimate. The original PF proof already required
\[
R\ge6(n+1),\qquad C_\kappa(n+1)R^{-\kappa}\le1,
\qquad 0<\kappa<1/3.
\]
Those conditions are necessary before replacing the exponential relative-ratio bound by the stated linear error. Root restored them explicitly and stated that the subsequent power-window regimes satisfy them eventually. The corrected paragraph was read and its bytes verified.

**Final reviewed report:** batch15-root-scope-review.md, 25,916 bytes, 329 lines, SHA256
a555f7810455f31a6ac01c5b2e0bd8ddefce2385137d518fc0f01ff155bf7fbc,
computed Git blob 4031a6b3d9d3231b6a71b4ac23acf0b8f5d5cc25.

**Decision: accept the final report as a mathematical scope synthesis.** BS1–BS20 agree with the frozen main results with their stated and referenced hypotheses. The new unwired diagnostic BS12–BS14 is reconstructed below, including repeated positions at the root. The report correctly distinguishes that algebraically available identity from the new exterior replacement. Its retained-history limitation BS9/RV22 is essential and correct. The fixed normalization, full field law, persistent non-Gaussianity, final OS conjunction, and full conformal hierarchy remain open.

No author proof, frozen ledger, existing review, or repository file was modified by this reviewer. Root made the reporting-qualifier correction. This file is the only new artifact of this review task.

## 2. Exact reading and source scope

The review reread the complete original input/problem.md of unit 3.3.2, blob
f6353098d2c237c8bab5945f08eb0496ab962083 at the fixed mathematical checkpoint
6a427f00b537682e2eef2cadf3c0a1dd7f38467f.

All six main mathematical manuscripts were read completely in this branch, either in the preceding independent interaction/Palm work or during this review:

| Staged main manuscript | Bytes | SHA256 | Computed Git blob |
|---|---:|---|---|
| batch15-amplitude-first-exit-flux.md | 24538 | 4190d50403616063c2a45bc2816fdaeb56f40dd59e05658a01e5a977cdb2a694 | a357ff0c805537def97466337fc055883bb03897 |
| batch15-amplitude-deletion-potential.md | 10782 | 8d3489fab7bfffcc6313d95dc3fb762f7979541d9ecc43f947b6d2aa01166ded | b1637ba8ca7d3910f3b9879e1c89f98625366a9e |
| batch15-root-remote-deletion-prefix-variation.md | 16035 | 2d4e6f1e946026e78b33ff948919145cf045d2e37a2854fdcf368744f5edc098 | 7f1639bf6042ef778dae2f49feba84d2c0587901 |
| batch15-radial-pair-palm-signed-flow.md | 28218 | a07afb6222807a51e336c6f5faf2f1fb11c0cf9e13878f827fc48acde720c2f3 | 201495cc415022cb4c2ef8d9d768270151648749 |
| batch15-radial-complete-odd-annular-bound.md | 18285 | c2b4b5f392e3569686e0701521a46f6438cd336f3acf36e0b27e898f34c7fc85 | e914ebde3788557dea94110e54ba1e09b63390a3 |
| batch15-interaction-total-fiber-capped-interaction.md | 37571 | 220ded8d52081e4d38c8bee2602762a2d81c20f52d84e2a1836454e6d38b2b3b | 7110980745bd65e1ec35e45b35b5dc6b9dcdc9c7 |

For the remote-deletion manuscript, the complete 15,937-byte core, SHA256
45f0e3b7ea84c612e37d83f0ad19a84341089f09ff4a04182a507b2641f71f7d, was read. The final two editorial refinements were then read: exploration explicitly occurs in the graph with \(B\) absent, with newly tested \(L_\eta\) disjoint from \(B\), and the ADC Ursell citation covers §§3.1–3.2. No equation changed. This covers the final object in the table.

Additional complete reads for this scope review were:

| Staged document | Bytes | SHA256 |
|---|---:|---|
| batch15-amplitude-hardyaudit.md | 12189 | f744d51ea003af34d6cd18a00354578fb07122378f8d7cc549b67b7f77459584 |
| batch15-radial-review-first-exit-hardy-potential.md | 27237 | afe0dbf3e3b8c0cbc67e34f296b6cdbc96df9cb4b4705872f3d55dfcb870683e |
| batch15-root-review-complete-odd-annular-bound.md | 11093 | 9ad36de6c80b4893a7c3ded0282eaa2b46fb8b63fd53577d5b684cc95e73f524 |

Parts omitted from combined tool displays were read separately before claiming a complete read. The interaction branch's earlier full peer partition/separator audit, TF proof, and independent RP review retain the precise source scopes already recorded in batch15-interaction-ledger.json. They are not replaced by this reporting review.

This task does not freshly reread every older spectral, massive-Green, annular, or primary-paper source. In particular, the native fixed-shift/bridge estimates, ordinary local-IIC theorem, critical fixed-source component-finiteness theorem, and the prior comparison covariance retain their attributed published or previously audited hypotheses. The present review checks how the six main proofs use those inputs and whether the report describes their scope correctly. It does not claim a new complete proof of critical continuity, the underlying reflected-current theorem, or all of the external papers.

## 3. The original target and the two scalar primitives

The report's first section matches the fixed input: the same critical free NN state on \(\mathbb Z^3\), one constant \(c>0\), one exponent \(\Delta_\sigma\in(1/2,1)\), convergence along every real mesh, a random tempered-distribution limit, and convergence of all mixed Schwartz moments. It also retains non-Gaussianity for at least one real probe, the entire stated scalar OS package, the fixed two-point normalization, and smooth separated Möbius covariance on the specified finite domains.

No result in the report is relabeled as providing that conjunction. In particular:

1. A law for one variance-normalized Gaussian test does not identify the joint laws of a determining family of Schwartz tests.
2. A nonzero finite-scale surplus does not prove a persistent non-Gaussian limiting witness.
3. A slowly varying multiplier or a subsequence would not provide the required fixed pure-power amplitude and full-mesh convergence.
4. Similarity covariance alone would not establish the specified Möbius hierarchy.

The amplitude primitive BS19 is exact. From
\(k_N=\tfrac12\partial_{\log N}\log V_N\),
\[
\frac12\log\frac{V_N/N^{2\kappa_0}}
{V_{N_0}/N_0^{2\kappa_0}}
=\int_{N_0}^{N}(k_R-\kappa_0)\frac{dR}{R}.
\]
The relation \(\kappa_0=3-\Delta_\sigma\) gives precisely
\(\kappa_0\in(2,5/2)\). A finite nonzero pure-power Gaussian variance amplitude is equivalent to a finite real limit of this primitive for the chosen exponent. Its existence is not supplied by a constant flux surplus.

For BS20, fix \(z>0\) and radii for which BS11 is absolutely integrable. Integrating BS10 gives
\[
\log M_N-\log M_{N_0}
=-z^2\int_{N_0}^{N}\mathfrak C_R\frac{dR}{R}
+\int_{N_0}^{N}\varepsilon_R\frac{dR}{R}.
\]
The second integral has a finite limit. Hence convergence of \(\log M_N(z)\) is equivalent to the Cauchy property of the first signed primitive. Absolute integrability of \(\mathfrak C_R\) is sufficient but unnecessary. No derivative of the moving radius event enters this argument.

This equivalence concerns the one Gaussian source family at fixed \(z\). Even establishing it for the required range of tilts would leave the field-level and pure-amplitude obligations expressly listed in the report.

## 4. First-exit flux, finite deletions, and aggregate ranges

BS1 is PF13–PF14 with the same original finite-domain first leg. The parity exploration produces an edge trail, possibly revisiting vertices, with finitely many possible prefixes at a fixed observation set. Every integer multiplicity on tested edges is summed, producing the exact hyperbolic factor \(P_\delta\). Removing those edges leaves the residual source at the outside exit endpoint, so
\[
G(0,z)=\sum_\delta P_\delta d_{K_\delta}
G^{K_\delta}(v_\delta,z).
\]
The unused-edge comparison increases each complete-prefix weight when nontraversed edges are removed. Keeping the induced domain and one exit edge preserves distinct entire trails and makes the outside endpoint a leaf. Integrating that leaf gives
\(\sum_{\delta:e_\delta=uv}r_\delta\le tG^S(0,u)\).
No first-visit assumption about the departure vertex is needed.

For BS2, the one-edge identity is
\[
G^{\{uv\}}(v,z)=
\frac{G(v-z)-tG(u-z)}{1-tg}.
\]
The fixed-shift ratio gives the limit \(\lambda=(1-t)/(1-tg)\). Every \(K_\delta\) contains its final edge, so GKS and the finite prefix sum give
\(1\le\lambda\Psi(S)\le\lambda\varphi(S)\).
The finite-energy inequality \(g\le\tanh(6J)<1\), together with \(g\ge t>0\), gives \(0<\lambda<1\). This strict flux consequence does not use the IIC theorem.

BS3 correctly uses the ordinary single-current local IIC on a fixed zero-count cylinder. The vacuum cylinder denominator is \(d_K>0\), and finite current partition ratios give \(G^K/G=\mu^{xz}(D_K)/d_K\) before taking the endpoint limit. A separate IIC construction for an inhomogeneous deleted lattice is not assumed.

The normalization of the limiting branch law is
\(\sum_\delta r_\delta a_{K_\delta}(v_\delta)=1\).
Since each branch amplitude is at most \(\lambda\), BS4 is the algebraic decomposition
\[
\Psi-1=(1-\lambda)\Psi+
\sum_\delta r_\delta(\lambda-a_{K_\delta}),
\]
and both displayed losses are nonnegative. Bare weights of mass greater than one cannot replace this probability.

BS5 follows from the exact finite edge-coupling derivative, GKS, and the two crossed products in the four-point inequality. Integrate the deletion at finite volume, exhaust free volume with all endpoints fixed, divide by the original positive far covariance, and only then take the far target limit. This gives
\[
0\le a_K(x)-a_L(x)
\le J\sum_{\{u,v\}\in L\setminus K}
[G(x-u)+G(x-v)].
\]
Its positivity criterion and the explicit outward-ray lower bound for cubic prefixes are accurately reported. The latter has an exponential cubic cost and is not a useful contraction estimate.

BS6 concerns an edge \(uv\notin K\), so its coupling is still \(J\). Single-edge reweighting gives exactly the displayed denominator \(1-tG^K(u,v)\) and numerator \(a_K(v)-ta_K(u)\). The stronger ratio range follows directly from
\[
G^K(u,z)\ge G^K(u,v)G^K(v,z)
\]
and its reverse-root version, followed by the fixed-shift limit. Thus, when the amplitudes are positive,
\[
G^K(u,v)\le a_K(u)/a_K(v)\le G^K(u,v)^{-1}.
\]
This confirms the report's distinction between the homogeneous last-edge constant and a history-dependent transition.

The corrected aggregate paragraph now retains the exact PF27 hypotheses. In that regime the absolute error is \(O_\kappa(n^2R^{-\kappa})\), while the error divided by \(\Psi\) is \(O_\kappa((n+1)R^{-\kappa})\). Choosing \(2\delta<\kappa<1/3\) gives the absolute range \(\delta<1/6\). Choosing \(\delta<\kappa<1/3\) gives the relative range \(\delta<1/3\). The report does not turn either aggregate bound into individual-branch or comparable-scale convergence.

## 5. Remote deletion and the retained recent-history denominator

BS7–BS8 match RV4–RV20. At a fixed local prefix \(\eta\), with remote \(K\) disjoint from every inspected edge,
\[
p_\eta=r_\eta a_{L_\eta}(v_\eta),\qquad
p^K_\eta=
r_\eta\frac{d_{K\cup L_\eta}}{d_Kd_{L_\eta}}
\frac{a_{K\cup L_\eta}(v_\eta)}{a_K(x)}.
\]
Both laws have mass one, and \(a_K(x)>0\) is required to define the conditioning.

The favorable sign of the vacuum quotient is established by integrating mixed edge-energy covariances at finite volume:
\[
\frac{d_{K\cup L}}{d_Kd_L}\ge1.
\]
It is not an assumed positive-association inequality for decreasing spin exponentials. Since \(a_K(x)\le1\),
\[
(p_\eta-p^K_\eta)_+
\le r_\eta[a_{L_\eta}(v_\eta)-a_{K\cup L_\eta}(v_\eta)].
\]
Summing the positive loss gives TV exactly because the two masses agree. BS5 bounds the bracket additively, and the cubic prefix flux is at most \(C(1+\rho)\). When the deletion endpoints are at distance at least \(R\ge2(\rho+1)\) from the root, each exit endpoint is at distance at least \(R/2\) from them. This proves the BS7 constant and powers.

The exact tested-count extension has a common kernel
\[
\kappa_\eta(\mathbf n)=
\frac1{P_\eta}\prod_{e\in L_\eta}\frac{J^{n_e}}{n_e!}
1_{\{\text{the prescribed tested parities hold}\}}.
\]
Summing its mass gives one for each prefix, and multiplying either prefix probability by this same kernel preserves TV exactly. This includes every revealed integer count, but does not append untested edges or a correlated exterior record. The report preserves this scope.

The separated-scale consequence also has the correct exponent:
\[
|K|\le C(n+1)^3,\quad n\le R^\delta,\quad
\rho\le R^\eta,\quad 3\delta+\eta<1
\]
give an error \(O(R^{3\delta+\eta-1})\), integrable in \(dR/R\). The same condition makes the positivity sufficient condition hold eventually.

For BS9/RV22, retain a finite nearby background \(B\), with both \(a_B(x)\) and \(a_{B\cup K}(x)\) positive. Explore in the graph with \(B\) absent. Thus the new tested \(L_\eta\) is disjoint from \(B\), and already deleted edges acquire no new hyperbolic factor. The two probabilities are
\[
p^B_\eta=r^B_\eta
\frac{a_{B\cup L_\eta}(v_\eta)}{a_B(x)},\qquad
p^{B\cup K}_\eta=r^B_\eta q_B(K,L_\eta)
\frac{a_{B\cup K\cup L_\eta}(v_\eta)}{a_{B\cup K}(x)}.
\]
Here \(q_B\ge1\), and \(a_{B\cup K}(x)\le a_B(x)\). Therefore
\[
p^{B\cup K}_\eta\ge
\frac{r^B_\eta}{a_B(x)}
a_{B\cup K\cup L_\eta}(v_\eta).
\]
Taking the positive loss and summing gives exactly
\[
\operatorname{TV}(p^{B\cup K},p^B)
\le\frac1{a_B(x)}
\sum_\eta r^B_\eta
[a_{B\cup L_\eta}(v_\eta)-a_{B\cup K\cup L_\eta}(v_\eta)].
\]
The surviving denominator is real. The additive potential estimate does not bound it away from zero or cancel it. Moreover the most recent traversed edge is incident to the current root, so the complete history is not a remote deletion. The report correctly refrains from interpreting BS7 as a full-history regeneration or memory-loss theorem.

## 6. Independent reconstruction of the unwired diagnostic

This is the only short algebraic diagnostic in the synthesis that is not merely a restatement of a displayed frozen main result. It is valid, including repeated-root positions.

Fix one original root occurrence at \(u\) and an odd ordered list
\(\mathbf p=(p_1,\ldots,p_r)\) of all remaining occurrences. Let
\[
A=\triangle_{i=1}^r\{p_i\},\qquad
F_u=g_{\{u\}\triangle A}.
\]
Let \(\nu_u\) be the law of the total of currents with boundaries
\(0,\{u\}\triangle A\). For each index \(i\), remove that index alone, put
\(h_i=g_{A\triangle\{p_i\}}\), and let \(\gamma_{u,i}\) be the total law of currents with boundaries
\(\{u\}\triangle\{p_i\}\) and \(A\triangle\{p_i\}\).

For a bounded total-current test \(H\), the finite switching lemma gives
\[
G(u,p_i)h_i E_{\gamma_{u,i}}H
=F_uE_{\nu_u}[H1_{\{u\leftrightarrow p_i\}}].
\tag{SR1}
\]
When \(p_i=u\), no nontrivial path switch is needed:
\(G(u,u)=1\), \(h_i=F_u\), the first pair boundary is empty, and \(\gamma_{u,i}=\nu_u\) as total laws. The self-connection indicator is one, so SR1 remains exact. Multiple indices at \(u\) each contribute one separate term.

Each total component has even source parity when all original occurrences are counted. The component containing the distinguished occurrence consequently has an even positive total occurrence count \(c_I\ge2\). This remains true if the physical source at \(u\) cancels modulo two. Thus
\[
K_u=c_I-1=\sum_{i=1}^r1_{\{u\leftrightarrow p_i\}}
\]
is odd and satisfies \(1\le K_u\le r\). Summing SR1 proves BS12 as an identity of complete integer-total measures:
\[
\sum_iG(u,p_i)h_i\,\gamma_{u,i}
=F_uK_u\nu_u.
\]

Multiplication by the bounded total function \(1-K_u^{-1}\) gives
\[
\sum_iG(u,p_i)h_i
E_{\gamma_{u,i}}[(1-K_u^{-1})H]
=F_uE_{\nu_u}[(K_u-1)H].
\tag{SR2}
\]
The right side is exactly the original selected-surplus factor \(c_I-2\).

For a literal full ordered list of even size \(m=r+1\), retain \(P,I\) and use the comparison lift with an ordered auxiliary partner index \(J\ne I\). Its coefficient after multiplication by \(z^2v_f\) is
\[
\frac{z^m}{m!\,M_f(z)}
\left(\prod_{j=1}^mf_{p_j}\right)
G(p_I,p_J)g_{A(P\setminus\{I,J\})}.
\]
The factorial identity is
\((m-2)!\,m(m-1)=m!\). For each fixed original record, summing \(J\) applies SR2. The original test must be independent of the new \(J\). The selected index under the original law has never been replaced by an independent uniform mark.

The actual selected law has normalizer \(W_f=M_fD_f\), so multiplying its expectation by \(D_f\) leaves \(1/M_f\). Consequently the general finite-source identity is
\[
D_fE_{\mathscr R_f}H
=z^2v_fE_{\Pi_f}[(1-K_u^{-1})H].
\tag{SR3}
\]
At the final exact Gaussian normalization \(v_f=1\), this is BS13.
It holds for bounded original-total and original selected-record tests, and for integrable signed tests through the established positive majorants. In particular \(a_N(u)\) is admissible. Empty spectator lists have \(K_u=1\), so both sides have no two-label surplus contribution.

Finally, the native signed scale identity is
\(\partial_{\log N}\log M_N=-D_NE_{\mathscr R}a_N\), and the exact pair-position centering is \(E_\Pi a_N=0\). Applying SR3 yields
\[
\partial_{\log N}\log M_N
=-z^2E_\Pi[a_N(1-K_u^{-1})]
=-z^2\operatorname{Cov}_\Pi(a_N,1-K_u^{-1}),
\]
which is precisely BS14.

This derivation is already available from the old complete occurrence switch and selected normalization. It neither localizes \(K_u\) nor proves any spatial mixing. BS10 adds the exterior-measurable replacement \(1-\widehat K_{u,s}^{-1}\) on the far event and bounds the actual nonroot wiring correction. The report states this new-versus-old distinction accurately.

## 7. Pair flow, odd deficit, and interaction equations

BS10–BS11 coincide with RP20, including the minus sign and the error
\(e^{\rm near}+\mathcal E(a_N)\). The positive nonroot kernel does not give that signed error a fixed sign. The independent RP reconstruction verifies the two switches with occurrence collisions, the factor
\(2\binom r2/r!=1/(r-2)!\), the resulting \(z^3H/M\), and the additional \(z\) supplied by one-mark pairing.

The current pair and complete even spectator have their specified source-conditioned laws. Their original total is retained. The reciprocal wired count is exterior-measurable on the far event because every occurrence-to-window connection has a first-entry path retaining crossing edges. No new vacuum is added to that total. The source far event stays a subprobability.

The exact variance derivative gives \(E_\Pi a_N=0\). With the native infrared bound, BS11 is controlled by
\(C_Zz^4(N^{3\alpha-3}+N^{2\beta-1})\) for the stated power windows. This gives exactly \(\alpha<1\), \(\beta<1/2\), \(\beta\le\alpha\). The logarithmic windows require \(3\delta>1\) and \(2\gamma>1\). Integer windows can be interpreted with the floors in RP; those do not create derivative terms because the events are never differentiated.

BS15 is OA24 with the same weights \(2(L-j)/L^2\), hierarchy
\(2R_j<s_j\le D/2\), and \(\eta_j\le1/2\). The one-sided comparison first bounds each actual \((d_j-1)_+\). Its source-order factor has degree at most three. The original odd law is
\[
\frac{z^r}{r!H_{N,u}(z)}
\prod_i f_N(p_i)\,g_{\{u\}\triangle A(\mathbf p)},
\]
and one-mark pairing divided by \(H_{N,u}\ge z(Gf_N)(u)\) gives the stated factorial majorant. Thus averaging preserves the original \(H\), the source-specific positive part, and the far subprobability.

The proportional-buffer area sum has the \(M^2/L^2\) gain; a common enlarged buffer instead uses \(\sum_jw_j=(L-1)/L\). The report retains that distinction and does not claim a growing-window rate for the actual exterior modulus. It also correctly separates this one-sided odd deficit from the signed macroscopic covariance of the \(M\)-normalized pair Palm law.

BS16–BS18 agree with TF1–TF3, TF4–TF7 and TF20. The implicit constants in
\(\Theta-\delta\asymp\int\min(L,1)d\nu\) are universal, with the explicit lower factor \(1-e^{-1}\). This is a criterion for the correction \(\Theta-\delta\); making \(\Theta\) vanish would additionally require \(\delta\to0\).

The cubic constant in BS17 includes the direct \(S\)-to-\(T\) edge term and the covariance of edge energies. It bounds a sum over every component vertex. The report does not apply a source-label potential estimate to that larger sum.

Its description of the exact coloring kernel is correct: conditional averaging preserves any original-total test, but does not assert color independence. The simple-support bridge rule and the detour discrepancy are the exact TF14–TF18 statements. The common-submeasure comparison keeps the actual exterior marginal. Bounded entropy or bounded overlap deficit alone yields no decay.

The report's last mixture warning also has the correct probability content. A fixed-source local pair/exterior covariance can be reduced by integrating the common spectator. After randomizing the sources, the covariance of conditional source-position means remains. The factor \(a_N(u)\) in BS10 is precisely such a macroscopic position variable, and is not controlled by a fixed-inner-window local theorem.

## 8. Peer adoption, limits, and publication statements

The Hardy discussion matches the fully read adoption audit and combined review. The logarithmic bubble and annular history statements are consequences of the stated unsquared DCP inequality and MMS, with the infrared input where identified. They do not provide a fixed-ratio annular lower bound at every radius or a converse equivalence. Consequently a previously constructed comparison covariance satisfying those premises also satisfies those consequences. Its separate killed finite-volume realization still fails the native free-cut flux. The report does not identify that comparison with the actual Ising state.

The partition-ratio and separator discussion matches this branch's full source audit. The unbounded-\(L^2\) family has growing degree, and does not refute the cubic critical target. The separator's two colorings with the same total and different contact disprove a deterministic sufficiency claim; they do not invalidate averaging under the exact conditional coloring kernel. Large checker outputs are not treated as newly executed evidence.

The report attributes the deleted-domain and three-port full reads to the branches that performed them. This reporting review does not relabel those peer manuscripts as fresh complete reads by the present reviewer. Their use in OA and RP preserves source multiplicities, original denominators, and the buffer/exterior limitations.

The common limit-order description is correct for the nonlocal original-total extensions in RP, OA, and TF: fix finite sources and observation windows, use the stated critical finite-component input, truncate component records, first pass bounded cylinder tests, and extend equality of finite measures by monotone class. Then remove the source support at fixed \(N,z\) using the complete factorial majorants, and only afterwards vary scales. No uniform theorem for an infinite growing source set is being asserted. The finite total-density expression is not written as an infinite product.

The first-exit/deletion route has its own additional fixed far-endpoint limit after free exhaustion. Its local-IIC zero-count cylinders and already-defined finite deletion amplitudes are kept distinct from those two-current component arguments. The synthesis does not use a three-dimensional quantitative IIC geometry theorem.

The persisted metadata records were inspected for the report's source-snapshot scope: the initial tree is recorded as nontruncated, has 265 own-unit blobs, and reports no own-unit path changed since the prior publication; the preintegration scope record has empty missing, changed and extra lists. This is a check of the saved metadata, not a new independent remote fetch or proof of a later publication transaction.

Root confirmed that its complete read of the independent remote-prefix review was finished before final integration, and the final RV editorial changes were separately checked. Thus the report's publication-time statement about completed review is not being used to conceal a pending mathematical premise. The individual source ledgers still determine who read which complete source. Future tree preservation, commit-parent selection, nonforced update, and readback are publication operations to be verified in the publication report; they are not mathematical evidence supplied by this scope review.

No mathematical executable, current enumeration, simulation, critical fit, or source-order experiment was run. The only code executions in this review computed metadata or extracted metadata fields. No formal proof verification or complete-repository build is claimed.

## 9. Final scope decision

The corrected synthesis states useful native progress while retaining all material gaps. Its strongest new scalar statements are a strict flux boundary, a finite-deletion potential, a denominator-free remote-only prefix comparison, a growing-window exterior representation of the actual signed flow with summable error, and an all-order odd annular deficit with an unestimated exterior modulus. Its finite interaction and color-fiber identities make additional comparison quantities explicit.

The report also identifies where each route stops: the recent-history denominator in BS9, the variance primitive in BS19, the signed source-position primitive in BS20, the growing pair exterior modulus in BS15, and the actual joint-total overlap or detour estimate. None is silently supplied by local current convergence or by independence conditional on fixed sources.

The final reviewed text therefore passes reporting-scope review. The original fixed pure-power, all-mesh, non-Gaussian conformal-limit proposition remains open.
