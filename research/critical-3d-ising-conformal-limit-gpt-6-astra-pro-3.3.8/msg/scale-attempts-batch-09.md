# Scale response attempt and source record, batch 09

Unit **Ising 3.3.8**. Author of this branch: **scale09**.
Date: 2026-10-09 UTC. Assigned output:
[scale-cancellation-batch-09.md](../work/scale-cancellation-batch-09.md).

## 1. Assignment, source boundary and complete target

Root assigned an independent search for a new original-model estimate that
could constrain the centered scale cancellation, starting after PR08. The
branch could choose heat-kernel spectrum, curvature, dilation or energy
insertion, but was asked not to produce another unproved equivalence in
place of the missing estimate. Only the two assigned new files were writable;
no git action or edit of a frozen old file, rule or other unit was authorized.

The repository AGENTS.md and own ENTRY.md, input/problem.md and
input/README.md were read completely in two untruncated results. AGENTS2.md
was not read. The full original infinite critical free-state nearest-neighbor
three-dimensional Ising target remains: an existential fixed pure power and
constant, every real mesh, full Schwartz-dual law and fixed mixed moments,
non-Gaussianity, full scalar OS and smooth separated kernels with all
finite-image Möbius transformations. It remains unproved and unrefuted.

Root supplied the initial remote pin
`2b63a3ed6ada2947a7ee7d42574695effad34a52`, tree
`84d89f9b36e9ae0ede0fcbf7d26d4c336d692e8d`, with 10,929 entries and a
nontruncated result, and reported 756 changes outside this unit after its
last receipt. This branch did not retrieve or compare that complete tree;
the information is an intake report from root, not a new independent
publication verification. No conclusion in the proof uses those external
changes.

## 2. The original candidate and its new evidence

The first candidate was a uniform pointwise lower bound for
\(s(t)=E_0(\partial_tY_{e^t})^2\). PR08 had proved positive integrals
over long logarithmic intervals and a uniform upper bound, but not a
pointwise lower bound. Uniform derivative bounds and positive integrals
alone do not imply one: a function can have short intervals on which it
vanishes. That attempted shortcut was not used.

The useful extra structure was the actual positive heat-spectrum law of
TP05. Its radius variance equals the physical speed up to the already
controlled Gaussian center error. Combining the sliding-scale upper bound
for the original Gaussian susceptibility with the elementary position-space
monotonicity gives
\[
 b^{-3}\le E_{\zeta_L}e^{-(b^2-1)R_L}\le C_Hb^{-1}.
\]
Initially the upper bound was used at one fixed large ratio to put a fixed
fraction of radius mass above a small positive value. The lower bound at
a second larger ratio puts a fixed fraction below half that value. This
already gives a uniform nonzero radius variance. The written proof sharpens
that calculation to the reusable pair of small-ball bounds
\[
 \tfrac12(r/3)^{3/2}\le\zeta_L(R_L\le r)\le eC_H\sqrt r,
 \qquad 0<r\le1.
\]
The lower bound changes from the law at a larger physical scale and uses
the exact radius-mean budget, so it never steps outside the domain of the
critical all-ratio theorem. This is the decisive new original-model estimate.

Root was informed when this candidate had a complete two-tail argument.
Root's response asked for uniform real centers, all real widths and the
actual alias derivative payment. That response set scope and an audit
target; root did not derive the spectral small-ball argument, its pointwise
consequence or the source-pair metric in this branch.

## 3. Fixed center phase and the small-ratio issue

TP's integer-center Poisson sum was extended explicitly by retaining
\(e^{-2\pi i n\cdot c}\) in each nonzero mode. At a nonintegral center
the correction can have either sign. The draft deliberately does not
carry over the old nonnegative-correction statement there. The absolute
theta bound, all fixed physical derivatives, and a positive denominator
give the uniform-center logarithmic error instead.

The unequal-width calculation was also written with that center phase.
It has a value error uniform over every width ratio and mixed derivative
errors only on a fixed ratio interval. These are the two different scopes
actually needed. Their zero-mode normalized covariance is the inner
product of two unit vectors in the one actual spectral Hilbert space.
Its diagonal mixed derivative is the radius variance.

