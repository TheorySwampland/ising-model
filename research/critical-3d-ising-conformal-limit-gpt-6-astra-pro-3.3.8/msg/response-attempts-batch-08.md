# Physical response branch: attempts and source scope, batch 08

Unit **Ising 3.3.8**. Author: **response08**. Date: 2026-10-09 UTC.
This is the branch log for [physical-response-batch-08.md](../work/physical-response-batch-08.md).
It records author work, not a nonauthor review. No git staging or publication
was performed by this branch. Root assigns the separate proof review.

## 1. Task, original model, and current result

The assigned task was to seek a new actual-model estimate for physical source
motion of the true retained magnetic experiment, initially prioritizing a
fixed pure-power normalization and full-sequence uniqueness. The repository
AGENTS.md, own ENTRY.md, input/problem.md and input/README.md were read
completely; AGENTS2.md was not read. The state throughout is the prescribed
critical free, zero-field, unit nearest-neighbor state on \(\mathbb Z^3\).
No alternate critical boundary state or independent free-block law is used.

The present new output is an analytic physical-information theorem, with
several linked parts:

* PR13--PR16: the actual self-variance-normalized Gaussian source has
  \(E(DY_L)^2=3-k_g+\frac12Dk_g+O(e^{-cL^2})\), and its integral over
  every logarithmic interval is bounded below by half that interval's
  length minus a fixed constant. The \(k_g\) endpoint term is retained.
* PR17--PR22: a spin-flip double-copy identity gives a magnetic covariance
  **lower** matrix. The true physical Fisher information remains positive
  after minimizing over all magnetic-amplitude tangents.
* PR24--PR30: RE's actual conditional record, with its mixture term and one
  fixed observation on each interval, preserves this lower action with a
  summable error. Arbitrary amplitude paths bounded away from zero retain
  a linearly divergent physical Fisher action.
* PR31--PR37: the credited original Gaussian overlap bound becomes a lower
  bound for genuine magnetic experiments in KL and Hellinger distance.
  A common zero-field reconstruction kernel transfers it to a finite
  actual predictor record, giving TV as well. An amplitude adjustment at
  the other endpoint cannot remove that separation.
* PR38--PR41: fixed Gaussian-source amplitude is equivalent to convergence
  of the centered scale-speed primitive, without an added convergence
  assumption on \(k_g\). The converse uses the bounded-slope solution of
  a scalar differential equation. The primitive's convergence is unpaid.
* PR41a--PR41d: the genuine retained experiment's zero-source profiled scale
  information equals \(s-d-b^2/(1-a)\). The exact regression correction
  is included, and the loss is at most \(d/(1-a)\le Cq\). A summable
  schedule therefore lets this actual observed quantity replace \(s\) in
  the amplitude equivalence, with no exchange of a zero-source limit and
  the infinite scale integral.
* PR41e--PR41h: root proposed applying RQ's finite-query residual matrix
  bound to this exact zero-source bridge. On each dyadic physical interval,
  \(N_j=\lceil R_j^{5/3}(1+j)^p\rceil\), \(p>1\), gives a summable
  error with finitely many queries and \(N_j=o(R_j^3)\). The location law
  is fixed across the interval and independent of the unknown scale and
  magnetic amplitude. The actual finite-record Fisher primitive has the
  same amplitude equivalence. This application is joint work with root;
  the independent PR core and adopted RQ theorem retain their own authors.

The same-spin source experiments do not have to converge in these distances
for the unperturbed field laws to converge. The result is a precise failed
route and a retained-response lower estimate, not a disproof of the question.
The original non-Gaussian conformal limit remains unresolved.

## 2. Candidate directions and why the chosen estimate changed

The first candidate was to strengthen HG's harmonic-source comparison into
a true physical-scale contraction. The existing RE/HG proofs were read
before selecting a new claim. They preserve a source experiment after an
observation; they do not compare its physical dilation to itself. A global
Laplace bound for a harmonic residual also does not give an arbitrary-field
upper Loewner covariance inequality. No such upgrade is adopted.

