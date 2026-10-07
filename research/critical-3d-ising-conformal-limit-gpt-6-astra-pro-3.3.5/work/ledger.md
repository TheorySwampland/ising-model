# Research ledger

## Goal

The complete proposition in [input/problem.md](../input/problem.md) remains the target. No weakening to a subsequential, Gaussian, similarity-only, or already-assumed CFT limit is accepted as completion. Other units remain read only and equal in status.

## Initialization

- Date: 2026-10-07.
- Starting repository ref: `ba4389f4a6f4f85a30cb3032da7c597db3e0a01c`.
- Starting unit: placeholder only.
- Initialization commit: `02bee1e083a3ded4c5a9e1aa195ae92d8c30e9fe`, on top of concurrent main `456fdeb8c46f4855dfd3f326c3b2bed2526785f3`.
- The entry and authoritative problem snapshot were created independently. The original upstream problem Git blob is reproduced byte-for-byte; provenance is in `input/README.md`.
- Direct command-line clone had no GitHub credential. The existing authorized GitHub connection supplies read access and Git object/ref updates. Each publication uses the freshly read parent/tree and a non-forced expected-head update; concurrent units are retained.

## Batch 01

Published commit: `e9ade21f1e1f951b75a4b66dd5d2e4cd69608ccd`, based on concurrent main `4a73a5201f04651cf8bdc34794c6c2f369728dc8`. All twenty-four changed blobs were verified against local content; no file outside this unit changed in the commit.

Scope: finite anisotropic response, cubic tensor completeness, raw stress fluctuation, exact auxiliary-field equivalence, physical second-order response, and a legal auxiliary Ward identity.

Result: [output/batch-01.md](../output/batch-01.md). Proofs, failed shortcuts, source applicability, and independent reviews are indexed there. Four exact checks passed. Important refinements made during review were the distinction between auxiliary representative dependence and physical response independence, all higher contact terms for an auxiliary null score, the precise \(\mathcal S'\) law topology, and the moment/exponent condition for the geometric generator error.

This batch does not prove a stress insertion limit or a critical exponent. Its strongest positive step is an exact continuous-variable formulation whose magnetization full-law and full-moment target is equivalent to the original model in the required exponent range. Its strongest exclusion is non-tightness of raw local bond and specific auxiliary quadratic stress smears, rather than merely divergent variance.

## Batch 02

Published commit: `66048fce5e40b02eb7fc7667822444dd1790d708`, based on concurrent main `a25b1e3114364f5108e687f4b1ffdf67f267ae2b`. All thirteen changed blobs were checked against local content; no file outside this unit changed in the commit.

Result: [output/batch-02.md](../output/batch-02.md).

The finite-range pair obstruction is proved, including arbitrary-amplitude exterior additions and derivative improvements whose local radius shrinks in physical units. A nonzero constant source region preserves interior pair noise. The proof was independently reviewed and the fifth exact checker passed.

The conditional stress-to-non-Gaussian certificate is proved by a positive Hilbert norm, one uniformly bounded functional, and an explicit Wick kernel. The degree-two angular projection has Gaussian order `s^(4 Delta + 4)`, while a finite stress response of order `s^3` forces squared norm of order `s^6`. Their strict exponent gap for `Delta > 1/2` gives a positive connected projection and then one real Schwartz test with a nonzero fourth cumulant. Independent review improved the constant using Rodrigues' formula and removed the need for a full OPE or spectral classification. A radial stress state is a sufficient realization, not an established Ising input.

Failures retained: neither arbitrary tensor normalization nor singular infinite-norm stress provides the required bounded functional; arbitrary angular polarization can have zero stress overlap; the endpoint `Delta = 1/2` is not excluded. Ordinary Euclidean stress variance is distinct from a separated reflection Hilbert norm.

## Batch 03

Result: [output/batch-03.md](../output/batch-03.md). The proof files and all three independent reviews are indexed there.

The plane OS proof removes radial dilation and spectral assumptions. An exact two-spatial-direction pair difference then removes angular quadrature and directly accesses the cubic diagonal-traceless channel. Its Wick reference is an elementary positive second difference of the Riesz kernel, with order `s^(4 Delta + 4)` and an explicit coefficient.

The finite-lattice reflection Gram certificate is proved directly in the specified free state. It needs an actual positive-half spin candidate, but no separate continuum stress limit or bounded ordinary stress variance. At each fixed smooth packet, the original second and fourth smeared moment quantifiers suffice to pass the certificate. A further reduction takes a point limit only in the explicit Wick reference, so one finite smooth packet already witnesses nonzero fourth cumulant; actual four-point off-diagonal smoothness is not required for this particular implication.

The separated-source note identifies the two mixed estimates as physical affine coupling derivatives. Its auxiliary second-contact bound holds uniformly in the spin configuration and, more strongly, in every fixed finite auxiliary `L^p` norm. A fixed physical gap makes this representation error smaller than every mesh power for polynomial source amplitudes. It does not control the remaining critical physical covariance.

Independent review corrected or clarified the sign condition on a lower bound before squaring, the dependence of Wick/connected pieces on a specified quadratic representation when sites repeat, fixed rather than source-dependent centering, uniform approximation constants, and the distinction between a finite smooth witness and an unconstructed point-pair state. The trace estimate was strengthened from a product of support volumes to their smaller volume. A direct `L^p` contact estimate was added and independently checked.

The sixth exact checker passes on all 512 configurations of a free three-by-three planar graph. A preliminary scan restricted to integer pair coefficients in `[-2,2]^3` found no positive connected projection; this was not interpreted as nonexistence. The structured choice `(1,-3,1)` gives a positive projection and a distinct probe `(1,-2,1)` yields a strict positive Gram lower bound. Two repeated-point zero functions verify nontrivial Wick/contact cancellation. The finite test is explicitly not a critical estimate.

## Continuation checkpoint

[open-estimates.md](open-estimates.md) fixes the next two quantitative targets, N and F, with their source, normalization and limit order. The highest-value next step is an actual bound on one of these physical responses, or a genuine vanishing estimate for a nonlinear auxiliary Ward residual. Merely deriving another formal source identity will not supply that estimate.

The complete original target remains open. These reductions do not replace the construction of a fixed-power full scalar limit, all moments, a complete source-calibrated tensor insertion, trace/virial control, collision estimates or special-conformal tail control. Any obstruction to raw probability tightness must not be misread as excluding renormalized Schwinger insertions.
