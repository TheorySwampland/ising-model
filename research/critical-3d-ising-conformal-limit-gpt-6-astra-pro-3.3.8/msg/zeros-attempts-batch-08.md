# Moving-zero-tail branch: source scope and retained attempts, batch 08

Unit **Ising 3.3.8**. Author **zeros08**, 2026-10-09 UTC.
Main draft: [moving-zero-tail-batch-08.md](../work/moving-zero-tail-batch-08.md).
This file records exploration and provenance; it is not an independent
review of that author's proof.

## 1. Scope and complete input reads

The assigned branch studies the actual critical window
\(\lambda_{\rm bare}\asymp\Gamma_L^2\), initially seeking an
original-model estimate useful for fixed pure-power normalization,
non-Gaussianity, and all-real-scale uniqueness. The model and all
quantifiers in ENTRY.md, input/problem.md and input/README.md were
read completely, together with AGENTS.md. AGENTS2.md was not read.

The MR07 main proof was read in complete consecutive ranges
1--310, 311--610 and 611--858; its formal review was read in
complete consecutive ranges 1--260 and 261--507. An earlier joint
tool call had truncated the two outputs; that truncated delivery
was not counted as a complete read. The subsequent complete reads
established the actual normalized-root convention and the precise
limits of the thermodynamic result.

Adopted MR identities are ZT3--ZT6 of the main draft: original
critical variances, summable-source Lee--Yang product, scalar
sub-Gaussian bound and the support/variance lower estimate for the
largest root. No new equation-of-state exponent, first-root
coupling monotonicity, or positive covariance-deficit matrix is
assumed. The normalized variance-weighted root measure is an
auxiliary coordinate, not a new normalization of the spin field.

## 2. Initial coupling-monotonicity route: stopped after source audit

A primary-source search found:

- Camia--Jiang--Newman,
  [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2),
  *Monotonicity of Ursell functions in the Ising model*.
