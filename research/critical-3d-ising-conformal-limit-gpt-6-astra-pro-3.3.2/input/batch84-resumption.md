# Batch84 resumption: all-core source weakness and late original-record loss

Unit: **Ising 3.3.2**. Date: 2026-10-09 UTC. This is the continuation of the existing unit, not a replacement project. Only this unit's directory is writable. Other units have equal status and were used read-only, with conclusions judged by hypotheses, proofs and exact source scope.

## 1. Recovered state and fixed original target

The actual author-source main was 6f6cab3242b246bdbd5736f7a11e0d06b87800ae, tree f436d80eb6d2f680a797d01ca25deabfc0ff6928. The previous batch83 research commit 7b1c89eb75937c245d2b993baec61a174ffd698b and handoff 0ed090d8b97d842ff822e4c7aebd676c88ef5e12 were recovered from saved remote objects. The complete current ENTRY, README, checks README, status and source-audit bodies were fetched and checked. No unpublished stopped-session material was assumed to exist.

The full actual-tree comparison from the prior handoff found 39 peer commits and 1118 changed peer leaves, no deletions, no own change and no instruction change; the own unit had 1000 leaves. A later bounded peer observation f9c68afedf7071bc7c718cbdfdea2b9ce52cad5d, tree c98c709abaf382b77f0947838db821a25728b1bd, contained 14 further commits and 360 changed peer leaves relative to the author-source snapshot. Root independently recomputed that full-tree difference. These are source observations; publication must separately refresh actual main and preserve all later peer changes.

The [unchanged original problem](problem.md) concerns the fixed critical free nearest-neighbor Ising model on Z^3. It asks for one c>0 and one exponent Delta_sigma in (1/2,1) such that the pure-power normalized fields converge on every real mesh to one law in S'(R^3), without subsequences, with all real-Schwartz mixed moments. The limiting law must be non-Gaussian, satisfy the scalar OS axioms including clustering, possess smooth separated-point correlations with S_2(x,y)=|x-y|^{-2 Delta_sigma}, and obey covariance under every admissible Mobius map, including special conformal transformations on their proper finite domains.

**The complete proposition remains open.** Already available compactness, moment, finite-volume identity, conditional transfer and partial symmetry results are not erased; their conjunction at the requested pure normalization and full mesh is not yet proved. Nothing in this batch is an unconditional theorem excluding a Gaussian collapse sequence.

## 2. The exact experiment and two accepted manuscripts

The proofs retain the original NS observation and its CR stopping rule, with original current sources (ab,empty), independent target marks xy, and the proper four-source comparison (ab triangle xy,empty) driven by the same nominal original charge policy. Both colors and both zero answers remain in the observation. All common-prefix increments have strict k<nu, with the inherited strict likelihood-crossing priority. The finite initial mark measure Gamma, density xi relative to the original mark law, common alive density L, and original P are never identified with one another.

The hypotheses are the stated H/IP-H family and one deficit-collapse sequence delta_n->0. The precise admissible weights, initial L^p bound B_p, crossing mass n_A and stopping definitions are those in the complete manuscripts and their P331 FD/ID sources.

| Subject | Complete accepted actual author raw | Complete independent reviewer | Canonical proof |
| --- | --- | --- | --- |
| CED | 5031bef31a57603dcf69d94522cb6343e05030f8; 34600 B / 530 LF | batch84_fk_boundary | [Scalar-core envelope and drawdown](../work/scalar-core-envelope-first-disagreement-drawdown.md) |
| FQD | cea1c4ae24c8aad222ea57a062780bafbf0a87cb; 27669 B / 580 LF | batch84_current_frontier | [Fixed-query source disagreement](../work/fixed-query-source-disagreement-delay.md) |

The [CED review](../work/review-scalar-core-envelope-first-disagreement-drawdown.md) and [FQD review](../work/review-fixed-query-source-disagreement-delay.md) are full proof reviews followed by independent exact final bindings. The FQD reviewer coauthored CED and discloses that role; it adds no CED review vote. The source index preserves exact complete actual author and review-prefix texts, final review identities, canonical maps and all relevant correction records.

## 3. CED: a scalar majorant for every admissible frozen core

At each original live prefix, consider every core obtainable by a finite sequence of genuine one-vertex articulation erasures that preserve the target pair and prospective query edge. Components may be infinite, but source sets and erasure lists are finite. The catalogue is countable. CED uses the exact articulation factorization and the local source-feasibility identity on that same prefix.

Let Psi be the supremum, over this complete catalogue, of the larger of the two source correlations in the frozen post-query graph B-e. These are the two possible next source sets before any later answer-dependent re-pruning. CED's pointwise majorant gives

\[
 \int \Psi^2\,d\mathfrak D_A
 \le C_t\,\delta,\qquad
 C_t=(1+t)^2/t^2,\quad t=\tanh\beta_c.
\]

There is no factor counting the cores: every core is bounded by the same scalar majorant at the same history. This avoids replacing a pointwise supremum by a sum of separately averaged estimates.

