# Current research status

Generated from [research-plan.json](../input/research-plan.json); reviewed 2026-10-04, baseline `1840897ac3b1bbfa3254aeeddf0844a6f51a7b25`.

**Original target: unresolved.** This status is an evidence/decision overlay, not a new proof. Historical proof bodies and source records remain preserved. Old declarations importing a disputed input are superseded by the qualifications below.

## Source alert

CJN v2 constrained auxiliary inequality (43) has a reproduced counterexample. Its main coupling-monotonicity assertion (7) is **not refuted**, but no repaired proof was verified here. Imports of (7) are conditional. Alternating Ursell signs are a separate input and are not withdrawn.

Read the [reassessment](../work/reassessment-2026-10-04.md) and [CJN-free current repair](../work/cjn-free-response-repair.md) before importing the recent thermal chain. The repaired finite sparse bound keeps constant 16; it does not establish raw-defect domination along a weakening path.

## Original obligations

| ID | Requirement | State | Remaining gap |
|---|---|---|---|
| O1 | A fixed pure power and one normalization constant, with 1/2 < Delta_sigma < 1 | open | Selected scales and chi_N normalization do not prove regular variation, remove slow factors, or establish the strict exponent. |
| O2 | Full S′(R^3) convergence without subsequences and all Schwartz mixed moments | open | Tightness, nonzero normalized tangents and along-subsequence Schwartz moment convergence are rechecked; a unique full limit at the prescribed normalization remains unproved. |
| O3 | Non-Gaussianity of the specified limiting field | open | No volume-uniform positive fourth defect or equivalent native meeting lower bound on the prescribed critical lattice has been proved. |
| O4 | All required OS axioms, Euclidean invariance and clustering for the final field | open | Every susceptibility/fixed-smear normalized tangent now has a separate direct Euclidean-symmetry and all-plane reflection-positivity proof. The specified fixed-power full limiting field and the full target conjunction are still missing. |
| O5 | Smooth separated n-point functions, normalized S2 and covariance under every permitted Moebius map | open | Separated analytic moment representatives are rechecked for normalized tangents. No special conformal covariance or full hierarchy for the prescribed fixed-power final field has been established. |

## Affected and reusable claims

The pending spectral-cutoff proof/check/report are restored byte-for-byte, with their original explicit hypotheses. A separate direct audit now proves Euclidean symmetry of every normalized critical field-law tangent using only a coordinate spectral cone and a nonradial envelope; the angular induction starts at the vacuum. The earlier radial/round-cone proof chains retain their historical conditional status. This advances the symmetry component of O4, not its full target conjunction. The native-current O3 work, source normalization, existing boundary/FK obstructions and CJN quarantine are preserved.

