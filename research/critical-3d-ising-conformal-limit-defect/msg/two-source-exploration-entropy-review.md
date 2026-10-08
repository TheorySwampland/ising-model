# Independent review of the two-source exploration entropy

Research date: 2026-10-09. Reviewed source: [Entropy coupling of the two source explorations](two-source-exploration-entropy.md). Verdict: **PASS**, with no required mathematical correction, for the complete frozen source SHA-256 `b19291a9347ccbfaf7f5fccab7da85d75ba6fe7f1bcb533a28b633e91acf4143`, including all 22 tagged equations and their surrounding proofs.

The manuscript constructs a common-history prediction law within total variation \(\delta\) of the actual coexistence transcript law. It proves a nonnegative entropy decomposition, logarithmic squared-bias budgets under coexistence, positive exterior fractions at every radius \(R^\lambda\), \(0<\lambda<1/2\), for one observed-seed policy, and unnormalized exterior divergence at a macroscopic radius. It does not prove a positive macroscopic deficit or a lower bound on the simultaneous source-response overlap.

## Independence and coverage

The reviewer first read this manuscript after the stated complete source freeze and did not develop its two-color history, prediction, entropy, stopping, or spatial arguments. Before this assignment, the review branch performed a separate narrow literature check for a newer quantitative three-dimensional boundary-magnetization bound; that check supplied no new theorem and did not inspect or contribute to this draft. The present mathematical review independently reconstructs the saved proof. The source author, research lead, and graphical-estimate lead remain development contributors, as its footer states.

The reviewer read the entire actual source and checked every tagged step. Two newly assigned, genuinely fresh readers also read the frozen source: `entropy_predictor_review` checked the probability laws, equations (3)–(18), and the infinite-time and stopped passages; `entropy_history_spatial_review` checked the two-color history extension, finite energy, the actual-law interface, and equations (19)–(22). Their findings agree with this review. Neither reader participated in the manuscript's development. These supporting checks did not replace the reviewer's full reconstruction.

Only this new review file is written. No source, canonical note, shared navigation, old verifier, or commit is changed. Accepted results are read at the interface scope described below; their earlier proofs are not being recertified.

## Original law and history

Equation (1) has the accepted marked-law normalization. Each source pair event has probability \(q_{ij}=C_{ij}/(2W_iW_j)\), the four marks have the original product prior, and \(q_\cap=\mathbb E(AB)\). Therefore the coexistence normalizer is \(q_\cap=q_{12}q_{34}(1-\delta)\). It is not interchangeable with either individual pair normalizer. At fixed marks, negative association gives \(h_0\le a_0b_0\); the product prior then gives \(0\le\delta\le1\). The manuscript correctly excludes \(q_\cap=0\) when using a coexistence law.

The two-color conditional assertion in (2) is proved at its required scope. A fixed compatible adaptive record is precisely its recorded coordinate constraints: the next queried coordinate is determined by the earlier record and marks, so fixing that record imposes no further event. Endpoint-before-edge legality is essential here.

For an observed active edge, the Edwards–Sokal factor is \(2\sinh(2\beta)\) times equality of the corresponding color spins when open, and \(e^{-2\beta}\) when closed. Thus active open observations impose equalities, closed observations remove the relevant color interaction, and inactive observations impose no additional constraint. The endpoints of every equality are already fixed to that color, so they remain present under every remaining allocation.

An equality may be represented by a coupling tending to infinity and the divisor \(e^J\). With several equalities, including cycles, the product of these divisors is independent of the remaining allocation; the limit is the required product of equality indicators. The accepted induced-partition log-supermodularity therefore applies before the limit and survives afterward. Both color partition factors, their complementary allocation arguments, and the fixed allocation pins have the lattice property needed in (2).

Given the allocation and history, the remaining two FK laws are independent associated laws with fixed wiring and deletion. Adding plus vertices increases the plus law; removing minus vertices decreases the minus open law. Reversing the minus coordinates converts the latter direction into the common increasing order. The known wired vertices remain present throughout these comparisons. Conditional association, together with monotonicity of the conditional increasing expectations and allocation FKG, establishes association of the entire common order. Hence \(A\) is increasing and \(B\) is decreasing under each original-law legal history. The argument does not establish, or use, association after conditioning solely on \(A\), \(B\), or \(AB\).

