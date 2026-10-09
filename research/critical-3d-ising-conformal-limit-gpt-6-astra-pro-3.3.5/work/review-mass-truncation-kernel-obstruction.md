# Independent review of the mass-truncation obstruction for an original posterior kernel

2026-10-09 UTC. Unit **Ising 3.3.5**, development **42**. Reviewer: **/root/gram_pair_review40**. This reviewer did not participate in the construction, author derivation or author-side checks of development 42. The earlier complete reviews of developments 40, 41 and 43 supply no vote for this package. Root and complex_strip_author are substantive authors; same_component_moment_check41 supplied only author-side local checks and did not read the final checkpoint/source pair.

**Verdict: PASS for the exact frozen package identified below, with one complete independent nonauthor review vote for development 42.** I found no substantive mathematical error or unresolved source mismatch in KH1–KH10 or their surrounding definitions, proofs and scope restrictions. The result is a counterexample to a uniform bounded-mass estimate for an individual original RP5 kernel over the stated finite adapted class. It does not settle the corresponding initial-Gram average, the original cubic-lattice budget, or the original three-dimensional non-Gaussian conformal full scaling-limit problem.

## 1. Exact package and complete reading scope

The reviewed checkpoint, companion source and later freeze are these exact UTF-8 bodies; all have CR count zero.

| Frozen file | Bytes / LF | SHA-256 | Git blob SHA-1 |
| --- | --- | --- | --- |
| batch42-mass-truncation-kernel-obstruction.checkpoint.md | 19037 / 319 | fb4b9150af9ef633b9783d87c341812a54a8e740916e6db4540172c3667b018d | 1ef076b7b482cf292b887e88fffdd1e751031a5e |
| batch42-mass-truncation-kernel-obstruction.source.json | 12067 / 193 | 15366ccfba46e518761f968b7888fdadadb9f29f3ac90ff2cbf6de3733edc9f2 | e225e9c9c644283f4a2cb0bec1629df8b4586d2f |
| batch42-mass-truncation-kernel-obstruction.freeze.json | 4081 / 69 | 06b3ad7841d6535fc918bff4685cb1428c6e9dc8212d0a304f42676980b13607 | 0298586fc6595571ccda1b85eae8d94b13bff1c3 |

I freshly read all 319, 193 and 69 LF, without truncated output, and checked the entire main text, including all unnumbered derivations. A later complete reread covered the same three bodies. I also freshly reread the complete 31-LF AGENTS.md and complete 266-LF RP manuscript in this review. The final two review artifacts are to be handed off only after their own complete readback; their exact final identities are reported with the handoff.

The source's 08:18:33 UTC handoff status says that the checkpoint is unfrozen and root's full readback is pending. The 08:30:26 UTC freeze explicitly preserves those earlier words, binds the unchanged checkpoint/source bodies, and records the subsequently completed author readback and freeze. These are compatible historical statements. I have not rewritten either earlier status or counted the authors' readbacks as independent votes.

The only direct old mathematical input is RP1–RP5 in this unit's work/root-pair-posterior-budget.md, pinned to commit 601aac3804579cd5739063b1ae66197deb2ac26f. Its local body is byte-identical to batch35-root-pair-budget-exploration.md: 15923 bytes, 266 LF, SHA-256 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf, blob 016dbf0d0bddadbda6910aa0f24852657732f497. I had personally fetched the complete immutable RP body during the earlier review and have now rechecked the local equality and reread the full manuscript. This is not a claim of a new remote fetch, a new review of every ancestral NW/NL proof, or adoption of RP6–RP10 for development 42.

All six input/context identities recorded in the author source match their current local bytes: AGENTS, RP, GM40, HM41 and the latter's two protected companions. GM40 and HM41 are context only; their prior complete readings and current identity checks supply no mathematical premise here. No new external theorem is needed. In particular, this review neither invokes CJN monotonicity nor inherits any vote attached to an earlier development.

## 2. Statement, quantifiers and original quantities: KH1–KH2

Fix an arbitrary \(t>0\) and any fixed \(0<\theta<1\). The construction first selects the three-spin star interaction \(J_\star=\operatorname{arctanh}\theta\), then an integer \(N\ge2\), then a sufficiently small strictly positive \(\delta_N\), and finally a sufficiently small strictly positive hub-path coupling \(\varepsilon_N\). The admissible choices may depend on \(t,\theta,N\). No estimate uniform as \(t\downarrow0\), at either endpoint of the \(\theta\) interval, or in growing-dimensional continuity is asserted.

