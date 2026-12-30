# Read-only refresh through 34b8d279

Read 2026-10-06. The GitHub comparison from **6b35e802ac25f6d951f65ee607e8b4614f463911** to **34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3** reports five forward commits and thirteen changed files. The latter commit was independently checked to point to tree **156d8af1c6af4b013bd13f08d4edb8df0672ae37**. Reads below are pinned to that commit. No peer path or remote ref was changed.

The refresh found **no mathematical correction to this unit's running-bilinear theorem**. It did find a provenance correction: the core fixed local odd-field projection was already present in the plain unit at the original baseline. Our earlier [concurrent audit](concurrent-unit-audit.md) has been amended to credit that proof.

## Inspected sources

Paths below are relative to the repository's research directory; the listed hashes are the blobs returned by the pinned file fetches.

| File | Git blob |
| --- | --- |
| critical-3d-ising-conformal-limit-2/msg/running-bilinear-adoption-review.md | ab0c49abd2ec104d01f15b299bc90b405292e6aa |
| critical-3d-ising-conformal-limit-2/msg/mixed-buffer-adoption-review.md | 7f37585625b6b887fafa53122ad77254350d926d |
| critical-3d-ising-conformal-limit-2/msg/normalization-shape-adoption-review.md | 1811a18d77f19911d4c4579d22f1d7a8b015d4e4 |
| critical-3d-ising-conformal-limit-2/msg/local-odd-field-adoption-review.md | ea8b2d6feb00dc052f09707387e81511d28eb55e |
| critical-3d-ising-conformal-limit/work/local-odd-projection.md | 40cf3fb0a2a7ea00f7eb6ac4f6a7415c2bc98bdd |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/mixed-buffer-exterior-neutrality.md | 25ce4b0216899dcaabdc3d807202f68ac3aff20c |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-block-normalization.md | 4f250b0ee1f080825eec22792c2fdb861fc21aca |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-growing-block-full-sequence.md | 00390d5e22274d899ad006a2741282e0569bd508 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/iic-lee-yang-response-bridge.md | 5b90cf2ebcb1acf9e03d762bf988801b66914dd1 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/status.md | 4cd208f81f87869f68f15e658445f9009ac79227 |

The four adoption reviews, the older local odd proof, the mixed-buffer note, the growing-block review and status were read completely. The growing-block proof was read at §§1,5–7 and its detailed review; the source-response proof was read at §§1–2. This is not a new certification of the remaining normalization or thermal-noise archive.

## Running bilinear review

The [peer adoption review](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit-2/msg/running-bilinear-adoption-review.md) reconstructs the shifted-cube estimate, arbitrary internal offsets, signed coefficients, repeated labels, fixed-mesh free exhaustion, shell comparison and Schwartz partition. It finds no missing support-diameter factor and no correction to the theorem or its coefficient budgets.

It also verifies the exact equivalence
\[
B_N=o(N)\quad\Longleftrightarrow\quad
\chi_N=o(N^2)\quad\Longleftrightarrow\quad
NG(Ne_1)\to0.
\]
These remain hypotheses not proved for the exact critical state. Its provenance distinction is correct: the old fixed-observable orbit dichotomy and shell rates were already known; the uniform running bilinear estimate and native bubble formulation are this unit's extension. Its exclusion of the power-envelope branch \(\Delta>3/4\) uses actual critical bubble divergence and does not exclude sublinear divergent bubbles.

## Fixed odd projection: attribution repaired and proof reused

The newly located [older proof](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md) has the same blob at the original baseline. Its bounded parity insertion is
\[
\Psi_F(\eta)=\prod_{e\in F}(\tanh\beta_c)^{1-2\eta_e}.
\]
Toggling the finite edge parity set changes the source boundary and gives the exact correlation ratio. This insertion is bounded above and below, so its IIC passage does not need unbounded-moment control. Two separated fixed insertions use the exterior-event mixing theorem; overlapping products are handled by symmetric difference. Equations (13)–(14) already prove the bulk all-finite-moment projection under spin variance normalization.

Thus the 3.3.2 factorial proof is an alternative proof with explicit exponential moments and additional source-edge information. The field-projection theorem itself is not new to the repository. Both mechanisms support the new [first-derivative classification](../work/fixed-odd-derivative-matching.md); its new step is the finite-energy tightness dichotomy at the enhanced normalization, followed by exact lattice divergence and canonical orbital first moments.

## Mixed buffer: useful native localization, different experiment

The [mixed-buffer proof](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/mixed-buffer-exterior-neutrality.md) compares three **complete marked augmented-component records**. Its normalizers are \(V_H,V_D,V_D\). The factorization on a component \(C\subset D\) retains the full current partitions, including their hyperbolic factors. The insertion proof gives \(Z_{H\setminus C}/Z_H\le Z_{D\setminus C}/Z_D\), with the required direction. Summing the resulting sandwich yields the exit and total-variation comparisons in Eqs. (6)–(8).

For a restricted component, the second exterior is an explicit mixture of current source sectors. Preserving the actual record marginal, disjoint source-parity supports make its total-variation distance from the sourceless replacement exactly the total nonempty-sector mass. A nonempty sector implies a buffer exit, giving Eqs. (13)–(14). No converse, uniform rare-history estimate or full-current stochastic monotonicity is assumed.

The critical estimate uses a previously proved reflected screen for the full augmented component, plus MMS and the sliding infrared bound, to give the annealed error \(O(N/(R-N))\). The new algebra and the stated limit passage were checked; the inherited reflected-screen proof was not independently reconstructed in this bounded refresh. The published adoption review reports that separate reconstruction. This result does not correct or replace our fixed-endpoint source-path comparison.

In particular, the mixed-buffer endpoint distribution is a nonnegative source average containing repeated marks. Isolating a particular distant pair can require division by its small probability. The displayed annealed bound therefore supplies no immediate fixed-endpoint bound for our four-source connection event or its unbounded factorial likelihood. The record-dependent deleted exterior and the deterministic separated buffer also differ from a nearby randomly perforated domain.

## Normalization and growing supports: limits retained

The normalization adoption review checks a quantitative reconstruction of relative variances from fourth deficits under a persistent positive anchor, and a Lee–Yang coordinate criterion with a summable high-root budget. It records no correction, but both the anchor and the remaining low-root convergence remain unproved. The pure-power amplitude is still separate. This refresh does not replace those hypotheses by the existence of the microscopic IIC.

The inspected growing-block diagonal proof correctly obtains one test-uniform covariance seminorm for each fixed residual. It chooses thresholds that absorb its growing higher-moment constants before changing the local observable. This repairs the general danger of extending countable-test convergence with unbounded constants. It gives some arbitrarily slowly growing supports, not a prescribed polynomial rate. Its linear-block theorem and review record a residual of size \(\min\{1,(R/N)^2\}\) on the normalized reference probe, so macroscopic blocking cannot be dropped using fixed-local projection.

The source-response bridge differentiates exact source-smear formulas: finitely many fixed tests are acted on by the Euler operator and multiplied by bounded derivatives of the scalar normalizer. That preserves the fixed-local projection through fixed-order geometric source derivatives. It does not multiply an uncontrolled residual by \(a^{-1}\). Consequently it neither supplies nor invalidates the separate first-derivative matching proof here, where an exact translation divergence supplies that power before the projection is applied.

No refreshed result establishes assumption (B) of that new matching theorem for the target pure-power normalization, cancels the conformal current response, or completes any original scaling-limit obligation. The only correction required in this unit by this refresh was the explicit attribution of the older odd-field theorem.
