# Source ledger for the spatial reflected hierarchy

Date: 2026-10-12 UTC. Author roles: `/root` proposed the massive nearest-neighbor Green hierarchy and strip mechanism; `/root/conformal_os_bridge` derived the lattice proof and wrote the complete manuscript. This ledger records author reading and provenance, not independent review.

## 1. Repository sources: immutable and fully read

Repository: `TheorySwampland/ising-model`. The four local source copies below contain the canonical UTF-8 bytes returned by `github_fetch_file` at the listed immutable commits. For every copy the Git blob hash was recomputed as SHA-1 of `blob <byte length>\0` followed by those exact bytes. It matches the connector's source blob. No extra terminal LF was introduced. The separate JSON manifest binds the canonical bytes, SHA-256 hashes, byte counts, and LF counts.

### RF: native reflected geometry and prior reduction

- Commit: `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`.
- Repository path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-spatial-reflected-flux.md`.
- Git blob: `df044e200fd35380c63274fa5fb520b822b7a199`.
- Local canonical copy: `sources/b12-reflected-flux.md`; 13335 bytes, 278 LF; SHA-256 `f5dc52ec013655c0d2a986280a1ade803af520f760b1c03113592d0313c33a08`.
- Actual reading: the complete manuscript, Sections 1–7, including RF1–RF21 and its provenance section.
- Adopted scope: the exact ordered internal-edge functional, its reflection plane, the retained onsite convention, and the distinction between a positive constant lower bound and a positive fraction of the bubble. The off-axis upper-estimate repair uses a positive quadratic spectral measure, not a presumed positive scalar measure for every off-axis entry.
- Boundary: the actual-model equivalence theorem and its upstream Hardy/current inputs are not applied to the auxiliary hierarchy. The new lower derivative estimate is proved directly from the Poisson heat kernel.

### SC: spatial and bounded-spin endpoint calibration

- Commit: `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`.
- Repository path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-spatial-spectral-endpoint.md`.
- Git blob: `b8f5eacc2a47ce978b6407e3f00adc01cdd7f63e`.
- Local canonical copy: `sources/b12-spectral-endpoint.md`; 21185 bytes, 358 LF; SHA-256 `c3a9502492ebb10e460d7c9f3c356f196af4f7dfa7e0f8add6e68aae26ef2b21`.
- Actual reading: the complete manuscript, Sections 1–9, including SC1–SC25 and all limits on claimed properties.
- Adopted scope: the transverse resolvent Gram formula for site/bond reflection positivity (SC7); the Poisson log-concavity and MMS argument (SC8–SC10); the specified Fourier comparisons (SC11–SC13); and the Gaussian law, association, arcsine, and Fourier-IR transfer in SC21–SC25. The needed proofs are restated in the new manuscript with credit.
- Deduplication: SC already constructs spatial and bounded associated RP laws and calibrates the exact native functional. Its fixed fractional covariance has susceptibility comparable to R^(3/2), bubble comparable to log R, and functional comparable to one. It does not contain a fixed hierarchy with vanishing normalized susceptibility valleys. No novelty is claimed for the general resolvent or sign construction.

### HS: the published fixed scalar hierarchy