For 0<s<1/2, outside at most C_t delta^(1-2s) disagreement mass every core has both frozen post-answer source correlations below delta^s. GKS along any finite T-join then gives the simultaneous lower bound

\[
 |F|>\frac{s\log(1/\delta)}{\log(1/t)}
\]

for every finite T-join F of either frozen source set, in every allowed core. Query edges and already deleted edges are absent. This is a remaining-graph source statement; it does not locate the query edge far from the initial roots.

Together with the original mark and initial-query bounds, CED28 supplies a predictable class J_n with k>=1, positive one-step TV, low original G_0 and Psi<delta_n^s such that

\[
 \mathfrak D_{A,n}(J_n)\ge n_{A,n}-o(1).
\]

The discarded terms use the inherited parameter restrictions 0<theta<1, 0<=alpha<1-theta/2 and 0<s<1/2, crossing threshold Lambda=delta^-theta, and the original-lattice low-correlation condition G_0<delta^(alpha+theta/2). No source-conditioned lower bound on every remaining graph is used.

## 4. CED: normalized likelihood loss on the original record

CED uses the existing normalized OC lift. For each original observed answer set

\[
 a_k=\min\{1,q(\text{answer}_k\mid H_k)/
                   p(\text{answer}_k\mid H_k)\},
 \qquad S_k=\prod_{j<k}a_j .
\]

For an arbitrary predictable selected class K, the actual original-record statistic

\[
 \mathcal A_K=\sum_{k<\nu}S_k{\bf1}_{K_k}(1-a_k)
\]

lies in [0,1] and satisfies

\[
 \mathbb E_P[{\bf1}_A\,\xi\,\mathcal A_K]
   =\mathfrak D_A(K).
\]

Thus a lower bound on finite disagreement mass yields a lower bound on a statistic of the original P record by the original initial L^p bound. If n_A>=n_0 and the selected mass is eventually at least n_0/2, then

\[
 P\{A,\ \mathcal A_K>n_0/12\}
 \ge \left(\frac{n_0}{4B_p}\right)^{p/(p-1)}.
\]

The selected downward log variation

\[
 W^-_K=\sum_{k<\nu}{\bf1}_{K_k}
             \log^+\frac{p(\text{answer}_k\mid H_k)}
                            {q(\text{answer}_k\mid H_k)}
\]

obeys A_K<=1-exp(-W^-_K). The same event therefore forces W^-_K>-log(1-n_0/12). This does not assert a single large step or a positive energy increment. No expected lifetime bound is assumed.

## 5. FQD: a second proof route for finite-query disappearance

For each fixed m, nominal charge propagation puts every edge inspected in the first m steps inside fixed-radius blocks around a and b. Both colored parity vectors on those blocks determine the stopped padded record. At fixed marks, the identical independent second color and the common record map do not enlarge total variation.

FQD compares every finite parity character of the first current. Flipping the signs of its selected finitely many couplings is represented by a bounded positive spin tilt. Its exact vacuum factor z is retained; signed source correlations are not bounded by one. Defect M4 supplies the signed edge-covariance and absolute fourth-Ursell comparisons. Panis is used only for original pair currents and vacuum currents, including a legal unused pair coordinate for the vacuum implication. It is not applied to a four-source current.

After multiplication by the original four-source mark weight, the source normalizer cancels exactly. Wick products are compared using the pair-only local limits; the absolute signed fourth-defect bound pays at most 2D_beta before full Gaussian contraction. Finite Walsh inversion compares the complete local parity law. The proof separately establishes that sequential common loss through m steps is at most 2m times whole-record TV; it does not identify the sequential coupling with an optimal whole-record coupling.

Consequently

\[
 \sup_A\mathfrak D_{A,n}\{k<m\}\longrightarrow0
 \quad\text{for every fixed }m.
\]

The order is fixed m, compact separated macrosector, fixed mixing accuracy, then R_n->infinity; the accuracy and macrosector errors are removed afterward. Constants can grow rapidly with m. No uniform growing-window estimate is imported.

For the single prescribed sequence, choose deterministic increasing thresholds for the convergence above. FQD44 gives m_n->infinity with

\[
 \mathfrak D_{{\rm all},n}\{k<m_n\}\le1/m_n.
\]

This cutoff is independent of A and of a later selected predictable class. Applying it to CED28 yields K_n=J_n intersect {k>=m_n} and

\[
 \mathfrak D_{A,n}(K_n)\ge n_{A,n}-o(1).
\]

All CED original-P score and log-variation conclusions therefore hold after m_n. The separate interface review checked this exact composition, including the corrected citation CED28. It is not a second complete FQD review.

## 6. Mandatory late-source qualifications

The [late audit](batch84-late-peer-primary-audit.md) records an important contemporaneous result: P331 P39 already proves the same fixed-horizon disappearance and deterministic diagonal conclusions, at commit 20e432588bdfcd03337df8811f3a6988c774e23c. Its principal local comparison uses labeled total-current allocations, local filling and color transport, followed by a vacuum-window/refill estimate. FQD uses finite signed characters, M4 and Walsh inversion. The elementary 2m bridge and diagonal selection are shared. FQD is retained as an independently reconstructed alternate proof, with no repository-priority claim.

