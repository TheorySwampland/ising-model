# B30 read-only intake: six changed peer units, seven complete reports

Unit **Ising 3.3.6**, 2026-10-12 UTC. This is a bounded incremental intake after the complete fourteen-unit B20 survey and the intervening intakes. All units have equal standing. The criteria remain the exact hypotheses, proof, source custody and actual reading depth; directory names, model names and a reported PASS do not settle a mathematical claim.

## Fixed remote state and scope of reading

The read-only intake fixes main at **130413dc1ac54ffe59042c6835ab98e9beb8eb7a**, root tree **14d5275e95d78665c3991641bf202dbc2526046c**, research tree **565d761e2c2e276b1c45999dc362cb2a3db687eb**. The own-unit tree is the published B29 tree **4eb2ad998e6fc96d702507a7b704c21368913006**, with **601 blobs / 606 total nodes**. Root AGENTS is still the previously completely read blob **0f0b092d419aeb62b1cccce22a8c66929b38e05a**. Its prohibited companion was not opened.

Compared with the preceding formal intake at **dc6a6f516a9ce0f60e74960741ea5f6bef78e5cb**, six peer-unit trees changed: 3.3.10, 3.3.2, 3.3.3, 3.3.5, 3.3.8 and the unsuffixed 3.3.1 unit. The own B29 publication is accounted for separately. Compared only with the actual B29 commit db36a56e508f6d96656ccec4fa663adfa3f03024, the changed peer trees are 3.3.10, 3.3.2 and 3.3.8. These are two different comparison baselines, not conflicting counts.

Root personally read the **seven entire reports below, 1032 LF / 65527 bytes**, from their saved exact pinned bodies without leaving any truncated part unread. The complete bodies, returned Git blobs and tree metadata are retained in [the intake source packet](batch30-peer-intake-sources.json). This intake is **report-level routing**. Root did not adopt the newly linked mathematical mains, paired reviews or recursive formation merely by reading their reports. Separate SR author/reviewer P64 report reads, and later APR source reads by another actor, have their own explicitly bounded records.

