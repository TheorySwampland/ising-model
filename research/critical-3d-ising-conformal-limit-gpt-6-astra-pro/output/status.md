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
| O3 | Non-Gaussianity of the specified limiting field | open | Fixed-continuum-separated lower certificates are quantitative but decay. Field-curvature and deterministic pin-budget theorems constrain amplification; no scale-uniform positive fourth defect on the prescribed critical lattice is proved. |
| O4 | All required OS axioms, Euclidean invariance and clustering for the final field | open | Every susceptibility/fixed-smear normalized tangent now has a separate direct Euclidean-symmetry and all-plane reflection-positivity proof. The specified fixed-power full limiting field and the full target conjunction are still missing. |
| O5 | Smooth separated n-point functions, normalized S2 and covariance under every permitted Moebius map | open | Separated analytic moment representatives are rechecked for normalized tangents. No special conformal covariance or full hierarchy for the prescribed fixed-power final field has been established. |

## Affected and reusable claims

The two already published magnetic-saturation and pinned-GHS evidence batches are now incorporated in the live registry and catalogue; input/pending-pinned-ghs-overlay.json is retained as a historical publication record, not the current synchronization state. Their all-scale/selected-scale separated lower certificates still decay. The present DSS Hessian and ghost-spin deductions prove fixed-pair fourth-slice positivity, matrix GHS, one-site central-cumulant transport, and a deterministic magnetic pinning budget; an exact two-site example rules out naive iteration. These results constrain one amplification proposal but do not complete O3 or any other original obligation. The earlier tangent-symmetry result, native-current evidence and CJN quarantine remain preserved.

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
| SATURATION_DEFECT: All-zero magnetic response minorant and bounded-source fourth-defect lower bound | Rechecked proof | LY_BOUNDED_SOURCE | [magnetic-saturation-mesoscopic-defect.md](../work/magnetic-saturation-mesoscopic-defect.md) |
| | For bounded symmetric Lee--Yang X, V=E X^2 and abs(X)<=W, m(h)>=hV/(1+D h^2/(6V)) and delta=D/(2V^2)>=3V/(4W^2). The order is optimal among the general hypotheses, not the prefactor. Saturation occurs at a source-dependent tilt, not a uniformly fixed normalized tilt. The separate pinned-GHS Ising result improves the prefactor to one using additional field-sign structure; this general Lee--Yang proof remains unchanged. | | |
| SEPARATED_DEFECT_BUDGET: Cross-pairing removal of all six near-collision events with the original source normalization | Rechecked proof | CURRENT | [magnetic-saturation-mesoscopic-defect.md](../work/magnetic-saturation-mesoscopic-defect.md) |
| | With p_x=w_x(Gw)_x/V, delta-delta_sep(r)<=6 sum_(dist_infty(x,y)<=r)p_x p_y. The separation mask is not renormalized. A nonvacuous 64-site path calibration is finite and noncritical, not critical-box data. | | |
| NATIVE_MESOSCOPIC_DEFECT: Actual critical infinite-state physical meeting lower bound with diverging mutual source separation | Rechecked proof | SATURATION_DEFECT, SEPARATED_DEFECT_BUDGET, ADC_BASIC_LATTICE, DCP_BUBBLE_DIVERGENCE | [magnetic-saturation-mesoscopic-defect.md](../work/magnetic-saturation-mesoscopic-defect.md) |
| | Every fixed nonzero smooth compact nonnegative source shape has delta_N^sep(floor(alpha_f chi_N^(1/3)))>=c_f chi_N/N^3 at every sufficiently large N in the prescribed critical free state. The right-hand side decays and the separation is o(N). No constant positive limiting defect, fixed continuum separation, inner meeting box or fixed outer aspect ratio is obtained. | | |
| PINNED_GHS_STAR: One-spin pinned GHS lower star and sharp Ising source-defect inequality | Rechecked proof | GHS_NONNEGATIVE_FIELDS, CURRENT | [pinned-ghs-macroscopic-defect.md](../work/pinned-ghs-macroscopic-defect.md) |
| | The exact identity kappa3_x^+=U4+2Gxa Gxb Gxc gives each anchored star separately and D=2 sum wF^3 minus a nonpositive pinned cumulant. Thus delta>=V/W^2. A classical GHS consequence, not a general inverse-covariance cone or uniform critical defect. | | |
| TWOPOINT_EXTERIOR_CERTIFICATE: Finite free/wired two-point lower certificate for separated physical meeting | Rechecked proof | PINNED_GHS_STAR, CURRENT | [pinned-ghs-macroscopic-defect.md](../work/pinned-ghs-macroscopic-defect.md) |
| | Equation (11a) uses inner-free source potentials and an even wired second moment to bound every outer-free defect with the original source denominator. No parity sampling, boundary subtraction or fourth-cumulant monotonicity is needed; no constant critical margin is proved. | | |
| NATIVE_MACRO_DEFECT: All-scale critical fourth-defect lower bound at fixed continuum source separation | Rechecked proof | PINNED_GHS_STAR, ADC_BASIC_LATTICE, DCP_TWOPT_LOWER | [pinned-ghs-macroscopic-defect.md](../work/pinned-ghs-macroscopic-defect.md) |
| | For every fixed nonzero smooth compact nonnegative f, choose four fixed interior bumps. The original masked defect obeys delta_N^sep(floor(epsilon_f N))>=c_f N^3/chi_N^(7/2)>=c_f prime N^-4 for all large N in the specified infinite free state. The certificate decays; separation is macroscopic but meeting location and outer aspect ratio are unrestricted. | | |
| REGULAR_MACRO_DEFECT: Susceptibility-sized separated defect at unbounded regular source scales | Rechecked proof | NATIVE_MACRO_DEFECT, ADC_REGULAR_SCALES | [pinned-ghs-macroscopic-defect.md](../work/pinned-ghs-macroscopic-defect.md) |
| | On an unbounded sequence N_j obtained by rounding regular m_j divided by a fixed bump spacing, delta_Nj^sep(floor(epsilon_f N_j))>=c_f chi_Nj/N_j^3. The same f and continuum separation persist. No all-scale regularity or scale-uniform positive defect is asserted. | | |
| DSS_FOURTH_SLICE: Positive-semidefinite fourth-cumulant slices and positive-source curvature | Rechecked proof | DSS_ARBITRARY_FIELDS | [field-curvature-and-pinning-budget.md](../work/field-curvature-and-pinning-budget.md) |
| | The arbitrary-signed-field covariance maximum has a negative-semidefinite Hessian at zero. Thus -U4(a,b,.,.) is PSD for each fixed spin pair, and its nonnegative two-source contractions are PSD. Pair-index flattening and arbitrary signed frozen sources are explicitly excluded. | | |
| MATRIX_GHS: Matrix GHS and covariance Loewner order for nonnegative magnetic fields | Rechecked proof | DSS_FOURTH_SLICE | [field-curvature-and-pinning-budget.md](../work/field-curvature-and-pinning-budget.md) |
| | A ferromagnetic ghost spin and its exact repeated-label Schur complement give -kappa3_g(sigma_b,.,.) PSD for g>=0. Hence magnetizations are jointly concave and C_h<=C_g in Loewner order for 0<=g<=h. This is not a bond/deletion order; an exact mixed-sign field guard prevents extending the domain. | | |
| SINGLE_SITE_DEFECT_TRANSPORT: Hidden-pin Cauchy bound and sharp one-site central-cumulant transport | Rechecked proof | DSS_FOURTH_SLICE, MATRIX_GHS | [field-curvature-and-pinning-budget.md](../work/field-curvature-and-pinning-budget.md) |
| | For positive w, 2F_x^3<=D_x<=F_x sqrt(2D), F_x^4<=D/2, and F_x D_x<=D. The exact one-site field polynomial yields L(tanh^2 h)D<=D_h<=D and abs(D_h)<=D, with the small-field lower factor sharp. A two-spin, two-distinct-field example refutes multiplying these factors after zero-field symmetry is lost. | | |
| MAGNETIC_PINNING_BUDGET: A defect-controlled deterministic pin budget cannot create a new limiting marginal | Rechecked proof | SINGLE_SITE_DEFECT_TRANSPORT, DSS_ARBITRARY_FIELDS | [field-curvature-and-pinning-budget.md](../work/field-curvature-and-pinning-budget.md) |
| | For finite-support signed fields, W1(law_g(M/sqrt(V)),law_0(M/sqrt(V)))<=2 sum tanh(abs(g_i))F_i/sqrt(V)<=2 A(g) delta^(1/4). A uniform centered sub-Gaussian bound gives all-moment and entire-mgf stability when the sharper sum tends to zero. The bounds pass to local tilts of the specified infinite critical free state. No adaptive/current-dependent pinning or order-one response at larger budgets is inferred. | | |

