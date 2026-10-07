# Self-review: a non-Gaussian gap in source-conditioned transport

Ising 3.3.1. Research date: 2026-10-07. Baseline `03a9bfc31af54729b01497f79235d6822eb4cde6`. This is analytic self-review and separately implemented finite calculation, not independent mathematical certification.

## Probability and source audit

The graph is a complete graph with a common finite coupling, not a nearest-neighbor cubic graph. Q_ab is the full sourced-plus-vacuum component, not the odd-edge component or the two-sourced-current physical union. Four distinct marks are fixed before the conditional transport optimization. Both conditional marginals are retained given both source pairs. In the all-one source average, the original ordered G-weighted law and its own variance are retained. Repeated labels are counted, not conditioned away. The three-pairing optimization is identical only because distinct quadruples are equivalent under full permutation symmetry and repeated quadruples have exact channel certificates.

The known inequality c<=p is an input proved in the preceding note; no pointwise event inclusion is assumed. The new upper coupling is deliberately not a physical current coupling. It can be lifted to complete current records by their conditional laws, but neither physical joint current independence nor the switched partition-ratio weights would be preserved. Its purpose is to expose the permissiveness of the optimization, not to construct an alternative model.

## Exchangeability and finite capacity formula

A component meeting either of the other pair's two mandatory roots cannot participate in any avoiding subcoupling. The remaining sublaw has total mass a_0, not one. Both sublaws have the same size masses by swapping root pairs. Full permutation invariance of the n-4 unmarked vertices makes each conditional subset uniform. A size flow on j+k<=n-4 can therefore be lifted by uniform disjoint subsets with exactly the specified marginal sizes and positions. This symmetry is substantially stronger than spatial translation or rotation invariance.

The minimum size in any chosen left size-family determines its nested right neighborhood. Including all larger left sizes only increases the Hall excess, which proves the tail-minus-head formula. The normalization is 1-a_0 plus the unnormalized size deficiency. The singleton extra-set case is excluded from the factorial-moment bound; n>=6 ensures at least two extra vertices. The synchronous-size permutation coupling supplies an upper bound, not necessarily the exact optimum.

The visit identities have four distinct vertices when used: outside ab, a single visit is g and two visits are at most 2g^2. They are precisely ADC's finite one- and two-visit statements, not an unsupported all-k extension. On j>m/2, j(j-1)>=m(m-1)/4. This controls the unnormalized good-law tail by 8g^2 without division by a possibly small a_0. Inclusion-exclusion for the other roots provides 2g-2g^2<=1-a_0<=2g.

All induced clique partitions keep the original coupling. In the complete-component recurrence, choosing the j-2 additional vertices yields binomial(s-2,j-2); using binomial(s,j) would lose the fixed source marks. The current partition includes the cosh prefactor. The rational high-temperature representation and the raw-current oracle use different implementations and agree at their common finite fixtures.

## Fourth moment and critical-window audit

The ordered counts of the repeated patterns 4, 3+1, 2+2 and 2+1+1 are checked directly. Their D4 values are 2, 2g, 2g^2 and 2g^2, not their raw four-spin correlations. Summing produces r_n; the distinct weight is A_n. The inequality r_n<=6/n and A_n->1 under ng_n->infinity make the common-source asymptotic independent of rare internal repeated pairs. No source probability is divided out in this step.

The canonical mean-field law has K_n=1/n, i.e. beta_n=1. The Gaussian integral introduces an auxiliary scalar while preserving the exact spin marginal, including the constant self-energy cancellation. Quartic domination on a shrinking x-neighborhood and quadratic domination outside it give all fixed absolute moments, not weak convergence alone. Conditional bounded-spin fluctuations are o(1) after n^(3/4) normalization. Strict positivity of the limiting fourth defect follows from strict Cauchy-Schwarz using E Y^4=3 and E Y^6=9E Y^2, rather than decimal gamma evaluations.

The finite checker also uses K_n=atanh(1/n). This is explicitly not the same finite model as K_n=1/n. Its beta_n=1+O(n^-2) lies in the same b=0 critical window established in the proof. For deleting floor(a sqrt(n)) vertices, the original canonical coupling 1/n is retained; the surviving beta is m/n and its window parameter tends to -a. Resetting the coupling to 1/m would erase the finite response and is rejected by an exact finite negative comparison. Differentiation of the quartic tilt integral is dominated and yields a strictly negative variance derivative.

## Scope and executed evidence

The theorem rejects a universal converse from positive physical defect to positive optimized source transport. It does not retract the valid lower bound, disprove a contact modulus between physical and independently augmented probabilities, or show that the actual cubic critical transport vanishes. It does not assert the complete component laws contain no four-point information. The lost information concerns the relaxation to arbitrary couplings, which no longer keeps the source-preserving deletion weights.

The new code is checked against the unchanged full-set rational flow and the unchanged integer-current oracle; these are credited dependencies, not freshly independent implementations. New binomial sums are separately compared with direct full-spin enumeration. Five physical fixtures, 30 abstract exchangeable laws, 35 two-visit inequalities, 5650 repeated quadruples and three inherited-coupling deletions are checked. The n=32 exact rational recurrence is not raw current enumeration. A nonexchangeable shared-vertex example has true cost one while its unjustified size-only formula gives zero. Finite diagnostic decimal strings are presentation of exact fractions; no inequality relies on floating tolerance or asymptotic extrapolation. The prior source-resolved checker also reruns byte-identically.

Ordinary Git failed local DNS. Full-checkout consistency and central generated-view rebuilding remain unrun; no weakened checker or partial-inventory substitute is used. Only five new Ising 3.3.1 files are intended for publication. Peer units and inherited checker files are read-only. Actual publication and final file hashes are recorded separately after execution.
