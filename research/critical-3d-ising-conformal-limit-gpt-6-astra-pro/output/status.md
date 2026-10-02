# Research status

Updated 2026-10-02. The fixed critical-lattice proposition remains unresolved. This unit has not established the pure-power normalization, unique full law, non-Gaussianity, or special conformal covariance required by [the target](../input/problem.md).

## Completed finite-model results

The [original star theorem](../work/star-overlap-information.md) proves J_D(s) <= 32 s^2 B_D R_D(0) for arbitrary nonnegative sources and observations on a finite ferromagnetic star. It includes optional hub sampling, symmetric noise, and its stated attached-component corollaries.

The [weighted refinement](../work/weighted-star-tree-attachments.md) proves

\[
\mathcal J_D(q)\le32\Lambda_D(q)\mathcal R_D(q),\qquad
\Lambda_D(q)=\|\operatorname{diag}(\sqrt q)(G(d,e)^2)\operatorname{diag}(\sqrt q)\|,
\qquad \mathcal R_D(q)=\tfrac14\sum_dq_dF_d^4.
\]

This includes heterogeneous independent reveals and BMS channels bounded by the respective uniform-input fractions q_d. Homogeneous sampling replaces the earlier maximum row sum by the smaller overlap covariance operator norm. There is no smallness assumption.

A general core-transfer theorem preserves both this norm and the source-profile factor when source-free trees are attached at individual core vertices. Applying it to a star gives the same constant 32 for sources supported on a star subgraph and observations anywhere in arbitrarily many, arbitrarily deep attached branching trees. The branches need not be unobserved. Source support spread over several junctions remains outside the theorem.

The [source-response recursion](../work/tree-source-message-recursion.md) gives exact closure of the likelihood and five conditional responses for arbitrary source support on a tree. An independently derived positive, unnormalized sector update has nonnegative coefficients and preserves a sectorwise moment cone. A fixed output is evaluated in a linear number of arithmetic operations, without expanding all source-path monomials. This is an identity and positivity result, not the general-tree information inequality. A one-edge example shows why component even information alone cannot close an induction.

## Verification

The first checker passed 99 hidden-sign cases, 1,290 star inequalities on 16 star models, and 24 arbitrary-prior BSC-to-erasure comparisons; see [its report](star-information-checks.json).

The new [weighted-tree checker](../checks/check_weighted_tree_information.py) passed 16 complete original-replica versus overlap-path table identities, 160 weighted information inequalities, 490 root-channel inequalities, and 16 exact PSD compression checks; see [its report](weighted-tree-information-checks.json). It uses an exact lower Rayleigh bound in the tested spectral RHS, so no rounded eigenvalue acceptance is involved. A three-vertex observed-source projection guard has actual information 3/5 versus the incorrectly projected zero.

The [source-message checker](../checks/check_tree_source_messages.py) passed 5,952 full probability-and-five-response comparisons, 5,952 independently coded sector-recursion comparisons, 64 root-independence checks, and 243 comparisons for cyclic blocks joined by a genuine bridge; see [its report](tree-source-message-checks.json). The sector cone is checked at each intermediate merge.

All computations were executed locally with rational arithmetic. The proofs have labeled self-reviews and separate implementations, not independent-agent or proof-assistant certification. Literature-wide novelty is not claimed.

## Remaining route

The attachment result removes observation-only branching and depth as separate sources of constants. It does not remove source-bearing junctions: conditional target responses there cannot be replaced by a single channel for the root overlap. Five retained responses now give exact closure, including a positive polynomial form. The remaining estimate is a depth-uniform bound on the observation-averaged quadratic-over-linear information functional, with the original covariance/profile normalization. Cubic-lattice cycles require a further argument.

The predecessor is unchanged and is not retrospectively certified by this unit. See the [ledger](../work/research-ledger.md) and [provenance](../input/provenance.json).
