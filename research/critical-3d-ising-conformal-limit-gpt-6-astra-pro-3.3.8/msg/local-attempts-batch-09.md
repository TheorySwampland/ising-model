# Local equation branch: attempt and source record

Unit **Ising 3.3.8**, batch 09. Author: **local09**.
Date: 2026-10-09 UTC. This is author provenance, not an independent review.

## Assignment and boundary

The parent assigned an independent local-DLR or lattice equation route,
distinct from the other branches' Gaussian dilation and Lee--Yang scale
questions. The desired increment was an original-model estimate capable of
constraining amplitude or cross-scale behavior, with an explicit failure
record if the direct route did not close.

The complete root AGENTS.md and unit ENTRY.md, input/problem.md, and
input/README.md were read before mathematical work. AGENTS2.md was not read.
The required unit is 3.3.8; a stale personal-context unit label is not used.
Only the new local-equation manuscript, this record, and a temporary source
packet were written by this branch before review. No git command or change
to a frozen file, rule file, or other unit was made.

The parent supplied initial remote commit
2b63a3ed6ada2947a7ee7d42574695effad34a52.
All peer fetches in this record are pinned to that commit. The full
batch09-intake.json tree was searched for relevant filenames; this was
metadata navigation, not reading of every mathematical file in that tree.

## Attempt 1: one-site residual and protected fifth chaos

Starting independently from the exact original conditional law, the branch
set \(D_x=\sigma_x-\tanh(\beta_c\sum_{y\sim x}\sigma_y)\). It reconstructed:

- exact orthogonality to every observable omitting the central spin;
- covariance supported only at the center and its six neighbors;
- the two-parity conditional sub-Gaussian estimate;
- the odd symmetric six-spin polynomial with degrees one, three, and five;
- positivity of its degree-five coefficient;
- a uniform lower variance bound by retaining protected fifth-order
  centered products under one-parity conditioning.

For the coefficient check, the raw polynomial was parameterized by
\(a_1\sum_i s_i+a_3\sum_{i<j<k}s_is_js_k+a_5\sum_{|A|=5}s_A\).
The neighbor magnetizations \(6,4,2\) give
\[
 6a_1+20a_3+6a_5=\tanh6\beta,\quad
 4a_1-4a_5=\tanh4\beta,\quad
 2a_1-4a_3+2a_5=\tanh2\beta.
\]
Thus
\[
 a_1=(\tanh6\beta+4\tanh4\beta+5\tanh2\beta)/32,\quad
 a_3=(\tanh6\beta-3\tanh2\beta)/32,
\]
and \(a_5\) is LE10. With \(z=\tanh2\beta\),
\(a_3=-z^3/[4(1+3z^2)]\) and
\(a_5=z^5/[2(1+z^2)(1+3z^2)]>0\).
These algebraic steps were done analytically; no symbolic program was run.

The inherited AM source table then identified unit 3.3.2's
dlr-score-structure.md. Its complete current pinned text was fetched and
read. It already contains precisely this coercivity argument, the
sub-Gaussian estimate, and the amplified-contact obstruction. The branch
reported this overlap to the parent immediately and removed it from the
claimed new result. The source uses one protected quintuple per center;
keeping more quintuples could improve a constant but was not pursued or
counted as a substantive increment.

The associated naive equation-of-motion route was stopped. Writing the
local odd composite using the polynomial above expresses it as a lattice
Laplacian of the spin plus \(D_x\). The latter vanishes at spin normalization
but has nondegenerate variance at volume normalization. Multiplication by
the macroscopic \(L^2\) descendant factor amplifies this contact noise.
Separation from an external spin position permits the conditional identity;
it does not remove the full Schwartz contact contribution. This boundary
was already present in the cited source, so no new descendant theorem is
claimed in the manuscript.

## Attempt 2: full noise law and first-order spin contact

The branch next considered a direct Stein proof for the volume-normalized
residual and its joint independence from the spin field. The candidate
random contraction is a local weighted sum, and a basic FKG oscillation
inequality gives a usable self-averaging estimate. Before completing a
second proof, a search of the pinned tree found the following existing
files, which were fetched and read in full:

