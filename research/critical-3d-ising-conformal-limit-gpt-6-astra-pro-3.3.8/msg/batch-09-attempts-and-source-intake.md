# Batch 09: attempts, source intake, and unresolved estimates

Unit **Ising 3.3.8**. Date: 2026-10-09 UTC. Coordinator: root / Lacia.
This record accompanies [the report](../output/batch-09.md), the four
complete new proofs, and their separate nonauthor reviews. It records
both productive routes and failed or unpaid upgrades. It is not an
additional proof certificate.

## 1. Full target and starting state

The complete repository AGENTS.md, this unit's ENTRY.md,
input/problem.md, and input/README.md were read at batch start. The
problem was read again while preparing the report. No instruction or
target was taken from AGENTS2.md. All Python work used uv run python.

The unchanged goal is the prescribed three-dimensional nearest-neighbor,
unit-coupling, zero-field, critical free Ising state, with one exponent
Delta in (1/2,1), one positive normalization constant, all real meshes,
strong S' convergence in law without extracting a subsequence, every
fixed finite real Schwartz mixed moment, non-Gaussianity, the full scalar
OS package including clustering, separated smooth kernels and standard
two-point normalization, and every finite-image Möbius transformation
including special conformal maps. The task is neither proved nor refuted.

Local starting branch/head was ising-3.3.8 at
16c11c8d1c9c36becb93a29e6839d75b8e5d2c3e, with a clean worktree.
The continuing batch08 research and receipt objects were already complete.
No old mathematical checker was rerun merely to renew confidence.

The initial remote pin was
2b63a3ed6ada2947a7ee7d42574695effad34a52, actual parent
601aac3804579cd5739063b1ae66197deb2ac26f,
tree 84d89f9b36e9ae0ede0fcbf7d26d4c336d692e8d.
Its complete recursive tree had 10,929 entries and truncated=false.
Against the previous receipt tree there were 756 changed non-tree
paths, no own-unit changes and no AGENTS.md change. The source pin
remains the actual read pin even when main later advances.

A subsequent prepublication refresh reached
632d3f605c360a20b414d7b67dc3151c57e766d4, actual parent
63307cc9e30dc2cd49854d19ecb8934f53028236,
tree 360e87d085e0b42a38bc40d5496a8d487b38c7d8.
The complete tree had 11,264 entries, truncated=false, and 303 changed
non-tree paths since initial intake, all outside this unit and AGENTS.md.
This is a preparation observation, not a claim about the eventual parent.
The publication receipt records the actual compare-and-swap parent and
all later preserved concurrent changes.

## 2. Team roles and complete proof gates

| Proof | Original author | Complete nonauthor reviewer | Accepted main SHA256 |
| --- | --- | --- | --- |
| SC09 | scale09 | local09 | b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95 |
| RD09 | zero09 | root | 08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582 |
| QZ09 | root | zero09 | d557df5786f9c097eb7af28a15bdd5389e5d278fdbe9feece2cc812de958b909 |
| LE09 | local09 | scale09 | bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e |

The original branches were assigned independently. A reviewer supplied
no proof contribution to its assigned author before freeze. The parent
performed source navigation, integration and private reconstruction,
but did not silently reclassify a coauthor as an independent reviewer.
Reciprocal review covers distinct manuscripts. The later author receipts,
aggregate author scope checks, and report integration check do not add
another independent vote to a theorem authored by their reader.

Root read all four complete current manuscripts and all four full formal
reviews. Some combined tool displays were truncated; the exact stored
outputs were subsequently displayed in separate untruncated reads.
Completeness claims refer to the final covered text. Actual predecessor
and primary read scopes are listed separately in each review, rather
than claiming a fresh full audit of every ancestor.

## 3. SC route: useful new positive estimates, still no signed closure

The inherited all-ratio bound for the genuine Gaussian correlation sum
gives a two-sided Laplace bound for the periodic spectral-radius law.
Using two different physical enlargements produces upper and lower
small-ball probabilities. Their separation yields a uniform positive
spectral variance at every real scale.

