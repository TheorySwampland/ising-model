# Self-review: exact contact data across a separator

Ising 3.3.1. Research date: 2026-10-07. Baseline `ebfb540c78310f8b4ed4da2ea20fb96508fa8633`. This is analytic self-review with separately implemented finite calculations, not an independent mathematical review or formal certification.

## Source and probability boundary

The four-current sample has sources ab, cd, empty, empty, with all four currents conditionally independent. The two endpoint pairs use the SAME original positive source and their true G-weighted law. Canceling the sourced partitions gives exactly w_a w_b w_c w_d times the raw four-current product divided by V^2 Z^4. The denominator has four vacuum factors, and the spin partition differs from Z by 2^{|V_H|}. Empty source parities retain all labels. All finite sums and infinite multiplicity sums have positive finite mass.

Physical contact is connection in n_1+n_2. Augmented contact is DIRECT intersection of the rooted components in n_1+n_3 and n_2+n_4. These events have ordered probabilities by the external switching/disentangling theorem, but neither contains the other under the particular four-current coupling. The positive off-diagonal entries in the new path calculation must not be confused with a counterexample to the marginal theorem. No previous valid probability inequality is retracted.

Every source vertex and every separator-internal edge has a unique owner. Local source parity is subtracted before defining the residual boundary parity. Equality of the two residuals is precisely the global source constraint, including when a piece owns an odd number of occurrences. Local vacuum sectors alone are not sufficient. Repeated occurrences have the same physical owner but remain separate factors and observable labels.

## Sufficient geometry and safe forgetting

The local record distinguishes three unions: the physical union, red augmented union and blue augmented union. Each partition includes isolated visible vertices. An inactive component, with no separator vertex and no source mark, cannot later join a same-colour global root component. An intersection with such an unrooted component cannot change that fact: switching colours is not allowed in either individual root component.

Same-colour partition joins recover global connectivity by decomposing paths at the separator. Every global red/blue common vertex is already a common vertex inside at least one piece; each local component involved must reach a separator vertex or its global mark, hence is active. Conversely local incidences remain true after joining. This proves the exact UNION of transported incidences. Taking transitive closure of the bipartite incidence graph would count multiple colour changes through unrooted components and is incorrect.

Forgetting a boundary port is allowed only after no future piece can be incident there. All marks needed to read the final observable remain. Associativity follows by equality with the actual union signature, not by an assumed Markov property of current clusters. The signature bound uses Bell(s+4)^3 partitions, four parity vectors and at most (s+4)^2 incidence bits. It is an upper bound, not a minimal description claim.

## Avoidance transform

The smaller array stores, for every fixed base record and every pair of red/blue cell subsets U,W, the raw weight of no incidence in U times W. The same-colour joining maps do not depend on incidence. Global avoidance of selected components is equivalent to local avoidance in both pieces after inverse-image selection. Therefore its indicator and raw weight factor, which proves the exact product-sum contraction. Conditional independence of separate incidence bits is not needed or true in general.

Empty rectangles recover the total base weight. Singleton queries at the final roots recover augmented avoidance. Intermediate global root classes may include several local cells, so merely retaining singleton queries would not close the operation. The bound 4^{s+4} is for the number of scalar avoidance entries per base, not for the number of possible incidence patterns. The transform is observable-specific; no reconstruction of the full incidence probability distribution is claimed.

The signed objective C times physical contact minus augmented contact is not positive in each compatible tensor cell. The example with only the added red vacuum current crossing the connector makes it negative for every C. An all-source inequality would require relations among different cells and their weights. Neither positivity of the raw weights nor exact state compression supplies those relations.

## Exact negative control

Both three-edge records in the proof have total edge counts (2,2,2), and every current's parity is empty. A subset union connects the two visible endpoints exactly when it contains current indices 1 and 2. All fifteen such partitions agree. Rooted augmented contact differs because the connector of current 2 can be an unrooted component in one record. Full-record weights are equal and positive for every finite positive K; their positive-even count-class weights at K=log 2 are 1/64.

The four distinct source leaves add odd edges in the appropriate sourced current. They preserve connector parity and total counts, and all fifteen partitions on both separator ports AND all four source marks remain equal. The raw class weights are 81/16384. This is a counterexample to deterministic sufficiency of a compressed record, not to a source-averaged probability bound. Common source weights give both records positive mass in the same channel.

For the joint probability table, the four vacuum currents on a tree have independent even edge counts. At K=log 2 each edge is absent with probability 4/5. Enumerating all 4096 support tuples sums to one and matches the independent physical and augmentation formulas. Pendant-source paths force each designated root to its connector port. Other leaf decorations cannot bypass the connector, so its event pair has the same law with four distinct sources. Nothing identifies these thin finite graphs with marginals of the full critical lattice.

## Executed check and remaining scope

The standalone checker independently sums spins, current count classes, supports and connected-set incidence. It checks all 60 global parity sectors of five models, 144 spin/current source partitions, and original-source physical moments in 755 endpoint channels. Its 3044 source-ownership checks include 62 feasible odd residual cases. The 19,520 two-colour support pairs test geometry even independently of physical current weights; 64 triple joins test associativity with intermediate forgetting.

The separate avoidance checker builds the complete local four-current tensors of two paths with unequal couplings. Each has 625 allowed support tuples when boundary source sectors are included. Direct enumeration on the entire square uses 65,536 four-current vacuum support tuples. Every one of the 72 final rectangular-avoidance entries agrees with the contraction over 124 compatible base-partition pairs. The physical and augmented marginal values are separately extracted. Dropping nonempty local source sectors loses positive mass. The companion file hash is recorded; neither checker calls an optimizer or uses floating tolerance.

The general all-interface conclusion rests on the finite proof, not on extrapolation from these examples. No large three-dimensional tensor was enumerated, no critical lower bound was obtained and no uniform comparison modulus was proved. The original source-preserving signed interface inequality remains the active obstacle. This batch does not depend on the unpublished critical-separator manuscript as a theorem input; the prior blocked write is not retried, re-encoded or routed elsewhere.

Only new Ising 3.3.1 files are included. Other units and repository rules are read-only. Ordinary Git failed DNS; a full checkout and its consistency checker were not obtained. Central generated views are not claimed updated. The actual new commit, any concurrent update and read-back hashes are recorded after execution rather than predicted here.
