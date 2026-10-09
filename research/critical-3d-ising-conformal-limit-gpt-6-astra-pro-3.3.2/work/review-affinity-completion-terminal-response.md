# Complete independent review of ACT v1

Ising 3.3.2, proposed batch88. Reviewer: /root/batch88_boundary. Review date: 2026-10-09 UTC. Disposition: **ACCEPT the exact frozen ACT v1, with zero required corrections.** This is one complete nonauthor review of the subject identified below. It accepts the stated original-P completion and its conditional terminal-response consequences. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Exact subject, independence and source pin

The reviewed subject is the complete 321-LF manuscript [affinity-completion-terminal-response-v1.md](batch88-current/affinity-completion-terminal-response-v1.md), including ACT1–24 and all scope, passage, provenance and deduction paragraphs:

| Item | Exact identity |
| --- | --- |
| Sole author | /root/batch88_current |
| Bytes / LF / CR | 22131 / 321 / 0 |
| SHA256 | 1dea064ab2582afb723b3c98e107fede6e6c2bfc41050428a7c56fb859be2304 |
| Git blob | 19f336a32c164bd16305d4a145018a537315cda4 |
| Author source pin | 9e3c4db3b879bb5690167c51f7c30336b57948de |
| Author freeze | 2026-10-09 09:04:51 UTC, as recorded in its separate freeze ledger |

The reviewer independently recomputed the subject's byte identities. All thirteen cached repository source objects in the author ledger were also independently hashed and matched to the actual complete recursive tree at the same pin; none was merely accepted on the author's hash assertion. Eleven mathematical/provenance source bodies were read in full as listed in Section 4. Own ENTRY was read only in the explicit ranges listed there; the peer333 ENTRY was identity-checked only in this review.

No ACT formula, proof step, repair or draft text was supplied by this reviewer before the frozen subject was delivered. The reviewer independently authored/coauthored the distinct BPC boundary-cost manuscript; that does not confer authorship in ACT, nor does any parent discussion of the BPC proof. Root's ACT assignment and source directions did not supply an ACT proof step according to the frozen author record. The review was performed after ACT freeze, with the entire frozen subject available.

Existing HLE, ARV, NBB, BMQ, P42 or other source reviews do not count as reviews of ACT. The reviewer's previous roles in other manuscripts do not create extra votes. Reading the P42 review provides attribution and source-adoption evidence, not an additional ACT or P42 vote. No author manuscript, earlier frozen object, peer file, repository path or remote ref was edited during this review.

## 2. Complete analytical reconstruction

### ACT-R01 — Original laws and normalization

ACT1–2 retain the positive full Gaussian, the original variance $V$, the convention $\delta=-\kappa_4/(2V^2)$ and $c_4=3-2\delta$. The generating pair is drawn with weight $w_aw_bG_0(a,b)/V$, and its first current has source $a\triangle b$ while the second is vacuum. The full ordinary record is generated without using the target pair. Therefore $P(d\beta,dx\,dy)=\mu(d\beta)\pi(dx\,dy)$ is an actual product statement, even though the subsequently derived comparison stops and densities depend on every target label.

The proper first-shift comparison has the four-point prior divided by $c_4V^2$, actual sources $(a\triangle b\triangle x\triangle y,\varnothing)$ and the same nominal $(a\triangle b,\varnothing)$ query rule. It is not a source law regenerated at a reached prefix. Physical repeated marks, empty traces and the original Gaussian normalization remain. In particular the full-record density later called $J$ cannot be pulled out of a target sum by invoking the product law.

### ACT-R02 — Common filtration, stopped likelihood and affinity

The joint two-color answer kernels in ACT3 are the actual HLE kernels. Given the four marks, the normalized proper density $Z$ starts at one and is a nonnegative martingale on the common stopped observation. The answer that reaches an allowed stop is retained; the target-separating query itself is not observed. The hierarchy $\nu_\epsilon\le\nu\le T\le\tau$ and the normalized lower stop are those of HLE.

Writing $M=\mathbf1_{A_0}\xi\sqrt Z$, conditional expectation against the original answer law gives
$E(M_{k+1}\mid\mathcal F_k)=M_k\sum_z\sqrt{p_k(z)q_k(z)}$.
The resulting decrement is precisely $M_kh_k$, with $0\le h_k\le1$. After the comparison stop, the genuine P record continues to its ordinary completion, while $M$ is held fixed and $h=0$. This preserves the displayed conditional identity in the enlarged filtration without extending Q through an invalid common observation.

