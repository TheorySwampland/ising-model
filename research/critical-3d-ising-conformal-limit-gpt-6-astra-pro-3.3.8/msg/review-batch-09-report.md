# Scope and interface review of the batch 09 report

Unit **Ising 3.3.8**, batch 09. Reviewer: **zero09**.
Report author and integrator: **root / Lacia**.
Date: 2026-10-09 UTC.

**Decision: PASS for the scope and interfaces of the complete report.**
The final report correctly separates the four reviewed results, their
different normalizers and observation laws, and the remaining original
problem. Its physical-root statements preserve the almost-everywhere
derivative scope and the every-real-scale resolvent extension. Its
amplitude identity retains the slope endpoint.

This is an integration review. Zero09 authored RD09 and separately supplied
the nonauthor QZ09 review. The present report does **not** count as another
independent review of RD09, nor as a new complete proof audit of SC09,
LE09, or their older ancestry. Those manuscripts retain their existing
complete formal reviews.

## 1. Exact accepted report

The accepted object is
[output/batch-09.md](../output/batch-09.md):

- **27,235 bytes / 495 LF**;
- **SHA256:** `c5658e9ca28a08eabec04fca070ebf9cce4df8e5e54f6383be644278be0a86ff`;
- **Git blob:** `d67f4f71885be53c3b79de404731e04a058d004d`.

The complete report first read by this reviewer was 26,916 bytes / 493 LF,
SHA256 `328037a7de3fce8fdda15bb2e914d7f0d464c71643d53b3874949f81655999e6`.
The subsequent changes recorded below were read directly, and the final
report identity above was independently computed. There is no remaining
requested correction to that report.