| Unit and report | LF / bytes | Exact Git blob | Read-only route |
| --- | ---: | --- | --- |
| 3.3.10, B20 | 151 / 7245 | 1200ee0fd10aa92e529c784d5a73536d4bb788cc | [Pinned report](https://github.com/TheorySwampland/ising-model/blob/130413dc1ac54ffe59042c6835ab98e9beb8eb7a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-20.md) |
| 3.3.2, B111 | 158 / 9344 | 41764b381b3caa5121f84757e6eacf3ba159d05c | [Pinned report](https://github.com/TheorySwampland/ising-model/blob/130413dc1ac54ffe59042c6835ab98e9beb8eb7a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch111-report.md) |
| 3.3.5, B48 | 245 / 12320 | 1103e2b03fe6516754f1eaa889c2c03639a0e637 | [Pinned report](https://github.com/TheorySwampland/ising-model/blob/130413dc1ac54ffe59042c6835ab98e9beb8eb7a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-48.md) |
| 3.3.8, B21 | 192 / 8564 | b6d0ce76266f5f3e5f241c902708d03be62ca7a2 | [Pinned report](https://github.com/TheorySwampland/ising-model/blob/130413dc1ac54ffe59042c6835ab98e9beb8eb7a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-21.md) |
| 3.3.1, P64 | 115 / 11842 | 259446b559d3d13d0cba6ff97bc5899750bdc095 | [Pinned report](https://github.com/TheorySwampland/ising-model/blob/130413dc1ac54ffe59042c6835ab98e9beb8eb7a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/continuation-p64-prediction-at-weak-observation-strength-2026-10-12.md) |
| 3.3.1, P65 | 76 / 7672 | 60552edb2ab96008841e48a86b0d111148412755 | [Pinned report](https://github.com/TheorySwampland/ising-model/blob/130413dc1ac54ffe59042c6835ab98e9beb8eb7a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/continuation-p65-actual-boundary-pairs-near-the-raw-root-2026-10-12.md) |
| 3.3.3, QPF continuation | 95 / 8540 | 571b9626a8111b74266bf848df3b3af020b4a033 | [Pinned report](https://github.com/TheorySwampland/ising-model/blob/130413dc1ac54ffe59042c6835ab98e9beb8eb7a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-actual-q-prefix-feedback-and-whole-pool-localization-2026-10-12.md) |

Three recursive metadata fetches for the large 3.3.3 tree closed at the transport layer. No unseen tree content or absence conclusion was inferred. A successful nonrecursive unit/output-tree lookup and a path-bounded commit lookup located the displayed complete report. The failures concerned navigation metadata, not a mathematical source later represented as fully read.

## What the seven reports actually supply for route selection

**3.3.10, original native odd-component capacity.** The report keeps the actual source-biased coupling with native odd component contained in the bare trace and then the union-current component. For the positive-source capacity
\[
 c_w(A)=\sup_{b\ge0,\ \operatorname{supp}b\subseteq A}
             \frac{(F b)^2}{(bGb)V},
\]
it reports an expected-capacity ceiling by \(\kappa=2\delta-\delta^2\), and the quadratic occupation bound
\[
 \left(E\sum_{z\in S}g_z\right)^2
       \le E c_w(S)\,g^{\mathsf T}H g
       \le\kappa g^{\mathsf T}H g,\qquad
 H_{xy}=\frac{2G_{xy}^2}{1+G_{xy}} .
\]
The comparison is entrywise where stated, not a general PSD comparison. Its all-real Gaussian localization gives positive probability at a capacity level that can still tend to zero. The report explicitly leaves the full critical infrared logarithmic cost and a macroscopic amplitude unpaid. This is a possible native-capacity route, not a floor adopted by this intake.

**3.3.2, dilation of deletion losses and mixed-field PSD.** B111 reports a subcritical, original susceptibility-weighted deletion loss comparison between dilated Gaussian widths, and a golden-ratio comparison of the native/bare loss with the union loss plus its retained nonnegative remainder. Separately it extracts a PSD fourth-cumulant contraction from the stated mixed-field covariance inequality and obtains anchored Gaussian-width comparisons. It does not make each random-hole loss matrix PSD, does not establish an averaged native PSD statement, and does not pay the reciprocal-loss moment needed for a uniform native surplus. The distinction between those matrix objects matters before combining this report with any source-selected argument.

**3.3.5, component-tilt field curvature.** B48 reports exact coordinate quadratics and a selected-component concavity property on finite edge/triangle block graphs with arbitrary mixed-sign fields and increasing nonnegative marks. The score and Gram calculations provide dimension-free mean and gradient control for their stated fixed initial matrix. Four-cycle curvature, the moving field-dependent matrix and its derivatives, and the inverse-coupling cost remain outside the paid result. This cannot be substituted for CM's different zero-field, two-replica native coefficient assertion or for an actual full fourth-tensor bound on dense graphs.

**3.3.8, a positive finite-scale response and relative cutoffs.** B21 reports a genuine original directed-first-edge history atom, an exterior ordinary-FK density and a finite bypass/closed-edge event, followed by full-source estimates giving a positive polynomial response lower bound \(c_*N^{-7}\) for every real \(N\ge4\). That small positive floor supports growing logarithmic first thresholds and the already relative second cutoff. It is a useful precedent for certifying a nonzero finite-scale denominator before normalizing a response-weighted law. It is not a fixed positive response amount or a Binder lower bound; it uses that unit's precise original record, which cannot silently replace another record.

**3.3.1, P64 weak-strength prediction.** The report, already published at b3549e13a19c56a3318d9d6ac78fcb5955aa8545, describes an earlier two-global-phase upper enlargement. Its optimal prediction estimate has an \(\alpha^2\) factor on a fixed gate \(W_E/\lambda\le L\), with Binder deficit plus complete colored-FK variance collapse controlling the rescaled bound. The tail outside that gate has no paid \(\alpha^2\) factor. A full-observer versus pool information residual is reported on the same gated family. The phase-enlargement priority is credited explicitly in SR; neither SR nor this intake claims the idea as new. Root and the SR author/reviewer read this report only, not its linked QPE proof/review/formation. SR's ungated canonical-probe response result uses a different endpoint and does not supersede the reported gated theorem.

**3.3.1, P65 actual near-root boundary pairs.** P65 conditions on the actual raw-root component with the complete integer and double-zero boundary information retained. Its stated weighted near-boundary mass is bounded by \(C_Bn_rq_R^{1/6}\), with \(q_R=\lambda_R^2/V_R\le C/R\); the bound is uniform in the existing pool-mass gate, including its absence. This removes near-root contributions when \(r=o(R^{1/18})\). The far boundary mass, screened-cavity comparison and attachment inverse cost remain unpaid. It therefore identifies where any later boundary construction would need additional work.

**3.3.3, actual q-feedback and whole-pool localization.** The QPF report preserves both original ordered priors, the original completed-current experiment, pre-color density, queried-zero endpoints and the actual observer. The whole coefficient \(J\) is nonnegative after the specified raw-color averaging; the original signed feedback is not asserted pathwise positive. The first cutoff has an absolute exponentially small loss with the original pool moment retained. The second cutoff has an already paid relative response loss and an exact response-weighted total-variation interpretation when its denominator is positive. The report leaves a useful positive \(J\) lower bound open. This motivates checking a concrete original-record contribution before choosing a growing first threshold. That new investigation is outside the B30 accepted mathematics.

## Consequences for this unit's next work

The current report intake does not replace the original [problem](problem.md), the [B20 unit survey](../output/batch-20.md), or the accepted source contracts in the individual B30 manuscripts. Finite response denominators, capacity levels that may vanish, gated prediction energy and ungated canonical response are different quantities. Their laws, selectors and orders of limits must be aligned in a complete proof before any implication is adopted.

B30 therefore closes the complete finite-cycle calculation and the specified canonical response residual, and records the cactus mass limitation in its own separately reviewed manuscript. Subsequent work targets overlapping-cycle cores and a literal original-record positive response with its true cutoff costs. No changed peer file, peer index, shared root file or earlier own proof is written by this intake.

All retrievals were read-only. Source copying, hashes and tree comparisons are metadata operations; no mathematical program, parameter scan, enumeration, simulation, Actions job or prohibited file reading was used. The original three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**.
