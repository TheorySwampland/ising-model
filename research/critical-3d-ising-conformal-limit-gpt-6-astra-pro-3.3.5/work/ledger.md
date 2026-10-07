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

Result: [output/batch-02.md](../output/batch-02.md).

The finite-range pair obstruction is proved, including arbitrary-amplitude exterior additions and derivative improvements whose local radius shrinks in physical units. A nonzero constant source region preserves interior pair noise. The proof was independently reviewed and the fifth exact checker passed.

The conditional stress-to-non-Gaussian certificate is proved by a positive Hilbert norm, one uniformly bounded functional, and an explicit Wick kernel. The degree-two angular projection has Gaussian order `s^(4 Delta + 4)`, while a finite stress response of order `s^3` forces squared norm of order `s^6`. Their strict exponent gap for `Delta > 1/2` gives a positive connected projection and then one real Schwartz test with a nonzero fourth cumulant. Independent review improved the constant using Rodrigues' formula and removed the need for a full OPE or spectral classification. A radial stress state is a sufficient realization, not an established Ising input.

Failures retained: neither arbitrary tensor normalization nor singular infinite-norm stress provides the required bounded functional; arbitrary angular polarization can have zero stress overlap; the endpoint `Delta = 1/2` is not excluded. Ordinary Euclidean stress variance is distinct from a separated reflection Hilbert norm.

## Active continuation

The next natural batch replaces the radial construction with a plane OS pair and an exact finite-lattice Gram certificate. This aims to make the missing estimates concrete without first assuming a full radial conformal theory: a bounded separated reflection norm and a local mixed-response lower bound for the same stress candidate. Point pairs must be reached through fixed-scale smooth tests, not by assuming unproved lattice pointwise convergence.

These reductions do not replace the main analytic task: prove a complete, source-calibrated local tensor insertion and uniform Ward/trace residual estimates for the actual Ising model. Any obstruction to raw probability tightness must not be misread as excluding renormalized Schwinger insertions.