For every final graph all source coefficients are positive: leaves have weight one and hubs have weight \(\delta_N\). With \(\lambda=\max_x F_x\) and \(q_x=w_x/\lambda\), the inequality \(q_xF_x\le w_x\) is automatic. A leaf's self-correlation contributes one to its \(F_x\), and all other contributions are nonnegative, so \(\lambda\ge1\). Thus \(q(C_N)=N\delta_N/\lambda\le N\delta_N\), for every positive restored path coupling. The condition \(\delta_N\le N^{-2}\) gives \(q(C_N)+q(D_N)\le2/N\). Every \(F_x,q_x\) is positive in the final graph, and all couplings remain finite and positive.

I expanded the disconnected star directly using the uniform hub spin and its two independent edge signs of mean \(\theta\). This gives \(G_{va}=G_{vb}=\theta\), \(G_{ab}=\theta^2\), \(F_v=2\theta+\delta\), and \(F_a=F_b=1+\theta^2+\theta\delta\). Their difference is \((1-\theta)(1-\theta-\delta)\), so the asserted maximum is correct throughout \(0\le\delta\le1-\theta\), including equality. Expanding the full source square gives
\[
 V_{N,\delta,0}=N(2+2\theta^2+4\theta\delta+\delta^2)>0.
\]
There is no marginal-source substitution or replacement of the full variance.

The two comparison limits have distinct purposes. At \(\varepsilon=0\) the \(N\) blocks are independent, and \(C_N\) is not claimed to be a supported connected current component. At \(\delta=0\) only the hub's signal vanishes; its independent Gaussian coordinate remains in the density on \(\mathbb R^3\). Both limits compare finite partition expressions on the same output spaces. Every final member has \(\delta_N,\varepsilon_N>0\), observes all \(3N\) coordinates, and uses the same original spin sample for the shared record.

## 3. Original kernel, normalizations and initial Gram matrix: KH3–KH4

The normalized partitions agree with RP. Their factors \(2^{-|U|}\), the ratio \(\alpha_C\), the zero extension of complement means/covariances, and the fixed rates are all retained. Specializing RP5 to \(C=D\) gives exactly
\[
 \Psi_{k,C,C}(t)=
 \frac{E_{P_t}\!\left[R_C^4\|\mathsf B_{C,h}-2d_Cd_C^{\mathsf T}\|_{\rm HS}^2\right]}
 {\|\mathsf B_{C,0}\|_{\rm HS}^2}.
\]
This is one actual output expectation. Dependence on the root remains only through its support and normalization requirements. At the disconnected comparison, the displayed partition expression is a finite continuous extension for a deletion set with positive Gram denominator, not a conditional expectation on a zero-probability current event.

The common-density identity is \(R_C=e^{-tq(C)/2}p_{C,t}^0/p_t\). Consequently \(E_{P_t}R_C^4\|\mathsf H_C\|^2\) equals
\[
 e^{-2tq(C)}
 \int (p_{C,t}^0)^4p_t^{-3}\|\mathsf H_C\|^2.
\]
The exponent and the third power of the actual density are correct. Multiplying the already present \(R_C^4\) by an additional mass exponential would change the original kernel. The checkpoint does not make this error.

For the deleted hub in a single block, the weighted initial deletion matrix has hub diagonal \(\delta/\lambda_\delta\), hub–leaf entries \(\theta\sqrt\delta/\lambda_\delta\), and leaf–leaf off-diagonal entries \(\theta^2/\lambda_\delta\). Its two leaf diagonals vanish. Squaring the hub diagonal, the four ordered hub–leaf entries, and the two ordered leaf–leaf entries gives
\[
 g_\delta=\frac{\delta^2+4\delta\theta^2+2\theta^4}{\lambda_\delta^2},
 \qquad g_0=\frac{2\theta^4}{(1+\theta^2)^2}>0.
\]
No positive-semidefinite deletion comparison is needed. In particular, the nonzero limit is supplied by the correlations of the surviving observed leaves.

