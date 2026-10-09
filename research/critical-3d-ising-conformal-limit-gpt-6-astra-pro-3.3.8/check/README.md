# Reproducible checks and their scope

These checks accompany Ising 3.3.8 batches 01–07. The universal results are proved in the manuscripts and their independent reviews. Finite enumeration verifies algebra and calibrates failure examples; it is not a simulation or proof of the critical three-dimensional scaling limit.

## Batch 07

**New mathematical programs executed: zero. Old checker reruns: zero.**
The four new manuscripts and the free-block testing contribution are
analytic proofs, each with a complete nonauthor review. The finite cube
cosine spectrum and resistance bound, original DLR lower bound,
Dirichlet harmonic identities, concentration constants, root-measure
uniqueness and Abel inverses were reconstructed in writing, without
finite graph scans or numerical exponent estimates.

The full reviews and their actual prerequisite roles are indexed in
[the batch-07 report](../output/batch-07.md). Root's coauthor checks for
HG, RE and MR are not independent votes. Root's nonauthor reviews of the
new SP and FB arguments separately disclose authorship of the HG and
RE/FW predecessors and use those predecessors' distinct nonauthor
reviews. No old successful computation was repeated without new evidence.

File hashes, literal line counts, relative links, Git tree identities,
unchanged-unit checks and immutable publication readbacks are metadata
checks only. They are not mathematical programs and do not validate a
critical exponent, a fixed pure-power amplitude, a macro non-Gaussian
floor, or full-sequence convergence. The conditional magnetic power and
regular-variation inputs remain explicitly unproved.

## Batch 06

| Program | Recorded evidence | Scope |
| --- | --- | --- |
| [check_interface_gain.py](check_interface_gain.py) | [interface-gain-result.json](interface-gain-result.json): 673 exact rational assertions | Three-spin contact correction, full-boundary connected four-point response, actual cubic Gram and remaining odd-sector covariance, noncommuting resolvent correction, twenty local cubic Walsh coefficients, biased-product distance and shared-one-spin orthogonality. |
| [magnetic_matrix_exploration.py](magnetic_matrix_exploration.py) | [magnetic-matrix-exploration-result.json](magnetic-matrix-exploration-result.json): 13,104 exact finite matrix decisions and 14,000 noncertified floating matrix screens | A bounded attempt to falsify positive-field covariance Loewner comparison or stronger joint magnetization concavity. No counterexample found in the declared scope; no universal theorem proved. This is an attempt record, not a verification suite for the positive magnetic results. |

The IG author ran the new exact checker once with “uv run python
check/check_interface_gain.py” from the unit directory. Its complete
source and saved result were read by the complete nonauthor reviewer;
the successful computation was not repeated.

The matrix search comprised three separately executed inline programs.
Their consolidated source was saved afterwards with the complete parameter
recipe and seed; it was not rerun under the guise of a new verification.
There were 2,736 exact covariance-deficit matrices, 10,368 exact third-
cumulant matrices, and 14,000 floating matrices from 2,000 fixtures.
The floating threshold was \(-10^{-9}\), with no interval certificate.
The two-spin mixed-sign-field example in MD33 is a separate analytic
calculation, and does not falsify the positive-field candidate.

All other batch-06 proof work is analytic. In particular the actual
infinite-grid projection, the original free-cylinder transfer passage,
the binary reflection-positive comparison, the exact ellipsoid order,
the Lee--Yang/Mellin limits and the thermodynamic source comparison
are checked by their full written proofs and nonauthor reviews.
No earlier checker was rerun. The **673** positive-result calibration
assertions are not combined with failed-route search counts.
See [the batch-06 report](../output/batch-06.md) for the missing critical
estimates and each result's actual quantifiers.

## Batch 05

