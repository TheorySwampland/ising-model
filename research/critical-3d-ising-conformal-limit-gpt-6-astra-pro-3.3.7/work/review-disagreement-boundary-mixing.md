# Complete noncontributor review of disagreement boundary mixing

Unit **Ising 3.3.7**; batch **020**; 2026-10-12 UTC.
Reviewer: **audit_response**. Authors/contributors of the reviewed mathematics: **root / Lacia, scale, peer032**; manuscript author: **peer032**.
**Decision: PASS at the frozen identities below. No mandatory mathematical correction found.**

## 1. Exact reviewed artifacts and independence scope

I first inspected the actual file identities, then read the complete nine-section [author manuscript](disagreement-boundary-mixing.md), all DBM1–25 and every unnumbered proof and scope paragraph, and the complete 146-LF author handoff. The returned bodies were complete, including their final execution records.

| Artifact | Bytes / LF | Git blob | SHA-256 |
| --- | --- | --- | --- |
| work/disagreement-boundary-mixing.md | **23,024 / 298** | **356f53cf271bab7dc9dbcc1564ef5130f8f5ac6c** | **32c3e22816f780d553933f66baaf04218701b45e41ada6f60fb7a2d95fbafa88** |
| msg/disagreement-boundary-mixing.md | **11,763 / 146** | **357db07b01ab4dd8cc744927cea3d092fef997fc** | **73927b40a989d255a052ddbd0f3dab44039cc74ee5fc2259a5a705ed3cca638d** |

This is a complete **noncontributor** review of this new DBM manuscript, not a blind review. I knew the original research route and had previously reviewed the FE, FSC and DPL source manuscripts. I had not supplied DBM's candidate interfaces, finite-conditioning proof, formulas or corrections during formation, and first received its full candidate after this formal freeze. My separate FPO020 authorship is disclosed: that different manuscript is neither a premise of DBM nor a source used to certify it. The common finite ferromagnetic coupling mechanism is already present in FE-B. No FPO statement or self-certification enters this review.

The old FE/FSC/DPL review roles do not automatically cover DBM. This file records one new complete vote for the exact DBM artifacts above. Root, scale and peer032 are correctly treated as contributors, including scale's earlier oral direct-proof check relayed by root. The current task creates only this new review file and changes no author manuscript or handoff.

## 2. Direct source verification and the actual reading boundary

The four needed local source blobs were inspected and matched the following frozen identities. Each entire main had already been read in this session's earlier work; the fresh DBM-specific reading is recorded separately so that an earlier full reading is not represented as a new full review.

| Source | Blob | Fresh reading for this review and adopted use |
| --- | --- | --- |
| [DS: disagreement-specification.md](disagreement-specification.md) | **2248ab50f5dc6272e899f28c9f6c147c04c82a23** | LF1–215 and LF314–402: complete §§1–4, the opening of §5, and complete §§7–8. In particular DS5's all-domain free construction; DS7–15's actual finite weights, positive denominator and pointwise passage; DS13's full Borel kernel action; DS28's actual-law existence; DS29–32's different fixed-block collar estimate. DS had previously been fully read with its complete independent review; I do not issue another DS vote here. |
| [FE: folded-boundary-exhaustion.md](folded-boundary-exhaustion.md) | **472d046e9bea742c81ca75decdf775766e6328f4** | LF1–45, LF156–195 and LF303–353: FE4, the complete FE-B common-update/expectation-interval proof, and the whole translated-cube/growing-source calculation through FE35. The original critical input and coupling mechanism are adopted at those precise scopes. |
| [FSC: folded-sector-completion.md](folded-sector-completion.md) | **c5144a3e973a41a3ca59ea42ceac1e444940565d** | LF104–161, complete §§3–4: the typical agreement-domain uniqueness, the explicitly arbitrary extension there, the actual conditional product FSC13–14, and FSC15. This checks that DBM properly uses DS's canonical all-domain extension rather than extending a typical-domain assertion to every input. |
| [DPL: disagreement-physical-lift.md](disagreement-physical-lift.md) | **ec4e19d5d2bbce898edb353439e39aeea252e146** | LF1–52 and LF227–267: the full statement/setting and complete §§6–8. DPL-A is the structural physical-DLR lift; DPL-B is the already proved critical membership-law uniqueness. They are retained as prior conclusions, not used as a shortcut in the new uniform-bound proof. |

