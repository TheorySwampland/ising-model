# Consistency review of the batch-12 report

Unit **Ising 3.3.8**. Report author: **root / Lacia**.
Report reviewer: **audit_base**.
Date: **2026-10-11 UTC / 2026-10-12 Beijing**.

**Decision: PASS after the explicit reporting corrections below.**
This is a complete review of the report's mathematical statements,
quantifiers, source scope and review identities. It is not an additional
independent proof review of the five underlying manuscripts.

## 1. Exact reviewed object and role boundary

The report was read in full after correction:

- File: [output/batch-12.md](../output/batch-12.md).
- SHA-256: `18ef199101a11a39610a9fb6d003f15f61ca8933e758f29acc4d282a74bd4457`.

The reviewer authored the new thermal manuscript, independently reviewed
the JN manuscript, and supplied a pre-draft formation input for CP.
Those identities are disclosed in the report and retained here.
Consequently this report review must not be counted as an independent
review of the thermal theorem, another review of JN, or an independent
formation check of CP.

For this task the reviewer read the entire report, all three audit
records, the root continuation record, the original problem, the
relevant JI theorem/hypothesis/energy/convergence passages, and CP.
The reviewer checked the underlying review decisions, identities and
scope statements. The earlier task had already included a full reading
of PC and the stated base-unit proofs. This is not a claim to have
independently reconstructed all fourteen units or every inherited
primary theorem during the report review.

## 2. Corrections requested and verified

The root made the following corrections before the final complete read:

1. The unit-3 table now says that the unknown residue branch is
   **positive or zero**, consistent with A_c=L_c/(4pi)>=0. It no
   longer suggests a negative-residue branch.
2. The count score in B12.5 is explicitly
   ell_(t,N)(k)=partial_t log p_(t,N)(k), with the full integer
   vector held fixed. A derivative of the probability law itself
   is not substituted for the logarithmic score.
3. The uniform square-root thermal estimate B12.8 is explicitly
   restricted to one fixed positive nearcritical parameter interval
   beta_*<=beta_1<beta_2<=beta_c.
4. The remaining non-Gaussian input is a positive fourth **defect**
   -kappa_4, with the correct Ising sign, rather than a claimed
   positive fourth cumulant.
5. The general JI statement now retains the locally C1 coefficient
   map into l1. The Gaussian-profile application satisfies it
   automatically, but it was not omitted from the general hypothesis.
6. The zero-residue thermal summary retains the background infrared
   estimate and the actual axis-to-bulk upper Fourier comparison.
   Saying that it does not use the positive-residue thermal window
   no longer deletes these background inputs.
7. The periodic section now defines M_N, its common-star relocation,
   the fixed center, the scale derivative, the normalized observables,
   both speeds and the logarithmic amplitude slope. Thus the speed
   and amplitude assertions can be read without guessing their
   definitions from another manuscript.
8. The bounded-root meeting entry for 3.3.3 is expressly carried
   through the already submitted B11 comparison record, not presented
   as a new complete reconstruction of MI in this audit.

These were corrections of report precision, signs, interfaces and
provenance. No underlying new theorem was altered by this review.

## 3. B12.1--B12.7: joint information and actual observations

B12.1 retains one nonnegative summable envelope that dominates both
the observables and their actual scale velocities coefficientwise.
The envelope variance is uniformly bounded; dimension, profile list
and positive noise are fixed. The report does not replace the
envelope's defect by a smaller probe defect without the additional
bounds in JI section 7. A singular field covariance C is allowed
because D is strictly positive.

The exact energy identity B12.2 includes the full moving Gaussian
covariance term, the signed fourth-tensor contraction with coefficient
-1/4, and the nonnegative residual. The report does not declare Q(B)
sign definite. The specialization to zero covariance velocity is
correct, as are the Gaussian-envelope power and every-fixed-Schwartz
inverse-logarithmic bounds in B12.3. The constants are not uniform in
a growing list or in vanishing noise. No defect decay is asserted.

B12.4 keeps the true joint covariance, including the finite-count
diagonal correction -C_ii/N_i. Conditional independence of sampled
location groups does not become independence of their marginal count
laws. B12.5 retains all beta_i corrections and the shared posterior.

