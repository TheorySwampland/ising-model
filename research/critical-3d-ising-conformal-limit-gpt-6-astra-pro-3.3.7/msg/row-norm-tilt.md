# Row-norm tilt: author handoff and provenance

**Unit:** Ising 3.3.7. **Batch:** 009. **Role:** root, author of this corollary.  
**Date:** 2026-10-09 UTC. **Author packet status:** frozen for separate review.

## 1. Exact author input and result

Main proof: [work/row-norm-tilt.md](../work/row-norm-tilt.md), 16,651 UTF-8 bytes, 240 LF, SHA256 **b685ded532f69d02a9b114300545d1c6e4c6623bafb5ec7dd2e457c1b7575ff8**, Git blob **c94aa427624abf243bc853e9954474190a1bfe13**.

The statement and proof are RT1–RT18. At criticality in dimension three or four, the Gaussian-source critical quadratic tilt has an actual absolutely summable nonnegative pair interaction whose supremum row sum goes to zero for every real source scale. Its own standardized fourth deficit is at least \(12/25\), by the new LYS theorem. If the original deficit goes to zero, the two standardized scalar laws stay apart by at least \(3/(25\sqrt{15})\) in \(W_2\) and \(12/21875\) in total variation. The condition is unconditionally paid in dimension four along integer scales, including the full Gaussian Schwartz tail, using ADC Proposition 1.4.

The original three-dimensional deficit is unknown. The full target remains OPEN. A non-Gaussian changed law is not an original-model witness.

## 2. How the candidate formed

Root first proposed a four-dimensional calibration to the independently developing IIC intersection argument: fixed-root infinite intersection can coexist with Gaussian macroscopic fluctuations. Root is therefore a contributor to that IIC scope refinement, not its independent reviewer.

After the Lee–Yang author derived a candidate critical-tilt deficit floor, root noticed a distinct calibration on the Hamiltonian itself. Critical susceptibility divergence makes the rank-one interaction row norm \(W_N/v_N\) small, although the same added interaction acts critically on its collective source. Root proposed combining this with a four-dimensional Gaussian regime and explicit law-distance bounds. The Lee–Yang author had not derived the row-norm assertion or the Gaussian-tail argument and only supplied the independent LYS result and its source-overlap warning.

Root then checked Camia–Jiang–Newman directly. Their critical Curie–Weiss mechanism already supplies the qualitative Gaussian-to-non-Gaussian phenomenon. It is explicitly credited at the start of the proof. The present delivery is the Gaussian-source row norm and quantitative law separation, with full tails and exact original/changed-state distinction; no literature-wide priority is asserted.

For the row limit, an initially considered Gaussian convolution asymptotic was unnecessary. RT8 uses a finite-distance susceptibility lower bound and elementary Gaussian summability, avoiding a rate, regular variation, or a claimed critical power. For the noncompact source, root adapted the existing Gaussian-Poisson spectral comparison from the own scale-density note and proved its dimensional form explicitly.

For distances, a fourth-moment difference alone would not control total variation without uniform integrability. RT9–RT12 pay the sixth and eighth moment bounds through the Lee–Yang product and coupling inequalities. Normalization is separately by each law's actual variance, so the distinction cannot be an amplitude-rescaling artifact.

## 3. Exact same-batch prerequisite

The full LYS author manuscript was read in two untruncated ranges, lines 1–210 and 211–401, after an earlier combined tool response had truncated. The completed manuscript subsequently matched the author's frozen identity:

- [work/lee-yang-spectrum.md](../work/lee-yang-spectrum.md): 24,599 bytes, 401 LF, SHA256 **7d0954f9fe2e021f520ad8341ccb4cba5a1d8e2b0462c0d827043fa64c6279ee**, Git blob **862e7464635531f23ac828e978795f93358b12d3**.
- Needed statements: LYS5's \(12/25\) floor; LYS8's classical normalized product; Section 7's bounded positive-source thermodynamic passage. The passage is dimension-free once the specified free state is given.
- Root checked the moment-flow formulas and use of the quotient quantity, but did not originate LYS19 or the exact extremizing calculation.
- A separate noncontributor, radial_spatial009, is assigned to full independent review of the LYS packet. This corollary's final adoption is conditional on that review being complete and accepted; the author freeze does not itself claim its outcome.

No conclusion from the RS branch is a mathematical premise. RS appears only in the research interpretation, to distinguish its spatial path hypotheses from a bare row-norm assertion.

## 4. Source reading scope

All readings below were on 2026-10-09 UTC, from the fixed article versions linked in the proof.

**CJN, arXiv:2111.05146v2.** Root read the opening model definitions, equations (6)–(14), the complete Theorem 1 statement and Remarks 1–3, including the infinite-state block interpretation. The later classification proof is not used as a theorem input and was not fully read by root. The qualitative critical-tilt phenomenon is credited to CJN; our proof of distances uses LYS plus direct inequalities.

**ADC, arXiv:1912.07973v4.** Root read the Ising setup and the exact block variance and test normalization, equations (1.14)–(1.19), full Proposition 1.4, and the complete Section 6.3 proof, equations (6.44)–(6.58). A combined source/proof output truncated; a dedicated later retrieval displayed the whole Section 6.3 argument through its conclusion at the rendered line 1286. Its mathematical role is precisely RT18 for a fixed compact \(f_K\) in dimension four. Root then corrected an initial draft's equation-number reference from (1.3)–(1.4) to (1.14)–(1.15) before author freeze. No claim is made to have newly re-proved ADC's earlier multiscale theorems.

**DCP, arXiv:2404.05700v2.** Exact Ising versus \(\varphi^4\) model definitions, the complete statement and proof of Theorem 1.8, and Remark 1.9 were read. The input used here is critical bubble divergence in dimensions three and four, implying susceptibility divergence because \(0\leq G\leq1\). The antecedent Theorem 1.3 is an established published input; this batch does not claim to reconstruct its whole proof.

**Own SD.** Fresh read of Sections 2–3 in [work/scale-density.md](../work/scale-density.md), 15,092 bytes, 358 LF, SHA256 **09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1**, Git blob **b0354a4e162e9373efef280f10a35c5fbd24708a**. The full dimension-\(d\) comparison actually used is re-derived in RT13–RT16. No old check was rerun.

The source links and dates identify the public article versions. Tool response IDs are not used as archival citations. No other unit's new theorem is a premise of this corollary.

## 5. Review and execution boundary

This is an analytic corollary. There is no numerical test claiming to settle the thermodynamic limits, critical divergence or four-dimensional Gaussianity. Metadata hashing and a Markdown-delimiter correction are formatting/identity operations, not mathematical checks.

The first file creation lost some inline TeX delimiter backslashes through a JavaScript string; root inspected the written file, restored the delimiters, corrected the bibliography's literal “(near)”, and reread the affected proof before freezing. The displayed formulas and logical argument were unchanged by that formatting repair.

Independent review is assigned separately after the reviewer finishes the more substantial RS manuscript. The reviewer must inspect the LYS dependency, actual DLR interaction, all-real row-limit order, moment-to-distance constants, spectral Gaussian tail, compact cutoff and variance comparison, and four-dimensional-only unconditional separation. Author and reviewer identities must remain distinct.

The intended publication includes this proof and handoff, its later review, the batch synthesis, and the common source/verification record. A final receipt must identify the actual committed bytes and preserve all concurrent repository paths.