The full source identities also match the bytes and SHA-256 values in the author handoff. I did not rerun mathematical diagnostics or newly read the ADS paper, classical transformed-Gibbs literature, or peer proof files for DBM. FE4 remains the established critical input with the external attribution and earlier primary-paper reading scope recorded in FE. The first nine ADS PDF pages had been read in the earlier FE review; that is not a full external-paper review or a new source reading here.

The author handoff clearly distinguishes its own full readings of the four main sources from selected readings of old review files. My verdict uses the actual mathematical sources just specified. Neither metadata inspection nor the author's report of its reading supplies a substitute for the complete DBM reading and the source checks made here.

## 3. Objects and the all-domain transform, DBM1–7

The physical and folded objects match DS exactly. The original law is one zero-field critical Ising configuration. On \(H\), exactly one of \(q_x,r_x\) is an active sign; on \(P\), the spin belongs only to the agreement sector. The q graph has upper coefficient \(2\beta_c\), no q-plane edge; the t graph has upper and upper-to-plane coefficient \(2\beta_c\), and plane-to-plane coefficient \(\beta_c\). The inverse fold in DBM3 reconstructs one original spin configuration and preserves its membership set pointwise.

DS5 constructs the free sign kernels on **every** deterministic domain. Even sign monomial expectations increase under finite free induced exhaustion by GKS, odd expectations vanish, and the finite pattern expansion determines the full local limit. Its finite-range DLR and Borel properties are explicitly proved there. Neither hidden uniqueness nor a typical-domain restriction is needed to define \(\kappa_D\).

For a fixed physical cylinder \(F\), \(F\circ\Psi\) uses finitely many folded coordinates, but its expectation under \(\kappa_D\) can depend on all memberships through the sign law. Accordingly \(T(F)\) is bounded and Borel, with \(\|T(F)\|_\infty\le\|F\|_\infty\). DBM7 applies the finite-pattern DS13 action to that full Borel function. It does not require \(T(F)\) to be a membership cylinder. This distinction is used correctly again in the proof of DBM18–19.

The full physical flip amplitudes \(\delta_iF\) are nonnegative, finite and independent of an exterior membership input. They are not the fixed-membership q-sign amplitudes in FE17. The separate membership amplitudes in DBM5 and their later factor two are therefore necessary. DBM6 adopts only fixed-site critical plus-magnetization convergence, without an exponent or a rate.

## 4. The physical expectation interval and its coefficient, DBM11–13

The finite physical boundary field in DBM11 contains exactly the original crossing nearest-neighbor edges of \(\Omega_R\). Each coefficient is \(\beta_c\). Every exterior pattern gives a field in the coordinate rectangle between the all-minus and all-plus physical boundaries. Plane sites inside the cube remain ordinary internal spins; their incident edges are not removed or reweighted in this physical argument.

The four-chain construction is valid for incomparable boundary patterns. Common single-site choices and uniforms preserve the two middle configurations between the extreme ones because the finite ferromagnetic conditional plus probability is increasing in each neighbor and the boundary field. A stationary Cesàro limit exists on the finite joint state space and preserves the sandwich. Each marginal is stationary for its own irreducible finite heat-bath chain, and hence is its required Gibbs law. This establishes a coupling of the four laws without assuming a bound on convergence time.

The ordered extreme laws satisfy
\[
 P(\sigma_i^+\ne\sigma_i^-)
 =\frac{\gamma_R^+(\sigma_i)-\gamma_R^-(\sigma_i)}2
 =m^+_{\Omega_R}(i).
\]
The last equality uses zero-field global spin flip. Whenever the middle spins disagree, the extremes disagree. Telescoping over physical coordinates then gives exactly \(\sum_i\delta_iF\,m^+_{\Omega_R}(i)\). There is no additional factor two because \(\delta_iF\) is the full change of \(F\) under one spin flip.

