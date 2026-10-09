# Batch 09 author scope checks and review roles

Unit **Ising 3.3.8**. Date: 2026-10-09 UTC. Compiled by root / Lacia.

This record distinguishes original authorship, complete nonauthor proof
review, and later report scope checking. Author acknowledgments and the
aggregate report review do not add independent votes to the four proofs.

## 1. Original proofs and formal review cycle

| Main proof | Original author | Complete nonauthor review | Final main SHA256 |
| --- | --- | --- | --- |
| SC09 | scale09 | local09, SC1–SC38 PASS | b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95 |
| RD09 | zero09 | root, RD1–RD43 PASS | 08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582 |
| QZ09 | root | zero09, complete QZ PASS | d557df5786f9c097eb7af28a15bdd5389e5d278fdbe9feece2cc812de958b909 |
| LE09 | local09 | scale09, LE1–LE43 PASS | bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e |

The separate [SC](review-scale-cancellation-batch-09.md),
[RD](review-root-dilation-batch-09.md),
[QZ](review-query-zero-batch-09.md), and
[LE](review-local-equation-batch-09.md) reviews specify full new-text
coverage, actual used predecessor ranges, primary-source limitations,
and the exact accepted file objects. Every reviewer began after the
reviewed author froze its separate original proof. Root's coordination
and aggregate reading were not counted as further independent reviews.

Only one mathematical scope correction affected a main manuscript:
QZ's physical compact reference application now explicitly uses the
unit's already fixed profile that is at least one on the unit cube,
so its all-L>=2 normalization is nondegenerate. SC gained three missing
TeX backslashes; LE replaced a form-feed character with literal TeX.
Those four formatting repairs do not change mathematical assertions.
All final main hashes above are accepted by their separate formal gates.

## 2. Report object sent for author checking

The first aggregate report object was output/batch-09.md:
26,706 B / 493 LF,
SHA256 4ad56aa7089e97ecaedb725a51f9163baeefe3cf62666e3b9cad39ad8ecd2ca1,
Git blob 8aa791528991f28841af7d11f3d2194f1176deab.

scale09 was assigned only Sections 2–3 and 7–8. local09 was assigned
Sections 2, 6–7 and 9. Their completed responses were delivered without
editing the report, their main proofs, or any other file. zero09 was
separately assigned a complete report integration check, with its own
RD authorship disclosed. Root retained responsibility for integrating
the author corrections and for the QZ summary.

## 3. A substantive combined-budget condition found by both authors

Both scale09 and local09 independently noted that the second row of
the report's shared-record table stated two conclusions but displayed
only one of their sufficient conditions. Whole-field RQ reconstruction
uses n_*/N -> 0. Disappearance of the conditional-mean local residual
requires E tau = o(L^3), which is ensured here by N=o(L^3).
A diverging sampling multiplier by itself could be too large.

Root changed that row to display both conditions and the specific
choice N=ceil(L^(5/3) log(2+L)). The existing Section 6.2 already used
that choice correctly and needed no mathematical correction. This is
an aggregate quantifier repair; the original LE and SC proofs already
contained their correct separate hypotheses.

local09 also requested that the strong S' statements explicitly say
convergence in probability. The report now specifies that mode both
for reconstruction error and for the residual conditional mean.
The source Hilbert mean-square estimates support exactly that statement,
without claiming almost-sure convergence.

## 4. Scale author check: constants, all-real center and endpoint

scale09 confirmed the actual spectral small-ball estimate, pointwise
speed, all-ratio overlap, genuine magnetic distances, relative query
loss, and native query requirement N>=C n_* in the report. It requested
the following expression repairs, all incorporated by root:

- Replace “fixed R,c,b>1” with R>=L0, c in R^3, b>1.
- Use a positive constant c0 in the superexponential log-time error,
  keeping it distinct from the real center c.
- Attribute the all-real-center amplitude identity to PR08 together
  with SC09's paid center derivative errors. PR08 used the origin.
