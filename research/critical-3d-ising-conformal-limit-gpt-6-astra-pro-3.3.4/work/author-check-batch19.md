# Author check of ER1--ER15

This is Lacia's author check, not a separate nonauthor review. The analytic proof, code, symbolic check and regression design all belong to this continuation's same investigator.

## Coupling calculation

The reweight is by one original spin product only; no other interaction, source coefficient or domain changes. Each expectation transforms by ER4 with its actual denominator. The cyclic decomposition has three terms even when marks repeat. Both factors in S are GKS covariances of spin monomials. The normalization 1-g² is positive at finite coupling. Direct substitution proves ER3, and ER6 proves the constant slope in ER7, rather than assuming derivatives commute with a bulk limit.

A separate symbolic calculation, before substituting physical moment values, simplifies the proposed ER3 residual identically to zero. Direct rational spin enumeration checks the same transform and the normalized affine identity. The program also counts decreasing unnormalized defects; no stronger unnormalized monotonicity is claimed. The two-spin repeated-mark example gives 3/4>20/27 while its normalized defect increases.

## Compression calculation

The standalone branch law includes its attachment spins and no retained-core pair edges. Global spin flip restricts its three-terminal marginal to three pair characters and a constant. Positivity is strict at finite coupling. The ratio giving exp(4K12) differs in numerator and denominator by 4(a-bc), which is GKS. Multiple interiors factor only after their terminal spins are fixed; no unconditional independence is used. All physical occurrences remain in the retained core. The graph example has 27 edges, ten vertices, one component and rank 18; its hidden degree is seven.

The effective-action error uses an actual normalized Radon--Nikodym derivative, not a deleted-domain partition function. The TV chord estimate is maximized at the geometric mean of its extreme weights. There are 18 moment factors in the eight product terms of D, giving the safe 36 TV bound. The square-factor weakening in ER15 uses the TRUE GKS inequality and nonnegative true two-current probability; correlations of the surrogate are not substituted into that denominator.

## Limits and original goal

At each fixed real R, the Gaussian source has finite lattice-l1 norm. All its required products are bounded at that fixed R, so local-edge reweighting and source-tail passage are justified before scale is increased. Finite local energy gives |g|<1 also in the infinite free state at every finite local coupling. No limit in R, pure power, exponent, full-field uniqueness or nonzero normalized fourth amplitude is inferred.

The prior four-terminal negative interaction is a failure of pair-only compression, not a failure of Harnack on its original star. The repeated-star example only makes a particular discarded-action oscillation large; it does not claim the actual TV bound is attained. The rank-five consequence is qualified by an existing nonbridge moved-pair edge. No general rank-five corner sign is claimed.

## Execution

The prior C++ source was compiled with g++ -O3 -std=c++17 and its assertions active. The full six-vertex CSV was regenerated; the prior Python verifier and physical-spin regression were rerun. New source_response_batch19.py was then run with Python 3.13.5, SymPy 1.14.0 and uv 0.10.0. Its actual output is the companion JSON. There is no current-count truncation, floating tolerance, fitted exponent, Monte Carlo inference or new nonauthor approval in this record.
