# Own Ising 3.3.3 batch97: fixed-source read-only intake

This is a bounded source intake, not an additional mathematical review or a publication authorization. The original nearest-neighbor three-dimensional critical Ising non-Gaussian conformal-limit problem remains OPEN. All six requested documents were read in full: 982 LF in total. No mathematical program, numerical experiment, symbolic checker, or new review vote was added. Every repository and frozen predecessor file was left unchanged.

## 1. Snapshot, exact scope and provenance

The immutable snapshot is 64e28baf0c56d2c56039a506192f3edc57d2a3a2, whose Git commit API identifies the true tree as ab87f253e52ea94f8c899535559aa4026790f30c. The snapshot commit's own title is “Ising 3.3.1 P30: record exact content publication and readback”; it is not relabelled here as the author commit that introduced own333 batch97. The requested own333 objects exist at this snapshot. Each was acquired with the GitHub read-only fixed-ref file API, decoded exactly and independently checked against its Git blob SHA1. The full recursive tree was read by root; this intake independently checked the commit-to-tree identity and the six fixed-ref path/blob objects, not a second recursive tree traversal.

All repository paths below have prefix research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/.

| Document | Repository suffix | Blob | Full fresh semantic scope |
|---|---|---|---|
| QNB | work/physical-quotient-negative-moment-bridge.md | d664ffdf491409d4e9ef0dc76b3ba8a674af44ee | 1–192 LF |
| QNB review | work/review-physical-quotient-negative-moment-bridge.md | 4ebf8b35aac29ea73dba5f41094d5150e2c21979 | 1–152 LF |
| QAB | work/complete-physical-quotient-small-squared-dose.md | 6d555cfc51c8504070113e458b4c5d105c87e038 | 1–237 LF |
| QAB review | work/review-complete-physical-quotient-small-squared-dose.md | 9c9fbbfa4c913bc27ad4bab0587aa5d205621215 | 1–162 LF |
| Adoption report | output/continuation-full-quotient-budget-2026-10-09.md | c0f548b26b293628eff71088b25dece4dbb1e1a9 | 1–177 LF |
| Source audit | input/full-quotient-source-audit.md | 8dadc4a3298a8ac1c7e5269e03f4c21fc9f2db0b | 1–62 LF |

The four canonical mathematical documents each contain two adoption/navigation lines absent from their frozen originals. Removing precisely canonical LF lines 3–4 recovers all four original byte lengths, LF counts, SHA256 digests and Git blobs in the audit's table; canonical-original-mapping.json records this exact identity-only check. Original author/reviewer metadata documents were not fetched or newly read here. Their contents and roles are reported only to the extent stated in the four fully read documents and the audit. In particular, the reverse-hypercontractivity paper itself was not newly read; the source explicitly discloses earlier limited abstract/version/slides access and provides the moving-reference proof internally.

The QNB and QAB author is retained_profile_continuation. Their complete reviews are both by review_native_initial_cost, each reporting PASS with zero mandatory corrections. These are two reviewed objects, not two distinct independent reviewers. The “root” in that source branch's role declarations is that branch's role; it is not automatically this intake's parent. This intake author is /root/new_unit_intake, previously an author of PB, PTA, GP, MQ and BQ and a reviewer of NCS, among other separately recorded work. The comparisons below reuse that knowledge without claiming a fresh independent review of any of those objects, or of QNB/QAB.

## 2. QNB's actual finite and complete-record statement

