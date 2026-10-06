# Quadratic information evidence note

The covariance-inflation and even-spectral-gap checkers were rerun locally; their reports matched the archived reports byte for byte.

## Mathematical result

The [quadratic-information proof](quadratic-overlap-information.md) proves a dimension-free covariance bound for signed quadratic overlap observables on every finite ferromagnetic graph. A weighted Schur test controls all five four-point diagrams by the original bubble operator B, without replacing it by the much larger spin susceptibility. This gives the uniform restricted quadratic output gap and an all-coordinate optimal quadratic source-prediction bound.

The actual source posterior is then decomposed orthogonally into its quadratic polynomial projection and its nonquadratic remainder. A vanishing normalized fourth defect with source ratio bounded below forces a definite remainder at sB=1/4. The first fixed-volume coefficient of that remainder is also identified as a squared source/overlap cumulant tensor, with exact Hermite checks. Its uniform control at growing volume is not proved.

The previous current-occupation and visitation identities were inspected as possible alternative routes. They were not used as dependencies of the new matrix theorem. The determinant covariance estimate is complementary and is not relabeled as a large enough microscopic field domain. No general-tree or full-even-gap theorem is inferred from the new quadratic result.

## Verification and limitation

The [new self-contained checker](../checks/check_quadratic_overlap_information.py), [report](../output/quadratic-overlap-information-checks.json), and [self-review](review-quadratic-overlap-information.md) distinguish complete finite-matrix arguments from regression checks. All calculations ran directly in the execution environment. There was no independent agent, proof assistant, external compute service or Actions run.

The remaining non-Gaussianity estimate must control the nonquadratic posterior remainder, or a larger variational class in the even spectral-gap criterion. A fixed-volume Taylor remainder cannot be substituted at s=alpha/B_N without a uniform estimate. The full original construction additionally requires pure-power normalization, unique full field convergence and special conformal covariance. No completion is claimed.