| Program | Recorded evidence | Scope |
| --- | --- | --- |
| [check_pivotal_precision.py](check_pivotal_precision.py) | [pivotal-precision-result.json](pivotal-precision-result.json): 2,234 exact rational assertions | Four homogeneous/inhomogeneous path, square and ladder graphs with all mixed boundary sign patterns. Checks actual conditional and annealed Gram/regression identities, precision and native-resolvent bounds, the unsigned all-edge interface projection, and 18 cases of strict interior-edge gain over boundary-only energy. The compressed range condition and original outer-boundary Schur-complement corollaries are proved analytically. |
| [check_physical_source_drift.py](check_physical_source_drift.py) | [physical-source-drift-result.json](physical-source-drift-result.json): 480 exact rational assertions | Genuine finite magnetic-source covariance, independent direct moments and formal rational pressure series, the full fourth-log-partition derivative, retained Fisher/entropy identities, and the stated physical-scale coefficients. |

The two new checks total **2,714 exact rational assertions**, with no floating
scan. Each author ran the corresponding new checker once using the repository
convention, for example “uv run python check/check_pivotal_precision.py” from
the unit directory. Both use the standard library. Their complete code and
saved outputs were read by the relevant complete nonauthor reviewers; no
successful run was repeated without a discrepancy.

The two-point center/radius and nonlinear magnetic-center manuscripts are
analytic proofs. They received complete nonauthor reconstruction, with no
new checker or old-check rerun. In particular, neither a finite graph nor the
metadata/hash checks establish the complex-center strip uniformly in the
critical scale, the pure-power amplitude, a non-Gaussian floor, or full-sequence
convergence. Those analytic statements and the remaining gaps are separated
in [the batch-05 report](../output/batch-05.md).

## Batch 04

| Program | Recorded evidence | Scope |
| --- | --- | --- |
| [check_retained_joint_flow.py](check_retained_joint_flow.py) | [retained-joint-flow-result.json](retained-joint-flow-result.json): 301 exact rational assertions | A four-site equal-coupling chain checks the positive four-point transform, inverse-scale log-convexity and physical-derivative polynomials. Explicit finite examples calibrate the distinction between raw and normalized defects and the lack of general pathwise Loewner covariance order. |
| [check_gaussian_defect_transfer.py](check_gaussian_defect_transfer.py) | [gaussian-defect-transfer-result.json](gaussian-defect-transfer-result.json): 504 exact rational assertions | Three homogeneous graphs, six signed sources and cumulant orders 4, 6, 8, 10. Checks Lagrange interpolation against direct cumulant recurrence, exact coefficient/factorial bounds, mixed polarization against formal-position partitions, and the new zero signed fourth cumulant but nonzero sixth cumulant example. |
| [check_geometry_pivotal.py](check_geometry_pivotal.py) | [geometry-pivotal-result.json](geometry-pivotal-result.json): 5,824 exact rational assertions | Six-site path and two-by-three ladder at p=1/2, all four boundary sign patterns. Checks the three PSD and entrywise nonnegative kernels, coordinatewise spin monotonicity, first bond-chaos projection, pivotal factor and weighted boundary-trace estimate. |
| [check_scale_source_information.py](check_scale_source_information.py) | [scale-source-information-result.json](scale-source-information-result.json): 249 exact assertions; three separately labeled floating bridge calibrations | Five-site path with a signed source increment. Rational probabilities and formal rational coefficients of prime logarithms check source change of baseline, conditional likelihood, entropy chain rule, final-law innovations and endpoint telescoping. |

The new checks total **6,878 exact assertions**. The three information-bridge floating readouts are additional diagnostics and are not part of that exact count. Each checker uses the standard library and was run with the repository convention, for example “uv run python check/check_gaussian_defect_transfer.py” from the unit directory. Saved result files preserve their exact scope and arithmetic.

All four mathematical manuscripts received complete nonauthor reviews. Reviewers read the associated complete checker and saved output, but did not rerun an already successful calculation without a concrete discrepancy. The single CL3 typesetting correction changes no identity or checker. No prior batch scan was repeated. None of these finite checks tests a critical exponent, a defect floor, a pure-power amplitude, or full-sequence convergence.

## Batch 03

