# Critical 3D Ising: fixed normalization and the full limit

This is an independent research unit for the [complete fixed-lattice target](input/problem.md), initialized on 2026-10-06. The original problem remains unresolved.

* [ENTRY.md](ENTRY.md): research scope and continuation instructions.
* [output/status.md](output/status.md): current claims and the actual remaining estimates.
* [work/source-audit.md](work/source-audit.md): original target, primary-source checks, and the adoption boundary for prior results.
* [work/local-odd-field-projection.md](work/local-odd-field-projection.md): actual-model local odd-field projection, fixed defect amplitudes, a growing translation window, and the unresolved current entrance estimate.
* [work/review-local-odd-field-projection.md](work/review-local-odd-field-projection.md): independent proof and primary-source review, including the finite-volume uniform-integrability correction.
* [work/lee-yang-coordinates.md](work/lee-yang-coordinates.md): compact scalar-law coordinates, exact centered responses, a sharp finite-root error, and the remaining low-root estimate.
* [work/fourth-moment-variance-reconstruction.md](work/fourth-moment-variance-reconstruction.md): quantitative recovery of variance ratios from a non-Gaussian anchor, and the resulting conditional full-field theorem.
* [work/growing-block-normalization.md](work/growing-block-normalization.md): matching block-projection bounds at every radius, a valid all-Schwartz diagonal construction, and the coefficient cost for majority.
* [work/iic-lee-yang-response-bridge.md](work/iic-lee-yang-response-bridge.md): all fixed geometric source jets, an exact native merging-root obstruction, and stable signed cluster responses.
* [work/lipschitz-local-odd-moment-comparison.md](work/lipschitz-local-odd-moment-comparison.md): convex domination by a positive linear spin source, exact even-moment bounds, and polynomial constants for majority.
* [checks/README.md](checks/README.md): reproducible finite rational and numerical checks with their precise limits.
* [input/provenance.json](input/provenance.json): fixed repository snapshot and input blob identities.

The first priority is a fixed exponent and amplitude together with convergence of the complete field law along all meshes. Compactness after a variance-dependent normalization is already available; it does not settle either priority. The three earlier units are read-only research sources with equal standing.

The strongest new unconditional result is that every fixed local odd observable has one spin amplitude: subtracting that multiple of the spin field gives a residual that vanishes along all real meshes, in every finite L^p on Schwartz tests and in law in strong S′. The local support remains fixed; this does not select a limit or a fixed power for the spin field itself.

The strongest new conditional result is that convergence of all separately standardized positive-source shapes, together with one non-Gaussian limiting anchor, forces convergence of the whole variance-normalized field, all mixed Schwartz moments, and regular variation. Relative variance convergence need not be supplied separately: the fourth-moment theorem reconstructs it with an O(m⁻²+a) finite-mesh error. The actual shape convergence, persistent anchor, and fixed pure-power amplitude remain unproved.

Proof audits: [Lee–Yang review](work/review-lee-yang-coordinates.md), [sharp-bound addenda](work/review-lee-yang-addenda.md), [fourth-moment review](work/review-fourth-moment-variance.md), and [independent fourth-moment review](work/review-fourth-moment-variance-independent.md).

The growing-block analysis gives a finite-scale distinction: the reference-probe projection residual is comparable to min{1,(R/N)²} in every finite L^p, for every integer radius and all sufficiently large real N. At macroscopic radius, the convolution remains visible. The response bridge transfers every fixed geometric source jet between local odd representatives, but an exact two-endpoint example shows why this does not transfer individual root velocities near a merger. Signed separated-cluster responses have a stable contour formula. Neither result controls the unknown response of the spin field itself.

Additional proof audits: [block analysis](work/review-growing-block-full-sequence.md), [independent block source audit](work/review-growing-block-source-audit.md), and [entire response and merging zeros](work/review-iic-lee-yang-response.md).

The subsequent FKG argument removes the majority route’s exponential moment-constant loss. For every odd local observable O, its coordinate-oscillation sum A_O replaces the absolute Walsh/GKS constant, with the exact Gaussian even-moment envelope preserved. Convex domination is by a positive Ising linear source, not by a Gaussian law. Majority on m spins has A=m and a projection-normalized moment constant at most m². Growing-support covariance cancellation remains a separate requirement. See the [independent proof supplement](work/review-lipschitz-moments-full-sequence.md), including its centered replica extension, and the [source audit](work/review-lipschitz-moments-source-audit.md).
