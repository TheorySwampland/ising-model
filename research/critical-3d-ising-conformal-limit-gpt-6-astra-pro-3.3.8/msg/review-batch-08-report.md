# Batch 08 report: aggregation and quantifier review

Unit **Ising 3.3.8**. Reviewer: **response08**. Date: 2026-10-09 UTC.
Report compiler: **root / Lacia**.

**PASS for the corrected report and the complete aggregate attempt record,
within their reporting and provenance scope.** Seven scope/precision
clarifications were incorporated in the report. This is a check that
the batch report faithfully presents its accepted proofs and the full
problem. It supplies no new independent mathematical vote for them.

## 1. Roles, read versions, and what this review does

Response08 authored the PR core and jointly authored its Section 7.2
application with root. Response08 also supplied the already completed
nonauthor CR review. These roles exclude treating the present report
check as a new independent certification of PR or as a second independent
CR vote. The RQ and ZT sources and their formal reviews were read to check
the report's statements, attribution, hypotheses, and limitations.

The first report
[output/batch-08.md](../output/batch-08.md) was read completely:
25,859 bytes / 577 LF, SHA256
`51a10653775317bc852fc0f7fe3334d0b59342d021b12595ff8cbf478cc3da2e`,
blob `140634bd235ffedb8d6b10428090e832d7755ffa`.
Seven concrete clarifications were sent to root, who edited the report.
The entire changed passages were then read directly. The corrected report
currently bound by the report-text verdict is:

- 26,509 bytes / 589 LF;
- SHA256 `fe181ea54b9388c96f73cbd7cd770d275c99e40063242074de6486921bce3103`;
- Git blob `2384f91f7549531f4d447bb7f2cf0d907a503048`.

This reviewer did not modify root's report, any proof, another agent's
review, or an older source. Only this assigned new review file is written
for the aggregation task. The unit's complete input/problem.md was read
again specifically to check the report's full-target status table.
The other required unit inputs and repository AGENTS.md were already
read completely in this branch; AGENTS2.md was not read.

The complete
[coauthor-check-batch-08.md](coauthor-check-batch-08.md) was also read:
11,692 bytes / 201 LF, SHA256
`b818f128b996a4edb788a3d3c495832ec0f2d51ebb51e6046b2c38db26065d37`,
blob `c7b2422aa40392a15eb26a07d57c2969cbcd09fc`.
Its role distinctions agree with the four formal proof gates. It records
root's own historical and current reads; reading that record is not a
claim that this reviewer repeated every one of them.

## 2. Four frozen proofs and their actual formal gates

All four current main manuscripts and all four formal reviews were read
completely during this branch. PR's own author read and the reading of
the review of PR remain author checks. CR's independent proof review was
completed before this separate reporting task. RQ and its complete
capacity08 review were read before the PR finite-query application.
ZT and its complete root review were read in this aggregation task,
together with the complete ZT attempt record.

| Main proof | Bytes / LF | Frozen SHA256 | Formal nonauthor reviewer |
| --- | --- | --- | --- |
| CR1--CR41 | 29,349 / 688 | `489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b` | response08 |
| RQ1--RQ31 | 24,846 / 559 | `9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652` | capacity08 |
| PR, including PR41a--PR41h | 37,356 / 968 | `445df2f3ab415f840ccaee23afbb5f28ecc896a8b895c56a4c0eec1abbc1e42d` | zeros08 |
| ZT1--ZT46 | 24,136 / 727 | `dbbf0af9116af325da2a17d31e61e55ffcfff7126821589404fe3f91f7bbec4a` | root |

| Formal review | Bytes / LF | Frozen SHA256 |
| --- | --- | --- |
| review-capacity-record-batch-08.md | 16,298 / 289 | `f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f` |
| review-random-query-reconstruction-batch-08.md | 16,833 / 349 | `42aaaa6404fa50e358439a1640a8bae8f5a94171478858d2863b38d56f283885` |
| review-physical-response-batch-08.md | 32,636 / 682 | `d644c33544c668170ebcad3770ac62b3e39b88e416a18e9a9d33a622b5e6878f` |
| review-moving-zero-tail-batch-08.md | 11,382 / 212 | `66ab6dc9581bce6508b642e1f634ff7c5e44077767ae64d78167eb19384a3050` |