## Route decisions

### R1 — Dependency repair and observable calibration (parked)

Targets: O3. Entry: [reassessment-2026-10-04.md](../work/reassessment-2026-10-04.md), [cjn-free-response-repair.md](../work/cjn-free-response-repair.md).

The reassessment repair is complete and preserved. Maintain its source quarantine; reopen only for a checked proof repair or a newly needed calibrated observable, not as an automatic auxiliary extension.

Exit/reopen rule: A repaired proof must remove CJN7 rather than hide it in an intermediate raw-defect comparison. Calibration must state the physical normalization and non-Gaussian comparison case.

### R2 — Native current geometry / positive fourth defect (active)

Targets: O3. Entry: [field-curvature-and-pinning-budget.md](../work/field-curvature-and-pinning-budget.md), [pinned-ghs-macroscopic-defect.md](../work/pinned-ghs-macroscopic-defect.md), [boundary-local-witness.md](../work/boundary-local-witness.md).

The low-budget deterministic magnetic-pinning proposal is now controlled: A(g_N) delta_N^(1/4)->0 preserves the normalized marginal and all its fixed moments, and a two-site exact counterexample forbids multiplying zero-field one-site retention factors. The prior magnetic and macroscopically separated defect evidence is now reconciled in this registry. Seek ACTUAL critical scale information for a high-budget/distributed or current-dependent mechanism that makes the pinned remainder or physical meeting order one; do not ignore its source normalization or adaptive likelihood.

Exit/reopen rule: No constant critical lower defect has been obtained. Do not use another pinning constant, a larger finite matrix test, or a lower certificate substituted into an upper error bound as amplification. The independent bounded normalization/uniqueness challenger remains available after these auxiliary-route constraints.

### R3 — Scale normalization, uniqueness and conformal covariance (challenger)

Targets: O1, O2, O4, O5. Entry: [problem.md](../input/problem.md), [axial-cone-tangent-rotation.md](../work/axial-cone-tangent-rotation.md), [README.md](../../critical-3d-ising-conformal-limit/README.md).

Maintain the genuinely different bounded scale-normalization/uniqueness challenger: inspect a native covariance/shape contraction or a summable normalization error with audited sources. The current magnetic-budget result does not select a scaling exponent, a limiting amplitude, or a unique tangent. Do not reopen point-insertion refinements by default.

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
