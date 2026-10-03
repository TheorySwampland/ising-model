# Research status

Updated 2026-10-03. The [fixed critical-lattice target](../input/problem.md) remains unresolved. This unit has not proved the specified pure-power normalization, unique full field limit, critical non-Gaussianity or special conformal covariance. Auxiliary current/channel theorems do not settle that conjunction.

## Latest: collision at the actual source/bubble scale

The [source-cluster note](../work/source-cluster-collision.md) applies the checked finite two-visit current theorem of Aizenman--Duminil-Copin, arXiv:1912.07973v4, Proposition A.3. Q chooses ordered endpoints with weight w_x w_y G_xy/V, then forms their marked component from a sourced current plus one independent sourceless current. Sources are nonnegative; hidden source sites and repeated endpoints are retained.

For two INDEPENDENT Q components and Z=|C_1 intersection C_2 intersection D|, write V=E M^2, r_i=F_i^2=(E[M sigma_i])^2, A=sum_D F_i^4, C_D=(G_ij^2), B=||C_D|| and R=A/(BV^2). Then

\[
 EZ=A/V^2,\qquad EZ^2\le4r^{\mathsf T}C_Dr/V^2\le4BA/V^2,
\]

\[
 P(Z>0)\ge R/4,\qquad
 P(Z\ge\theta A/V^2)\ge(1-\theta)^2R/4.
\]

A nonnegative weighted version keeps the source quadratic form. Independent Bernoulli pins of density p=alpha/B hit the intersection with probability at least alpha R/(1+4alpha). This is geometric thinning, NOT binary symmetric channel reliability. The primary visitation theorem is cited, not claimed as new; the source-sensitive consequences follow by finite sums and second moments.

## The physical fourth-defect event is kept distinct

The normalized defect delta=D_4/(2V^2) is a TWO-sourced-current interlacement probability. It is also exactly E_Q ell(C), where ell(C)=1-V_(H minus C)/V and the deleted variance uses the induced free graph and surviving original source weights. The known comparison is delta<=P(C_1 intersects C_2). Its direction does not turn the new collision lower bound into a physical defect lower bound.

A one-edge guard at tanh K=1/2, source sigma_0+sigma_1, has independent augmented-cluster collision probability 7/8 but delta=5/6. For every Bernoulli pin density p>0, the collision-hit probability exceeds actual normalized odd-minus-even pin information by EXACTLY p^2/24. Coefficient-one transfer therefore fails even at arbitrarily weak pin density; smaller-constant or critical-model-specific comparisons are not ruled out.

Combining deletion loss with the second moment gives

\[
 P(Z\ge A/(2V^2),\ \ell(C_1)\le\varepsilon,\ \ell(C_2)\le\varepsilon)
 \ge R/16-2\delta/\varepsilon.
\]

On the preceding CONDITIONAL Coulomb tangent, the fixed smooth ball source has R tending to R_*>1/2. The resulting lower limits exceed 1/8 for a collision, 1/32 for at least B/4 common vertices, and 1/20 for pin-hit at p=1/(6B). If Gaussian fourth moments are also assumed, positive-probability large collisions must occur between two clusters whose individual deletion losses vanish. This is a necessary configuration, not a contradiction. Finite outer boxes are exhausted at fixed scale or chosen diagonally; no infinite marked-cluster law or random-deleted-domain convergence is assumed.

The next geometric estimate must relate collision to deletion loss while retaining the source likelihood. Original covariance-operator convergence does not automatically control random deleted domains. The finite-strength channel minorant and positive physical contrast area remain unproved.

## Selected-scale batch restored to remote main

Fresh GitHub capability discovery exposed working writes. Local commit 15c95b1022605e80243816475fdcc384b38c7b5d was restored as a384d2f26238e8cf571703f1fa3c60c52cf9ec44 with EXACT root tree 26c22e4a7b34b6b9e9e84289be9feb8128a078bd and all nine file hashes preserved. Its checker was rerun with the original report reproduced, and the non-force main update was independently read back. The [restoration mapping](../input/restored-selected-scales-2026-10-03.json) supersedes historical unpushed wording in its ledger and delivery manifest. No explicit cache-deletion action is claimed. Ordinary Git still failed DNS resolution; authenticated Git-data writes were used.

