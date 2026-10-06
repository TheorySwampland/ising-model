# Self-review: cycle-cut contact stability

Ising 3.3.1. Research date: 2026-10-07. Baseline `a2348651e1403e2863734533c96b49d9e2af8236`. This is proof self-review of [the complete argument](cycle-cut-contact-stability.md), with independent finite spin, current and FK calculations. It is not an independent-agent audit, external referee report or formal certificate.

## Law and denominator audit

The original probability law is the common nonnegative G-weighted source mixture. Both independent augmented components use the original graph, each with a sourced and a sourceless current. The comparison graph is a genuine free induced deletion, with restricted source coefficients and its own variance V_D. It is not a conditioned Ising model, a mask of the original covariance, or a spanning forest drawn from a current.

For an inside full record, the two internal integer current weights are identical. The exterior factors are squared current-partition ratios. Vertex-insertion GKS proves the needed ratio order, with the hyperbolic factors retained. The single-record prefactor is s=V_D/V, not s^2. After taking the product of TWO record submeasures the factor is s^2. The code retains a one-edge counterexample to using the squared factor in the single-record bound.

The escaping mass is h, the exact TV from the deleted complete record law. It bounds the relative source variance loss ell because inside mass is at most s. Two independent original records escape with probability exactly 2h-h^2. On their joint nonescape event their contact submeasure is at most s^2 times the deleted contact. This argument does not need a source-dependent maximal coupling or a stochastic order for arbitrary current support events.

If V_D=0, all positive source sites are deleted and h=ell=1. The s^2 delta_D and s^2 Theta_D terms are defined through their zero unnormalized quantities. No inverse deleted variance is used. This is why keeping the variance prefactor is essential in the final bound.

## Fourth-moment estimate

The nested geometry is FK, not random current. Its monotone coupling follows from the explicit increasing one-edge conditional probabilities and finite common-uniform heat-bath updates. The added isolated deleted vertices carry zero source and produce only a constant FK factor. Each deleted cluster lies in a full cluster; its source mass is part of that full cluster's mass.

The two marginal conditional sign laws are evaluated separately. Both have fourth moment 3Q^2-2 sum mass^4. Positivity of source weights makes the fourth-power sum increase on merging and adding mass. Conditional Rademacher moments also increase on those operations. Therefore the conditional moment difference is nonnegative and no greater than 3(Q_H^2-Q_D^2), hence 6Q_H(Q_H-Q_D). The proof never asserts that all parent and child signs can simultaneously be independent in one spin coupling.

Conditional Jensen bounds E Q_H^j by E M_H^(2j). Ordinary Wick domination supplies the latter upper bound. The derivative mgf bound is a separate coefficientwise series estimate; differentiating a mere pointwise inequality would not suffice. At t=1/4 the exact majorant is 2sqrt(2)<3.

The entropy step uses the probability density (Q_H-Q_D)/(ell V). It is legitimate only when ell>0; ell=0 forces the nonnegative gap to vanish. Its tilted exponential expectation is bounded using (Q_H-Q_D)/V<=Q_H/V. This gives E[Q_H(Q_H-Q_D)]<=4V^2 ell log(3/ell). The factor six from the fourth moment then gives the factor 24. In the defect transfer it becomes 12, before applying the forest factor two. All log arguments are positive. The function x log(3/x) is increasing on [0,1].

This argument compares fourth MOMENTS, not an unproved bond monotonicity of fourth cumulants. It is independent of the previously refuted quantitative all-order Wick-defect formula and of CJN cumulant monotonicity. No such input has been restored.

## Source-cost conversion and its limits

The DSS covariance maximum in arbitrary signed fields gives a negative-semidefinite zero-field Hessian for each fixed spin pair. Nonnegative source contraction and repeated-label identities yield the fourth-cumulant slice and D_z^2<=4F_z^2 V^2 delta. The pinned-plus GHS identity gives D_z>=2F_z^3. This is the earlier unit's correctly scoped finite magnetic-field argument, reconstructed in the proof. It gives F_z^2/V<=sqrt(delta), including hidden sites with zero source coefficient. The theorem before this cardinality substitution does not need DSS.