The stated uniform finite energy is also valid. An unknown allocation vertex cannot have an already queried incident edge. Its two color-insertion factors lie in \([2,2e^{12\beta}]\), since its original degree is at most six; identifications elsewhere do not increase that degree count or the maximum absolute neighbor-spin sum. Their ratio gives \(\epsilon_\beta=(1+e^{12\beta})^{-1}\). An active unobserved FK edge has open probability in \([\tanh(2\beta),1-e^{-4\beta}]\), even after partial conditioning by averaging the full conditional bounds. Reversing a minus answer and treating inactive edges as deterministic yields exactly the displayed \(\zeta\) and \(\varkappa\). No finite-energy claim about a source-conditioned query is needed.

## Prediction and transcript law

For (3), binary conditioning gives \(\operatorname{Cov}(A,\xi\mid\mathcal F_t)=p_t(1-p_t)(a_t^1-a_t^0)\), and similarly for \(B\). Bayes' formula supplies the denominators \(a_t,b_t\); the history association gives the stated opposite signs. On a coexistence history, \(h_t>0\) implies both denominators are positive.

Expansion of the two Bernoulli probabilities verifies (4):

\[
\sum_r\frac{P_t^A(r)P_t^B(r)}{P_t(r)}
=1-\frac{\alpha_t^A\alpha_t^B}{p_t(1-p_t)}.
\]

The alternative expression is \(\mathbb E(a_{t+1}b_{t+1}\mid\mathcal F_t)/(a_tb_t)\). Child-history association gives \(a_{t+1}b_{t+1}\ge h_{t+1}\), so its numerator is at least \(h_t>0\) on coexistence histories. Thus \(0<z_t\le1\) there. The normalized product law (5) is consequently well-defined on the relevant support.

Its odds are the product of the two source odds divided by the original odds. Since \(p_t^B\le p_t\le p_t^A\), this proves \(p_t^B\le\widehat p_t\le p_t^A\). Endpoint probabilities follow directly from the support in (5); the incompatible combination \(p_t^A=1,p_t^B=0\) would have \(z_t=0\) and cannot occur on a positive coexistence history. Deterministic original queries have the same deterministic answer under every positive-probability conditioning and are correctly assigned zero bias and zero cost.

In (6), \(a_0\) depends only on \((x_1,x_2)\) and \(b_0\) only on \((x_3,x_4)\). Summing against the product mark prior gives \(\sum\pi a_0b_0=q_{12}q_{34}\). This is the correct initial auxiliary mark law. It differs from the actual coexistence mark law \(\pi h_0/q_\cap\), and the manuscript retains that difference explicitly.

Every ordinary auxiliary transition has positive original-law probability and positive child source means. At a completed transcript, the policy determines both indicators, so positive child means force \(A=B=1\). The two individual Bayes factors telescope to \(1/(a_0b_0)\). Including the initial mark density then gives exactly

\[
\frac{d\mathbb P^\cap}{d\mathbb Q}
=\frac{q_{12}q_{34}}{q_\cap}\prod_{t<T}z_t
=\frac1{1-\delta}\prod_{t<T}z_t.
\]

This checks (7), including the pair-normalizer factor. Cemetery and nontermination outcomes have zero coexistence mass, while their auxiliary mass remains part of \(\mathbb Q\). The measure domination \(\mathbb Q\ge(1-\delta)\mathbb P^\cap\) gives the probability-mixture decomposition used in (8). In particular the total-variation convention and the bound on those extra outcomes have the stated coefficient \(\delta\), without a square root or an omitted mass term.

## Entropy decomposition

Taking the logarithm of the exact density proves (9). Its infinite-transcript integrability is justified below; in finite volume it is immediate. The two terms on its right are nonnegative.

The mark-density logarithm is
\(L-\log(a_0b_0/h_0)\) under \(\nu_\cap\). Therefore its relative entropy is exactly \(L-I_\times\), which is nonnegative. This proves the first part of (10), in particular \(I_\times\le L\). The entropy chain rule retains the mark cost and gives the remaining query cost shown in (10).

