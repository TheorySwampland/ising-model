# Self-review: small-field stability and sharp operator amplification

Date: 2026-10-03. This is self-review with independently implemented finite formulas, not a separate-agent review or a proof-assistant certificate.

## Small-field proof

* The repeated-label upper Wick inequality is a finite-graph statement, not the four-dimensional conclusion of the cited paper. The source-current recursion and the cancellation of duplicate labels are stated explicitly. Only nonnegative coefficient domination is used.
* Taking absolute values of both the field and the tested vector is essential. The exact two-spin guard shows that a signed fourth moment can exceed its signed Gaussian Wick expression. The proof makes no signed Loewner claim `C_h<=constant C_0`.
* The denominator of a real Ising overlap tilt is at least one. This justifies dropping that denominator in an upper raw-moment bound; it does not justify replacing the tilted mean by zero.
* The Gaussian product's raw second moment includes the rank-one matrix of the nonzero tilted mean. This term is retained and bounded through `||C a||^2<=||C|| a^T C a`.
* The Schur-order step uses `(B-A) circ (B+A)>=0`, not entrywise order implying PSD order. The scalar determinant bound uses the nonnegative squared eigenvalues and their sum less than one.
* Complex zero-freeness is obtained by `|Z-1|<1`. A pole of the Gaussian majorant does not locate an Ising singularity. The radius is only sufficient.
* The domain `|h|^T C |h|<=1/4` yields a cube of radius `1/(2 sqrt(1^T C 1))`. Under the earlier Coulomb scaling assumptions it is much smaller than the required cube. The note computes the mismatch and does not claim non-Gaussianity from this bound.

## Exact norm counterexample

* The original pair covariance on a complete graph is exchangeable and nonnegative, which identifies its zero-field overlap norm exactly. At nonzero field only a Rayleigh lower bound is required, so no unverified maximal-eigenvector assertion enters.
* Occupancy summation accounts for all four spin-pair categories and their multinomial multiplicity. Integer rescalings are common to every state. Small direct-spin checks validate the separate implementation, while the explicit sum is the all-state reduction for 40 vertices.
* The cubic construction is an induced graph, not a drawing that omits additional nearest-neighbor edges. Its full neighbor set is checked. Strong components are forests, and contraction has exactly one weak edge per unordered terminal pair.
* The final strong coupling is finite and specified. The good-event conditional law is exactly the small complete-graph model. The bad-event bounds count all microscopic configurations; the exponentially many internal vertices are not ignored.
* The baseline covariance error and the tilted Rayleigh error are accounted for separately. The terminal set has size 40 even though the cubic graph has 129520 vertices.
* The example has nonuniform couplings and a fixed positive field. It only disproves sharp constant-one operator domination; it does not disprove the larger-constant, small-field criterion for the fixed homogeneous critical model.

## Executed checks

The determinant checker passed seven overlap-table constructions, five direct replica-table identities, 224 repeated-label Wick checks, 42 tilted covariance and Gaussian block certificates, 168 raw-moment comparisons, 14 complex-field certificates, and a signed-polynomial guard. All use exact integer/rational comparisons, including rational upper bounds for the hyperbolic field parameters.

The amplification checker passed 16 direct spin-pair/occupancy comparisons, all 12341 occupancy states for the 40-vertex certificate, and four complete induced-graph/forest/contraction checks, including the final 129520-vertex geometry. No floating-point eigensolver, Gaussian quadrature, or Monte Carlo acceptance is used. Rerun reports and script hashes are retained with the batch.