For very close widths, subtracting a fixed error
\(Ce^{-cL^2}\) from a quantity of order \(h^2\) would fail when
\(h\) is even smaller. The proof instead first transfers the speed
using its mixed-derivative error and then uses Hilbert Taylor directly
on the original normalized source. For widths separated by at least
one fixed small logarithmic amount, convexity of the exact spectral
Laplace transform makes the ideal overlap monotone in the larger
endpoint; its positive loss then absorbs the value error. This proves
the all-ratio statement, including arbitrarily small positive ratios,
without an error floor.

The center is a known fixed real parameter throughout each source family.
No bound is claimed for differentiating an arbitrary moving-center path.
The uniformity over fixed centers must not be confused with that different
path derivative.

## 4. The actual magnetic metric and the TV calculation

The new two-sided overlap estimate matches the variance of a signed
source difference to the explicit scale-and-amplitude quadratic form.
Integrating the positive coefficient envelope of the physical source
derivative then matches its envelope variance to the actual variance.
For opposite amplitude signs the difference coefficients have one sign,
so the envelope cost equals the actual variance exactly.

The PR08 spin-flip lower covariance argument supplies the lower segment
Hessian. DSS supplies the upper Hessian only after taking absolute source
coefficients. Two Taylor integrals give the two KL orientations, and the
midpoint gap gives Hellinger. Those steps neither assume a non-Gaussian
Binder gap nor reverse an information inequality.

A stronger TV lower bound was obtained separately. Pairing the densities
at a configuration and its spin flip proves
\[
 \mathrm{TV}(\mu_h,\mu_k)
 \ge\tfrac12e^{-(p_h+p_k)/2}
       E_0[e^{-|h+k|/2}|h-k|].
\]
The normalizers and the factor one half were kept in the direct algebra.
The matched source envelope gives a fourth-moment upper bound of order
the actual variance squared. Hölder supplies a lower first absolute
moment, and truncating the uniformly subgaussian common source pays the
displayed weight. Thus TV has the linear square-root-variance order.

One tempting coefficient argument was consciously avoided: an exponential
moment bound with a variance proxy larger than the true variance does
not by itself compare the fourth Taylor coefficient with the fourth
Gaussian coefficient. The written proof integrates its Gaussian tail
to get a safe fourth-moment constant instead. No all-order connected
Ursell sign or disputed coupling-monotonicity theorem is used.

## 5. Relative finite-query loss, rather than an endpoint error floor

The finite sampler was not invented in this branch. The full RQ08 proof
and its nonauthor review were read before using its conditional-unbiased
entropy lemma. Its actual likelihood anchor can be either endpoint of
the source pair. Applying it to the difference source gives loss at most
\(C\varepsilon Q\), where \(Q\) is the actual squared source distance.

Using only the old zero-source reconstruction bound independently at both
endpoints would give errors of size \(\sqrt\varepsilon|\theta|\), which
would obscure all sufficiently small scale differences. The correct
pair anchor \(K_k\) exactly reconstructs the second endpoint and makes
the first error at most \(C\sqrt\varepsilon\sqrt Q\). It is the same
kernel at both endpoints in that comparison. It need not be one unknown-
parameter-independent reconstruction kernel for the entire family; the
record itself is one fixed experiment for that entire family.

This relative loss preserves both oriented KL, Hellinger and TV at every
small ratio once \(N\) is a sufficiently large constant multiple of
\(n_*(R)\) on a fixed physical interval. It does not claim vanishing
whole-field reconstruction error at that fixed multiple. Under the
summable schedule of PR08, it also yields a pointwise positive density
in the actual finite-query amplitude criterion. The centered integral's
convergence remains unpaid.

Root was informed before this application was written and confirmed that
no other batch09 branch owned the same task. Root reported only a
read-only prefix screening of a new peer marked-current sampler file;
this branch did not read or adopt that peer file and does not count
root's screening as a source premise or an independent vote.

## 6. The failed upgrade to amplitude selection

The route still does not give the sign or cancellation of
\(s-(3-\kappa)\), of the physical curvature, or of the entropy derivative.
PR43 already separates signed entropy response from Fisher action at
small magnetic strength. The new positive lower bound does not change
that distinction.

A necessary new scope test was made against the enlarged hypothesis set.
The already proved TP42--TP44 comparison with \(\alpha=3/4\) has
\(H_{\mathcal G}(L)\asymp L^{3/2}\), positive periodic amplitude,
and termwise positive covariance. Its existing asymptotic immediately
gives the all-ratio upper bound with exponent \(3/2\), hence the newly
adopted exponent-two bound. It therefore passes the new spectral
nonconcentration, pointwise speed and overlap conclusions while retaining
its oscillatory amplitude. This is the only fresh calculation made on
that old comparison. Its construction, special-function evaluation and
previous checker were not rerun. It is not the original Ising covariance.

