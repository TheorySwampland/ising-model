# Self-review: parallel augmentation sectors and surviving moduli

Ising 3.3.1. Research date: 2026-10-06. Read baseline: `6564870944b493157f007b4cdd11c36293a12501`. This is a mathematical self-review of [the complete proof](parallel-augmentation-modulus.md), supported by independent finite spin/current sums. It is not independent-agent, external-referee or formal certification.

## Probability spaces and normalizations

The terminal data are t=G_B(u,v) and eta for intersection of root components in TWO INDEPENDENT double-sourceless current samples. Four integer currents are used for eta. The original repeated-root physical channel uses only two currents and has probability q=t^2. Keeping the roots when their parity sources cancel is essential. All partitions are current partitions, so vertex identifications produce no accidental spin-normalization factors.

For parallel blocks a single globally sourceless current restricts to two equally sourced blocks: empty/empty or uv/uv. Its relative weights are 1 and t_1 t_2. Nonempty sectors force an entire terminal path in that individual current, so any one of the four nonempty sectors already forces augmented contact. All FOUR currents must have empty block sources for avoidance, giving the fourth power in the denominator. Conditional on that event all block restrictions are independent. If both blocks have local avoidance, neither root component can reach its opposite port; thus switching from one block to another cannot create a missing contact. These are exact facts for two shared ports, not an extrapolation to a multiport region.

Series composition uses a single articulation and a distinct parity argument. The restrictions are unconditionally sourceless. The two disjoint cases yield q_1 eta_2+q_2 eta_1-q_1 q_2. Zero couplings and disconnected terminal channels are retained without division by a zero source correlation. Combining parallel edges into their summed coupling agrees with the single-edge formula, although this check is not used as a proof for blocks with internal vertices.

## Counterexamples and their scope

At K=log 7 the uniform six-cycle has rational tanh 24/25 and sech 7/25. The positive rational gap is measured against 1-(1-q)^2/2, which is an UPPER bound on q(1-log q). Thus the sign proves the desired violation without approximating a logarithm. The current oracle obtains eta independently, not from the asserted composition. The prior four-cycle theorem remains valid; the candidate all-graph extension was unproved and is now refuted.

Repeating the bad block in series keeps the excess eta/q-1 ADDITIVE while -log q is also additive. It therefore preserves the strict violation as q^m tends to zero. Four pendant source tails retain the root probabilities, since the core restrictions are sourceless and no tail can bypass the core. The explicit nearest-neighbor construction has maximum degree four and source separations 2m, at one fixed finite coupling. It is a free SUBGRAPH with omitted ambient edges, not the prescribed complete critical cubic state.

The identical-source witness is separate: five parallel twelve-edge paths, K=log 50, and w=1 at the two ports. The branch bound h<9/16 follows from an integral numerator bound, the lower bound on 1-p^m, and Bernoulli's inequality with a positive denominator. All three steps hold at the stated rational p. Parallel multiplication gives h^5. In the rank-one source mixture the two cross-port channels force contact; only uu|vv and vv|uu can avoid. Their combined original probability is 2/V^2, not an independent bare-source weight. The resulting comparison with the quadratic log upper bound is strict. The large network is validated analytically through proved formulas, not by a fictitious 57-spin raw enumeration. Its delta is close to one. No small-delta common-source counterexample or failure of every vanishing modulus is claimed.

## Uniform positive theorem

The polynomial U(t)=2t-2t^3+t^4 dominates a single-edge contact probability. Its series difference factors as a nonnegative expression; parallel composition preserves it exactly through 1-U(t)=(1-t)^3(1+t). Both operations are increasing in eta. This establishes the envelope at arbitrary recursive depth, independent of couplings and graph size.

For the logarithmic envelope the term is q(1-6log q), not 6q(1-log q). Keeping the constant term ONE is crucial: it makes the series identity exact. Parallel composition is nontrivial only when f(z)<1; this forces z<1/4 and S=x+y<=17/64. The bound on log(64/17) has a rational positive-series certificate. The maximum derivative of f is 24exp(-17/12)<9. The resulting surplus (8-153/64)xy exceeds the required 4xy contribution from the induced-sector denominator. Zero inputs and the clamped probability branch are handled separately. Coefficient six is not asserted optimal.

The theorem covers only the stated rooted two-terminal experiments and the proven pendant-source extension. A two-terminal decomposition does not license arbitrary four-source endpoint channels in its interior. Jensen averaging over such unproved channels would be an invalid extension; it is explicitly not performed. The original smooth same-source critical comparison remains a separate missing theorem.

## Executed evidence and maintenance

The immutable base oracle hash is checked before execution. Independent finite spin sums compute port correlations and fixed-channel fourth defects; direct zero/positive-even/odd current sums compute the augmented laws. Their three weights sum all integer multiplicities exactly. Six networks include cycles sharing two ports and nested cycles; a separate pendant graph checks distinct sources. The report also records rational counterexamples, the large common-source analytic check, polynomial-identity regressions and the explicit cubic embeddings. The code does not change an expected equality or relax a tolerance to make a check pass.

The general composition and modulus theorems rest on the written argument, not the number of small graph checks. Exploratory floating-point nonviolations are not included as evidence. The previous forest/square proof receives only a subsequent-result annotation; its valid theorem and checker remain unchanged. This correction does not assert that the general unit modulus had previously been established.

Only Ising 3.3.1 paths are changed. The ordinary Git transport still fails local DNS. No complete checkout has been obtained, so the full consistency checker and generated central views are not claimed updated. Their requirements are not weakened. Actual commit, concurrent-parent checks, replay hashes and read-back verification belong to the publication manifest after publication.