- 3.3.2 dlr-score-white-noise.md;
- 3.3.2 review-dlr-score-white-noise.md;
- 3.3.3 vector-contact-white-noise.md.

The scalar file already proves strong-Schwartz-dual white noise, all fixed
moments, independence from every spin tangent, and the first contact order.
Its labeled-component proof handles repeated centers and simultaneous
isolated-site conditioning. The vector file already treats a normalized
translation contact score and a protected degree-six coefficient. Therefore
the proposed full-noise result is again not a new contribution here.

The branch did not assert that the uncompleted independent Stein candidate
constituted a second complete proof of those theorems. The source audit was
used to redirect work. The main manuscript attributes the local structure
and white-noise facts explicitly, and its new theorem uses only the local
score covariance and conditional product facts.

## Attempt 3: adaptive observation cost of a local residual

The successful new direction is to compare the information retained about
the local residual with the already proved RQ08 critical-field reconstruction.
Direct conditioning on arbitrary pinned sites initially produces difficult
responses of the neighbor conditional means. Bounding each of those
responses separately would introduce an unnecessary long-range sum and
obscure the local query cost.

The proof instead adds an entire parity class to the observer's information
at time zero. This only increases predictive power for the opposite-parity
residual sum. Under that enlarged information the opposite spins have their
actual conditional independent Bernoulli law. The original adaptive
strategy can be simulated without using any of the extra information in
its choices. Revealing a fresh target-parity spin then adds exactly its
weighted centered residual to a stopped martingale; its conditional
variance is the actual \(a_x^2v_x\).

This proves the exact parity projection formula and weighted bound
LE16--LE18. Combining the two parity projections gives LE14--LE15.
The manuscript explicitly pays independent random seed, recorded
locations, repeated sites, stopping, a countably infinite record, and
\(\ell^2\) coefficient limits. An infinite expected lifetime does not block
the weighted theorem. Only the final unweighted count corollary uses
\(E\tau\).

The estimate has two concrete consequences:

- a nonzero fraction of the local white-noise variance needs volume-order
  expected spin queries;
