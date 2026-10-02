# Self-review of the star-information theorem

Date: 2026-10-02. This is an explicitly labeled self-review and an independent *implementation* check, not an independent-agent review or a formal proof certificate.

## Dependency audit

The universal proof in [star-overlap-information.md](star-overlap-information.md) uses only the exact finite-star factorization, conditional expectation in L2, elementary binary regression, Walsh orthogonality, finite matrix row-sum bounds, and the stated nonnegative weights. It does not use the predecessor's claims about tangent fields, rotational invariance, random-current endpoints, or the continuum information experiment. The channel replacement appearing in the predecessor is reproved with its arbitrary-prior hypothesis retained.

## Checks against likely errors

* The hidden central overlap is fair and independent of the edge variables, but conditioning on it can increase even-target information. It is not supplied for free in the degree-one estimate. The one-edge diagnostic has information 0 with only a leaf observed, 3/5 with root and leaf observed, and therefore (3/5)s^2 when both are independently sampled. A free root would incorrectly give (3/5)s.
* The degree-two polynomial is obtained from the conditional expectation of the square. Squaring a conditional mean would lose conditional-variance terms. The verifier compares entire observation probability and target-mass tables from two original spin replicas against a separately implemented polynomial expression.
* In the hidden-sign lemma the weak-bias threshold is B <= 1/2. The observation density is bounded below by sqrt(1-B), so the use of its inverse is justified. In the complementary regime the dominant-coordinate split avoids a small-denominator assumption. Coefficients in this lemma may be signed; nonnegative Ising probe weights are needed later for the F_i bound.
* The root-retained event has probability s and must be counted separately. The linear term then has averaged contribution s^2, not s. Equation (26) retains both mask factors before using the root row of B_D.
* The off-diagonal matrix in the quadratic bound need not be positive semidefinite. Only symmetry and its nonnegative row-sum bound are used.
* The statement includes zero couplings, zero weights, empty observation sets, singleton observations, a center-only observation, strongly unequal couplings, and s=0 or s=1. No division by a coupling or probe weight is made. Finite couplings imply |b_i|<1 throughout.
* For general symmetric channels, their noise is independent conditional on the input vector. The uniform-input coefficient is used to upper-bound the gain for every conditional prior, rather than incorrectly assuming the prior remains uniform after other observations.
* Attached components meet the core at one vertex each. A component joining two core vertices, or observations inside the attached components, is not covered by that corollary. Subdivided arms have no internal sources or observations in the stated additional case.

## Executed checks and their limitations

The pure-standard-library verifier was run locally with `uv run --offline python checks/check_star_information.py --write-results output/star-information-checks.json`. It passed 99 hidden-sign cases (including signed coefficients and a dominant nearly deterministic coordinate), 1,290 star inequalities on 16 models, and 24 arbitrary-prior BSC-to-erasure checks. All comparisons are exact Fraction arithmetic. There is no floating-point acceptance tolerance.

The reported maximum ratios are descriptive statistics of this finite test set, not estimates of the optimal constants. The general proof supplies the all-size and all-coupling claim. The tests do not verify the general-tree bound, the critical three-dimensional model, or the complete CFT target. No literature-wide novelty or outside referee validation is claimed.
