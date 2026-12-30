# Complete reconstruction of the summable critical-current deletion theorem

Adopted in Ising 3.3.3, batch 51. The complete 258-LF author, this complete 144-LF review and both source ledgers were read back. The disclosed preparatory-scope contact does not include authorship of the new construction or limit proofs. [Exact originals](../../../../../../critical-current-deletion/frozen-manuscripts.json) and [source audit](../../../../../../critical-current-deletion-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. Reviewer: root. Reviewed author: current_six_degree_continuation. Root assigned the actual-current continuation, identified the peer DS source, and before freeze requested a proof for the complete observed history rather than an assertion from a one-time partition marginal. This limited preparatory scope comment is disclosed. Root did not write ID1--ID17 or supply the finite-hole conditioning, complete-history TV, or nonlinear descendant-limit proofs. This is a complete nonauthor reconstruction, not a claim of having had no contact with the author or the upstream program.

## 1. Verdict and exact frozen object

**Accept ID1--ID17 in their declared scope. No required mathematical correction was found.** The theorem constructs the actual infinite critical free-current deletion process at summable nonnegative rates, passes its full finite-time history, and identifies the marked Laplace and fixed-source sixth-degree functionals. The negative-part scale bound remains unproved.

The exact reviewed author is:

- Path: current-six-degree-continuation/summable-critical-current-deletion.md.
- 25,153 UTF-8 bytes; 258 LF.
- SHA256: 8aaa5adb111625089842dbf060a8c0ea757ab579326a0ac170b83a417c5eef66.
- Git blob: e01be1d5284f717b87f9ba214a177e9c7da11a93.

Root read all 258 LF, all ID1--ID17 and the complete 167-LF author source ledger. The necessary primary repository inputs were separately fetched through the GitHub plugin at their immutable commits, compared with the complete local UTF-8 bodies, and read in full:

| Input | Immutable commit | Exact blob | Complete LF |
|---|---|---|---:|
| Peer DS author | dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34 | 03b4ffb22d40dee49adbe1887dd4b42f6bd1462d | 224 |
| Peer DS complete canonical review | dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34 | a4d1619520fedcfb0cf7a5f1462a714f42212575 | 121 |
| Own FE adopted author | 561dbe52d6dd327cafa08ad3bc5c60cc03de6fd6 | ad7106aa37f4f4c93936551281544bfd02c55d45 | 215 |
| Own FE complete adopted review | 561dbe52d6dd327cafa08ad3bc5c60cc03de6fd6 | 785fc45babbcec0e1648d93e2621050436a40b68 | 139 |

The DS review's separately mentioned spectral supplement was not fetched or adopted. Its final canonical binding, including the two provenance-only replacements and the earlier kernel hint, was read. FE's inherited reflection/critical-continuity primary proofs retain their earlier recorded audit scopes; reading the complete FE proof here is not relabelled as a new full audit of each cited paper. The exact finite SM/SB coefficient-six identity is accepted through the explicitly read and credited finite DS15 input; this review reconstructs its infinite passage, not an undisclosed new audit of the entire SM/SB ancestry.

## 2. Positive finite-hole conditioning and the actual law

For a finite hole \(F\), all edges incident to it form a finite set \(E(F)\). In a finite outer graph containing these edges, fixing their counts to zero in one original vacuum current leaves exactly the original vacuum current sum on the induced complement. With normalized-spin/sourceless current partition functions there is no vertex-count factor:

\[
P_H^0(n_{E(F)}=0)=\frac{Z_0(H\setminus F)}{Z_0(H)}
=\left\langle e^{-\beta_c\sum_{e\in E(F)}\sigma_e}\right\rangle_H
\ge e^{-\beta_c|E(F)|}.
\tag{RID1}
\]

The two colors are independent and the event factors by color. Squaring RID1 proves ID4. Finite spin reweighting by the same positive, bounded local exponential constructs the exact induced-domain free spin state in the limit. It does not replace removed interactions by random fields or condition spins on the current.

FE15--FE18 give local integer-count TV and complete marked-component TV for the original unpunctured law. A fixed positive-probability conditioning event preserves TV convergence. To use it for a complete record rather than just local counts, include every endpoint of \(E(F)\) among the finite physical marks, as well as the desired marks \(M\). Every edge in \(E(F)\) then has both endpoints in the union of marked components, including isolated marked vertices. The enlarged complete record determines its two counts and hence the conditioning event. On that event, deleting \(F\) and forgetting the auxiliary marks is a deterministic record map. This proves ID5 without assuming a no-escape theorem for arbitrary punctured graphs.

All components of the unpunctured pair are finite almost surely by FE. Conditioning on the strictly positive finite event keeps this probability-one property, so all punctured-domain components are finite too. The possibly very small constant in RID1 depends on \(F\); no uniform constant over random macroscopic holes is needed later.

For each compatible even source sector \(B\subset A_F\), choose finitely many parity paths in \(A_F\). Their original positive couplings give a lower spin normalizer \(r_B>0\). In one color the event probability in the original sourced law is
\[
\frac{Z_0(H\setminus F)}{Z_0(H)}
\frac{g_{H\setminus F}(B)}{g_H(B)}
\ge e^{-\beta_c|E(F)|}r_B,
\]
since \(g_H(B)\le1\). Taking the product for both colors gives the source-sector lower bound stated after ID5. The paths are fixed before the outer graph grows. If a source has odd parity in a connected component of \(A_F\), its spin normalizer is zero there; the unnormalized marked measure gives this sector zero weight and does not assign a probability law to it. Removed physical marks are omitted by the same fixed source restriction.

## 3. Exterior records, uniformization, and the full history

For a given finite component \(C\) and its complete two-color integer record, all crossing counts vanish. The record event depends on finitely many lattice edges. In a sufficiently large finite outer graph its weights factor into the fixed internal two-current weight and the two independent vacuum partition sums on the true complement. Passing joint local-count probabilities, then conditioning on a positive-probability record, gives the same factorization in the infinite law. Equality on every finite count cylinder identifies the entire exterior product law. Summing the countable possible internal records gives the assertion conditional on \(C\) alone.

This is the original free induced-complement law \(Q_{F\cup C}^{00}\). The argument retains both colors and all integer counts. It is not a positive-association assertion and does not use an unproved coupling of three or more vacuum currents.

Let \(G_1=\|g\|_1<\infty\). A rate-\(G_1\) Poisson proposal process with iid locations \(g_z/G_1\), combined with a fresh actual complementary current pair at each effective proposal, gives the stated Markov chain. For each finite time interval there are finitely many proposals. Each revealed component is finite, so the union of deleted sets stays finite. The norm estimate \(\|L_g\|\le2G_1\) is immediate on bounded functions, and zero rates give the identity case.

The pre-sampled construction is justified only after the exterior factorization. Reveal the initial current pair's component of each proposed present vertex. Conditional on every finite reveal history, the unexposed exterior has the same fresh induced-domain law. Induction over the finite proposal history proves equality with uniformization, including proposal locations, ordered times and complete colored component records. A proposal at an absent vertex is an identity step and supplies no current information.

Waiting for an effective jump does not tilt the remaining partition: the total active rate is \(\sum_{z\notin F}g_z\), which depends only on the current state. Equivalently, in the independent vertex-clock description, all surviving components contribute the common factor
\(\exp[-t\sum_{z\notin F_t}g_z]\). Summability makes this product legitimate. Thus the construction verifies the full observed-history Markov property, not merely a fixed-time distribution.

Two successive fixed-root kernels reveal the union of the same original two components. The second root may already be absent. This proves both \(K_z^2=K_z\) and \(K_zK_w=K_wK_z\), including coincident roots, on all bounded functions. It proves no positivity for \(I-K_z\).

## 4. Complete-history TV and random descendants

Fix \(F,g,T\) and then a finite rate support \(J\). With rates restricted to \(J\), the entire history is a deterministic function of the complete initial current record of the components meeting \(J\setminus F\), together with the independent proposal process. This remains true with repeated queries and proposals after deletion.

Couple the finite and infinite complete \(J\)-records using ID5 and use the same proposals. Data processing bounds the TV distance between their histories by the record TV. Restoring the rate tail in either process changes its history only if an outside-\(J\) proposal appears by \(T\), with probability
\(1-e^{-T\sum_{z\notin J}g_z}\). The triangle inequality gives precisely ID8, including its factor two and the supremum-over-events TV convention. First taking the outer graph at fixed \(J\), and then enlarging \(J\), proves the assertion.

The state space of finite subsets of \(\mathbb Z^3\) is countable. If the bounded descendant functions \(h_H(F')\) converge at every fixed finite \(F'\), their expectations on the random deleted set pass by
\[
\left|E_Hh_H(F_t^H)-Eh(F_t)\right|
\le2C\,\operatorname{TV}(F_t^H,F_t)
  +E|h_H(F_t)-h(F_t)|.
\tag{RID2}
\]
The second term is bounded convergence on this countable limiting distribution. Functions on finite outer domains can be defined on all finite \(F'\) by using \(H\setminus F'\); for each fixed \(F'\) this agrees with the intended definition eventually. This harmless extension makes RID2 precise. It requires neither a common deterministic enclosure for all random holes nor a uniform convergence threshold over them.

The same reasoning applies to a fixed finite sequence of prescribed queries without clocks. This observation, used after ID11, is the correct passage for products of kernels.

## 5. The exact marked cone and the Laplace identities

The locality condition on the event \(E\) in ID10 is essential and matches DS6: it is one fixed function of the embedded ordered physical marks and their complete marked-component records. It may not inspect unrelated exterior components or secretly change with the ambient domain or a new source normalizer. Deleting an unmarked component leaves this object and this event unchanged.

All coefficients \(a(x)\) are nonnegative and summable over the fixed number of ordered physical slots. Spin normalizers lie in \([0,1]\), so the full unnormalized marked mass is bounded by \(\sum_xa(x)\), uniformly in the domain. At a fixed finite list of compatible source tuples, ID5 and convergence of their spin normalizers give complete marked-record TV. The coefficient tail controls all remaining tuples uniformly. This proves the unnormalized marked-measure convergence claimed after ID10, and the normalized convergence whenever the limiting mass is positive.

For a query outside the marked union \(U\), its component contains no physical mark, and hence no source of either color. Its original two-current vacuum weights are precisely those of the deletion kernel. Multiplication by the descendant marked observable cancels its complementary \(Z_0^2\) normalizer, as in the completely read DS7 proof. This identifies the one-query avoidance mass under the same original marked law. Iterating in the true complement and then using the finite-query limit from Section 4 proves the first ID11 identity. Inclusion-exclusion gives the all-query-hit identity. Idempotence treats repeated queries as repeated copies of the same indicator, not fresh independent tests.

Finite-support rates now give ID3 by the commuting Bernoulli product. The tail coupling and \(\sum g_z<\infty\) permit the support limit. For different fixed summable \(g_1,\ldots,g_k\), the product of generators is absolutely convergent; every queried tuple has the same original marked law in ID11. Summing its indicators gives
\[
(-L_{g_1})\cdots(-L_{g_k})h(F)
=h(F)\,E_{\nu_{h,F}}\prod_{j=1}^kM_{g_j}(U).
\]
The absolute bound \(h(F)\prod_j\|g_j\|_1\) justifies the interchange. A zero marked mass is treated in the undivided positive formula; no conditioning with zero probability occurs.

Since \(0\le M_g(U)\le\|g\|_1\), the Laplace expectation is entire in complex time. The bounded operator exponential is entire as well. Their equality on nonnegative real time therefore extends to all complex time. For real \(t\ge0\), the elementary Taylor remainder for \(e^{-tM}\) gives ID12 with the displayed factorial and the \(\ell^1\) rate norm. This says nothing about a susceptibility-normalized growing-source tail.

## 6. The three original laws in ID13

The pair-plus-vacuum law has ordered endpoints with density \(f_af_bG_F(a,b)/V(F)\), one pair-source current and one independent vacuum. Its physical pair belongs to a single complete positive-union component even when the two endpoints coincide: the coincident root is retained.

The unconditioned four-mark law has the product pair density and two original pair-source currents. Their physical marks may occupy two distinct components, so its transform for \(V^2\) uses their entire marked union \(U\). The connected fourth-source numerator is twice this law's mass on the event that all four physical marks join. Dividing by \(D(F)\) gives exactly the stated collision-conditioned law and its \(D/(2V^2)\) probability. It is a different law from pair-plus-vacuum.

The usual nonnegative current expansion of \(D\) includes the terms with all four physical slots at the same surviving vertex. Each such term is \(2f_z^4\): both pair correlations equal one and physical joining is certain. All other terms are nonnegative. Therefore \(D(F)\ge2\sum_{z\notin F}f_z^4>0\) whenever the surviving source is nonzero. This verifies the strict denominator assertion. The fully removed source has the prescribed zero interpretation.

The fixed-root representations of \(F_z\) and \(q_z\) are the same positive pair and connected mixed fourth formulas, with one physical \(\delta_z\) slot. Their separate transforms do not justify multiplying Laplace measures for \(F_zq_z\). The remaining-domain normalization obstruction described in DS is correctly retained.

Allowing the event \(E\) to inspect first-color odd edges inside a marked component does not change the component deleted by the vacuum kernel. Its clock mass remains \(M_g(U)\), the complete positive-union mass. In particular the theorem does not give a native-first-odd Laplace formula.

## 7. Actual infinite Gamma, Psi, Phi and B

For a fixed summable source \(f\), write \(W=\|f\|_1\). Both \(V(F)\) and its true induced-complement value lie in \([0,W^2]\); GKS gives the needed direction of domain monotonicity. Thus
\[
0\le\Gamma_z(F)\le W^4,\qquad
0\le\Psi(F)\le W^5.
\]
The rooted spin quantities satisfy \(|F_z|\le W\) and \(|q_z|\le C W^3\), so \(\Phi\) is uniformly bounded by \(C W^5\) as well. These constants control summable source and rate tails at the fixed source scale.

For each fixed \(F,z\), couple the finite and infinite complete \(C_z\) records in TV. At every fixed finite component value, the two descendant spin variances converge by the finite-hole construction and absolute \(\ell^1\) moment convergence. The square of their loss is bounded by \(W^4\). The countable-record argument therefore passes \(\Gamma_{z,H}(F)\) to \(\Gamma_z(F)\). Summation against \(f_z\) passes \(\Psi_H(F)\), with a source tail bounded uniformly by \(W^4\sum_{\mathrm{tail}}f_z\). The ordinary spin correlations similarly pass \(\Phi_H\).

For \(-L_f\Psi\), expose one more complete vacuum component in the actual induced domain. The descendants \(\Psi_H(F\cup C_w)\) converge for every fixed finite record by the preceding result. They are uniformly bounded. The same TV/countable convergence argument and summable \(f_w\) then prove ID15. This is the needed justification for the random finite hole before the second vacuum draw; deterministic-box convergence alone would not give it.

The elementary jump-square formula gives the first ID16 identity directly. The finite DS15 coefficient-six relation passes through the just-proved bounded descendant limits. The second generator moment of the same original \(D\)-marked law gives the last ID16 identity, retaining its sign:
\[
D\,E_{\widehat Q^{\rm four}}M_f(K)^2
=4(-L_f)\Phi-6\mathfrak B_f.
\]
The second deletion uses a fresh pair in the true induced complement. This is not a union of four independent vacuum currents on the original graph.

Finally, at fixed \(R\), ID15 gives an ordinary convergent real sequence \(\mathfrak B_{f_R|H,H}\). Negative part is a continuous function of this scalar, and \(D_{f_R|H,H}\to D_{f_R}>0\). The susceptibility normalization in ID17 is fixed before the outer limit. This proves the displayed equality of the old outer limsup and the actual infinite functional. It proves no bound on that functional as \(R\) changes.

## 8. Accepted boundary and proof status

The new work is the actual finite-hole law, fresh-domain process, full-history TV, random-descendant limit, summable marked extension and existence of the same-law infinite sixth-degree functional. The finite semigroup, marked normalizers and coefficient six are accurately credited to the complete DS/FE source chain.

No numerical result is needed or used. The author's floating spectral searches do not certify a sign or a counterexample, and the isolated-root roundoff values were explicitly excluded. The root review does not promote those files into evidence.

The theorem is confined to summable nonnegative rates and fixed-source outer limits. It does not construct a whole-lattice constant-rate process, establish a uniform macroscopic coupling, prove \(\mathfrak B_f\ge0\), control \(\mathfrak B_{f_R}^-/(D_R\chi_R^2)\), or supply positive native mass. The critical Binder lower amplitude and the original full conformal scaling limit remain open.

The entire frozen author body was left unchanged. Other unit files were read only. Exact reviewer-source and full remote/local readback identities are bound in the companion source record. This review is complete at the stated scope and has no mandatory mathematical correction outstanding.