The original \(Q_k\), \(T_0\), and \(\Pi_0\) formulas match RP1–RP5. All tensor sums include ordered triples and repeated physical labels. Directly using \(\sigma_k^2=1\) at zero field gives \(\kappa_4(X,\sigma_k,\sigma_k,\sigma_k)=-2F_k\), hence \(T_0\ge4q_k^3F_k^2>0\). Cauchy–Schwarz gives \(V\ge F_k^2>0\). Thus the final \(J=T_0/(6V)\) is legitimate, and cancelling \(V\) in a ratio does not alter the source variance.

## 4. Exact three-coordinate density and strict growth: KH5–KH7

At zero hub rate, the star's leaf marginal is \((1+\beta ef)/4\), where \(\beta=\theta^2\). The deleted leaf spins are independent and uniform. With \(r=(1+\beta)^{-1}\), \(U=\tanh(\sqrt{tr}\,y_a)\), \(W=\tanh(\sqrt{tr}\,y_b)\), and \(a=\beta UW\), Gaussian completion gives
\[
 p^0=\varphi_3 e^{-tr}\cosh(\sqrt{tr}\,y_a)\cosh(\sqrt{tr}\,y_b),
 \qquad p=p^0(1+a),\qquad R_0=(1+a)^{-1}.
\]
The hub's pure Gaussian factor is part of \(\varphi_3\); neither its coordinate nor the factor \(e^{-tr}\) has been removed.

Under \(p^0\), the leaf outputs are independent and separately symmetric. Therefore \(a\) is symmetric and \(|a|\le\beta<1\). I recomputed the change of density and the rational symmetrization:
\[
 u_0=E_{p^0}(1+a)^{-3}
 =E_{p^0}\frac{1+3a^2}{(1-a^2)^3}>1.
\]
For fixed \(t>0\), the only zero sets of the hyperbolic tangents are coordinate hyperplanes of density measure zero. Thus \(a\ne0\) almost everywhere, which supplies strictness; the lower bound \(1-\beta\) supplies finiteness. At \(t=0\) this strictness would fail, consistently with the stated exclusion.

The full tilted leaf mean is \((U+\beta W)/(1+\beta UW)\), whereas its deleted mean is \(U\). Subtracting gives \(\beta W(1-U^2)/(1+\beta UW)\); exchanging the leaves gives the second expression in the manuscript. Weighting and squaring yields
\[
 \|d_0\|^2=
 \frac{r\beta^2\{W^2(1-U^2)^2+U^2(1-W^2)^2\}}
 {(1+\beta UW)^2}.
\]
It is positive almost everywhere, bounded, and has zero weighted hub coordinate. Hence the actual expectation \(v_0=E_p[R_0^4\|d_0\|^2]\) is strictly positive and finite.

The subsequent \(\delta\downarrow0\) step is justified on the fixed three-coordinate space. Direct hub averaging gives \(Z_{\{v,a,b\}}(h)\ge Z_{\{a,b\}}(h)\), since the resulting factor is a real \(\cosh\). At zero field \(\alpha_{\{v\}}=1-\theta^2\). Thus \(R_\delta\le(1-\theta^2)^{-1}\), uniformly on a compact parameter interval. The bound \(\|d_\delta\|^2\le4\sum_xq_x\) and a common Gaussian envelope for the finitely many bounded shifts justify dominated convergence. Rates enter through continuous square roots, so zero hub rate causes no discontinuity. These facts prove \(u_\delta\to u_0\), \(v_\delta\to v_0\), and \(g_\delta\to g_0\); they assert \(u_\delta>1\) only for sufficiently small positive \(\delta\).

## 5. Ordered mixed blocks and growth constants: KH8–KH9

At \(\varepsilon=0\), the full and deleted covariance matrices are block diagonal, \(R_{C_N}=\prod_rR_{\delta,r}\), and \(d_{C_N}\) is the concatenation of the \(N\) weighted differences. Hence the off-diagonal block of the original \(\mathsf H_{C_N}\) is exactly \(-2d_{\delta,r}d_{\delta,s}^{\mathsf T}\) for \(r\ne s\). Its Hilbert–Schmidt square contributes \(4\|d_{\delta,r}\|^2\|d_{\delta,s}\|^2\).

