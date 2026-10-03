# Quadratic information batch and publication reconciliation

Research date: 2026-10-03. The fixed critical-lattice objective and the read-only boundary are unchanged.

## Refreshed remote and recovered publication capability

Fresh connector discovery exposed the write actions again. The initially read remote main was `47ee0a39ab4f3e92eaed159adf4fb02bc072cde3`, already containing the first four formerly local continuation batches. Those files were not republished. During this continuation, the remote independently advanced through `40de478225a7cc9b39e79db76e17040275319105` to `f34fe5bf43312ab05acde4560fd13e027b017025`, adding the determinant domain and finite operator-amplification work. Those changes were read and preserved.

The two remaining batches from the supplied six-commit archive were replayed as additive files on that newer remote. Their checkers were rerun locally and their reports compared byte for byte with the archived reports before publication:

* Local `24cedc69a3c039f25e77f16364ec639ef24a8b2b` is restored as `feabcc070a856a74ae186bad219878e39438701e` (covariance inflation).
* Local `357efefc66a2f23e2c90457ecab8858291a1da3b` is restored as `369fb4bb4835237c5eac1e2b4a37bdde9f87865c` (even spectral-gap window).

Both remote ref updates succeeded without force. The earlier `CONTINUATION-2026-10-03-B.md` and its provenance JSON retain their original local-only wording as historical records; this publication mapping supersedes that wording for current status. Ordinary git transport still failed DNS in the current runtime, so authenticated Git-data writes were used. There was no cache-deletion action and no claim that a server cache was physically cleared.

## New research result

The [quadratic-information proof](quadratic-overlap-information.md) proves a dimension-free covariance bound for signed quadratic overlap observables on every finite ferromagnetic graph. A weighted Schur test controls all five four-point diagrams by the original bubble operator B, without replacing it by the much larger spin susceptibility. This gives the uniform restricted quadratic output gap and an all-coordinate optimal quadratic source-prediction bound.

The actual source posterior is then decomposed orthogonally into its quadratic polynomial projection and its nonquadratic remainder. A vanishing normalized fourth defect with source ratio bounded below forces a definite remainder at sB=1/4. The first fixed-volume coefficient of that remainder is also identified as a squared source/overlap cumulant tensor, with exact Hermite checks. Its uniform control at growing volume is not proved.

The previous current-occupation and visitation identities were inspected as possible alternative routes. They were not used as dependencies of the new matrix theorem. The determinant covariance estimate retained from the concurrent work is complementary and is not relabeled as a large enough microscopic field domain. No general-tree or full-even-gap theorem is inferred from the new quadratic result.

## Verification and next mathematical obligation

The [new self-contained checker](../checks/check_quadratic_overlap_information.py), [report](../output/quadratic-overlap-information-checks.json), and [self-review](review-quadratic-overlap-information.md) distinguish complete finite-matrix arguments from regression checks. All calculations ran directly in the execution environment. There was no independent agent, proof assistant, external compute service or Actions run.

The remaining non-Gaussianity estimate must control the nonquadratic posterior remainder, or a larger variational class in the even spectral-gap criterion. A fixed-volume Taylor remainder cannot be substituted at s=alpha/B_N without a uniform estimate. The full original construction additionally requires pure-power normalization, unique full field convergence and special conformal covariance. No completion is claimed.