The [selected-scale theorem](../work/selected-bubble-source-scales.md) proves B_N comparable to chi_N^2/N^3 and R_N>=c>0 for one fixed smooth plateau when an inner exponent a>3/2 and the stated outer comparison hold. Its selector needs rho=limsup log chi_N/log N STRICTLY greater than 3/2; that hypothesis is unproved for the full critical sequence.

The [operator tangent](../work/overlap-operator-tangent.md) additionally assumes local uniform off-diagonal two-point convergence. It proves operator-norm convergence of the complete squared covariance, with the diagonal cells retained. At a>15/8 it also proves Schatten-4 convergence. The Coulomb ball source ratio exceeds 1/2 after one fixed smoothing; all Coulomb applications retain their explicit branch assumptions and do not prove B_N proportional to N.

## Earlier routes retained

[Source-resolved kernels](../work/source-resolved-contrast.md) are entrywise positive, not pair-matrix PSD, and handle signed mixed smearings through positive envelopes. [Cubic response](../work/cubic-defect-response.md) bounds the odd source tensor by 36B^2A and both third origin coefficients by 11B^2A. No volume-uniform fourth-order remainder has been proved. [Direct contrast order](../work/defect-preserving-channel-order.md) gives an integrated Gaussian/binary discrepancy at most 7T^2/B after normalization; common scalar subsequential limits need not be nonzero or unique.

The [common-posterior identity](../work/common-posterior-bochner.md) retains one complete covariance matrix at each output in its gradient-weighted Bochner correction. The critical matrix/gradient bound remains open. [Forests](../work/tree-binary-even-gap.md), [tree partitions](../work/bag-tree-replica-quotient.md), [fixed-width strips](../work/strip-binary-even-gap.md) and the finite cubic-cell certificate have their proved full-even-gap windows. The wide-separator and [global-loop](../work/loop-corrected-binary-gap.md) losses remain on bulk cubes.

The [binary flow](../work/binary-spectral-flow.md), [complete channel bracket](../work/binary-channel-bracketing.md), [exact source inverse](../work/binary-ising-source-reduction.md), [square-free inequality](../work/squarefree-source-bound.md), [polynomial hierarchy](../work/polynomial-cumulant-hierarchy.md) and [pure fourth-cycle bound](../work/overlap-fourth-cycle-control.md) retain their stated scopes and documented obstructions. The [critical bubble lower bound](../work/critical-binary-channel-scales.md) applies to growing marginals of the infinite critical free state, not automatically to free measures on exactly the observation cubes. Further history is linked from [the research ledger](../work/research-ledger.md).

## Verification

The new standalone checker passed nine models, 3,067 exact parity-compressed current states, 1,541 fixed-endpoint path checks, 162 source-occupation checks, nine deletion identities and nine separately computed physical interlacement identities. It also checks 36 thinned-collision bounds, 27 weighted collisions, 27 large-collision/small-loss inequalities and the original-replica pin guard. See [script](../checks/check_source_cluster_collision.py), [report](source-cluster-collision-checks.json), [source record](../input/sources/source-cluster-collision.json), [self-review](../work/review-source-cluster-collision.md) and [ledger](../work/source-cluster-ledger.md).

Current multiplicities are summed without truncation. Every acceptance calculation uses integers and fractions; final reports were reproduced byte for byte. The restored selected-scale checker was also rerun; other older suites were not rerun in this batch. General statements rest on written derivations and identified primary inputs, not finite-size extrapolation. There is no independent-agent, proof-assistant or literature-wide novelty claim. Changes are confined to this continuation unit; the predecessor and repository-level files remain unchanged.