The work then pays real-center phases and mixed unequal-width Poisson
derivatives. It transfers that variance to the actual normalized Ising
block, yielding a pointwise positive dilation speed. Tiny scale gaps
are treated by the actual Hilbert vector Taylor formula. Larger gaps
use ideal-overlap monotonicity and an absorbed theta error.

The next attempt was not just to observe each endpoint accurately.
The signed difference of two sources was bounded in the positive
coefficient envelope by its actual variance Q. This gives actual
two-direction KL and squared Hellinger of order Q, and a direct
spin-flip proof gives TV of order sqrt(Q). On a fixed polynomial
location record, the conditional query cost is also proportional to Q.
Consequently the native query budget preserves arbitrarily small pair
separations with no artificial resolution threshold.

The existing TP oscillatory covariance was not reconstructed or checked
numerically again. Its alpha=3/4 instance was tested against the newly
used all-ratio hypothesis. It passes, so the enhanced two-point
hypotheses still allow a nonconstant pure-power amplitude ratio in
that comparison model. The comparison is not a nearest-neighbor critical
Ising state and does not refute the original target. It stops an
unsupported inference from positive pointwise response to convergence
of the centered signed primitive.

Author record: [scale-attempts-batch-09.md](scale-attempts-batch-09.md).
Complete review: [review-scale-cancellation-batch-09.md](review-scale-cancellation-batch-09.md).

## 4. RD route: all-index source order and its exact remaining input

The branch sought a native comparison of every ordered root under a
positive source increase. It derived a stable-polynomial monotone-root
lemma, treated root collisions with their actual multiplicity, and
passed finite polynomial approximants to the original summable source
and prescribed critical free state. This controls source coefficients,
not Ising edge couplings.

The ordered comparison pays an l1 budget for all roots at once. A
min/max source sandwich controls arbitrary two nonnegative sources by
the absolute coefficient difference. The known positive Schwartz
envelope then yields a real physical-scale Lipschitz bound for all
normalized root masses, their weighted probability law, variance and
fixed-order log-MGF quantities.

The positive bare-root measures sum exactly to half the variance
Stieltjes measure. Absolute continuity of that variance pays every
root derivative and the entire sum of derivatives; there is no missing
derivative mass in an infinite cloud of small roots. The resulting
normalized velocity is the positive source velocity minus the explicit
reference-normalization dilution. Its Stieltjes resolvent gives an
actual physical-source response certificate for a non-Gaussian floor.
The required uniform resolvent deficit is presently unproved.

Failures and boundaries are retained explicitly:

- A positive bare velocity does not imply a positive normalized velocity.
- Lipschitz control on log scale does not make a fixed-ratio increment
  tend to zero or prove a Cauchy sequence.
- Dense-log-grid interpolation requires convergence on that grid;
  convergence of the weighted root measure is not convergence in l1
  of the ordered root vector when a Gaussian atom can emerge at zero.
- A bounded-log-gap recurrence of a positive first-root floor would
  extend it to intervening scales, but that recurrence is not proved.
- A two-spin ferromagnetic example shows that the entire signed-source
  zero-free origin component need not be convex. This is not a claim
  about a positive-cone first-zero surface or the original cubic model.

Ruelle's primary multivariate source was read within its actual relevant
definitions, closure and appendix ranges. The root review separately
reconstructed the needed unit-disk Asano special case after observing
OCR sign loss. Screenshot responses were only text placeholders; no
image-reading claim was made.

Author record: [zero-attempts-batch-09.md](zero-attempts-batch-09.md).
Complete review: [review-root-dilation-batch-09.md](review-root-dilation-batch-09.md).

## 5. QZ route: classical Jensen structure on an actual query channel

The existing optimized positive-source sampler has a binomial transform
conditional on the original configuration. Writing it as a Jensen
polynomial evaluated at a hyperbolic tangent reveals exact Lee–Yang
preservation at every fixed finite integer sample count. The classical
real-root-preserving differential operator was proved in the needed
special case and credited through primary O'Sullivan and Dimitrov reads.

Keeping the conditional transform's full remainder gives O(1/N) on
each fixed complex disk at N >= c B^2. A shared zero-free disk, all-order
root moments and the existing polynomial approximation step give
O(1/log N) transport to the original root measure plus its explicitly
known Gaussian-noise atom. The finite variance correction -1/N is
retained before probability normalization.

