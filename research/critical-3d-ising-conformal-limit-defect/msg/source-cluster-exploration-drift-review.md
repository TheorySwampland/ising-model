# Independent review of source-cluster exploration drift

Review date: 2026-10-08. Status: accepted within the stated scope. No mathematical correction was required.

This is a fresh nonparticipant audit of [the written and frozen proof](source-cluster-exploration-drift.md), equations (1)–(23), with SHA-256 `6fee357cf4939b3796c51dbe2fc85f837fb4579f4abe7e6f52ce9a7d865f9cc2`. The reviewer did not develop this proof. The earlier sparse-defect review concerns an accepted input, not a contribution to the present argument. Separate supporting reviewers, assigned after this freeze, independently checked the admissible-history and finite-energy argument and the stopping, moment, and entropy argument. The author, research lead, coordinating contributor, and development collaborators are not counted as independent reviewers. No old verifier was rerun and no numerical experiment was used.

The audit inspected the actual primary admissible-history statement, the complete new proof, and the imported statements in [the canonical cluster interface](../work/colored-cluster-domain-control.md), [critical nonpercolation and source-law convergence](../work/colored-cluster-nonpercolation.md), [the sparse-defect sum](../work/sparse-defect-cluster-sum.md), and [the source-star proof](../work/current-localization.md). The previously accepted critical two-point estimates and nonpercolation theorem remain inputs; their external primary proofs were not re-audited here.

## Primary history theorem

