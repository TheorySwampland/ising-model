# B38 / FCR38 — complete independent review of the finite-cavity coefficient and combined source charge

Reviewer: **/root/native_response_continuation**. Unit **Ising 3.3.10**. Date **2026-10-12 UTC**. Verdict: **scoped PASS; zero mathematical R1** for the exact mathematical freeze identified below. This is the sole complete noncontributor B38 review. The original Ising conformal-limit target remains **OPEN**.

## 1. Review object, independence and meaning of the verdict

The object is the entire [finite-cavity-first-order.md](../work/finite-cavity-first-order.md), including FCR1–23, all unnumbered definitions and proofs, and the source/adoption paragraphs. Its frozen identity is **33,499 bytes / 392 LF**, Git blob **4dbf483ba71e74554e0f2f65f88a6fa68dd7e19f**, SHA256 **74f8d08937925690e8b98c6f1bd886fc0cb75d5b86fd6d451f5c93c7f8837b20**. The work/finite-cavity-first-order-b38-initial-freeze.md mirror is byte-identical.

The B38 contributors are **/root** and **/root/protected_patterns_continuation**. I first received this candidate after its complete freeze; I received no B38 formation proof, supplied no B38 argument or repair, and did not edit the candidate. I did coauthor the earlier CWC37 source. That historical source role is disclosed: this review is independent of B38 formation, not blind to the research program or an additional independent review of CWC37. My prior B36 reviewer role and B37 author reception add no B38 votes. No B39 formation or candidate was read.

I independently reconstructed the marked-cloud argument, the entrance-law positivity construction, the finite-box Poisson and limit arguments, the combined Ising algebra and the physical exhaustion. I tested the likely failure points specified below, including the dependence of the random box on the unmarked cloud, boundary-event monotonicity, infinite trajectory intensity, graph-dependent sources and the placement of the minimum and liminf. I found no mathematical revision request. This review does not promise novelty, numerical constants, a small conditional FK budget, or a solution of the original problem.

The mathematical assessment was complete before the actual clock **22:34:18 UTC**. Final review readback, artifact identities and unchanged-freeze checks are separately recorded in the review handoff. An author's or root's later reception of this review must be an actual complete reading; it is not asserted in this artifact.

## 2. Complete coverage and the exact local records

The entire candidate was actually read in LF **1–130 / 131–260 / 261–392**. A further complete reconstruction reread covered **1–110 / 111–250 / 251–392**. These are readings of one candidate, not two reviews. All displays counted here were untruncated.

| Candidate material | Independent assessment below |
| --- | --- |
| FCR1 and the primary hypotheses; FCR6–7 | Section 3 |
| FCR2–5 and the unmarked-cloud measurability argument | Section 4 |
| FCR8–11 and both halves of the entrance law | Section 5 |
| FCR12–16, finite-box events and the coefficient limit | Section 6 |
| FCR17 and the unnumbered finite trace-rate formula | Section 7 |
| All of Section 6.1, including the actual conditional laws | Section 8 |
| FCR18–21, source monotonicity and obstacle selections | Section 9 |
| FCR22–23, the full-source definitions and ORM limit order | Section 10 |
| All source statements, contribution and adoption boundaries | Sections 1, 11–12 |

The complete batch38-fcr-source-record.json was actually read in LF **1–170 / 171–446**: **20,341 B / 446 LF**, blob **8cf6d2026527c6da2322b8a0eeefb6164ee1113e**, SHA256 **5e4626d16645e08d2c800af6cdcddeb9375f7e012df536ec15ad4c1a93ffacbb**. The complete batch38-fcr-initial-freeze.json was actually read in LF **1–97**: **5,888 B / 97 LF**, blob **2d4585d16bc2aba3511f0b1867edf4992af3a492**, SHA256 **68672f5dfca884fc9cd9c58c5060dace91d2c5fd0b853d775d67e8387124dfd7**.