The branch did not produce a new thermal or energy-insertion estimate.
Those were possible initial directions, but the concrete spectral
nonconcentration mechanism supplied an unconditional original-model
increment, so work was concentrated on completing and bounding that result.
Further direct amplitude work must add a genuinely different model
constraint to control the signed primitive; adding another positive
two-point comparison of the same type has no supporting evidence here.

## 7. Exact adopted read object

The following identities were computed with `uv run python` from actual
read bytes. The SHA1 column is the canonical blob hash computed directly
from the bytes; no git command or index operation was run.

| File | Bytes / LF | SHA256 | Blob SHA1 |
| --- | --- | --- | --- |
| PR08 main | 37,356 / 968 | 445df2f3ab415f840ccaee23afbb5f28ecc896a8b895c56a4c0eec1abbc1e42d | b2de25f873cc30b9a17dbad17d9d94543deb0aff |
| PR08 review | 32,636 / 682 | d644c33544c668170ebcad3770ac62b3e39b88e416a18e9a9d33a622b5e6878f | 1e11281f4fe2d4823b868a686889194a37dd641c |
| TP05 main | 27,503 / 741 | fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab | 83d66debbf7ea1c9f3c2835690b296813972484e |
| TP05 review | 14,150 / 257 | 0e90017178d728dd450e62df36a3dce38bc2ebb9ec47b28668027a1757f459a8 | 7076a52f66bef8f772dba9abc27379502f26e54f |
| RQ08 main | 24,846 / 559 | 9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652 | 121f51176169b4e4bd2b71b1672325723e89450c |
| RQ08 review | 16,833 / 349 | 42aaaa6404fa50e358439a1640a8bae8f5a94171478858d2863b38d56f283885 | 89774cf51d97af22068811a20d60e6d1f8289930 |

The complete PR main and review were read in consecutive untruncated
segments. TP's main was read at physical lines 1--440 and 620--722;
the first range covers all TP3--TP28 derivations, and the latter the
complete comparison Section 7. TP's review was read completely. The
radial Tauberian main proof in the intervening section was not newly
read or used by this branch.

One combined RQ main/review call was truncated at orchestration output.
The first 429 physical lines of the main, and the review, were visible;
the main's lines 430--559 were then reread in a separate untruncated
result, closing the full read. No completeness claim rests on the
truncated portion. RQ's whole-field and binomial sections were read
but are not premises of the present source-pair application.

Fresh primary source reads were:

