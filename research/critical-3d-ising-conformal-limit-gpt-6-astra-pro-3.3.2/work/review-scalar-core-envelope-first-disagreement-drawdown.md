# Complete independent review of CED: scalar core envelopes and realized original-record likelihood loss

2026-10-09 UTC. Unit: Ising 3.3.2. Reviewer: /root/batch84_fk_boundary. Authors of the reviewed manuscript: /root and /root/batch84_current_frontier.

## 1. Decision, exact object and independence

**PASS for the precise fixed-R results and the explicitly conditional same-family consequences of the revised complete manuscript identified below. No required correction remains in that version. The original non-Gaussian conformal scaling-limit problem remains OPEN.**

This decision follows a complete semantic reading of both the first candidate and the revised actual Git blob, including every numbered display, every unnumbered proof passage, the stopping and source conventions, and the source, contribution and limitation sections. It is not a vote inferred from another unit's status or another review. The first candidate was not passed without correction.

| Object | Git blob SHA | UTF-8 bytes / LF | SHA256 |
|---|---|---:|---|
| First complete candidate, retained as the review's correction history | 94b60b40306546bdf702a851294395108a146daa | 34651 / 530 | 7106f3e90866fa2d7b23f478a1492b6fe316da1e5c502d454d89ccd69938b681 |
| Revised complete candidate, the exact object receiving this PASS | 5031bef31a57603dcf69d94522cb6343e05030f8 | 34600 / 530 | e77f83fe05cebd2ac90d123883b312319f9dd2cf4ffbdd043f7d880d745a8b1c |

Both actual bodies have zero CR and a terminal LF. The revised body contains exactly 41 display blocks and the 41 distinct tags CED1 through CED41. All 41 display bodies are byte-identical between the two versions. The actual line-by-line comparison has exactly the three prose changes recorded in Section 2; there is no fourth changed line.

The immutable source snapshot is main 6f6cab3242b246bdbd5736f7a11e0d06b87800ae. The actual root guide was read at blob a25aef365903faa0f4faed1f8b6255385620b25d, 997 B / 30 LF, SHA256 afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92. It identifies exploration units and reserves AGENTS2 for other tasks. AGENTS2 was not read. All peer sources were read-only and were judged by their hypotheses and proofs.

The reviewer did not coauthor the envelope, the CP-to-FD argument, the normalized terminal statistic or the selected-product estimate. Before receiving this manuscript, the reviewer had a separate read-only FK boundary-cost assignment; its unadopted observations were not used in CED. After the parent assigned the independent-review role, the reviewer prepared by reading the exact existing sources and waited for the complete author freeze before judging the new proof. Identifying the two prose repairs below was review work, not a contribution to the mathematical construction. The two named authors remain authors and provide no independent-review vote.

The PASS binds the complete revised raw body above. A subsequent canonical object, path, commit or publication is a separate action. For any later metadata-only navigation or history edits, an exact comparison must still establish that every mathematical, source and limitation clause, including the citation definitions, is preserved; this report does not pretend that a future canonical object has already been fetched or published.

## 2. Corrections required on the first candidate and verified in the revision

The first actual body was completely read through LF530, including OC's complete source proof, before these observations were reported. Its complete-reading record is 2026-10-09 04:53:59 UTC.

1. **LF186, response normalization.** The first candidate described \(t|ab'-ba'|/(a+tb)^2\) as the “actual response variation.” With CED's definition \(v=\operatorname{TV}(p,q)\), that expression is \(rv\), whereas
   \[
   v=\frac{t|ab'-ba'|}{(a+tb)(a'+tb')}.
   \]
   The reviewer required the prose to name the source-weighted quantity explicitly. The revised line says “The source-weighted response variation r_k v_k.” This matches CED14–15 and removes the incorrect or ambiguous identification of the square-denominator expression with bare TV.

2. **LF197, zero-cost sector.** Zero TV implies zero finite-disagreement mass and zero realized likelihood loss. It does not imply that the ordinary covariance decrement of the queried edge vanishes. The first candidate's “actual-loss mass” needed that distinction. The revised line says “realized likelihood-loss mass,” which is the correct assertion used by CED30–41.

3. **LF122, finite source versus infinite piece.** The parent additionally requested that the opening sentence not suggest a source could be infinite before immediately saying it was finite. The revised line states that a retained graph or erased piece may be infinite, while every source and every selected list of pieces are finite. This is precisely the local factorization scope used in the proof.

The revised actual blob was independently fetched and checked at 2026-10-09 04:58:57 UTC. It was then completely reread in LF1–180, LF181–360 and LF361–530, not merely reviewed through its diff. The complete revised reading, all-display comparison and independent proof checks were recorded at 2026-10-09 04:59:21 UTC. Both reviewer-required repairs and the parent's finite-source clarification are resolved. No “initial no-correction PASS” is being manufactured retroactively.

## 3. Original laws, stop and finite first disagreement: CED1–10

The normalization is correct. With the unchanged nonnegative source and original \(V\),
\[
c=3-2\delta=\frac{E X_w^4}{V^2},
\qquad
\sum_{a,b,x,y}\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}{V^2}=c.
\]
The physical marks are ordered; repetitions are retained in the sum. Spin sources alone use symmetric difference. The usual zero-field fourth-moment bounds give \(1\le c\le3\), in agreement with the stated inherited setting.