| Program | Recorded evidence | Scope |
| --- | --- | --- |
| [check_hierarchical_local_noise.py](check_hierarchical_local_noise.py) | [hierarchical-local-noise-result.json](hierarchical-local-noise-result.json): 5,079 exact assertions | Nine-spin free path, all 512 configurations and four coarse boundary patterns, chain 1 divides 2 divides 4 divides 8. Checks conditional innovation support/signs, orthogonality, telescoping, all two-level probe covariances, whitening charges and deletion of intermediate levels. The realized covariance difference is negative in a specified boundary configuration. |
| [check_contact_mass_fk.py](check_contact_mass_fk.py) | [contact-mass-fk-result.json](contact-mass-fk-result.json): 338 exact assertions | Independent spin weights and joint FK/color enumeration on a path and cycle; checks the internal-color plus boundary-geometry covariance split, signed sources, distinct free-cell variance and exact root-cluster placement counts. |
| [source_response_reset.py](source_response_reset.py) | [source-response-reset-result.json](source-response-reset-result.json): 900 exact assertions | One signed real source tilt and two conditional cells; generator, squared-jump rate, centered-square eigenfunction, Dirichlet convention and tensorization. The time covariance follows analytically from the eigenfunction; no time discretization or dynamic critical exponent is tested. |
| [check_conditional_covariance.py](check_conditional_covariance.py) | [conditional-covariance-result.json](conditional-covariance-result.json): 186 exact assertions | The new normalized conditional fourth-cumulant identity, its mixed third term, and exact algebra of the joint-budget limitation examples. Reuses a specified finite star only to check this new identity, not to repeat the earlier fourth-change sign claim. |

These four new checks total 6,503 exact rational assertions. They use only the Python standard library and are run with the repository convention, for example “uv run python check/check_hierarchical_local_noise.py” from the unit directory. Each writes the linked companion JSON file. The whole-hierarchy bound, all-real pressure inequality and mass-weighted critical escape question are analytic statements; no finite checker settles their infinite-model asymptotics.

The full proofs were separately reconstructed by nonauthor reviewers. Already successful checks were not repeated without a new discrepancy. No old batch-01 or batch-02 scan was rerun during this batch.

## Batch 02

| Program | Recorded evidence | Scope |
| --- | --- | --- |
| [check_cell_gaussianization.py](check_cell_gaussianization.py) | [cell-gaussianization-result.json](cell-gaussianization-result.json): 991 exact assertions | Seven-site free path at rational high-temperature weight, all 128 configurations and eight revealed boundaries; conditional mean/covariance, polynomial replacement, nonzero stable third moment, random covariance and the row-mass Laplacian. |
| [check_curvature_contact.py](check_curvature_contact.py) | [curvature-contact-result.json](curvature-contact-result.json): 1,763 exact assertions and 16 floating quadrature diagnostics | Contact/gradient coefficients, variance-mixture curvature, and the new positive nested innovation kernel on an eight-site periodic chain, with exact mass difference 2048/3281. |
| [check_fk_transport.py](check_fk_transport.py) | [fk-transport-result.json](fk-transport-result.json): 935 exact rational assertions | Independent spin and FK enumeration on four finite graphs, fixed-head Gaussian replacement, and the physical-dilation covariance-only obstruction. |
| [check_cell_fourth_obstruction.py](check_cell_fourth_obstruction.py) | [cell-fourth-obstruction-result.json](cell-fourth-obstruction-result.json): 45 exact rational assertions | Three-site unequal-coupling ferromagnet; exact same-variance cell Gaussianization changes fourth moments in either direction for different nonnegative sources. |
| [source_hessian_tetrahedron.py](source_hessian_tetrahedron.py) | [source-hessian-tetrahedron-result.json](source-hessian-tetrahedron-result.json): PASS | 115 feasible quartet/source cases with all 203 sixth-label partitions, rational quotient-series derivatives, 24 tetrahedral symmetries, six-body obstruction, 36 fourth matrices and 4,096 GKS comparisons. |
| [source_hessian_extremal.py](source_hessian_extremal.py) | [source-hessian-extremal-result.json](source-hessian-extremal-result.json) | One targeted four-/five-spin floating minimization, 75,277 evaluations; no negative value found. This is not a certificate for all graphs, couplings, or source coefficients. |