There are \(N(N-1)\) ordered off-diagonal blocks. Multiplication by the common \(R_{C_N}^4\) and independence of actual outputs of different disconnected blocks give
\[
 E_{P_{\delta,t}^{\otimes N}}R_{C_N}^4\|\mathsf H_{C_N}\|_{\rm HS}^2
 \ge4N(N-1)v_\delta^2u_\delta^{N-2}.
\]
Since the initial Gram norm is \(Ng_\delta\), this yields exactly KH8. The argument retains a single shared output for the component pair. Independence is used only between distinct physical blocks at the disconnected comparison; it is not a replacement of the shared record by two independent component records.

Set \(\eta=(u_0-1)/2>0\). The single-block continuity provides a common sufficiently small positive range where \(u_\delta\ge1+\eta\), \(v_\delta\ge v_0/2\), and \(0<g_\delta\le2g_0\). Choosing \(\delta_N\) in that range with \(\delta_N\le\min\{N^{-2},1-\theta\}\) is always possible. The constants then give
\[
 \Psi_{N,\delta_N,0}(t)\ge
 \frac{(N-1)v_0^2}{2g_0}(1+\eta)^{N-2}.
\]
In particular \(4(v_0/2)^2/(2g_0)=v_0^2/(2g_0)\); no factor of two is missing. The growth is exponential for each fixed \(t>0\), even though the allowed \(\delta_N\) may shrink arbitrarily fast.

## 6. Restoring positive couplings and actual current support

For fixed \(N,\delta_N>0\), all finite correlations and their finite maximum \(\lambda\) are continuous in \(\varepsilon\). Differentiability of that maximum is unnecessary. The original rates, full \(V\), and initial Gram denominator are consequently continuous, with the Gram limit \(Ng_{\delta_N}>0\).

For the actual expectation, condition on the leaves and average all hub spins under the uniform reference used by the normalized partition. Every hub-dependent term in the exponent has uniform mean zero: this includes hub fields, hub–leaf interactions, and interactions of two distinct hubs. Averaging \(e^x\ge1+x\) therefore gives \(Z_\Lambda(h)\ge Z_{\Lambda\setminus C_N}(h)\). On a compact \(\varepsilon\) interval the positive \(\alpha_{C_N}\) has a positive minimum, so \(R_{C_N}\) is bounded. Finite bounded spin means and covariances bound the entries of \(d,\mathsf B,\mathsf H\); actual finite Gaussian mixtures with bounded shifts have a common integrable envelope. This proves continuity of KH3 for the fixed \(N,\delta_N\). The constants may depend on \(N,\delta_N,t\), which is sufficient.

A sufficiently small \(\varepsilon_N>0\) therefore retains half the KH9 lower bound:
\[
 \Psi_{v_1,C_N,C_N}(t)\ge
 \frac{(N-1)v_0^2}{4g_0}(1+\eta)^{N-2}.
\]
The mass bound remains \(2/N\), because \(\lambda\ge1\) holds in the restored graph. All quantities refer to this same graph; the rates are recomputed from its original full source before drawing the actual record.

The support proof uses the original marked-endpoint convention. Choose \(x=k=v_1\) with its strictly positive source coefficient \(\delta_N\). One current has occupation two on every edge of the induced hub path; the second is zero. The path endpoints have degree two and internal vertices degree four, so both parity source sets are empty. Nevertheless the repeated marked root is retained, and the complete union is connected on precisely \(C_N\). Its current weight is \(\prod_{r=1}^{N-1}\varepsilon_N^2/2!>0\). This proves \(M_{X,v_1}(C_N)>0\), \(Q_{v_1}(C_N)>0\), and the diagonal pair's strictly positive \(\Pi_0\) weight in every final graph. No support is asserted at \(\varepsilon=0\).

## 7. Rare weight, compatible choices and exact obstruction: KH10

For fixed \(N\ge2,\delta_N>0\), an induced hub-path union connected on all \(C_N\) must occupy every path edge in at least one current. A source endpoint outside \(C_N\) contributes zero by the marked-endpoint rule; there are \(N\) possible endpoints inside, each of weight \(\delta_N\). Dropping all parity constraints can only increase their nonnegative sum. For each edge the unrestricted occupied-pair weight is
\[
 \sum_{n+m\ge1}\frac{\varepsilon^{n+m}}{n!\,m!}=e^{2\varepsilon}-1.
\]
Multiplying these \(N-1\) factors verifies the claimed bound
\[
 M_{X,v_1}(C_N)\le
 N\delta_N(e^{2\varepsilon}-1)^{N-1}\longrightarrow0.
\]
The condition \(N\ge2\) matters for this limit.