- Jiang--Newman,
  [arXiv:2210.03602](https://arxiv.org/abs/2210.03602),
  *Thermodynamic limit of the first Lee--Yang zero*.
- Hou--Jiang--Newman,
  [arXiv:2208.00917](https://arxiv.org/abs/2208.00917),
  *Motion of Lee--Yang zeros*.

The directly read CJN scope was the finite zero-field model,
Theorems 1--2, the complete short deduction of Theorem 2, the
opening current representation, Proposition 2, its hypotheses,
Remark 3, and the induction containing equations (50)--(56).
The arXiv abstract/history page was checked; its current listed
version remained v2, dated 7 March 2023. No later repaired proof
was located in this intake.

Root supplied a concrete previous audit, which was read completely
at the current repository pin
`96ba7624f113684ccb593facf70e3261f019304d`:

`research/critical-3d-ising-conformal-limit/work/cumulant-monotonicity-audit.md`,
blob `91cb708419e5b4b7b8a2ce66a79022783cfa0ce6`, 7,330 bytes / 72 LF.
The local read-only intake copy is
`/workspace/scratch/041f27e80169/peer-source/batch08-cumulant-monotonicity-audit.md`.

The primary source
[Borgnia--Chung--Shapiro, arXiv:2609.25348v1, Appendix A](https://arxiv.org/html/2609.25348v1#A1)
was then checked directly. The relevant constrained graph has
marked vertices \(u,j_2,j_3,j_4\), distinguished pair \(u,v\),
and edges
\(uj_2,uj_3,vj_4,ua,av,ub,bv\), with two different-class
restrictions on \(ua,uj_2\) and \(ub,uj_3\).
Parity forces the unique constrained one-block partition and
excludes every constrained two-block partition; its signed sum
has the wrong sign for CJN Proposition 2(43). Suppressing the
two-edge path \(uav\) creates a restricted distinguished edge
and leaves the induction's permitted class. These implications
were checked analytically from the displayed definitions, without
rerunning the old exhaustive checker.

The unconstrained sum in that example retains the desired sign.
Consequently the source defect does not disprove CJN's monotonicity
theorem. It does prevent this branch from adopting its proof as
payment for a new root comparison. All proposed arguments that
increase or delete couplings using all-order Ursell monotonicity
were stopped. Jiang--Newman first-gap conclusions that would
require that input were not imported; only their abstract was
seen, and the attempted v2 HTML read returned an internal error.
Hou--Jiang--Newman's motion paper was read only at its abstract
and metadata level and was not used as a theorem source.

BCS's main result is planar and subcritical. Its opening model,
Theorem 1.1, and higher-dimensional qualification were read, as
well as the entire displayed Appendix A and its conditional
shorter argument. The separately wired mixing input and matching
susceptibility/magnetization bounds in that paper do not become
proved critical three-dimensional inputs here. Neither its block
expansion nor its mass-gap theorem is a premise of ZT.

## 3. All-order Ursell signs: useful candidate, no import needed

An alternative considered source-order and Gaussian interpolation
using the classical pointwise sign
\((-1)^{m-1}U_{2m}\ge0\). This sign would turn each cumulant
into a positive coefficient sum. It would give log convexity in
Gaussian precision and a particularly short semiconvex estimate
for the center dependence of high root power sums. Coupling
monotonicity would not be needed for that separate argument.

However, the original Shlosman paper's full eight-page proof was
not available from the successful reads in this intake:

- [Springer DOI 10.1007/BF01221652](https://link.springer.com/article/10.1007/BF01221652)
  supplied the official title, publication metadata and abstract;
  its requested PDF redirected to that subscription preview.
- The standard Project Euclid page and PDF URL for
  `cmp/1104114545` supplied only an empty iframe result; the
  older `download/pdf_1/euclid.cmp/1104114545` request failed.
- Root's inspected repository intake records did not supply a
  newly read copy of the original proof. In particular a file
  named `shlosman-intake-raw.json` was described as a prior tool
  response about another scope note, not the primary paper.

No attempt was made to cross a subscription barrier. No claim is
made to have read the Shlosman proof, and no claim is made that
failure to retrieve it refutes its standard theorem. The proposed
all-order positive-cumulant center proof was left unused. The
final ZT argument requires only GKS positivity of ordinary even
moments, already among the audited Ising inputs, and the scalar
Lee--Yang product. This avoids both the disputed CJN argument and
an unverified import of the Shlosman proof.

## 4. Other exploratory routes and why they did not pay the target

**Uniform-field tail pressure.** Reusing the fixed-bare-root measure
or the MR pressure window would control fields only where
\(\chi_{\rm eff}(u)/L\to0\). The bounded normalized field
\(u=\theta/\Gamma_L\) is outside that sufficient window. The
bulk measure's divergent first moment does not imply a root at
\(\lambda_{\rm bare}\asymp\Gamma_L^2\). No repetition of the
conditional magnetic-power argument was promoted to a new result.

**Support-only fourth-defect refinement.** Improving the numerical
constant in MR's scalar support/variance inequality would still
give a decaying floor of order \(\chi_L/L^3\). No sharper constant
was proved, and this route was not allowed to replace a missing
cross-scale estimate.

**Convexity of a first-zero source functional.** A possible
triangle inequality for the reciprocal first zero under addition
of positive sources was considered. It was not derived from
multivariate Lee--Yang stability. General positive diagonal
cumulants do not justify coefficientwise positivity or convexity;
the stronger signed Hessian conjectures in the old unit are not
available. No such first-zero norm or source-domain convexity is
asserted in the accepted candidate.

**Small-graph monotonicity or scans.** No finite-graph scan was run.
Such a scan would not establish the needed macroscopic current
estimate. In particular there was no repeated verification of the
already known auxiliary CJN counterexample.

**Fixed-order complex stability alone.** A small error of generating
functions on one bounded complex disk does not immediately give
relative control of a first zero whose normalized height may
grow. ZT5 instead uses increasing cumulant order and the actual
MR lower bound for the largest root, with every order-dependent
factor retained in ZT40. No Rouché argument assumes a uniformly
isolated or simple first zero.

**Generic weak root measures.** Wasserstein control alone does not
give pointwise control of arbitrary atom locations. ZT4 uses the
specific weights \(\lambda\), divides by \(\lambda\) only above
a positive cutoff, retains the finite-measure mass error, and then
uses that the resulting root counts are integers. This supplies
the ordered-root conclusion even with multiplicities.

## 5. Final route and what is actually new here

The working proof is independent of the stopped sources:

1. The original Gaussian source extends holomorphically to the
   center, with modulus envelope
   \(e^{|\operatorname{Im}c|^2/L^2}g_{L,\operatorname{Re}c}\).
   GKS and the scalar positive-source sub-Gaussian bound give the
   explicit entire-function growth estimate ZT10.
2. Fourier contour shifting in the three period-one center
   coordinates, with strip width proportional to
   \(L\sqrt{\log L}\), gives ZT13's
   \(e^{-cL\sqrt{\log L}}\) error on each fixed complex disk.
3. A common zero-free disk and Cauchy's formula control the
   center errors of **all** root power sums, with explicit
   exponential dependence on order.
4. A directly proved Jackson-kernel polynomial approximation
   turns those bounds into an error
   \(O((L\sqrt{\log L})^{-1})\) for the complete normalized
   variance-weighted root probability measure.
5. Integer root counts give the same order of displacement for
   every ordered root in a fixed nonzero normalized window.
   The actual support/variance floor then gives relative first-zero
   phase error \(O((\log L)^{3/2}/L)\), even outside that window.
6. These errors are summable along every fixed geometric scale
   sequence and bound the lattice-phase part of a first-zero
   dilation cocycle. The fixed-phase physical drift remains
   unproved, as does a nonzero critical root or a pure-power
   amplitude.

This branch makes no universal novelty claim for the analytic
tools. The contribution is the paid use of those tools for the
actual \(\Gamma_L\)-normalized source and its moving critical
root tail, with a proof that avoids unverified all-order connected
correlation inputs.

The only files written by this branch before review are its two
assigned new manuscript/attempt files. There was no git staging,
commit or push. No mathematical program or old checker was run.
Any later file identity inspection is metadata verification, not
evidence for a new mathematical inequality.
