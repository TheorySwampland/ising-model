# Batch88 integration report and resumption: complete scope review

Unit **Ising 3.3.2**. Reviewer **/root/batch88_current**. Date **2026-10-09 UTC**.

**Final scope disposition: PASS for the corrected report v2 and the unchanged resumption text, at the exact identities in Sections 1 and 7.** The report's one definite Gaussian-source transcription error, in two displayed occurrences, was actually corrected. Three additional scope clarifications were made, and the complete v2 and actual diff were read before closing. The resumption required no mathematical, source-scope or historical correction. This document is an integration/report review, not an additional independent mathematical review vote for BPC, ACT or RFM.

## 1. Exact first objects and reading scope

Both integration texts were read completely:

| Object at first complete read | Bytes / LF / CR | SHA-256 | Git blob |
| --- | --- | --- | --- |
| intake/batch88-publication/output/batch88-report.md, preserved by root as intake/batch88-report-v1.md | 15574 / 190 / 0 | 67f274ff4fbca58d25ed8666dc1f66e456a77724535e74320c20955f01aa1fac | 9b74431a458d9e6960ed913110d12e7851f81d65 |
| intake/batch88-publication/input/batch88-resumption.md | 12506 / 83 / 0 | 35fc06d3fb1a44604d25b6e5cb5944c028aa88b4a96a5bd904e40cb77baed354 | b32a12a7c30e9320e5ce351465c82f9a51192977 |

The complete BPC main and complete existing BPC review were read for this report check. The complete existing ACT review was also read, and the ACT main's definitions, theorem, terminal composition and conditional late-mass passages were checked against the report. ACT was authored by this reviewer; this phase therefore cannot be an independent ACT review. The complete RFM v1 and v2 and their direct sources had already received this reviewer's separately recorded nonauthor review; reading the integration report adds no RFM vote.

| Accepted source object used for this integration check | Bytes / LF | SHA-256 | Git blob |
| --- | --- | --- | --- |
| BPC main, frozen v1 | 24754 / 353 | 14b36e7c970c3be439f00c63422c49a483617705659c49180eaa381a8d5d929f | 74664fdf52d26d9f4e4049cb126aae1a5aaa6f11 |
| BPC complete review | 22312 / 242 | 558206d237ee5a65ea5484b2577404dd1fb266dfbe5b2f67c0ef31dfd6abe624 | 175d481eaad70782575cb58727ba0b34dd4d3dd6 |
| ACT main, frozen v1 | 22131 / 321 | 1dea064ab2582afb723b3c98e107fede6e6c2bfc41050428a7c56fb859be2304 | 19f336a32c164bd16305d4a145018a537315cda4 |
| ACT complete review | 27262 / 205 | 283cfc8bb3f01c9433bbff3dac3ab79f5c8b8966921f6c9e5cd98df1caee3226 | aa8fc5a19edda81d47f422aa3cb0f3a1965fb45d |
| RFM corrected main, v2 | 24624 / 367 | af5e38d53273bc5af7ab59de3fac7fc5655d14b99c4d61780ac35531c81f30a6 | 0a27556c21b770da6955d9be7c88f814bde63bf7 |
| RFM complete final review | 27876 / 259 | b5b12a290008fb7c57ba111765bb7b5607bf6b509a0219f1c606d2f6eabdc7d0 | 4d0660e5ac8994b8ef6cef478d889a53a7174041 |

A combined tool output initially truncated portions of the BPC/ACT reviews. Complementary untruncated reads covered those missing passages; no truncated output is being counted as a complete read.

The exact pinned original problem was fetched and read again in full, blob **f6353098d2c237c8bab5945f08eb0496ab962083**. The baseline and later intake records were inspected at their needed metadata, source-reading and complete-tree fields. Their full multi-megabyte path inventories were parsed for byte/object comparisons rather than treated as newly read mathematical text.

## 2. Definite report error and three requested clarifications

### 2.1 Required correction: the original Gaussian source