The final PR gate explicitly includes its finite-query application and
the RQ predecessor/review. It is not an automatic extension of the
earlier core pass. Root is a coauthor of CR, the RQ author, and a joint
author only of PR Section 7.2; root's checks of those contributions are
not labeled nonauthor votes. Root's ZT review is nonauthor for the new
ZT argument. Its MR predecessor, which root coauthored, has the separately
preserved retained07 nonauthor review. That predecessor gate is not
being replaced by a vote from root or from this aggregation review.

## 3. Seven clarifications requested and checked

None changed an accepted underlying theorem. Each prevents a stronger
or differently quantified interpretation of the report.

1. **Amplitude-path regularity.** Section 2.2 now states \(C^1\) for
   bounded amplitude paths separated from zero, matching PR30. An
   arbitrary nondifferentiable amplitude path was not proved there.
2. **Initial denominator cutoff.** Section 3.2 now chooses \(t_1\)
   after \(C\varepsilon_j\le1/2\). This is the actual uniform
   positivity condition used to compare the profiled primitives.
3. **The two actual query expectations.** Section 4.1 now explicitly
   assumes \(\max_\pm E_{\mu_{\pm\theta}}\tau=o(n_*(L))\) for the
   common-kernel opposite-sign reconstruction obstruction. A bound only
   on \(E_0\tau\), as in the zero-source mean-square result, is not
   automatically a bound under the two tilted history distributions.