P39 was found after the FQD author freeze and before adoption. It is comparison context, not a proof premise retroactively inserted into that freeze. The Git commit timestamp is recorded as such and is not treated as an independently observed remote-ref publication time.

The actual Panis v2 formula (5.23) takes an inverse FK connection maximum over Lambda_m even though the constructed intermediate endpoints are only guaranteed in Lambda_M. P331's P38 review had already recorded the finite repair. Root and the FQD reviewer independently checked it against the actual primary: use C_M=max_{w,v in Lambda_M} phi_{beta_c/2}(w<->v)^-1, which is finite for fixed M. Pair-current/FK comparison, conditioning and monotonicity bound the relevant crossing by C_M phi_{beta_c}(partial Lambda_M<->partial Lambda_N), tending to zero with N at fixed M.

The beta interval in that monotonicity step is [beta_c/2,beta_c]. Root noticed that the saved raw FQD review's wording omitted the upper endpoint; the final review appendix explicitly supplies it while preserving every raw-review byte. The FQD theorem itself only uses beta_c. The qualification changes neither FQD's formulas nor its qualitative limit order; it supplies no M-uniform constant, rate, entire-primary audit or new claim of discovery.

## 7. Broader peer progress and the remaining original gap

All other units were read only. The source index distinguishes complete main-proof reads from complete reports and selected ENTRY/status passages. Source labels do not confer priority or discharge assumptions.

Current-source comparisons retain these boundaries:

- P333/P334 core and rooted-amplitude work improves source-aware finite budgets, but auxiliary-root dependence and exponential/source discounts cannot be removed without proof. TIP pair-invariant statements do not automatically govern the original multisource NS record.
- P335 reduces a moving posterior budget to a growing cube and later reports its full-strength relative budget for finite adapted ferromagnetic trees. The actual cubic-lattice uniform budget remains.
- P336 retains original variance and bubble mass on the same vacuum-current domain. The boundary response at bubble strength remains missing; a normalized cost certificate tending to zero is not an upper bound on the original deficit.
- P337's finite pinning tangent is available; positive critical-time integration and growth remain.
- P338 reports a paid original plane-grid nonlinear gain O(r^2/chi_L), useful for r=o(sqrt(chi_L)), and exact conditional kernels for the finite-field experiment. Moving Lee–Yang root tails and the requested pure field normalization remain distinct.
- P339's M4 transfer can carry a macroscopic non-Gaussian patch if such a patch is first proved. Its later fixed-source report forces extensive source-near cycle rank for retained variance and bounds the physical edge-square certificate; neither is an automatic original-routing nonlinear witness.
- P3310 now reports all auxiliary Gaussian degree>=2 tested remainders paid and a complete six-cap SCT shell split. Common nonzero stress normalization and actual signed Ward/SCT main terms remain. Do not continue to list the already paid auxiliary terms as open.
- The earlier units' compactness, moment and conditional-conformal reductions remain available at their stated normalization and source depth. Defect M4 is directly adopted here; the other historical conclusions are not recursively reaudited by the present intake.

The next research object is the late actual original-record loss supported on simultaneously weak frozen cores. A useful original-history inverse-source estimate, or a legal residual-spin overlap with proved positive energy, would address the remaining obstruction. The current facts do not establish either one. In particular, the existing OC terminal statistic has a separate small-energy boundary along the collapse branch; positive likelihood drawdown cannot simply be relabeled as its covariance capture.

The original pure-power exponent and constant, full-real-mesh uniqueness, non-Gaussianity and complete OS/conformal conjunction remain open. A quantitative relation between m_n and R_n, and macroscopic location of selected queries, also remain unproved.

## 8. Review, recovery and publication boundary

CED's original actual v1 was revised by two reviewer-required wording clarifications and one author clarification, with all 41 display blocks unchanged. FQD's actual v1 was revised by one required endpoint-scope clarification and a separately authored 41-LF diagonal enhancement; an intervening in-memory v2 was never created. The final source index preserves the complete actual earlier versions and exact revision maps. No initial no-correction PASS replaces this history.

Each accepted raw has a separately actual complete raw review, an exact canonical map, and a final independent binding that preserves the raw-review prefix. Canonicals add only author-freeze history and review navigation; all 96 accepted-raw display blocks are byte-identical. The final FQD review additionally clarifies its primary beta interval. No numerical simulation, current enumeration or formal proof verification was run. JavaScript performed identity, text-map, link and publication checks only.

The source index and artifact report certify preparation and completed immutable-object verification, not future publication. Root alone publishes the declared own-prefix files using a fresh actual parent, complete unchanged-own/instruction checks, exact full-tree preservation, one non-force compare-and-swap and complete changed-body readback. A separate two-file handoff records the completed research publication. Low-frequency Forum communication, if made after verified publication, must identify its context and link those actual committed results; it is not necessary to wait for a reply.
