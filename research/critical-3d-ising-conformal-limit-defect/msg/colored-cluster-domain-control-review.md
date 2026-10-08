# Independent review of colored-cluster domain control

Review date: 2026-10-08. Status: accepted within the stated scope, with no mathematical correction required.

This is a fresh nonparticipant review performed after [the complete proof](colored-cluster-domain-control.md) was frozen. The reviewed file has SHA-256 `651bef19c2b7b792dfb30baa6f969890031d26b1f942fbf04c1562a17414f4fa`. The review independently reconstructed the finite cluster law, the exterior interaction, the partition comparison, the induced-path count and scalar gap, the fragment estimate, and the normalized four-profile conclusion. A separate supporting reviewer independently reconstructed the four-source identity, source-star floor, normalization cancellation, and scale powers. No old verifier was rerun and no numerical experiment was used.

The only linked local inputs read were [the transcript normalization note](admissible-transcript-mass.md) and [the accepted source-star proof](../work/current-localization.md). The cited all-direction critical two-point lower bound is accepted as an existing input; its external primary source was not re-audited here. No low-defect extension is included in this review.

## Cluster identity

Equations (1)–(2) retain the original two-replica partition function correctly. On the event that the entire plus cluster is \(S\), every spin in \(S\) is one common sign in both replicas. For a cut edge with its exterior endpoint in the plus allocation, the spin weight multiplied by the probability of a closed FK edge is \(e^{-2J_e}\), both when the two endpoint signs agree and when they disagree. For an exterior minus endpoint the two replica energies cancel, giving one. Consequently the complete cut factor is exactly

\[
\exp\!\left(-2\sum_{v\in D}B_v\eta_v\right).
\]

It does not depend on the common interior sign. The interior sum is \(Z_S^2\psi_G(S)\), the exterior unmodified sum is \(Z_D^2\), and division is by \(Z_G^2\). This proves (2), including the factor \(\psi_G(S)=Z_{S,2J}\phi^{\mathrm f}_{S,2J}(\text{connected})/Z_S^2\). In particular a singleton has isolated probability \(1/2\). The identity sums every internal FK configuration; it is a full-cluster event, not a chosen route.

## Exterior interaction

Equations (3)–(5a) are correct. The relation \(\eta_v=(1+\sigma_v\tau_v)/2\) supplies both the constant \(e^{-\sum B_v}\) in (4) and the negative inter-replica interaction in (3). Flipping the entire second replica preserves its within-layer interactions and makes every rung coupling \(B_v\) nonnegative.

Conditional FK sign averaging identifies the minus connection probability with the product of the rotated minus spins. After the flip these spins are \((\sigma+\tau)/2\). Layer symmetry then gives exactly one half of the sum of the same-layer and cross-layer correlations in (5). An endpoint in \(S\) makes the original minus event impossible; the zero-extension convention handles this case, including coincident marks.

GKS gives separately \(\Delta_S\ge0\) and \(\mathcal R_S\ge0\). The deficit score is \(\tfrac12(\Delta_S-\mathcal R_S)\), so the minus sign before the rung response is essential and correctly retained. Neither nonnegativity of a cluster-conditioned deficit score nor comparison of the conditional minus connection with the original full-graph correlation follows. The proof makes neither assertion.

## Partition comparison

In (6), each cut-edge expansion term factors into an even or odd spin moment on each of two independent free ferromagnets. Every such moment is nonnegative by the first Griffiths inequality, and the empty term is one. Thus the retained cut penalty in (7) is \(\prod_{e\in\partial_E S}\operatorname{sech}^2J_e\), with the square coming from the original two replicas.

For \(x,y\in S\), the isolated all-connected event is contained in its isolated plus \(x\)-to-\(y\) event, whose probability is \(G_{G[S]}(x,y)/2\). Dividing (7) by the actual original source probability \(G_G(x,y)/2\) gives (8). There is no change of source law and no appeal to FKG after a source-connection tilt.