The two B38 formation scratch bodies referenced there were not separately read by me. Their source-record identities and attributed author readings were received; I do not adopt those readings as my own. No proof is left to those scratch bodies: the candidate itself supplies the operative arguments reviewed here.

## 3. Normalization and the existing regularity input — FCR1, FCR6–7

The factor six is correct. A visit contributes mean holding time \(1/6\) for the walk with six rate-one outgoing edges. Hence \(g=G_{\rm srw}/6\), equilibrium capacity and trajectory intensity multiply by six, and the native level \(u\) is standard interlacement level \(6u\). In particular
\[
\nu_g(W_{\{0\}}^*)=\operatorname{cap}_g\{0\}=a=\gamma^{-1},
\qquad P(0\in\mathcal O^u)=1-e^{-au},
\qquad q(u)=\theta_0(6u).
\]
This preserves the actual avoidance law, with neither the Ising two-point function nor a differently normalized random walk substituted for \(g\).

The primary DRS input was checked at the actual three-dimensional, sufficiently small standard level and sup-norm boxes. Theorem 1.1 (1.2) concerns intersection with a genuine infinite vacant component; Corollary 1.2 (1.4) controls the diameter of a finite vacant component. Both are uniform in a fixed small-level interval. These are imported primary theorems, not new B38 percolation proofs. Their precise fresh read scope is in Section 11.