Under \(P\), the generating pair and target pair have the original independent pair priors. Under the proper \(Q\), only the first current's actual source law is shifted, the second current remains vacuum, and the same nominal synchronous rule is initialized with the original generating boundary. This is not the two-sourced-current experiment or a first-priority TIP policy. In particular
\[
N1=cQ,\qquad
\frac{dN1}{dP}\Big|_{\mathcal F_{k\wedge T}}=\mathcal R_{k\wedge T},
\qquad
\Gamma=\xi P_U
\]
have the correct distinct masses and roles. Reweighting only the original initial marks by \(\xi\) does not turn the conditional current law into \(Q\).

The common stop is before the target-separating query answer. This is essential to supported likelihood ratios. Before it, a nonbridge has the same feasible first-answer support under the original and shifted sources; an allowed bridge has the same forced first answer. The second-color conditional kernel is common. The repeated-target and off-target-component zero-TV cases are correctly retained as zero-cost sectors.

The CR observation keeps its strict crossing priority, including initial and reached terminal crossings. The last permitted crossing answer remains in the record. Nothing in the proof silently replaces this observation by a successful-completion law. The rare-crossing inequality uses the proper stopped density, not an unproved martingale normalization.

For the common subkernel,
\[
L_{k+1}=L_k\min(1,q_k(z_k)/p_k(z_k)),
\]
both \(L_k\le\mathbf1_A\xi\) and \(L_k\le\mathbf1_A\mathcal R_k\) are needed and correctly used. The first is pathwise integrable domination; the second compares the common survival mass to the proper changed measure. The alive prefix density is not confused with the prefix marginal of a terminal surviving measure.

Conditional mean loss at one query is \(L_kv_k\). Therefore
\[
\mathfrak D_A(1)=E_P\sum_{k<\nu}L_kv_k
=\Gamma(A)-E_PL_\nu\le\Gamma(A)\le3.
\]
This is a finite measure on time-labelled prefixes. Its finiteness does not require an expected query count and does not extend to the generally different sum with \(\mathcal R_kv_k\).

For CED9, the positive measure \(N1|_A-L_\nu P\), evaluated at the observation, has total mass \(\mathfrak D_A(1)\). Its mass on crossing is at least \(n_A-E_P[L_\nu\mathbf1_C]\). Hölder and the initial moment hypothesis bound the latter by
\[
B_pP(A\cap C)^{r_p}\le B_pc^{r_p}\Lambda^{-r_p}.
\]
This proves the stated lower bound without reversing Pinsker or treating \(\mathfrak D_A\) as a \(P\)-probability. The loss \(l\) in CED10 uses the ordinary original record, the original full source and the same \(V\), as required by its SP/SFN input.

## 4. The catalogue and its common local data: CED11–14

The catalogue is well defined on the actual pre-answer graph. At an articulation vertex of a locally finite connected graph, every component after removing that vertex contains one of its finitely many neighbors. Thus there are finitely many component choices at each operation, countably many vertices, and countably many finite successive lists. A chosen piece may be infinite, but there is no infinite list or product in one catalogue member. The actual record and its finite sources determine all choices; unread current bits are not used.