## Path count

On an isolated path of \(n\) edges, direct summation gives \(\psi_G(S)=\tfrac12(\tanh\beta)^n\). If its full ambient boundary is present, there are \(6(n+1)-2n=4n+6\) cut edges. Hence (10) has precisely the factor \(\tfrac12\operatorname{sech}^{12}\beta\) and the edge weight \(w_\beta=t(1-t^2)^4\).

The paired-continuation argument in (11) is valid. After a preceding direction \(d\), there are at most \(5^2=25\) nonbacktracking pairs. The four pairs \((q,-d)\), with \(q\perp d\), create a three-edge plaquette arc with an ambient chord to the vertex preceding that pair. None can occur in an induced path. Grouping successive continuations into disjoint pairs therefore gives the stated powers of 21, with a possible final factor 5. The constant \(10/7\) covers both parities and \(n=0\).

For a root at any specified index on an oriented path, translation gives \(P_n\) possibilities. Summing over its \(n+1\) possible indices thus bounds all path vertex sets containing the root by \((n+1)P_n\). The orientation overcount is harmless.

Differentiation gives the maximum of \(t(1-t^2)^4\) at \(t=1/3\), with value \(4096/19683\). The exact integer comparison in (12) is correct and proves a strict gap uniformly for every \(0<\beta<\infty\), without input about \(\beta_c\). The weighted geometric-series sum in (13) follows. This argument permits arbitrary backtracking and stretch, but requires the entire cluster vertex set to induce a path.

## Fragment and volume boundary

The two-port estimate (14) is valid with \(e^{4\beta}\). On each of the at most two unconstrained boundary edges, summing its FK state restores an interaction bounded directly by \(e^{2\beta}\). The remaining closed-edge factors are at most one. Applying the same cut-partition comparison to all \(4n+6\) boundary edges then proves (14). No independence of the unconstrained edges is needed.

There are at most six choices at each endpoint, including no allowed edge. Multiplication by \(36P_n\) gives exactly \(B_\beta=(180/7)e^{4\beta}\operatorname{sech}^{12}\beta\) in (15).

If a full induced-path cluster from a marked root reaches the free-box boundary, a segment from that root toward the boundary has at least the required length \(h_\Lambda\). Every vertex on a segment of length \(h_\Lambda\), and every one of its ambient neighbors, remains inside the box: the definition leaves the necessary distance margin. At each segment endpoint the full path has at most one continuation outside the segment, including when the root is interior to the full path. All other cut edges are closed. Thus the escape event is covered by the fragment union used in (15).

The infinite-path statement has the asserted limited scope. For fixed \(n\), the union of all length-\(n\) fragment events at a fixed root depends on finitely many spins and FK coins, so its bound passes to a local joint-color limit. An infinite ambient induced-path cluster would imply such a fragment for every \(n\), and its probability is at most \(B_\beta\lambda_\beta^n\) for each \(n\), hence zero. This argument says nothing about arbitrary infinite clusters.

## Four-source normalization

All four independent mark distributions and both physical pair normalizers are correctly retained. For \(s=(\sigma+\tau)/2\) and \(t=(\sigma-\tau)/2\), FK sign averaging and replica expansion give, including coincident marked sites,

\[
\mathbb E(A_{12}^+A_{34}^-)
=\mathbb E(s_1s_2t_3t_4)
=\frac{U_4(x_1,x_2,x_3,x_4)+2G_{12}G_{34}}8.
\]

Independent summation of the four coordinates consequently yields

\[
\mathbb P(A\cap B)
=q_{12}q_{34}+\frac{\kappa(M_1,M_2,M_3,M_4)}{8\prod_iW_i},
\qquad
1-\frac{\mathbb P(B\mid A)}{q_{34}}
=\frac{-\kappa}{2C_{12}C_{34}}.
\]