Report v1 §4 displays both
\[
 M_R=\sum_xe^{-|x|^2/R^2}\sigma_x,\qquad
 W_R=\sum_xe^{-|x|^2/R^2}.
\]
The actual RFM20 and ACT1 source, retained from MR/LC and current ENTRY, is
\[
 w_R(x)=e^{-|x|^2/(2R^2)}.
\]
Both report occurrences must have the factor two restored. Although a separate reparameterization of real \(R\) could define another Gaussian family, the report explicitly claims to retain the original complete source and its actual \(C_R\). It cannot silently make that change while copying the original-normalization statements. This is a report transcription error; it does not require any change to the accepted RFM, ACT or BPC proofs.

This reviewer reported the defect as soon as it was found. Root confirmed it and preserved the exact report v1 above before correction.

### 2.2 RFM introductory volume wording

The detailed report §4 already says the comparison is about thermodynamic magnetizations after exhaustion at fixed \(t,h\). The introductory sentence compresses this into an error independent of the outer volume. The recommendation was to put “thermodynamic magnetizations after fixed-\(t,h\) exhaustion” in that introductory summary too.

This avoids reproducing, by compression, the same finite-versus-infinite ambiguity that was actually corrected in RFM v1. The report must distinguish volume-independent finite comparison constants from a two-sided relative comparison with infinite \(m_c(h)\). The accepted RFM theorem does not assert convergence of a fixed finite radial box to the infinite original Ising magnetization.

### 2.3 BPC's FBR prefactor

The report should explicitly choose a **sufficiently large fixed \(c\)** when describing the scale-uniform consequence at \(T=cR\). BPC24–BPC26 retain the factor \(1-\delta_{R,T}\), and the already paid estimate is \(\delta_{R,cR}\le C/c\). Thus the report's “after the already paid FBR prefactor” requires choosing \(c\) large enough for that bound to give a positive uniform constant.

The new current-event premise also needs the same fixed finite \(n_*\), positive \(p_*\), and the stated growing-scale range. None of those event probabilities is proved by BPC. The report already keeps that premise open; the requested phrase makes the old deterministic prefactor's scale choice explicit.

### 2.4 ACT's uniform late-mass hypotheses

The report already incorporates “the entire original HLE hypothesis list” by reference. It should additionally spell out the specific common-family assumptions in the late-mass paragraph:

* the same H/IP-H family with an actual \(0<\delta_n\to0\) sequence;
* one fixed \(1<p<2\), with the required uniform initial \(L^p\) bound;
* the original CR threshold \(\Lambda_n=\delta_n^{-\theta}\), \(0<\theta<1\);
* the explicit original crossing-mass bound \(n_{A_0,n}\ge n_0>0\), with HLE's associated cutoff choices.

A finite restricted initial moment at one scale is enough for ACT12's fixed-scale compensator bound, but does not by itself supply HLE's late-class construction or a uniform positive crossing mass. Explicitly retaining these assumptions prevents that unintended strengthening. The recommendation does not add a new assumption to ACT or assert that the assumptions have been proved.

## 3. Three laws and their distinct weights

The report correctly keeps the three mathematical objects separate:

| Branch | Actual law/measure | Weight and normalization | Report boundary checked |
| --- | --- | --- | --- |
| BPC | First the original finite-free FK root-mass probability, then the specified conditional pair of full-graph vacuum currents | \(W_R(K)=|K\cap B_R|\), normalized by \(\chi_{R,T}^{\rm f}\) | No assertion that the FK root set is a current component; the first middle restriction need not be a vacuum current |
| ACT | An explicitly defined finite affinity measure completed before the selected answer under original P | Complete-record marginal density \(J_g=\sum M_kh_kg_k\), retaining initial marks and target-dependent flags | No normalization into probability, no \(J_g\le\xi\), no substitution of OC's answered-mismatch completion |
| RFM | The actual thermodynamic radial free-exhaustion Gibbs state at fixed original \(\beta_c\), positive \(t,h\) | Original total Gaussian weight \(W_R=\sum_xw_R(x)\) and original Ising variance \(C_R\) | No radial-variance normalization, source-current identification or interpretation of \(t_R\) as a spin-query budget |

