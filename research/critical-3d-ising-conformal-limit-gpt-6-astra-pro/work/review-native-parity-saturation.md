# Self-review: native parity saturation

Date: 2026-10-06. Scope: the [finite saturation note](native-parity-saturation.md). This is a proof self-review and exact regression record, not an independent-agent or proof-assistant certification.

## Dependencies inspected

At `f5b22bdba1d5a2ce91498bf57f5db5750379d160`, the three units' entry/problem/status records were read before continuation. The second unit's `msg/native-pairing.md` and `msg/native-capacity.md` were inspected for their raw source weights, repeated marks, recoverable path switch and component factorization. The pro unit's `work/source-cluster-collision.md` was checked for the existing augmented deletion identity. The new claim does not reassign priority to those inputs.

The ordinary finite GKS and fourth-defect current identity are separate from the disputed CJN coupling monotonicity. Neither CJN7 nor its refuted auxiliary (43) is used. Other historical status labels have not been treated as proof.

## Claim checks

* The saturation in (3) uses all components, including isolated selected vertices. The same independent even graph is shared by the complete union of native seeds. Random seeds may be correlated with one another in (7), but must remain independent of that graph. The exact binomial curve (9) additionally needs iid seeds.
* The finite differences in (6) follow from the product of miss indicators. They permit overlapping increment sets. Their sign is an averaged coverage property; raw deletion submodularity is explicitly refuted by (14).
* In (9), the query component is independent of all seeds and of the background. Its conditional hit probability r(C), not its mean theta, is kept inside the power. Concavity gives the upper Jensen bound, not a lower bound with the same expression.
* Formula (12) is obtained from a pointwise elementary inequality and Cauchy–Schwarz. The zero-theta case is handled without division. It does not replace an unproved critical second moment for r.
* The coupling to C_aug in (13) uses the odd marginals of one sourced and one sourceless current. Saturated odd components are subsets of the full union component. Only expected deletion loss is compared; no inverse stochastic order or augmented-to-native collision theorem follows.
* Source repeats, zero edges, all-deleted sources and disconnected graphs are included in the factorization and in finite checks. Deletion always removes vertices and incident edges and uses the original remaining couplings.

## Exact arithmetic

Run from the pro unit:

```sh
uv run --offline python checks/check_native_parity_saturation.py --write-results output/checks/native-parity-saturation.json
```

The checker derives original and all deleted variances from spin weights and derives the other side from complete finite parity sums. It does not encode the vacancy identity to generate its spin side. Iid unions are enumerated by mask convolution and compared with the conditional-hit transform. Its two negative controls reject raw submodularity and background-adaptive substitution. Seven models give 102 deterministic-set checks, 477 alternation checks and 28 union levels. These are finite regressions; the general statements rely on the written proofs.

## Verification boundary

Only the new mathematical checker was executed locally. The GitHub connector supplied pinned read-only sources; an authenticated full local checkout was not obtained. The repository's full-checkout `check_research_consistency.py` was not executed, and no synthetic placeholder checkout or weakened checker was used. New claims have not been promoted in the audited dependency registry. Any navigation update is not evidence of full-checkout validation.

No estimate uniform in the growing critical source is established here. The original fixed-power normalization, full-limit uniqueness, positive limiting fourth defect and special conformal covariance remain open in the inspected record.