For nonmonotone \(F\), stochastic ordering of the kernels alone would not identify maximal and minimal \(F\)-expectations with the two extreme boundaries. DBM instead proves the distance bound for **every pair** of boundary kernels. The interval \(J_R(F)\) is their common closed convex expectation range and has length at most \(\mathcal E_R(F)\). All probability mixtures lie inside the same interval. Comparing two such mixtures therefore costs one interval length, not a sum of two distances from a chosen endpoint. This pays the coefficient one in DBM8.

## 5. The exact finite physical conditional experiment, DBM14–16

For fixed \(R,\eta\) and integer \(n>R\), every specified pattern on \(H_n\setminus H_R\) is realizable by assigning one physical reflected pair at a time. All finite Gibbs weights are strictly positive at finite \(\beta_c\). Thus \(E_{R,n}(\eta)\) is a genuine positive-probability event. The proof does not require a lower bound uniform in \(n\) or in the pattern.

If \(x\in H_n\setminus H_R\), then \(\|x\|_\infty>R\) and \(\|\theta x\|_\infty=\|x\|_\infty\). Both members of every constrained pair lie outside \(\Omega_R\). No interior spin is fixed by this event. In particular there is no plane membership and no conditioning of a plane spin inside \(\Omega_R\). Since \(n\ge R+1\), every physical neighbor of \(\Omega_R\) is present in \(\Omega_n\). After fixing all outer physical spins, the inner conditional law is precisely \(\gamma_R^\tau\), with every crossing edge retained.

The tower identity DBM15 is therefore correct. Conditioning only on the exterior membership event merely chooses a probability mixture of these ordinary physical boundary kernels. The infinite original law \(\mu\) is another mixture of the same kernels by its physical DLR equation. Both expectations lie in \(J_R(F)\), proving DBM16 with the uniform right side \(\mathcal E_R(F)\).

No division by a small exterior-event probability occurs in the error bound. Such a division is part of defining a conditional probability, but after conditioning the resulting measure is still a normalized probability mixture within the same interval. Replacing this argument by a ratio-error estimate could introduce an unnecessary cost; that replacement is not made.

## 6. The two factors in the all-input limit, DBM17–19

At a fixed finite \(n\), disintegrate the same conditional physical experiment over \(A=D\cap H_R\). DS14 is exactly its membership probability \(\Gamma_{H_R,n}(A\mid\eta)\). Once \(A\) is also fixed, all memberships in \(H_n\) are fixed, and the finite physical fold gives exactly the free product \(\kappa_{\eta\cup A,n}\). This proves DBM17 before any infinite limit.

The finite sign laws contain the physical plane with its correct once-counted plane edges. The two common cavity partition factors cancel in the membership conditional probability as in DS14, while all \(2^{|H_R|}\) raw new-sign factors remain in the weights before normalization. There is no selected hidden prior or independent-replica denominator. The source DS12 bounds ensure a positive fixed-block denominator for every input.

Now hold \(R,\eta\) fixed. There are only finitely many \(A\subset H_R\), despite their number growing rapidly with \(R\). For each individual \(A\), \(\eta\cup A\) is a fixed complete deterministic domain. DS5 gives convergence of every finite q sign-pattern probability and every finite t sign-pattern probability. Their product gives convergence for every local folded configuration. Since the physical \(F\) is local, its bounded expectation converges as DBM18 states. This remains true at an exceptional domain with several Gibbs states because the chosen limits are the canonical **free** kernels.

At these same fixed inputs, DS15 gives convergence of the membership weight. Taking the finitely many products and summing proves DBM19. Both limits are needed: pointwise convergence of \(\Gamma_{H_R,n}\) alone would not justify a changing factor \(\kappa_{\eta\cup A,n}(F)\), and treating \(T(F)\) as a cylinder would hide the second factor. The manuscript pays it explicitly.

