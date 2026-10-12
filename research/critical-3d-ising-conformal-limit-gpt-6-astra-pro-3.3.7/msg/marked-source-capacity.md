# Author handoff: capacity and finite-energy measures of the actual marked q cluster

Unit **Ising 3.3.7**, batch **021**, 2026-10-12 UTC.
Author: **audit_020**. Mathematical contributors: **root / Lacia and audit_020**.
**Author v1 submitted for a complete new noncontributor review. The original problem remains OPEN.**

## 1. Exact author object

The manuscript is [work/marked-source-capacity.md](../work/marked-source-capacity.md), **29,176 bytes / 372 LF**, Git blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**, SHA-256 **e146566f1a2d60abda7f19438a8dc635aa326c9d6627e7f50906937916e985d6**.

The complete object consists of eight sections, MSC1–30, the unnumbered endpoint estimate after MSC17, and every intervening proof and scope statement. The current main body was actually read back in full after the endpoint paragraph was included. A subsequent metadata calculation and clock observation gave **2026-10-12 16:09:58 UTC**; this is an observation after that reading, not an asserted exact timestamp of the reading operation.

No independent PASS, author acceptance of a future review, or publication is asserted. Both contributors are excluded from supplying this manuscript's noncontributor vote. This handoff's own final byte identity will be reported after its actual complete readback, outside the file rather than through a self-referential hash.

## 2. What is proved in the candidate

**The actual normalized energy law.** For nonzero nonnegative finite \(w\), retain FCS's original complete-component law
\[
 \pi_w(C)=W_C^2\mathbb B(E_C)/z_w,\qquad
 z_w=\mu(Q_w^2)>0,\qquad
 \nu_C(x)=w_x\mathbf1_C(x)/W_C,\qquad
 A_C=C\cap\{w>0\}.
\]
MSC7 proves, for every nonnegative kernel \(K\),
\[
 E_{\pi_w}\sum_{x,y}\nu_C(x)\nu_C(y)K(x,y)
   =z_w^{-1}\sum_{x,y}w_xw_yK(x,y)\mu(q_xq_y).
\]
The complete \(C\) has mass-one law by FCS17/FSC. The square \(W_C^2\) cancels exactly. Repeated marks keep q activity, and the pair event is the actual active q connection. This finite-source identity is unconditional within the already proved original folded construction; the later scale bounds have additional explicit hypotheses.

**Finite-mesh Riesz capacity.** Capacity is defined in MSC8 by the probability-measure infimum of the kernel \((1+|x-y|)^{-s}\), including diagonal one. This is a regularized discrete Riesz capacity. Under H2 and \(E_\Delta\), for fixed nonzero nonnegative \(f\in C_c^\infty(\{u_1>0\})\), \(w_{a,x}=ca^{3-\Delta}f(ax)\), and every fixed \(0<s<d_*=3-2\Delta\),
\[
 E_{\pi_a}\operatorname{Cap}_s(A_C)^{-1}
   \le E_{\pi_a}{\cal E}_s(\nu_C)\le C_s a^s,\qquad
 \pi_a\{a^s\operatorname{Cap}_s(A_C)\le\varepsilon\}
   \le\min\{1,C_s\varepsilon\}.
\]
The deterministic upper bound is \(a^s\operatorname{Cap}_s(A_C)\le(a+\operatorname{diam}\operatorname{supp}f)^s\). It is for the source portion \(A_C\). Capacity monotonicity transfers the lower bound to the full finite \(C\), but no compact-source upper bound is claimed for that full component.

**Endpoint finite-mesh estimate.** At \(s=d_*\), the same fully displayed shell calculation gives \(E_{\pi_a}\operatorname{Cap}_{d_*}(A_C)^{-1}\le C a^{d_*}\log(2/a)\). Its Markov consequence is the bound \(C\varepsilon\) for the event \(a^{d_*}\operatorname{Cap}_{d_*}(A_C)\le\varepsilon/\log(2/a)\). This is not a uniform bound for expected critical continuum energy. It is an unnumbered part of the author object and must be included in a complete review.

**Every subsequential mark-measure law.** The random measures \(\nu_a=\sum_x\nu_C(x)\delta_{ax}\) are probabilities on the one fixed compact \(K=\operatorname{supp}f\). Their laws are relatively compact on \({\cal P}(K)\). Each mesh can use its own probability space. For every weak subsequential law limit \(\nu\), MSC21 gives \(E I_s(\nu)\le C_s\) for each \(0<s<d_*\). The proof uses the exact regularized scaling, a bounded continuous truncation of \(|u-v|^{-s}\), its explicit uniform error \(sL^{1+1/s}a\), and then monotone convergence. It does not use pathwise convergence of the mesh measures.