ACT5 adopts HLE's actual stopped-density/UI passage and finite total mass. It does not follow by falsely treating a possibly unbounded stop as deterministic. The later compensator estimate needs the maximal moment below, not an expected query lifetime.

### ACT-R03 — The maximal moment and its initial assumption

For each fixed initial mark tuple, the maximal inequality for the normalized nonnegative likelihood yields
$P^U(\sup_k\sqrt Z_k>s)\le\min(1,s^{-2})$.
Integrating $p s^{p-1}$ gives
$1+p/(2-p)=2/(2-p)$ for $1<p<2$. Since $\mathbf1_{A_0}\xi$ is initially measurable, integration over the original mark prior gives exactly ACT8.

The restricted initial norm $B_{p,A_0}$ is a genuine hypothesis of the fixed-scale theorem. Uniformity across scales is not inferred. The last corollary explicitly retains the full HLE family and its original moment hypotheses; it is not a claim that a restricted moment alone replaces every premise used by HLE to select a late class.

### ACT-R04 — Predictability and finite-sum integrability

Set $a_k=M_kh_k$, $D_m=\sum_{k<m}a_k$ and $B_k=D_{k+1}^{p-1}$. Both $a_k$ and $D_{k+1}$ are $\mathcal F_k$-measurable. This is the crucial predictable indexing: the next compensator value already includes only the known row loss, not the next random answer.

For fixed $m$, $0\le D_m\le mM^*$, so $D_m^p$ is integrable by ACT8. Each product $B_kM_j$ appearing in the finite calculation is integrable by Hölder, since $D_{k+1}^{p-1}$ belongs to $L^{p/(p-1)}$ and $M_j\le M^*$ belongs to $L^p$. Conditional expectation in ACT10 is therefore justified with these unbounded but integrable predictable weights.

Convexity gives $D_{k+1}^p-D_k^p\le pD_{k+1}^{p-1}a_k$. Summation proves ACT9. There is no use of an unproved optional-stopping formula for a weighted terminal loss.

### ACT-R05 — Summation by parts and the compensator bound

The exact finite identity is
\[
\sum_{k<m}B_k(M_k-M_{k+1})
=B_0M_0+\sum_{k=1}^{m-1}(B_k-B_{k-1})M_k-B_{m-1}M_m .
\]
All coefficients in the middle sum are nonnegative. The terminal term is nonpositive and can be dropped in the upper direction. Replacing each remaining $M_k$ by $M^*$ makes the coefficients telescope to $B_{m-1}$, giving $M^*D_m^{p-1}$, exactly as in ACT11.

The conditional identity from ACT-R02 converts the expectation of the left side to the compensator expression. Hölder then gives
$\|D_m\|_p^p\le p\|M^*\|_p\|D_m\|_p^{p-1}$.
The zero-norm case is explicitly handled before division. Monotone convergence of $D_m^p$ proves ACT12 and the stated $K_p=p[2/(2-p)]^{1/p}$. No hidden uniform bound on $m$ or on the random lifetime is required. This is a correct elementary predictable-compensator proof; optimality or general probability novelty is not asserted.

### ACT-R06 — What the completed measure actually samples

ACT13 is a finite measure on the selected query index and the actual full original record. For a predictable $0\le g_k\le1$, its density before completion is the original affinity row loss $M_kh_kg_k$. Conditional on that prefix, the selected answer and all later ordinary queries use the original P conditional law. For a nonnegative full-record function, conditional expectation and Tonelli give precisely ACT13.

Projection to a predictable test recovers the old HLE measure, and projection to the complete marked record has density $J=\sum M_kh_kg_k$. The complete ordinary record and the targets reconstruct every prefix used in that sum. Thus $J$ is genuinely measurable in the stated complete-record coordinates, satisfies $0\le J\le D_\infty$ and inherits the ACT12 norm.

The alternative affinity-transition description is exact: under original prefix probability, the density of initial mass $\xi$ propagated by $\sqrt{pq}$ transitions is $\xi\prod\sqrt{q/p}=M_k$. Losing row mass before an answer and then using P completion yields the same measure. This is a construction of one specified completion, not an identity for arbitrary continuations.

### ACT-R07 — The OC measure is different

OC uses the actual nonnegative answered loss $L_k-L_{k+1}$ of the minimum-kernel density and its original-heavy residual answer kernel. Its completed density is pathwise bounded by $\mathbf1_{A_0}\xi$. ACT instead loses the affinity row mass before the selected answer and follows the entire original answer kernel.