For (11), combining the three Bernoulli log ratios gives \(\log[P_t^\cap(r)P_t(r)/(P_t^A(r)P_t^B(r))]\). Substitution of (5) gives the product-prediction log ratio minus \(\log z_t\), with precisely the displayed sign. A jointly possible answer has positive probability under both separate source laws. Thus deterministic source predictions introduce no unsupported joint mass or undefined subtraction of infinite query costs.

Since \(-\log z_t\ge\Gamma_t\ge4\alpha_t^A\alpha_t^B\), (9) gives (12) for every predictable selector in \([0,1]\). Nonnegativity permits restriction to selected queries and addition over disjoint regions. The bound with the smaller squared bias follows from \(\min\{x^2,y^2\}\le xy\) for nonnegative \(x,y\). Exponentiating the inequality for \(L=-\log(1-\delta)\) gives the stated lower certificate for \(\delta\). No independence between the two color explorations enters this calculation.

## Source and stopped budget

At fixed marks, conditioning the original law on \(AB=1\) has terminal query likelihood \(1/h_0\). Conditioning the separate \(A\)-source law on \(B=1\) has likelihood \(a_0/h_0\), and the analogous \(B\)-source likelihood is \(b_0/h_0\). Averaging their log likelihoods with the actual \(\nu_\cap\) gives all three equalities in (13). These are query costs conditional on the marks; no initial mark entropy is counted twice.

The variational proof (15) is valid. The likelihood ratio \(e^{\ell_A}=P_t^A/P_t\) is increasing in the binary answer, and \(\widehat p_t\le p_t^A\). Therefore the entropy variational inequality and this order give

\[
\mathbb E_{s_t}\ell_A
\le\mathrm{kl}(s_t\Vert\widehat p_t)
+\log\sum_r\frac{P_t^A(r)^2}{P_t(r)}
=\mathrm{kl}(s_t\Vert\widehat p_t)
+\log\left(1+\frac{(\alpha_t^A)^2}{p_t(1-p_t)}\right).
\]

The original-law lower bound \(p_t(1-p_t)\ge\varkappa\) proves its last line. For \(B\), the likelihood ratio is decreasing and \(\widehat p_t\ge p_t^B\), so the same direction holds. The support argument covers deterministic separate source predictions. Telescoping yields the lower bounds in (14), with the positive part because the squared-bias sum is nonnegative.

For the upper bounds, \((p_t^A-p_t)^2\le2(s_t-p_t)^2+2(s_t-p_t^A)^2\) and Bernoulli Pinsker give the sum of the two indicated relative entropies. Equations (13) then yield \(I_A+2I_B+2I_\times\); interchanging the sources yields the other bound. Uniform source-law logits or finite source-law energy are not assumed.

For a stopping phase, \(\mathbf1_{\{\tau\le t\}}\) is predictable. Applying (15) only after that phase telescopes to \(-\log a_\tau\), because \(a_T=1\) under coexistence. This gives (16), first with the actual continued prediction cost and then with its upper bound \(L\). It is not a second conditioning cost. The passage to an unbounded almost-surely finite stopping time is valid by the integrability argument in the next section.

## Actual critical passage

The accepted colored-cluster theorem supplies almost-sure finiteness of both original color clusters and joint convergence of a finite collection of typed root clusters, also jointly with a fixed local history. Positive-probability conditioning preserves finiteness. The stated alternating and sequential complete-root policies therefore terminate almost surely under the original and coexistence laws. The same absolute-continuity observation covers the separate source laws used as entropy references.

A fixed pair of finite complete root records with a fixed finite history is a local cylinder; its atom convergence and the unit total limiting mass give the countable-space passage claimed in the manuscript. Posterior probabilities at a fixed positive-mass history converge as ratios of the relevant event probabilities. Original-history association and original-query finite energy consequently retain their stated scope. No source-conditioned association is introduced in taking the limit.

The actual \(\mathbb Q\) is instead defined by its finite-history kernels, and is permitted not to terminate. Each completed coexistence transcript has density (7); the completed transcripts carry all of \(\mathbb P^\cap\). This proves the domination and variation bounds without assuming termination under \(\mathbb Q\).

For the entropy, write \(f=d\mathbb P^\cap/d\mathbb Q\). The upper bound \(f\le e^L\) controls the positive entropy part, while
\(\int f(\log f)^-\,d\mathbb Q\le1/e\)
controls the negative part. Thus the density identity implies the integrable hazard sum in (9) and the full entropy decomposition. Chain-rule query costs can equivalently be obtained by increasing finite transcript partitions, retaining the residual auxiliary mass.

