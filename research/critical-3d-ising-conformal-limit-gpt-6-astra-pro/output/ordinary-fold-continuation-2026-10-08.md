# Ordinary-fold continuation — original variance and the remaining amplitude

Research date: 2026-10-08 (Asia/Shanghai). Unit: **Ising 3.3.1**.

The active route now has a direct, all-scale inequality in the original critical model:

\[
\boxed{\delta_R\ge4b_{\beta_c}\Gamma_R.}
\]

The new task is a positive lower bound for the normalized collective conditional connector quantity \(\Gamma_R\). That lower bound is **not proved**. The alternative original-source count-entropy route remains a separate challenger. All original O1–O5 remain open. The fixed statement is in [problem.md](../input/problem.md), and the current decision source is [research-plan.json](../input/research-plan.json).

## 1. Exact actual-model interface

The complete derivation is [OF1–OF19](../work/ordinary-fold-connector-defect-interface.md), with a [full independent review](../work/review-ordinary-fold-connector-defect-interface.md) and [source record](../input/sources/ordinary-fold-connector-defect-interface.json). Its primary peer mathematical checkpoint is `047b2744f581ba861fe41424c559588792a20d72`; its own scalar-comparison and prediction inputs are pinned at `545da60a15bcc9aa5bd01447194c144b2afbd353`.

Let \(u,v\) be the original nonzero nonnegative compact smooth opposite profiles, relabeling the left profile as \(u\). Put \(w=u+v\), \(u_R(x)=u(x/R)\), and

\[
V_R=\mathbb E M_{w_R}^2,\qquad
D_R=-\kappa_4(M_{w_R}),\qquad
\delta_R=\frac{D_R}{2V_R^2}.
\]

Use the original zero-field critical free state and the fixed bond reflection \(\theta(x_1,x_2,x_3)=(1-x_1,x_2,x_3)\). In each symmetric free box \(\Lambda_n=\{-n,\ldots,n+1\}^3\), the ordinary spatial fold has positive rungs. Its allocation law is proportional to

\[
Z_{H_n[A],2\beta_c}\,Z_{H_n[A^c],2\beta_c}
\exp\!\left(2\sum_{x\in A}h_x\right),
\qquad h_x=\beta_c\mathbf1_{\{x_1=0\}}.
\]

The two conditional color domains are complementary induced subgraphs. Their common allocation reveal past is retained throughout. For a deterministic permutation \(\eta\) of the finite half-graph, define \(I_{n,R,\eta}\) as in OF5–OF6: sum over pivots of the expectation of the product of the two conditional separated FK-pair connector sums, with four independent \(u_R\) source weights. Cross-factor source labels may coincide. The revealing order is selected before the allocation is sampled.

Set

\[
\Gamma_R=\limsup_{n\to\infty}
\frac{\max_\eta I_{n,R,\eta}}{V_R^2},
\quad
b_\beta=\frac{\tanh^4(2\beta)}{4\cosh^2(6\beta)q_6^2},
\quad
q_6=\frac{(1+\tanh(2\beta))^6+(1-\tanh(2\beta))^6}{2}.
\]

The finite fourth-cumulant identity, allocation FKG and connector insertion estimate give

\[
D_{\Lambda_n}(w_R)\ge D_{\Lambda_n}(u_R)
\ge8b_{\beta_c}I_{n,R,\eta}.
\]

The first inequality is positivity of the fourth-Ursell tensor under an increase of nonnegative source weights on the **same graph**. It is not coupling or random-domain monotonicity. Optimize over the finite deterministic orders, then pass to the free outer limit at fixed \(R\). Local moment convergence for the fixed finite source gives the displayed \(\delta_R\) bound. No limiting allocation conditional law or limiting optimal order is needed. The definition may depend on the chosen exhaustion; no exhaustion-independence theorem is claimed.

The reflected copy of \(u_R\) is auxiliary and need not equal the original \(v_R\). Its mixed fourth cumulant is discarded with the correct Lebowitz sign before the outer limit. Thus the original variance, source profiles and sufficiently large **real** scales remain unchanged.

The existing scalar comparison and complete bulk-mask gain theorem also give

\[
B_R\ge c_w\Gamma_R,\qquad
P_R-Q_R\ge c\alpha^3\Gamma_R^2
\quad(R\ge R_0,\ 0<\alpha\le\alpha_0).
\]

Here \(B_R\), \(P_R\), and \(Q_R\) retain the full Gaussian-source experiment of [F5](../work/current-main-physical-gap-audit.md). This composition compares scalar defects; it does not identify the allocation, compact-source, Gaussian-source or plane-source probability laws.

## 2. What is still required

The exact active sufficient estimate is

\[
\liminf_{R\to\infty}\Gamma_R>0.
\]

An explicit four-long-path event in a positive region of \(u\) proves only

\[
\Gamma_R\ge cR^{-12}e^{-CR}.
\]

This verifies finite-scale nonvacuity. Its guaranteed value tends to zero and is weaker than existing polynomial microscopic defect estimates. It neither proves that \(\Gamma_R\) tends to zero nor supplies positive limiting amplitude. A useful further estimate must control collective critical connections in the actual allocation domains with their common reveal history.

No reverse inequality \(\Gamma_R\ge c\delta_R\) is known. A positive limsup or subsequential estimate would provide only that corresponding weaker conclusion. Even the desired positive liminf would still leave the original full-sequence field construction, fixed pure power and conformal obligations to be proved separately.