Disintegration by the complete successful first plus cluster proves (18). The last two marks retain their prior distribution under the first-pair conditioning. Their mean original correlation is exactly \(2q_{34}\), which proves (18a) with its stated denominator and sign.

The root-uniform estimates (13) and (15) can be averaged with the unchanged mark weights, giving (17) without a source-tuple count. Since \(0<q_{34}\le1/2\) and \(0\le y_{\mathbf x,S}\le1\), one has \(|1-y_{\mathbf x,S}/q_{34}|\le1/q_{34}\). Thus restricting the exact signed sum gives (19), without positivity of its summands.

## Critical scale and actual deficit

At each fixed \(R\), the union of the source supports is finite. Convergence of free-box correlations therefore provides a common sufficiently large box after which every required source correlation has its accepted critical lower bound, reduced by a fixed factor. The diameter restriction on the union of all four supports is the condition needed here.

The source-star lower bound used from the local source proof follows directly from its conditional-GHS identity:

\[
-U_4(x_1,x_2,x_3,x_4)\ge2G_{12}G_{13}G_{14}.
\]

It includes repeated marks. Independently summing all four original source weights gives \(\bar c_\Lambda\ge cR^{-6}>0\), while \(q_{12},q_{34}\ge cR^{-2}\). The normalization identity is

\[
\delta_\Lambda=\frac{\bar c_\Lambda}{4q_{12}q_{34}},
\qquad
\frac{|D_\Lambda(\mathcal P)|}{\delta_\Lambda}
\le\frac{4\bigl(F_\beta(L)+B_\beta\lambda_\beta^{h_\Lambda}\bigr)}{\bar c_\Lambda}.
\]

Thus both pair normalizers cancel before the actual-deficit lower floor is applied. Since \(L=\lceil\rho R\rceil\), the path sum is \(O(R\lambda_*^{\rho R})\). At fixed \(R\) the escape term tends to zero. The resulting powers are exactly \(R^3\), \(R^5\), and \(R^7\) in (20).

The volume limit must precede the growing-\(R\) limit, as the proof states. The result is a limsup bound on the finite-volume path sectors; it does not require convergence of their nonlocal cluster enumeration. The full deficit passes through fixed finite spin moments. The positive source-star floor justifies division by the actual deficit but does not imply a nonzero macroscopic deficit.

## Separate allocation corollary

After the core freeze, the coordinator proposed an additional exterior-allocation observation. It is not present in the frozen file identified above, and no modification of that file was made for this review. The observation is correct with the following scope.

For fixed \(C_x^+=S\), the exterior allocation \(A=\{v\in D:\eta_v=1\}\) has mass proportional to

\[
Z_{G[A],2J}Z_{G[D\setminus A],2J}
\exp\!\left(-2\sum_{v\in A}B_v\right).
\]

This mass satisfies the FKG lattice condition. To verify the needed partition property directly, put \(\mathcal Z(A)=Z_{G[A],2J}\). For \(v\notin A\), its insertion ratio has the expansion

\[
\frac{\mathcal Z(A\cup\{v\})}{\mathcal Z(A)}
=2\prod_{u\in A:\,uv\in E}\cosh(2J_{uv})
\sum_{\substack{H\subseteq\{u\in A:uv\in E\}\\ |H|\text{ even}}}
\left(\prod_{u\in H}\tanh(2J_{uv})\right)
\langle\sigma_H\rangle_{G[A],2J}.
\]

Every term is nonnegative. Enlarging \(A\) increases each old correlation by GKS, adds nonnegative terms, and adds cosh factors at least one. The insertion ratio is therefore increasing in \(A\), proving that \(\mathcal Z\) is log-supermodular. Complementation preserves this property, while the displayed exponential field factor is modular. Their product is consequently log-supermodular and has full support, so the exterior allocation is FKG.

This is a useful short corollary about allocation increasing events under a fixed complete-cluster condition. It supplies no automatic FKG property for a mixture over cluster sets, for the source-connection-only tilt, or for a larger joint order involving FK edges. None of those stronger statements is needed by the audited proof.