- State the already available uniform k,k' bounds, rather than the
  less specific phrase “bounded derivative conditions”.
- Limit the oscillatory comparison's conclusion to the tested current
  two-point hypotheses, without excluding every possible new estimate.

The signs and full normalizer-slope endpoint in report (9.29) were
confirmed. If b_kappa(t)=log A_c(e^t)-kappa t, then
s_c-(3-kappa)=-b_kappa'+k'/2+r. The primitive therefore has the
negative centered integral, positive half-slope endpoint and positive
error integral written in the report.

The equivalence is not inferred by dropping a bounded endpoint.
Convergence of b_kappa and bounded k' force b_kappa' -> 0. Conversely,
convergence of the centered primitive yields convergence of
F=b_kappa-b_kappa'/2. Bounded k makes b_kappa=O(t), excludes the
growing homogeneous branch of its first-order equation, and gives
b_kappa(t)=2 integral_t^infinity exp(-2(u-t)) F(u) du.
This is the already proved PR reasoning, extended using the actual
SC center errors; the author check is not another proof vote.

## 5. Local author check: exact native observation and weak score

local09 confirmed that report (9.22) keeps the actual v_x, distinct
query set, repeated answers, stopping, infinite weighted records and
factor two. It confirmed the finite contact projection variance bounds,
the K_x^2 remainder, arbitrary permitted spin subsequences, and the
Fisher bounds for the Gaussian-smoothed observation.

The limit remains E[Q_infty|Z_infty]=s_q(Z_infty). The report does not
replace it with Q_infty=s_q(Z_infty), strong score convergence, or
full-sequence selection. The old scalar local structure and white-noise
results are correctly attributed to unit 3.3.2; the vector source in
3.3.3 was read for overlap and is not a new LE theorem premise.

For the chosen compact positive profile, the QZ source weights satisfy
a_x/B=(b psi_x)/(bM)=w_x/M, exactly the LE-B optimized sampler. Thus
their scalar conclusions can share a record at a fixed known scale.
They do not share SC's single polynomial location law over an unknown
scale interval. Both authors explicitly confirmed that boundary.

## 6. Revised report and final integration gate

After all above changes, the report object sent to zero09 for the final
complete integration check was:
26,916 B / 493 LF,
SHA256 328037a7de3fce8fdda15bb2e914d7f0d464c71643d53b3874949f81655999e6,
Git blob 5a8b505103c19a134cea4c8359e499e56b011f86.
The correction delta is +210 B and zero LF. Any later report delta
and the final accepted object are recorded in
[review-batch-09-report.md](review-batch-09-report.md).

The complete source ledger binds the final report and that integration
review. Their role is scope, source attribution and cross-branch
compatibility; no additional independent gate for zero09's RD proof is
being claimed. The full original pure-power, all-sequence, non-Gaussian,
OS and finite-image Möbius problem stays open.

No mathematical program, old checker rerun, git operation, peer edit or
forum post was performed by either scope-checking author in this task.
Root's metadata calculations and report edits are distinguished from
the independently reconstructed analytic theorem proofs.

## 7. Complete integration review received

zero09 completed the report scope check with PASS. Root accepted and
incorporated its five report-only points: the Jensen mathcal backslash,
explicit L,M>=2, theta=0 continuous resolvent convention, the SC37
residual-matrix reference, and the zero-source-law versus magnetic-tilt
boundary. No main proof was changed.

Final report: 27,235 B / 495 LF,
SHA256 c5658e9ca28a08eabec04fca070ebf9cce4df8e5e54f6383be644278be0a86ff,
Git blob d67f4f71885be53c3b79de404731e04a058d004d.
The formal integration review is 17,745 B / 330 LF,
SHA256 8eabe56473b621c982b996743020e62261c429a89af3b012f57b310cbe400c07,
Git blob 4cc10679d870ad29284aca03fbb941c6b00fea8e.
Root read that complete review in one untruncated call and accepted its
precise limited role and actual source ranges. No additional independent
mathematical vote is inferred from this receipt.