DBM16 is applied before taking this limit. Its bound is independent of \(n\) and of the chosen input. The resulting inequality holds for every fixed complete \(\eta\); taking its supremum over \(\eta\) is then valid. The proof does **not** exchange a supremum and a limit, assume uniform convergence of finite kernels over \(\eta\), or pass a changing integrand under changing \(\rho_n\).

The exponential DS12 constants only guarantee that the fixed-\(R\) quotient limit exists. They do not enlarge the already normalized physical interval bound DBM16. Similarly, the finite number of patterns introduces no extra error term here, because the exact finite identity is passed at fixed \(R\) and no sum of approximation-error bounds uniform in growing \(R\) is used. This completes the substantive proof of DBM8 at its all-input scope.

## 7. Membership cylinders, plane accounting and TV, DBM20–21

For \(g(D\cap S)\), the physical observable \(F_g\) has support \(S\cup\theta S\), a disjoint union because \(S\subset H\). Under each \(\kappa_D\), the inverse fold reconstructs \(D\) exactly. Hence \(T(F_g)=g\) at every deterministic \(D\), rather than merely \(\rho\)-almost surely, and \(\mu(F_g)=\rho(g)\).

A flip at \(x\) or at \(\theta x\) toggles exactly the same membership bit. Any finite membership pattern is realizable by physical signs, so the full physical amplitudes at these two sites both equal \(\delta_x^Dg\). Reflection of the original plus-boundary cube gives \(m^+_{\Omega_R}(\theta x)=m^+_{\Omega_R}(x)\). Their sum is exactly \(2\delta_x^Dg\,m^+_{\Omega_R}(x)\), proving DBM9. Using a fixed-membership q-sign amplitude instead would incorrectly assign zero to a function of \(q_x^2\); the text explicitly avoids that substitution.

For every event on the finite membership space \(\{0,1\}^S\), the indicator's amplitude at each site is at most one. DBM9 bounds the event-probability difference by \(2\sum_{x\in S}m^+_{\Omega_R}(x)\), uniformly in the exterior. Taking the supremum over events gives DBM10 under the stated TV convention \(\sup_C|P(C)-Q(C)|=\frac12\sum|P-Q|\). No extra factor two or count of events is needed. The cap by one is correct.

Arbitrary plane coordinates in a general \(F\) are covered by DBM8: the physical inner kernel resamples them, and the finite t law in DBM17–18 includes them. The theorem therefore has no hidden requirement that \(F\) lie strictly in the two open halves. Empty supports, constants, zero amplitudes and the one-pattern membership space all give exact zero differences without a division.

## 8. Fixed-support limit and the uniqueness consequence, DBM22–23

At fixed \(F\) or \(g\), there are finitely many fixed sites and fixed amplitudes. FE4 therefore makes their sums in DBM8–9 vanish as \(R\to\infty\), once \(R\) contains the support. The input space outside \(H_R\) changes with \(R\), but the proved uniform bound at each \(R\) controls exactly the supremum that DBM22 uses.

For an arbitrary probability law \(\nu\) satisfying all the same \(\Gamma\)-DLR invariances, apply the one with block \(H_R\) to a fixed membership cylinder \(g\). The bounded function \(\Gamma_{H_R}g\) is Borel. Integrating DBM9 against \(\nu\) is permitted because the bound holds on **every** exterior input and does not presume a \(\rho\)-full support set for \(\nu\). It gives DBM23 and then equality of every finite marginal with \(\rho\). The cylinder algebra of a countable finite-alphabet product determines the law, so \(\nu=\rho\). DS28 supplies existence of the actual compatible \(\rho\), completing the claimed singleton set of laws.

This proves the already known DPL-B conclusion through the new uniform-bound interface. It does not use DPL-A as an unmentioned premise. DPL-A's earlier finite-insertion reconstruction of all physical DLR equations is a distinct stronger structural assertion made before the critical uniqueness input; the current short argument preserves that source scope. No new original physical uniqueness theorem or additional independent DPL vote is claimed.