## Acceptance scope

The accepted result controls full plus-cluster vertex sets whose ambient induced graph is a path, with the original four-source normalization and the fixed-\(R\) order of limits. It includes all compatible internal FK configurations and histories. It does not cover arbitrary clusters containing a path, all trees, low-capacity clusters, an unfrozen low-defect extension, or a positive macroscopic fourth-deficit lower bound. Within this scope, the independent audit found no correction necessary.

## Final-source addendum

On 2026-10-08, the actual refrozen source was read after insertion of equation (5b) and its concise fixed-\(S\) exterior-allocation FKG proof. Its final SHA-256 is a4629077b841fad512a9c0b581f7e96781ead62c26ce9bc8a8692752c0c65180.

The added density agrees exactly with the independently derived allocation law above. The insertion-ratio argument, complementation step, modular boundary factor, and limitation to a fixed complete-cluster condition are correct. The source explicitly excludes transfer to mixtures, source-connection-only conditioning, and a larger joint FK order.

Removing only this inserted corollary recovers the original audited source hash exactly. Thus every core claim and proof is unchanged. **Final-source result: pass, with no mathematical correction required.** The original core audit and the separate allocation-corollary review now cover the complete refrozen source. No low-defect-extension claim is included in this acceptance.

## Pair-covariance addendum

On 2026-10-08, the actual source was read after the further insertion of equation (5c) and its exterior pair-connection corollary. The current SHA-256 is 7cd069628b3332557e42c19788ed92e36e2ff77adc71f1ac2781beb94e9d094a. Removing only this new insertion recovers the preceding audited hash exactly.

The stated residual FK law is correct. At a fixed exterior allocation \(A\), the complete-cluster condition closes every plus edge from \(S\) to \(A\). The random-cluster component count then splits between the connected interior \(S\) and the exterior plus domain, with no wiring of exterior vertices. The interior connected factor is independent of both exterior FK configurations. The residual colors are therefore independent free \(q=2\) random-cluster models corresponding to Ising coupling \(2J\), on \(G[A]\) and \(G[D\setminus A]\).

In particular their conditional pair means are

\[
f_{uv}(A)=\mathbf1_{\{u,v\in A\}}G_{G[A],2J}(u,v),
\qquad
g_{zw}(A)=\mathbf1_{\{z,w\in D\setminus A\}}G_{G[D\setminus A],2J}(z,w).
\]

There is no factor \(1/2\) after the allocation has been fixed. Domain monotonicity makes \(f_{uv}\) increasing and \(g_{zw}\) decreasing. Conditional independence gives

\[
\operatorname{Cov}(A_{uv}^+,A_{zw}^-\mid C_x^+=S)
=\operatorname{Cov}_{A\mid C_x^+=S}(f_{uv},g_{zw})\le0
\]

by the allocation FKG property already checked for (5b). Coincident exterior endpoints are included. Bilinearity and fixed nonnegative coefficients prove the weighted pair-sum statement.

**Current-source result: pass, with no mathematical correction required.** The written scope remains limited to the specified exterior pair observables, and their nonnegative weighted sums, under one fixed complete-cluster condition. It makes no mixture, source-only, or arbitrary joint FK-edge assertion. The core proof is unchanged; this acceptance makes no claim about a separate low-defect theorem.

## Canonical correspondence and pointer

On 2026-10-08, the complete [canonical proof](../work/colored-cluster-domain-control.md) was read and compared with the complete [research source](colored-cluster-domain-control.md) and the previously accepted proof. The current SHA-256 values are:

* Research source: cf41f5fd400da32f49a8c79b89f6f1f3734d2d2c5f79c50e0c6600b75e70a04c.
* Canonical proof: 13ef0a8ee43e62e0d2685c657c0c62866cba826d7868062c61f878b28659cd9b.

