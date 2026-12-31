# Nonbridge likelihood note: version 1 to frozen version 2

2026-10-08 UTC. Ising 3.3.4, contributor audit_native. This is a scratch-only version ledger. No batch21 artifact or repository file was changed. Version 2 is frozen for root's independent review; no completed version-2 review or numerical validation is claimed here.

## Exact artifact identities

| Artifact | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| Original scratch `next-batch-native-nonbridge-likelihood.md` | 21,366 | `b68eac707053dcd35f6d3400701679949d12f98c` | `92f58e93bd61ecb0ef92f77caa922cafa8ec33ef1994038873834ad132dde2ea` |
| Preserved `next-batch-native-nonbridge-likelihood-v1.md` | 21,366 | `b68eac707053dcd35f6d3400701679949d12f98c` | `92f58e93bd61ecb0ef92f77caa922cafa8ec33ef1994038873834ad132dde2ea` |
| Frozen `next-batch-native-nonbridge-likelihood-v2.md` | 26,982 | `9c0e770c037ee8761b78518038f82f69f725e84b` | `2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8` |

All three files are in `/workspace/scratch/8e5a123ef71e/`. Original and v1 have 342 LF and zero CR bytes; v2 has 369 LF and zero CR bytes. Git blob identifiers here are computed locally from exact bytes; no git object creation or commit is asserted. The original path and v1 are byte-identical.

## Complete substantive change list

1. **Title and status.** Replaced the exploratory version-1 heading with an explicit author-frozen version-2 status prepared for independent review. The header links the unchanged v1 copy, preserves the unresolved positive-deficit conclusion, and states that batch21 remains frozen.
2. **Initial graph and notation, §1.** Explicitly restricts the finite setup to connected free cubic boxes at positive finite coupling, with the actual infinite cubic lattice at critical coupling for the fixed-source passage. Initial connectedness gives strictly positive initial two-point factors. The note makes no general absolute-continuity assertion for initially disconnected graphs; residual graphs are allowed to disconnect. Added definitions of the correlations, source variance, deficit and actual pair prior; preserved repeated labels by symmetric difference while retaining physical marks. States the elementary range \(0\le\delta\le1\), deals with zero source coefficients on zero-mass prior support, and identifies the fixed-width Gaussian summability. These clarify the domain already needed by N1; they do not change the source kernel or query rule.
3. **Standard chain rule, §5.** N9 is now explicitly attributed to the standard relative-entropy chain rule and increasing-sigma-field passage. The peer stopping-query manuscript is identified as using an existing entropy mechanism for a different perturbation. N9's formula, filtration, finite stopping argument and extended-valued interpretation are unchanged.
4. **Positive-event and zero-denominator conditions, §6.** N11–N12 are asserted only when \(k_E=K(E)>0\). The exact terminal absolute continuity implies \(l_E=L(E)>0\), and the ordinary cut account then implies \(\delta>0\). The text repeats all three positivity conditions immediately before each ratio inequality. When \(k_E=0\), neither ratio is evaluated and the relevant integrals are zero; no \(0/0\) convention is imposed.
5. **Fixed-source strict positivity, §6.** Added the elementary Lebowitz diagonal contribution \(\delta\ge\sum_xw_x^4/V^2>0\), valid for every fixed nonzero nonnegative source and for a fixed full Gaussian by absolute convergence. This is not a scale-uniform lower bound. The abstract zero-deficit boundary is explicitly conditional on retention of the measure identities and absolute continuity, and no positive-event ratio is asserted there. No limiting preservation of terminal absolute continuity is claimed.
6. **Ordinary-loss equality, N18.** Displays the already used telescoping identity \(E_\mu\sum_{k<\tau}\Delta_k/V=l\) between the existing intermediate upper bound and \(l\le\delta\). This records the exact paid account before the final deficit estimate; it neither changes the local Bernoulli inequality nor replaces a \(Q\)-expectation with a \(P\)-expectation.
7. **Full provenance scope and novelty boundary, §9.** Adds the exact paths, fixed commit, blobs and full-manuscript read scope for the two defect sources listed below. Their reviews, code, output and primary-source ancestry were not freshly read or run. Their cooling-law budget is not adopted for the present source-shift law. Novelty is limited to the original NS pre-separation RN comparison, nonbridge localization and original-law partial payment. The elementary retained-event consequences are credited to the density identity combined with the previously proved localization, and the separate ME/SL attribution memo is named. The standard entropy chain rule, Bernoulli divergence identity and earlier one-bond reweighting are not presented as new results.
8. **H-family conclusion, after N10.** Root's additional pre-delivery scope clarification is incorporated: an entropy-production upper bound proved only on the stated H family yields a deficit floor only on that family. A conclusion on all real Gaussian scales still needs a proved selection or transfer interface with its actual hypotheses. No new intersection of H with an arbitrary Gaussianizing sequence is asserted or assumed. The N10 formula is unchanged.

N1–N17 and N19 retain the same mathematical formulas as version 1. N18 has only the explicit intermediate equality described in item 6. The proof still leaves the charged-source and weak-anchor entropy costs unpaid. No positive-deficit floor, scale-uniform terminal likelihood moment, changed source completion, or new current algorithm is asserted.

## Exact peer-source cache for independent review

Both files were fetched at fixed commit `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef` from `TheorySwampland/ising-model`, read completely during the exploratory continuation, and now saved as exact-byte scratch copies. Their recomputed git blobs match the fetched identities.

| Repository path | Exact scratch cache | Bytes | Git blob | SHA256 |
|---|---|---:|---|---|
| `research/critical-3d-ising-conformal-limit-defect/msg/stopping-query-entropy.md` | `nonbridge-v2-source-cache/stopping-query-entropy.md` | 22,676 | `64c565ba9e538d9cc579c3ec8f3a7f9f0dd02ed4` | `41a4ccab8af511fc40bdc9c654bc1fbcc5d099db1c540c2e391a4c1519b6d665` |
| `research/critical-3d-ising-conformal-limit-defect/msg/local-vacuum-entropy.md` | `nonbridge-v2-source-cache/local-vacuum-entropy.md` | 11,975 | `4b942ea9704db6319cfc3268d758ce9a3c2c3b76` | `b60bf3ff063d5a9adc678abb90fd367527c8186d85ca524ea8141f77a945eb13` |

Scratch cache paths are relative to `/workspace/scratch/8e5a123ef71e/`. The first source has 412 LF and zero CR bytes; the second has 242 LF and zero CR bytes. This source preservation is not a fresh independent mathematical review of those manuscripts.

## Verification performed

The contributor reviewed the complete unified v1→v2 diff, checked the original and v1 exact-byte identity, recomputed all listed SHA256 and git blob values, and checked LF/CR counts. No mathematical checker was introduced or run for this revision. Root's requested formal version-2 independent review remains the next step.