The actual Sznitman equation (39), in the official arXiv v2 Section 1, supplies
\[
\left|\theta_0'(v)-\frac{\theta_0(v+h)-\theta_0(v)}h\right|
\le C_\beta\sqrt h
\]
on its stated small interval, including \(v=0\). Choosing a fixed \(0<\beta<\widehat v\) is legitimate, and the candidate only needs \(v=0,h=6u\). Multiplication by \(h\), \(\theta_0(0)=0\), and FCR1 give \(q(u)=6\theta_0'(0)u+O(u^{3/2})\). Thus FCR6 uses an existing quantitative estimate, not merely an unjustified Taylor expansion of an arbitrary \(C^1\) function.

The occupied and finite-vacant events are disjoint and exhaust nonmembership in an infinite vacant component. Subtracting \(1-e^{-au}=au+O(u^2)\) therefore yields FCR7 with the same \(O(u^{3/2})\) remainder. It proves only \(\kappa_f\ge0\) at this point; strict positivity must, and does, come from Section 4 of the candidate.

## 4. Random-box marking and the dependent count — FCR2–5

I checked the order of sampling, which is essential here. First sample the unmarked cloud at the fixed positive level \(u_0\). Its boxes have finite trajectory intensity and exhaust trajectory space; thus the cloud is countable and locally finite in exactly the required sense. The infinite-component set, the radius \(D\), and the list of the \(N_D\) atoms visiting \(Q_D\) are functions of this unmarked cloud. Only then attach independent uniform level marks. Conditioning on the entire unmarked cloud consequently leaves independent marks on that random finite list. There is no assertion that \(D\) is independent of \(N_n\), or that the occupied vertices undergo iid thinning.

The primary infinite-component estimate makes \(D<\infty\) almost surely and gives its stretched-exponential tail. Its measurability follows by expressing infinite membership through countably many finite connection events. The equilibrium identity and \(g(x,y)\ge c/n\) on \(Q_n^2\) give \(\operatorname{cap}_gQ_n\le Cn\); the diagonal causes no exception to this lower bound after changing the constant for \(n\ge1\). Therefore the Poisson mean and second moment have the claimed orders.

On \(2^{k-1}<D\le2^k\), monotonicity of the visit counts gives \(N_D\le N_{2^k}\). Cauchy–Schwarz, without any independence, then bounds the expectation on this event by
\[
(\lambda_{2^k}+\lambda_{2^k}^{\,2})^{1/2}
P(D>2^{k-1})^{1/2}.
\]
Summation gives FCR4. Its side observation about a polynomial tail exponent greater than two is also correct: the dyadic summand is then bounded by a constant times \(2^{k(1-p/2)}\).

If the relevant \(N_D\) marks all exceed \(u\), the whole connected box is vacant at level \(u\), contains the origin, and meets an infinite component that was already vacant at \(u_0\). This proves the needed event inclusion. Conditional on the cloud the complement has probability \(1-(1-u/u_0)^{N_D}\), bounded by \((u/u_0)N_D\). Taking expectations proves FCR5. The argument uses neither stopping-time independence nor a mean random radius in place of the actual radius.

## 5. Positive intensity from a genuine two-sided trajectory — FCR8–11

The trajectory event \(\mathcal A\) is measurable on the shift quotient: it requires finitely many specified visits and avoidance of one vertex, all shift-invariant countable-coordinate conditions. It is contained in the finite-intensity class of trajectories hitting \(b=e_1\), so \(0\le\rho\le a\) before positivity is considered.

I checked positivity using the actual singleton entrance law from DRS (2.12)–(2.13). Its reversed past avoids a further return to \(b\), while its forward path is an independent ordinary walk from \(b\), with a strictly positive equilibrium prefactor. In the past, the prescribed path \(b,2e_1,\ldots,Me_1\) avoids \(0\) and avoids \(b\) after departure. From its endpoint, the stated two-target hitting bound tends to zero. This gives a positive event before conditioning and hence after division by the positive no-return probability.

The forward punctured-lattice path is legal. For nonopposite neighbors the two-edge detour through \(x+y\) avoids zero; for opposite neighbors the four-edge detour using a perpendicular coordinate vector does so. Removing a return \(x,0,x\) is also legitimate. These operations establish the needed connectivity and permit all six neighbors to be visited before reaching a far endpoint. Subsequent avoidance of the origin has positive probability. Repeated visits elsewhere and forward returns to \(b\) are allowed by the entrance law. Combining the two independent halves gives positive mass supported on \(\mathcal A\), so \(0<\rho\le a\).

The Poisson categories \(\mathcal A\) and \(W_{\{0\}}^*\) are disjoint; their finite counts really are independent. A trajectory from the former occupies all six neighbors while every trajectory avoids the origin on the event that the latter count is zero. This gives an actual singleton vacant cavity and proves
\[
f(u)\ge e^{-au}(1-e^{-\rho u})\quad (u\ge0).
\]
Dividing by \(u\) and using FCR7 yields \(\kappa_f\ge\rho>0\). The proof does not use interlacement vertex finite energy, independent neighbor occupancy, or a modified obstacle law. This is positivity of a geometric first-order coefficient; no Ising response lower bound follows from it.

## 6. Finite-box expansion and identification of the coefficient — FCR12–16

The internal boundary convention is consistent. A path from the origin to a larger boundary first meets every smaller boundary, and a connection to \(\partial Q_L\) can be stopped at its first such visit. This validates both finite-trace measurability and monotonicity of \(\mathcal D_L\). If the origin is absent, every disconnection event occurs, exactly as required to include the occupied coefficient.

For each fixed finite \(L\), zero trajectories through \(Q_L\) cannot disconnect the origin. Conditioning on exactly one trajectory gives precisely the normalized restricted intensity used in the candidate. Thus the one-trajectory contribution is \(u\kappa_L e^{-uC_L}\). The remainder is nonnegative and at most the probability of at least two trajectories. The factorial-moment bound \(P(N\ge2)\le E[N(N-1)]/2=(uC_L)^2/2\), together with \(\kappa_L\le C_L\), proves the stated \(3u^2C_L^2/2\) error for all \(u\ge0\).

The difference \(q(u)-q_L(u)\) consists of a finite vacant component that reaches distance \(L\), so the uniform DRS finite-cluster bound gives FCR14 in the indicated fixed small-level range. An infinite locally finite connected component reaches arbitrarily large boxes. Conversely, reaching every boundary gives infinitely many vertices in the origin's component. It follows that \(\bigcup_L\mathcal D_L\) is exactly the single-trajectory event in FCR15, not a finite-window surrogate for it.

I independently verified the limit order. First keep \(L\) fixed, use FCR13 and \(q\ge q_L\), and then apply the marking bound to obtain the finite uniform bound on \(\kappa_L\). Only after this step take \(L=L(u)\). The specified logarithmic choice has \(uL(u)^2\to0\) and \(u^{-1}e^{-cL(u)^\eta}\le u^2\). Hence \(q(u)/u-\kappa_{L(u)}\to0\), and monotonicity of \(\kappa_L\) identifies the limit. This argument indeed establishes first-order existence from marking and the DRS estimates before using the old \(C^1\) theorem.

Continuity of a measure from below is valid for these increasing measurable sets; it does not require the whole trajectory space to have finite intensity. Finiteness of this particular union has already been established by the uniform bound on \(\kappa_L\). Comparison with FCR6 identifies its intensity with \(6\theta_0'(0)\). The hit-origin class is a subset of every \(\mathcal D_L\) and has exactly intensity \(a\). Removing it as a disjoint class proves FCR16, including arbitrarily large finite cavities without an assumed deterministic cutoff.

## 7. Quantitative truncation and the finite capacity formula — FCR17

Combining the three errors gives, with constants uniform for sufficiently small \(u\),
\[
0\le\kappa-\kappa_L
\le C\sqrt u+CuL^2+C u^{-1}e^{-cL^\eta}.
\]
For \(u=e^{-(2c/3)L^\eta}\), the first and third terms have order \(e^{-(c/3)L^\eta}\), while the polynomial factor in the middle term is absorbed by its extra exponential decay. This proves the claimed stretched-exponential estimate for all large \(L\); enlargement of its constant handles the finitely many remaining integers. The equality of the total and finite-vacant truncation errors is exact because the subtracted hit-origin intensity is the same \(a\) at every \(L\).

The unnumbered trace formula was checked directly against ORM7. For a nonempty finite trace \(T\subset Q_L\), avoidance inclusion–exclusion gives
\[
P(\mathcal O^u\cap Q_L=T)
=\sum_{B\subseteq T}(-1)^{|B|}
e^{-u\operatorname{cap}_g((Q_L\setminus T)\cup B)}.
\]
The constant term vanishes and the derivative at zero is exactly the displayed negative capacity sum. Independently, the single-trajectory Poisson decomposition identifies that derivative with the nonnegative intensity of the trace class. Summing the finitely many disconnecting traces gives \(\kappa_L\); restricting to traces avoiding zero removes exactly the class of intensity \(a\). No numerical enumeration or interchange of infinite sums and derivatives is being claimed.

## 8. Imported CWC quantities are genuine conditional FK quantities

The operative CWC proof was assessed at its exact unchanged mathematical version, with the source reading details in Section 11. Its graph retains all vertices after deleting the finite edge set \(K\); the later source mask removes deleted endpoints. This distinction is preserved in B38. The actual full FK marginal on the retained edges has density \(D_K/(\phi_HD_K)\), obtained from the full vacuum weights. Neither an unweighted parity label nor a raw deterministic wiring replaces it.

Feasibility is existence of a finite \(H\)-edge repair. The deterministic finite plaquette set in CWC repairs all feasible labels, so its all-open event has probability at least \(t^{|P(K)|}>0\). Infeasible parity events vanish; all coefficients are positive. Thus \(D_K\le d_K\), and saturation \(\mathsf J_K=\{D_K=d_K\}\) is an increasing event containing the all-open event and with positive probability. The marginal density is constant on both events. Infinite-path measurability and the fixed-\(K\) free-volume passage were proved in the source; they are not replaced by a hypothetical conditioning on infinitely many open edges.

For each increasing connection indicator, FK association with either conditioning event gives a nonnegative conditional-kernel increment. The sums against \(r_xr_y\) therefore increase under nonnegative source enlargement. Taking the minimum of the two increasing nonnegative functions preserves that order. The sums and expectations are bounded by \(\|r\|_1^2\), and both denominators are positive. No ordering between the two conditional laws is asserted or needed.

For endpoints in one deterministic \(H\) component, the source proof combines feasible-parity saturation with the actual full FK law: on either conditioning event restoration cannot create a new such connection. Full-law association and the constant marginal density then give the stated same-component upper bound. This is the imported CWC19 conclusion used by FCR19. It is not a claim about arbitrary multi-component sources without an additional fee. The case \(K=\varnothing\) and the zero-source case are consistent.

## 9. Combining the removed source and finite components — FCR18–21

For a finite vertex deletion, the complement of a sufficiently large box is connected and unchanged. Every infinite retained component reaches it, which proves uniqueness of the deterministic infinite component needed for \(w_\infty\). The set of deleted vertices is isolated in the spanning retained graph, and \(z=w1_{O'^c}\) removes their source. Hence \(0\le w_\infty\le z\le w\), and \(b=w-w_\infty\) charges the deleted part and all retained finite components once.

At each fixed obstacle, nonnegative Ising kernels and the exact quadratic expansion give
\[
\begin{split}
V-G_H(z,z)
&\le G_E(w_\infty,w_\infty)-G_H(w_\infty,w_\infty)
 +2G_E(b,w)-G_E(b,b)\\
&\le C_K^*(w_\infty)+2G_E(b,w)
\le C_K^*(z)+2G_E(b,w).
\end{split}
\]
The first source lies in one deterministic component, as required by CWC19; if it vanishes the comparison is trivial. The final source enlargement uses Section 8 with the graph fixed. The omitted term is nonnegative with a minus sign, so the direction is correct. Original ferromagnetic domain monotonicity gives the nonnegative loss on the other side. All quantities remain those of the same original Ising coupling and variance normalization.

If \(O'\subseteq\mathcal O^u\), any full vacant infinite component survives the partial deletion and lies in its unique infinite component. This is a pointwise inclusion for every vertex, even when the finite selection depends on the entire obstacle field. Translation invariance of the full obstacle therefore bounds its failure probability by \(q(u)\). Since \(w\) is deterministic and nonnegative, Tonelli gives
\[
E[2G_E(b,w)]
\le 2q(u)\sum_xw_x(G_Ew)(x)=2q(u)V.
\]
There is no independence assumption involving the source coefficients \(1_{\{x\notin C_\infty(O')\}}\). The deterministic outer source and the original full variance make this exactly source-uniform. Adding a separate occupied-endpoint fee here would double-charge part of \(b\); the candidate correctly does not do that.

The allowed random finite selection is measurable before the quenched FK sample. Finite lattice subsets form a countable family, and each associated bounded conditional kernel has a positive denominator. This suffices for the stated obstacle average. An FK-adaptive obstacle selection is outside the theorem. The minimum of the two conditional increments remains pointwise before averaging, proving FCR21 in its full stated finite-selection scope.

## 10. Physical exhaustion, the response measure and the real scale — FCR22–23

I freshly read the complete ORM source and rebuilt its operative induced-domain estimate. For every deterministic induced domain \(D\), its finite heat-bath coupling bounds a two-spin discrepancy by \(2[m_N(x)+m_N(y)]\). GKS bounds the relevant plus magnetizations by those in the original full box. Summing the resulting kernel bound and the source tail gives exactly
\[
E_N(w)=2\|w\|_1\sum_{x\notin Q_N}w_x
 +4\|w\|_1\sum_{x\in Q_N}w_xm_N(x)\longrightarrow0.
\]
The last limit uses the original critical zero-magnetization input and deterministic summability, with no quantitative magnetization rate. It is uniform over all induced \(D\), not merely over nested deterministic deletion patterns.

For \(D_N=(\mathcal O^u\cap Q_N)^c\) and \(D=(\mathcal O^u)^c\), the equality of their intersections with \(Q_N\), plus domain monotonicity, gives \(0\le V_w(D_N)-V_w(D)\le E_N(w)\) pointwise. Thus the physical variances converge at each fixed \(w,u\) and under the obstacle expectation. The conditional increments need not converge or be monotone. Taking a scalar liminf of their already annealed pointwise minima yields the candidate's \(\mathfrak W_w(u)\). Neither a liminf/expectation exchange nor a minimum/expectation exchange occurs.

The definitions of \(A_w,\mathcal H_w,\mathcal I_w\) retain the ordered pairs, the diagonal singleton capacity \(a\), and the original full \(V_w\). ORM's finite union-generator identity and subsequent fixed-source passage supply the nonnegative cumulative retained-response measure and \(0\le\mathcal I_w/V_w\le1-A_w\). The imported cumulative function is continuous and nondecreasing; the candidate does not assume an infinite-volume pointwise response density or absolute continuity. Together with FCR21 this proves FCR22.

FCR23 has the correct coefficient \(2\kappa=12\theta_0'(0)\). Because the fee estimate is uniform in every deterministic nonnegative summable source, it applies to the unchanged Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\) for every real \(R\), with \(u_R=\alpha/R\). The resulting error is \(12\theta_0'(0)\alpha/R+O_\alpha(R^{-3/2})\) in the original variance normalization. The physical cutoff is already removed at fixed \(R,u,w\); there is no inferred simultaneous cutoff rate or integer-only scale restriction.

## 11. Actual source depths, versions and later publication evidence

The following are my own readings. They do not inherit a contributor's source ledger or another reviewer's vote.

| Source | Actual reviewer reading and adoption boundary |
| --- | --- |
| DRS, [arXiv:1206.6635v3](https://arxiv.org/pdf/1206.6635v3), 38-page primary paper | Fresh successful web displays covered LF **0–405 / 266–782**, including the full Theorem 1.1 and Corollary 1.2 and complete Sections 2.1–2.3. The operative entrance product, trajectory measure, Green/equilibrium conventions and marked process were read. The whole later renormalization proof was not audited. |
| Sznitman, [arXiv:1910.04737v2](https://arxiv.org/pdf/1910.04737v2), 20-page primary paper | Fresh successful displays covered LF **0–563 / 382–1072 / 884–1539**. These contain the definitions and Theorem 1, and the entire Section 1, LF **378–1386**, including Lemmas 1–2, Proposition 1, equation (39) at LF **852–882**, and its proof. Later variational proofs are not an input. |
| [ORM27 at 4903a290](https://github.com/TheorySwampland/ising-model/blob/4903a290a54b0547c9d31fc6ddbceeede021ccf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md) | Fresh complete local read **1–135 / 136–255**; **22,312 B / 255 LF**, blob **70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c**, SHA256 **a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137**. Finite trace rates, the uniform domain bound and cumulative response were rebuilt. No fresh whole separate ORM review or ancestor chain is claimed. |
| [CWC37 at 9a4e2c1e](https://github.com/TheorySwampland/ising-model/blob/9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conditional-wiring-cavity-bound.md) | I historically coauthored and actually read the full initial **455 LF**, **1–160 / 161–320 / 321–455**, before its freeze. In B38 I freshly read the canonical operative LF **60–221**, the full **49-LF** status diff and the exact new canonical paragraphs **3/445**; reversing the two status changes reproduces the original full bytes exactly. This is not labeled a new whole-canonical 455-LF reread or an independent CWC review. |

The primary web text coordinates are retrieval coordinates, not raw PDF hashes. The successful DRS header identifies v3 dated 30 October 2013; the successful C1 header identifies v2 dated 26 August 2020. The initial ETH C1 metadata response was followed by two failed body requests, one 503 and one Internal Error. I used the official arXiv v2 text for the actual complete operative proof reading. I do not claim a successful ETH body read or byte equality between the two hosts. This was a public-paper retrieval issue, not a GitHub plugin/cache failure.

The CWC original mathematical identity is **42,811 B / 455 LF**, blob **e0ec8d3fa53dc8a41b3757a34232bf7fb0065af9**, SHA256 **7f7c63d844d984bf1a1dc62be32c002653b44d372bf3b6c5de77daa70ba85e29**. Its current canonical identity is **43,498 B / 455 LF**, blob **771c76d6a98d8cf99730c0db1e72f7b01924a608**, SHA256 **0105854b440f03df34c63305c292349c47b19a1900a4cf6c1ea086ae431d088d**. The fully read reversible status record is **3,894 B / 49 LF**, blob **9403ba42a69b20007b14cef74eb33a30ea119c93**, SHA256 **9d39388807fb652c06a3e7160f6e903656656a337c0dcd03ff21227389659bd1**. My historical complete CWC review reception is an author reception of its one independent vote, not another vote.

I also actually received and completely read the later output/publication-batch-37.json, **16 LF**, by **22:29:20 UTC**: **712 B**, blob **4da9cfa6cf3f5d09071df8a58436cc9c18953bbb**, SHA256 **087a3589804cfe24656780276d2223f608c10058febc7db314a339d1f140036b**. It records root's actual commit **9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26**, parent **b8cbfc36d31b0a551570f10b459fee0027ed3ecc**, commit time **22:28:08Z**, and exact remote readback **22:28:15 UTC**. I verified the local receipt and source identities; I did not perform another remote publication audit. This later source pin is now received for B38. The earlier publication-pending statements in the untouched B38 formation freeze remain historically accurate.

For ORM's critical zero-magnetization premise, I retain my prior direct primary statement/applicability reading from B37 and freshly read the complete local operative proof here; I do not claim a new complete ADS paper audit. The earlier peer GR/LP/QF proofs were part of my prior CWC source work, not newly audited for B38. Reading a source's bibliographic table does not turn every ancestor or its reviews into a fresh direct reading. The author and root readings recorded in the B38 source JSON remain attributed to them.

## 12. Accepted scope, remaining gap and review boundary

**Scoped PASS, zero mathematical R1.** FCR1–23 and all unnumbered operative arguments are valid under the stated ordinary interlacement, original Ising, primary percolation/regularity and critical zero-magnetization premises. The proof establishes the positive finite-cavity coefficient, its actual single-trajectory representation, a controlled finite-box approximation, and the source-uniform combined \(2q(u)\) charge. It correctly distinguishes the old primary regularity and percolation results from the deductions made in this manuscript.

The accepted limitations are substantive:

- Strict positivity of \(\kappa_f\) does not prove a positive retained Ising response. An upper-bound fee cannot supply a response lower bound.
- The conditional FK quantity \(\mathfrak W_w(u)\) remains unestimated. Its vanishing, positivity, scale-uniform behavior or comparison with a raw matching certificate is not proved.
- The result uses the actual ordinary trajectory obstacle with native level \(u\). It does not extend the first-order statements to arbitrary fractional, iid or synthetic obstacles.
- The source is deterministic, nonnegative and summable; the original full variance is retained. The finite obstacle is selected before fresh FK. Signed or FK-adaptive variants are outside the theorem.
- The infinite physical limit is proved at fixed source and level. The proof creates no infinite all-open conditional law, no conditional-cutoff convergence, no response density, and no common rate \(N(R)\).
- No new Binder exponent, positive native capacity, non-Gaussian scaling limit, conformal covariance, OS reconstruction or all-real-mesh field convergence follows. The original target is **OPEN**.

Only this review and its scratch handoff were written by me. The main, mirror, source and initial-freeze records remain unchanged; no navigation, other unit, remote file or forum content was edited. Full mathematical review, source reception, identity checks and final readback count as one complete independent B38 vote. Subsequent author/root receptions, status edits, navigation integration and publication add zero independent votes and remain separate actions.