For (13), at fixed marks the residual entropy after \(T\wedge n\) is the stated bounded-function expression involving \(-h_t\log h_t\), or the corresponding posterior \(h_t/a_t\) under the \(A\)-source reference. Since the terminal event is determined, bounded convergence removes that remainder. The separate log likelihood in (15) is controlled by \(h_t\le a_t\), so the manuscript's \(-a_t\log a_t\) bound proves convergence of its expected terminal logarithm.

For clarity, the stopped logarithms admit the following explicit uniform-integrability bound, which supports the manuscript's shorter stopping argument. At fixed marks with \(h_0>0\), for any finite stopping phase \(\sigma\) and \(K\ge1\),

\[
\begin{aligned}
\mathbb E^\cap\!\left[-\log a_\sigma\,
\mathbf1_{\{-\log a_\sigma>K\}}\right]
&=h_0^{-1}\mathbb E\!\left[-h_\sigma\log a_\sigma\,
\mathbf1_{\{a_\sigma<e^{-K}\}}\right]\\
&\le h_0^{-1}K e^{-K}.
\end{aligned}
\]

It follows from \(h_\sigma\le a_\sigma\) and monotonicity of \(-x\log x\) on \([0,e^{-1}]\). Applying it to \(\sigma=\tau\wedge n\) justifies the required logarithmic limit. The nonnegative query sums pass monotonically. There are finitely many marks at each fixed scale, so their subsequent average causes no additional tail problem. This is an elaboration of a valid argument, not a required source correction.

The critical envelopes apply to \(a_0=G_c(x_1,x_2)/2\) and \(b_0=G_c(x_3,x_4)/2\) uniformly over the original separated supports. They give the stated \(\log R+O(1)\) to \(2\log R+O(1)\) bounds under any coexistence reweighting of those same marks. With \(\delta\le\delta_*<1\), (10) bounds \(I_\times\) and (9) bounds the prediction cost. Hence (14) proves both claims in (17), and (12) then proves (18). No cluster-size moment or query-count estimate is used.

## Spatial budget

The accepted spatial-query interface is a pointwise estimate on the original-law posterior after the entire allocation and internal plus-edge record of a cube has been exposed. It identifies the maximal compatible record with ordinary original-coupling pinning and gives \(a_\tau\le Cr^2/R\). The present manuscript imports that pointwise statement, not a source-law entropy average. A positive coexistence history is also a compatible original history, so further conditioning on \(B\) changes its weight, not the posterior being evaluated. This verifies the use in (19).

The plus-first radial policy has indeed exhausted every source-sensitive interior coordinate at \(\tau_r^A\). Before the first cluster is completed, each later allocation or plus query has the displayed radius greater than \(r\). Once the first cluster is complete, \(A\) is known, so its source bias is zero on all subsequent queries, including interior minus queries. Therefore its continued time budget equals its spatial exterior budget. The manuscript correctly does not assert that equality for arbitrary interleaving.

The seed is independent of the configuration and marks and remains fair after coexistence conditioning. Conditioning on each seed separately leaves the original source probabilities and \(L\) unchanged, so the entropy theorem applies with the same bound \(L\) in each case. Averaging these separately established statements gives exactly the factor \(1/2\) in (20). This is stronger than, and not justified merely by, conditioning an already averaged bound. The same single radial policy works for every radius; color reversal gives the minus-first version without changing the physical coupling or mark law.

Under \(\delta\le\delta_*<1\), the upper bounds in (14) give \(J_i\le6\log R+O(1)\). For \(r=\lfloor R^\lambda\rfloor\), the lower bound in (20) has leading term \(\varkappa_c(1-2\lambda)\log R/2\). Their quotient proves precisely the factor \(\varkappa_c(1-2\lambda)/12\) in (21). These fractions are for the seeded coexistence law, not for the earlier single-source query measure.

For (22), the all-plus pinning comparison is made at the original \(\beta_c\). A cube about \(x_2\) of radius \(d=\operatorname{dist}_\infty(x_2,K_r^A)-1\) has no pinned vertex. Conditional on its exterior, ferromagnetic boundary monotonicity bounds its center spin above by the all-plus boundary value. Averaging retains that upper bound, and fixed-scale free exhaustion is legitimate. No \(2\beta_c\) magnetization enters it.

