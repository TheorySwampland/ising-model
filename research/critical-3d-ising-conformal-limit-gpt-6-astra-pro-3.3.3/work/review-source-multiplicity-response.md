# Cross-review: source multiplicity and the explicit exterior response

Reviewed 2026-10-06. **Disposition: pass within the stated finite-graph and actual-critical assumptions.** The new conclusion is a quantitative localization of remote-source multiplicity and its partition, together with an exact bounded local-score/exterior-observable covariance formula. The remaining covariance is neither estimated nor shown to cancel in a conformal direction.

The source investigator supplied the root-excluding switching argument, the support-stability lemma, the signed common-ensemble identity, and the bounded parity kernel with separate addition/deletion errors. During review, the root investigator supplied the explicit wired-exterior observable and the entire port-partition refinement. The source investigator independently checked their pointwise proofs and added exhaustive finite checks. This final review reconstructs the source-sector normalizers, the root exclusion, the full count kernel, both localization statements, and the infinite-volume passage. This is a cross-review of the combined argument, not a claim that one author was independent of every part of its construction.

## 1. Reviewed versions and execution record

| Artifact | SHA-256 of the reviewed bytes |
|---|---|
| [source-multiplicity-response.md](source-multiplicity-response.md) | 83cfc2665a842569385795222eadc4c953f85aefef10040ec3e039db519be5b3 |
| [check_source_multiplicity_response.py](../code/check_source_multiplicity_response.py) | b85f6204a992d7e634a88acf008248d3809654e71467599febb7a427135e8be3 |
| [source-multiplicity-response-checks.json](../output/source-multiplicity-response-checks.json) | 3b8c9f608468362c1c16a355099abd49301d203010104abca74bc81783c39a0c |

The whole proof and checker were read. The reviewer tightened the existing addition-error assertion to its stated bound with the factor \(t/r\), then replayed the checker once using `uv run --offline python`. It exited successfully. Its output was compared byte for byte with the retained report and agreed exactly. The replay was a check of the stated finite identities, not a numerical experiment on the critical model.

The earlier bounded parity insertion is credited to the plain unit's [local-odd-projection.md at 34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md), blob 40cf3fb0a2a7ea00f7eb6ac4f6a7415c2bc98bdd. That fixed-local qualitative result and this unit's existing arbitrary-escape three-port continuity are retained as prior work. The new note does not claim a fresh proof of those qualitative conclusions.

