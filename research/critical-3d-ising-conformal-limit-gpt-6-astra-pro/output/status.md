# Research status

Updated 2026-10-02. The fixed critical-lattice proposition is still unresolved. This unit has not established the pure-power normalization, unique full law, non-Gaussianity, or special conformal covariance required by [the target](../input/problem.md).

## Completed in this unit

[Absolute even-overlap information on a star](../work/star-overlap-information.md) gives a complete finite-model proof. For every finite zero-field ferromagnetic star, arbitrary nonnegative probe M, arbitrary observed vertex set D (possibly including the center), and every reveal probability 0 <= s <= 1,

\[
\mathcal J_D(s)=\mathbb E_{S_s}\operatorname{Var}(\mathbb E[M^2\mid\rho_{S_s}])
\le32s^2\mathcal B_D R_D(0),
\]

where B_D=max_{u in D}sum_{v in D}G(u,v)^2 and R_D(0)=(1/4)sum_{u in D}(E[M sigma_u])^4. No inverse-bubble smallness condition is needed. Both source and observation sets may occupy arbitrarily many arms, outside any one geodesic.

The proof introduces a uniform hidden-sign linear-prediction lemma, then reduces the star's conditional square exactly to independent-edge terms of degrees one and two. The theorem extends to independent binary memoryless symmetric observations, including Gaussian channels, and to components attached at single core vertices when observations remain on the core. Source-free and observation-free subdivisions of core edges are also allowed.

The proof uses no claimed continuum theorem from the predecessor. The finite-star result is new to this continuation; literature-wide novelty has not been established.

## Verification

The [exact verifier](../checks/check_star_information.py) passed 99 hidden-sign lemma cases, 1,290 star inequalities across 16 star models and all their observed subsets at five sampling probabilities, and 24 arbitrary-prior BSC-to-erasure comparisons. Original two-replica enumeration and the degree-two reduction agree exactly as complete probability/target-mass tables. All calculations use rational arithmetic, not Monte Carlo. The [stored report](star-information-checks.json) includes the script hash.

A [self-review](../work/review-star-information.md) records the proof dependencies, edge cases, and evidence limits. No independent agent or proof-assistant certification is claimed.

## Remaining route

The predecessor's gap is narrowed for a single branching junction. General trees with both sources and observations spread across multiple junctions are still not covered. The next missing estimate must control path-supported higher-degree source polynomials and preserve the original bubble/profile normalization without constants growing with depth. Cubic-lattice cycles need an additional argument even after a general-tree result.

The old unit remains read-only; this unit does not alter or certify its historical results. See the [ledger](../work/research-ledger.md) and [provenance](../input/provenance.json).