The radius conversion is correct in dimension three: \(\|x_2-x_1\|_\infty\ge\rho R/3\), while \(r_R=\lfloor\rho R/6\rfloor\). Hence \(d\ge r_R-1\), and decreasing plus-boundary magnetization gives the cap \(m_c(r_R-1)\). Critical uniqueness implies this cap tends to zero. The separately conditioned seed calculation therefore proves divergence of each unnormalized exterior budget when \(L\) is bounded. Without a quantitative upper rate for \(m_c\), it does not prove a positive exterior fraction at that macroscopic radius. The manuscript preserves this distinction.

## Dependency snapshot and limit

The following hashes identify the accepted files whose relevant interfaces were read. They do not assert a fresh proof audit of those earlier results.

| Accepted input | Read scope | SHA-256 |
| --- | --- | --- |
| [Original exploration](../work/source-cluster-exploration-drift.md) | Mark prior, joint-color normalization, legal-history convention | `d8a1d071edb5d8b357a59f5b2199f3cce5884791817253013f18be182521669b` |
| [Spatial query spread](../work/source-query-spatial-spread.md) | Maximum interior history and original-coupling pinning, (7)–(11); radial phase convention | `81cf3c73a58065c8c3922987f747cea43a19d9475d4bae79e215ab03a8f3e098` |
| [Colored-cluster nonpercolation](../work/colored-cluster-nonpercolation.md) | Actual color-cluster finiteness, joint complete-root laws, colored source normalization | `37607e4829cf3427c6b5b3669fb5bc6fb4081ebdefd1dc0b509365ea787ed256` |
| [Allocation theorem](../work/replica-localization.md) | Induced-partition log-supermodularity with modular fields, (6)–(7) | `7c77d05ed884ad7f0391285fd2babbdec357e5c91407292ef0eb29fdf265d898` |
| [Critical envelopes](../work/collective-response-transfer.md) | Homogeneous all-direction critical lower and upper bounds | `c69259b6e67e37fa0d172a2240b5000074786eb00557cb3b4de57a8d374e5d8f` |
| [Thermodynamic limit](../work/thermodynamic-limit.md) | Critical uniqueness and decreasing plus-boundary magnetization | `f3397c72b4d99aa1a1087ceef8f8671291d2b8c81f9b9fc698e59a9349a27eaf` |
| [Boundary-modulus audit](../work/critical-modulus.md) | Qualitative boundary decay and absence of an imported quantitative upper rate | `f8b2cb791785965e87b3cc508e552f91606f36d25ac9f3b2dd3d600faa1f165d` |

The last hash is to be read as the file snapshot checked in this review, not as a claim that a literature search proves no future rate theorem can exist. The proof uses only the accepted qualitative decay.

The remaining limitation is substantive and correctly stated. Two logarithmic budgets, even with the proved spatial exterior mass, do not force them to act on the same query before a source is certified. The mutual-response lower estimate required to turn (12) into a positive macroscopic deficit remains unproved. No independent-cluster collision law, continuum amplitude, scaling exponent, or bulk non-Gaussian conclusion is supplied by this manuscript.

## Canonical transfer audit

The same nonparticipating reviewer accepts the frozen canonical transfer and its single predecessor pointer. The reviewer read the complete actual [canonical manuscript](../work/two-source-exploration-entropy.md), the complete source-to-canonical differences, the source provenance replacement, and the inserted pointer in its actual predecessor context. This is a correspondence and scope audit of the already reviewed proof; no earlier proof or accepted interface was rerun.

The audit used the following exact snapshots. The original proof and original review hashes retain their meaning as the pre-transfer snapshots reviewed above.