- the one RQ08 record with \(N=\lceil L^{5/3}\log(2+L)\rceil\) retains the
  complete variance-normalized critical field while its conditional-mean
  residual field tends to zero in a weighted \(H^{-h}\) norm and hence in
  strong \(\mathcal S'\).

This is a prediction-variance statement. The branch expressly rejected an
upgrade to independence of the entire conditional noise law from an
arbitrary adaptive record; small conditional mean alone cannot prove it.

## Attempt 4: native projection of the amplified contact insertion

At the RQ scalar critical-query count, the amplified DLR insertion
\(T=(\sum w_xD_x)/(\kappa b\sum w_x^2)\) has variance of order \(\chi_L\).
LE14 nevertheless gives a bounded conditional projection onto the actual
sign-sum record \(Z\). Covariance with \(Z\) is exactly one, which supplies
the strictly positive lower bound in LE29.

The new weak identity is proved with the exact multiplicities
\(K_x=\#\{j:J_j=x\}\). A spin flip changes \(Z\) by \(2BK_x/N\), so the
Taylor remainder necessarily contains \(K_x^2\); replacing it by \(K_x\)
would falsely ignore repeated queries. The multinomial identity
\(EK_x^2=N\pi_x+(N^2-N)\pi_x^2\) gives the explicit remainder LE38.

The leading random coefficient is
\[
 H_{L,N}=\frac{M}{\kappa N A}\sum_xw_xK_xv_x.
\]
Its sampling fluctuation is \(O(N^{-1/2})\), while its original-spin
fluctuation is \(O(\sqrt{\chi_L/L^3})\). The latter is proved by the
self-contained bounded-function FKG oscillation comparison LE32 and the
already reviewed CR spatial envelope. It does not import the stronger
even-window covariance theorem from the white-noise source.

For \(N/B^2\to t\in(0,\infty)\), the result is LE40 with error
\(O_t(\sqrt{\chi_L/L^3})\le O_t(L^{-1/2})\).
RQ29 identifies each possible scalar-record limit as the Gaussian
convolution of its own spin tangent. The weak DLR identity identifies the
conditional barycenter of every joint limit of \((Z,Q)\) with that
convolution's density score.

A tempting strong-score upgrade was deliberately not made. Uniform
\(L^2\) bounds and convergence of weak insertion identities do not prove
that varying graphs \(Q_L(Z_L)\) converge to the graph of one function.
The valid conclusion is LE43, including the possible residual conditional
variation of \(Q_\infty\). It does not establish convergence of the
unobserved spin law or choose a pure-power amplitude.

## Exact source packet

The complete tool-returned contents, including the partial-read boundaries,
are preserved in the temporary packet
/workspace/scratch/041f27e80169/peer-source/local09-source-intake.json.
For complete fetches, recomputing the Git blob from the exact returned UTF-8
bytes agrees with the remote object. No terminal newline was appended to a
read copy, and no full-file hash is assigned to a prefix.

All rows below are pinned to
2b63a3ed6ada2947a7ee7d42574695effad34a52.

| Read | Returned bytes / LF | Remote Git blob | Actual use |
| --- | --- | --- | --- |
| Full 3.3.2 dlr-score-structure.md | 18,737 / 425 | a9fee930b54c4e04a7f174619f420dda6561327b | Local structure, coercivity, exact contact; complete proof read and reconstruction |
| Full 3.3.2 dlr-score-white-noise.md | 16,271 / 291 | 3e7e16f890a3baf396425cba0a9539c63efc4f1d | Overlap audit; existing scalar white noise and contact theorem explicitly credited |
| Full 3.3.2 review-dlr-score-white-noise.md | 7,420 / 89 | ccce48c3fb6078a64e8a94415b1344282461ae9a | Existing complete nonauthor gate read; no new vote for that old theorem |
| Full 3.3.3 vector-contact-white-noise.md | 16,100 / 246 | f96e24e86b742631483023cd25de897d3984d236 | Overlap only; vector covariance and CLT not used to prove LE19 |
| Defect parity-source-information-transfer.md, requested lines 1--115 | 6,418 / 114 | aa3203598d1bae3999cd694da1b31505a428bde9 | Prefix concerns replica parity and thermal source; no theorem adopted |
| Defect parity-conditional-information-floor.md, requested lines 1--115 | 5,514 / 114 | 5a8dc763d84e53f35a25eb1077562019981e8899 | Prefix concerns four-replica parity fibers; no theorem adopted |
| 3.3.2 envelope-information-boundary.md, requested lines 1--115 | 3,577 / 114 | 32dc7012433ea6627e4672c5ecc4de3a6cad6f78 | Prefix only; scalar comparison obstruction not a premise |

For the three prefixes, the returned text ends on its requested final line
without a final LF. Their own prefix SHA256 values, in the same order, are
ff29da89df03e44d7fcc9b9966879817e6098b2434f8461a097e4b66fe730b63,
2e7dc96a348f2f69500071dea014be2f488a2e1ad126fae165a5021e4468d32c,
and d09ac69f346c93724b0447263aad036770ff27e8987a89f5e35cfba13a3f8911.
They are not hashes of the complete mathematical sources.

The exact own-source read ranges, main hashes, and review hashes are recorded
in Section 8 of the manuscript. The RQ08 main and nonauthor review were read
in full, including the whole-field norm and finite-noise scalar channel.
CR08's complete finite-block envelope argument and the corresponding review
passage were read. AM's native comparison and fixed-moment passages were read.
There was no fresh complete reread of all earlier susceptibility ancestors.

## Execution and review status

New mathematical programs executed: **zero**.
Old checker reruns: **zero**.
Numerical Ising or symbolic algebra experiments: **zero**.

The executed Python commands used uv and only inspected source metadata,
computed byte/LF/SHA256/Git-blob identities, navigated the pinned tree, and
restored inline TeX delimiters in the new author file after JavaScript string
escaping had removed opening delimiters. That text repair did not alter a
mathematical estimate. It was followed by direct reading of the repaired
statement and proof passages.

The parent arranged a complete nonauthor review by scale09 after this
branch's manuscript freeze. Local09 will independently review the separate
scale-cancellation manuscript after finishing its own original contribution.
Those are distinct authorship roles. No self-review or cross-manuscript
coauthorship check is to be counted as an independent certification.

## Frozen-manuscript formatting delta

The original author freeze was 26,038 bytes / 608 LF, SHA256
3941d7a5c6800e5e97b9c67b90a38709f466e5d358aa66da2b95656667956839,
Git blob 421d97635486232c451c075d42a6c1740cc6ad25.
During the complete nonauthor review, scale09 found one form-feed control
byte before the letters rac in the second fraction of LE38. This was a
JavaScript string escape artifact. Replacing that one byte with the two
literal characters \f restored the intended \frac command and added
exactly one byte. There was no mathematical change. Direct inspection and
a control-character metadata scan found no other such character.

The current accepted review target is 26,039 bytes / 608 LF, SHA256
bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e,
Git blob 28dbdff5e5ca509883d41c27b1940f7ea1fbed7e.
The author log before this receipt appendix was 12,616 bytes / 233 LF,
SHA256 38ad4a14af85ed6bcc74543f39b5aed4df5b4a24fbb9fefbbfce7ec7f47c69a3,
Git blob f0258f16e45b64e64f5cbe911fde3d0fbc5cbb72.

Scale09 has reported completion of its independent proof reconstruction
through LE43, including the conditional product-law argument, adaptive
stopping and repeated queries, the four-sign FKG estimate, the true query
multiplicity remainder, and the conditional-barycenter limit. No
mathematical correction has been requested. Its formal review is being
written against the current main-file identity above; this author receipt
does not substitute for that independent review.

## Formal review received and reciprocal assignment completed

Scale09's complete nonauthor review is now frozen and was read in full
as an author receipt:
[review-local-equation-batch-09.md](review-local-equation-batch-09.md),
23,340 bytes / 459 LF, SHA256
e846017fb5192d767a2d098ff8404df54db2ede13a397dd562d94077bca08794,
Git blob f40b0f052945449e274ac679d38e5a6d92dfcbb5.
Its decision is PASS for LE1--LE43 under their displayed original-model
and observation hypotheses. It binds the unchanged 26,039-byte main
object above and the complete 14,116-byte / 260-LF log preceding this
receipt, whose SHA256 is
8eadb0e9a22a691dabf1b3f63f168ffc98fe26a0f4c8e4ae56d43696883e96a7
and Git blob is 9fb1d5c2a6a417d768a2cb437f4d5212550e6e72.
No mathematical revision was requested or made. This appended receipt
does not change the accepted manuscript or add another independent vote.

The parent separately assigned local09 to review scale09's frozen main.
That nonauthor assignment has been completed:
[review-scale-cancellation-batch-09.md](review-scale-cancellation-batch-09.md),
27,547 bytes / 558 LF, SHA256
1891d42f679c15eb66cb0a646fdef5522440d3311cfacc3a15dd85a18e7f78b5,
Git blob e21e6e6ba0987865bb6853e2dc95f31100c72895.
The verdict is PASS for the complete SC1--SC38 manuscript, bound to its
32,063-byte / 779-LF object, SHA256
b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95,
Git blob b7be6bd844a9a62c1a6cce0ce7c28924347e3f2a.
The complete SC author log read in that audit was 15,822 bytes / 291 LF,
SHA256 e26cc544e3773454b2c5a74a3834b4f00850cdceb01efef13c0df99e6819352d,
Git blob 79774f3bc000c0c0d9d326d88cf09566469df984.

That review reconstructed the spectral small-ball bound, physical
mixed-derivative transfer, arbitrary small-ratio overlap, signed source
envelope, direct TV argument, pair-anchored relative query loss, and
pointwise retained information. It paid the enlarged-hypothesis check of
the old oscillatory comparison without rerunning a checker. Complete
PR and RQ main/review reads, the adopted TP ranges, the full SG and
variance-envelope repair sources, and the actual ADC/DSS primary read
ranges and identities are recorded in that review. They are not new
premises of the local-equation theorem. Neither author participated in
the other's original proof before the freezes.

The two new local results remain LE-A's adaptive residual budget and
LE-B's native query-contact projection and weak insertion identity.
The unchanged main keeps the precise conditional-barycenter conclusion
and the distinction between a small conditional mean and independence
of a conditional law. Fixed amplitude, signed scale cancellation,
full-sequence law selection, non-Gaussianity, the complete OS package,
and finite-image Möbius covariance are still open.