| Claim | Current scope | Dependencies | Proof locators |
|---|---|---|---|
| CURRENT_HESSIAN: Eight-chain mixed Hessian upper bound, with constant 2 after source contraction | Rechecked proof | CURRENT | [cjn-free-response-repair.md](../work/cjn-free-response-repair.md), [current-hessian-bound.md](../../critical-3d-ising-conformal-limit/work/current-hessian-bound.md) |
| | The predecessor already contained this repair. The new note reconstructs the component proof and checks the marked-edge occupation identity independently. | | |
| SPARSE_BOUND: All-probability sparse-bond minorant, including constant 16 | Dependency repaired | CURRENT_HESSIAN | [sparse-bond-response.md](../work/sparse-bond-response.md), [cjn-free-response-repair.md](../work/cjn-free-response-repair.md) |
| | Replace only the CJN-based Hessian argument in the old proof. Its finite conclusion and constants survive without CJN7; the old source attribution is historical. | | |
| ADAPTIVE_RATE: Clipped-selector adaptive thermal-rate square bound | Rechecked proof | CURRENT_HESSIAN | [thermal-stability.md](../../critical-3d-ising-conformal-limit/work/thermal-stability.md), [cjn-free-response-repair.md](../work/cjn-free-response-repair.md) |
| | Instantaneous rate bound only. Original-to-weakened defect domination is not supplied. | | |
| RAW_MONOTONICITY: Raw D4 domination after weakening/deletion and the monotone square budget | Conditional: unresolved input | CJN7 | [ursell-monotonicity-domain-control.md](../work/ursell-monotonicity-domain-control.md), [finite-bond-resummation.md](../work/finite-bond-resummation.md) |
| | Exact one-edge Gibbs reweighting and the algebraic D4(V) parabola remain valid; their monotone lower/square-budget conclusion needs the disputed input. | | |
| DELETION_LINEAR: Linear-in-number many-source deletion budgets | Conditional: unresolved input | RAW_MONOTONICITY | [many-source-deletions.md](../work/many-source-deletions.md) |
| | Single-cluster deletion identities and earlier nonmonotone continuity estimates are not refuted. | | |
| WEAKENING_WINDOW: Original-D4-controlled complete weakening and its growing window | Conditional: unresolved input | SPARSE_BOUND, RAW_MONOTONICITY | [thermal-response-metric.md](../work/thermal-response-metric.md) |
| | The instantaneous weighted response bound is repaired; integration using D4(K-theta h)<=D4(K) still needs CJN7. | | |
| ENERGY_INDEPENDENCE: The recent finite-tilt route to full energy/spin independence | Conditional: unresolved input | RAW_MONOTONICITY, SPARSE_BOUND | [weak-thermal-tilt-independence.md](../work/weak-thermal-tilt-independence.md) |
| | Its energy exponential estimates and FK curvature facts have separate valid arguments. A narrower predecessor Coulomb/Holder route already proves an analogous conditional independence statement; it has not been fully re-audited here. | | |
| STRENGTHENING_UPPER: Upper fourth-tensor resolvent transport under strengthening | Retained portion | SIGNS | [ursell-resolvent-strengthening.md](../work/ursell-resolvent-strengthening.md) |
| | Upper bounds in (6)-(7) use signs, not CJN7. The LOWER assertion D0<=Dt in (9) is excluded from this retained claim. | | |
| POSITIVE_BOOTSTRAPS: Positive-strengthening parts of the transitive and nonuniform bootstraps | Repaired dependency chain | SPARSE_BOUND, SIGNS | [transitive-thermal-bootstrap.md](../work/transitive-thermal-bootstrap.md), [nonuniform-thermal-bootstrap.md](../work/nonuniform-thermal-bootstrap.md), [free-state-local-thermal-window.md](../work/free-state-local-thermal-window.md) |
| | The positive differential/barrier argument is unaffected after the Hessian repair; use U>=0 and Uiiii=2 for the onsite bound. Model growth/platform/small-defect assumptions remain explicit. This does NOT retain their signed/weakening add-ons. | | |
| SIGNED_WINDOWS: Signed sandwiches and free-state two-sided windows as written | Conditional: unresolved input | WEAKENING_WINDOW, RAW_MONOTONICITY, STRENGTHENING_UPPER | [signed-thermal-neighbourhood.md](../work/signed-thermal-neighbourhood.md), [transitive-thermal-bootstrap.md](../work/transitive-thermal-bootstrap.md), [nonuniform-thermal-bootstrap.md](../work/nonuniform-thermal-bootstrap.md), [free-state-local-thermal-window.md](../work/free-state-local-thermal-window.md) |
| | The strengthened upper model is controlled; disputed raw domination and the lower-model weakening proof cannot be smuggled back into the signed result. | | |
| ODD_CORES: Same-source odd-union / physical-meeting comparison | Rechecked proof | CURRENT | [parity-core-source-comparison.md](../work/parity-core-source-comparison.md), [rooted-parity-corridors.md](../work/rooted-parity-corridors.md) |
| | The raw three-pairing equal-fiber proof is rechecked, including repeated marks, yielding 2delta/3<=theta<=delta only with the complete same-source average. This does not certify optimal cut allocation or a positive critical meeting bound. | | |
| CUT_ALLOCATION: Preserved optimal positive cut allocation | Historical; not reaudited | CURRENT | [optimal-cut-allocation.md](../work/optimal-cut-allocation.md) |
| | Separated from the formerly bundled ODD_CORES record. This continuation audits the odd-union comparison, not the full optimal-cut proof or its critical utility. | | |
| CUBIC_LOOP_BACKGROUND: Extensive unrooted odd-overlap background on the same cubic lattice | Rechecked proof | CURRENT | [rooted-parity-corridors.md](../work/rooted-parity-corridors.md) |
| | Cycle-orbit factorization gives binomial domination for common distinguished plaquette edges at every fixed positive coupling. At tanh K=1/8 in free cubic boxes, marked meeting is O(L^-3) even for fixed smooth sources. This rejects an unrooted-overlap premise, not the critical conjecture. | | |
| ROOTED_CORRIDORS: Rooted edge-disjoint optional-corridor lower certificate | Rechecked proof | ODD_CORES, CURRENT | [rooted-parity-corridors.md](../work/rooted-parity-corridors.md) |
| | The original source average of 1-prod_P(1-prod_e tanh^2 K_e), with distinct marked cores and disjoint optional edges, is at most delta/3. The finite certificate and two-step packing are proved; critical abundance and the stated outer-volume liminf lower bound are NOT proved. | | |
| SCALE_SELECTION: Selected susceptibility scales and nondegenerate smooth source ratio | Historical; not reaudited | CURRENT | [selected-bubble-source-scales.md](../work/selected-bubble-source-scales.md), [overlap-operator-tangent.md](../work/overlap-operator-tangent.md) |
| | Retain strict inner-growth and separated-convergence assumptions; they are not consequences of a source-ratio computation. | | |
| CURVATURE: Source-specific FK scalar convex-order/curvature kernel | Retained portion | CURRENT | [thermal-curvature-kernel.md](../work/thermal-curvature-kernel.md) |
| | No CJN7 input. Retained at dependency level; its entire historical suite was not rerun in this reassessment. | | |
| FK_CUT_KERNEL: Source-weighted affine cut-rank lower certificate | Rechecked proof | CURRENT, FK_AFFINE | [fk-parity-cut-transfer.md](../work/fk-parity-cut-transfer.md) |
| | Exact erasure probability is a source-feasibility indicator times 2^(-restriction rank). Summing ALL minimal root-separating cuts gives a valid conditional connection minorant and correctly normalized FK source average. Typical critical cut control is NOT proved. | | |
| FK_OVERLAP_OBSTRUCTION: Conditional FK overlap does not uniformly retain marked odd contact | Rechecked proof | FK_AFFINE | [fk-parity-cut-transfer.md](../work/fk-parity-cut-transfer.md) |
| | Opposite cubic spanning combs have identical full marked FK vertex sets but same-source-averaged odd meeting and direct adjacency O_f(N^-2), including a fixed smooth interior source and a macroscopic separation mask. These conditioned supports may be rare; this does NOT refute an averaged critical estimate. A separate ladder checks the fixed-endpoint case. | | |
| MARKED_BOUNDARY_COUPLING: Source-weighted FK common-part bound for marked local parity laws | Rechecked proof | CURRENT, FK_AFFINE | [boundary-local-witness.md](../work/boundary-local-witness.md) |
| | The wired boundary source budget tau yields local marked TV at most tau and two-copy error 2tau-tau^2 for every boundary wiring or finite outer free extension. Source normalization and the wired boundary source mass are retained; no exponential edge-count factor or CJN7 input. | | |
| LOCAL_PHYSICAL_WITNESS: Finite local physical meeting minus a certified boundary budget lower-bounds the infinite-state fourth defect | Rechecked proof | MARKED_BOUNDARY_COUPLING, CURRENT | [boundary-local-witness.md](../work/boundary-local-witness.md) |
| | A nonnegative local reliability witness needs no complete rooted-cluster enclosure. The coefficient is ONE: a uniform induced cubic square-chain refutes carrying the old factor three to locally distinct cores. A separated-mark finite path certificate is positive; no positive margin uniform in critical source scale is proved. | | |
| FIXED_SOURCE_BOUNDARY_CONTROL: The marked boundary error vanishes at exact criticality for fixed source and observed edges | Rechecked proof | MARKED_BOUNDARY_COUPLING, ADS_CONTINUITY | [boundary-local-witness.md](../work/boundary-local-witness.md) |
| | A finite union of fixed wired one-arm events tends to zero. The source or observed set cannot grow inside this argument without a new quantitative estimate. It does not replace the missing critical lower witness. | | |
| LOG_CHAIN_INSERTIONS: Canonical self-adjoint point insertions under explicit regular-hierarchy hypotheses | Rechecked proof | none | [logarithmic-chain-insertions.md](../work/logarithmic-chain-insertions.md) |
| | From OS positivity, Wick domination, separated continuity and a radial locally integrable covariance with Coulomb tail: logarithmic chain moments, entire analytic vectors, an invariant point domain, unique self-adjoint closure, strong-resolvent convergence, and fixed-vector double-exponential spectral tails. A proved implication under displayed hypotheses, not a construction of the target field; no operator-norm or ordered-tube claim. | | |
| TANGENT_INSERTION_INPUTS: Inherited all-tangent radial covariance and separated-hierarchy inputs | Historical; not reaudited | none | [logarithmic-chain-insertions.md](../work/logarithmic-chain-insertions.md) |
| | Section 7 names the pinned predecessor covariance, mass-representation and higher-point locators. The full analytic chains are not newly re-certified. Contact-normal-order OS intertwining is reconstructed; no ordinary Gaussian deconvolution is used. | | |
| TANGENT_POINT_CLOSURE: Application of the canonical insertion construction to the inherited Ising tangent class | Conditional: unresolved input | LOG_CHAIN_INSERTIONS, TANGENT_INSERTION_INPUTS | [logarithmic-chain-insertions.md](../work/logarithmic-chain-insertions.md) |
| | The inherited tangent hypotheses would give the point closures without one-dimensional tail integrability or Coulomb exclusion. This is kept separate from the proved abstract theorem because the entire predecessor analytic chain was not re-audited. No full limit or all-tangent Euclidean symmetry is inferred. The separate NATIVE_TANGENT_EUCLIDEAN route now bypasses these inherited inputs; this historical dependency chain is not thereby re-certified. | | |
| GAUSSIAN_INSERTION_OBSTRUCTION: Gaussian bounded-insertion criterion and a genuine Coulomb obstruction | Rechecked proof | none | [logarithmic-chain-insertions.md](../work/logarithmic-chain-insertions.md) |
| | Direct coherent lower and Fock upper estimates give boundedness iff sum_k C(kt) is finite. For C(t)=a/t the point insertion is genuinely unbounded. This refutes removing the summable-tail premise from the old bounded-insertion lemma, not rotations or the original CFT target. | | |
| SPECTRAL_CUTOFF_TUBES: Ordered scalar and Hilbert-vector tubes from real point tails and bounded spectral cutoffs | Rechecked proof | LOG_CHAIN_INSERTIONS | [spectral-cutoff-rotation.md](../work/spectral-cutoff-rotation.md) |
| | Proved under the explicit regular-hierarchy and FULL polynomial round-cone hypotheses in Sections 1--5. Uniform real point-vector weighted tails, a maximum-principle propagation lemma, right-to-left telescoping, and locally normal spectral-cutoff limits give the complete ordered tubes and Gram identity. No complex unbounded-domain invariance or finite-cutoff heat-sandwich identity is assumed. | | |
| COULOMB_TAIL_ROTATIONS: All-order rotations under displayed hierarchy and round-cone hypotheses, without Coulomb exclusion | Rechecked proof | SPECTRAL_CUTOFF_TUBES | [spectral-cutoff-rotation.md](../work/spectral-cutoff-rotation.md) |
| | The two-middle-cutoff argument retains a double-exponential real error after harmonic-measure propagation, giving C_x(1+abs(b))exp(3abs(b)). The strict gap 3<4 closes the cubic angular induction. This is a proved analytic implication for an already supplied hierarchy, not a full Ising scaling-limit construction. | | |
| TANGENT_ROUND_CONE_INPUT: Inherited full polynomial round-spectrum construction for the lattice tangent class | Historical; not reaudited | none | [spectral-cutoff-rotation.md](../work/spectral-cutoff-rotation.md) |
| | Section 8 pins polynomial-round-cone.md and its polynomial-coordinate-cone.md dependency in the read-only predecessor. The round-cone argument was read; its complete delayed-Cauchy and regularization chain has not been independently re-audited in this batch. Radial two-point covariance alone does not supply this input. | | |
| TANGENT_EUCLIDEAN_EXTENSION: Coulomb-exclusion-free Euclidean symmetry of all tangents, conditional on inherited analytic inputs | Conditional: unresolved input | COULOMB_TAIL_ROTATIONS, TANGENT_INSERTION_INPUTS, TANGENT_ROUND_CONE_INPUT | [spectral-cutoff-rotation.md](../work/spectral-cutoff-rotation.md) |
| | The new analytic theorem would remove the former endpoint-exclusion premise once the inherited tangent hypotheses are accepted. This application stays separate and conditional until the full inherited inputs are re-audited. Pure-power normalization, full-sequence convergence, critical non-Gaussianity and special conformal covariance remain open. The separate NATIVE_TANGENT_EUCLIDEAN route now bypasses these inherited inputs; this historical dependency chain is not thereby re-certified. | | |
| COORDINATE_CONE_AUDIT: Full polynomial coordinate spectral cone from finite coordinate/diagonal mirrors | Rechecked proof | BOUNDED_HANKEL | [axial-cone-tangent-rotation.md](../work/axial-cone-tangent-rotation.md) |
| | Section 2 reconstructs H>=abs(P_1),abs(P_2), retaining the noncommuting reflection-label involutions, both Cauchy branches, the diagonal disk and positive Yukawa convolution. Only the polyhedral contraction tube Re z0>abs(Im z1)+abs(Im z2) is inferred; the full round cone is bypassed, not re-certified. | | |
| BASIC_TANGENT_INPUTS: Nonradial critical tangent envelope, separated moments and contact OS reduction | Rechecked proof | CURRENT, ADC_BASIC_LATTICE, BOUNDED_HANKEL, SCHWARTZ_TIGHTNESS | [axial-cone-tangent-rotation.md](../work/axial-cone-tangent-rotation.md) |
| | Sections 3--4 reconstruct strong-S-prime tightness and moments, the nonradial locally integrable covariance c delta+C0 with r^-3/r^-1 envelope, strict-cut/tie analytic representatives, and Gaussian pair-contact normal ordering. No selected scale, exponent, inherited covariance radiality or ordinary deconvolution is assumed. | | |
| AXIAL_CUTOFF_ROTATIONS: Vacuum-started all-order rotations with a nonradial envelope and coordinate cone | Rechecked proof | none | [axial-cone-tangent-rotation.md](../work/axial-cone-tangent-rotation.md) |
| | Section 5 proves the analytic implication under its displayed envelope, regular-hierarchy and coordinate-cone hypotheses. Real point tails, bounded spectral cutoffs and the maximum principle yield C_x(1+abs(b))exp(3abs(b)). The induction starts at k=0 with empty endpoint clusters, proving two-point radiality rather than assuming it. | | |
| NATIVE_TANGENT_EUCLIDEAN: Every normalized critical Ising field-law tangent is Euclidean invariant | Rechecked proof | COORDINATE_CONE_AUDIT, BASIC_TANGENT_INPUTS, AXIAL_CUTOFF_ROTATIONS | [axial-cone-tangent-rotation.md](../work/axial-cone-tangent-rotation.md) |
| | Section 6 combines the rechecked direct inputs to give all-tangent law/moment rotations and all-plane polynomial reflection positivity, including Coulomb and mixed-contact possibilities. Each fixed smeared rotation defect and its tested infinitesimal Ward sum vanish along the full normalized lattice sequence, without a rate. This does not give the target pure-power full field, uniqueness, non-Gaussianity or special conformal covariance. | | |