| Snapshot | SHA-256 |
| --- | --- |
| Original complete proof source | `b19291a9347ccbfaf7f5fccab7da85d75ba6fe7f1bcb533a28b633e91acf4143` |
| Frozen source after provenance update | `9e4c8447b572e7e636cd39f89cd91d246a3223d386099f75210b915ad4b94625` |
| Frozen complete canonical manuscript | `531b347818c5d6263ce8521749584f62acc391eaa1925117181b83d25ea6e23f` |
| Predecessor before pointer insertion | `d8a1d071edb5d8b357a59f5b2199f3cce5884791817253013f18be182521669b` |
| Predecessor after pointer insertion | `a0c11656c0641ddeccbe6a0e97a14ef29ab62c0a73e5396e29d5ac3082faafdf` |
| Original full review before this appendix | `1d3536fd91b6a7284647262a5c63b169cd6273fe4ad3339027dff0a0e1fc3a82` |

The updated source differs from the original reviewed source only in its final provenance paragraph. Its complete preceding body is byte-identical. The canonical manuscript differs from that original only by six destination-relative input links and the final provenance paragraph. Replacing exactly those six link destinations restores byte-for-byte equality of the entire preceding body, including the contribution account and every limitation. All 22 equation tags and all 251 inline or display mathematics spans occur in the same order and are byte-identical. The complete read confirms that no hypothesis, proof passage, mark law, source normalizer, stopping policy, or asymptotic claim was shortened or changed during promotion.

The six adjusted links resolve to the same accepted input files and section anchors: the original marked law, colored-cluster theorem, maximum interior history, original-coupling pinning estimate, thermodynamic boundary comparison, and boundary-magnetization audit. The new source/canonical/review provenance links also resolve. The external primary-source link is unchanged. The author's provenance correctly distinguishes the fresh review from the research lead's and author's development-side readings and retains all previously stated contributions.

The predecessor [source-cluster exploration](../work/source-cluster-exploration-drift.md) has exactly one inserted paragraph and its following blank line, totaling 779 bytes. Deleting that block restores the entire prior file byte for byte. In particular, the earlier legal-query arm-response pointer, spatial-spread pointer, all proof text, and the earlier review and transfer provenance remain unchanged. The insertion is after the existing spatial pointer and links to the new canonical manuscript.

The new pointer accurately distinguishes the actual coexistence transcript law and its shared predictor from independently sampled clusters. Its logarithmic budgets, positive exterior fractions below exponent one half, and unnormalized macroscopic exterior divergence are read under the stated regime \(\delta\le\delta_*<1\). It retains all four marks and both pair normalizers, and expressly excludes both a positive normalized macroscopic fraction and the missing mutual-response lower bound. It therefore does not promote the spatial budget theorem into a positive macroscopic deficit claim. Making the spatial sentence repeat “under the same bound” would be optional clarification, not a required correction.

The supporting history/spatial reviewer independently checked this transfer's pointer and links without changing files or rerunning proofs. That check found the same single insertion and verified all 33 local link instances and all 11 local anchor instances across the source, canonical manuscript, predecessor, and original review. The main reviewer separately checked all source and canonical local targets and their anchors. No mathematical, correspondence, or required pointer correction was found.

Only this appendix is written in the present audit. The original 20,901 review bytes are retained as an exact prefix. The frozen source and canonical footer still describe the transfer audit as pending; this appendix completes that audit. Replacing only that pending sentence with a link to this section is a subsequent metadata update, to be checked by its exact final difference. It is not included in the frozen hashes above.

### Final metadata receipt

The reviewer accepts the final source and canonical metadata update after reading both complete actual differences. Each difference replaces exactly the single sentence that described the transfer audit as pending with a completed-audit statement linking to this section. Reversing that replacement restores the respective audited source and canonical hashes in the preceding table, byte for byte. Both relative links resolve to this review and its `canonical-transfer-audit` heading. No proof text, predecessor pointer, or other provenance sentence changed.

The final source SHA-256 is `e014d02b505969e71869e3d6d465c28c7ac0bb94f0689bfab5d54ecb2021e2a4`; the final canonical SHA-256 is `1e57de09c2c77ce2fbf29dd80f0a452e957db88719c7c5d24036686b08bef668`. The predecessor remains `a0c11656c0641ddeccbe6a0e97a14ef29ab62c0a73e5396e29d5ac3082faafdf`. This receipt alone is appended, preserving the preceding 25,710 review bytes with SHA-256 `ab1147f5c1ac460eea92ed52ee18c1aa5ba76e9dbd8ec29bd22ada7f96d6c8ee` as an exact prefix. No proof was rerun or other file edited for this receipt.
