# Self-review: a second-moment obstruction after original source contraction

Ising 3.3.1. Date: 2026-10-07. Baseline: `5d18557b32d0670bddf6dac2cd4627ec33c070d1`. This is self-review of `partition-ratio-second-moment.md`, with separately implemented exact finite calculations. It is not independent-agent, referee or formal certification.

## Object and normalization

The Q law is the original nonnegative common-source, G-weighted law of one sourced-plus-vacuum marked component. Two Q samples are independent. Theta uses four currents, while delta is the physical two-sourced-current defect. The measure nu on disjoint Q-component pairs has mass 1-delta, not one. Its exact marginal is Q(S)V_(Omega minus S)/V. The ratio R uses SQUARED vacuum current partitions, not spin partitions or source partitions. The derived H2 is unconditioned: no division by P(disjoint) or 1-delta occurs. Formula (7) cancels the whole-graph W exactly and keeps V squared.

The inherited deletion/switching identity and complete-component recursion were read at the pinned remote baseline and rederived. GKS supplies only variance ordering under deletion and vertex-set partition log-supermodularity. No disputed Ursell bond monotonicity, field covariance maximum, critical exponent or Gaussian scaling theorem is used.

Cauchy--Schwarz in (8) is valid. Its hypothetical extra premise H2<=1 is the object refuted, not the resulting contact inequality itself. The truncated bound records TWO still-unproved critical inputs, a nu-tail mass and a truncated second moment; it is not counted as a new positive contact mechanism. The zero-denominator branch is handled before any division.

## Connected homogeneous construction

There are m cliques with n vertices each and one distinguished vertex per clique. All joining edges connect successive distinguished vertices; all edges, inside and between cliques, have K=log2. Every source weight is one. The degree grows with n, so this is not a cubic lattice, a critical state or a fixed-degree construction.

Writing each block spin as a root sign times a relative spin makes the root chain and all relative-spin blocks exactly independent. The source amplitude T_i is bounded by n but need not be nonnegative. The fourth-cumulant bound uses absolute moments and explicitly handles all repeated-block patterns; it does not infer four-point decay solely from two-point decay. The sum over sorted indices retains all three gap variables and at most 24 permutations. The resulting bound is uniform in clique size. For augmented contact, block visits are bounded by the actual G-weighted first-mark probabilities and the genuine root one-visit formula. Independent samples permit the sum of squared block-hit probabilities. No conjectural clique contact comparator enters.

The Bernoulli subset coupling is conditional on both individual parity graphs. With both parities even, the double-current edge is open with probability tanh(K)^2; any odd parity forces it open. Independent edge uniforms then give the Bernoulli subset. This is not a general FKG or source-monotonicity assertion for current supports. The disconnection union bound selects a component of size at most half the clique, then bounds the sum by exp(u_s)-1. The exact rational base at 32 and the decreasing successive ratio prove the bound for every larger size.

For S,T partitioning one clique, the complement partitions factor across the retained bridges. Exactly one half contains the distinguished root, so its complement retains d_i joining edges and incurs cosh(K)^(2d_i) in the SQUARED partition. Equation (20) retains this factor. All ordered balanced subsets are counted once each; the other disjoint pairs only add nonnegative terms. The lower constant 9/62500 and the defect upper constant 6250/3 are checked exactly. Choosing m=2^(n/2) is AFTER the finite n,m inequalities are proved, so no exchange of infinite limits is required.

## Finite evidence and limitations

Six smaller fixtures compare the complete subset law against the unchanged raw-current oracle and spin moments. Exact source/no-meeting first moments, all marginals, full and truncated second moments, and bridge cancellations are checked. The K6 value comes from exact induced spin sums plus the proved component recursion, and is separately reconstructed by the exchangeability recurrence. A raw 3^15-current enumeration of K6 is explicitly NOT claimed. The large clique chains are not materialized or enumerated; the report evaluates their analytic bounds only.

The two block-spin fixtures independently sum 64 and 512 spin configurations. They check 15 and 35 mixed moments through degree four, then all 16 and 81 ordered block-index cumulants. The actual connected two-triangle graph checks all 12 nontrivial complementary half partitions and rejects omission of the bridge factor. An independently evaluated disjoint union checks the normalization identity (25); it is not substituted for the connected proof.

An exploratory floating diagnostic had an incorrect proper-subset loop and was discarded. The final exact all-subset code was implemented separately, reconstructs its values from spin sums, and agrees with the independent current and clique-size calculations. No exploratory value, fitted curve or nonviolation is evidence. Neither old verifier nor any expected equality was modified.

The manuscript proves failure of every graph/source-uniform UNTRUNCATED second-moment bound even when delta and Theta vanish. It does not refute an all-graph contact modulus, the cubic critical target, or a critical-specific truncated inequality. The active task remains a genuinely source-preserving signed estimate or independent native capacity spread. Original O1--O5 remain unresolved.

Only five new Ising 3.3.1 files belong to the batch. The retained prior oracle is a read-only dependency, not a changed file. Other units are read-only and have equal reference authority. The previously blocked separator-obstruction batch is not republished or re-encoded. Ordinary Git still fails DNS; complete-checkout consistency and central view generation remain unrun. Actual replay and publication hashes are recorded after execution.