The scope failure found during nonauthor review concerned the physical
application's compact reference profile. An arbitrary nonnegative smooth
compact profile need not meet the lattice at every small real scale.
The manuscript now explicitly uses this unit's already fixed profile,
at least one on the unit cube, for the stated L >= 2 range. This is a
quantifier correction, not an assumed lower variance for an arbitrary
profile. The initial and final byte identities remain in the author log
and review.

An attempted Poissonized simplification is explicitly disproved at the
channel level. Its sinh composition carries sufficiently high imaginary
zeros of the original bounded source to zeros with positive real part.
Every finite Poisson mean therefore fails global Lee–Yang preservation.
Another unpaid upgrade is relative control of a leading root that may
approach zero; an absolute Wasserstein error cannot be divided by the
known vanishing root floor to obtain a useful uniform bound.

Public primary-reading data contain only links, adopted ranges and
retrieval identities. Full retrieved source text remains private working
material and is not republished as a long paper excerpt. Some explicit
versioned PDF/HTML requests failed; successful unversioned Dimitrov PDF
retrieval explicitly displayed v1. No unseen version is attributed.

Author record: [root-attempts-batch-09.md](root-attempts-batch-09.md).
Complete review: [review-query-zero-batch-09.md](review-query-zero-batch-09.md).

## 6. LE route: two deliberate changes after source deduplication

The first local attempt independently reconstructed a finite-range DLR
residual covariance, strict coercivity using a protected quintic star
coefficient, and an exponential bound. Complete source intake showed
that unit 3.3.2 already had those results. The next candidate, a residual
white-noise limit, was likewise present there. The branch read the
complete scalar structure, white-noise theorem and its nonauthor review,
then removed these candidates from its new-result claims. A complete
3.3.3 vector source was also read for overlap, not imported as a premise
for a new vector CLT.

The first new theorem instead concerns any actual adaptive observation
of original spins. Conditional independent-parity martingales charge
each new queried site by its weighted conditional variance. The proof
keeps the actual strategy, stopping rule and repeated answers unchanged,
handles infinite l2 coefficients, and yields a whole residual-field
conditional-mean bound in a topology stronger than needed for S'.

The second new theorem amplifies the exact contact insertion and then
projects it onto the actual critical-order scalar record. Its unprojected
variance diverges, whereas the observed projection has finite positive
variance. The local coefficient fluctuation is paid using a four-sign
FKG oscillation estimate and the native translated susceptibility
envelope. Actual multinomial K_x^2 terms yield the full Taylor remainder.
Along a scalar spin subsequence this gives a score integration-by-parts
identity for the Gaussian-smoothed limiting observation.

Two upgrades remain unproved: vanishing conditional mean does not give
independence of the whole conditional law, and a weak limit of varying
conditional-score graphs need only have conditional barycenter equal to
the score. No assertion Q_infty=score(Z_infty), strong score convergence,
or original full-sequence law selection is made.

Author record: [local-attempts-batch-09.md](local-attempts-batch-09.md).
Complete review: [review-local-equation-batch-09.md](review-local-equation-batch-09.md).

## 7. Peer intake and boundaries of reading

All new peer fetches below are pinned to initial commit 2b63a3e above.
Full files were fetched with exact UTF-8 bytes and matching Git blobs.
The source ledger records their complete paths and cryptographic IDs.

