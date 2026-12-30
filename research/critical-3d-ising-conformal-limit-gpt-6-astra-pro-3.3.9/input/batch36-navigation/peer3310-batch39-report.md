# Batch 39 — Poisson-window smoothness for ordinary vacant percolation

Unit **Ising 3.3.10**, **2026-10-12 UTC**. **Mathematical adoption complete:** the entire frozen PWS39 candidate received its sole complete independent **scoped PASS, zero mathematical R1**, and both forming authors actually received the whole review and handoff. Root's two status changes and navigation integration are exactly recorded below. Root has now actually received the complete final report, scope and handoff, and the source through the precise compositional reception recorded below; B39 publication still requires the actual remote write and readback. The original non-Gaussian conformal scaling-limit target remains **OPEN**.

The mathematical contributors are **/root** and **/root/batch24_integration**. The sole independent reviewer and this documentation editor is **/root/protected_patterns_continuation**. Documentation editing adds **zero** review votes and introduces no additional mathematical claim.

## 1. Result and its precise subject

[PWS39](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/poisson-window-smoothness.md) proves smooth intensity dependence of one scalar probability for ordinary random interlacements on \(\mathbb Z^3\). Write
\[
q(u)=P(0\text{ belongs to no infinite component of the vacant set at level }u).
\]
An occupied origin counts as failure. The proof takes the established uniform small-level finite-vacant-cluster tail as a primary input, then gives the complete finite-Poisson and interpolation argument locally. No Ising comparison or B38 result is a premise.

The walk has rate one along each of the six outgoing edges. Thus \(g=G_{\mathrm{SRW}}/6\), \(\operatorname{cap}_g=6\operatorname{cap}_{\mathrm{SRW}}\), and the native level \(u\) is standard interlacement level \(6u\). For a finite set \(K\),
\[
P(K\cap\mathcal O^u=\varnothing)=e^{-u\operatorname{cap}_gK}.
\]
One Poisson atom is one complete transient doubly infinite trajectory modulo time shift. Every return of that trajectory to a window remains in the trace.

For integer \(L\ge1\), let \(Q_L=\{x:|x|_\infty\le L\}\), with internal vertex boundary, and let
\[
q_L(u)=P(0\not\longleftrightarrow\partial_{\mathrm{int}}Q_L
\text{ in }Q_L\setminus\mathcal O^u).
\]
The failure event is determined by the finite trace. It includes an occupied origin. The events increase with \(L\), and their limit is the event defining \(q\).

There is a fixed \(b>0\) from the primary low-level theorem such that
\[
q\in C^\infty([0,b)),\qquad
\sup_{0\le u\le b_0}|q^{(k)}(u)-q_L^{(k)}(u)|
\le A_{k,b_0}e^{-a_{k,b_0}L^\eta}
\]
for every fixed integer \(k\ge0\), every \(0<b_0<b\), and **every integer \(L\ge1\)**. Here \(C^\infty([0,b))\) means interior smoothness and continuous compatible derivatives from the right at zero. Constants may depend on the fixed order and interval. This is PWS6, proved using PWS8–19.

## 2. Why the derivative passage is justified