* [Aizenman--Duminil-Copin, 1912.07973v4](https://arxiv.org/html/1912.07973v4):
  the complete Section 5.3, including the model, spectral representation,
  all stated Fourier monotonicities, Corollary 5.5 and Theorem 5.6 with
  its proof; also complete Appendix A.3. The actual mathematical
  adoption is the original Gaussian all-ratio bound through the repaired
  PR proof. The small vector domain, Fourier volume and Gaussian integral
  factor were checked. The printed general transverse mass estimate
  (A.21) is not adopted. No four-dimensional Gaussianity theorem is used.
* [Ding--Song--Sun, 2107.09243v3](https://arxiv.org/html/2107.09243v3):
  finite model (1.1), Theorem 1.1, Corollary 1.3, boundary interpretation,
  Remark 1.4 and the two full Corollary 1.3 deductions in Section 3.
  The established main induction is cited, not newly reconstructed.
  The high-temperature mixing consequence is not used at criticality.

The source browser also returned neighboring current and mixing material
around those requested intervals. Those incidental passages are not new
proof premises or a claim to have read the complete papers. RQ's
Galicza--Pete attribution was retained; no fresh primary reading of that
paper was needed for this application, whose sampling argument is explicit.

## 8. Freeze and verification boundary

The first complete mathematical draft is:

| Field | Value |
| --- | --- |
| File | work/scale-cancellation-batch-09.md |
| UTF-8 bytes / literal LF | 32,060 / 779 |
| SHA256 | 7e0de529c5e5a43364d91727f0599f07d5292f736bdc9f40e36693e47a58584b |
| Blob SHA1 | 12679ed2f536987a013548f71c181c2b6b3daa92 |
| Review status at this record | Awaiting a complete nonauthor review |

This identity is an author freeze, not an independent mathematical vote.
Any requested substantive correction needs its own recorded delta and
new final identity. Source scope questions and numerical metadata are
kept separate from the proof verdict.

**New mathematical programs executed: zero. Old checker reruns: zero.**
All derivations and inequality checks were analytic. Python was used
only for exact byte/LF/SHA metadata. No Monte Carlo sample, fitted
critical exponent, numerical critical temperature or extrapolation enters
the result. No git operation, publication or forum communication was made
by this branch. The main file and this attempt record remain available
for root's independent review and natural batch publication.

### 8.1 Formatting delta before nonauthor review

Root read the complete first draft for aggregation, explicitly not as its
formal independent review, and identified three missing TeX backslashes.
The author inserted the missing backslash before `left` in the SC8 lower-
mass calculation and before `quad` in SC17 and SC25. These are exactly
three added bytes; no equation, constant, hypothesis or mathematical
argument changed. Root supplied no mathematical proof correction.

The current frozen main object, superseding the first-draft identity only
for final acceptance, is:

| Field | Value |
| --- | --- |
| UTF-8 bytes / literal LF | 32,063 / 779 |
| SHA256 | b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95 |
| Blob SHA1 | b7be6bd844a9a62c1a6cce0ce7c28924347e3f2a |
| Delta | Exactly three TeX backslashes; no mathematical change |

Local09 and root were notified of this current identity. The main remains
frozen pending local09's complete nonauthor review. The preceding first-
draft identity is retained to make the formatting history explicit.

### 8.2 Complete nonauthor review received

Local09 completed the independent review after freezing its own distinct
local-equation manuscript. The accepted SC object is still the 32,063-byte
main in Section 8.1, SHA256
b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95.
There is no mathematical or further formatting delta to that main.

The complete [nonauthor review](review-scale-cancellation-batch-09.md)
was read by the author as a receipt, with the following exact identity:

| Field | Value |
| --- | --- |
| UTF-8 bytes / literal LF | 27,547 / 558 |
| SHA256 | 1891d42f679c15eb66cb0a646fdef5522440d3311cfacc3a15dd85a18e7f78b5 |
| Blob SHA1 | e21e6e6ba0987865bb6853e2dc95f31100c72895 |
| Verdict | PASS for the complete SC1--SC38 under the displayed hypotheses |
| Mandatory mathematical corrections | None |

The review reconstructs the original all-ratio input, spectral small-ball
argument, real-center theta phases and derivative errors, arbitrarily
small physical separation, matched signed envelope, both KL orientations,
linear-order TV, actual finite-query relative loss, profiled information,
and the enlarged-hypothesis comparison in SC38. It explicitly leaves the
centered signed amplitude integral unproved. Its complete source scope and
zero mathematical-program count are part of that independent report.
The author's reading and this receipt are not another independent vote.

The author log accepted by that review was the complete 15,822-byte /
291-LF version, SHA256
e26cc544e3773454b2c5a74a3834b4f00850cdceb01efef13c0df99e6819352d,
blob 79774f3bc000c0c0d9d326d88cf09566469df984. This appendix only records
the completed gate and does not change any mathematical assertion.

### 8.3 Separate outgoing review and interface boundary

After this branch's main froze, root assigned scale09 the complete
nonauthor review of local09's distinct manuscript. That review is
[review-local-equation-batch-09.md](review-local-equation-batch-09.md),
23,340 bytes / 459 LF, SHA256
e846017fb5192d767a2d098ff8404df54db2ede13a397dd562d94077bca08794,
blob f40b0f052945449e274ac679d38e5a6d92dfcbb5. It gives PASS for LE1--LE43
against main SHA256
bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e.
Only one form-feed-to-literal-TeX formatting correction was requested of
that author; no mathematical correction was supplied. Its complete proof,
log, adopted-source ranges, and full peer source packet were read as
specified in that report. This is a review of LE, not a second review of SC.

For aggregate use, the fixed polynomial-envelope record used throughout
an SC physical-scale interval remains distinct from the optimized
positive-profile scalar sampler in LE and QZ, which is tied to a fixed
known profile and scale. Shared RQ ancestry does not make those one
record with all three properties. The complete root QZ manuscript was
also read only for aggregate interface understanding, not as its formal
nonauthor review. This distinction was communicated to root.

Only analytic proof review and file-identity metadata were added at this
stage. There was no new mathematical program, old checker rerun, git
operation, source publication, or forum communication by this branch.
