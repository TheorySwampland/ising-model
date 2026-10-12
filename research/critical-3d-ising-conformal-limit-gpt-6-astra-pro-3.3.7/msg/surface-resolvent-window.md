# Surface resolvent window — formation and review handoff

Unit: **Ising 3.3.7**. Batch: **015**. Date: 2026-10-12 UTC.
Author and mathematical contributor: **root / Lacia**.
The complete original problem is **OPEN**.

## Frozen author body

The author-version-1 body is [surface-resolvent-window.md](../work/surface-resolvent-window.md):

- 19,829 bytes, 271 LF-terminated lines;
- Git blob `234cbc45f0e755bf0035b304e54778849f8b6a5d`;
- SHA-256 `9f6a101db455d3bba111d3b76203f534f277f396e2d30d7af1c84475a63dcab6`.

A complete independent mathematical review is assigned to
`/root/audit_geometry`, which did not contribute to this proof.
The final adoption decision will be in
[review-surface-resolvent-window.md](../work/review-surface-resolvent-window.md),
with any correction and final identity recorded there.
The author does not count as an independent reviewer.

## Question and formation

The starting CC plane response gives a weak sign and a finite-reveal witness but no positive normalized macroscopic response. WC gives the original all-Schwartz plane attachment envelope under the explicitly unproved \(E_\Delta\). The initial idea to bound local quadratic scores was compared with peer QR/PL/PV and not claimed as new.

Root proposed a finite physical weakening path. Its monotone covariance comparison permits the original two-point attachment bound all along the path; its exact doubled likelihood can be priced by a finite-energy variance lower bound. Root and `audit_scale` are both contributors to that companion manuscript.

For strengthening, simply using the original critical two-point function at positive coupling would be unjustified. Root therefore used the already proved TSc entrywise Riccati comparison and searched for a norm that controls its actual nonzero spectrum independent of the perturbation support. On the plane, \(G_P\in\ell^2\) when \(E_\Delta\) holds with \(\Delta>1/2\); a nearest-neighbor bond array in \(\ell^2\) maps \(\ell^4\) to \(\ell^{4/3}\). Young's inequality closes the resolvent on \(\ell^4\). This is the new operator step.

The spectral condition is sufficient, not sharp. Neither a surface phase transition nor an optimal scaling exponent is inferred when that sufficient norm bound fails.

The companion author `audit_scale` suggested extending the finite covariance response to the true positive-source MGF by writing the source-tilted pair function as truncated covariance plus the product of means. Root adopted this credited idea in SR17--19 and contributed the coefficientwise increment argument for all signed/complex source parameters. All coefficient positivity is used between real zero-field endpoint laws; no complex-field GKS statement is made.

The field transfer is supplied by an explicit uniform second-moment bound, a fixed Schwartz seminorm and the compact negative-Hermite Hilbert embedding. It is not inferred from moment convergence without tightness. The companion weakening proof itself claims only fixed-source transform/moment transfer; SR Section 8 cannot cite it as already having proved a whole-field theorem.

## The precise outcome for review

Assume only the unpaid original two-point envelope \(E_\Delta\),
\(1/2<\Delta<1\), with the original fixed \(c a^{3-\Delta}\) normalization.
For any finite nonnegative NN plane array \(r\), put
\(S_P=\|G(0,\cdot)|_P\|_2\) and \(q_r=2\sqrt2S_P\|r\|_2\).

For \(q_r\le q_0<1\), every fixed finite Schwartz-source transform changes on complex parameter compacts by
\(O(a^{2\Delta-1}\|r\|_2)\), as does every fixed mixed moment.
The original and perturbed random distributions are uniformly tight and have the same subsequential laws.
For \(2q_r<1\), the actual likelihood satisfies
\[
\log(1+\chi^2)\le
\frac{4S_P^2\|r\|_2^2}{(1-q_r)(1-2q_r)}.
\]
All supports can vary freely with the real mesh and need not remain in one physical patch.

The covariance comparison in the Riccati step is entrywise.
The source-response Loewner result belongs to the separate PO manuscript.
The likelihood in SR is the actual finite plane coupling density; it is not a replacement observer or selected-record law.

## Proof check requested

The reviewer should inspect the finite source/finite box proof first and then its order of passage to the original state, source truncation and real mesh. Particular checks are the four-direction \(\ell^2\) constant, the finite-volume nonzero-spectrum reduction, the integral factor \(1/(1-q_r)\), repeated spin labels in the complex transform comparison, the surface trace bound in the true likelihood, and strong-\(\mathcal S'\) tightness.

The manuscript does not claim that arbitrary bounded-cost plane densities, arbitrary nonlocal bond arrays, or strengthening outside this resolvent window are invisible. Its signed finite-perturbation corollary preserves endpoint ferromagnetism and adopts the companion weakening estimate only after its separate complete review.

## Source and execution record

The fixed initial remote main is
`93a401730c0d8262bf7eeeee05d8dd5cc145657a`.
Owned TSc and WC are explicitly credited in the manuscript with blob identities and actual read sections. Root additionally read TSc lines 120--370 while checking the final SR23 normalization; these include the complete inherited positive-field score, Riccati and likelihood derivation used here.

The primary DSS statement at arXiv:2107.09243v3 and the original Lebowitz six-page paper's returned text were read. The latter has incomplete formula OCR; no image-level verification is claimed. Arbitrary signed external-field domination is not required for this SR proof, though it is needed in the separately reviewed PO proof.

No mathematical code, enumeration, simulation, symbolic computation or old-checker rerun was performed for this manuscript. A short `uv run --no-project python` invocation calculated file byte count, LF count, Git blob and SHA-256 only. Tool metadata are not mathematical evidence.

Root modified only new assigned batch files and the own-unit index. The full historical index tail is to be retained. The exact unchanged prior blob set and other-unit sibling trees are checked at publication, against the latest remote base rather than by overwriting an old full repository tree.

## Author acceptance

Root actually read the complete independent review, Git blob `387d0c8747267f1c7d5a42f5e347e1f4a76c250c`, including all eight sections. Its PASS is accepted with no change to the frozen mathematical body. The two different resolvent windows, signed-perturbation interface and original-problem limitations are retained exactly. This acceptance is not an independent self-review.
