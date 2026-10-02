# Self-review: weighted star information and tree attachments

Date: 2026-10-02. This is self-review plus independently implemented exact finite checks, not outside referee, independent-agent, or formal verification.

The central new estimate is J(q) <= 32 Lambda(q) R(q), with Lambda the norm of the weighted overlap covariance. The proof retains heterogeneous hub and leaf reveal probabilities before bounding them. The rank-one decomposition of the star covariance controls q_0 + sum q_i b_i^2, preventing an extra factor or a hidden hub observation.

The quadratic comparison uses Perron monotonicity of nonnegative matrices; the zero-diagonal comparison matrix is not presumed PSD. Conversely, the attachment compression uses a genuine Loewner inequality from total covariance. These two order notions are not interchanged.

Each attached branch is a BMS channel for its unique core overlap. Its explained fraction is bounded by sum q_d G(d,v)^4. The fourth power is required because overlap edges have reliability t_e^2, and squared prediction fractions contribute another square. The actual fraction is at most one even when this sum exceeds one; no artificial smallness condition is introduced.

The source must stay on the core. Otherwise the target and branch observations need not be conditionally independent given core overlaps. An exact three-vertex guard has actual information 3/5 after an invalid projection would yield zero. Attachments meeting two core vertices, and observed subdivisions of core edges, are not silently included.

The source-profile identity and covariance compression were checked directly on finite trees. Zero sampling probabilities are handled by omitting zero columns in the isometry. Zero couplings, hub-only observation, arbitrary nonnegative source weights, and zero source probes are included in the argument.

The standard-library checker was executed locally with uv, using Fraction arithmetic. It passed 16 complete table identities, 160 weighted information inequalities, 490 root-channel bounds, and 16 exact PSD checks. No Monte Carlo, eigenvalue tolerance, or GitHub Actions computation was used. The new theorem covers arbitrarily deep source-free observation branches, not arbitrary multi-junction source support or cubic-lattice cycles.