[Alcalde López–Heeney–Lis, Lemma 3.3 and Remark 3.4](https://arxiv.org/html/2602.05886v1#S3.SS1) were inspected directly, including the surrounding definition and proof. Their finite graph need not be planar, the fixed plus boundary may be empty, and their Ashkin–Teller condition holds at \(J=\beta>0,U=0\). Lemma 3.3 supplies association conditional on allocation at \(K\) and plus bonds at \(H\subset E(K)\). Remark 3.4 expressly requires both endpoint allocations to be observed before an edge. These are the hypotheses used in the manuscript. The stronger stochastic-ordering part of the lemma is not needed for the covariance calculations below.

A deterministic policy fixes its next query from the marks and prior answers. At each history atom the queried coordinate is therefore fixed, even though the choice is adaptive globally. Every realizable finite transcript is exactly the cylinder of its recorded answers: the deterministic query and stopping rules add no hidden restriction on unrevealed coordinates. Thus the theorem applies separately at every legal original-law history. It does not justify replacing that history by the source event or by a coarse cluster set.

The manuscript's specialization is consistent with the spin/FK density. An observed plus-open edge has known plus endpoints and contributes \(2\sinh(2\beta)\) times equality of its two plus spins. An observed closed edge between known plus endpoints contributes \(e^{-2\beta}\), regardless of their signs. The resulting identifications and deleted interactions lie in the already pinned plus set; their scalar factors are fixed by the history. This leaves a ferromagnetic modified plus partition function and the unmodified minus partition function. The stated insertion and GKS argument is valid for the remaining allocation coordinates.

## Mark and response normalization

Equations (1)–(3) keep the original product prior \(\pi_{\mathbf x}\), both \(q_{12}\) and \(q_{34}\), and the explicit positivity assumption. With \(s=(\sigma+\widetilde\sigma)/2\) and \(a=(\sigma-\widetilde\sigma)/2\), conditional cluster-sign averaging and direct replica expansion give

\[
\mathbb E(A_{12}^+A_{34}^-)
=\mathbb E(s_1s_2a_3a_4)
=\frac{U_4(x_1,x_2,x_3,x_4)+2G_{12}G_{34}}8.
\]

Independent averaging over all four marks proves (2), including coincident marks. The event at a repeated pair still includes the required allocation; it is not an automatically true ordinary graph connection.

Given the full allocation, a history of allocation and plus-edge queries leaves the minus FK law untouched. Its connection mean is exactly (3), with no additional factor \(1/2\): the allocation has already been fixed, and the conditional minus Ising coupling is \(2\beta\). Shrinking its induced domain decreases this mean, including the zero value when either endpoint leaves the minus allocation. Consequently an increasing function of \((\eta,\omega^+)\) has nonpositive covariance with \(B\) under each legal original history.

Applying this observation to the query coordinate and to the increasing source event gives \(u_t\ge0\), \(d_t\ge0\), and \(c_t\ge0\) in (4). The binary covariance factors are precisely \(p_t(1-p_t)\). The deterministic-query convention correctly avoids nonexistent child conditional means.

## Covariance recursion and completed history

The conditional deficit \(r_t\) is nonnegative by the same original-history association. For a nondegenerate query,

\[
\operatorname{Cov}(a_{t+1},b_{t+1}\mid\mathcal F_t)
=p_t(1-p_t)(a_t^1-a_t^0)(b_t^1-b_t^0)
=-c_t.
\]

The total conditional covariance formula therefore gives \(\mathbb E(r_{t+1}\mid\mathcal F_t)=r_t-c_t\), proving (5) with the displayed sign. Bounded stopping and telescoping give (6). Both the covariance within child histories and the covariance between their conditional means are retained. Grouping queries into blocks is legitimate only with the complete legal history retained; a mixture over cluster sets is a different operation.

Equation (7) is correct under its expressly stated exploration restriction that no queried bond has both endpoints in the remaining exterior \(D\). On each completed plus cluster the spin sign is constant. Every edge from \(I\) to an exterior plus vertex contributes \(e^{-2\beta}\), while an edge to an exterior minus vertex contributes one. Closed edges between two completed plus clusters and all internal recorded states contribute only constants depending on the history. The exterior spin sum is therefore exactly the displayed product of two partition functions multiplied by \(\exp[-2\sum_{v\in L}B_I(v)]\). Cut fields add because \(I\) is a disjoint union. All observed exterior allocation pins remain imposed.

The field is modular, the pins restrict to a sublattice, and the two induced partition factors are log-supermodular. Thus the fixed-history exterior allocation statement is valid. It does not control the covariance between means at different histories; that is the role of (5). Nor does it apply (7) to an arbitrary policy that has already queried bonds entirely within \(D\).

## Source transition and the two posteriors

Bayes' formula on a positive-source history gives (8) exactly. Under the source law, histories with \(a_t=0\) have zero probability. Substituting its altered query probability into the two child values of \(b_t\) gives

\[
\mathbb E^A(b_{t+1}-b_t\mid\mathcal F_t)
=(p_t^A-p_t)(b_t^1-b_t^0)
=-\alpha_td_t=-c_t/a_t.
\]

Thus (9) tracks the original-law posterior along source-conditioned histories. It is not the source-law posterior. The latter is \(\mathbb E(AB\mid\mathcal F_t)/a_t=b_t-r_t/a_t\), proving (10), and remains a martingale. In fact Bayes' formula and (5) give

\[
\mathbb E^A(r_{t+1}/a_{t+1}\mid\mathcal F_t)
=(r_t-c_t)/a_t.
\]

The zero-source children contribute zero because \(r_{t+1}=0\) there. Hence the two source drifts cancel exactly in (10); no association after the source tilt is assumed.

At a stopping time determining \(A\), one has \(a_T=A\), \(r_T=0\), and \(b_T=\mathbb E^A(B\mid\mathcal F_T)\) on successful histories. Summing the drift therefore gives \(\mathbb E^A\mathcal D_T=\mathbb E^A b_0-\mathbb E^A B\). The event \(A\) depends on the first two marks only, so the last two marks keep their independent prior distribution under the source law. Their average initial posterior is \(q_{34}\). This proves (11) with precisely the original pair normalizers, including tuples with zero source probability by omitting their zero mass.

Once the source is certified, all positive-probability children have source posterior one. Then \(u_t=\alpha_t=0\), so later completion of the cluster contributes no further drift. This restriction is essential to the interpretation of the proposed geometric target.

## Averaged compensated loss and selection

For completion of the full first plus cluster, the imported exact exterior identity is

\[
G_G(x_3,x_4)/2-y_{\mathbf x,S}
=\tfrac12(\Delta_S-\mathcal R_S).
\]

The minus sign before the rung response is retained. Conditional on marks and the completed cluster, the source event is already certified, so taking the tower of the terminal original-law posterior gives exactly the required \(y_{\mathbf x,S}\). Averaging this identity and using (11) proves (12), including its factor two.

This reasoning proves positivity only for the averaged compensated loss. The terminal quantity \(b_T-b_0+\mathcal D_T\) has source mean zero, but its conditional mean given the coarse cluster need not vanish. Thus neither \(\mathcal D_T\) nor its bounded transform is equated with an individual cluster-conditioned score. Equation (13) follows solely from \(0\le H\le1\) and \(\mathcal D_T\ge0\); its selector can depend on the final geometry without being predictable. Restricting this positive functional and restricting the signed coarse decomposition remain different operations.

## Predictable crossing and moment

The crossing in (14) is defined before the next answer: \(g_i\) is \(\mathcal F_i\)-measurable, so \(\{\sigma_s=i\}\in\mathcal F_i\). On that event \(\mathcal D_i\le s\). At a fixed finite horizon, conditional telescoping gives

\[
\mathbb E^A(\mathcal D_N-\mathcal D_i\mid\mathcal F_i)
=b_i-\mathbb E^A(b_N\mid\mathcal F_i)\le1.
\]

The crossing events partition \(\{\mathcal D_N>s\}\), giving the stated stop-loss bound. Both \((\mathcal D_N-s)_+\) and \(\mathbf1_{\{\mathcal D_N>s\}}\) increase to their asserted limits as \(N\) increases. This proves (14) without a query-count or stopping-time moment assumption.

Tonelli's theorem yields the displayed layer-cake recurrence \(\mathbb E^A\mathcal D_T^k\le k\mathbb E^A\mathcal D_T^{k-1}\). Starting from finite \(m\le1\), induction proves every moment in (15); no higher integrability assumption is inserted. Summing the nonnegative exponential series then gives \(m\lambda/(1-\lambda)\) for \(0\le\lambda<1\). In particular \(\mathbb E^A e^{\mathcal D_T/2}\le1+m\).

For any event \(\Gamma\) of source probability \(p>0\), conditional Jensen bounds its mean drift by \(2p\log((1+m)/p)\), proving (16). This argument uses only the event's probability and the exponential moment, so no stopping or predictability restriction on \(\Gamma\) is needed. The probability-zero case is correctly separated.

## Bounded comparison

The deterministic integration identity

\[
\int_0^\infty e^{-s}(x-s)_+\,ds=x-(1-e^{-x})
\]

proves the first line of the Laplace argument. Integrating (14) against \(e^{-s}\) and using Tonelli gives \(m-\mathbb E^A\mathcal H_T\le\mathbb E^A\mathcal H_T\). Together with \(\mathcal H_T\le\mathcal D_T\), this proves

\[
\tfrac12m\le\mathbb E^A\mathcal H_T\le m.
\]

Division by \(q_{34}>0\) gives (17) with exactly the one-half constant. This is an expectation comparison, not a pointwise comparison of an unbounded drift with its bounded transform. When \(m=0\), nonnegativity makes both functionals vanish almost surely. Measurable restrictions of the bounded functional remain valid nonnegative lower certificates.

## Query energy and marked information

The original-query finite-energy estimate before (18) is valid specifically because of legality. An unobserved allocation vertex cannot be incident to any previously queried edge. Conditional on the other allocations, its plus and minus insertion factors are each \(2\mathbb E\cosh(2\beta\sum\sigma_u)\), between two and \(2e^{12\beta}\). The ratio of those factors gives odds between \(e^{-12\beta}\) and \(e^{12\beta}\). Observed open edges can identify old spins but cannot increase the new vertex's original number of incident edges. Averaging the remaining allocations preserves the claimed interval.

For an eligible plus-edge query, the two full FK conditional probabilities are \(\tanh(2\beta)\) and \(1-e^{-4\beta}\); conditioning on less information preserves these bounds. An endpoint known minus makes the query deterministic. Hence every nondegenerate original query has \(p_t\in[\zeta_\beta,1-\zeta_\beta]\), so \(p_t(1-p_t)\ge\varkappa_\beta>0\). This is not a finite-energy statement for arbitrary coordinates under the source tilt.

At fixed marks, the source-to-original likelihood ratio for a realized answer is \(a_{t+1}/a_t\). Its expected logarithm is the displayed Bernoulli divergence. The log product telescopes to \(\log(1/a_0)\) at a successful determining time. This proves the equality in (18). The elementary bounds

\[
2(r-p)^2\le\mathrm{kl}(r\Vert p)
\le\frac{(r-p)^2}{p(1-p)}
\]

then give exactly \(\varkappa_\beta\mathcal I\le\mathcal J\le\mathcal I/2\), including source child probabilities zero or one. Deterministic original queries have no information or drift contribution.

The source first-pair mark law is \(\pi_{12}a_0/q_{12}\). Its divergence from the prior is

\[
D(\pi_{12}a_0/q_{12}\Vert\pi_{12})
=\log(1/q_{12})-\mathcal I\ge0.
\]

This proves (19) and identifies precisely the missing mark information. The query information is not incorrectly equated with the divergence of the entire augmented source-conditioned law.

## Critical passage

The imported nonpercolation theorem applies at the unchanged critical coupling and supplies finiteness of both typed root clusters in the actual infinite law. Its equations (11)–(17) identify their joint law and the original four-mark source law by total-variation convergence, not merely by a subprobability limit. Its equations (18)–(21a) apply the accepted sparse bound to the entire actual first plus cluster after the free volume is exhausted at fixed source scale.

The new finite-history extension of this input is justified. Intersecting each fixed finite root-cluster atom with a fixed local cylinder gives a local event; including the cylinder's indicator still leaves a countable state space whose limiting masses sum to one. Thus the required joint convergence holds. Every finite legal history is such a cylinder, and the finite source mark set allows their conditional probabilities for \(A,B\), and the next answer, to pass whenever the limiting history has positive probability. This passes the signs and original-query bounds without invoking source-conditioned FKG.

The standard root exploration terminates almost surely because the full cluster is finite. Bounded convergence for \(b_{T\wedge n}\) and monotone convergence for the nonnegative drift prove (11)–(13) in the critical law. The crossing and moment arguments likewise require no \(\mathbb E T\) bound.

For the entropy passage, at each fixed tuple of positive source probability,

\[
\mathbb E^A[-\log a_{T\wedge n}]
=a_0^{-1}\mathbb E[-a_{T\wedge n}\log a_{T\wedge n}]
\longrightarrow0.
\]

The original-law posterior tends to \(\mathbf1_A\), while \(0\le-x\log x\le1/e\). Thus bounded convergence applies to the rewritten expression, avoiding a false direct domination of \(-\log a_t\). There are finitely many mark tuples at fixed scale. This proves the asserted passage of (18)–(19).

The union-diameter condition and accepted critical lower bound give \(a_0\ge cR^{-2}\); the first-pair separation gives \(\|x_1-x_2\|_\infty\ge\rho R/3\), so the infrared upper bound gives \(a_0\le CR^{-1}\). These bounds hold uniformly on first-pair marks of positive prior weight. Averaging their logarithms and applying (18) proves (20), with \(\mathcal J\asymp\log R\) at fixed \(\beta_c\). The fixed-source volume limit precedes increasing \(R\); no convergence rate uniform in growing scale is used.

## Whole-cluster certificate and remaining target

The sparse input used for (21) is the actual full-cluster probability bound \(\mathbb P^A(\mathcal A_\gamma)\le F_\gamma(L)/q_{12}\), with the original \(\gamma=1/4096\) and \(F_\gamma(L)=2^{15}\theta^L/(1-\theta)\), \(\theta=99/100\). Its application to the whole critical cluster, including the removal of outer-boundary residual mass, comes from the independently accepted nonpercolation upgrade. It is not asserted for unrestricted boundary-touching clusters in an arbitrary finite box.

Since \(0\le\mathcal H_T\le1\), the first inequality in (21) follows by division by the unchanged \(q_{34}\). The comparison (17) and the identity \(\delta=\bar c/(4q_{12}q_{34})\) give \(\mathbb E^A\mathcal H_T\ge\bar c/(8q_{12})\). Dividing the sparse-sector probability bound by this quantity yields precisely \(8F_\gamma(L)/\bar c\), with no lost normalizer.

The accepted independently weighted source-star bound gives \(\bar c\ge cR^{-6}\), and both pair means have lower bound \(cR^{-2}\). Substitution yields (22), with the stated powers \(R^4\) and \(R^6\). The lower bound can also be read directly from

\[
\frac{\mathbb E^A[\mathbf1_{\mathcal A_\gamma^c}\mathcal H_T]}{q_{34}}
\ge\tfrac12\delta-\frac{F_\gamma(L)}{q_{12}q_{34}}.
\]

Thus the high induced-defect sector carries a fixed fraction of the positive certificate at sufficiently large scales. This is not an equality with that sector's signed coarse cluster contribution.

In the sufficiently large-scale regime of (20), \(0<\mathcal J<\infty\), so the query-time measure \(\Pi\) in (23) is a probability measure. It assigns zero mass to \(\alpha_t=0\). Nonnegative summation gives

\[
\mathbb E_\Pi(d_t/\alpha_t)
=\mathcal J^{-1}\mathbb E^A\sum_{t<T}\alpha_td_t
=q_{34}\delta/\mathcal J,
\]

proving (23), without requiring a pointwise bound on \(d_t/\alpha_t\). A lower bound of order \(q_{34}/\log R\) on this average would indeed imply a positive macroscopic deficit through (20). The proof does not establish such a lower bound.

## Acceptance scope

The result gives an exact nonnegative aggregate of legal query responses for the averaged deletion-minus-rung loss, a bounded functional comparable to the actual deficit with constant one half, and localization of that positive functional to the whole critical high-complexity cluster sector. It retains all four original source weights and both pair normalizers, and requires no finite mean cluster size or exploration time.

The proof does not assert FKG after source-only conditioning, positivity of individual coarse cluster scores, equality of a selected signed sector and a selected positive certificate, or a positive macroscopic deficit gap. The new query representation does not make extensive induced defects sufficient for a lower gap: it still needs simultaneous source uncertainty and opposite-pair response before source certification. All these limitations are correctly retained. Within that scope, every equation (1)–(23) passes the independent audit.

## Canonical correspondence and pointer audit

Review date: 2026-10-08. Status: accepted without correction. The original nonparticipant reviewer read the full written and frozen [canonical exploration proof](../work/source-cluster-exploration-drift.md), its complete message source, the actual source provenance and backlink update, and the two new canonical pointer paragraphs. A separate supporting reviewer independently checked both pointer paragraphs against the canonical theorem. This audit is appended without changing the fresh mathematical review above.

The audited snapshots have these SHA-256 hashes:

| File | SHA-256 |
| --- | --- |
| [Current message source](source-cluster-exploration-drift.md) | `06e1af131308186f0963a0eb929bf4a9b70e0e96ef55eca16b85e336824d2613` |
| [Canonical exploration proof](../work/source-cluster-exploration-drift.md) | `08ecb42527f5ef303021f4536c879dde55d16284c1cc27ff1344a645324212f8` |
| [Transcript budget](../work/admissible-transcript-budget.md) | `58b3235a209f9c9bbd507630be0e471b49bc2c6bd07fdeba4d356ce1e229070f` |
| [Critical nonpercolation proof](../work/colored-cluster-nonpercolation.md) | `37607e4829cf3427c6b5b3669fb5bc6fb4081ebdefd1dc0b509365ea787ed256` |

All 40 displayed mathematical blocks are byte-identical in the source and canonical files, in the same order. Every equation label (1)–(23) is preserved. A fresh read-only textual comparison also finds the entire proof body byte-identical after retargeting its local canonical-input links. Thus the transfer preserves the complete intervening arguments, not only the numbered statements. No old mathematical verifier was rerun.

The complete retained argument includes the original four-mark law and positivity of \(q_{12}q_{34}\); endpoint-before-edge legality and original-history association; the decreasing minus response; both terms of the conditional covariance recursion; the restrictions and pins in the completed-history exterior density; the actual source transition; and the distinction between the original posterior supermartingale and source posterior martingale. The identity \(\delta=\mathbb E^A\mathcal D_T/q_{34}\), its averaged \(\Delta-\mathcal R\) interpretation, and the distinction between selected positive functionals and selected signed coarse sectors all survive unchanged.

The transfer likewise preserves the predictable crossing argument, the stop-loss inequality, all moment and exponential bounds, the arbitrary-event rare-sector cap, and the expectation comparison \(\delta/2\le\mathbb E^A\mathcal H_T/q_{34}\le\delta\). The original-query finite-energy argument, marked relative-entropy correction, logarithmic query budget, local-history passage, and the entropy remainder argument require no finite \(\mathbb E T\), exactly as in the accepted source. The whole-cluster localization retains \(\gamma=1/4096\), \(\theta=99/100\), the factor \(8F_\gamma/\bar c\), and the error \(CR^6\theta^{\rho R}\). The final query-law identity and its unproved lower-bound target remain explicit.

The message-source delta is confined to its final provenance paragraph: it replaces the pending-review sentence by the completed review status, explains reviewer independence from development contributors, and adds the canonical backlink. Restoring the former pending-review sentence reproduces exactly the accepted source hash `6fee357cf4939b3796c51dbe2fc85f837fb4579f4abe7e6f52ce9a7d865f9cc2`. No mathematical text changed. The canonical provenance paragraph accurately records that same acceptance and links to both the original message proof and this review. The retargeted relative links resolve to their intended existing files.

The actual saved git diffs contain exactly one new paragraph in each of the following two files:

* The [transcript-budget pointer](../work/admissible-transcript-budget.md) correctly attributes the nonnegative drift aggregation and bounded \(\mathcal H\) to the exploration theorem. It retains \(\pi_{\mathbf x},q_{12},q_{34}\) and the precise one-half comparison. Its distinction from the selected signed contributions in transcript equation (14) is necessary and correct. It does not introduce a record enumeration or association after the source tilt. Its final sentence leaves the lower bound on the stated query-law average of \(d_t/\alpha_t\) unproved.
* The [nonpercolation pointer](../work/colored-cluster-nonpercolation.md) correctly places the bounded certificate in the actual critical source law already identified by that proof. Its high induced-defect restriction summarizes exploration equation (22): the normalized positive certificate is at least \(\tfrac12(1-CR^6\theta^{\rho R})\delta_c\). It does not state an exact half-capture identity or identify this quantity with the selected signed contribution in nonpercolation equation (17). It preserves the original profiles and normalizers, the fixed-source-first limit, and the remaining need for a query-response lower bound before any positive macroscopic gap follows.

In both pointers, the missing lower-bound target is the average under the query-time probability law weighted by \(\alpha_t^2/\mathcal J\), as defined in exploration equation (23). It is not an unweighted query average or a consequence of induced defect count alone. The canonical proof continues to take the free-volume limit at fixed source scale before increasing \(R\), does not restore source-only FKG, and proves no positive macroscopic deficit gap.

No transfer, provenance, normalization, pointer, or scope issue was found. Only this review section was appended; no source proof, canonical proof, other review, navigation file, or commit was edited by the reviewer.

## Final metadata acceptance

Review date: 2026-10-08. The reviewer read the final added provenance sentence in both the message source and canonical proof. Each correctly links to the completed canonical correspondence and pointer audit above and records acceptance of the full transfer and both canonical pointers. Removing exactly that one sentence from each file reproduces the immediately preceding audited hashes `06e1af131308186f0963a0eb929bf4a9b70e0e96ef55eca16b85e336824d2613` and `08ecb42527f5ef303021f4536c879dde55d16284c1cc27ff1344a645324212f8`, respectively. Both links resolve to this review and its existing section. The mathematical bodies, scope, and existing links are unchanged, and both pointer-file hashes remain those recorded above. The final metadata update is accepted.

The final [message source](source-cluster-exploration-drift.md) has SHA-256 `daf63e815fb590e7fcd94e7a4685ba8e51656bf9b0b7cdc95b55e8b9793c0dbb`; the final [canonical proof](../work/source-cluster-exploration-drift.md) has SHA-256 `2008be90e5618d9eac4ecb5e2f864b2993d22b7b38aeffccc3c3db5dc5bf2829`. This acceptance is appended without altering any earlier review text.
