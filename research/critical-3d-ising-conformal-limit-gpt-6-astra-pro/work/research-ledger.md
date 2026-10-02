# Research ledger

## Baseline and scope

The unit starts from remote main at `5318328d10ccb2f469af4134f4d691abe71783bb`. The predecessor subtree is `bc5e56f23a2038a2aa6cc7f804ce2fb5a5c00b04`. Its contents and all files outside this new unit are read-only. The exact critical-lattice target is unchanged.

The old entry and target were read, with selective orientation through its long status and ledger. The derivation relevant to the first result was `work/overlap-path-information.md`, particularly its arbitrary-target channel comparison and geodesic-source extension. Earlier review labels were not treated as independent verification.

## Batch 1 — isolated continuation

Commit `553cc8ed05424b5db7b0a798f691e609e6d3139d` establishes the new entry, target, provenance, orientation, and initial status. Local ordinary git transport failed to resolve github.com; authenticated Git-data calls created a single-parent commit and fast-forward main. No temporary branch or Actions computation was used.

## Batch 2 — one-junction branching result

Commit `26c355912312cec7ac7eeb1a1e49ba7afab226e2` proves J_D(s) <= 32 s^2 B_D R_D(0) on every finite ferromagnetic star with nonnegative weights and an optionally sampled hub. The free-root shortcut was rejected because it can make one leaf informative. The replacement is the hidden-sign lemma, proved by a weak-total-bias Walsh bound and a strong-bias dominant-coordinate decomposition.

The [theorem](star-overlap-information.md), [self-review](review-star-information.md), [checker](../checks/check_star_information.py), and [report](../output/star-information-checks.json) record the proof and exact tests. The statement includes symmetric channels and its specified attached-component and subdivision cases. It does not require inverse-bubble smallness.

## Batch 3 — weighted norm and arbitrary observation branches

Committed as `6ff5372bb744c5a1bed99105834d23ac40ab6ae9`.

The resumed baseline was remote main `26c355912312cec7ac7eeb1a1e49ba7afab226e2`. The complete star proof was reread, including its conditional-square formula and hidden-sign constants. Ordinary git transport again failed DNS resolution; the authenticated connector remained available.

The [weighted theorem](weighted-star-tree-attachments.md) retains constant 32 with heterogeneous probabilities and the weighted overlap covariance operator norm. The rank-one covariance decomposition controls all hub/leaf factors before a row-sum bound is taken. The general core-transfer principle uses scalar BMS root messages, total-covariance compression, and exact source-profile factorization to allow arbitrary source-free attached observation trees with no depth penalty.

The [exact checker](../checks/check_weighted_tree_information.py) passed 16 full table identities, 160 weighted information inequalities, 490 root-channel bounds, and 16 rational PSD compression checks. It also verifies a nonzero-information guard against projecting sources out of an observed branch. See the [report](../output/weighted-tree-information-checks.json) and [self-review](review-weighted-tree-information.md). Computation occurred in the execution environment, not CI.

## Batch 4 — exact source-bearing branch closure

Committed as `d5b03bbf6000993511292e5578c50ac64d4a3b83`.

The [source-message theorem](tree-source-message-recursion.md) keeps the likelihood and five responses rather than projecting away source-bearing branches. Expanding the exact two-replica bridge factor proves a closed gluing law. A separate overlap-sector formulation removes all intermediate denominators, has nonnegative polynomial coefficients, and preserves a second-moment cone. This makes the representation fixed-dimensional even for arbitrary tree source support.

The [checker](../checks/check_tree_source_messages.py) passed 5,952 normalized-response and 5,952 positive-sector comparisons against original spin-pair target-mass tables, 64 root checks, and 243 checks for cyclic blocks connected by a bridge. It does not test or claim the unproved general-tree information inequality. See the [report](../output/tree-source-message-checks.json) and [self-review](review-tree-source-messages.md).

The one-edge scalar-induction guard is exact: both component squares are constant, but the joined even information is 3/5 at tanh coupling 1/2 with both overlaps observed. Additional source/root responses cannot be omitted. The positive sector cone is retained as a possible ingredient for a uniform averaged estimate; its sufficiency has not been proved.

