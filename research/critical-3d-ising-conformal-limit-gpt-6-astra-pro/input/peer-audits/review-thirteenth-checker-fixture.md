# Read-only review of the two rebuilt CJN dependency controls

Ising 3.3.1. Reviewer: survey_geometry. Date: 2026-10-08.

**PASS for the actual code diff.** The change reconstructs two now-obsolete synthetic bad premises and strengthens their rejection-reason assertions. It does not weaken the registry validator, change the GOOD status set, or remove a negative control. This is a bounded static code/provenance review, not a rerun of the repository gate and not a new proof of the registry's mathematical declarations.

The exact path is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_research_consistency.py. The read was against checkout HEAD **8da58aa6c594e7e3999ab5d0dd57234a5d518b85**, with the uncommitted current bytes bound below. Parent refreshes do not change this exact-content review.

| Object | Bytes / LF lines | SHA256 | Git blob |
|---|---:|---|---|
| Before, HEAD file | 18766 / 358 | 849bdf32471f4b6a4340f6903a6aaa30e2b84f1750c00ff850e31a3276b71837 | 3ce2d789e98bb666ecd585d759dee163b6136b0b |
| After, current file | 19713 / 375 | 9f4c7c1915cd74e4be67cb8da7d3c9cfc2ef7138753d35ffbcd83197860aaa4f | 559969b978d9ca82c9228573059c0676c581008d |

## Actual reading and unchanged logic

I read the complete textual diff, the module preamble/constants, complete validate function, complete old/new rejection_tests function and the following source-hash routine context. Independently parsing both complete modules and deleting only the top-level rejection_tests node gives exactly equal ASTs. This confirms that validate, its transitive-ancestor computation, GOOD, source states, rendering, source checks and all other executable module logic are unchanged. The manual textual diff is also confined to rejection_tests.

The thirteen top-level reject-call labels are unchanged and in the same order. The final eleven calls are identical ASTs, including their mutations. I did not execute validate, rejection_tests, the gate, assembly, a numerical model or any repository-writing command.

## Why the two synthetic cases now test the intended barrier

In the actual current plan, RAW_MONOTONICITY and SIGNED_WINDOWS are dependency_repaired through the separately audited finite fourth-order clock source. CJN7 itself remains proof_gap; the general even-order theorem has not been repaired. Merely changing either real claim's status to retained no longer constructs a mathematically forbidden dependency. The former fixtures therefore needed to restore the missing premise explicitly.

The new helper receives the deep-copied plan made inside reject. It marks all main claims conditional, assigns RAW_MONOTONICITY.requires=['CJN7'], replaces SIGNED_WINDOWS.requires=['RAW_MONOTONICITY'] only for the transitive case, and promotes only the requested target to retained. The original plan is unchanged. Existing source states and proof locators are not altered.

This isolation is appropriate: it prevents an unrelated already-certified descendant from triggering an earlier unsafe-promotion failure, while preserving the target dependency and the validator's actual closure logic. Supplemental declarations are neither promoted nor needed to obtain the target failure; the unsafe main-claim check precedes their later validation.

For the direct case, the sole GOOD main claim is RAW_MONOTONICITY. Its rebuilt ancestor set is {CJN7}, and CJN7 is flagged. The expected error is exactly:

    unsafe promotion: RAW_MONOTONICITY depends on ['CJN7']

For the transitive case, the sole GOOD main claim is SIGNED_WINDOWS. RAW_MONOTONICITY is conditional and depends on CJN7. Its ancestor closure is therefore {RAW_MONOTONICITY, CJN7}; both ancestors are uncertified. The sorted expected error is exactly:

    unsafe promotion: SIGNED_WINDOWS depends on ['CJN7', 'RAW_MONOTONICITY']

Requiring both names matters. An implementation that detected only the immediate conditional RAW dependency while silently losing CJN7 from the transitive closure would produce the wrong message and fail this negative control. A bystander failure, unknown-dependency error or other unrelated rejection would also fail the exact comparison.

## Rejection handling and scope

The optional expected_message argument leaves the prior behavior of the eleven other cases unchanged. For the two rebuilt cases, any caught ValueError or KeyError with a different string raises AssertionError; successful validation still raises the existing negative-control-accepted assertion. The test label is appended only after the required rejection has been verified. Thus the new path narrows acceptable outcomes for these fixtures.

The all-claims-conditional mutation is confined to the synthetic copies; it is not a production acceptance rule. The validator still requires every GOOD claim's transitive ancestors to avoid all flagged sources and non-GOOD claims. The current fourth-order mathematical repair remains separate from this test design. These fixtures continue to guard against an illicit future use of general CJN7, including through RAW_MONOTONICITY; they do not certify a general-order theorem, arbitrary pinning, or unconditional asymptotic assumptions.

No issue requiring a code change was found. The adjacent JSON binds the complete before/after bytes, diff identity, static AST comparisons, exact expected messages and retained thirteen labels. Only these two scratch review files were written.