## 9. Growing observables and the retained radius cost, DBM24–25

For each \(a\), \(F_a\) is still a bounded local physical observable with finite support, even if its norm, support and oscillation sum \(A_a\) grow. If \(R(a)\ge K_a+r(a)\), every translated cube \(i+\Omega_{r(a)}\) is inside \(\Omega_{R(a)}\). Original ferromagnetic plus-boundary domain comparison and translation of its Hamiltonian imply
\[
 m^+_{\Omega_{R(a)}}(i)
 \le m^+_{i+\Omega_{r(a)}}(i)
 =M(r(a)).
\]
Using this separately at each source site proves DBM25 with the full factor \(A_a\). The support maximum also handles the empty set by its explicit added zero.

There is correctly no minus-one offset: the conditional physical kernel in DBM15 is the actual cube \(\Omega_R\); it is not the inner cube left by FE's separate shell-field construction. The paper retains this distinction when comparing to FE35.

The estimate yields vanishing only under \(A_aM(r(a))\to0\). The proposed deterministic diagonal choice exists by \(M(r)\downarrow0\) and yields an error at most the prescribed \(\varepsilon_a\). It supplies no quantitative bound on \(r(a)\), including no claim about source-scale or fixed rescaled buffers. Any multiplicative normalization of \(F_a\) also multiplies its flip amplitudes and remains in \(A_a\).

The membership version has amplitude \(2\sum_x\delta_x^Dg_a\); the TV estimate on a growing set has the safe cost \(2|S_a|M(r(a))\), capped at one. These follow from the finite-\(a\) statements without an unproved uniform hidden-graph mixing bound. General infinite-source physical observables are outside the theorem and require a separately paid approximation passage. The full membership dependence of \(T(F)\) does not remove the requirement that the physical \(F\) be local.

## 10. What the result changes, and its exact boundaries

The new estimate changes the **resampled membership block** to all of \(H_R\) while testing a fixed central observable. Its exterior input only begins outside that growing block. DS30 instead keeps the resampled block \(B\) fixed and compares completions matching a growing surrounding collar. These are different conditional experiments. Consequently DBM does not erase DS30's exponential block cost, prove pointwise continuity of every small-block kernel at every membership configuration, or identify an absolutely summable membership interaction.

All-input bounds here also do not imply uniqueness of a hidden q or t Ising specification on every fixed deterministic domain. The membership update sums over all \(A\subset H_R\), altering the inner hidden domain before the sign expectation is evaluated. DBM explicitly keeps that distinction.

The estimates are upper bounds on fixed-central-observable errors in terms of original physical plus magnetizations. They yield no quantitative critical rate, no prescribed mesh-scale buffer, and no positive normalized response or fourth-deficit floor. The original full non-Gaussian conformal-limit goal remains open. The claims about H2, Gaussian exclusion, exponents, fixed pure-power normalization, full-real-mesh limits, OS/clustering and complete conformal covariance are kept within the manuscript's stated nonclaims.

## 11. Verdict and execution record

**PASS** applies to DBM-A, DBM-B and DBM1–25, including all complete-exterior quantifiers, nonlocal-in-membership transform passage, constants, physical-plane handling, fixed-support convergence, the short membership-uniqueness consequence, growing-observable costs and the stated source boundaries. I found no mathematical item requiring an author change before adoption at these frozen identities.

The review rests on complete reading and analytical verification, not numerical evidence. No mathematical program, CAS, enumeration, Monte Carlo, formal prover, or old test was run. Metadata calculations used the prescribed uv-run Python only to inspect document bytes and hashes. No external publication or Forum action was made. Only this new review file was written; DBM's author files, FPO020 and all frozen 019 and earlier files were left unchanged.

After this review is frozen, the author must actually read its complete text before recording acceptance or an objection. That subsequent author action is not anticipated by this verdict or by the pre-review handoff bound in §1.