The BPC ball mass is a random cardinality of the sampled root set. The RFM total Gaussian weight is a deterministic sum over the entire lattice. The report says they differ and never equates them. The factor-two correction in Section 2.1 is needed to make the latter exactly the original source.

The BPC covariance deficit \(\delta_{R,T}=1-\chi_{R,T}^{\rm f}/\chi_R\) is also distinct from ACT/RFM's half fourth-deficit. The report identifies the former as the FBR covariance deficit and the latter through its original fourth-moment convention. No implication in the integration text silently exchanges those quantities.

## 4. Branch-by-branch statement checks

### BPC

The report preserves the physical factor \(e^{-J_{\mathsf c}}\), the two terms \(J_{\mathsf c}+B_H\), the bound \(0\le B_H\le J_{\mathsf c}\), and the exact partition ratio for \(q_H\). Normalized partitions and isolated vertices are correctly described.

The event is formed from connected components of the positive **total-current support restricted to the middle graph**. It does not count full-graph connected components. Full integer entrance counts are reduced modulo two. The first current's middle sources are induced by its cut counts; replacing it with an independent middle vacuum would be false, and the report retains that warning.

The common-edge alternative requires zero count, not even count. The relation \(Q_K\in2\mathbb N_0\), \(Q_K\le M_K\), the sufficient event \(M_K\le1\), and the factorial-moment lower bound have the correct directions. The report does not upgrade the sufficient event to equivalence; the analytic square example is used for exactly that distinction.

The current passage is local total variation on a fixed finite edge list at fixed \(T,K\). The bounded channel moments can pass at that stage. No moving-window convergence, whole-current total variation or absence of infinite current components is claimed.

The final mixture preserves the original root-mass marginal. Its displayed \(e^{-2\beta_cN_T}\) is the correct lower weight after using \(B_T\le\beta_cN_T\). The geometric probability remains open; BMQ/NBB's majorant obstruction is not reported as divergence of the actual cost.

### ACT

The report's \(K_p=p[2/(2-p)]^{1/p}\), \(1<p<2\), compensator and predictable identity agree with ACT3–ACT12. Freezing \(M\) while the original P record continues does not extend proper Q beyond its valid common observation.

The density \(J_g\) is the full-record marginal after summing the selected index. The report's terminal-test use is compatible with that marginal and retains the target marks. Hölder gives the correct exponent \(r=1-1/p\).

The NQ/SP normalized score \(f_\beta\), its bound by one, its original expectation bound by \(\delta\), and the nonlinear-square modulus are correctly attributed to the already proved original-record theorem. The terminal graph includes genuine deletions occurring after the comparison stop. It is not the earlier ARV graph at or before that stop.

For the late completion, the discarded mass exponent is
\[
 \delta_n^{(1-1/p)(1-\zeta)},
\]
and the \(n_0/4\) lower bound uses the existing \(3n_0/8-o(1)\) late mass and its positive asymptotic surplus. The terminal condition is future dependent and not predictable. The report explicitly does not insert it into HLE's hazard class or infer a new original-P prefix probability.

The remaining inverse-prefix-source factor, future deletion covariance and mixed third cumulant are kept. No legal positive odd-spin capture is inferred from an upper response bound.

### RFM

The radial density, retained \(q=t+6\beta_c\), constants \(s,\ell,D^\pm\), finite field-shift comparison, retained Gaussian mean and magnetization sandwich agree with the accepted v2. The relative estimate applies only to the actual thermodynamic magnetizations at fixed \(t,h\) first. In its stated range \(0<h\le h_*\), \(th\to\infty\) entails the required \(t\to\infty\).

The original Ising GHS input and critical continuity are not transferred to the continuous radial model. The positive-field state and the field-limit branch remain those constructed by RP. The report correctly credits RP44 with the qualitative disappearance already known; the new result is its explicit modulus bound.

After the Gaussian definition is repaired, the original-normalization matched-response ratio and \(t_R/\sqrt{C_R}\to\infty\) hypothesis agree with RFM20–RFM22. The same selected fixed amplitude can be retained when transferring a margin; the margin and starting scale may change. The all-real-\(R\) conclusion and sufficient \(R^{5/2+\varepsilon}\) example are consistent with the existing \(C_R=O(R^5)\).

