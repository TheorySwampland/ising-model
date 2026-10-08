# Reproducible checks and their scope

These checks accompany Ising 3.3.8 batches 01–03. The universal results are proved in the manuscripts and their independent reviews. Finite enumeration verifies algebra and calibrates failure examples; it is not a simulation or proof of the critical three-dimensional scaling limit.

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
