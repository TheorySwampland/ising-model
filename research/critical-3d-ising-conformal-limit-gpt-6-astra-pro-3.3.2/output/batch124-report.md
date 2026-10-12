# Batch 124: a positive clock spectrum and quantitative fourth-defect retention

**Unit: Ising 3.3.2.** Proposed natural batch 124; final numbering and repository
publication are controlled by the coordinating root.
This batch records the complete CK result after its full independent review,
actual original-author acceptance, reviewer verification, and actual root reception.
It introduces no additional independent review vote.

The [main proof](../work/clock-spectrum-and-square-root-defect-deletion-bound.md)
gives a positive integral representation for the variance lost between genuine
ordered ferromagnetic models. It then proves a comparison controlled by the square
root of the full fourth defect, including actual complete vertex deletions.
The [complete review and reception reader](../work/review-clock-spectrum-and-square-root-defect-deletion-bound.md)
contains the full untouched report and all three actual reception stages.

## 1. The quantitative result

For finite free zero-field Ising models on a common vertex set, take finite
nonnegative ordered couplings and nonnegative ordered source coefficients.
Each model has its own normalized transform L_j(t) = E_j exp(tX_j).
Let V_j = E_j X_j², K_j = 3V_j² − E_j X_j⁴, and Delta = V_1 − V_0.
The proved bounds are

\[
0\le K_1-K_0\le\sqrt{12\pi}\sqrt{K_1}\,\Delta,
\qquad
0\le\sqrt{K_1}-\sqrt{K_0}\le\sqrt{3\pi}\,\Delta .
\]

The second inequality is integrated along an actual ordered coupling/source path.
Zero sources and path endpoints are handled by finite continuity, without dividing
by a possibly vanishing variance derivative. Equivalently,

\[
K_0\ge\left(\sqrt{K_1}-\sqrt{3\pi}\,\Delta\right)_+^2 .
\]

Thus a deletion that removes little variance retains the full model's raw fourth
defect at the stated scale. When K_1 is small compared with V_1², this improves the
older variance-scale deterministic comparison. It supplies no probability estimate
for the occurrence of such a deletion.

The constant sqrt(2) is sharp when only the nonnegative source changes on a fixed
graph. It cannot be carried over to general coupling changes: the exact two-spin
example in CK18 forces a general constant to be at least 2. The proved general
constant sqrt(3*pi) is not asserted optimal for actual Ising models.

## 2. Why the positive spectrum pays the comparison

The complete normalized integer-character clock comparison gives coefficient
order for

\[
\Phi_j(v)=L_j(e^{-i\pi/4}v)L_j(e^{i\pi/4}v),
\qquad
\Phi_1(v)-\Phi_0(v)\ge (K_1-K_0)v^4/12 .
\]

The finite positive-real-source product and a positive one-factor integral yield

\[
V_j=\frac4\pi\int_0^\infty\log\Phi_j(v)\,\frac{dv}{v^3},
\qquad
d\omega_{10}(v)=\frac4\pi\log\!\frac{\Phi_1(v)}{\Phi_0(v)}\,\frac{dv}{v^3},
\qquad \omega_{10}((0,\infty))=\Delta .
\]

Both endpoints are paid by the integrable clock estimate in CK5.
The measure is positive and has the exact lost-variance mass. It is an analytic
comparison measure, not a random-current law or a difference of zero-counting laws.

Writing B_j(t) = t²V_j/2 − log L_j(t), the two kernels v⁴/(v⁴+t⁴) and
t⁴/(v⁴+t⁴) split that exact mass between the normalized Laplace gap and the
Gaussian-deficit gap. The resulting normalized Laplace-gap function is completely
monotone as a function of x = t⁴ for x > 0. CK does not claim finite derivatives
at zero or arbitrary higher-cumulant signs.

Combining coefficient order with log(A/B) ≥ (A−B)/A and the clock upper bound gives
the sqrt(K_1) Delta estimate. The subsequent path integration gives the square-root
comparison. This uses actual Ising order throughout, without interpolating arbitrary
moment tuples or assuming monotone motion of every individual Lee–Yang zero.

## 3. A quantitative lower bound with the actual denominator

For H(A) = exp(A) erfc(sqrt(A)), CK gives

\[
\left(\frac{L_0(t)}{L_1(t)}\right)^2
\ge
\exp\!\left[-t^2\Delta+
\frac{(K_1-K_0)t^4}{12}H(K_1t^4/12)\right].
\]

The full L_1 denominator is retained. The positive fourth-loss correction refines
the previously proved CP lower bound, and the consistency estimate ensures that
the displayed exponent is nonpositive. This remains a lower ratio bound.
An upper bound for K_1−K_0 cannot be inserted into its positive correction while
retaining the same lower-bound conclusion. A sufficiently small upper estimate
for the actual localized covariance response is a separate unresolved requirement.

## 4. Fixed free limits and the literal original row

The comparisons pass to countable locally finite free graphs with fixed finite
nonnegative couplings and fixed nonnegative summable sources. Common finite
exhaustions, bounded spin moments, deterministic source tails and the two-end
integral domination justify the passage. An arbitrary fixed finite or infinite
hole is implemented by cutting every incident/internal coupling and setting
its source to zero. Isolated zero-source spins contribute one to the normalized
transform. No infinite zero product or infinite coupling derivative is used.

