# Self-review: likelihood truncation and a bounded-degree strip

Ising 3.3.1. Research date: 2026-10-07. Baseline `6a427f00b537682e2eef2cadf3c0a1dd7f38467f`. This is analytic self-review of `likelihood-strip-obstruction.md`, not independent mathematical or formal certification.

## Probability and normalization

Q is the original same-source, G-weighted law of one sourced-plus-vacuum marked component, including repeated marks. Mu is Q tensor Q. The switched measure nu has mass 1-delta, and its original marginal is Q(S)V_(H minus S)/V. It is not an independent physical two-current law. Only delta<1 allows normalization to rho. The checker handles the single-site delta=1 case without division. Current partitions, their squares, and spin partitions differ by the specified factors; for a complete two-part cover the spin factors of two cancel exactly.

The first moment and component recurrence are credited inherited inputs. Positivity R>=1 comes from ordinary vacuum-partition log-supermodularity and GKS; no Ursell bond monotonicity or arbitrary source-conditioned partition comparison is used. Theta>=delta follows from those same identities.

## Truncation and bounded distance

On the disjoint sector, R>=1. Thus nu-mu has positive mass Theta-delta there and negative mass Theta on intersections. This proves the L1 identity with no missing factor two. Normalizing nu makes its density at least one throughout the disjoint sector, so the probability-TV identity is exactly Theta. The marginals are controlled using s in [0,1] and E s=1-delta. Their product comparison costs 2delta-delta^2; no marginal-to-joint implication is asserted.

The two estimates at fixed L>1 are elementary pointwise inequalities. R times the tail indicator must be retained. The equivalence is stated only along a sequence with delta_N->0 and for a fixed L. At a growing threshold the factors L and L/(L-1) still matter. The existing truncated criterion remains correct, but does not on its own make the critical question easier. The chi-square formula includes the factor (1-delta)^2.

## Homogeneous induced geometry

The counterexample is the entire width-three square grid, embedded in Z^3 with the third coordinate zero. It is induced on that vertex set and has degree at most four; no middle-row or connecting edges are removed. Every coupling is log7 and every source coefficient is one. Its fixed-width and fixed-temperature qualifications are retained. It is not assigned the infinite critical Gibbs marginal or coupling beta_c.

A binary word assigns every middle vertex to exactly one of the top and bottom spanning sets. They are connected, have sizes at least m and sum to 3m. The 2^m pairs are ordered by the top row's ownership; no extra factor two is claimed. There is one vertical cross edge per column and at most m-1 middle horizontal cross edges. These are genuine original interactions. Their energy is bounded only when proving R<=7^(4m-2), not discarded in the source law.

The double-current Bernoulli subgraph is constructed conditional on both parity graphs. Odd edges are forced open; two even counts produce open probability tanh(K)^2. The independent uniforms then supply a fixed spanning-tree event even after averaging parities and source endpoints. This justifies B(U)/W(U)>=|U|p^(|U|-1). No source path is mistakenly assumed fixed in a cyclic graph.

## Uniform strip response

The column chain has eight states. The future message is retained in pi_j. The ratio of exp(K s dot t) lies between exp(-3K) and exp(3K), giving one common minorizing measure with coefficient epsilon=exp(-6K), not a product over the strip's length. Iterated row contraction controls the whole past/future vector distribution across a gap. This is an exact finite-strip consequence, not an imported infinite-volume mixing premise.

All one-spin means vanish. The correlation bound 2r^distance gives F_x<=12/epsilon and V<=36m/epsilon; GKS supplies V>=3m. For a fourth column cumulant, splitting at the largest positive gap produces independent groups with zero mixed cumulant. The zero-mean cumulant polynomial changes by at most 14*3^4 times probability TV. This covers repetitions across distinct columns, while the all-equal case has the direct bound 4*3^4. Summing three gaps and at most 24 permutations yields the displayed 40824epsilon^(-3)/m defect bound. The argument does not infer fourth-cumulant decay just from pair decay.

The augmented-contact upper bound uses its own one-visit identity and independence of the two augmented samples. Summing squared occupations gives 6912epsilon^(-4)/m. No conjectural contact comparator is used. The original physical defect remains nonnegative by finite switching, not by a generic property of Markov chains.

The H_2 lower prefactor uses the proven O(m) variance upper bound, not the invalid assertion V is exactly proportional to m at finite length. For the fractional moment 39/20, each full-cover term is its H_2 contribution times R^(-1/20). The positive cut-energy bound supplies at least 7^(-m/5), giving the claimed base. The rational inequality [2(24/25)^6]^5>7 is checked exactly. The huge constants in the upper bounds are sufficient for limits and are not presented as usable simulation thresholds.

## Check and remaining obligation

Two inherited checkers are hash-pinned before import. Smaller Q laws are checked by independent complete integer-current sums. All induced subsets of the nine-vertex strip use exact spin partitions and the already proved recurrence; a 3^12-current enumeration of that fixture is not claimed. Four likelihood fixtures and three strip fixtures check every displayed measure identity and all four cutoff thresholds. Fourteen complete-cover choices check connectivity, exact cancellation and the fractional lower comparison. Independent column recursion matches direct spin moments for m=1,2,3 and checks all 1600 actual finite-message Doeblin entries for the selected lengths. Larger finite recursion values are explicitly not the proof of the limiting result.

Both the original contact question and O1--O5 remain unresolved for the prescribed critical cubic model. This batch closes only the stronger moment route under geometry qualifications and identifies the exact bounded-dependence quantity. It does not promote the counterexample to the critical state, infer joint independence from nearly correct marginals, or treat a reformulated criterion as a positive lower mechanism.

Only five new Ising 3.3.1 files are intended for publication. All inherited verifier bytes, peer units and repository instructions remain unchanged. Ordinary Git failed DNS; full-checkout consistency and central generated views are unrun, not replaced with a partial inventory. The separate blocked publication is not retried. Actual repeated reports, final commit and read-back hashes are recorded after execution.
