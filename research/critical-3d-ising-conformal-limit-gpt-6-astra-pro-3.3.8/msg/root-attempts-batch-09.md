# Root attempt and source record — batch 09

Unit: **Ising 3.3.8**. Author: **root / Lacia**.
Date: 2026-10-09 UTC. This is an author record, not an independent review.

## 1. Continuing objective and workspace boundary

Owner's continuation instruction retains the complete original problem:
the specified critical zero-field free nearest-neighbor Ising state on
\(\mathbb Z^3\), one fixed pure-power normalization and amplitude,
all real meshes and the full sequence, strong-\(\mathcal S'\) field law
and all fixed mixed Schwartz moments, non-Gaussianity, full OS properties,
and the required conformal covariance. No conclusion below settles that
problem or changes the model.

At batch entry the complete actual AGENTS.md, ENTRY.md, input/problem.md
and input/README.md were read. AGENTS2.md was not read.
The previous published receipt/local HEAD was
16c11c8d1c9c36becb93a29e6839d75b8e5d2c3e; local branch was ising-3.3.8
and the initial working tree was clean. The first batch clock receipt
was 2026-10-09 07:27:28 UTC.

Initial remote main was 2b63a3ed6ada2947a7ee7d42574695effad34a52,
parent 601aac3804579cd5739063b1ae66197deb2ac26f,
tree 84d89f9b36e9ae0ede0fcbf7d26d4c336d692e8d.
The complete recursive tree had 10,929 entries and was not truncated.
Compared with the batch-08 receipt tree, 756 non-tree paths changed:
630 in unit 3.3.3, 41 in 3.3.4, 13 in 3.3.5, 48 in 3.3.6, and 24
in 3.3.9. There were zero changes in this unit or AGENTS.md.
This is an intake snapshot, not a claim that the remote remains fixed.
A fresh complete-tree check is required for publication.

All research edits are confined to this unit. Other unit files are
read-only sources. No reset, clean, force push or broad staging is used;
concurrent working-tree changes remain owned by their author.

The Personal Context skill and its full capability guidance were read
as a continuity applicability check. The visible context and repository
already supplied the needed continuation state, so no personal-context
search was performed. The stale memory label for a different unit did
not change the explicit active unit.

## 2. Team and authorship

Three independent branches were assigned after the full input check.

* scale09: an original pointwise scale estimate beyond PR08's integral
  speed lower bound; files scale-cancellation-batch-09 and its author log.
* zero09: genuine physical-width motion of the critical root tail at
  fixed real center, without CJN's unpaid auxiliary step or an
  unretrieved all-order Ursell-sign assertion.
* local09: a local DLR/equation-of-motion route, with source deduplication
  before making any novelty statement.

Root independently developed the fixed-count query/Jensen interface.
The assigned branches reported their mathematical mechanisms directly.
Root sent task scope, source-screening scope, publication boundary and
review instructions. No proof derivation was supplied to the three
original branches during their author phase. Private reconstruction of
the pointwise spectral candidate was not sent as an independent
confirmation.

The planned nonauthor review cycle is zero09 -> root's query-zero;
root -> zero09's root-dilation; local09 -> scale09's scale-cancellation;
scale09 -> local09's local-equation. A proof author's own log, another
author's coincident reconstruction, and a summary check are not counted
as these formal reviews. Any substantive later repair must be recorded
with the revised byte identity and the reviewer delta.

## 3. Root route: finite-count Lee–Yang preservation

The starting exact identity was RQ08's conditional binomial law:
given \(X=\sum a_x\sigma_x\), a positive-source importance sampler has
independent queried signs of conditional mean \(X/B\), although repeated
locations always return the same original spin. Thus
\[
 F_N(z)=E[\cosh(Bz/N)+(X/B)\sinh(Bz/N)]^N.
\]
This is an actual observable of the original configuration, not a new
Ising system or a tilt by an estimated field.

The independent algebraic candidate was
\[
 F_N(z)=\cosh(Bz/N)^N
       \mathcal J_N(F;\tanh(Bz/N)/B).
\]
The classical Jensen hyperbolicity theorem makes the polynomial factor
nonzero off the imaginary axis, since \(\tanh\) preserves the sign of
the real part. This mechanism was checked against primary sources
before being adopted and is attributed to Jensen–Pólya–Schur theory.
No priority claim is made for that theorem.

A self-contained specialized proof was then written using the reviewed
product \(F(it)=\prod_j(1-\lambda_jt^2)\), finite partial products,
the elementary real-root preservation of \(D-r\), and
\(F(iD)x^N=x^N\mathcal J_N(F(i\cdot);1/x)\).
The constant coefficient and even/odd degree-loss cases were retained.
A bounded symmetric entire-law argument supplies the query product
without a quadratic exponential; it does not presume that the query
statistic is itself a ferromagnetic Ising magnetization.

The actual new original-query estimates are QZ9 and QZ14–15.
For \(N\ge c_0B^2\), a conditional logarithmic expansion gives
\[
 \sup_{|z|\le A}|F_N(z)-e^{(B^2/N)z^2/2}F(z)|\le C_{A,c_0}/N.
\]
The pointwise expansion is not assumed uniformly tiny for every
configuration. Its remainder is bounded by
\(C(1+|X|+X^2)/N\), uniformly bounded because \(|X|\le B\), and its
expectation after \(e^{A|X|}\) is paid by original Gaussian domination.

On a common zero-free disk, this gives every root power-sum error with
its explicit exponential cost in the order. The already reviewed
ZT24–27 approximation lemma then yields the complete variance-weighted
root-measure estimate, paying the exact mass difference
\(-1/(2N)\). This retains the known atom \((B^2/2N)\delta_0\);
it does not silently equate two unequal-mass finite measures.

At \(N/B^2\to q\in(0,\infty)\), the normalized query root limit is
\((q\Pi+\delta_0)/(q+1)\). Any original atom already present at zero
is retained separately. This adds a quantitative complex-zero interface
to RQ08's Gaussian-noise law and fourth-cumulant calculation.

## 4. Root failure and rejected strengthening

**Poissonization.** The plausible replacement of the fixed count by
an independent Poisson count fails for global Lee–Yang geometry.
The exact original-query transform is
\[
 F_{\rm P}(z)=e^{N(\cosh(Bz/N)-1)}
             F((N/B)\sinh(Bz/N)).
\]
Every sufficiently high original imaginary zero \(i\alpha\) with
\(\alpha>N/B\) has a preimage
\((N/B)(\operatorname{arcosh}(\alpha B/N)+i\pi/2)\)
with positive real part. Such original zeros exist unboundedly:
the bounded-law paired product has no quadratic exponential, and a
finite product would be a polynomial, inconsistent with all positive
even moments of nonzero \(X\). This is an exact failure in an
observation of the original model, not a counterexample to the
original Ising Lee–Yang theorem.

**First root near zero.** The logarithmic complete-measure error cannot
be divided by the only known lower floor
\(\lambda_{\max}\ge1/(4B^2)\). No unconditional relative first-root
estimate is claimed at the critical sparse budget. Ordered-root
matching is stated only in a fixed positive window with multiplicity.

**Physical-scale cancellation.** Query counts and spatial widths are
different parameters. The corrected root measures at two query counts
approximate the same original measure, but this pays no spatial
drift, no non-Gaussian mass floor and no centered amplitude primitive.
The new estimate is not described as a proof of physical-scale
uniqueness.

**Full field.** Positivity of one scalar source is essential to the
Jensen representation used here. No multivariate Lee–Yang property is
claimed for RQ08's whole-Schwartz field sampler, which uses one
different importance distribution for signed test functions.

**Root-count monotonicity in N.** No monotonicity of individual query
zeros in the count is asserted. Classical polynomial interlacing alone
would require checking the change of normalization and the nonlinear
tanh map; the present proof needs neither claim. This possible
extension was not promoted without evidence.

## 5. Primary source scope

The initial search was exploratory, and nonprimary snippets were not
adopted. The used primary sources were opened directly.

1. Cormac O'Sullivan, *Zeros of Jensen polynomials and asymptotics for
   the Riemann xi function*, author PDF at
   https://fsw01.bcc.cuny.edu/cormac.osullivan/Research/xi-revised.pdf .
   Actual adopted reading: Section 3.1 definitions, Theorem 3.1 and
   its complete displayed proof; retrieval zero-based PDF pages 4–5,
   text lines 464–570. This includes the differential-operator
   \(D-r\) argument, coefficient convergence and reversed Jensen
   polynomial. The paper's Riemann-xi asymptotic theorems are not used.
2. Dimitar K. Dimitrov, *Lee–Yang measures and wave functions*,
   arXiv:1311.0596v1, 4 November 2013:
   https://arxiv.org/pdf/1311.0596 .
   Actual adopted reading: Section 3.1, definitions and Lemma 1
   (text 561–633), and the moment/Jensen identities at the start
   of Section 3.3 (737–812). The introduction and main-result
   hypotheses were also read to distinguish the infinite-support
   orthogonal-polynomial requirement from the elementary Jensen
   application. No Wronskian characterization, multiaffine lift
   theorem or infinite-support conclusion is adopted.
3. Galicza–Pete, arXiv:2406.09232v2, remains the already credited
   antecedent for inverse-correlation random-sampling order from
   RQ08. It is not relabeled as this batch's discovery.

The links, exact adopted scope and retrieval-response identities for
the first two are retained in input/batch-09-primary-reading.json.
This is a metadata-only receipt; full retrieved text remains private
working material and is not republished. No full-PDF archive or claim
to have read the two papers in their entirety is made.

## 6. Relevant repository screening, without theorem adoption

At the fixed initial pin 2b63a3ed6ada2947a7ee7d42574695effad34a52,
root requested lines 1–160 of two potentially overlapping new files.

* Unit 3.3.4, work/pd-gaussian-scale-supplement-batch33.md,
  full remote blob cb77d68f73d4dc5a97e19ad31ab128d55246f64c,
  full size 11,476 B. Returned prefix: 9,879 B / 159 LF,
  raw-prefix blob aa30ab5c2f855c91de381884296aaa16d745790a.
  Scope: original Gaussian marked-current seed, pair augmentation
  and its covariance-normalized implementation probability.
  It does not supply the pointwise Gaussian spectral speed estimate
  being developed in scale09. Only a prefix screening is claimed.
* Unit 3.3.3, work/gaussian-spatial-tails-of-original-query-occupation.md,
  full blob 21cbd53b14cf31563d1f36c97474b14ccdd37648,
  full size 15,765 B. Returned prefix: 13,940 B / 159 LF,
  raw-prefix blob 0abac5be36717798703823a5e0557e3cd9614763.
  Scope: weighted spatial occupation/tails of the original current
  query, and its still-unpaid high-core remainder. This is a
  different record from the independent-location magnetic sampler.
  The large initial combined display was truncated; the remaining
  returned prefix was subsequently read from the saved result.
  The unreturned tail is not claimed read.

Neither file is adopted as a theorem premise in QZ09. Both raw prefix
receipts, requested ranges, complete-tree identities and the
prefix/full-file distinction were saved for the batch source ledger.
A complete-tree filename filter for Jensen, Poisson, binomial and
query-zero combinations returned no path. This narrow metadata check
is not evidence that no equivalent mathematics exists in other units.

local09 separately reported that its initial local residual coercivity
and white-noise limit candidates already appear in unit 3.3.2, and
read corresponding source manuscripts before changing direction.
Those actual source readings and their full pins belong to local09's
author log; root does not claim to have read them at this point.

## 7. Frozen antecedent identity and review handoff

The previous manuscript and review files remain unchanged.

| Dependency | Bytes / LF | SHA-256 |
| --- | --- | --- |
| RQ08 manuscript | 24,846 / 559 | 9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652 |
| RQ08 formal review | 16,833 / 349 | 42aaaa6404fa50e358439a1640a8bae8f5a94171478858d2863b38d56f283885 |
| MR07 manuscript | 36,456 / 858 | b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3 |
| MR07 formal review | 23,923 / 507 | b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21 |
| ZT08 manuscript | 24,136 / 727 | dbbf0af9116af325da2a17d31e61e55ffcfff7126821589404fe3f91f7bbec4a |
| ZT08 formal review | 11,382 / 212 | 66ab6dc9581bce6508b642e1f634ff7c5e44077767ae64d78167eb19384a3050 |

They were complete read/reviewed dependencies in the continuing research.
This batch reread the used RQ sampler section, MR1–14, and ZT17–31.
No claim of an additional whole-manuscript reread of every old source
in this batch is made.

Initial frozen QZ09 author manuscript:
work/query-zero-batch-09.md, 18,597 B / 449 LF,
SHA-256 9c85c4768cefe9b59e6d29bcb1b9e351e8c2aca0711380a38c878cd2af4eb75a,
Git blob 415398387663ae4c7590a7bc5ee5c0d56659be56.
zero09 was assigned the full nonauthor review and its exact dependency
scope. The eventual formal review and any revised identity supersede
this author-phase status.

No new mathematical program or numerical experiment was run for QZ09,
and no old mathematical verification script was rerun. File byte/hash
checks, source retrieval receipts and later publication checks are
provenance operations, not independent mathematical evidence.

## 8. Complete nonauthor review, actual correction, and final QZ object

zero09 completed the whole nonauthor review and asked for one scope
correction in the physical-scale application. An arbitrary nonnegative
compact smooth profile can miss every lattice point at a particular
small real scale, so the initial assertion of nondegeneracy for every
L >= 2 did not follow from that description alone. Root checked the
actual fixed reference convention in amplitude-mechanism.md Section 4,
lines 185–208: the unit's chosen psi is at least one on the unit cube.
The manuscript now explicitly uses that same reference profile. The
abstract scalar theorem and all estimates are unchanged. Comparison
constants on the remaining compact initial scale interval are absorbed
using this nondegeneracy.

Final QZ09 accepted manuscript: 18,718 B / 451 LF,
SHA256 d557df5786f9c097eb7af28a15bdd5389e5d278fdbe9feece2cc812de958b909,
Git blob 044bf913d7da7efe31a1dfdc7714e93795da2da9.
The delta from the initial freeze is +121 B / +2 LF.

The complete 400-LF formal review was read by root:
msg/review-query-zero-batch-09.md, 19,136 B,
SHA256 614b8fc0d82c7353295cee2eb39c69ec027ec27ba7a09a4cb5a64f71cf771dc9,
Git blob 2e4b039e98112fdf979b0aa4e9269ee7ffe6fe24. PASS binds the final
QZ manuscript above. In particular the remote-primary retrieval limits,
odd-degree Jensen endpoint, common zero-free disk, finite-measure mass
correction and critical-root caveat remain explicit.

## 9. Root's separate RD review and aggregation boundary

Root did not contribute the RD proof before its freeze. The complete
785-LF RD manuscript and author log were read and its new arguments
independently reconstructed, including stable-polynomial collision
multiplicity, all-index source order, the absolute-envelope root budget,
the full positive Stieltjes derivative sum, and the source-velocity
resolvent. The formal review is
msg/review-root-dilation-batch-09.md, 18,221 B / 389 LF,
SHA256 5053bf0bf894caa57e5e048264e131994f3558f78069cdba91af3b39932b1b75,
Git blob bc48f5e1c15d897be3bf3247added25709b2ebab.
It binds work/root-dilation-batch-09.md, 30,180 B / 785 LF,
SHA256 08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582,
Git blob 848916f16eb5b3327a2efb78b4341c4bca61eaa9.

That review includes fresh relevant primary Ruelle reading, the actual
MR/CR predecessor scopes and their complete formal reviews. Because
the source OCR drops some minus signs, root separately reconstructed
the required unit-disk edge and Asano contraction special case rather
than attributing an unread sign to the source. Requested screenshot
responses contained text placeholders only; no visual PDF review is
claimed. Full details and exact reading objects are in the review.

Root also read the complete final SC and LE manuscripts for integration.
Three missing TeX backslashes in SC8/SC17/SC25 were reported to scale09
and repaired by the author, a pure formatting +3 B delta. The LE38
control-character correction was discovered in scale09's separate
formal review; root did not count this integration as a second
independent gate. The two full new formal SC and LE reviews were read
after freeze. Their first combined orchestration output was truncated;
both complete stored outputs were then displayed separately without
truncation. The final accepted reviews have SHA256 respectively
1891d42f679c15eb66cb0a646fdef5522440d3311cfacc3a15dd85a18e7f78b5
and e846017fb5192d767a2d098ff8404df54db2ede13a397dd562d94077bca08794.

The aggregate explicitly distinguishes one polynomial location law
shared over an unknown scale interval (SC and the LE-A bound), the
whole-field RQ record with a diverging query multiplier, and the
optimized positive-source law at a fixed known scale (QZ and LE-B).
No single unknown-scale record is claimed to have all three branches'
properties. On the fixed compact reference source the QZ and LE-B
scalar observations do coincide, so their respective statements can be
combined with the stated subsequence and weak-score limits.

No fresh mathematical program was added during review or aggregation.
All old files and every other unit remain unchanged. New author logs
can append receipt metadata without changing their reviewed mathematical
objects; such receipts do not create another independent review.