## Route decisions

### R1 — Dependency repair and observable calibration (parked)

Targets: O3. Entry: [reassessment-2026-10-04.md](../work/reassessment-2026-10-04.md), [cjn-free-response-repair.md](../work/cjn-free-response-repair.md).

The reassessment repair is complete and preserved. Maintain its source quarantine; reopen only for a checked proof repair or a newly needed calibrated observable, not as an automatic auxiliary extension.

Exit/reopen rule: A repaired proof must remove CJN7 rather than hide it in an intermediate raw-defect comparison. Calibration must state the physical normalization and non-Gaussian comparison case.

### R2 — Native current geometry / positive fourth defect (active)

Targets: O3. Entry: [boundary-local-witness.md](../work/boundary-local-witness.md), [fk-parity-cut-transfer.md](../work/fk-parity-cut-transfer.md), [rooted-parity-corridors.md](../work/rooted-parity-corridors.md).

A local physical connection witness now bypasses complete odd-cluster enclosure; an explicit source-weighted wired-FK budget replaces exponential Fourier amplification. Seek an ACTUAL compatible-scale positive margin A_(Lambda,F)-[2tau-tau^2] for a fixed dilated smooth source at exact beta_c, or reject a specific quantitative proposal. No such critical margin is proved. The old factor three cannot be attached to merely local disconnection. Preserve the parallel FK-overlap obstruction and the still-pending numerical/exhaustion archives.