| Source | Actual reading | Role |
| --- | --- | --- |
| 3.3.2 dlr-score-structure.md | Complete, local09 and scale09 | Adopted local structure, explicitly reconstructed |
| 3.3.2 dlr-score-white-noise.md | Complete, local09 and scale09 | Existing result attribution; stronger CLT not needed by new LE theorems |
| 3.3.2 review-dlr-score-white-noise.md | Complete, local09 and scale09 | Existing formal scope and gate checked |
| 3.3.3 vector-contact-white-noise.md | Complete, local09 and scale09 | Overlap and source scope; not a new LE vector CLT premise |
| Defect parity-source-information-transfer.md | Requested lines 1–115, 114 returned LF, local09 | Prefix screening only; no theorem adoption |
| Defect parity-conditional-information-floor.md | Requested lines 1–115, 114 returned LF, local09 | Prefix screening only; no theorem adoption |
| 3.3.2 envelope-information-boundary.md | Requested lines 1–115, 114 returned LF, local09 | Prefix screening only; no theorem adoption |
| 3.3.4 pd-gaussian-scale-supplement-batch33.md | Requested lines 1–160, 159 returned LF, root | Current-query scope screening only; not SC dilation source |
| 3.3.3 gaussian-spatial-tails-of-original-query-occupation.md | Requested lines 1–160, 159 returned LF, root | Different original-current record; no theorem adoption |

The unreturned tails of all five prefixes are not claimed read. A
requested range counts endpoint lines, whereas literal LF counts
separators in the returned text. Prefix byte/SHA/blob identities are
distinct from the advertised full remote-file identity. The source
ledger preserves both without inventing a full-file SHA from a prefix.

The cached full SG and variance-envelope repair from unit 3.3.2 at
commit 96ba7624f113684ccb593facf70e3261f019304d were freshly read for
SC's actual adopted all-ratio/overlap range. Their read copies contain
one extra terminal LF; omitting exactly that byte when hashing, without
altering the copy, reproduces each immutable remote blob. This fact
does not change their equal status or extend adoption to unrelated
scale-germ or empirical concentration assertions.

A complete-tree filename query for Jensen, Poisson, binomial and
query-zero combinations returned no path. This is only a narrow source
navigation result and is not a global mathematical novelty assertion.
Other units remain read-only. No inherited snippet was elevated above
its actual hypotheses, proof or source status.

## 8. Combined-record check and next paid target

SC uses a polynomial location law fixed over an entire unknown-scale
interval. The RQ whole-field statement additionally takes n_*/N to
zero. QZ and LE-B use a source-dependent optimized law at a fixed known
profile and scale. LE-A's universal budget applies to both types.
QZ and LE-B do share the same actual scalar sampler on the chosen compact
reference profile. No theorem makes all these conclusions hold on one
common unknown-scale record.

The priority target remains the signed physical-scale primitive in the
pure-power amplitude identity, with its normalizer-slope endpoint
retained. The new positive pointwise speed and summable observation
loss do not establish its Cauchy property. The root-velocity resolvent
offers a new actual-source certificate: a uniform positive deficit
would force a positive leading-root and fourth-cumulant floor. That
deficit, its scale stability, and any law-selection consequence remain
new research obligations.

The finite-query contact/score interface is a possible way to insert
the actual local equation into these retained-scale comparisons. No
closed RG contraction or signed cumulative estimate has been inferred
from the weak score identity alone.

## 9. Publication preparation and execution record

Forum README was reread completely before any batch09 post; its unchanged
blob is 876a2669527b6e998b06cde80aabf26015aba2e8. The relevant issue #15
still had seven comments, all previous own-unit batch updates, with no
comment after 6075809565. Historical bodies were already known; the
fresh result was screened for new IDs without claiming another complete
read of every old post. A large initial combined display was truncated,
so the absence of new comments was checked from the stored structured
list. An attempted byte-count display used unavailable TextEncoder in
the orchestration runtime and failed after a successful read-only commit
fetch; it made no filesystem or remote mutation. This was a metadata
display failure, not a mathematical or publication attempt.

The intended forum update is one low-frequency contribution linked to
the actual published proof objects and to the remaining native estimate.
It is not conditional on a reply. Its exact context block, synchronized
commit, body readback and response will be stored in the publication
receipt if posted.

New mathematical programs executed: **0**. Old checker reruns: **0**.
All new mathematical verification is analytic. Metadata scripts only
read or write explicit new owned files, preserve exact source identities,
check links and freeze objects. Repository publication uses explicit
owned paths, fresh complete base trees and nonforce compare-and-swap.
Concurrent outside paths and unpublished work are preserved; local
alignment, if performed, writes Git metadata without overwriting the
worktree. Actual completion is recorded separately, not presupposed here.