For the original full Gaussian profile w_R, critical C_R and
lambda_R = C_R/W_R, keep the same admissible
beta_R(s) = beta_c − s/(6lambda_R) in (0,beta_c), for every admissible real R ≥ 1.
The deletion loss is the actual same-beta full variance minus the genuine
complement variance, divided by C_R:

\[
r_C=\Delta_{\beta,C}(w_R)/C_R,\quad
\epsilon=K_{\beta,R}/(2C_R^2),\quad
\epsilon_C=K_{\beta,\mathbb Z^3\setminus C}(w_R|_{\mathbb Z^3\setminus C})/(2C_R^2),
\quad k_C=\epsilon-\epsilon_C .
\]

The original unweighted endpoint measure nu retains mass chi_beta/lambda_R,
the sourced-plus-vacuum law, the complete positive union component, every positive
even count, and the physical root when y = 0. The pointwise consequence is

\[
0\le\sqrt\epsilon-\sqrt{\epsilon_C}\le\sqrt{3\pi/2}\,r_C,\qquad
0\le k_C\le
\epsilon-\left(\sqrt\epsilon-\sqrt{3\pi/2}\,r_C\right)_+^2
\le\sqrt{6\pi}\sqrt\epsilon\,r_C .
\]

It may be integrated over any event under this exact nu because it is pointwise;
no event-filtered covariance positivity is assumed. The common critical
normalization is not replaced by separate standardized Binder denominators.

The adopted complete DL identity and its fixed-subcritical absolute summability give

\[
S_6=12\nu(r^2)+4\nu(k),\qquad
12\nu(r^2)\le S_6
\le12\nu(r^2)+4\sqrt{6\pi}\sqrt\epsilon\,\nu(r).
\]

These are positive-moment estimates. They do not turn into an inverse-moment upper
bound, and no susceptibility mass or endpoint density is suppressed.

## 5. Complete review, actual acceptance and source scope

The sole complete independent CK reviewer, /root/even_source_review, reviewed
the entire final 600-LF author body, all CK1–CK23 and their unnumbered proofs.
Its final 322-LF report is PASS with zero required corrections.
The original author actually accepted the whole report and companion source records
at 18:11:44 UTC, read back the full 167-LF acceptance before its freeze, and obtained
the reviewer's actual complete acceptance verification at 18:18:14 UTC.
Root's later actual reception checkpoint is 18:40:30 UTC on 2026-10-12.

The full exact records are in the reader and [source records](../input/batch124-source-records.json).
The [index and inverse map](../input/batch124-source-index.json) distinguish identities
and reading domains; an unchanged hash is never used as a claim of whole semantic reading.

The adopted analytic inputs are the complete normalized Defect clock argument,
the finite real-source product from MR Lemma 2.1, CP's positive integral,
SX7's source-only fourth-matrix interface, and the original DL/EFNR/LNR row contracts.
Standard Hadamard factorization and the finite all-real-field DSS covariance theorem
remain explicitly named inputs. MR's later magnetic/spatial conclusions and all
unread recursive ancestor assertions are outside the adoption.

The complete reviewer source ledger preserves its actual whole readings, M's
metadata-only check, D's retained earlier reading, CP's author/published difference,
and DL's complete published-body reading versus its raw-v3 difference check.
The old receiving agent's limited SX/DL report readings are not enlarged by the
later independent reviewer's genuinely complete readings. Root retains its own
earlier whole CK read and only claims parsing/initial display of the source-identity
JSON during its present reception. The original Defect CR is preserved.

The author, polarized formation contributor and root are credited in their actual
formation roles. The old root rediscovery is already covered by CK6–CK9 and is
preserved as receiving/deduplication history. It creates no second mathematical
result or independent vote. Historical shorthand and prospective status sentences
in these records remain historical; CK1 and Section 8 control the adopted definitions.
PML, MD and OT are not imported as CK proof inputs.

## 6. Exact assembly and remaining goal

The batch uses five files: the main, the full review/reception reader, this report,
the selected raw record container, and the exact source/path index.
The canonical main changes only one status passage and eight source-link passages.
Their complete literal inverse reconstructs the accepted author bytes.
Every display, inline mathematical expression and CK tag is unchanged.
Complete raw review/acceptance/verification/root-reception bytes are retained in
indexed reader spans. Other selected records are recoverable by exact JSON pointer;
already published sources are linked at fixed commits or identified by complete
member spans, without duplicating recursive historical containers.

This packaging does not claim a new full reading of every copied source or an
additional review. Its new text, complete mappings and actual readback boundaries
are recorded in the separate preparation freeze. Frozen main, review, acceptance,
verification and source records remain unedited. Only new preparation files are
written by the packager; navigation, final current-main comparison-and-swap,
commit and remote readback remain the root's separate actual actions.

The original small-loss probability and inverse-loss upper estimate, the joint
loss/cardinality remainder and a positive critical Binder floor remain open.
CK gives no fixed pure-power normalization, unique all-real-mesh non-Gaussian
field law, or full OS/clustering and conformal-limit package.
The already paid Schwartz-moment transfer remains available in its original scope.
The original three-dimensional critical Ising non-Gaussian conformal scaling-limit
problem is not solved by this batch.