Exit/reopen rule: The current batch removes an over-demand but remains auxiliary to O3. Do not continue with another generic boundary constant or qualitative fixed-source limit. A next successful R2 step must control a source-scale witness or its boundary error on the prescribed lattice. The two-auxiliary review trigger has activated the distinct bounded R3 challenger.

### R3 — Scale normalization, uniqueness and conformal covariance (challenger)

Targets: O1, O2, O4, O5. Entry: [problem.md](../input/problem.md), [axial-cone-tangent-rotation.md](../work/axial-cone-tangent-rotation.md), [README.md](../../critical-3d-ising-conformal-limit/README.md).

The all-tangent Euclidean-symmetry gap has a separate direct coordinate-cone proof, without the old radiality/round-cone inputs. Stop further insertion or cutoff extensions. Return the bounded challenger to a native covariance/shape contraction or a summable scale-normalization error; the inherited normalization-flow criterion is a reduction, not such an estimate.

Exit/reopen rule: Any next result must change the O1/O2 model-specific convergence or pure-power obstruction, or directly address special conformal covariance. All-tangent symmetry and full-sequence vanishing rotation defects must not be relabeled as a unique full field limit.

### R4 — General thermal-window extensions (parked)

Targets: O3. Entry: [nonuniform-thermal-bootstrap.md](../work/nonuniform-thermal-bootstrap.md), [ursell-resolvent-strengthening.md](../work/ursell-resolvent-strengthening.md), [weak-thermal-tilt-independence.md](../work/weak-thermal-tilt-independence.md).