At the same fixed finite \(N\), \(F_{v_1}\to2\theta+\delta_N>0\) and \(\alpha_{C_N}\to(1-\theta^2)^N>0\), so \(Q_{v_1}(C_N)\to0\). The positive \(\delta_N\) gives a strictly positive repeated-root lower bound for the limiting \(T_0\). The kernel numerator and Gram denominator have finite, respectively positive, limits by the preceding continuity arguments. In the specified term the Gram factor cancels exactly:
\[
 \Pi_0(k,C_N,C_N)\Psi_{k,C_N,C_N}
 =
 \frac{4q_kF_k^2}{T_0}\,Q_k(C_N)^2
 E_{P_t}[R_{C_N}^4\|\mathsf H_{C_N}\|_{\rm HS}^2].
\]
The bounded fixed-\(N\) prefactor and expectation, multiplied by \(Q_k(C_N)^2\to0\), prove KH10. No rate uniform in \(N\) is required.

For each fixed \(N\), continuity gives a neighborhood of zero where the unweighted kernel retains the half lower bound, and the last limit gives a neighborhood where this nonnegative specified contribution is less than \(1/N\). Their intersection contains a strictly positive \(\varepsilon_N\). Thus the same final sequence satisfies all three conclusions simultaneously:
\[
 q(C_N)+q(D_N)\le2/N,\qquad
 \Psi_{v_1,C_N,C_N}(t)\longrightarrow\infty,\qquad
 0<\Pi_0(v_1,C_N,C_N)\Psi_{v_1,C_N,C_N}(t)\le1/N.
\]
This is compatible with the increasing unweighted lower bound because the original component event can be made arbitrarily rare separately at each finite \(N\).

Given any \(t,L>0\), the sequence eventually has mass at most \(L\) and unbounded individual kernel, so the stated supremum over the finite adapted class is infinite. The conclusion concerns a kernel already integrated under the actual output, not a pointwise output counterexample. It supplies no lower bound for the contributions of other pairs, no failure of a mass-truncated \(\Pi_0\) mean or its full signed average, and no counterexample in the fixed original cubic-lattice model. A bound allowed to diverge when the component mass tends to zero is also outside the ruled-out uniform bounded-mass interface.

## 8. Source audit, review status and remaining work

The complete source and freeze records accurately distinguish the old RP definitions from the new finite star calculation, and initial moment motivation from proof premises. The source's descriptions of fixed-\(N\) restoration, positive current support, one actual output, unchanged full source/variance/rates, and the small specified \(\Pi_0\) term agree with the proof. The earlier author-side label and coupling-name clarifications are preserved as their own checkpoint history; I did not revise a frozen formula, source claim or status.

The package is therefore acceptable as the precise finite obstruction stated above. Its value is to eliminate uniform componentwise domination by bounded deleted mass as a general step toward RP5. A useful averaged estimate still has to retain the original current-event probabilities and deletion influence, or an appropriate cancellation in the shared-output average. Initial mass moments alone do not settle that issue. The original positive-time relative posterior budget and the original three-dimensional non-Gaussian conformal scaling-limit goal remain **OPEN**.

This is exactly **one complete independent vote for development 42**. Root, complex_strip_author and the author's local-check child supply no additional vote. Developments 40, 41 and 43 have separate reviews whose votes do not transfer. This review performs no canonical adoption or publication and assigns no new natural publication number. Development 42 is excluded from natural batch 33 under the current handoff; any later adoption must preserve the exact bodies and their historical status.

All new mathematics was checked by hand. No mathematical program, enumeration, simulation, symbolic/numerical checker, quadrature or old test was used. Python was restricted to uv-run text/JSON/byte/LF/CR/hash metadata. All current review reads returned complete output; there were no failed tool calls or truncated mathematical reads in this development-42 review. AGENTS2.md was not read. Only the two assigned new review files were written; the frozen package, earlier reviews, canonical files, other units and remote repository remained read-only.

Companion provenance record: batch42-independent-review-source.json. The final handoff reports the exact identities of both fully reread review artifacts.