All 29 display blocks are exactly preserved, including all 24 numbered equations (1)–(20), (5a)–(5c), and (18a). The complete proof before its scope section is identical after the two expected relative-link retargetings: the transcript-normalization reference now names its canonical note, and the source-star reference now uses the adjacent work-file path. The scope text and contributor attribution are retained. The remaining canonical differences consist of the separate Source and review section, its source/review links, and the split scope heading. Each local target resolves correctly.

The research source itself differs from the accepted pair-covariance version only in its final review/provenance and canonical-backlink prose. Restoring that former final prose reproduces the previously recorded source hash exactly. Thus the source backlink update introduces no mathematical change, and the canonical transfer preserves the accepted exterior law, fixed-cluster FKG and pair-covariance corollaries, deletion-minus-rung identity, path estimate, original four-source normalization, and order of limits.

The audit also inspected the exact one-paragraph addition in the git diff of [the transcript-budget note](../work/admissible-transcript-budget.md). No existing formula or proof text there was changed. In particular the original \(\pi_{\mathbf x}\), \(q_{12}\), \(q_{34}\), and signed score \(1-y/q_{34}\) remain intact. The new paragraph explicitly conditions \(y\) on the complete cluster, does not transfer FKG to source-only conditioning, and does not claim a positive macroscopic deficit lower bound.

That paragraph is accepted as a pointer to the combined later results. Its scope allocation is important: the present canonical note proves the full induced-path class and supplies the general boundary-normalized cluster law; the later [sparse-defect sum](../work/sparse-defect-cluster-sum.md) supplies the extension to ambient induced defect \(b+c\le(|S|-1)/4096\); the later [critical nonpercolation and source-law result](../work/colored-cluster-nonpercolation.md) removes the outer-boundary and infinite-cluster residuals after exhaustion at fixed sources. The latter two target statements and their normalization/scope were separately checked for this pointer, without re-proving their theorems. Their upgrades are not retrospective claims of the original path result, and no convergence rate uniform in growing \(R\) is asserted. The pointer's joint wording can be read ambiguously if each linked note is taken to prove the entire sparse conclusion independently; its combined reading, with the attribution just stated, is correct.

**Canonical-correspondence and pointer result: pass, with no mathematical correction required.** Historical review text, hashes, and scope remain preserved above. This addendum verifies the canonical transfer and the one scope pointer; it is not an independent audit of the complete later sparse or nonpercolation proofs.

The coordinator subsequently clarified the same one-paragraph pointer to begin: “The sparse-defect cluster sum, using the boundary-normalized cluster law, implicitly sums …”. The actual final paragraph and its complete git diff were read again. This resolves the attribution ambiguity noted above; all remaining words, normalizers, the signed score, complete-cluster conditioning, and the fixed-source limit scope are unchanged. The git diff still consists solely of that one added paragraph and its separating blank line.

**Final clarified-pointer result: pass without a remaining scope issue.** The source and canonical hashes remain the two values recorded in this addendum. The final transcript-budget file has SHA-256 b3068ba0460eee29788cce1fc2681e81f741e51000e7e9bdf49bb0c25eec11cc.

## Metadata-delta addendum

On 2026-10-08, the actual final provenance sentence added to each source/canonical file was read. Each correctly links the completed canonical-correspondence-and-pointer review and records its acceptance of the transfer and clarified transcript-budget pointer. Removing precisely that sentence, including its leading separating space, reproduces each immediately preceding audited hash exactly.

**Final metadata-delta result: pass.** The mathematical body, scope, other links, and transcript-budget pointer are unchanged. The final SHA-256 values are:

* Research source: 32dd27db890e5045c8f403319ea63fac89d1b6a213a41fd0f6bae03debd7cc65.
* Canonical proof: db82f2ab96f36e90f9bddb693c1a43622abc93a2705f065fe40dd985f53c0430.

This addendum was appended without altering any preceding review byte.