The author had already incorporated the other branches' scope checks
before the first complete read here. In particular the whole-field row
already required both \(n_*/N\to0\) and \(E\tau=o(L^3)\), with
\(N=o(L^3)\) a sufficient condition for the latter. It also already used
\(R\ge L_0,c\in\mathbb R^3,b>1\), included convergence in probability,
attributed the real-center amplitude identity to PR plus SC, retained
the bounded \(k,k'\) premises, and restricted the TP comparison to its
actual two-point hypothesis set. These are not claimed as findings of
the present reviewer.

## 2. Actual reading and review boundary

The repository AGENTS.md, ENTRY.md, input/problem.md and input/README.md
were fully read at the beginning of this branch. AGENTS2.md was not read.
The complete input/problem.md was read again here specifically to map
the report's open obligations to the original quantifiers.

The following current-batch reads support this interface review:

| Object | Actual reading and role |
| --- | --- |
| RD09 main and author record | Already read completely in authorship and frozen; reused for source-order, normalization and velocity scope |
| RD09 formal review by root | Already read completely, including its multiplicity, infinite-tail and all-real-scale checks; this report adds no independent vote |
| QZ09 main | Already read completely in the separate nonauthor audit; its final reference-source delta was checked and bound there |
| QZ09 formal review | The reviewer's completed, frozen audit, reused without rerunning its proof |
| SC09 main | Lines 1--74, 172--305 and 516--737: original-state conventions, real-center derivative scope, overlap statement, complete common-record interface, profiled information and the remaining amplitude discussion |
| SC09 formal review by local09 | Complete 558-LF review, including its adopted primary and peer scopes |
| LE09 main | Lines 1--84, 155--190, 258--385 and 472--564: original DLR convention, admissible record statement, whole-field application, optimized contact projection, weak score and remaining limits |
| LE09 formal review by scale09 | Complete 459-LF review, including its source and attribution boundary |

The first combined tool display truncated a middle portion of the LE
review. That display was not counted as a complete read. The review was
subsequently read in one separate, untruncated call. Unread proof passages
of SC and LE are not represented as having been independently reconstructed
by this aggregate check.

For the endpoint risk in (9.29), PR08 main lines 213--298 and 621--680
were read, together with its formal review lines 184--224 and 375--408.
These contain the actual speed identity and both directions of the
amplitude-primitive equivalence. The rest of the 968-LF PR main and
682-LF review were not freshly read for this assignment. The complete RQ08
main and complete formal review, and the relevant MR/CR scopes, had already
been read in this batch and were reused.

The accepted main identities remain:

| Main manuscript | SHA256 |
| --- | --- |
| SC09 | `b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95` |
| RD09 | `08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582` |
| QZ09 | `d557df5786f9c097eb7af28a15bdd5389e5d278fdbe9feece2cc812de958b909` |
| LE09 | `bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e` |

The newly read SC and LE reviews have respectively SHA256
`1891d42f679c15eb66cb0a646fdef5522440d3311cfacc3a15dd85a18e7f78b5`
and
`e846017fb5192d767a2d098ff8404df54db2ede13a397dd562d94077bca08794`.
The main and review objects were not modified by this reviewer.

No new primary source was imported for the report check. The previously
read Ruelle and Jensen scopes remain recorded in RD's author record and
the complete QZ review. SC's Aizenman--Duminil-Copin and Ding--Song--Sun
primary reads, and LE's peer DLR-source reads, were checked here as explicit
scope statements in their formal reviews; they were not freshly read
by zero09 and are not being independently recertified.

## 3. Corrections made during this scope check

Root made the following five report-only corrections after feedback:

1. Restored the missing backslash in \(\mathcal J_N\) in (9.17).
2. Stated \(L,M\ge2\) explicitly before the complete root-sequence
   estimate (9.12).
3. Specified that the quotient in (9.14) is initially for
   \(\theta\ne0\), with continuous value one at \(\theta=0\).
4. Corrected the residual-matrix reference after (9.9) from SC36
   to SC37. SC36 is the profiled Fisher bound.
5. Added the Section 7 law distinction: LE's displayed residual budget
   and QZ's Lee--Yang assertion are used under the original zero-source
   law, whereas SC compares the same record's distributions under actual
   magnetic tilts. Sharing the record does not extend a zero-field DLR
   residual theorem to every tilt.

These changes repair a rendering error and make the existing source,
parameter and law scopes explicit. None changes a main proof or the
four formal main-manuscript verdicts. The final deltas and object identity
in Section 1 were checked after all five changes.

The earlier QZ main-source correction is also described accurately in the
report: the fixed compact reference is at least one on a unit cube, so its
normalizer is nonzero at all \(L\ge2\). It is not an unrestricted assertion
about every nonzero compact source on every small lattice scale.

## 4. RD: the derivative measure and every real scale

Report Section 2 keeps \(A_c(L)\), the Gaussian's own standard deviation,
separate from the fixed-reference standard deviation \(\Gamma_L\).
SC uses the former in its variance-one \(Y_{L,c}\). RD's
\(\lambda_j=r_j/\Gamma_L^2\), \(v=V/\Gamma_L^2\) and \(k_\Gamma\)
use the latter. Comparability does not identify the two definitions.
All physical derivatives hold the real center fixed; uniform constants
over its value are not a derivative statement along an arbitrary moving
center.

The source-order comparison and its covariance budget are confined to
nonnegative summable arrays. The absolute source difference in (9.11)
is retained. The reported complete-sequence bound is valid for all
\(L,M\ge2\), including multiplicity and the entire small-root tail.
The associated probability measure is normalized by its actual variance
mass \(v/2\). It does not discard that mass to hide a normalizer change.

The report correctly distinguishes the scopes of the velocity statement:

- Each \(r_j\) is locally absolutely continuous. Its nonnegative
  derivative \(r_j'\), the atomic formula with \(b_j\), and
  \(\lambda_j'=b_j-2k_\Gamma\lambda_j\) are initially
  almost-everywhere identities on one common set.
- The full positive Stieltjes identity
  \(\sum_jdr_j=dV/2\) pays the infinite derivative budget.
  \(B=V'/(2\Gamma_L^2)\) is a genuine positive continuous
  quantity at every finite scale.
- The native response and compact resolvent uniqueness extend
  \(\Omega_t\) weakly continuously to every real scale.
  At exceptional scales the assertion is this extension, not an
  assumed differentiable labeling of colliding roots.

The \(\theta=0\) convention is now explicit. The report does not assign
a uniform positive lower bound to \(B\). It does not turn the absence
of a zero atom in each finite-scale \(\Omega_t\) into absence of such
an atom in a weak limit.

The conditional resolvent-deficit certificate in (9.15) has the right
constant \(\epsilon/[u(1-\epsilon)]\). Its hypothesis is expressly
unproved. The coefficient and normalizer term in (9.16) are consistent
with \(\delta=12\sum_j\lambda_j^2\). Positivity of bare velocities
alone supplies no sign for \(D\delta\).

Finally, logarithmic continuity supplies interpolation from a convergent
scale grid only when its logarithmic gaps tend to zero. At a fixed
nonunit ratio it gives a fixed error bound, not a vanishing Cauchy error.
Report Section 4.2 preserves this limitation.

## 5. Observation interfaces: what can share a record

There are three different observation constructions in the report.

| Construction | Quantities legitimately combined | Scope that must remain |
| --- | --- | --- |
| Common polynomial location law on a known interval \([R,bR]\) and fixed center | SC's pairwise magnetic distances and profiled Fisher information; LE-A's generic zero-source prediction budget on that same record | The location law and count do not depend on the unknown scale or amplitude. SC's native constant-factor budget retains metric order; it does not give vanishing whole-field reconstruction error |
| RQ's common polynomial-envelope field sampler | Strong-\(\mathcal S'\) reconstruction with all fixed mixed-moment differences tending to zero; disappearance of LE's conditional-mean residual field | Both \(n_*/N\to0\) and \(E\tau=o(L^3)\) are retained as hypotheses for this combined application |
| Optimized positive-source law \(a_x/B=w_x/M\) at a fixed known compact reference and scale | QZ's scalar Lee--Yang and root comparison; LE's contact projection and limiting weak score | The same positive integer \(N\), same original signs and same scalar \(Z\) are used. This is not SC's unknown-scale common law |

The explicit whole-field count
\[
 N(L)=\left\lceil L^{5/3}\log(2+L)\right\rceil
\]
pays both conditions: the inherited \(n_*(L)\le CL^{5/3}\)
makes \(n_*/N\to0\), and the number of distinct queried spins is
at most \(N=o(L^3)\). The residual bound is thus
\(CL^{-4/3}\log(2+L)\). Neither condition alone is silently used
as a substitute for the other.

The adaptive LE budget itself has no requirement that \(E\tau\) be finite
when its sharper weighted charge is used. The subvolume condition enters
the later vanishing statement. The policy still uses only its independent
seed and recorded history; the parity reveal is a proof enlargement,
not free information supplied to a changed algorithm. The report preserves
this distinction and does not turn small conditional means into conditional
independence.

For the optimized compact-reference sampler,
\(a_x=bw_x\), \(B=bM\), so QZ's \(a_x/B\) equals LE's \(w_x/M\)
exactly. Its signed-sum statistic is the same \(Z\). The contact variable
\(T\) is not directly observed; \(Q_L=E_0[T\mid Z]\) is a mathematical
conditional projection measurable in that statistic. The report does not
promise a second sample of the spin at repeated locations, and retains
the second multiplicity moment behind LE's error.

At \(N/B^2\to q\), QZ's added comparison mass is \(1/(2q)\) for
the finite root measure and its probability map is
\((q\Pi+\delta_0)/(q+1)\). LE's sampling noise has variance \(1/q\),
and its Fisher bounds are \(q/(1+q)\) and \(q\). These constants agree
across the two interfaces. No convergence rate of \(N/B^2\) is needed
for the displayed errors.

The zero atom in QZ is an atom of a comparison or limiting weighted
measure. It is not a finite-height zero, nor a finite-\(N\) Gaussian
factor in the actual entire product. Original mass may independently
escape to zero. The report does not subtract that unknown original
mass as if it were known sampling noise.

The weak score conclusion remains
\(E[Q_\infty\mid Z_\infty]=s_q(Z_\infty)\).
It is not upgraded to \(Q_\infty=s_q(Z_\infty)\), full-sequence score
convergence, or selection of the original scalar tangent.
The Poisson failure in (9.21) retains the actual fixed weight \(B/N\)
and concerns that alternative random-count channel only.

## 6. The amplitude endpoint in (9.29)

Let \(b(t)=\log A_c(e^t)-\kappa_*t\), so
\(b'=k-\kappa_*\), \(b''=k'\). The PR identity, with the real-center
derivative error paid by SC, gives
\[
 s_c(t)-(3-\kappa_*)=-b'(t)+\tfrac12k'(t)+r(t).
\]
Integrating proves precisely the report's sign and endpoint:
\[
 b(T)-b(T_0)
 =-\int_{T_0}^T[s_c(t)-(3-\kappa_*)]dt
   +\tfrac12[k(T)-k(T_0)]+\int_{T_0}^Tr(t)dt.
\]
The error is an actual controlled mixed derivative near the diagonal,
not a derivative of a value-only estimate. Its exponential decay makes
it integrable. No mixed derivative at an unbounded scale ratio is required.

The slope term cannot merely be discarded as bounded. The inherited
PR equivalence pays it in both directions:

- If \(b\) converges, the uniform bound on \(b''\) forces \(b'\to0\);
  otherwise a fixed-size derivative persists over an interval of fixed
  positive length, contradicting the Cauchy property of \(b\).
- If the centered integral converges, then
  \(F=b-\tfrac12b'\) converges. The bounded actual slope gives
  \(b=O(t)\), excluding the homogeneous \(e^{2t}\) solution, and
  \[
  b(t)=2\int_t^\infty e^{-2(u-t)}F(u)\,du
  \]
  tends to the same finite limit. Consequently \(b'\to0\) as well.

These steps work for a fixed real center because SC pays the corresponding
variance jets and mixed error, with uniform \(k,k'\) bounds. A positive
pointwise \(s_c\), or a positive retained \(j\) with summable difference,
does not make the centered integral converge. Report Section 8 says exactly
that.

The TP comparison is used solely to test this enlarged set of two-point
hypotheses. It is not claimed to satisfy the nearest-neighbor DLR law or
all original Ising inequalities. Its periodic amplitude therefore marks
a limitation of the available implication, not a counterexample to the
user's problem.

## 7. Full original obligations remain open

The report's link to the complete original problem and its repeated
unproved/unrefuted conclusion preserve all of the following, rather than
replacing the target with one of the sampled experiments:

1. Existence of an exponent \(\Delta_\sigma\in(1/2,1)\) and one constant
   \(c>0\), fixed independently of scale, with exactly
   \(c\,a^{3-\Delta_\sigma}\) as the field normalizer.
2. Convergence of the original random real tempered distributions as
   every real \(a\downarrow0\), without subsequence selection.
3. Convergence of every fixed mixed moment for every \(n\ge1\) and every
   tuple of real Schwartz test functions, with finite limiting moments.
4. A non-Gaussian limiting law, witnessed by at least one real Schwartz
   observable. A positive finite-scale root or a derivative variance
   is not itself that witness.
5. The full scalar OS requirements, including regularity, Euclidean
   invariance, symmetry, reflection positivity and clustering.
6. Smooth separated-point kernels and the exact two-point normalization
   \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\).
7. The required covariance identity for every Möbius transformation and
   every distinct finite tuple with all image points finite, including
   special conformal transformations. Restricting to similarities is
   not sufficient.

Some earlier work supplies partial ingredients for these obligations;
the report does not claim their complete simultaneous verification.
Neither Gaussian convolution of a scalar tangent nor distinguishability
of two source experiments proves the full original field statement.

## 8. Provenance and release boundary

The report preserves source priority: the earlier scalar DLR residual,
coercivity and white-noise theorem are not counted as new LE results.
SC's repaired primary domain, RD's actual unit-disk source premise and
QZ's classical Jensen mechanism are stated with their actual scopes.
The present reviewer did not independently fetch the peer repository
tree, count its changed paths or re-audit the entire earlier literature
chain. The numerical tree-change count and publication receipt belong
to root's separate intake and release records.

The aggregate attempts and source-ledger links are continuation pointers.
Their publication metadata are completed by root after this report gate;
this review does not claim to bind an unseen future ledger's bytes or
a not-yet-issued publication receipt. It binds the report identity in
Section 1 and its mathematical scope.

**New mathematical programs executed: zero. Old checker reruns: zero.**
The checks were direct reading, analytical interface and endpoint checks,
and byte/LF/SHA256/Git-object metadata via `uv run python`.
Only this new review file was written for this assignment. The report,
the four main manuscripts, older reviews, repository rules and other
units were not edited by the reviewer. No git operation was performed.