## 3. Completed source-count comparison investigation

The [fixed-count audit](../work/fixed-count-source-comparison-audit.md) and its [independent review](../work/review-fixed-count-source-comparison-audit.md) sum every support, current multiplicity and exterior partition factor on a finite uniform induced tree with a plane path containing \(m\) vertices. At positive fixed coupling \(t=\tanh\beta\), the count-one source-product ratio is exactly

\[
\frac{K_1(u,v)K_1(p,p)}{K_1(u,p)K_1(v,p)}
=m-2+\frac{2}{1-t^2}.
\]

It is unbounded as \(m\) grows. Thus a graph-uniform product closure after count projection fails even after all supports are summed. The calculation identifies the missing conditional covariance explicitly: an identity involving a product before conditioning does not become the product of the two conditional means.

This finite-tree result is **not** a counterexample to the full critical cubic-lattice entropy question. Its source normalizers have different scaling, and its actual count-one likelihood stays bounded by \((1+t)/(1-t)\). It supplies no count-entropy divergence.

The challenger therefore remains

\[
H_{\mathrm{dense}}=
\sum_{k\ge1}\mu_{\mathrm{dense}}(k)
\log_+\frac{\mu_{\mathrm{dense}}(k)}{q_k}
=o(\log(1/\delta_R))
\]

for each fixed plane enlargement \(L\), with the original unconditioned plane reference \(q_k\), the unnormalized bulk submeasure, and the order outer volume, then \(R\), then \(L\). The [count reduction](../work/contact-count-entropy-reduction.md) and [low-density support budget](../work/low-branching-support-budget.md) remain valid. The entropy premise yields conditional clearing and reflected linear recovery; it also needs a separate appropriate physical/nonlinear or reflected gap to address non-Gaussianity.

## 4. What the twist results measure

The [new defect intake](../work/defect-047b-scope-audit.md) distinguishes the ordinary-fold connector, diluted four-source response, finite-prism free energy, and translated allocation-slice entropy. Each law, input and review scope is identified. Reports of earlier reviews are not represented as freshly inspected full reviewer manuscripts.

The [affinity derivation](../work/finite-twist-affinity-obstruction.md), [independent review](../work/review-finite-twist-affinity-obstruction.md), and separately credited [K1–K2 entropy review](../work/review-defect-twist-relative-entropy.md) establish an actual full-spin distinction. For a fixed finite patch with \(A\) flipped crossing bonds, let \(F\) be its twist free-energy cost and \(F_0\) the cost of deleting those bonds. Then

\[
\mathfrak a(\mu^+,\mu^S)=e^{-F_0+F/2},\qquad
A\log\cosh\beta_c\le F_0\le\beta_c A.
\]

The peer prism bound gives \(F=O(N\log N)\) for an \(N\times N\) square. Consequently the affinity is exponentially small in \(N^2\), total variation tends to one, and

\[
\frac{D(\mu^+\Vert\mu^{S_N})}{N^2}
\longrightarrow2\beta_c g_{\mathrm{nn}}>0.
\]

Here \(\mu^+\) denotes positive couplings in the original **free state**, not plus boundary conditions. Each finite patch is passed to infinite volume first; only then is \(N\) increased. Each fixed-patch pair remains mutually absolutely continuous. No infinite-patch state or singularity claim is made.

Large full-spin entropy and small full-spin affinity do not give the corresponding lower bounds after arbitrary observation. There is no established map to the original current-source count laws. The near-perimeter twist free energy therefore supplies neither the count-entropy rate nor an original positive fourth amplitude.

## 5. Publication and continuation integrity

The preceding [545da60 publication](https://github.com/TheorySwampland/ising-model/commit/545da60a15bcc9aa5bd01447194c144b2afbd353) has parent `047b2744f581ba861fe41424c559588792a20d72` and tree `158eb82aad7658a05c650b12dbc97f9bda733b7f`. All **17 changed own-unit blobs** were fetched back exactly; all **1696 outside-unit blobs** were unchanged against its parent. Its unchanged consistency gate checked 751 own files, 118 claims, 29 sources, 32 records, 133 declared dependency paths, 128 blob pins and 1613 local links, including 13 negative controls and all 46 available members of 10 recovery groups. These are artifact and declared-dependency checks, not analytic proof certification.

The [machine-readable continuation](ordinary-fold-continuation-2026-10-08.json) records that preceding receipt and the exact new proof/review bytes. The introducing Git commit identifies the present ordinary-fold batch; the preceding receipt must not be relabeled as its publication identity. Current-source synchronization may add an explicit navigation-only provenance record when a fixed peer proof acquires later links; frozen mathematical manuscripts and their original inspection hashes remain intact.

The earlier [support/count handoff](support-entropy-continuation-2026-10-08.md) preserves the previous batches, and the [recovery publication](recovery-publication-2026-10-07.md) preserves the user-identified `a610a3868632cfbd954ce8c7e64773efa5ed2dc7` and `041d614caf6f06d3c2d3269fb0fb0ec9a4f5ef76` context. Missing historical material remains quarantined and is not a prerequisite to the active estimate. Complete own checkout and required peer-file verification do not assert that every historical file or every other unit has been audited.

The existing [Forum exchange](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6046490705) and its [exact archived text](forum-support-entropy-2026-10-08.md) remain the low-frequency communication record. Research does not wait for a reply.

Only this unit's directory is writable. All peer changes are preserved, published updates use the observed parent without force, and all original obligations remain **open**.