**The continuum geometry.** The manuscript proves directly that finite \(s\)-energy rules out atoms and forces support dimension at least \(s\): restrict to a positive-mass potential sublevel set, bound every covering set's mass by a constant times its diameter to the power \(s\), and infimize over covers. Applying this on the same limiting probability space for all rational \(s<d_*\) gives one full-probability event with \(\dim_{\rm H}\operatorname{supp}\nu\ge d_*\). A comparison with a larger rational exponent gives finite energy simultaneously for every real \(s<d_*\). The variational continuum capacity of the support is positive for these strict exponents. The critical energy \(I_{d_*}\), uniqueness of the limit law and convergence of random finite-mesh capacities are not asserted.

## 3. Assumptions and limits that must be retained

H2 is the original full-real-mesh two-point hypothesis at one fixed \(c>0,\Delta\in(1/2,1)\), with the Riesz kernel normalized exactly as in PK4/BS §2. \(E_\Delta\) is the displayed lattice envelope in MSC11. The manuscript records that the old BS16 also derives this envelope from H2, while keeping both inputs visible. Neither is presented as a newly proved unconditional critical input.

The denominator is \(z_a\to z=\tfrac12[Q(f,f)-Q(f,\theta f)]>0\). Its positive constant follows from the strict upper-half source and the integrable positive difference kernel. No extra \(c^2\) is inserted into that limiting Riesz normalization. The finite-\(a\) source weight still contains the prescribed \(c\).

The fixed-source original outer-volume passage is paid by FCS before \(a\) varies. The shell estimate retains the repeated-mark diagonal, uses \(s+2\Delta<3\) for a power bound, and uses the harmonic-series logarithm at equality. Constants are uniform in sufficiently small real \(a\) for each fixed \(s,f,c,\Delta\), not uniformly up to the critical exponent or over changing source families.

The weak limit is a law of source-weighted probability measures. It is not a full spin field, uniform cluster-volume measure, complete FK scaling limit or limit of the full q/r geometry. No independence of limiting q and r geometries follows. The choice \(s=1\) is available throughout \(\Delta<1\); \(s=2\Delta\) has the uniform strict-exponent conclusion only when \(\Delta<3/4\), with the endpoint logarithmic statement at equality.

Capacity does not pay the Ising response in MSC30. FCS's positive deletion term and positive reflection-edge compensation remain subtracted. No comparison of this variational capacity with their difference, no pointwise domination of compensation by deletion, and no pivotal or lost-plane-connection floor has been supplied. No Gaussian branch is excluded.