The experiment is the original two independent Ising replicas, their dependent allocation field q=στ, and an arbitrary centered real L2 target F(q). The examples are d and m−1 with the unchanged original source X and normalization V. A copied physical site records
\[
Z_i=(|\sqrt{r_i}\sigma_{x_i}+N_i|,
     |\sqrt{r_i}\tau_{x_i}+N_i'|,
     \operatorname{sgn}Y_i\operatorname{sgn}Y_i').
\]
Copies may share the same physical site; their noise variables remain independent. All observed magnitudes are kept. The auxiliary independent local orientation only represents the quotient experiment; it does not replace the raw physical spin experiment.

For the product balanced-Gaussian-mixture reference μ_r, QNB defines the actual density D_r and signed source density N_{F,r}, so that
\[
\mathcal J_r(F)=\int N_{F,r}^2/D_r\,d\mu_r.
\]
The reference moves with r and is not standard Gaussian. With
\[
0\le r_i^+\le r_0<1,\quad c=1-r_0,\quad
r_i^-\le6^{-1/c}r_i^+,
\]
QNB13 proves
\[
E_{\mu_-}D_-^{-2}\le\mathcal B_+^2,\qquad
\mathcal J_-(F)\le\mathcal S_+(F)\mathcal B_+,
\quad
\mathcal B_+=E_{\mu_+}D_+^2,\quad
\mathcal S_+(F)=E_{\mu_+}N_{F,+}^2.
\]
For r0=1/2, one may take r+=36r−, requiring max r−≤1/72. This is a finite, dimension-free channel comparison; it needs neither independence of the prior q coordinates nor a spatial SQ estimate. It does require the specific physical Gaussian quotient kernel and an unchanged source/target during degradation.

The fully read proof uses a common OU Fokker–Planck evolution for the reference, positive output and signed source measures. The reference potential Hessian is at least cI; the resulting LSI enters the relative-density norm differential with p'=2c(p−1). At time log6/(2c), the reverse branch goes from p=1/2 to −2 and the forward branch from 2 to 7. The proof treats crossing p=0 by geometric-mean continuity and signed N by a positive smooth majorant. These are explicit proof mechanisms in the source, not an assumed fixed-reference theorem.

For countably many copies, QNB requires the stronger-end positive L2 density and numerator sums to be finite. This pays L2/L1 uniform integrability, preserves actual output mass, allows the actual conditional projections to converge, and transfers the inverse-density bound by Fatou. The finite inequality alone does not waive those complete-record hypotheses. Independent metadata can be conditioned upon and restored where the bounds are uniform or integrable.

## 3. QAB pays the complete sums in a specified domain

QAB uses e_i=b(r_i+)², including every copied coordinate, and
\[
s_i=(EX\sigma_{x_i})^2/V,\quad
A=\sum_i e_i s_i^2,\quad T=\sum_i e_i s_i,\quad
J=\sum_{i,j}e_ie_jG(x_i,x_j)^2.
\]
Here J is the actual variance of Σe_i q_{x_i}, including its diagonal and repeated physical sites. It is not the fourth-power-kernel Gram budget Σe_i e_j G_ij^4.

The exact stronger-end coefficient sums are
\[
\mathcal B=\sum_S e_SG_S^4,\quad
\mathcal S(d)=\sum_S e_S(EX\sigma_S)^4/V^2,\quad
\mathcal S(m-1)=\sum_S e_SG_S^2\operatorname{Cov}(X^2,\sigma_S)^2/V^2.
\]
Using the attributed DL repeated-label first-root and centered-source inequalities, QAB retains the subset factorial when enlarging to ordered label sums. The resulting binomial generating functions give
\[
\mathcal B\le(1-J)^{-1/2},\quad
\mathcal S(d)\le A\frac{1+10J+4J^2}{(1-J)^{7/2}},\quad
\mathcal S(m-1)\le T^2\frac{2+J}{(1-J)^{5/2}}.
\]
Thus, for J<1 and finite A,T,
\[
\boxed{\mathcal J_-(d)\le A\frac{1+10J+4J^2}{(1-J)^4},
\qquad
\mathcal J_-(m-1)\le T^2\frac{2+J}{(1-J)^3}.}
\]
For J≤1/2 the constants are 112 and 20. The even bound is T²; it is not silently replaced by A. The complete-countable positive sums are paid in this domain, and Eμ−D−^-2≤(1−J)^-1. All-degree summation, including the actual denominator, is part of the adopted result.

On the original full Gaussian source and the existing SQ, QAB's strong plane amplitudes β_j give
\[
S_2^+=\sum_j\beta_j^2,\quad
A\le C S_2^+R^{-2},\quad
T\le C S_2^+R/\lambda_R,\quad
J\le C(S_2^+)^2R^3/\lambda_R^2.
\]
The geometry uses the already attributed PAI/QPI/QT transverse third-power bound and λ_R≥cR^1.5; GP independently already used this geometry and its growing-finite-degree result keeps its original attribution. No new critical correlation bound is claimed by QAB.

For S2+ a sufficiently small fixed constant and eventually r_i+≤1/2, the weak amplitudes α_j=β_j/36 satisfy
\[
\mathcal J_-(d_R)\le C S_2^+R^{-2},\qquad
\mathcal J_-(m_R-1)\le C(S_2^+)^2R^{-1}.
\]
Any finite ordered plane list is permitted, including repeated planes, arbitrary heights and counts growing with R. The estimate is uniform in that list and permits independent position metadata. For example α_j=a/√M_R with a fixed sufficiently small gives S2+=36²a². It does not give the same guarantee for growing M_R at a fixed individual α_j.

The source-law statement uses the original densities m±d. Their output TV is E|d_-|≤C/R in this small fixed budget. The correctly source-weighted binary information quantity is Θ=E(d_-²/m_-)≤2Jo+2Je. It is the specified mixture-label experiment, not an unproved identification of sign X. Raw two-replica records retain a direction discarded by the quotient; quotient information decay is no contradiction to raw recovery.

The fixed-law, finite-source/local-observation, free-box, full-source, full-observation and final-SQ order is preserved as specified in the sources. The spatial claims do not become all-real-scale estimates or hard-plane posterior continuity.

## 4. Comparison with FQP, BQ and PB

The report explicitly acknowledges already published QP/FQP and places the QNB/QAB “still unpaid” language at its original freeze time. It does not deny the later full-posterior theorem. It also says a QNB–NCS combination is a separate author-side candidate, outside batch97's reviewed claims.

| Paid result | Precise range | Comparison |
|---|---|---|
| QAB whole quotient | Stronger experiment with J<1, in particular sufficiently small fixed S2+ on original planes | Jo=O(R^-2), Je=O(R^-1) in its small constant regime; inverse density moments are also paid. |
| FQP with NCS | Original plane squared budget S2²=o(log R), under its same-SQ/source hypotheses | Jo=R^-1/4+o(1), Je=R^-1/2+o(1). Broader growth range, weaker displayed rates in the common small constant regime. |
| PB with BQ | PB's mixed-envelope q,x domain and BQ's full-source posterior bridge | Allows the already frozen broader L_R-dependent budgets; QAB does not automatically cover this domain. |
| QNB alone | Finite original Gaussian quotient; complete records when stronger B and S are finite | Dimension-free negative-moment mechanism. Numerator plus base-density L2 cost must be paid at a stronger precision. |

For the PB/BQ comparison, retained previously complete inputs have exact identities: PB main SHA256 f029957557de8182400e360af37a82130b7d2dbdb7b8fb1faa4cd20f00e56ef3, blob b0a0732cdad0855f2f00da462c664fff03dbfb6b; PB review SHA256 58ca97c0da9dd937860900440e9e0b925e98cdcf40170affc19e4092ef7149d3, blob 50b7ff386897bb912f391a45d5fb34b86ce708b5. FQP main SHA256 2ee74b8e86f2f19a9fe025d85b14202d61c0c9b95db9865e90b78078292ab7f1, blob b4faaacb50f7cdc212b3b3733be7888ac5a82e9e; its review SHA256 702cba214093eb9ac15d91b7a89da3261ba903ab944060a2d570c269a1df9184, blob 4f45f94b3bdf226ad83e299bdd3a5d628408699b. BQ is this reader's frozen author manuscript SHA256 93d43653d4a8732057d090d55be8b85109d047bfc7351f1d44dc60b178713363, blob 7aa5b80724a8433e5d1f9adab81fc583f498fb87; its independent review status is not inferred or updated by this intake.

PB uses L=λ/R^1.5, ℓ=log(2+L), 𝔟=Rℓ/L², q=S2/(√R L), x=𝔟q² and gives a numerator envelope C1 q exp(C0x). BQ's paid sufficient domain is that envelope tending to zero, equivalently 2C0x+log x−log𝔟→−∞ for positive q. It can allow x growing on the scale log𝔟. QAB's J<1 is a different condition. A PB upper bound on J that grows with x does not pay QAB's hypothesis.

There is also a real precision bookkeeping requirement: applying QNB to the original weak amplitudes α via β=36α changes S2 to 36²S2, q to 36²q and x to 36⁴x. It does not change the source w, V, kernel G, SQ or observed physical locations. Ignoring this inflation would give an unjustified endpoint constant or range.

The following are follow-up leads, not adopted additional theorems or new independently reviewed proofs:

1. QAB can be tested against PB's stronger-plane bubble bound, since e≤atanh(e). An actual or bounded strong J<1 may allow a broader L-dependent subdomain than QAB's stated small fixed S2+ example. This does not include every PB/BQ budget by implication.
2. To use QNB beyond J<1, one needs the stronger-end base density L2 budget B+, in addition to the NCS numerator bounds. Its positive coefficient sum is at most the corresponding overlap generating function, so the already used DL Gaussian determinant is a concrete candidate for that missing account. Batch97 itself labels the QNB–NCS combination pending.
3. For the separately announced full-volume raw-to-quotient block, no main proof or exact t-to-r convention has been read in this intake. No numerical rate is assigned to that new block here. Dimension-free QNB is a relevant channel interface only after its stronger precision, source invariance, base-density budget and complete-record hypotheses have been checked.

## 5. Remaining original inputs and execution ledger

Nothing in this batch supplies an actual positive non-Gaussian amplitude, retained-complement attachment, a full-history source budget, an all-real-mesh unique pure-power random-distribution limit, or the requested joint OS/clustering/conformal statement. Nor does it negate the model. Its genuine update is a reviewed negative-moment channel bridge and an all-degree small-squared-dose physical-quotient posterior theorem.

Acquisition and identity operations used the GitHub read-only connector, exact base64 decoding, UTF8/LF/hash checks and an identity-only two-line canonical mapping. An initial large acquisition display was truncated; it was not counted as semantic reading. The actual texts were subsequently displayed separately in complete bounded outputs and read fully. Mathematical program executions: 0. New review votes: 0. Repository/remote mutations: 0. Other frozen packets modified: 0. This packet's freeze binds six exact source copies, the raw acquisition and identity evidence, and this limited intake/read-scope record.
