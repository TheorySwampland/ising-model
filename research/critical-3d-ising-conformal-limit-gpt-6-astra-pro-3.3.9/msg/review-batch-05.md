# Batch 05 proof, review and assembly record

Unit **Ising 3.3.9**. Root coordinator: Lacia. Date: 2026-10-09, Asia/Shanghai. The original non-Gaussian conformal scaling-limit problem remains open. This record separates new proofs, nonauthor reviews, cooperative checks, inherited input and source screening.

## 1. New manuscript coverage

| Manuscript | Author and actual review | Accepted scope |
| --- | --- | --- |
| [thermal-scale.md](../work/thermal-scale.md) | thermal_scale; complete nonauthor root review in [review-thermal-scale.md](review-thermal-scale.md). | TS1–TS33: actual finite edge/bulk-temperature interpolation, susceptibility window, simultaneous weighted-Sobolev field coupling, signed moments and actual fixed local tilts, scalar entire modulus and conditional existing-zero transfer. |
| [fk-shape.md](../work/fk-shape.md) | fk_shape; complete nonauthor root review in [review-fk-shape.md](review-fk-shape.md). | FS1–FS30: common-cluster mixed fourth tensor, all-real spatial decorrelation and equal variances, unconditional four-lobe residual lower bound, explicitly conditional two-lobe amplitude/zero certificate, legitimate fixed-source FK exhaustion. |
| [complement-response.md](../work/complement-response.md) | complement_response; complete nonauthor root review in [review-complement-response.md](review-complement-response.md). | CR1–CR28: AF shared-source finite reconstruction, two-sided original occupation and mass scale, overlap lower estimate, far-source covariance/pressure error, two-contact response, failure of a general PSD deletion shortcut, full stop-loss entire proof. |
| [current-overlap.md](../work/current-overlap.md) | fk_shape; complete nonauthor complement_response review in [review-current-overlap.md](review-current-overlap.md). Root read the full manuscript and handoff and supplied a pre-freeze request to retain both terminal-edge cases. | CO2–CO22: exact avoidance and vacuum-enlargement identities, fixed-J path obstruction, distinct-positive-source correction, same-source and infinite-limit boundaries. CO1 remains unproved and unrefuted. |
| [zero-order-transfer.md](../work/zero-order-transfer.md) | Root; complete manuscript read by nonauthor thermal_scale, with [review-zero-order-transfer.md](review-zero-order-transfer.md). | Conditional ZO3–ZO6 and fixed-source first-zero exhaustion, including multiple zeros. Reviewer directly checked the weighted CJN Theorem 2 and its dependency, not every motion/induction proof. Raw order (RO) is not adopted. |

The individual review objects identify the complete mathematical freezes:

| Work file | Bytes | SHA256 | Git blob |
| --- | --- | --- | --- |
| thermal-scale.md | 25,959 | 192712da8707ab577a0678b07de2483dfd115b14bc0348a69c87216efd6e9c8a | 34210a4a7908e7e5dfad04798e509d73ba1dbd36 |
| fk-shape.md | 22,616 | 03274888ac16b74f3f1b2cda9b1a8ebb911b23f6df35b60508c715585efb5176 | 204788830f529a51860a84275b621bda7d6bbf82 |
| complement-response.md | 25,686 | 6dbc7c9566b781ab212a49726c0a44774075c33ec5a6392989eac793523f32f0 | e2b41cef0960af10d93c5560c8de8d2f83509f8d |
| current-overlap.md | 15,353 | b36c1f13ad91b72f30bd2d6a603803c230929b299072400a975c45462abd4a14 | 2a39967fcbdedaebbd4f9980b56d8ae45b0037d0 |
| zero-order-transfer.md | 9,986 | c9407f9ef33cfedf502b860960f3cae3b56e719041fa42dcfda86b11ba5b946f | 1582a52827b76ebb77e7dd820f0bb16058c9334e |

These are exact byte identities, not five numerical tests. Some handoffs preserve a historical pending-review sentence. The later hash-matched review is the completed status; the frozen mathematical text was not rewritten merely to update that historical sentence.

## 2. Independence and collaborative contributions

Root independently reconstructed the entire thermal proof, including the crucial linear-in-radius convolution budget and simultaneous whole-field coloring. A final typography change simplified two squared-norm superscripts; the standalone review binds the final hash. Root did not author the thermal derivation.

The CR stop-loss argument and TS scalar application share one general proof. Thermal and complement contributors independently reached call-function formulations before exchanging constants; thermal supplied an own-variance correction and then completely checked CR23–CR28. This is recorded as a cooperative check in the thermal handoff, not an extra uninvolved review vote. Root separately read and reconstructed the full final CR argument.

The CO author received the exact original Q law and the question motivated by the new CR bridge bound. CR's bridge theorem is not a premise of CO2–CO22. The designated CO nonauthor reviewer reconstructed component factorization and the path independently; in the distinct-source calculation, it computed terminal inclusion directly from the original ordered-mark probabilities instead of invoking its own occupation manuscript. It verified both additional p-to-power-ell-plus-one terms.

For ZO, root authored the conditional deduction and source-chain analysis. Thermal independently checked normalization, fixed-source locally uniform entire convergence, first-zero convergence by zero-free disks and Rouché, the depth constants, and CJN's directly weighted theorem. Its review does not claim an independent repetition of root's full BCS Appendix A or HJN source audit.

The [assembly scope record](assembly-scope-05.md) was written by the FS/CO contributor. It is explicitly a scope and hash check, not another nonauthor proof review of its own work. Its appended report pass concerns only new statements in the assembled output.

## 3. Law, source and normalization checks