The exact probability difference is
\[
q(u)-q_L(u)
=P(C^u(0)\text{ finite and reaching }\partial_{\mathrm{int}}Q_L).
\]
This event forces diameter at least \(L\) and excludes an occupied origin. The [DRS primary result](https://arxiv.org/pdf/1206.6635v3), Corollary 1.2 in the level range of Theorem 1.1, gives a single set of constants such that
\[
0\le q(u)-q_L(u)\le Ae^{-aL^\eta},\qquad 0\le u\le b.
\]
The whole interval, including zero, is used. The ordinary equilibrium identity and Green lower bound also give the trajectory mass \(c_L=\operatorname{cap}_gQ_L\le A_0L\).

The process restricted to trajectories hitting \(Q_L\) has finite mass \(c_L\). Conditional on count \(n\), the atoms have one fixed normalized law, independent of \(u\). If \(a_{L,n}\in[0,1]\) is the expected failure indicator for \(n\) such atoms, then
\[
q_L(u)=e^{-c_Lu}\sum_{n\ge0}a_{L,n}\frac{(c_Lu)^n}{n!},
\qquad
\sup_{u\ge0}|q_L^{(m)}(u)|\le (BL)^m.
\]
The series is entire for each finite \(L\). Differentiation replaces the coefficient sequence by its forward differences, whose \(m\)-th order absolute bound is \(2^m\). The bound therefore includes zero without division by \(u\).

For \(f=q_{2L}-q_L\), repeated forward integration gives
\[
\|f^{(k)}\|_{[0,b_0]}
\le 2^k\|f\|_{[0,b]}h^{-k}
+kh\|f^{(k+1)}\|_{[0,b]},
\qquad kh\le b-b_0.
\]
The choice \(h=L^{-1}e^{-aL^\eta/(k+1)}\) yields
\[
\|q_{2L}^{(k)}-q_L^{(k)}\|_{[0,b_0]}
\le C_kL^ke^{-aL^\eta/(k+1)}
\]
for all sufficiently large \(L\), at each fixed order. These increments are summable along dyadic radii.

Uniform convergence alone is not used to assume differentiability. The proof passes to the limit in the finite-window fundamental-theorem identities and identifies every derivative limit with the derivative of the previous limit. Starting the dyadic argument at each integer \(L\), and absorbing finitely many small windows after continuity is established, gives the stated estimate for all integer cutoffs.

## 3. Coefficients, finite Taylor approximations and the real scale

Let \(\mu_L=\nu_g|_{W^*_{Q_L}}\) and let \(F_L\) be the actual finite-trace failure indicator. For each fixed \(m\ge1\),
\[
q_L^{(m)}(0)=
\int \sum_{S\subseteq\{1,\ldots,m\}}(-1)^{m-|S|}
F_L\!\left(\sum_{i\in S}\delta_{w_i^*}\right)
\prod_{i=1}^m\mu_L(dw_i^*).
\]
This is an actual finite signed integral against a finite product measure. PWS20–22 identify
\[
q^{(m)}(0)=\lim_{L\to\infty}q_L^{(m)}(0)
\]
with a stretched-exponential cutoff error. They do not replace the finite measures and finite-window indicator by an unrestricted infinite-window integrand under \(\nu_g^{\otimes m}\).

For every fixed \(m\ge1\), PWS23 gives the exact integral remainder and hence
\[
q(u)=\sum_{j=1}^{m}\frac{q^{(j)}(0)}{j!}u^j
+O_{m,b_0}(u^{m+1}),\qquad 0\le u\le b_0.
\]
The bound is uniform over the entire displayed interval. Replacing the finitely many coefficients by their cutoff values adds at most \(D_{m,b_0}e^{-d_{m,b_0}L^\eta}\). For fixed \(\alpha>0\), substitution \(u=\alpha/R\) gives the expansion with remainder \(O_{m,b_0,\alpha}(R^{-(m+1)})\) for every sufficiently large real \(R\). This is a scalar-level substitution; it asserts no simultaneous physical cutoff rate.

The finite-cavity probability is obtained by the exact disjoint partition
\[
f(u)=P(0\text{ vacant and in a finite component})
=q(u)-[1-e^{-u/\gamma}],\qquad \gamma=g(0,0).
\]
It has the same compatible right smoothness and finite Taylor property, with \(f^{(j)}(0)=q^{(j)}(0)-(-1)^{j+1}\gamma^{-j}\). PWS39 does not evaluate these coefficients or prove strict positivity of the first cavity coefficient.

## 4. What remains open

Each derivative order and each Taylor order is fixed before its constants are chosen. Although every finite-window function is entire, its derivative bound grows with the window. The proof establishes no common complex-neighborhood estimate, bound uniform in derivative order, analytic continuation or convergence of the infinite Taylor series.

The scalar percolation theorem gives no unrestricted multiple-trajectory absolute-integrability result, higher coefficient signs, fractional-obstacle extension, statement at a critical level, or theorem throughout the full subcritical phase. It does not establish differentiability of an Ising response or a limiting field.

In the original program, the conditional FK budget, positive macroscopic retained response, native variance amplitude and the non-Gaussian conformal scaling limit remain unpaid. No Binder, conformal-covariance or OS conclusion is claimed. The original problem is **OPEN**.

## 5. Exact object and complete independent review

The mathematical review binds the frozen [main](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/poisson-window-smoothness.md): **18,423 B / 299 LF**, blob **ca6dc794628a9d1d87166d81871df28f830f3633**, SHA256 **b8cdd41719198c4220e9da81e9fa804821735d2e8254a3e2e21232cfea38f17d**. Its scratch mirror is byte-identical. The complete initial source record is **38,312 B / 199 LF**, blob **863ccca7a43d1745cfce6f867b828f93222518ef**; the initial freeze record is **4,146 B / 93 LF**, blob **0d83b38b411aae223198408f2ef347eb0c938497**.

The [sole independent review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch39-poisson-window-smoothness-review.md) is **30,317 B / 217 LF**, blob **6fe00f35dc74beabc28f337220ed03fad61ab7b6**, SHA256 **6985836a98eff656bcd217ea7e82f1123f31ad7c4e83cf2bfb7580b2c76eff91**. The reviewer actually read the entire final report by **22:51:45 UTC**. Its scratch handoff is **14,995 B / 240 LF**, blob **92818edf0357e132d531930b3a778775f9b799c5**, SHA256 **0eca67550d591360fa291fc7763a64b93481d34e645c559a1814fbccf832fdca**, actually read in full by **22:53:26 UTC**.

The review covers all PWS1–27, all unnumbered proofs, the exact primary applicability, endpoint and cutoff arguments, and every limitation. Its verdict is **scoped PASS, zero mathematical R1**. The source record was actually read in full, including the three long serialized-body lines through their complete consecutive character ranges. Root and writer readings remain attributed to them; this is one independent vote.

The reviewer was a B38 contributor, but had no B39 formation access or contribution before receiving the frozen PWS candidate. The separate later B38 author reception contributes no B39 premise or vote. The writing author's later B38 documentation reading occurred after the B39 freeze and does not rewrite the initial formation history.

The writing author actually read the full review217 and handoff240 by **22:54:39 UTC**, accepted the entire scope with no objection or repair, and read the complete resulting **149-LF** receipt by **22:55:46 UTC**. That receipt is **9,529 B**, blob **2f82f67be69b1e7ce444fde2eef08b0ef63825f5**, SHA256 **f2ea60380d80cbc41ca2fb2bf6b1a3020ae45e0333d2c69aa966438298dbdab3**; the documentation editor actually received all 149 LF by **22:56:58 UTC**.

Root actually read the full review217 by **22:56:57 UTC**, and the full handoff240 and author receipt149 by **22:57:02 UTC**, accepting every reviewed claim and limitation without repair. Root's receipt is **4,577 B / 87 LF**, blob **35c03e7b3bb1a13642d6cd34cf550b73778daa62**, SHA256 **7e261eb85adda4025593bc34c9572e522f8c37b292e7b369a05bd273fa74d089**. Root read its complete receipt by **22:57:25 UTC**; the documentation editor actually received all 87 LF by **23:00:38 UTC**. Both receptions add **zero** independent votes.

## 6. Canonical status, navigation and publication boundary

Root changed only main **LF3/297**, the opening and initial-freeze status paragraphs. The adopted canonical identity is **19,283 B / 299 LF**, blob **cec9d40a1d35b6eff18778ced0dcc605ae8564ff**, SHA256 **57188c2b8b7c763f36953f3f3d184d5508ee7c40d28b15293ac79f7b4be7a572**. Reversing the two changes reproduces the exact reviewed 18,423-byte initial main and its mirror. No mathematical formula or operative proof changed.

The exact status record is **3,542 B / 35 LF**, blob **5335dc865d1f007d40584ebf662b4441092bf108**, SHA256 **7029ceae1ff0f28c59bdb508470194d649478bec439acb2e1563dd9d214d0b04**. The editor actually read the entire record and the two current canonical paragraphs and checked the exact inverse by **23:00:38 UTC**. This is the prior complete initial-main reading plus the exact status mapping; it is not labeled as a new complete reading of the entire canonical main.

Root integrated the new batch entry, current README section and [open-estimate §45](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/open-estimate.md). The exact navigation record is **10,574 B / 65 LF**, blob **38bc787a7ebb45f6f1ea3e6c1df6ead19ca87b8d**, SHA256 **916c89b82fe5c8536d8a82ae2d4027b257ffffab5cbaae92b9d236d3d568280c**. The editor actually read all 65 LF, including every added or replaced body, and verified that the current files match those bodies and invert exactly to their recorded published-B38 identities by **23:00:38 UTC**. This is complete reception of the changes, not a claim to reread all historical navigation.

| Current navigation file | Bytes / LF | Git blob |
| --- | --- | --- |
| ENTRY.md | 85,615 / 843 | 8f84d888c007e2db5441d4106a044a3c0d0e56e5 |
| README.md | 110,280 / 1,219 | 709683f6ec9410548cd5ae611b013ff857468171 |
| work/open-estimate.md | 261,324 / 4,964 | 3c0617e4a8ce46be9857b94837a75f5ea9572284 |

The previous B38 publication receipt, **657 B / 17 LF**, was actually received locally in full by this editor at **22:56:58 UTC**. It records root's commit **2677e7a9f0f887d41770b2fce3ee213830fd8997**, parent **c6e679502dfcb09e126e7c8863928428659097b8**, commit time **22:55:56Z** and exact remote readback **22:56:05 UTC**. This is previous-publication provenance only. Root performed the remote audit; this editor did not repeat it. It is neither a B39 mathematical premise nor a B39 publication claim.

## 7. Evidence preservation and completed documentation

The source ledger preserves each necessary original evidence record once. Its initial-source capsule already contains the three verbatim formation bodies; those bodies are not duplicated as additional capsules. It does not recursively copy B38 source ledgers. The [review-scope record](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/review-batch39-scope.md) records the complete scope and actor boundaries.

The exact documentation handoff records the editor's actual complete final-document reading by 23:05:51 UTC and its own complete readback by 23:07:25 UTC. Root actually read this entire report146, scope102 and handoff175 by 23:10:06 UTC, and the entire source envelope and all capsule metadata by 23:10:16 UTC. The nine original capsules and three nested formation bodies were reconstructed byte-for-byte by 23:10:32 UTC from root's earlier actually received records. This is precise compositional source reception, not a fresh display of the complete 122,802-byte serialized source. The source ledger preserves the exact writer freeze and reversible root status changes. Actual B39 publication remains pending.

This editor changes only the three authorized B39 documentation files and its scratch handoff. Root owns the separately recorded status/navigation changes and any future publication. Main, mirror, initial freeze, frozen source and sole review are outside the documentation editor's edit scope. Documentation, receptions, status changes and publication add zero independent votes. The original target remains **OPEN**.