Replacing an answered loss by its predictable expectation inside a future-dependent terminal test would generally be invalid. ACT does not perform that replacement: it defines a new completion whose predictable projection agrees with HLE. No pathwise bound $J\le\xi$ is claimed. The newly proved $L^p$ bound is what permits full-record tests. This distinction is mathematically substantive and resolves the specific interface stated in the introduction.

### ACT-R08 — Hölder transfer and threshold exponent

For $0\le Y\le1$ and conjugate exponent $p'=p/(p-1)$,
$\|Y\|_{p'}\le(E_PY)^{1/p'}$, because $Y^{p'}\le Y$. Combining this with ACT14 gives ACT15 with $r=1-1/p$.

Applying the same argument to $\mathbf1_{\{Y\ge u\}}$ and using $P(Y\ge u)\le\min(1,E_PY/u)$ proves ACT16. The threshold exponent is $u^{-r}$, not $u^{-1}$; obtaining it by indicator Hölder rather than by dividing ACT15 is correct. When $Y$ depends only on $\beta$, the expectation on the right is $E_\mu Y$, while all mark-dependent factors in $J$ remain inside the left integral. None of these finite measures is silently normalized to probability.

### ACT-R09 — The actual terminal core and padding source

SP was reread in full. Its original stopped cylinder law leaves two independent vacuum currents on the actual unqueried graph $H_\beta$ at ordinary nominal extinction. Its genuine independent padding on queried double-even edges has union-positive probability $\eta=\tanh(\beta_c)^2$. The padded queried component contains the exposed physical core, and every queried edge touches that core. Hence the original complete marked component is the double-vacuum cloud of the actual padded seed, including singleton marks and unqueried vacuum loops.

The component-deletion identity, exact graph equality after removing that cloud, and HP vacuum clearing give SP9. Adding HP's nonnegative prediction slack gives SP10:
$\delta=E_\mu\ell+E_\mu E_{\rm pad}\mathscr P/V+E_\mu E_{\rm pad}\mathscr S/V$.
This has the unchanged original pair law and denominator. HP's partition-ratio result is an adopted upstream theorem, not a new primary-paper audit in this review.

NQ's selected maximizer is a deterministic function of the terminal record and the free spin kernel, chosen before padding or fresh spin values. The actual padded observer always contains $A_\beta$. If the maximizer is outside the core, a selected double-even edge attaches it with probability $\eta$; if it is already in the core the same lower inequality holds automatically. Therefore padding-average prediction is at least $(1-\eta)P_\beta+\eta Q_\beta$. No union over all endpoints is needed.

### ACT-R10 — Terminal prediction budgets, collisions and bounds

Nested conditional-expectation projections give
$0\le b_\beta\le q_\beta\le V_{H_\beta}/V=1-\ell_\beta$.
Consequently $0\le f_\beta\le1$ and, additionally, $f_\beta\ge\ell_\beta+b_\beta$ and $f_\beta\ge\eta q_\beta$. Substituting the preceding padding lower bound into SP10 proves $E_\mu f\le\delta$, $E_\mu b\le\delta$ and $E_\mu q\le\min(1,\delta/\eta)$ as used in ACT18.

For $a=b$, the exposed core remains $\{a\}$ even when the trace is empty. The set $C_\beta=A_\beta\cup V(F_\beta)$ is therefore finite and nonempty. Observed isolated spins retain the exact $w_z^2$ contribution of SP11. Dropping those source terms would invalidate a full-source prediction statement; ACT retains them. These are free spin expectations on the record's graph, not conditional expectations of spins coupled to the sampled sourced currents.

### ACT-R11 — Fixed-graph DSS input and the first quadratic response

The official DSS arbitrary-field covariance comparison was checked directly at its primary source: arbitrary signed fields are allowed, and the comparison is entrywise against zero-field correlations. For nonnegative source coefficients it bounds $\operatorname{Var}(X\mid\sigma_B)$ by the free variance of the graph with $B$ removed, and hence by $V_H$. It is not a Loewner comparison for arbitrary signed coefficient vectors.

With $m=E_H(X\mid\sigma_B)$, $v=\operatorname{Var}_H(X\mid\sigma_B)$ and $d=V_H-v$, one has $d\ge0$, $Ed=Em^2=P_H(B)$ and
$E_H(X^2\mid\sigma_B)-V_H=m^2-d$. Thus its absolute first moment is at most $2P_H(B)$. Taking the stated maximum of individual expectations proves $U_\beta\le q_\beta$ and bounds every bounded boundary spin test. Division by any prefix source correlation has not occurred.

### ACT-R12 — The logarithmic second-moment bound

NQ's finite-graph proof was reconstructed. Entrywise DSS bounds the second derivative of the tilted log moment generating function of $X$ by $V_H$. Zero-field symmetry gives the centered subGaussian bound; conditional Jensen transfers it to $m$. Thus, for $Y=m^2/V_H$, $P(Y>s)\le2e^{-s/2}$ and $EY=x=P_H(B)/V_H$.

For $x>0$ take $a=2\log(2/x)$. Splitting the tail integral, with the low part charged by $aEY$, gives
$EY^2\le ax+\int_a^\infty(2s-a)P(Y>s)\,ds
\le x[6\log(2/x)+8]\le14x\log(e/x)$.
Also $Ed^2\le V_HP_H(B)$. The exact $m^2-d$ expression, its nonpositive cross term, and the rounded NQ constant yield the stated $16\chi(x)$ bound. The separate fourth-moment cap is $2V_H^2$. For $x=0$, both $m^2$ and $d$ vanish almost surely.

After dividing by $V^2$, write $v_0=V_H/V\le1$. The scaling inequality $v_0^2\chi(q/v_0)\le\chi(q)$ gives the recordwise expression in ACT20. Monotonicity and concavity of $\chi(s)=s\log(e/s)$ on $[0,1]$ then give the averaged bound at $u_\delta$. Maxima occur outside each individual spin expectation; the argument does not interchange them with a spinwise maximum.

### ACT-R13 — Composition constants and legal probes

Apply ACT15 to $f,b,q,U$ and $X_\beta/2$ separately. The last choice is legal because $X_\beta\le2$, and its original mean is at most $\min(1,8\chi(u_\delta))$. Restoring the factor two gives precisely the final line of ACT21. All other constants and powers match ACT18–20.

A $B_z$-measurable square-integrable probe satisfies $E(XO)=E(E(X\mid\sigma_{B_z})O)$. Cauchy–Schwarz proves ACT22. Allowing the choice of $z$ and the probe to read the completed record, selected index and four marks does not change this pointwise spin-kernel inequality. Oddness makes these the intended centered legal probes; the zero probe convention is harmless. A spin block with nonnegative coefficients multiplied by an even spin monomial remains odd when its support lies in $B_z$.

The bound does not cover arbitrary nonlinear observations on the entire active pool. For an even source set inside an allowed observer, the unnormalized quadratic covariance is bounded by $U_\beta$. This remains an upper estimate and supplies neither a positive capture nor payment for a source-normalized prefix covariance.

### ACT-R14 — The late completed mass and its future dependence

HLE36 and ARV18–19 were checked under their exact hypotheses: the same H/IP-H family, an actual sequence with $0<\delta_n\to0$, the original CR threshold, a fixed $p$, the required uniform initial moment and explicit positive original crossing mass. The lower mass is $3n_0/8-o(1)$. ARV's additional retained-variance deletion costs an $o(1)$ term under its own choices. Since $n_0\le3$, $\epsilon=n_0/12$ is an admissible lower threshold.

The completion preserves that total selected mass. Its discarded event $f_\beta\ge\delta_n^\zeta$ has original probability at most $\delta_n^{1-\zeta}$ by ACT18, and completed mass at most $K_pB_p\delta_n^{r(1-\zeta)}$ by ACT16. Subtraction gives ACT24, leaving the strict asymptotic surplus $n_0/8$ needed for the eventual $n_0/4$.

On the retained event, $\ell<\delta_n^\zeta$, $b<\delta_n^\zeta$ and $q<\eta^{-1}\delta_n^\zeta$. The assertion about $b$ uses $q\ge b$, already established in ACT-R10. The event is determined by the future completed record; ACT correctly declines to insert it as a predictable query mask or infer a new original-P hazard probability. No collapse sequence or positive crossing-mass premise is proved.

### ACT-R15 — Exact unpaid prefix response

NQ24's reinsertion identity was checked. On the next-deleted graph, reinserting one edge has normalized density $1+a(\sigma_u\sigma_v-\gamma)$. For two observables $F,G$, the covariance change is
$a\kappa_3(F,G,\sigma_u\sigma_v)-a^2\operatorname{Cov}(F,\sigma_u\sigma_v)\operatorname{Cov}(G,\sigma_u\sigma_v)$.
This follows by expanding both first moments and the product; the negative product term and the mixed third cumulant both remain.

Freezing a source $S$ at the earlier prefix and telescoping all genuine future deletions yields the expression recorded in ACT Section 6. The same prefix divisor $g_{H_k}(S)$ multiplies the terminal term and the whole future response. The variance telescope pays only one covariance factor in the product and does not control the mixed cumulant or inverse source. Target-dependent stopping/completion weights prevent an unrestricted bulk summation from silently eliminating these terms. ACT makes no claim to pay them.

### ACT-R16 — Actual limit order

ACT3–16 operate directly in the constructed critical law at fixed real $R$. First take deterministic horizons, prove the finite $L^p$ estimate, then use monotone convergence. The terminal mass identity separately uses HLE's established UI. No nonlocal full-current total-variation statement or finite expected query length is introduced.

For terminal spin quantities, NQ/SP first use the free law of each graph with its finite deleted edge set and finite observer, through genuine outer boxes. They then restore the absolutely summable full Gaussian at fixed $R$; uniform convergence of the spin series and conditional-expectation contraction justify the moments and prediction energies. The bounded normalized terminal scores can consequently be used in ACT15. Only the final conditional corollary subsequently changes $R$. Future threshold indicators are evaluated in that actual law, not passed through unspecified weak convergence.

### ACT-R17 — Deduplication and route boundaries

The accepted addition is the specific $L^p$ compensator/completion interface ACT9–16, followed by the same-law terminal composition ACT21–24. HLE's finite affinity mass, ARV's maximal estimate and prequery/stop linear loss, OC's answered-loss completion, and NQ/SP's terminal nonlinear budgets remain credited source results. The elementary compensator proof is not claimed as a novel general probability theorem.

DG's exact finite path examples concern general observed-core/deletion implications and do not disprove an actual NS averaged bridge. MPK excludes its particular common kernel between the stated spin tilts and the full marked P/Q output; it says nothing about arbitrary replacement input laws or erased marks. ACT13 constructs no forbidden common spin-to-record kernel.

RSO retains an actual residual-current connection factor and, in two specified second-source sectors, gives a Gaussian-origin-weighted logarithmic tiny-source tail. It does not integrate the inverse-source factor. SEP gives one source coefficient times one actual remaining potential under proper Q; its square-potential bound retains the scale factor $\lambda_R$. The stopped SC investigation preserves a signed bridge imbalance but leaves the gross-killing/inverse-source payment. ACT accurately states all three limitations without converting them into impossibility theorems.

No exhaustive priority search is claimed. The original pure-power amplitude, full real-mesh unique field law, non-Gaussian limit and full smoothness/OS/Möbius/SCT conjunction remain unpaid. The conditional automatic mixed-moment implication is preserved and is not misreported as a newly reopened integrability gap.

## 3. Disposition and correction history

Every theorem, finite calculation, completion-law claim, constant, passage and stated exclusion in ACT1–24 and Sections 1–7 was checked. **No required correction was found.** There was no author repair during this review, no silent replacement by another version, and no mathematical result inferred from a digest check. The accepted object remains exactly the frozen hash in Section 1.

Acceptance is conditional precisely where the manuscript is conditional: the fixed-scale $L^p$ statement assumes its stated initial moment; uniform estimates need a uniform moment; the positive late-mass corollary additionally assumes the complete same-family HLE hypotheses and crossing mass. This review does not discharge those hypotheses or the missing current-to-spin/prefix-response bridge. It supplies one complete independent review of ACT, not of all recursively cited ancestors.

## 4. Exact reading and source ledger

All repository paths below are relative to ACACIA0047/ising-model at the immutable pin 9e3c4db3b879bb5690167c51f7c30336b57948de. Prefix O means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2; P means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro; N means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4; T means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3. Identity verification used the actual complete pinned tree, not branch-head assumptions.

| Source and exact path | Git blob | Bytes / LF | Actual fresh reading and use |
| --- | --- | --- | --- |
| HLE, O/work/late-source-hellinger-energy.md | 8482d6bae9f1cc86594bcfed962887907de06da2 | 21925 / 437 | Entire main. Actual laws, stopping/UI, affinity and late-mass theorem; relevant passages analytically reconstructed. |
| ARV, O/work/affinity-retained-free-variance.md | 2b2a9a81a5c540c94777dbb73c55dce9f3d3ac06 | 21090 / 311 | Entire main. Maximal estimate, distinct linear graph-loss budget and same-HLE retained class. |
| NQ, P/work/ns-terminal-nonlinear-square-response.md | 07c53785be40b68f5c0e7ab7bebefcfcf5ce027b | 20626 / 233 | Entire main. Nonlinear padding, DSS response, all constants, actual passage and exact unpaid telescope. |
| P42 review, P/work/review-p42-terminal-square-response-and-transfer.md | a1831d37add3ccbe6c77b5b901487195e410a249 | 27012 / 173 | Entire review, including all 27 check groups. Source adoption/provenance, not another vote. |
| SP, P/work/single-stop-prediction-budget.md | 53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5 | 19713 / 278 | Entire main. Exact one-pair law, padding/cloud, SP10, isolated spins and fixed-record/full-source limits. |
| OC, P/work/ns-original-completion-energy-audit.md | 79f2f14400cfec18b23600f6f494dfbbf6b2b015 | 16855 / 245 | Entire main. Actual answered-loss density, residual answer kernel, P continuation and target flags. |
| DG, P/work/observed-core-deletion-transfer-guard.md | e859852d8175e0c43aee1d3bee0146b6330f86c0 | 9572 / 129 | Entire main. Finite general-transfer examples and exact non-NS scope; not an ACT upper-bound premise. |
| MPK, N/work/marked-prefix-kernel-obstruction-batch35.md | 61a1b66cc9d27697a206a0b410f155bedbfa8d6c | 15527 / 154 | Entire main. Exact input tilts, full retained labels and bounded-kernel obstruction scope. |
| RSO, N/work/retained-source-root-occupation-batch35.md | a162cd2f4c9b28afe3e8dc1f5377851095c7febb | 23029 / 211 | Entire main. Source sectors, actual connection factor, logarithmic tail and nonintegrated inverse-source remainder. |
| SEP, T/work/source-endpoint-payment-for-actual-remaining-graph-queries.md | cde4fb67224797b1b662b7d886634baee90afbc8 | 11296 / 127 | Entire main. Endpoint estimate, genuine remaining potential/Q law and retained square-potential factor. |
| SC, O/input/batch87-stopped-original-current.md | 065bc5c6933967a7897903e2b379f383dcc54d8a | 7610 / 114 | Entire note. Its body retains the historical batch85 authorship/date while its published intake path is batch87; no identity conflation. |
| Own ENTRY, O/ENTRY.md | e431d8b613f38c0c8827c39f5d0b446830d1bd4d | 246588 / 1554 | Complete current batch87 and preceding batch86/85 sections, original-goal and final instructions; historical archive not freshly fully read. Navigation only. |
| Peer333 ENTRY, T/ENTRY.md | 983cd8d13afdb6cbf3b743d7790b4faf996007dc | 125905 / 340 | Local bytes matched to actual pinned tree. Metadata only in this review; no theorem adopted from its status labels. |

The root AGENTS.md was read at this same pin, blob a25aef365903faa0f4faed1f8b6255385620b25d. AGENTS2 was not read. Combined output that truncated part of a source was followed by complementary untruncated reads; no truncated output is counted as a complete source reading.

Fresh primary-source scope: [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1 statement, Corollary 1.3 with equation (1.4), its two proofs in Section 3 through the conclusion of that corollary, and Remark 1.4 were checked. The corollary follows by a symmetric field derivative, or by conditioning on the target spin and using the theorem's field comparison. Selected surrounding proof paragraphs were read, but this review does **not** claim a fresh complete reading of the full primary proof of Theorem 1.1. NQ's adopted DSS comparison, rather than a fresh full primary-paper audit, is the source depth used for ACT. No mixed-field ray monotonicity is inferred.

HP, the full NS/KS and critical-current construction ancestry, HLE's CED/FQD ancestors, and the recursive sources/reviews of MPK, RSO and SEP were not freshly fully reread for this ACT review. Their already attributed results are used only at the source depth and scope explicitly stated above. The author source/freeze records were read for identities and role boundaries; they do not substitute for the review's own proof reading or metadata comparisons.

## 5. Execution record

Mathematical simulation, numerical experiment, graph/current enumeration, symbolic algebra, proof assistant, formal checker and old-checker execution: **0**. All mathematical checks above were analytical. Python was used only through uv run --no-project python to obtain UTF-8 byte counts, LF/CR and cryptographic/Git blob identities. These metadata operations bind the review subject and sources; they prove no mathematical assertion.

Only this new review file and review-side metadata may be written. No remote object, ref, Forum entry or external recipient message was changed. The original problem remains OPEN after this accepted conditional advance.