A direct signed entropy route was inspected against the existing PF/MD
formulas. The absolute Fisher action controls a quadratic norm, whereas the
actual entropy derivative uses a signed covariance with the normalized
source. Exact variance normalization cancels that covariance at zero field.
The manuscript now records the original-model small-source comparison
\(H'=O_t(\theta^4)\), while profiled physical Fisher is
\(\theta^2E(DY_L)^2+O_t(\theta^4)\). Thus identifying their signs or lower
bounds would be unjustified. No new bound on the long-time signed entropy
cancellation was found.

A weaker first decorrelation estimate used only the absolute upper
susceptibility bound and the \(4/3\) lower bound. Keeping the broad-source
susceptibility paired with its own variance improves that elementary route
to a bound of the form \(C L^{5/6}M^{-1/2}\). It would separate polynomially
distant scales, but it is inferior to an available actual-model all-ratio
estimate. The ancestry table in own uniqueness-mechanism.md pointed to the
peer sequence-scale-germ.md. Root fetched that exact file, and this branch
read its full content before adopting its stronger SG3 input. Zero-field
decorrelation is consequently not presented as this batch's discovery.

The covariance at two Gaussian widths was then differentiated only at the
diagonal, where the existing TP mixed derivative error is actually proved.
This produced PR13. The midpoint/relative-width calculation gives the
coefficient \(\frac12 k_g'\), not a discarded curvature term. Its boundary
contribution is uniformly bounded, and the all-ratio source variance bound
pays the logarithmic lower action in PR15.

Finally, instead of asking the true experiment to contract, the double-copy
lower comparison was applied to both the source and its physical tangent.
Their zero-field orthogonality survives as a lower matrix at a finite
magnetic strength. Profiling the magnetic tangent then leaves the entire
scale-speed lower bound. This is the main new actual-model mechanism in
the branch.

## 3. Source inputs and actual reading depth

Own-unit files were read from the shared local checkout at the inherited
published state. Metadata were inspected with `uv run python`; these are
file-identity calculations, not mathematical tests.

| File | Actual reading and adopted scope | SHA256 |
| --- | --- | --- |
| work/retained-magnetic-experiment-batch-07.md | Complete, 957 LF. Adopt RE1--RE25, RE27--RE36 conditional source/Fisher machinery as used; RE40--RE46 not needed. | 37af5c24abbc5ee1f556bdd8b2fa4d78b582ded9e8e569ff6e369694ebfa08d8 |
| msg/review-retained-magnetic-experiment-batch-07.md | Complete, 516 LF, with initial output truncation resolved by separate header and overlapping section reads. Its original-law, mixture, common-kernel and source-derivative checks were inspected. | f877dc16023c671c3a36082dc014e4d7ac609aaffda22bff23d84fc74f62b4ea |
| work/harmonic-grid-response-batch-07.md | Complete, 757 LF; initial combined output truncation resolved by separate reads. Context for distinguishing same-source reconstruction from physical scale motion; no new HG theorem is needed. | 59300521032efda1724b86deb014a53e0814d13968abc3a29ba15ed34766bb61 |
| work/two-point-scale-response-batch-05.md | Sections 1--4 through TP28; the immediately following TP29--TP30 conditional illustration was also read. Adopt positive Gaussian radius bounds, bounded slope/curvature, and two-width covariance with controlled diagonal jets. No radial amplitude theorem or comparison field is adopted. | fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab |
| msg/review-two-point-scale-response-batch-05.md | Through Section 3 in full, plus the start of Section 4. This covers every adopted TP2--TP28 result and explicitly limits the unequal-width derivative claim to a bounded ratio. | 0e90017178d728dd450e62df36a3dce38bc2ebb9ec47b28668027a1757f459a8 |
| work/uniqueness-mechanism.md | Preamble and matrix input; late Section 6 through source table. Used to discover credited peer work and retain the upper-matrix caveat, not to adopt its sixth-order theorem. | Not assigned a fresh complete read |
| work/block-mechanism.md | Section 7.2 and neighboring source/scope discussion. Its independent-spin illustration is prior context only; the new PR lower bounds concern the original critical state. | Not assigned a fresh complete read |

The normalization and susceptibility lower bound are inherited reviewed
inputs of RE22. Their full old ancestor chain was not reread or tested again.
The present draft states explicitly which results would need that stronger
input (the anchored upper \(5/6\) in PR16 and explicit record schedule), as
opposed to the main all-interval lower Fisher action.

### Equal peer sources at one immutable commit

Root's batch08 intake was
`96ba7624f113684ccb593facf70e3261f019304d`. Root reported the unchanged own
unit and repository rules and preserved other units. This branch adopted
only the following checked content from that immutable peer state:

| Peer file | Immutable blob | Actual use |
| --- | --- | --- |
| Ising 3.3.2, work/sequence-scale-germ.md | dd9c09ba93a021e22f8db686d06c747068ec2876 | Complete text read. SG14 and its source note led to the primary theorem; SG3/§3 Gaussian overlap mechanism is credited and reproduced in the current width convention. The log-average concentration, exact germ recovery, and other conclusions are not new premises. |
| Ising 3.3.2, work/review-variance-density-envelope.md | 6b4be6a806115ad2a5baec4053527144ee73ea52 | Complete text fetched and read; only §3's fixed-small-domain Fourier repair is adopted. The recurrence and memory arguments are not adopted. |

During the nonauthor review, zeros08 noticed that each temporary local
reading copy had one additional terminal LF. A metadata-only exact check
confirmed that deleting that single final byte, without any other text
change, gives the two immutable Git blob identities above. The actual
local SG copy was 28,761 bytes / 568 LF, SHA256
`06ea5bb57650bf5041360dd5c69a280da88aa6d305f4f3fa3cc140c5c58a84b1`;
its remote text is 28,760 bytes / 567 LF, SHA256
`d217fb10cd9da018be7db157e9c38117e4fe6f712b4819405e622b9850914c8a`.
The actual local variance-envelope review copy was 16,372 bytes / 254 LF,
SHA256 `1d0e55ab344de23020d0a5fc5f6f6a21a849448fc22a5d5a7f34f22fe78b42e4`;
its remote text is 16,371 bytes / 253 LF, SHA256
`e34422b6d49b1fb63927f22433711346ecc5d5f480f60e8412413c4507d0498b`.
No peer file was edited, fetched again, or mathematically re-audited
merely for this terminal-newline discrepancy.

Root supplied only contextual prefixes of two other current peer notes:
3.3.3 common-prefix-core-response-capture.md and 3.3.4
pivotal-amplitude-and-survivor-payment-batch31.md. This branch did not read
their complete proofs and adopts no theorem from them. No unit's source
summary or verdict is treated as a substitute for the adopted proof.

### Fresh primary checks

The primary [Aizenman--Duminil-Copin 1912.07973v4 HTML](https://arxiv.org/html/1912.07973v4)
and [PDF](https://arxiv.org/pdf/1912.07973v4) were successfully retrieved.
The actual detailed mathematical read was the HTML's whole §5.3 from its
spectral representation through the full sliding theorem proof and the
adjacent infrared consequence, and the entire Appendix A.3. The finite
nearest-neighbor, \(d>2\), subcritical and critical-passage scopes were
checked. The long four-dimensional random-current proof was not read or
adopted.

Two source issues are kept explicit. Printed (5.35) omits the Fourier-volume
conversion, and the original displayed integration cube can let an axial
argument exit its justified domain. The peer's §3 correction resolves both:
cut to \([-\pi b/(12a),\pi b/(12a)]^3\), retain the additive Gaussian
integral of order \(b^{-3}\), then restore both volume prefactors. This
branch independently recalculated those steps in PR7--PR9. The proof only
needs Gaussian susceptibility, so it does not add an uninspected MMS
comparison to obtain PR6.

The correct transverse spectral mass is the quadratic covariance in the
primary (5.16). The general unit-mass bound in printed (A.21) is not adopted.
The positivity representation, finite transfer matrix construction and the
Fourier monotonicity statements are the relevant paid inputs. PR9 passes
the subcritical Gaussian estimate to the prescribed critical free state
directly by the finite-box suprema, without invoking a new continuity rate.

The primary [Ding--Song--Sun 2107.09243v3 HTML](https://arxiv.org/html/2107.09243v3)
was successfully retrieved. Model (1.1), Theorem 1.1, Corollary 1.3, the
boundary interpretation, Remark 1.4, and both displayed deductions of
Corollary 1.3 in §3 were read. This is the established arbitrary-real-field
entrywise covariance theorem. Its full two-variable induction was not
reproved, and its high-temperature mixing consequences are not used at
criticality. The original-state source and conditional-cell passages are
also covered by the complete RE proof and review.

A short exploratory search concerned Gaussian domination at nonzero fields
and dilation-source response. It returned general infrared discussions,
gradient models and other-dimensional material. No search snippet,
unread theorem, comparison Gaussian field or high-temperature result was
inserted into PR's proof.

## 4. Exact checks, unproved claims, and handoff

The analytic self-checks included the following concrete points, rather
than a rerun of old successful checkers:

* With \(u=(t+v)/2,d=t-v\), the operator is
  \(\partial_t\partial_v=\frac14\partial_u^2-\partial_d^2\). Applying it
  to the exact two-width covariance gives \(3-k+\frac12k'\).
* The source-vector lower covariance is proved direction by direction from
  odd observables and simultaneous spin flip; it does not assume positive
  correlations of the signed tangent.
* Profiling is an infimum over the true amplitude score. After retention,
  its amplitude diagonal stays positive when the explicit loss budget is
  small, and no inverse of a singular loss matrix is needed.
* The Hellinger midpoint coefficient is \(1/8\), oriented KL coefficient
  \(1/2\), and reverse reconstruction gives Hellinger error at most half
  the square root of the source budget. TV is bounded below from Hellinger,
  not from a reversed Pinsker inequality.
* The amplitude converse retains its endpoint derivative. Bounded actual
  slope excludes the unstable exponential homogeneous solution and yields
  PR41; slope convergence is then proved rather than assumed.

During author formatting review, PR27's box was moved outside its aligned
equations to avoid an alignment marker inside a scalar box. No mathematical
formula or parameter range changed in that formatting correction.

After the initial 28,964-byte / 776-LF freeze (SHA256
`035b3f5993fb2d4f26ff9592731cad8423e5ef2b12ccf0fe43db727c846be148`),
the exact observed zero-source Schur-complement calculation was added as
Section 7.1, PR41a--PR41d. Root and the assigned reviewer zeros08 were told
before the edit. Existing PR1--PR43 statements were not altered; the new
section adds the actual-record amplitude bridge and the source/scope log
records it. This is an author addition requiring the same complete
nonauthor review, not an extra independent verification vote.

After the 31,608-byte / 845-LF freeze, SHA256
`485d6f8f7a82e10fef30ce873c30f858f103b28740fb5338e3479bfa242de98d`,
Section 7.2 added the finite-query application PR41e--PR41h. Root supplied
that interface and schedule, so this section is credited as joint work.
The complete final RQ proof and complete independent capacity08 review
were read before adopting RQ14 and RQ22--RQ26. Their frozen identities
are recorded in the main manuscript. Zeros08 was told the intended delta
before the edit and is assigned to review it in addition to the PR core.
The old Section 7.2 became 7.3. The only edit to an old displayed PR1--PR43
formula removed an accidental comma in the exponent of PR3, as requested
by the reviewer; it changes no mathematical quantity.

### Separate assigned nonauthor work

Root additionally assigned this branch a full independent review of
capacity08 and root's joint CR08 query-budget proof. That manuscript and
its attempt record were read completely; all new pinning, countable
entropy/Fisher, block-convolution, nonlinear prediction, common-kernel
testing, and real-source derivative arguments were reconstructed.
The complete SP07 proof and nonauthor review, and the complete HG07
nonauthor review, were read for CR41. The resulting independent PASS is
in [review-capacity-record-batch-08.md](review-capacity-record-batch-08.md),
bound to CR SHA256
`489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b`.
This new review file is explicitly assigned writable scope; no other
agent's manuscript or older review was changed. CR is not a premise of
the PR mathematics.

The fresh Galicza--Pete primary attribution read for that review covered
Definitions 1.1--1.4, the complete Lemma 3.1 and Proposition 3.2 proofs,
the susceptibility identity, and Corollary 3.3 with its proof, in version
2 of arXiv:2406.09232. The versioned PDF request failed; the unversioned
PDF returned v2, 20 June 2025, and the version-2 HTML succeeded. No later
unread FK theorem was adopted. This reading also verifies RQ's stated
sparse reconstruction antecedent; its direct proof, not a priority claim,
is the input to the finite-query PR application.

No estimate forcing the centered PR38 primitive to converge was obtained.
No persistent non-Gaussian defect, pure-power amplitude, unique field law,
OS completion, smooth separated kernel or special conformal Ward identity
is claimed. The most direct unresolved estimate is a **signed** control of
the original law/normalizer response after the nonzero profiled physical
response has been distinguished from it.

**New mathematical programs executed: zero. Old checker reruns: zero.**
Python was used only through `uv run python` for file metadata. No simulation,
finite graph enumeration, numerical exponent fit or symbolic checker is
offered as evidence. All concurrent files remain untouched.

### Final nonauthor acceptance

Zeros08's complete formal
[review-physical-response-batch-08.md](review-physical-response-batch-08.md)
was read in full after its final freeze: 32,636 bytes / 682 LF, SHA256
`d644c33544c668170ebcad3770ac62b3e39b88e416a18e9a9d33a622b5e6878f`,
blob `1e11281f4fe2d4823b868a686889194a37dd641c`.
Its final **PASS** binds the complete PR manuscript, including the root
joint application in Section 7.2: 37,356 bytes / 968 LF, SHA256
`445df2f3ab415f840ccaee23afbb5f28ecc896a8b895c56a4c0eec1abbc1e42d`,
blob `b2de25f873cc30b9a17dbad17d9d94543deb0aff`.
The reviewer independently checked the core source dependencies, all new
physical and statistical steps, and the finite-query delta with the full
RQ proof and its complete separate nonauthor review. No mathematical
correction was requested. The PR3 comma was the sole author-text
typographical correction. Reading this acceptance as an author is not
another independent verification vote, and the accepted proof remains
unchanged after this receipt.

The separately assigned CR08 review is complete and passed its frozen
object. Root coordinates the natural batch commit; this branch performed
no staging, commit, or publication and preserves all concurrent changes.