## Batch 4 handoff

No result here establishes a scale exponent, constant pure-power normalization, unique full critical field, non-Gaussianity, or special conformal invariance. The weighted bound covers arbitrary observation branching when sources stay on a star core; it does not cover arbitrary source support on a tree or cubic-lattice cycles.

For a source-bearing branch, its observations are not conditionally independent of the target given the attachment overlap. The five-response and positive-sector recursions now retain these source responses exactly. A uniform observation-averaged estimate compatible with the recursion remains missing; the scalar root-channel transfer cannot simply be repeated. The exact finite-model proofs have self-review and separate implementations, not independent-agent or proof-assistant certification. No literature-wide novelty claim is made.

## Batch 5 — all-tree comparison with explicit cycle conditioning

Committed as `e4628ce333dfdcd590665128d74db457789d2bed`.

The resumed remote head was `d5b03bbf6000993511292e5578c50ac64d4a3b83`. The current weighted proof and source-response framework were rechecked as inputs; no predecessor continuum result was used. An ordinary `git ls-remote` attempt again failed DNS resolution. Computation used the local environment and `uv run`; authenticated Git-data operations were used only for publishing single-parent fast-forward commits.

The [comparison theorem](cycle-syndrome-information-comparison.md) replaces independent second-replica noise signs by observed zero/one flags with opening probabilities t_e^2. Its basic lemma is exact convexity of explained variance in an involutive noise sign's squared mean. On a tree this gives J <= K for arbitrary source and observation support. On a general connected graph the proof keeps fundamental cycle syndromes, identifies their positive sector probability 2^(-r) Z_HT, and gives J <= (2^r/Z_HT) K. The erased endpoint data are first-spin relative products within open components. They are not absolute component spins.

The [checker](../checks/check_cycle_syndrome_information.py) passed 200 interpolation identities/chord bounds, 126 fixed-mask graph comparisons, 206 syndrome-probability atom identities, 190 endpoint/parity identities, and ten heterogeneous-mask comparisons. The test set includes a non-Ising first prior and signed non-even target. The [self-review](review-cycle-syndrome-information.md) retains the conditioning and flag requirements. The published script blob was checked against the locally executed bytes by its Git object hash.

## Batch 6 — sharpness and finite-cycle obstruction

The [sharpness note](noise-percolation-sharpness.md) proves depth-uniform optimality of opening t^2, and an exact factor 1+G(u,v)^2 for every two-pin tree comparison. It constructs a nearest-neighbor square that refutes the coefficient-one cycle extension for all 0<t<=1/3. Disjoint plaquettes show that the present cycle-conditioning coefficient has an exponential-volume lower bound on homogeneous cubic boxes.

A separate four-vertex path shows unbounded joint-to-separate information gain for independent component parity groups. Its rare squared-bond probability is essential; neither this example nor the square refutes the original weighted estimate or the critical-lattice proposition. The [obstruction checker](../checks/check_noise_percolation_obstructions.py) verifies direct rational examples, two-pin identities, the square polynomial, path thresholds, and plaquette geometry. See its [report](../output/noise-percolation-obstruction-checks.json).

The new proofs were self-reviewed and separately implemented; no independent-agent or formal certification is claimed. Small floating-point tree explorations were used only to look for candidate obstructions and are not part of the proof evidence. The durable counterexamples and identities have exact rational verification.

## Current handoff

The full target remains unchanged and unresolved. The new all-tree comparison avoids a depth-growing algebraic recursion bound, but K still needs a uniform estimate in the original Lambda and source profiles. A deterministic charge to separate parity groups is false; their cooperation must be controlled jointly with bond probabilities. On cubic boxes the cost of selecting the positive cycle syndrome is extensive, while omitting it is already false on a square. A localized, source-sensitive cycle estimate is required for this route. The five-response recursion remains an alternative representation rather than a discarded result.

All writes in this continuation are confined to the new unit. The predecessor and root-level instructions/status remain read-only. Commits use main with no force push, temporary branch, or Actions computation.
