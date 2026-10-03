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
| O2 | Full S′(R^3) convergence without subsequences and all Schwartz mixed moments | open | Inherited nonzero subsequential constructions are candidate inputs; a unique full limit has not been established here. |
| O3 | Non-Gaussianity of the specified limiting field | open | No volume-uniform positive fourth defect or equivalent native meeting lower bound on the prescribed critical lattice has been proved. |
| O4 | All required OS axioms, Euclidean invariance and clustering for the final field | open | Finite reflection positivity and inherited conditional/tangent results do not discharge the full conjunction at the requested normalization. |
| O5 | Smooth separated n-point functions, normalized S2 and covariance under every permitted Moebius map | open | No special conformal covariance or full separated hierarchy for the final field has been established. |

## Affected and reusable claims

Selective audit of the affected recent dependency chains and next-route candidates. Items in the complete catalogue but absent here remain historical, not newly certified. Mathematical scaling premises remain in the linked proofs.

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
| ODD_CORES: Same-source odd-core/physical-meeting comparison and positive cut allocation | Historical; not reaudited | CURRENT | [parity-core-source-comparison.md](../work/parity-core-source-comparison.md), [optimal-cut-allocation.md](../work/optimal-cut-allocation.md) |
| | A direct candidate route to O3, with complete source averaging required. No new positive critical meeting estimate is claimed, and the complete proof is not re-certified by this audit. | | |
| SCALE_SELECTION: Selected susceptibility scales and nondegenerate smooth source ratio | Historical; not reaudited | CURRENT | [selected-bubble-source-scales.md](../work/selected-bubble-source-scales.md), [overlap-operator-tangent.md](../work/overlap-operator-tangent.md) |
| | Retain strict inner-growth and separated-convergence assumptions; they are not consequences of a source-ratio computation. | | |
| CURVATURE: Source-specific FK scalar convex-order/curvature kernel | Retained portion | CURRENT | [thermal-curvature-kernel.md](../work/thermal-curvature-kernel.md) |
| | No CJN7 input. Retained at dependency level; its entire historical suite was not rerun in this reassessment. | | |

## Route decisions

### R1 — Dependency repair and observable calibration (completed_this_batch)

Targets: O3. Entry: [reassessment-2026-10-04.md](../work/reassessment-2026-10-04.md), [cjn-free-response-repair.md](../work/cjn-free-response-repair.md).

This batch closes the checked Hessian dependency and reproduces the auxiliary counterexample. Next imports must pass this source overlay; do not reconstruct another thermal window first.

Exit/reopen rule: A repaired proof must remove CJN7 rather than hide it in an intermediate raw-defect comparison. Calibration must state the physical normalization and non-Gaussian comparison case.

### R2 — Native current geometry / positive fourth defect (next)

Targets: O3. Entry: [parity-core-source-comparison.md](../work/parity-core-source-comparison.md), [optimal-cut-allocation.md](../work/optimal-cut-allocation.md), [source-cluster-collision.md](../work/source-cluster-collision.md).

Audit the full same-source odd-core comparison, then isolate ONE source-averaged Z^3 contact/meeting lower-bound lemma with all-scale or subsequence quantifiers stated. Finite identities alone are not a completion criterion.

Exit/reopen rule: Advance only by proving a lattice-specific lower estimate, falsifying a proposed sufficient premise, or showing a genuinely reduced obligation. Stop relabeling an equivalent meeting probability as progress.

### R3 — Scale normalization, uniqueness and conformal covariance (separate_open)

Targets: O1, O2, O4, O5. Entry: [problem.md](../input/problem.md), [README.md](../../critical-3d-ising-conformal-limit/README.md), [selected-bubble-source-scales.md](../work/selected-bubble-source-scales.md).

Before a new claim, reconstruct the inherited theorem dependency from its original proof and source warnings. Track pure-power normalization, full uniqueness and special conformal covariance separately from non-Gaussianity.

Exit/reopen rule: An implication or an inherited tangent theorem must not be relabeled as a fixed-power, full-sequence construction.

### R4 — General thermal-window extensions (parked)

Targets: O3. Entry: [nonuniform-thermal-bootstrap.md](../work/nonuniform-thermal-bootstrap.md), [ursell-resolvent-strengthening.md](../work/ursell-resolvent-strengthening.md), [weak-thermal-tilt-independence.md](../work/weak-thermal-tilt-independence.md).

Retain the toolkit; do not prioritize further window enlargement or constant improvements without a nontrivial, correctly normalized physical response mechanism and an audited dependency chain.

Exit/reopen rule: Reopen when a critical response lower bound, justified lattice energy/operator matching, or a proof-independent replacement for a quarantined step materially changes the O3 bottleneck.

### R5 — Full posterior information and random deleted boundary response (parked)

Targets: O3. Entry: [common-posterior-bochner.md](../work/common-posterior-bochner.md), [binary-channel-ledger.md](../work/binary-channel-ledger.md), [source-occupation-resolvent.md](../work/source-occupation-resolvent.md), [boundary-prediction-and-screening.md](../work/boundary-prediction-and-screening.md).

Retain exact identities and domain warnings. Reopen only for a new full microscopic information-transfer or boundary-absorption estimate on the actual lattice.

Exit/reopen rule: Low-degree tests, weak occupation convergence and a Gaussian auxiliary calculation do not imply microscopic information or absorbing-domain convergence.

## Preservation and verification

The [catalogue](../CATALOG.md) indexes the full preserved archive; listing a file does not certify its claims. The [mathematical check report](cjn-free-repair-checks.json) covers only the newly reconstructed auxiliary witness and current-Hessian/response repair, not all historical suites.

Run `uv run --offline python checks/check_research_consistency.py` from the unit. Change the plan, then use `--write` and review the generated diff. Partial connector workspaces must explicitly use `--snapshot input/archive-inventory-2026-10-04.json`; unmaterialized history is checked only against pinned path metadata.

The metadata checker catches declared dependency cycles, missing locators and unsafe promotion through flagged sources, and is tested on corrupted registries. It neither proves mathematics nor detects every undeclared premise. Evidence remains written derivations, explicit primary inputs, self-review and exact finite regression; no independent-agent or proof-assistant certification is asserted.