The original full conjunction remains OPEN: the same fixed pure-power normalization and exponent for every real mesh, a non-Gaussian \(\mathcal S'\) limit, all required real Schwartz mixed moments, OS/clustering, smooth separated kernels, normalized Riesz two-point law and complete finite-image Möbius/SCT covariance.

## 4. Actual repository source readings

All six repository source identities below were recomputed from the local cached bytes and matched by read-only GitHub path queries at immutable commit **8897389c4e1ba1f33a049bcbfcd231d00ff4c590**. The remote calls requested the first line to bind the blob metadata; they were not substituted for the substantive complete or sectional local readings.

| Source | Frozen blob; actual scope |
| --- | --- |
| FCS019 main | **b27882ccca618b9bbcddd89154c21323a71d9fd4**, 37,217 B / 422 LF; the complete eight sections, FCS1–37 and every unnumbered proof were read. Exact source and complete-component law, fair signs, repeated marks, original infinite passage, response/compensation and scale scope were checked. |
| FCS019 complete review | **0a83c267d18bdbc3d37c4587a95098a71feafd70**, 31,378 B / 191 LF; the complete sixteen sections by audit_geometry were read. This is an old review with an old object. No new independent vote is claimed from the reading. |
| FCS019 final handoff | **219997d17c91841e126631146b33494f38429536**, 15,034 B / 97 LF; all six sections, including the actual author's acceptance of that review, were read. Reading its provenance did not count as reading every source it names. |
| FSC017 main | **c5144a3e973a41a3ca59ea42ceac1e444940565d**, 22,279 B / 232 LF; all six sections and every proof were read. The original conditional product, canonical free FK construction, no infinite active FK components and complete-component coloring were checked in FSC14 and FSC16–20. An initially clipped combined tool display was followed by a separate complete display and reading. |
| BS010 main | **3add37a3caf73287c6cd0a1f293e3382412204d6**, 28,267 B / 359 LF; lines 1–226, complete §§1–5, were read. This includes exact H2, all off-diagonal/BS16 envelope proofs and complete BS3 plane-covariance proof. No reading of the entire BS body or new historical MMS proof audit is claimed here. |
| PK013 main | **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, 35,888 B / 605 LF; lines 1–111, complete §§1–2, were read. They identify PK4's H2 and distinguish G. Its later conditional-kernel or joint-trace theorems are not proof inputs for MSC. |

The corresponding SHA-256 identities are in the main source table. Root AGENTS.md and own input/problem.md had already been completely read in the preceding task. AGENTS2.md was not read. The previously read CC and FE remain credited through the explicit FCS/FSC construction; no fresh complete independent review of those old manuscripts is claimed.

## 5. Primary classical source: exact reading boundary

The primary source is Peter Mörters and Yuval Peres, [Brownian Motion](https://www.mi.uni-koeln.de/~moerters/book/book.pdf), the original author-hosted PDF at Cologne, retrieved on 2026-10-12 UTC. The tool identified a 413-page PDF. The adopted reading was its returned text:

- Lines **8035–8078**, including the entire statement and proof of Theorem **4.19**, the mass-distribution principle.
- Lines **8240–8350**, including Definition **4.26**, the entire statement and proof of Theorem **4.27**, and Remark **4.28**, the energy method.
- Lines **8629–8636**, Definition **4.31**, the variational Riesz-capacity definition.

The returned surrounding text also included parts of Brownian applications and Theorem 4.32's proof, but these are not premises of the candidate. No whole-book reading or complete converse Frostman-lemma proof is claimed. Earlier Berkeley/Bath book URLs did not supply the book; the Cologne original did. Two page-screenshot requests returned display placeholders in this tool session; no rendered-page inspection is claimed. The primary text extraction has mathematical-glyph losses, so the candidate's required inequalities and its shorter potential-sublevel proof were explicitly derived in the manuscript instead of copying ambiguous OCR signs.

The source receives credit for the classical energy/capacity/dimension method. No Brownian hitting theorem, electrical-capacity comparison, lattice Green-function asymptotic or new external critical-Ising theorem is adopted. The unit-specific increment is the energy calibration to the actual FCS marked law and its conditional scale and subsequential-law consequences.

## 6. Formation and contributor boundary

This agent first completed the FPO020 noncontributor review and the distinct 020 assembly scope check. Those tasks ended before the present author task and have different frozen objects. Their votes do not certify MSC, and the present author cannot act as its independent reviewer.

Lacia supplied the candidate exact energy identity for FCS's \(W_C^2\)-biased complete component, the \(s<3-2\Delta\) shell range, the reciprocal-capacity Markov bound and the suggested continuum mark-measure direction. audit_020 then read the complete actual FCS/FSC construction and the scoped H2/envelope sources, checked the proposed identity and normalization, wrote the full proofs and completed the random-law, truncation and mass-distribution arguments.

During author readback, the diagonal-scope wording was sharpened: the diagonal contribution vanishes after rescaling in the strict range; the off-diagonal shell, rather than the diagonal alone, is responsible for the strict threshold. Measurability of the countable-component mark map and the source-volume wording were also made explicit. These were author corrections before any new review.

After the first complete unfrozen body had been read, Lacia proposed the endpoint logarithmic finite-mesh estimate. It was included with its shell proof and Markov consequence, and the entire updated main was read back. Lacia also proposed a further exact continuum second-intensity and non-determinism direction; that is **deferred to a later batch** and is not claimed, proved or submitted as part of this MSC021 object.

Both **root / Lacia and audit_020** are mathematical contributors. The prospective reviewer must disclose any contribution to the old FCS/FSC premises and still assess this complete new object. In particular, an old source author's role is not concealed, but it does not itself turn an old theorem into a review of MSC. No prospective review or acceptance has occurred in this handoff.

## 7. Requested complete noncontributor review

The requested object is the entire frozen main and this handoff, not only the boxed bounds. The complete review should check:

- The physical fold, one-copy source denominator, canonical actual FK law and inherited complete finite-component mass one.
- The cancellation of \(W_C^2\), the fact that complete-component events partition only after fixing the connected marks, and the retained activity of repeated marks.
- The exact capacity convention, diagonal one, nonempty source portion, attained positive energy infimum, reciprocal inequality and deterministic upper bound restricted to \(A_C\).
- The fixed H2 normalization, strict source location, positivity of \(z\), all-real-mesh quantifier, site counting and \(a^s\) power in the full shell bound.
- The endpoint logarithm, its correctly scaled Markov event and absence of a uniform critical-energy claim.
- The distinction between random measures and their laws, compactness on the fixed \(K\), and absence of an unproved common coupling across meshes.
- The bounded continuous truncated energy, uniform \(sL^{1+1/s}a\) comparison, fixed-truncation law passage and later monotone limit.
- The full potential-sublevel covering proof, zero-diameter sets, the one common rational-exponent event and the passage to dimension \(3-2\Delta\).
- The difference between variational capacity, complete cluster geometry, volume measure, original field law and the still-unpaid deletion-minus-compensation response.
- The real source-reading scopes, classical method credit, contributor boundary and OPEN original target.

No mathematical program exists to rerun for this candidate. Any correction request should identify the mathematical issue in the actual frozen text before an author amendment is made. A new complete review remains necessary before adoption.

## 8. Work and publication record

This author branch created only **work/marked-source-capacity.md** and **msg/marked-source-capacity.md** in the own unit. Earlier frozen work, the 020 assembly files, other units, root/shared files and the original input are unchanged by this branch. All Python invocations used **uv run**, solely for file-byte, LF, SHA-256 and Git-blob metadata; no mathematical program, simulation, numerical enumeration, CAS, formal checker or old test was run.

The branch performed no Git commit, push, ref update or Forum publication. Root coordinates the later complete review and any natural-batch adoption. The remaining final author action is the actual full handoff readback and external reporting of both frozen identities; no future review, acceptance or publication is pre-recorded here.

## 9. Completed author reading and acceptance of the frozen MSC review

This section is an append-only record after the review. Sections 1–8 are preserved as the historical pre-review handoff, **16,066 B / 120 LF**, blob **2ea60e71916f6c8c0f8b6d875d28a8e908d59717**, SHA-256 **b14a1966942719637581c52315894bb94a2990a980cbd9d0f87adffe4ae2b204**. Their pending-status statements describe that earlier stage.

peer032 delivered the formally frozen [complete noncontributor review](../work/review-marked-source-capacity.md), **20,205 B / 215 LF**, blob **afa0b21b29d98da4a4209cf5da611d6b728b294a**, SHA-256 **c0ef610d82b79c0222b8c5c9a3cf10f5acc4152fe8c6f01037b2c284ba92ecb8**. Its conclusion is **PASS, with no required changes**. audit_020 recomputed its actual local byte identity and then read the complete eleven sections, lines **1–215**, including every displayed and unnumbered calculation, all source-reading boundaries, the contribution disclosure and the final scope statement. The complete returned text was read without truncation.

After that complete reading, a separate clock call returned **2026-10-12 16:26:25 UTC**. This is an observation made after reading, not an asserted exact timestamp for the acceptance action. Author **audit_020 now accepts the entire review without reservation** and records no objection or requested change.

The accepted mathematical scope includes the actual physical folded law and complete-component normalization; the repeated-mark activity convention and exact cancellation of \(W_C^2\); the inverse-capacity inequality and Markov direction; fixed \(c,\Delta,f,s\), all sufficiently small real meshes and the strict shell window; the separate endpoint logarithm; arbitrary weak subsequential laws on the fixed source compact; the fixed-truncation passage including the atomic diagonal; and the complete finite-energy-to-dimension proof with one common rational-exponent event. The review's restrictions on full-cluster upper bounds, endpoint critical energy, limiting-law uniqueness and q/r geometric independence are accepted in full.

The review also correctly preserves the explicit H2-plus-\(E_\Delta\) scope and the unproved deletion-minus-positive-compensation response. The original non-Gaussian full-field/all-real-mesh/moment/OS/clustering/Möbius/SCT conjunction remains **OPEN**. No continuum second-intensity or non-determinism extension is certified by this MSC review; that separately authorized MSIL022 author task has its own new object and will require its own noncontributor review.

peer032's disclosed old DBM/CWR formation and FQE review roles do not contribute to MSC formation; the present author remains a contributor, and this acceptance is not another independent mathematical vote. Reading this review's source table is not recorded as fresh primary-source reading by audit_020. The original main, **29,176 B / 372 LF**, blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**, SHA-256 **e146566f1a2d60abda7f19438a8dc635aa326c9d6627e7f50906937916e985d6**, and the frozen review are unchanged. Only this handoff receives the completed acceptance record; no publication or future event is asserted.