Retain the toolkit; do not prioritize further window enlargement or constant improvements without a nontrivial, correctly normalized physical response mechanism and an audited dependency chain.

Exit/reopen rule: Reopen when a critical response lower bound, justified lattice energy/operator matching, or a proof-independent replacement for a quarantined step materially changes the O3 bottleneck.

### R5 — Full posterior information and random deleted boundary response (parked)

Targets: O3. Entry: [common-posterior-bochner.md](../work/common-posterior-bochner.md), [binary-channel-ledger.md](../work/binary-channel-ledger.md), [source-occupation-resolvent.md](../work/source-occupation-resolvent.md), [boundary-prediction-and-screening.md](../work/boundary-prediction-and-screening.md).

Retain exact identities and domain warnings. Reopen only for a new full microscopic information-transfer or boundary-absorption estimate on the actual lattice.

Exit/reopen rule: Low-degree tests, weak occupation convergence and a Gaussian auxiliary calculation do not imply microscopic information or absorbing-domain convergence.

## Preservation and verification

The [catalogue](../CATALOG.md) indexes the full preserved archive; listing a file does not certify its claims. Mathematical check reports accompany the linked route proofs. Each report covers only its stated finite or algebraic tests, not every historical suite or a critical-limit theorem.

Run `uv run --offline python checks/check_research_consistency.py` from the unit. Change the plan, then use `--write` and review the generated diff. Partial connector workspaces must explicitly use `--snapshot input/archive-inventory-2026-10-04.json`; unmaterialized history is checked only against pinned path metadata.

The metadata checker catches declared dependency cycles, missing locators and unsafe promotion through flagged sources, and is tested on corrupted registries. It neither proves mathematics nor detects every undeclared premise. Evidence remains written derivations, explicit primary inputs, self-review and exact finite regression; no independent-agent or proof-assistant certification is asserted.