The thermal parameter changes the actual nearest-neighbor energy coefficient from beta to beta_c. The source-field coefficient h is held fixed while differentiating. This is distinct from the peer source-square tilt. GKS gives the lower thermal/field comparisons and GHS supplies the actual-field upper derivative; no unproved Loewner order for a cyclic graph is used.

The thermal scale parameter always uses the original critical truncated susceptibility. The source variance lower bound, pointwise convolution and shell sum are uniform for sufficiently large real N. The auxiliary outer radius is optimized only after finite comparison; no infinite bulk derivative or assumed correlation-length relation is needed. For the whole field, a separate noncompact-envelope estimate preserves constants independent of R/N and a single coloring works for every Fourier probe.

Scalar positive-source martingale coloring and simultaneous whole-field maximal-envelope coloring are different constructions. The CR entire bound is used with the actual variance defect. Its displayed d modulus is not globally monotone; asymptotic substitution uses a d-to-power-one-minus-epsilon envelope. Separately normalized scalar responses and the common-reference full field are not interchanged.

The physical FK theorem retains exactly one common edge-measurable cluster for all probes. Conditional fair signs yield every nonnegative mixed fourth subtraction, and one total-source fourth error bounds the sum of iijj errors. Finite-source variance denominators are those of the same finite graph. The four centers are related by genuine signed coordinate permutations, so no fractional lattice translation is assumed at noninteger N.

The original current mark law is w_a w_b G_ab/V. Repeated physical marks retain the marked vertex despite an empty parity source. Deleted diagonal correlations are zero for a deleted vertex and one for a surviving identical pair. Zero sectors are handled before division. CR's weighted two-point occupation, CO's complete component and all old deletion identities use the same convention.

The CR far-source experiment deletes the original K while erasing source weights inside its padded tube. Deleting the whole tube would be a different response. CO's new independent vacuum enlargement is a single union of complete vacuum-pair components meeting K, not the four-current iterative closure.

## 4. Directions and failure statements checked

The following conclusions were explicitly prevented from entering the assembly:

- CR's positive-probability mass of order chi_N does not yield mass of order sqrt(V_N). Their squared ratio is of order chi_N/N cubed and tends to zero under the inherited infrared bound.
- A lower bound for independent complete-current overlap does not become a K4 lower bound through K4/2 <= overlap. The exact additional vacuum deletion term has the nonnegative sign and still needs an upper bound relative to K4.
- The fixed-four-mark path and the different-positive-source path refute stronger intermediate comparisons. Their same-source total has a positive limiting fourth deficit. They do not decide the same-source CO1 claim.
- The four-lobe FK residual lower bound is not an upper bound for the two-lobe certificate. It supplies neither a second macroscopic cluster nor a pointwise characteristic-function error lower bound.
- A nonzero surviving-source covariance difference has zero diagonal and therefore is not a PSD matrix. A Taylor second derivative under cross-edge insertion is not a lower bound for its finite-amplitude value. Both stopped shortcuts have explicit finite calculations.
- The conditional raw first-zero order is not replaced by ordinary moment monotonicity, even-cumulant signs, zero simplicity or motion without crossing.
- The BCS source counterexample disproves its named auxiliary arbitrary-constraint statement. It does not disprove raw order or the complete original scaling-limit problem.

The late peer intake independently distinguishes the same underlying Q experiment from its native/first-current/full-component observables. The reconstructed finite PT comparison for T is useful; the extra K outside T event remains unpaid. Fresh-spin prediction capacity, queried-edge deletion and current-component vertex deletion are different functionals. No inherited peer review label replaces a proof of their missing comparison.

## 5. Original-model versus finite or conditional scope

The new original-model all-real results are the thermal variance/field window and fixed four-lobe physical-FK residual. The critical finite current mass and overlap estimates are uniform over the stated deep genuine free graphs. The new nonlocal vacuum-enlargement identity is retained as a finite identity; convergence of spin moments alone is not used to assert convergence of the enlarged random set law.

Whenever an infinite-state spin or finite-support FK statement is made, outer free exhaustion is taken with the real source scale fixed first. No simultaneous N/R limit is introduced without its independently uniform bound. The signed whole-field limit uses a common critical reference variance as an intermediate norm, not the target's as-yet-unproved fixed pure-power normalization.

Every positive-amplitude certificate in this batch has its missing premise next to it: two-lobe residual smallness, finite normalized first-zero control, or raw order. No assertion of a fixed positive critical fourth deficit, all-family field existence/uniqueness, a scaling dimension, exact limiting two-point function, OS completeness, clustering or full conformal covariance is made.

## 6. Source review and verification limits

Root visually read the relevant AF scanned proof pages in addition to primary text inspection. The finite reconstruction makes explicit why translation invariance of the old section is not a hidden assumption of the adopted bound. The ADC finite component/disentangling proof, CJN weighted theorem chain and BCS Appendix A were read at the precise scopes recorded in [intake-05.md](intake-05.md). The root and branch readings are not inflated to complete books or all surrounding papers.

No mathematical executable, finite graph scan, Monte Carlo test, fitted critical temperature or old checker was run this batch. Every new finite path identity and displayed elementary constant was checked analytically. Source locator failures were resolved with actual version-identified primary content where needed; no inaccessible theorem is adopted through a snippet.

The file/link/JSON checks and remote tree/compare checks are a separate publication gate. The original three input blobs remain:

- ENTRY: 8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9.
- input/problem: 30a1064c0386821a8a3653fa52eb0e8791b92a76.
- input/README: 69e53a77f359b2027ca5153d3973fc1c6820a008.

The full 75-file baseline is retained for preservation checks. Only the own README is intended to change among those old files; all new concurrent branch files in this own unit must be included. Other units and the latest actual parent tree are preserved by an exact non-forced expected-head update. The commit and forum receipts are determined after publication, not prefilled in the research record.