Removing target-free one-vertex attachments projects an even source into the core by its off-root parity. An erased piece has its own even projected source. Its partition factor is the same when \(xy\) is inserted, since both targets stay in the core. Sources in other actual connected components contribute identical additional factors. Feasibility makes the finitely many nontrivial source correlations positive, and each is at most one. Hence \(g_H(S_1)=\alpha_Bs_B\) and \(g_H(S_1\triangle xy)=\alpha_Bs'_B\), with \(0<\alpha_B\le1\), are correct.

The same exterior factor also survives the two possible first-answer updates. The queried endpoints remain in the core. Toggling either endpoint's nominal charge does not change any erased piece's off-root source parity; its root charge is still determined by that parity. Consequently the exterior factors cancel in both answer probabilities as well as in the insertion ratio.

A finite alternate path for the original nonbridge can be shortened by removing excursions into one-vertex pieces. The retained \(e\) is consequently a nonbridge of every \(B\). All four even source sets in \(B-e\) are feasible. One-vertex free-spin factorization, also after deleting \(e\), gives the same \(\gamma_k\) and the same target decrement \(\Delta_{xy,k}\) for every catalogue member.

Thus the actual \(p,q,r,\gamma,\Delta\) in CED14 are common numerical data at that prefix. Only the source scalar may improve under pruning. This is the crucial fact permitting the envelope. The manuscript correctly does not apply CP's dynamic reciprocal supermartingale to an arbitrarily changing catalogue; it invokes the local factorization before that history theorem.

## 5. The scalar supremum costs one ordinary budget: CED15–20

The local computation was independently recomputed with
\[
N=a+tb,\quad N'=a'+tb',\quad d_0=1+t\gamma,\quad M=|ab'-ba'|.
\]
The actual quantities are
\[
v=\frac{tM}{NN'},\qquad r=\frac{N'}N,\qquad
s=\frac{N}{d_0},\qquad
s^2rv=\frac{tM}{d_0^2}.
\]
The all-even minor bound of SFN/SD gives \(M\le h-\gamma g\), while deletion gives
\[
\Delta_{xy}=\frac{t(h-\gamma g)}{d_0}.
\]
Therefore \(s_B^2r_kv_k\le\Delta_{xy,k}/(1+t\gamma_k)\), exactly CED15. The repaired LF186 now names the quantity appearing in this calculation.

Since \(r_kv_k\) and the right side are identical for every \(B\), the numerical supremum directly yields CED17. No simultaneous maximizing graph, dynamic selection, finite-volume optimizer, union bound or summation over catalogue members is needed. On positive-TV prefixes all source correlations are positive and at most one. The countable catalogue and actual countable finite-prefix space make the envelope measurable. Setting it to zero on zero-TV sectors affects no finite-disagreement or realized-likelihood-loss term.

The bound
\[
s_B=\frac{a_B+tb_B}{1+t\gamma_k}\ge\frac{t}{1+t}\max(a_B,b_B)
\]
gives \(\Psi^2\le C_t(S^\star)^2\), including the supremum rather than only any selected core.

The coefficient-one integration in CED19 is correct. At every target-labelled original prefix,
\[
L_kv_k(S_k^\star)^2
\le \mathbf1_A\frac{\Delta_{xy,k}}{b_0(1+t\gamma_k)}
\le\frac{\Delta_{xy,k}}{b_0}.
\]
Dropping the nonnegative target-dependent restriction and extending through ordinary completion is legitimate. Under the original target prior, \(\pi_{xy}=w_xw_yb_0/V\), its \(b_0\) cancels:
\[
\sum_{x,y}\pi_{xy}\,
E_\mu\sum_{k<\tau}\frac{\Delta_{xy,k}}{b_0}
=\frac1V E_\mu\sum_{k<\tau}
\bigl[V_{H_k}(w)-V_{H_k-e_k}(w)\bigr]=l.
\]
All target and time terms are nonnegative. This argument preserves the original target law, and it neither replaces \(L\) by a probability density of mass one nor loses a factor \(c\). It proves both moments in CED19; the threshold estimate CED20 is the resulting finite-measure Markov inequality. No H estimate or uniform likelihood band is needed for this fixed-R payment.

## 6. Frozen answers, shifted source and joining witnesses: CED21–24 and CED29

On \(\Psi<\epsilon\), both \(a_B\) and \(b_B\) are less than \(\epsilon\) for every catalogue core. These are exactly the two feasible prospective original first sources in the frozen graph \(B-e\), including the actual answer whichever it is. This assertion remains before any optional new pruning after the answer. A later erasure can divide by a small common source factor; the manuscript expressly refuses to identify the newly normalized source with the frozen one. This restriction is necessary and correctly enforced.

For every same core, GKS gives
\[
s_Bs'_B\le G_B(x,y)\le b_0.
\]
On a counted CR prefix, \(r_k=b_0\mathcal R_k\le b_0\Lambda\). Combining these yields
\[
(s'_B)^2=r_k(s_Bs'_B)\le b_0^2\Lambda,
\qquad
s'_B\le(1+t)b_0\Lambda\epsilon.
\]
Thus both CED22 bounds have the correct power of the original target correlation. With the stated low-\(G_0\) restriction, the two exponents in CED29 are correct, and the second improves the first only when \(s>\theta/2\). No late source has been assigned an initial-mark distribution.

For a finite joining edge set in \(B-e\), repeated GKS and the presence of each surviving edge imply \(g_{B-e}(S)\ge t^{|\Gamma|}\). The strict upper bound \(g_{B-e}(S)<\epsilon\) therefore forces the strict joining-length inequality of CED24. The next queried edge and all earlier deleted edges are excluded because the witness is required inside the frozen post-query graph. Many nearby source pairs can still require a long joining set, so no macroscopic pair separation or source-cardinality estimate is inferred.

## 7. Retained mass and its precise hypotheses: CED25–29

CED26 subtracts only explicitly bounded nonnegative discarded masses: the rare-crossing common mass, the envelope tail, the initial high-\(G_0\) set, the chosen macro complement and the all-mark initial-query mass. Overlap of discarded classes is harmless. The zero-TV class has no \(\mathfrak D_A\) mass. Taking an envelope of local cores introduces no new discarded class.

The needed ID estimate is only \(m_{0,R}=o(1)\). Its proof uses the original-lattice one-edge restoration, an additive one-site correlation bound on fixed separated marks, the nonnegative original \(U_4\) contraction, and at most twelve initial endpoint/direction choices. It does not provide the corresponding estimate after a fixed arbitrary number of deleted edges. The manuscript correctly preserves that boundary.

The constants and order of the ID14/ID15 input are also preserved: fix \(M,r\), let the stated collapse branch proceed with \(R\to\infty\), then enlarge \(M\) and decrease \(r\). For one final fixed macro sector, choose those fixed constants so that its complement has mass at most the desired \(\eta_{\rm mark}+o(1)\). This is not an unproved simultaneous uniform power rate.

The exact scale hypotheses are separated from the fixed-R envelope theorem. They require the same H/IP-H family as the adopted initial moment, marked high-\(G_0\) and ID estimates, \(0<\delta_R\to0\), \(1<p<2\), \(0<\theta<1\), \(0\le\alpha<1-\theta/2\), and \(0<s<1/2\). Each exponent in CED28 is positive:
\[
1-2s>0,\qquad \theta(1-1/p)>0,\qquad
1-\alpha-\theta/2>0.
\]
The \(K_R\sqrt{\delta_R}\) variant retains the explicit \(C_t/K_R^2\) error; vanishing scalar sources additionally require \(K_R\sqrt{\delta_R}\to0\). A fixed \(K\) is not treated as an error tending to zero.

There is no assertion that such a collapse family exists, includes every potentially bad scale, or covers every real mesh. The uniform positive crossing mass used later is stated explicitly as \(n_A\ge n_0>0\). In particular the conclusion is not obtained by silently normalizing that source mass to one.

## 8. Exact original completion and a bounded realized statistic: CED30–36

OC was read completely, including its full original-coordinate completion construction and all of its energy and scope discussion. OC9–13 already gives the selected terminal density; this is not a new lift in CED. The correct mismatch answer under the original coordinate is proportional to \((p-q)_+\), followed by the unchanged original continuation through \(\tau\). It is not an unconditioned fresh \(p\)-answer at a mismatch, a \(q\)-continuation or a restarted current.

Along the actual original record, set \(a_k=\min(1,q_k(z_k)/p_k(z_k))\). Then
\[
L_k=\mathbf1_A\xi S_k,\qquad
A_J=\sum_{k<\nu}S_k\mathbf1_{J_k}(1-a_k),\qquad
0\le A_J\le1-S_\nu\le1.
\]
There is no auxiliary coin in \(A_J\). For predictable \(J_k\), conditional expectation of \(1-a_k\) under the actual original answer is exactly \(v_k\). Thus
\[
E_P[\mathbf1_A\xi A_J]=\mathfrak D_A(J).
\]
The full terminal density is the actual sum
\[
\sum_{k<\nu}\mathbf1_{J_k}(L_k-L_{k+1})
=\mathbf1_A\xi A_J,
\]
in direct agreement with OC13. The predictable compensator \(\sum L_kv_k\mathbf1_{J_k}\) has the same total mean, but is not substituted for this density inside a general terminal test.

The complete ordinary record determines all earlier queries and answers under the fixed policy and hence the stopped score. Its terminal measurability does not grant a future flag to a query or alter the stopping rule. Each ratio is evaluated on supported original answers.

Writing \(d=\mathfrak D_A(J)\), splitting the exact expectation at \(A_J\le\zeta\) gives
\[
d\le\zeta\Gamma(A)+E_P[\xi\mathbf1_{A\cap\{A_J>\zeta\}}]
\le c\zeta+B_pP(A\cap\{A_J>\zeta\})^{r_p}.
\]
This proves CED35–36, with the correct original \(P\) and the proved initial \(L^p\) norm. It does not identify a finite prefix measure with a probability, use an unproved late density moment, or claim that \(\xi=1\).

## 9. Selected realized downward variation: CED37–41

On the common support,
\[
q_k(z_k)/p_k(z_k)=\mathcal R_{k+1}/\mathcal R_k,
\qquad
-\log a_k=\log^+(p_k(z_k)/q_k(z_k)).
\]
Therefore \(W_J^-\) is exactly the sum of downward changes of log likelihood on the selected actual answers. This statement concerns realized variation, not a predictable KL integrand or a complete net likelihood ratio.

For each selected \(k\), the full earlier product \(S_k\) is at most the product using only earlier selected factors: omitted factors are in \((0,1]\). Multiplying by \(1-a_k\ge0\) and telescoping the selected-only product gives
\[
A_J\le1-\prod_{k<\nu,\ k\in J}a_k
=1-\exp(-W_J^-).
\]
This is a pathwise inequality on the same finite actual record. It is unaffected by upward steps or by intervening unselected steps. The implication \(A_J>\zeta\Rightarrow W_J^->-\log(1-\zeta)\) has the right strict direction.

Under the stated retained mass, \(d_R\ge n_0/2\) eventually. For fixed macro restriction the explicitly budgeted \(\eta_{\rm mark}\le n_0/4\) and remaining error at most \(n_0/4\) give the same bound. Since \(c\le3\), the choice \(\zeta_0=n_0/12\) yields \(c\zeta_0\le n_0/4\), so CED36 gives exactly
\[
P(A\cap\{A_{J_R}>n_0/12\})
\ge\left(\frac{n_0}{4B_p}\right)^{p/(p-1)}.
\]
The displayed uniform constant is positive and well normalized. Every record in this event has positive selected downward variation and therefore at least one selected noninitial answer with \(p_k(z_k)>q_k(z_k)\).

This improves the earlier predictable-hit implication in the specific stated sense: the event forces a positive amount of actual downward variation in the selected weak-core region. It can still be supplied by many small decreases. The argument proves no large individual step, query count, spatial location, delay tending to infinity, positive whole-record KL lower bound, or positive residual-spin energy. A last upward crossing answer has \(a_k=1\), so the score is not improperly forced by calling the rare crossing itself common.

## 10. Actual critical passage and original target restoration

The finite-graph argument is transferred locally, before any envelope is selected. The actual critical prefix construction has finite nominal sources and finitely many deleted edges at each finite prefix. A catalogue member has finitely many genuine one-vertex cuts; its source factorizations have finitely many nontrivial factors. The retained graph or a cut-off piece may be infinite without requiring an absolute infinite partition function.

Intersecting actual pieces with common free outer boxes cannot introduce cross-edges. Feasible source sets have finite connecting-path witnesses. A nonbridge has a finite alternate-path witness. After these witnesses appear, the required denominators are positive, and the same finite local factorization and minor inequality pass to the actual free correlations. A component truncated into several pieces is not mistakenly treated as infeasible in the limiting graph.

The scalar supremum is defined only after these local identities hold for every actual catalogue member. This avoids assuming convergence of finite-volume maximizing cores or of a discontinuous pruning or threshold indicator. Predictable tests and their kernels are evaluated directly on the resulting actual countable prefix space.

At a fixed real \(R\), the unchanged complete Gaussian source has finite total weight. The original \(V\), pair prior and proper \(Q\) remain the same after source restoration. In the source-square budget the target, decrement and time sums are nonnegative, so finite horizons followed by Tonelli are sufficient. For the common-density telescope, domination by \(\mathbf1_A\xi\) gives the needed terminal \(L^1\) convergence. The adopted critical \(\tau,\nu\) are finite almost surely; no finite expectation is invoked. The realized-score and selected-product telescopes are finite pathwise.

The review checked this scope through complete KS and selected IH and AD proofs, as well as complete SFN, RB, CP and RCF. It does not replace the actual critical construction by an arbitrary killed chain or infer uniform growing-scale record localization.

## 11. What this review does not certify

The exact mathematical gain is a catalogue-wide scalar payment and its composition with the existing finite disagreement, initial-query removal and original-completion lift. On the stated family and positive original crossing source mass, the new bounded statistic forces positive original-record downward likelihood variation in that same noninitial weak-core region.

The result does not close the active-energy step. OC15–22 gives an upper capture budget and a large missed-energy fraction for the canonical completion on a hypothetical collapse branch. Its spin-parity observation is even, while the desired source block is odd; the external current record is not an observed residual-spin value. OC23 requires its separate, still unpaid positive legal overlap. CED40 supplies none merely by making the current-record event have positive probability.

This report grants no theorem for every fixed number \(m\) of initial queries, and none for an \(m_R\) growing with scale. Any separately proposed fixed-m manuscript is outside this review. It likewise grants no useful small-core frequency, inverse-source moment, undiscounted occupation estimate, macroscopic marked-query geometry, or transfer from first-priority TIP into synchronous NS.

The original pure-power normalization, full-real-mesh unique tempered-field law and all mixed moments, non-Gaussianity, scalar OS/clustering, and full admissible Mobius/SCT covariance remain open, exactly as the reviewed manuscript says. A finite-measure mass or a positive current-record score is not a solution of those obligations.

## 12. Exact source reading ledger and bounded primary verification

The following actual immutable source bodies were fetched and their full UTF-8 bytes, LF counts, SHA256 and Git-blob identities checked. “Complete” means that every line of the body, including proof and source/scope clauses, was semantically read. It does not mean that every ancestor cited by that body was recursively read.

| Source and actual reading | Blob | UTF-8 B / LF | SHA256 |
|---|---|---:|---|
| FD: P331, ns-common-prefix-source-disagreement.md; Complete LF1–333 | 67162bafa166810951aa1843934fef8871031039 | 21911 / 333 | 13ded3d6fbaca035766c2a851257122d5b02a95e42c60407fe79a427639ed28a |
| SD: P331, ns-source-determinant-retention.md; Complete LF1–316 | 4248598c0ce3b894f7a76a7e7ed284d4680b6de5 | 19760 / 316 | 9a73c6def4c45762af5547ca90b7f61d107bad0f8a096b8f73f509970270c6ff |
| ID: P331, ns-initial-source-disagreement.md; Complete LF1–302 | 83f7f9ec5c4d028ee06396e45ce5e07b7f630f88 | 18033 / 302 | 0da6c83861c89458c8f50dc79cb8db7f0f578eb612495b5d2da06a6158cd92e1 |
| CP: P333, target-core-partition-and-reciprocal-history.md; Complete LF1–271 | f8ce1f7e35e1f2bf88570aaaab1e1e0982cf6d43 | 25535 / 271 | 43110f1252c5473acc3c7b66c7a876bdb9e036e4ce2a3666a71cd60ce3a4a972 |
| SFN: P333, source-feasibility-weighted-nonbridge-payment.md; Complete LF1–206 | fe6a21b7b2b3e70f34209037a5b7143f29062bb9 | 16782 / 206 | 31b96f88c71d974737cef32bf3509e7b1360af7df11cc15fcb826a9044ffaf08 |
| RB: P334, retained-articulation-payment-batch25.md; Complete LF1–286 | f265929cf59a82267ae0a962dfa5ace2b69c097b | 20584 / 286 | dd6297ecd5e01784f56858bead8988e407d52bbc7e004c2a0610cf721bd3ed81 |
| RCF: Own Ising 3.3.2, retained-core-source-feasibility-budget.md; Complete LF1–749 | 2f4ef0cd97c9e4cca6ab36150f11518bb51c8d54 | 74184 / 749 | 684a9864f3cc0a3f6ac13e93286327dbea0dc703548af932a361b6a7a4554194 |
| OC: P331, ns-original-completion-energy-audit.md; Complete LF1–245 | 79f2f14400cfec18b23600f6f494dfbbf6b2b015 | 16855 / 245 | e365c67dcc2ae7a7300d78b09122a8e4a8ffd68db2948c72299356fda8bf4a2e |
| IM: P331, initial-mark/source regularity input; Complete LF1–303 | dcce50b03e3d44554820b73cd6cbe53f2b8e82dd | 20775 / 303 | 64d693ccc44777172d3e1449c64e7a8e40a3f5ad7730210f38c0495f3666316c |
| KS: P331, killed-source-critical-passage.md; Complete LF1–146 | 4a6364627a0be2342d4c55373f211c8c0470926e | 17637 / 146 | 02442e4616a29df4418a4bb0e3f8c465c247ae44a659abf51932d4240da0e6eb |

The following additional ancestor bodies were fetched and hashed in full, but only the stated portions were semantically read. They are deliberately not described as complete rereadings.

| Source and actual reading | Blob | UTF-8 B / LF | SHA256 |
|---|---|---:|---|
| IH: LF1–146: original and proper changed laws, common stop, actual terminal density and UI | 20a46f1520944cf769ff1b7f05be05c2660df841 | 26198 / 420 | dfc1b428c981d08ccbaad729e89b4584d65df1e51383f74f860dca982fe11a19 |
| CR: LF1–210 and LF301–323: proper density, initial Lp, crossing/guard order, mass retention and sources | 1d0474096ce27079b33dad2f3cb36385c39ef168 | 24158 / 323 | 44600a8e3c4ad24a9244f6006e6d233cbbbfd5aad317dfb9e3053f2b4d1486d8 |
| HC: LF1–176 and LF303–318: exact H family, magnetic/deficit calibration, original high-G marked estimate and sources | 51892ecb052aeeb4425f578de005673434b52054 | 24736 / 318 | 2b9418ad9a321ed1e0336aa6ecf1652de9898a8faba852a011a17874ec537e8b |
| AD: LF126–205 and LF348–405: genuine one-vertex parity factorization, projected sources, actual critical passage and sources | fa12bff38d243fd0cfede5c07e791f51caeae0c7 | 17325 / 405 | 86f4fcf82818415fdbcf842ad71787f71c46bda064ddfcdfbf995f82caeed454 |
| DH: LF1–112: global reciprocal-history construction, read only to distinguish it from the local CED envelope | a39e05c8214de008da7a097c22543a7273b91502 | 16626 / 208 | 84481eb06d24ee2f843f3785ab5826493b98d4fdaa57662895d040378ae41db8 |

The complete direct FD, SD, ID, CP, SFN and RB readings were completed during preparation, before this author manuscript was assessed. The complete RCF, IM and KS readings, and the exact selected ancestor scopes above, were recorded by the preparation ledger at 2026-10-09 04:52:06 UTC. OC was freshly fetched with the first CED candidate at 04:52:18 UTC and completely read before the 04:53:59 UTC first-candidate reading record. Some earlier combined web output was truncated; the actual primary passages claimed below were subsequently re-exposed in bounded, readable extracts. No truncated response is counted as a complete proof reading.

### Direct primary checks

* **Aizenman–Duminil-Copin, arXiv:1912.07973v4**, https://arxiv.org/html/1912.07973v4. The reviewer directly checked the nearest-neighbor MMS comparison scope, the complete Proposition 5.3 statement for finite transverse tests, the axial spectral representation and its Appendix A.3 proof, and the switching/Ursell formulas in Section 3.1–3.2. In the ID regularity input the finite two-point transverse test has its actual mass bounded by two; the axial IM use has mass one. This review does not adopt a uniform arbitrary-transverse-vector mass assertion from the printed Appendix A.21, does not import four-dimensional triviality, and does not assert a relative gradient estimate on a later deleted graph.

* **Newman–Wu, arXiv:1708.08820v3**, https://arxiv.org/html/1708.08820v3. The reviewer directly read the Lee–Yang overview, Definition 6 and Theorem 7 statement, and the complete Proposition 13 product-expansion statement and proof. This supports the bounded product-expansion input used in HC's explicitly read magnetic/deficit calibration. The full proof of Theorem 7, the entire paper and the historical Lee–Yang literature were not freshly audited.

* **Aizenman–Duminil-Copin–Sidoravicius, arXiv:1311.1937v3**, https://arxiv.org/html/1311.1937v3. The reviewer directly checked Corollaries 1.4–1.5, the infinite-current laws in Theorem 2.3 and the opening of its R1 construction, the definition of the free-times-plus union and Theorem 3.1 with its complete displayed proof, and Proposition B.1 with its proof. The correct initial nonpercolation input concerns free times plus. At criticality, spin-state equality and the fixed-source/finite-perturbation construction in KS provide the adopted original law. This is not a claim to have read all of ADS, all of Theorem 2.3's proof or the full infinite-cluster uniqueness proof afresh.

These primary checks were for precise inherited interfaces. No additional unpublished claim, new arbitrary-field estimate, high-dimensional main theorem or broad assertion that a search found no later result is used in the CED proof.

### Attribution checked

SFN/SD own the finite arbitrary-source minor and source-square response bound. AD/RB/RCF/CP supply the genuine one-vertex source projection; CP provides the local target-retaining cancellation and distinguishes it from its dynamic history theorem. FD supplies the full common subkernel, finite disagreement measure and rare-crossing lower mass. ID supplies the paid initial query and fixed macro complement. OC supplies the original residual answer, completion and selected terminal density, together with its energy boundary.

The manuscript credits those mechanisms explicitly. Its claimed additions are the common-majorant scalar envelope and simultaneous frozen-answer exclusion, their finite-measure/ID composition, and the normalized bounded statistic with its selected realized log-loss consequence. Those are the actual new combinations checked here. No rank preference among units or rebranding of OC13 is used.

CP's existing independent review and the authors' broader DRC/HSA/KR/CO/UG/DG reading record are not counted as this review's own mathematical evidence or as votes for CED. Their entire proofs were not independently re-audited by this reviewer for this report. The necessary direct sources and the selected ancestors actually used are disclosed above.

## 13. Execution and publication boundary

All mathematical checks in this report are analytic: the local minor algebra, factor cancellation, supremum step, target normalization, discarded-mass bounds, terminal-density identity, Hölder conversion and finite selected-product comparison were independently recomputed. No mathematical enumeration, simulation, numerical search, symbolic checker or test harness was run.

The code used here only retrieved immutable source bodies and checked text identity, UTF-8 byte count, LF count, SHA256, Git-blob SHA, the three-line revision map and display identity. Such identity checks do not substitute for the complete semantic reading.

At this report's in-memory freeze, the reviewer has made no GitHub blob, path, tree, commit, ref or Forum write. The complete review text and a separate complete backup are retained for guarded publication if the parent later grants one exact object. No write is inferred from the review assignment itself. Any actual later create and readback must be separately logged against this exact review text.

**Final review status: PASS for exact CED v2 blob 5031bef31a57603dcf69d94522cb6343e05030f8, with the stated hypotheses and limitations. All three recorded prose repairs are resolved. No original O1–O5 obligation is closed.**

## 14. Independent final binding to the actual canonical object

This section is a later append by the same sole nonauthor reviewer, /root/batch84_fk_boundary. Sections 1–13 above are the complete actual raw-review prefix 757c4b89c19f8c342409e4e9edfb14e47157cbaa, preserved byte for byte: 33981 UTF-8 B / 303 LF, SHA256 a7a1d3719c6817dea4d48da8f3c58ac85a961cae271151c894dd04e5454c5be5. No line of that prefix, including its correction history, source qualifications, independent-role statement or original publication boundary, is rewritten.

The prefix's statements that canonical binding and publication were future acts describe its original in-memory freeze at 2026-10-09 05:03:00 UTC. The separately authorized single raw-review create was subsequently recorded before execution at 05:03:43 UTC, returned its exact SHA at 05:03:44 UTC, and was completely fetched and compared to the frozen review and independent backup at 05:03:48–05:03:49 UTC. That authorization was consumed by that one object. The present append performs the later read-only canonical binding; it does not imply that a final-review blob or repository path has already been published.

### 14.1 Four independently fetched actual objects

At 2026-10-09 05:05:04–05:05:05 UTC the reviewer freshly fetched each of the following complete objects from TheorySwampland/ising-model. Each complete returned text independently passed UTF-8 byte count, LF count, SHA256, Git-blob SHA, zero-CR and terminal-LF checks. No locally inferred or not-yet-created body was substituted for an actual object.

| Actual object | Git blob SHA | UTF-8 bytes / LF | SHA256 |
|---|---|---:|---|
| Reviewed raw v2 | 5031bef31a57603dcf69d94522cb6343e05030f8 | 34600 / 530 | e77f83fe05cebd2ac90d123883b312319f9dd2cf4ffbdd043f7d880d745a8b1c |
| Complete raw-review prefix | 757c4b89c19f8c342409e4e9edfb14e47157cbaa | 33981 / 303 | a7a1d3719c6817dea4d48da8f3c58ac85a961cae271151c894dd04e5454c5be5 |
| Canonical manuscript | 8605b9933ec2d4ce22461819027219749dd98a16 | 35998 / 530 | fbc35b4c90cbc602f5263d208cc89c64e5187588ce796327c01761e1785a6d5a |
| Reversible canonical map | fd7a5f5804b636f70098f8995952c64c7f482605 | 74399 / 199 | 48be874234d84b972c9839ee6f800c180d9b8b73da69217cc876535b2f72b680 |

The map names work/scalar-core-envelope-first-disagreement-drawdown.md and work/review-scalar-core-envelope-first-disagreement-drawdown.md within this unit. These are the intended canonical and review paths; this append binds actual immutable bodies and does not claim to have observed a later tree, commit or ref installation of those paths.

### 14.2 Independently reconstructed exact reversible relation

The complete raw and canonical texts were compared line by line. There are exactly two changed lines: LF3 and LF521. On each, the canonical line starts with the entire corresponding raw line and only appends same-line navigation/history text. Every other line is byte-identical. Both whole texts retain 530 LF, zero CR and a terminal LF.

The reviewer checked each map replacement against the actual raw and canonical line, rather than accepting the map's own verification booleans. Applying the two replacements to the entire actual raw text produced the entire actual canonical text exactly. Applying their inverses to the entire actual canonical text recovered the entire actual raw v2 text exactly. Both directions were then consistent with the independently recomputed identities in the table.

All 41 mathematical display blocks, CED1 through CED41, are byte-identical between raw v2 and canonical. The eight source/reference definition lines LF523–530 are also byte-identical. No mathematical statement, proof passage, conditional-family assumption, stopping convention, source credit or limitation was removed or altered. No fixed-m result or other later theorem was inserted as a premise.

The actual raw-review prefix was independently compared in its entirety to both the original in-memory frozen review and its separate complete backup. All three texts are exactly equal. The final review is formed only by concatenating this preserved actual prefix and the present appendix.

The map's control metadata and complete replacement strings were read. Its embedded SD, FD and ID source texts were independently compared to the actual immutable source bodies already fetched and completely read for Sections 3–12; they are byte-identical and have the same full identities. The map key cd denotes the FD blob 67162bafa166810951aa1843934fef8871031039; it is an internal label, not a new source. An initial read-only check stopped because the reviewer's local source key was fd rather than cd; inspecting the actual source identity resolved that label correspondence, and the complete verification was rerun successfully. No text or external object was changed to resolve it.

A first combined display of the parsed map was too large because it included these embedded complete source bodies. The control metadata was subsequently re-exposed in full with the already-compared duplicate source bodies represented by their complete digests. No truncated display is counted as an additional complete source reading. The map's independent identities, all replacements, embedded-body equalities and full forward/inverse checks were completed and recorded at 2026-10-09 05:06:15 UTC.

### 14.3 Semantic reading of both actual added passages

The reviewer read the complete added text of canonical LF3 and LF521, not merely the changed-line numbers.

**LF3** links the complete nonauthor review and explains that the earlier pending-review wording belongs to the author freeze. Its description of no required mathematical, normalization, source-attribution or scope correction is accepted for the precise revised v2 that received the PASS in Section 1. It does not erase the required corrections on v1. That distinction is explicit in the canonical history and in Sections 1–2 of this preserved review.

**LF521** identifies itself as a record of the revised v2 author freeze. It expressly states that first raw 94b60b40306546bdf702a851294395108a146daa required two prose corrections: the response normalization at LF186 and the realized-likelihood-loss wording at LF197. It also records the authors' finite-source clarification at LF122. It identifies revised raw 5031bef31a57603dcf69d94522cb6343e05030f8 as resolving all three while preserving all 41 mathematical displays, and explicitly denies that v1 originally passed without correction.

The same LF521 passage accurately distinguishes the actual raw v2 preservation from the separately saved 303-LF raw review, gives that review's verified identity and actual readback time, and leaves canonical binding and repository path/tree/commit/ref publication as distinct later actions. It does not add a theorem or change the source credit for OC's previously established original-completion lift.

These additions are compatible with the actual correction history and with the later object identities. There is no new mathematical, normalization, source-attribution or scope repair required for this canonical binding. The number of remaining required corrections is zero; the historical number of reviewer-required v1 corrections remains two, plus the one author clarification. Those counts describe different stages and are not conflated.

### 14.4 Canonical-bound verdict and remaining publication boundary

**The complete independent PASS in Sections 1–13 now binds the actual canonical manuscript 8605b9933ec2d4ce22461819027219749dd98a16 through the independently verified reversible map fd7a5f5804b636f70098f8995952c64c7f482605.** This is an exact-body binding of the same proved result, not a new mathematical review vote supplied by an author.

The mathematical coverage is the complete prior semantic reading of every line of raw v2, the full actual raw-to-canonical identity comparison and reversible verification, and complete semantic reading of both added canonical passages. It is not claimed that all 530 unchanged lines were freshly reread again during this binding step. The mathematical verdict, precise H/IP-H and retained-mass hypotheses, frozen-answer qualification, complete source-reading ledger and all original limitations remain exactly those established above.

In particular, no fixed arbitrary-m early-history vanishing theorem, divergent delay, useful-core frequency, positive legal residual-spin overlap, O1–O5 closure or solution of the original non-Gaussian conformal-limit problem is certified. A separately developing fixed-m manuscript remains outside the CED proof and outside this review.

This binding step used only immutable-object reads and identity checks. It created no blob, path, tree, commit, ref or Forum comment. The only previous reviewer create was the separately authorized and consumed raw-review object recorded above. The complete final review is retained in memory with a separate complete backup. A later one-object final-review authorization and its actual whole-text readback, followed by any root-managed research publication, remain separate acts.

**Final canonical-bound review status: PASS, with no remaining required correction in the precise bound version. The v1 correction history is preserved, and the original problem remains OPEN.**