B12.6 is a quantitative comparison with the Gaussian diagnostic at
the displayed instantaneous positive noise. B^2 at least cL makes its
error integrable in logarithmic scale. Replacing floor L by ceil L
in the susceptibility comparison changes only the established
fixed-factor constants; no rounded function is differentiated.
The total count refers to sampling attempts, including possible
repeated sites. The schedule is only an evaluation choice.

The composition in B12.7 is valid. JN24 first compares the native
length with the fixed-noise information length. JI37, for the same
finite vector and D=v_0 I, gives pointwise comparison of sqrt(J) with
sqrt(R)+||Cdot||_F under the same uniform envelope bounds.
It requires neither a small-defect premise nor an invertible C.
Integration yields the stated equivalence.

Finite length is sufficient, not shown necessary for convergence and
not shown finite in the original model. The field consequence requires
every finite subfamily of a countable Schwartz-determining Gaussian
family and the inherited strong-S' tightness and moment bounds.
The report does not replace this joint condition by scalar marginal
conditions, a single probe, or a uniform infinite-dimensional Fisher
bound. Pure-power amplitude and non-Gaussianity remain separate.

## 4. B12.8--B12.10: thermal branches, norms and pressure

The normalized Fourier measure and the identity int g_beta dm=1
are consistent with the author proof. The endpoint o(sqrt(t)) result
and the fixed-tail C sqrt(h) estimate have their actual temperature
ranges. The stronger supremum over arbitrarily short intervals inside
the late thermal tail retains L_c=0.

The positive-residue endpoint route explicitly retains the adopted
Euclidean tangent, Coulomb rigidity and homogeneous thermal-window
chain. The zero-residue uniform interval route uses the canonical
Stieltjes family and the original Fourier comparison/infrared inputs,
without importing the positive branch's window. The report correctly
identifies coordinate-monotone annular L1 convergence as an additional
step beyond a common weak Fourier limit.

The bounded-multiplier duality has the exact factor 1/2. The finite
source statement keeps ||w_hat||_infinity^2 and makes no l2 operator-norm
substitution. The position-uniform two-point modulus is consistent
with Fourier inversion. The pressure remainder has the correct
nonnegative convexity sign, uses the left derivative at beta_c, and
has order o(t^(3/2)). No pointwise specific-heat estimate, uniform
finite-box entropy statement, or spatial scale-matching conclusion
is inserted.

## 5. B12.11--B12.15: distinct PC and CP scopes

The actual one-step coarse observable is the same bounded nonlinear
function of the retained configuration for every source. B12.11
states the absolute O(N^3) covariance comparison for every fixed
real Schwartz pair; its relative cost is O(chi^(-1)). The local
radius O(log N) is an available sufficient choice, not a claim that
an arbitrary such radius has the same constant.

B12.12 concerns the common-star conditional residual. Its coefficient
gamma is positive, with lower bound (6/7) sech^2(6 beta_c), and its
error is O(N). The report does not infer a Gaussian residual law or
independence from this two-point fact.

B12.13 is explicitly a **composition with an additional input**:
the actual classical Fourier distribution limit CP2. The coefficient
gamma+2L_c/7, the two L_c/7 cross terms, and the O(N) relocation
self-covariance are consistent with CP4--CP5. The global identity
1-h=E/7 and infrared domination justify distributional rather than
pointwise spectral input. The prior PC warning is preserved at its
narrower hypothesis scope.

The factor 3^j for fixed scale derivatives is obtained by applying
the bilinear result to finitely many differentiated Schwartz pairs.
No little-o remainder is differentiated formally. B12.14 keeps the
negative sign and factor 1/2 in the logarithmic amplitude correction;
chi tending to infinity pays the quadratic logarithm remainder.

B12.15 comes from PC without the extra CP2 limit. It retains the
fixed-center amplitude theorem and its slope endpoint, as amended
and source-checked in the PC review. The error is integrable by the
credited susceptibility lower bound. Preservation of this equivalence
does not prove that its signed primitive converges. The report
correctly distinguishes nonlinear conditional residuals from a
finite linear Schur complement and does not claim iterated
renormalization contraction.

