# Research ledger

## Baseline and scope

The unit starts from remote main at `5318328d10ccb2f469af4134f4d691abe71783bb`. The predecessor subtree is `bc5e56f23a2038a2aa6cc7f804ce2fb5a5c00b04`. Its contents and all files outside this new unit are read-only for this task. The exact critical-lattice target is unchanged.

The old unit's entry and target were read, with selective orientation through its long status and ledger. The full derivation relevant to this batch is its `work/overlap-path-information.md`, particularly the arbitrary-target channel comparison and geodesic-source extension. Earlier review labels were not treated as independent verification.

## Batch 1 — isolated continuation

Commit `553cc8ed05424b5db7b0a798f691e609e6d3139d` establishes the new entry, target, provenance, orientation, and initial status. The target remains the full conjunction, not just an information-theoretic subproblem. Local ordinary git transport failed to resolve github.com; authenticated GitHub Git-data calls were used to create a single-parent commit and fast-forward main. No temporary branch or Actions computation was used.

## Batch 2 — one-junction branching result

The old path result does not address a star with three or more source and observation arms. The initial free-root shortcut was rejected: although the central overlap sign is independent of M^2, it can make a single leaf informative. The replacement is the hidden-sign lemma (5), proved by a weak-total-bias Walsh bound and a strong-bias dominant-coordinate decomposition.

This yields a complete proof of J_D(s) <= 32 s^2 B_D R_D(0) on every finite ferromagnetic star with nonnegative probe weights, including a genuinely sampled root. The proof has no inverse-bubble smallness condition. Symmetric observation channels, specified attached components, and source-free/observation-free edge subdivisions are included. The [theorem note](star-overlap-information.md) contains the full derivation and the [self-review](review-star-information.md) records its limits.

The [exact checker](../checks/check_star_information.py) and [stored report](../output/star-information-checks.json) provide rational two-replica checks independent of the formula's implementation. Computation was performed directly in the execution environment. It was not delegated to CI, an external service, or an independent agent.

## Not concluded

No result here establishes a scale exponent, fixed pure-power normalization, uniqueness of the full critical field, non-Gaussianity, or special conformal invariance for the cubic-lattice Ising model. No general-tree information theorem is claimed.

The new obstruction to automatic induction is explicit: a general tree's source-to-source paths create edge-overlap monomials of degree greater than two, and multiple junctions couple the source-response terms. A useful next lemma would combine path-gap orthogonality with the hidden-sign bound while preserving the *original* observation bubble and profile norm without depth-dependent losses. After that, cycles would remain a separate obstacle.

## Evidence available for handoff

The proof and its finite checks are complete for the stated star class. The numerical constants are deliberately unoptimized. This batch has self-review and exact regression checks, not independent-agent review or proof-assistant certification. New work should begin by checking the proof directly and addressing the higher-degree/multiple-junction issue rather than declaring the continuum target solved.
