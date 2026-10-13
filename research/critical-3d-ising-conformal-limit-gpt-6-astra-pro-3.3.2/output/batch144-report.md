# Batch144: the original-Q cost of the pendant-arm obstruction

**Unit Ising 3.3.2. Original target OPEN.**

Complete conditional independent PASS, zero required changes, actually read and accepted by root at2026-10-13 10:55:30 UTC. This review is conditional on the explicitly identified RRT143/ARM143 premises, which were already accepted and published; it is not an additional independent vote on either premise. Complete forming scrutiny was separately accepted at2026-10-13 10:39:39 UTC with zero independent votes.

## The additional original-law information

ARM143 proves that no uniform deterministic comparison can replace the source-weighted spin-row mean by the maximum row: a susceptible core with two long pendant arms gives an arbitrarily small mean/max ratio. That statement alone contains no useful probability information.

This batch pays for a specified family of those examples under the original law. For a finite induced core H and its admissible two-arm extension S_L, let p_beta([H]) and p_beta([S_L]) denote complete-component translation-orbit probabilities under the original chi-normalized endpoint mixture. The exact RRT factor gives
\[
 p_\beta([H])=\alpha(H)R_H/\chi_\beta.
\]
In a containing free box, the true complement of H includes both arm vertex sets and the true complement of S_L. Zero-field Jensen bounds its partition from below by the product of these three induced partitions. The two detached paths have partition (cosh beta)^(2(L-1)), so
\[
 \alpha(S_L)\le\alpha(H)(\cosh\beta)^{-4(L-1)}.
\]

Combining this with the complete ordered source matrix in ARM2, including all core/core, core/arm, same-arm and opposite-arm contributions, proves
\[
 \boxed{\quad
 p_\beta([S_L])\le
 \frac{2(\cosh\beta)^4}{(1-\tanh\beta)^2}
 (\tanh\beta)^{2L}p_\beta([H]).
 \quad}
\]
In particular, with q_c=tanh(beta_c)<1 and C_*=2(cosh beta_c)^4/(1-q_c)^2, the right side is at most C_*q_c^(2L)p_beta([H]), uniformly in beta<beta_c and the core.

## What may legitimately be summed

For any countable family of distinct core translation orbits, specify at most one admissible pair of arms per core and length. Then the probability that the complete original-Q component belongs to this family with arm length at least ell is bounded by
\[
 \min\left(1,\frac{C_*q_c^{2\ell}}{1-q_c^2}\right).
\]
The core-orbit probabilities sum to at most1. Output-orbit coincidences are harmless because this is a union bound. Arbitrarily many choices of attachment vertices or directions cannot be inserted without paying their multiplicity.

For a single prescribed length at least ell per core, the sharper bound C_*q_c^(2ell) applies. One concrete admissible family is the sequence of centered odd-sided cubes with the two straight arms attached at opposite face centers.

## Relation to the remaining gap

This is actual original-Q probability information for a narrowly specified geometry. It explains why the pointwise obstruction in ARM143 does not itself refute an annealed maximum-row estimate.

There is no proved implication from a small weighted-mean/max ratio theta_S to membership in this family. Therefore the bound is not a general lower-tail estimate for theta, does not prove E_Q kappa<=constant B, and does not close the joint induced-covariance/complement-potential/restoration-cost estimate. It yields no Binder floor or non-Gaussian conformal-limit theorem.

Read the [complete PAT1--7 proof](../work/pendant-arm-orbit-probability-bound.md), [actual review and reception record](../work/review-pendant-arm-orbit-probability-bound.md), and [source index](../input/batch144-source-index.json). The author candidate and its contemporaneous pending intake were preserved before adoption at a8cf84a1d752b4cd4065f72508eaa5005922ee22. Its mathematical premises are the stated RRT143 and ARM143 identities; reviewing this conditional consequence is not an additional independent vote on those proofs.

All arguments are analytic. No mathematical programs, numerical probes, simulations, graph/current enumeration, CAS or formal checkers were used. All13 other units remain equal and read-only. Original target OPEN.