The closed star formulas are checked against independent finite spin and current sums at small sizes. With n=m^6 leaves and tanh K=m^-4, the center hit probability is asymptotic to sqrt(delta). This only proves sharpness of the generic single-site influence exponent, not of the new contact modulus, and the example is not critical cubic data.

A feedback vertex number k is not the number of independent cycles: one vertex can intercept arbitrarily many cycles. The theorem therefore covers non-series-parallel graphs and unbounded overlapping-cycle counts with bounded k. It does not prove the same constant-factor comparison as on forests. For growing k, the displayed sufficient condition is k sqrt(delta)->0, not merely delta->0.

## Critical no-go calculation

A fixed positive plateau of the smooth source gives a source-scale cube I_N. Fixed-ratio sliding susceptibility bounds yield V comparable to N^3 chi_N and F comparable to chi_N on I_N, at every sufficiently large integer N. The actual d>2 critical statement of ADC Theorem 5.6 is used, not a regular-scale selection or its four-dimensional Gaussian theorem.

At each fixed N, only finitely many source sites and entries in I_N occur in the needed lower bounds. Free-volume spin convergence makes them hold in every sufficiently large genuine outer box, uniformly over subsets T of I_N. Finite correlations are bounded above by the prescribed infinite free correlations. The one-/two-visit bounds then give E|K intersection T|>=c|T|chi_N/N^3 and its second moment <=C|T|chi_N^2/N^3. The covariance diagonal is retained. Their quotient is c|T|/N^3. On this positive plateau the first source-mark marginal already gives the same hitting bound. The alternative second-moment proof is not a claim of a new spatial-intersection mechanism.

The plaquette packing is VERTEX disjoint, not just edge disjoint. There are order N^3 such plaquettes inside I_N. Every deterministic vertex cut making that cube acyclic must meet each one. Applying the dense-set estimate proves positive ACTUAL hit probability, not merely failure of a loose union upper bound. Cuts may vary deterministically with the outer box since all finite estimates are uniform over T. No whole-current infinite limit, random-domain uniqueness or weak-to-TV inference is required. An adaptive cut chosen after seeing the current is outside the statement.

The positive hit probability is not the physical two-current meeting event. The argument rules out a low-error deterministic forest replacement; it does not rule out an independent cyclic comparison theorem or prove the original non-Gaussianity requirement.

## Executed checks and publication boundary

The immutable source-fan oracle is hash-pinned and was not edited. Seven graphs give 188 vertex deletions, 818 inside-component mass comparisons, 168 forest-complement checks and 330 FK bond masks. They include K4, three triangles sharing an edge, a six-cycle, unequal couplings, a hidden zero-source vertex, zero couplings, disconnected components and complete source deletion. Original physical contact is computed through raw source sums and integer OR convolution, then checked against independent spin fourth moments. Augmented laws are computed independently from sourced-plus-vacuum convolutions.

A separate exact Rademacher computation checks 1,790 nested partition/source-deletion comparisons. Two small stars check the limiting-example formulas independently. Vertex-disjoint plaquette packing is checked for side lengths 2 through 16; the all-size lower bound is the written counting argument, not extrapolation from those values. The logarithmic tests use a rational LOWER bound for log(3/ell), so passing the stricter bound is rigorous. The free-deletion versus pinning variance guard is evaluated directly.

The final checker was run twice with byte-identical output; the prior common-source forest checker was also rerun unchanged and matched its saved report. These are finite regressions. They do not certify the external theorems, the analytic Jensen argument or the critical all-scale result. No independent mathematical reviewer or proof assistant has certified this batch.

Only five new Ising 3.3.1 files are intended for publication; other units remain read-only and equal-status. Ordinary Git transport failed to resolve github.com. A full checkout and full repository consistency run were not obtained, and the central generated views were not regenerated. No partial-inventory fallback or changed verification rule was introduced. Actual publication, concurrent-head checks and read-back hashes are recorded in the delivery manifest, rather than predicted here.