The five finite calibration programs use exact rational arithmetic for their finite identities and the Python standard library; only the displayed contact quadrature diagnostics are floating. The targeted optimizer uses NumPy and SciPy and records its seed, bounds and actual evaluation counts. It should not be rerun merely because the larger conjecture remains open.

Run a needed batch-02 calibration from this unit directory using, for example, the command “uv run python check/check_cell_gaussianization.py”. Each program's argument parser or final output statements specify its companion report destination. See the corresponding manuscript for the infinite-state proof and its independent review. The subsequent single-point six-body candidate failed a stated hypothesis and is recorded in [the failure note](../msg/source-sixbody-conditional-fkg.md); it did not trigger a parameter scan.

## Batch 01

Run the commands below from this unit directory, using the repository's `uv` convention. The first two programs write their companion JSON report. The independent review program writes JSON to standard output.

| Program | Recorded evidence | Scope |
| --- | --- | --- |
| [check_projection.py](check_projection.py) | [projection-result.json](projection-result.json): 21 exact projection/tower/orthogonality assertions and 36,864 conditional-covariance comparisons | All 4,096 spin configurations of a free \(3\times2\times2\) cubic graph, \(\tanh K=1/3\); exact integer weights and rational arithmetic. This temperature is not asserted to be \(\beta_c\). |
| [check_block_mechanism.py](check_block_mechanism.py) | [block-mechanism-result.json](block-mechanism-result.json): 2,106 exact check groups, 1,952 cosine diagnostics | Finite spin/FK enumeration for a path and a cycle, full joint covariance, Wick replacement/deletion bounds, and selected-tail counterexample. The cosine remainder diagnostics use floating arithmetic. |
| [uniqueness_hessian.py](uniqueness_hessian.py) | [uniqueness-hessian-result.json](uniqueness-hessian-result.json): formal 2/3-site identities, nine polynomial certificates, 72 exact graph calibrations, and 203-partition witness checks | Exact algebra uses the standard library. Optional exploratory floating portions use NumPy and do not prove the larger-source conjecture. The saved default run includes these portions. |
| [review_uniqueness_independent.py](review_uniqueness_independent.py) | [review-uniqueness-independent-result.json](review-uniqueness-independent-result.json): PASS | Independent polynomial implementation, with no author-checker imports: 30-monomial identity, three square-completion certificates, all 203 partitions, and the polarized witness as a polynomial in the pair correlation. |

```sh
uv run python check/check_projection.py
uv run python check/check_block_mechanism.py
uv run python check/uniqueness_hessian.py --output check/uniqueness-hessian-result.json
uv run python check/review_uniqueness_independent.py
```

The source-response report records Python 3.12.14 and NumPy 2.3.5. A fresh environment lacking NumPy can run the author's full exploratory program with `uv run --with numpy==2.3.5 python check/uniqueness_hessian.py --output check/uniqueness-hessian-result.json`. The other three programs require only the Python standard library. No repository-level dependency file is changed for these checks.

The higher-order source scan uses seed 3804, 256 finite graphs at each of four sizes, orders 6/8/10/12, and a declared numerical violation threshold. The positive-ray scan uses seed 3801 and a 1,001-point phase grid to bracket a sign change. It does not certify the entire pre-zero phase interval; small numerical eigenvalues are not exact positivity certificates. The 72 exact graph calibrations use seed 3808 and rational edge parameters.

The authors' runs and the separate independent proof audits are already recorded. Re-run when changing the corresponding identity, discovering a discrepancy, or reproducing the result for a new purpose. Repeating the same finite checks without new evidence will not settle the macroscopic source inequality or the scale-flow problem.