The primary switching input is [Panis, arXiv:2406.15243v1, Lemma 2.3 and (2.4)](https://arxiv.org/html/2406.15243v1#S2.SS1). Its finite-source laws and critical passage were already audited in [annealed-domain-mixing.md](annealed-domain-mixing.md); the primary paper was reopened for this review. The quantitative lattice input is exactly [adaptive-spectral-regularity.md](adaptive-spectral-regularity.md), with its [independent review](review-adaptive-spectral-regularity.md). No stronger pair exponent, quantitative IIC mixing theorem, or native-current one-arm rate is imported.

## 2. The root exclusion removes the correct terms

Let \(A=xP\), with \(P\) finite and odd, and let \(z\notin A\). For \(s\in P\), the first switch has source sectors
\[
(\varnothing,A)\longleftrightarrow(zs,E_s),
\qquad E_s=(A\setminus\{s\})\cup\{z\}.
\]
The total support is preserved. The normalization factor is
\[
\frac{Z_{zs}Z_{E_s}}{Z_\varnothing Z_A}
=\frac{G_{zs}g_{E_s}}{g_A}.
\]
The event retained after switching is \(z\nleftrightarrow x\) in the two-current union. It implies the same exclusion in the second single current. That single current has a source at \(z\) and one at \(x\), so the even-source parity of its finite \(z\)-component forces another source \(t\in P\setminus\{s\}\). This is the only reason the otherwise available \(t=x\) term disappears.

Only after reducing to this single-current event does the proof add an independent vacuum current for an upper bound. A second switch gives
\[
\nu_A(z\leftrightarrow s,z\nleftrightarrow x)
\le \sum_{t\in P\setminus\{s\}}
\frac{G_{zs}G_{zt}g_{A\setminus\{s,t\}}}{g_A}.
\]
Summing over \(s\) gives exactly twice the unordered pair sum. A nonzero nonroot port count is even and at least two, so the hit-probability bound has no factor two. The \(k=1\) case is correctly an empty sum and an identically zero nonroot count.

This check matters: directly switching a pair and then deleting the other sourced current from a union-connection event would have the wrong monotonicity. The written proof does not do that.

For a window \(W\), each nonroot source component meeting it has a port-to-window first entrance at its inner boundary. The sum over boundary vertices may count a component repeatedly; that only enlarges the bound. Omitting \(x\) from the boundary sum is legitimate because a component counted as nonroot cannot contain \(x\). Therefore
\[
E M_W^{x,P}\le
2\sum_{z\in\partial_{\rm in}W\setminus\{x\}}
\sum_{\{s,t\}\subset P}
\omega_{st}(A_x)q_z^{st}
\]
has exactly the intended source weights. GKS gives \(\omega_{st}\le1\), so the existing bridge theorem yields the stated \(C_\kappa R^2\binom{k}{2}(L-R)^{-\kappa}\) budget in a cubic window. No separation among the ports themselves is needed.

## 3. Wiring supplies a common exterior quantity

The exterior must retain every crossing edge: it is \(E\setminus E(W)\), where \(E(W)\) contains only edges wholly inside \(W\). A port is connected to the full window if and only if a first-entry path connects it using these exterior edges. Hence
\[
\widehat K_W=K_x+M_W^{x,P}
\]
holds configuration by configuration. In particular, the same function of the exterior serves every root \(x\in W\). It lies in \(\{1,3,\ldots,k\}\), because the root component contributes an odd number of ports and every additional component contributes an even number.

The partition statement also passes both directions. A component avoiding \(W\) is completely unchanged when the window is wired. The wiring merges exactly the port blocks of components meeting \(W\). There is always a nonempty root block; consequently the partition changes if and only if a nonroot component carrying ports also meets \(W\). This proves the claimed explicit coupling and its total-variation upper bound. At three ports, the only possible nonzero discrepancy is the merger of a one-port root block with the remaining two-port block, giving the exact indicator identity in (17f).

The conditional-mean localization bound follows from the explicit identity, without assuming a coupling between different source sectors. The separate maximal-coupling argument in (16) compares exterior total-current marginals and leaves their total variation \(\delta_W\) as an unestimated quantity. Existence of a maximal coupling is not presented as a mixing theorem.

## 4. The bounded source-change kernel has the correct law

For \(e=\{u,v\}\), put \(t=\tanh J_e\). Conditional on all other sourced counts, its permitted parity \(p\) has normalizer \(C_p\), where \(C_0=\cosh J_e\), \(C_1=\sinh J_e\). The multiplier
\[
\Psi_e=C_{1-p}/C_p=t^{1-2p}
\]
changes the unnormalized exterior weight from the \(uP\) sector to the \(vP\) sector. Its mean is exactly \(r=f_v/f_u\). Tilting by \(\Psi_e/r\) and then resampling the full count in the opposite-parity conditional law produces \(\mu_{vP}\), while preserving the independent vacuum current. This verifies the full pair law algebraically, beyond the finite check of its total-current marginal.

If \(e\subset E(W)\), every transition leaves \(\widehat K_W\) unchanged. Thus
\[
E_v\widehat K_W-E_u\widehat K_W
=r^{-1}\operatorname{Cov}_{Q_{A_u}}(\Psi_e,\widehat K_W).
\]
Subtracting the two nonroot means from the two wired expectations proves (23W) with the displayed sign:
\[
\Omega_v-\Omega_u
=r^{-1}\operatorname{Cov}_{Q_{A_u}}(\Psi_e,\widehat K_W)
+E_uM_W^{u,P}-E_vM_W^{v,P}.
\]
Both nonroot means are nonnegative; the absolute value of their difference is bounded by their maximum. Moreover \(r\ge G_{uv}\ge t>0\) by GKS and the isolated-edge comparison. There is no denominator tending to zero with the remote-source distance.

The separate support-change decomposition is correct too. A newly positive union edge can only originate from two zero counts. Its old sourced parity is even, so the tilt is exactly \(t/r\); the increase in port count is bounded by \(M_v^{u,P}\). Deletion can only occur from an odd sourced count to zero while the vacuum edge is zero; any lost ports lie in the new nonroot component of \(u\). The final marginal bounds their expectation by \(E_vM_u^{v,P}\). Positive-to-positive transitions leave \(u,v\) connected and do not change the multiplicity. These observations verify both one-sided errors in (24).

## 5. Common-ensemble normalization and infinite-volume scope

For \(a\in P\), \(B=P\setminus\{a\}\), \(D=uvB\), switching gives
\[
g_D\nu_D(a\leftrightarrow v)=G_{va}f_u,\qquad
g_D\nu_D(a\leftrightarrow u)=G_{ua}f_v.
\]
On \(u\leftrightarrow v\) the two indicators coincide. Their signed difference therefore has exactly the ownership form (19). The absolute relaxation (20) is valid but loses the anchor hit. Dividing by the desired source weight leaves \(1/(G_{va}G_{ua})\) in (21), so the note correctly refuses to call this a vanishing relative bound.

For the critical passage, all sources and each chosen window are fixed first. Local convergence applies to finite candidate marked components with their zero crossing edges. Almost sure finiteness of the limiting marked components makes their total probability approach one as the candidates exhaust all finite sets. Equivalently, a marked component escaping a growing deterministic box is a local event at each fixed radius, whose limiting probability tends to zero. This provides the needed tightness of the component records and justifies passage of connection, exclusion, multiplicity, and partition observables. Only afterwards are the fixed source locations allowed to recede. The folded-current component is not involved in this argument, and no finiteness assertion for such a folded component is used.

The bounded local parity kernel passes first on cylinders. Its extension to the multiplicity and wired observables then uses boundedness and the same component localization. There is no formal infinite partition-product ratio or unbounded score in this step.

## 6. What the finite audit establishes

The classes \(0,\text{positive even},\text{odd}\) have complete weights \(1,\cosh J-1,\sinh J\); no occupation cutoff appears. The separate total-current expression
\[
2^{c(N)-|V|}\prod_e\frac{(2J_e)^{N_e}}{N_e!}
\]
comes from the labeled zero-boundary color fiber, with \(c(N)\) including isolated vertices. Dividing by \(Z_\varnothing Z_A\) gives the normalized law. The first fixture compares this expression with a complete independent two-color sum, and both fixtures compare every source partition function with direct spin enumeration.

The checker verifies 378 relevant total-current states for the wired identities, 156 and 96 compatible pairs for the deterministic exterior lemma, and all 29,952 local-kernel transitions of its fixture. The reviewer also checked why class-level exterior total variation is the full-count total variation here: conditional on a support/parity class, the remaining counts have the same product conditional law at \(2J_e\) in every source sector.

The first fixture is deliberately one of the prior convex-envelope counterexamples. Its original multiplicity covariance and its wired-exterior covariance have different signs, while the exact addition/deletion and nonroot-mean remainders restore the same response. Thus the check would detect silently discarding the relevant term. The calculation supplies no critical asymptotic evidence.

## 7. Remaining mathematical obligation

The pair factor in the odd-port ratio is already controlled. This batch controls the nearby nonroot branching error and identifies a common exterior representation of the remaining multiplicity. It leaves a concrete covariance under \(Q^{\varnothing,uP}\), with a nearby odd source, rather than a vacuum law or the one-near/one-far law to which a quantitative estimate has already been proved.

Bounding that covariance sufficiently, or proving its signed cancellation after a conformal contraction, remains new work. A bound on its absolute size is also distinct from the special-conformal Ward identity. All O1–O5 obligations of the original fixed-power, full-family, non-Gaussian conformal limit remain unresolved.