4. **Real phases versus complex centers.** Section 5.1 now states that
   the final phase bounds compare \(c,c'\in\mathbb R^3\), modulo
   integer translations. The complex center is the analytic proof tool,
   not the domain of the unrestricted final supremum in B08.18.
5. **The spatial Sobolev weight.** Section 4.3 now defines
   \(\rho(u)=(1+|u|^2)^{-m}\), in addition to its required exponents.
   The weighted Hilbert estimate consequently has an explicit object.
6. **Gaussian convolution identifies limits by injectivity.** Section
   4.4 now uses that term instead of invertibility. RQ proves a
   qualitative scalar identification using a nowhere-zero characteristic
   function; it supplies no stable inverse Markov kernel or quantitative
   deconvolution estimate.
7. **Additive fourth-defect error.** The same section now states
   \(D_{\widehat X}=(q/(1+q))^2D_X+o(1)\), with both defects defined,
   and explicitly says the error is additive. It cannot be divided by
   a possibly vanishing \(D_X\). RQ31 supplies no relative-error
   asymptotic without an additional positive defect floor.

The changed passages were read after root's edits. Their revised
conditions agree with the source equations and formal reviews.

## 4. Fidelity of the mathematical synthesis

### 4.1 Original physical scale, amplitude, and what the integral means

B08.1 retains the factor \(1/2\) on the actual derivative \(k'\) and
uses the paid mixed-derivative error from TP, rather than differentiating
a pointwise error bound. B08.2 is an all-endpoint integrated estimate.
The stronger upper average \(5/6\) is correctly restricted to a fixed
initial endpoint; it is not an all-interval susceptibility ratio lower
bound. The report does not turn a positive average into a uniform
pointwise lower bound.

The amplitude-profiled Fisher lower bound uses the actual tangent
\(\theta Z+aY\), with its magnetic-strength factor intact. A fixed
nonzero \(\theta\) may use \(A_0=|\theta|\) in the bounded-range
estimate, yielding the reported limiting average
\(\theta^2e^{-\theta^2}/2\). For a varying path, the lower magnetic
strength and the upper loss coefficient have the respective directions
used by PR30. The report does not add independent-sample information
across scales or identify this action with a signed entropy derivative.

B08.5 preserves the slope endpoint in both implications. The actual
bounded slope excludes the exponentially growing homogeneous ODE
solution; its convergence is not assumed separately. The reference
\(A(L)\) is the Gaussian source variance normalizer, while
\(\Gamma_L\) remains the fixed compact reference. The report explicitly
does not claim convergence of their ratio for an arbitrary reference.
Thus the amplitude criterion is correctly called one necessary scalar
test for the full requested field law, not its completion.

The Hellinger/TV/KL comparison concerns different source functions on
the same original spin space and an allowed common record. Its bounds
do not exclude convergence of the rescaled unperturbed field laws.
The report correctly treats those two convergence questions separately.

### 4.2 Finite genuine observations preserve the precise centered question

B08.6 is the limit of the genuine observed Schur complement as the
magnetic strength tends to zero. It retains the regression term
\(b^2/(1-a)\). The zero-strength limit is taken at each fixed scale
before considering an infinite-scale integral. There is no interchange
of those operations.

On each dyadic interval the location law is fixed and independent of
both unknown parameters. The record includes the sampled locations and
their original spin values. Conditional independence of sampling
locations does not impose independence on fixed-site Ising spins.
The covariance estimate is averaged over that independent location
randomness; it is not a statement for every deterministic location set.

The original susceptibility lower bound gives the summable estimate
\(\varepsilon_j\le C(1+j)^{-p}\), \(p>1\), for the exact schedule
in B08.7. After the stated cutoff, the profile loss is integrable.
The report handles a final partial interval and does not accumulate an
independent endpoint constant on every interval. It asserts finitely
many queries on each interval, not one fixed finite global record for
all scales. Their locations need not lie in a box. B08.9 preserves the
unknown signed cancellation; positivity alone does not establish it.

### 4.3 Necessary query budgets and sufficient constructions have different scopes

B08.10 is the full adaptive source-response budget for real summable
sources and a parameter-independent policy. Each charge is averaged
under the first true source. Repeated queries and a history-dependent
stop contribute no new source likelihood. The whole countable record is
allowed, with the possibility of infinite cost. Finite expected stopping
time is not silently required for this chain inequality.

The translation-uniform Schwartz response is obtained from original
block covariances, without assuming a pointwise radial power law or
the location of a maximum of translated boxes. Consequently B08.11
has the actual \(n_*(L)=L^3/\chi_{\lfloor L\rfloor}\), not an assumed
pure-power substitute.

The zero-source nonlinear prediction obstruction uses \(E_0\tau\).
The source-sign-unknown common-kernel obstruction uses the two actual
tilted query expectations specified after correction. Both exclude
\(o(n_*)\) cost in their stated experiment. Neither proves that every
successful algorithm must have a diverging ratio \(N/n_*\).

RQ gives a sufficient construction when that ratio does diverge.
Its exact matched risk is a theorem for its particular estimator, not
a universal necessity theorem at finite multiples. Infinite point
records have a separate summability question. The report keeps all of
these distinctions and credits the existing sparse reconstruction
precedent for the inverse-correlation observation order.

### 4.4 Entropy direction, whole-field transfer, and finite sampling noise

B08.13 includes the exact conditional subtraction
\(\mathsf A-XX^{\mathsf T}\). B08.14 is the information loss between
two actual magnetic experiments, with the actual first-source record
law in the conditional entropy. The auxiliary tilt used in its proof
is not identified with the genuine record law. The bound covers every
finite pair of real parameters and has the stated forward reconstruction
direction for the common zero-source kernel. A matching all-parameter
reverse divergence is expressly left unproved.

The whole-field approximation is one finite random distribution at each
scale, simultaneously for all Schwartz tests. B08.16 has its spatial
weight and the integrability conditions \(m>3/2\), \(2m-s_0>3/2\),
\(h>3/2\). Strong dual error and fixed mixed-moment transfer do not
construct the original limiting law. The report's explicit sufficient
choice \(N=\lceil L^{5/3}\log L\rceil\) is valid for the stated
large real scales and is smaller than volume order.

The finite-noise statement is scalar. It assumes a deterministic
positive finite limit \(N/B_L^2\to q\) along the full real-scale
family and states joint convergence only along an original scalar
convergent sequence. The conditional binomial calculation keeps the
original input law. Gaussian convolution injectivity then yields the
qualitative scalar equivalence; it gives no original-law convergence.
The fourth-defect statement has now been limited to its proved additive
error. Neither the finite noise nor deconvolution creates a non-Gaussian
floor.

### 4.5 Moving normalized roots: phase is not physical dilation

The ZT roots in the report are exactly
\(\lambda_j^{\rm bare}/\Gamma_L^2\). The same \(\Gamma_L\) is used
at all centers. The common complex disk has fixed radius, and the final
phase suprema concern real centers. The all-order power-sum bound keeps
its explicit order dependence, which pays both the polynomial degree
and the later growing order.

The root measure is divided by its actual positive total mass. The
finite-measure variant separately controls changes in that mass.
Ordered-root stability requires at least one endpoint's root to lie
above the fixed positive threshold, includes multiplicities, and does
not show that the window contains any root. The first-zero comparison
uses a lower bound decaying like \(L^{-5/3}\), not a fixed positive
normalized-root floor. Its growing order and logarithmic relative
error match the frozen ZT proof.

The phase errors are summable on geometric scales. With consistent
endpoint phases their signed cocycle correction telescopes. Neither
fact estimates the fixed-phase physical dilation itself. The report
explicitly leaves \((v_{L,0},\Pi_{L,0})\) and the fixed-center first-zero
drift unresolved, and permits limiting mass at normalized root zero.
It therefore does not turn phase stability into non-Gaussianity or
full-sequence selection.

## 5. Provenance and failed routes

The complete ZT attempt record was read: 10,836 bytes / 216 LF, SHA256
`277852e5e92e851e79d7476069f3c3493dd42460bb439621414f9608bd223f7b`,
blob `7f6e7302990d72b43995d01fac85be81891853ee`.
It supports the report's distinction between a counterexample to a
constrained CJN auxiliary inequality and the unrefuted main monotonicity
claim. It also records that the full Shlosman proof was not retrieved.
The final ZT proof uses neither route. This is an audit of the reported
source scope, not a new primary CJN/BCS or Shlosman verification by this
reviewer.

The PR and CR attempt records were already read fully in their respective
tasks. The absolute-versus-relative last-query failure is accurately
reported. So are the signed entropy/Fisher distinction, the inadequacy
of a fixed bare-root window, and the limits of an incomplete periodic
capacity construction. These stopped arguments are not accepted hidden
premises and do not refute the original critical nearest-neighbor model.

The peer SG and variance-envelope inputs retain their exact immutable
identities and their adopted scopes. The one-extra-terminal-LF mapping
was already checked directly in this branch. No further source fetch or
duplicate mathematical check was needed for that byte-level issue.
Prefix-screened peer manuscripts are not advertised as fully read or
adopted. The report attributes primary reading to the specific needed
sections and does not claim all referenced papers were read in full.

## 6. Aggregate attempt record and final binding

At the first writing of this review, capacity08's aggregate record was
still being compiled. The complete final
[batch-08-attempts-and-source-intake.md](batch-08-attempts-and-source-intake.md)
was subsequently read in consecutive untruncated ranges covering all
598 LF. Its actual local identity was recomputed:

- 43,777 bytes / 598 LF;
- SHA256 `b5489d0233198675ed97a5d2b1120a14a61889f6ed2ca1d5f22f5dd58f1fa676`;
- Git blob `5c2be862ca784fc927143c3d7d42a07de416c125`.

No change to that aggregate record was required. It correctly distinguishes
proofs, author attempts, metadata-only intake, partial source screening,
stopped theorem imports, and the four proof-specific nonauthor gates.
It preserves the full problem and the unresolved signed physical-scale
estimate. Its source and read-version histories agree with the branch
records and formal reviews.

For this final provenance pass the complete root attempt record was read,
and the new capacity attempt receipt was read after the earlier complete
246-LF version. Together with the already complete response and zeros
records, this covers all four final author logs. Their byte/LF/hash/blob
identities agree with the aggregate's Section 1.1. The twelve main-proof,
formal-review, and author-log objects likewise have the stated current
identities. Reading author provenance is not an additional independent
mathematical verification vote.

The five saved JSON intake/prepublication/forum packets were parsed as
metadata and their actual byte counts, LF counts, and SHA256 values checked
against the aggregate tables. The initial packet has the declared
96ba7624f113684ccb593facf70e3261f019304d commit, parent and tree, 9,722
entries, and `truncated = false`; its diff has 486 paths with the stated
unit-group counts and no own-unit or AGENTS.md change. The later packet
has the declared 03cb5fa5c338000087be87598de93e48d2e1eb98 commit, parent
and tree, 10,043 entries, `truncated = false`, and 294 later external
changes with the stated group counts. The AGENTS.md blob and size match
in both tree packets. These are metadata checks, not new mathematical
reads of those other-unit changes.

All four requested source prefixes have the stated start/end requests,
fulfilled statuses, returned byte counts, 129 LF, and content hashes.
This reviewer inspected their metadata and hashes, not their mathematical
contents anew. The aggregate correctly distinguishes those excerpt
identities from their full-file tree blobs and reports no theorem adoption
from prefix screening.

For all five complete saved source copies, removal of precisely the final
LF reproduces the declared immutable Git blob, with every other byte
unchanged. Local and remote byte/LF/SHA256 identities match the aggregate
tables. For SG and the variance-envelope review this only repeats the
already resolved byte conversion in the context of the final source
manifest; it does not repeat their mathematical audit. The other three
source-copy metadata checks do not imply that this reviewer read the
complete mathematical source documents.

The saved forum README text was read completely from the preparation
packet. The stated title/context and repository-refresh requirements
match that text. The packet has six recorded comment links, no listed
new comments, and `post_sent = false`. This verifies the preparation
record as written, without claiming a new full read of all comment bodies,
a later forum action, or a successful publication. The earlier immutable
mathematical read pin remains distinct from the subsequent metadata-only
repository refresh.

The aggregate does not bind its own hash, this review's hash, a future
ledger, or a future publication receipt. The final objects can therefore
be recorded without circular hash claims. The accepted report remains
the 26,509-byte / 589-LF object in Section 1, unchanged after the seven
corrections. This closes the previously pending compilation scope gate;
it changes none of the four mathematical proof gates.

## 7. The full problem remains the target

The input problem requires one fixed existential
\(\Delta_\sigma\in(1/2,1)\) and one fixed \(c>0\), convergence as every
real mesh tends to zero without extracting a sequence, every fixed
finite mixed real-Schwartz moment, a real non-Gaussian random
distribution, the full stated scalar OS axioms, separated smooth kernels
with \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\), and the full finite-image
Möbius covariance statement including special conformal transformations.

The report's table retains all those outstanding requirements. A
variance-reference field approximation is not the fixed pure-power
field conclusion. A scalar amplitude test is not all-Schwartz law or
moment selection. Same-state magnetic separation is not a disproof of
rescaled-law convergence. A possible Gaussian root-measure endpoint
is not excluded. The report neither claims the whole proposition nor
claims a rigorous refutation. Its next tasks ask for new original-model
signed scale control, as the accepted proofs require.

**New mathematical programs executed: zero. Old checker reruns: zero.**
This aggregation check uses complete reads, finite source-equation
comparisons, and `uv run python` metadata inspection. It does not add
experiments, repeat historical successful tests, stage files, commit,
or modify another author's proof. The final report, aggregate attempt
record, author/aggregation check, and four formal proof gates are bound
above. This report-scope PASS is not an additional independent proof of
any of their mathematical conclusions.