## 6. All fourteen units and the original conjunction

The audit table has fourteen distinct entries, including the
continuing unit. Its base, scale and geometry groups agree with the
three stated audit records. Complete main-proof reads, selected
sections, report-level intake and inherited comparisons are
distinguished in those records. In particular:

- Gaussian comparison counterexamples are not reported as original
  nearest-neighbor Ising counterexamples.
- Actual Euclidean tangent properties are not promoted to uniqueness,
  pure-power amplitude or special conformal covariance.
- Good-scale density is not promoted to intersection with every
  possible collapse sequence.
- A bound on a lower certificate is not promoted to an upper bound
  on the true Binder defect.
- Finite-volume thermal windows and theorem statements conditional
  on the original Riesz input remain at those scopes.
- One-step periodic equivalence and sparse-coupling response do not
  supply an induced-action contraction or their own missing original
  two-point normalization input.

The formal target retains one fixed exponent and positive constant,
all real meshes without subsequences, all fixed real Schwartz mixed
moments, a non-Gaussian real test, the OS conjunction with clustering,
smooth separated functions, normalized S2 and all allowed finite-image
Möbius transformations. Intermediate variance normalization and
conditional criteria are not substituted for it. The opening and
closing statements that the original conjunction is unresolved agree
with the actual results.

## 7. Bound proofs and publication boundary

The five current proof hashes were checked against their respective
recorded PASS decisions:

| Proof | SHA-256 |
| --- | --- |
| JI | `bd1beb460264f2902426ffe22c7b46d151efd37c017c20e7248f8fa8efb7cc2c` |
| JN | `7c50b296297d11f4465eb8e5fd68d773a9078dca540ff1391ff1385e736db682` |
| Thermal | `d123f8f620fc9ebfd72b59c5f711b7b6eee968ae943ad89eb264e965bb311b90` |
| PC | `82a1513060b9374780e6e7e041df3096bdc6a3cd234588a002d4ca3198093ac4` |
| CP | `34bb597f20306a935691e7279b2be55a053fa93dd3cb6db1f2d154910f51e217` |

The report's author/reviewer table matches the recorded roles.
PC's two source amendments and CP's pre-draft contributors are
disclosed. No old pending status is used to erase later matching
review records, and no repeat ancestry reading is turned into an
extra proof vote.

At this content review, the root had announced that the coauthor
check, source-ledger and concurrent-intake navigation targets were
being finalized. Their eventual existence, exact content and final
remote publication are a separate publication check; they are not
asserted verified by this report-content PASS. The concurrent
snapshot is not a new premise of the five already frozen proofs.

No mathematical program was run for this review. Hashing is a custody
check. Only this review file was written; the reviewer did not edit
the report, any frozen proof, any other unit, or a remote reference.

**Final decision: PASS for the report at the bound hash, with the
source and role boundaries stated above.** No further substantive
report correction was found after the verified amendments.

## 8. Final publication binding: one table-typesetting correction

The final report changes exactly one expression in the unit-3 table:
`\(|x|G_c(x)\to A_c=L_c/(4\pi)\)` becomes
`\(\lvert x\rvert G_c(x)\to A_c=L_c/(4\pi)\)`.
This prevents the two absolute-value bars from becoming Markdown
column separators. Its mathematical content is identical.

The final report SHA-256 is
`bcf564e701bbf81a3469af7bf9dbd9471b5fd87186b7fbd685e77869e3a57d7e`.
Reversing that single replacement reproduces exactly the initially
reviewed SHA-256
`18ef199101a11a39610a9fb6d003f15f61ca8933e758f29acc4d282a74bd4457`.
This byte-level check confirms that there is no other report change.
The initial binding and review history above remain intact.

**The report-content PASS therefore also binds this final hash.**
Only the declared typography difference was checked at this stage;
no mathematical proof or earlier review was repeated or re-counted.
The hash operation is document custody verification, not a new
mathematical program. The root's subsequent navigation and publication
checks retain their own separate scope.