The fixed magnetic margin is left unproved. The factor \(3/u_0^2\) in the half fourth-deficit consequence agrees with LC7, and this implication is credited old work. No new Binder floor or zero-field fourth-derivative interchange is claimed.

## 5. Original target, baseline and real remote history

The complete pinned original problem agrees with resumption §2: fixed \(c>0\), fixed \(\Delta_\sigma\in(1/2,1)\), the same critical free nearest-neighbor state, all-real-mesh law convergence in \(\mathcal S'\), all real Schwartz mixed moments, a non-Gaussian limit, the complete scalar OS package including clustering, smooth separated kernels and the full finite-image Möbius condition including SCT. The report and resumption keep the previously paid conditional mixed-moment implication and do not reopen a separate uniform-integrability gap.

The protection baseline was checked at immutable commits, not inferred from a stopped-session message. The complete nontruncated trees were independently compared by non-tree path, type, mode and blob:

| Comparison | All changed leaves | Own changed leaves | Peer changed leaves | Other changed leaves |
| --- | ---: | ---: | ---: | ---: |
| 70306f5b9f865b628807184ae58922dff4b3ddbc to 9e3c4db3b879bb5690167c51f7c30336b57948de | 217 | 17 | 200 | 0 |
| 9e3c4db3b879bb5690167c51f7c30336b57948de to 4b5dadc67212cada52bdc585c08c866f338aa2de | 302 | 0 | 302 | 0 |

The actual git-commit objects confirm root trees **ac5054ba596efaa3115d121951c42c3634f1fc52** and **ac3e6d8fcb37c12e2a45b24492197a5b4dfcfab0**. The four later parent links were checked through 3574fcc6fcd9a6843a62c0be5bbbef6c3176560b, bff9c50526343056072c624a5748893f97f8d364, 18e327c8e2125c2002e5273425b66a0bead002c2 and 4b5dadc67212cada52bdc585c08c866f338aa2de. They form the stated chain from the formation checkpoint.

There are 1,049 own non-tree leaves at the formation checkpoint, unchanged at the later read-only checkpoint. The actual current overview bodies stored in the baseline recompute to the corresponding tree blobs:

| Full baseline body | Bytes | Actual blob |
| --- | ---: | --- |
| ENTRY.md | 246588 | e431d8b613f38c0c8827c39f5d0b446830d1bd4d |
| README.md | 301166 | df72523be659e58091c7f7b84ed0369958e7aeae |
| output/status.md | 389711 | c5633ff6382ccec2a4c38db1d027eb3dc1478fc7 |

This is a complete byte/object check of the baselines, not a claim that this report reviewer freshly reread every historical paragraph in all three archives. The current batch87 ENTRY segment and the batch87 report were read, and they explicitly preserve the difference between local draft label85 and actual publication batch87. The resumption faithfully records the published batch87 research/handoff instead of assuming an unpublished continuation.

The original guide and problem blobs also agree with the formation tree. AGENTS2 content was not read. Merely encountering its path/type/blob in a complete tree inventory is not a reading or adoption of that separate guide.

These checks validate the report's two historical checkpoints. They are not a final publication lease or verification of a future ref update. The declared canonical copying, reversible overview update, final-parent preservation and actual-commit readback remain separate publication checks. This scope review does not certify an action before that action occurs.

## 6. Source-depth and review-history accuracy

The thirteen-unit table is an evidence/read-depth table, not a ranking. Its complete, partial, metadata-only and inherited categories agree with the available author/reviewer source records:

* P42 NQ/SP/OC/DG, HLE/ARV, MPK/RSO and SEP are given their actual complete-main or direct-review scopes in ACT's source and review records. Peer333 status/navigation is not promoted into a fresh proof of the later regression/MTP2/five-vertex results.
* RP/GW and MR/LC are correctly described as complete direct proofs read by the RFM author and reviewer. The earlier RP/GW reviews add no new mathematical vote. RM is route comparison; the unread remainder of WC is not used.
* BPC's FBR/NBB complete immediate-source reading is separated from its author's additional BMQ/FRA/BS/CM reading. The BPC reviewer expressly does not claim to have reread every ancestor. The report/resumption do not enlarge that scope.
* The late-intake record identifies root as the reader of the two complete GM/HM mains and marks the independent reviews/CJN primary proof as not freshly read. Their first/second-moment observations remain route context, not premises for the three new laws. This reviewer inspected that recorded scope without claiming a fresh full GM/HM proof audit.
* The legacy, defect, 3.3.10 and previously read 3.3.8/3.3.9 material retain inherited or bounded intake labels. Current tree presence is not a theorem reading.

The authorship and mathematical-review roles agree with the exact accepted objects. BPC has boundary and root as coauthors with global as its complete nonauthor reviewer. ACT has current as sole author and boundary as reviewer. RFM has global as author and current as reviewer. Root's coordination and reads do not create independent votes.

The accepted BPC and ACT v1 objects have zero required corrections in their respective complete reviews. RFM has **one actual necessary scope correction**: root first raised it, the complete independent reviewer confirmed it, the author saved a separate v2, and the reviewer read the complete v2 and actual diff before accepting it. The main's communication-blob typo is a separate metadata event.

The new report's Gaussian transcription repair and any explicitly adopted report clarifications must be recorded as **integration-report revisions**, not retrospectively inserted into any main-proof history. In particular, this does not change the zero-correction BPC/ACT reviews or make RFM's main review a zero-correction review.

## 7. Closing boundary

No report, resumption, main proof, existing review or peer file was edited by this reviewer. The only new written artifact for this assignment is this scope-review file. There was no mathematical program, simulation, graph enumeration, symbolic/formal checker or old-checker run, and no remote write.

Root formed the actual report v2, preserved v1 and saved the exact difference. The complete report v2 was read again, including all unchanged branch sections and the newly added report-revision paragraph. Its actual diff was also read completely and independently regenerated from the two bodies; it matches byte for byte.

| Final checked object | Bytes / LF / CR | SHA-256 | Git blob |
| --- | --- | --- | --- |
| intake/batch88-publication/output/batch88-report.md, corrected v2 | 16436 / 192 / 0 | 2777295c28945c071a661d750072c973697cfe53f0806f2b27508a07bf5db1cd | 08885be8e1dbad75a3d289d274b355d6b8466bf5 |
| intake/batch88-report-v1-v2.diff | 6685 / 55 / 0 | 5137df21285c107c1ff635252dd7c70d461857318e16a1098a116d0cdedd5a33 | da4feddb2fb5308727897942754ba384b56114e8 |
| intake/batch88-publication/input/batch88-resumption.md, unchanged | 12506 / 83 / 0 | 35fc06d3fb1a44604d25b6e5cb5944c028aa88b4a96a5bd904e40cb77baed354 | b32a12a7c30e9320e5ce351465c82f9a51192977 |

The complete actual-object and difference checks were completed by **2026-10-09 09:25:29 UTC**. The preserved report v1 still has its first-read identity from Section 1. The resumption body is unchanged byte for byte.

The two Gaussian occurrences now have exactly \(2R^2\). The introduction explicitly identifies thermodynamic magnetizations after fixed-\(t,h\) exhaustion. The BPC consequence chooses sufficiently large fixed \(c\) and finite \(n_*\). The ACT paragraph explicitly retains the same H/IP-H collapse sequence, fixed \(1<p<2\), uniform initial moment, original CR threshold and positive crossing mass, and consistently uses \(B_p,\delta_n\) and sufficiently large \(n\). The exact CR exponent range and associated cutoff choices remain incorporated from the linked ACT/HLE theorem; no wider threshold family is asserted.

The added revision paragraph correctly distinguishes this report repair from the earlier single RFM main-proof scope correction. It does not change any accepted proof, claim a new review vote, or conceal the first report's transcription error. No unrelated formula change appears in the actual diff.

**Closing: the exact corrected report v2 and exact unchanged resumption pass this complete integration scope/accuracy review. The accepted BPC, ACT and RFM main-proof review counts and histories are unchanged. Final publication preservation and actual-commit readback remain their separate subsequent checks.**