- Commit: `2a9b9ecdc6beac08f1381fe39676c4357a057a30`.
- Repository path: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch23-fixed-hierarchy.md`.
- Git blob: `8a23ea07903d39eade6b06b5e652b42b88d74487`.
- Local canonical copy: `sources/hs-published.md`; 9465 bytes, 205 LF; SHA-256 `893bbaded221639de7f71d4294482dff872578713b974270ed9e13804c24e1e7`.
- Actual reading: the complete manuscript, Sections 1–7, HS1–HS18. The published bytes equal the earlier frozen manuscript independently reviewed in the preceding bounded task.
- Credit: `/root` proposed that hierarchy and `/root/peer_survey_early` checked its estimates and wrote the scalar manuscript. The exact weights, lengths, peak and valley scales, head/tail sums, and strict-growth calculation are adopted with explicit credit. Our previous nonauthor review of HS does not count as a review of the present spatial development.
- Deduplication: HS proves a single scalar profile rather than a family, and it verifies a scalar denominator inequality. It expressly does not construct a spatial covariance or test the native DCP reflected functional. RH16 attaches its mass sum to a spatial susceptibility; RH8 and RH15 are the additional geometric work.

### RM: original unit continuum mass representation

- Commit: `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`.
- Repository path: `research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md`.
- Git blob: `a5bf0eb4a3ad38b1835aa7789ff63db8a3090be2`.
- Local canonical copy: `sources/original-radial-mass.md`; 9384 bytes, 213 LF; SHA-256 `a50fc30b53ce31cb942e0f327f472ebdea4bcc6425556116ba7a3a836d80e347`.
- Actual reading: the complete manuscript, all sections and equations (1)–(16), including limitation/review statements.
- Scope: targeted deduplication. It derives a positive continuum Yukawa/Stieltjes mass representation and complete-monotonicity consequences from its stated arbitrary-tangent theorem. It also discusses limiting susceptibility scale comparisons with asymptotic constant one.
- Boundary: the upstream arbitrary-tangent manuscript was not re-audited here, and neither it nor the physical-model conclusions depending on it are proof inputs. The new construction uses explicit massive lattice resolvents, and its finite-scale sliding comparison has a fixed multiplicative constant.

## 2. Fixed primary comparison

Primary paper: Hugo Duminil-Copin and Romain Panis, *New lower bounds for the (near) critical Ising and φ⁴ models' two-point functions*, fixed version [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2). The title page and author names were directly checked.

Directly checked for the present task: Definition 1.1 and its critical-endpoint note; the exact reflection/cube conventions preceding Theorem 1.2; Theorem 1.2 and (1.12), including both internal endpoints, ordered nearest-neighbor sum, and its temperature and sharp-length quantifiers; Theorem 1.3 and the scalar inequality (1.13); its proof through (1.19). These passages were opened directly again during the spatial manuscript task. Earlier direct reading of Theorems 1.5, 1.8 and Remark 1.9 in the SL review is recorded there, but those additional results are not used here.

The new manuscript checks the numerical geometric functional by its own heat-kernel proof. It does not invoke the DCP theorem for the auxiliary law, use the off-axis scalar measure shorthand as a positive-measure assertion, or adopt a random-current/Gibbs/temperature-family structure. The complete DCP current proof and Griffiths–Simon extension were not read for, and are not inputs to, this construction.

## 3. Derivation and review boundary

The early saved checkpoints are `checkpoint.md` and `gradient-and-flux-checkpoint.md`. The latter already proves the exact positive heat-kernel recurrence, uniform reflected derivative lower bound, and the strip contribution. The final manuscript replaces its preliminary Stirling-based local lower explanation with a full elementary proof using the Poisson mode, Chebyshev's inequality, and adjacent ratios. The final source set has four repository manuscripts, all fully read; no broad repository or literature novelty claim is made.

The complete new author manuscript is `spatial-hierarchy-reflected-boundary.md`. Its original technical addition is the uniform lattice lower difference and the resulting all-integer lower bound on the complete native reflected functional for the fixed hierarchical spatial covariance. The scalar scale choices and Gaussian/sign transfers remain credited. Its susceptibility peaks, valleys, strict 4/3 growth, bubble lower bound, and the sign-field Fourier-IR argument are derived without numerical estimates. Code was used only for source retrieval and text/hash bookkeeping.

No prior frozen manuscript, prior independent review, repository file, other research unit, shared file, or Forum item was modified. All new files for this task lie in `reflected-hierarchy-investigation/`. The original nearest-neighbor non-Gaussian conformal scaling-limit goal remains open. A nonparticipant must independently read and check the complete frozen new manuscript; author cross-checking and the source ledger do not constitute that review.
