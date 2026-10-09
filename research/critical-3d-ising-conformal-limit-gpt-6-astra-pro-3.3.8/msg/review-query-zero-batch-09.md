# Complete nonauthor review of fixed-count query Lee–Yang preservation

Unit **Ising 3.3.8**, batch 09. Reviewer: **zero09**.
Author of the reviewed proof: **root / Lacia**.
Date: 2026-10-09 UTC.

**Decision: PASS for Theorems QZ1--QZ3 and QZ1--QZ24, with their displayed
scope.** Fixed deterministic counts preserve the scalar Lee--Yang property
for the actual original-spin sampler. The compact-complex error, the complete
weighted-root comparison including its explicit mass at zero, the positive
window consequence with multiplicities, and the Poisson failure are valid.

One application-scope correction was requested and incorporated before this
verdict. Section 5 now uses the unit's existing fixed reference \(\psi\),
which is at least one on a unit cube. An arbitrary nonzero compact smooth
source could miss every lattice site at a small real scale and make its
normalizer zero. The correction changes no scalar theorem or large-scale
estimate. There is no remaining mathematical correction requested.

## 1. Exact accepted object and independence

The accepted complete manuscript is
[query-zero-batch-09.md](../work/query-zero-batch-09.md):

- **18,718 bytes / 451 LF**;
- **SHA256:** `d557df5786f9c097eb7af28a15bdd5389e5d278fdbe9feece2cc812de958b909`;
- **Git blob:** `044bf913d7da7efe31a1dfdc7714e93795da2da9`.

The first complete 449-LF manuscript was read untruncated. The entire
mathematical argument was assessed, then the Section 5 replacement was
read directly and its fixed-reference convention checked against
Section 4 of the linked amplitude setup. The final byte identity above was
computed after the replacement. This verdict binds that object.

Root supplied the QZ construction and proof independently. Before seeing
its complete draft, zero09 received only its topic: fixed-count original
queries, Jensen polynomials, and a distinction from physical dilation.
Zero09's separate source-order and physical-dilation manuscript RD09
was completed and frozen before undertaking this review. RD09 is not
a premise of QZ and is not certified by this report. The Section 5
scope request arose during the independent review, not joint authorship
of the query argument.

The repository AGENTS.md and the unit's ENTRY.md, input/problem.md and
input/README.md were fully read at the start of this branch. AGENTS2.md
was not read. The target still concerns the exact critical free state,
fixed pure-power normalization, full-sequence field and moment limits,
non-Gaussianity, the stated OS requirements and finite-image conformal
covariance. A scalar research normalization in QZ does not replace it.

## 2. Predecessors and source scope

The complete RQ08 manuscript and its complete formal nonauthor review
were read for this assignment. The adopted parts include the countable
conditional sampler, the actual-spin/repeated-location interpretation,
the conditional moment and Hoeffding bounds, all-real source comparisons
and the finite-noise critical-budget calculation. Its common signed
Schwartz-field reconstruction is read for scope, not promoted to a
multivariate Lee--Yang assertion.

The MR07 bounded-source product, root normalization and scale-comparison
arguments were read directly in their adopted range, and the complete
507-LF formal review was read. An earlier combined read had truncated
output and was not counted as complete; the adopted range and complete
review were subsequently obtained without truncation. No bulk bare-root
density, Abel inversion, or assertion about a growing normalized tail
is used here.

The complete ZT08 manuscript and complete formal review were read,
including ZT24--31's Jackson-kernel approximation, coefficient cost,
moment conversion, unequal masses and root-window counting. The CR08
variance-envelope and real-center scope used to check the Gaussian
application were read in their precise adopted passages, with its
complete formal review. The fixed-reference condition in the amplitude
setup was read directly for the Section 5 correction; no new claim about
its other sections is made.

The predecessor identities inspected in this branch are:

| Object | Bytes / LF | SHA256 |
| --- | --- | --- |
| RQ08 proof | 24,846 / 559 | `9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652` |
| RQ08 review | 16,833 / 349 | `42aaaa6404fa50e358439a1640a8bae8f5a94171478858d2863b38d56f283885` |
| MR07 proof | 36,456 / 858 | `b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3` |
| MR07 review | 23,923 / 507 | `b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21` |
| ZT08 proof | 24,136 / 727 | `dbbf0af9116af325da2a17d31e61e55ffcfff7126821589404fe3f91f7bbec4a` |
| ZT08 review | 11,382 / 212 | `66ab6dc9581bce6508b642e1f634ff7c5e44077767ae64d78167eb19384a3050` |

The primary Jensen sources were independently retrieved:

1. Cormac O'Sullivan, *Zeros of Jensen polynomials and asymptotics for the
   Riemann xi function*, [author PDF](https://fsw01.bcc.cuny.edu/cormac.osullivan/Research/xi-revised.pdf).
   Section 3.1, including Theorem 3.1 and its differential-operator proof,
   was read completely. It supplies the classical real-root-preserving
   operator and reciprocal Jensen mechanism. No asymptotic xi result is
   needed.
2. Dimitar K. Dimitrov, *Lee--Yang measures and wave functions*,
   [arXiv PDF](https://arxiv.org/pdf/1311.0596).
   The retrieved PDF explicitly identifies **1311.0596v1, 4 November 2013**.
   Section 3.1's definitions and Lemma 1, and Section 3.3's moment formulas
   were read. Its direct moment/Jensen antecedent confirms the relevant
   interpretation. Its orthogonal-polynomial equivalences are not imported.

The explicit `/pdf/1311.0596v1` retrieval was disabled, and the HTML-v1
fallback returned an internal error. The unversioned PDF then succeeded
and displayed v1 in the document itself. No unseen newer revision is
claimed. The source reading was scoped to the actual adopted arguments;
seeing other theorem statements in extraction does not certify them.
The scalar proof below also checks the manuscript's finite-support case
directly, without relying on an all-orders positive Hankel determinant
assumption from the orthogonal-polynomial setup.

## 3. The countable original-spin sampler: QZ1--QZ5

Summability makes \(X=\sum_xa_x\sigma_x\) a bounded measurable random
variable, with \(|X|\le B\). Thus \(B\ge1\) follows from \(EX^2=1\).
The probabilities \(a_x/B\) define a literal probability distribution
on the countable lattice after removing zero coefficients.

Conditional on a fixed full spin configuration, independent locations
produce independent draws from its deterministic marked population.
A repeated location returns its original spin. This does not conflict
with conditional independence, and it makes no assertion about
independence of spins at distinct fixed sites. Exactly,
\[
 E_J\sigma_{J_\ell}=X/B,\qquad
 E_J\sigma_{J_\ell}^2=1.
\]
The conditional mean and variance of \(Z_N\) are therefore
\[
 E_JZ_N=X,\qquad
 \operatorname{Var}_J(Z_N)=\frac{B^2-X^2}{N}.
\]
Averaging gives \(EZ_N^2=1+(B^2-1)/N\), including \(N=1\).
The conditional exponential formula is the product of \(N\) identical
one-draw factors. Absolute boundedness pays the countable sum and
every complex exponential without a volume limit.

The centered Hoeffding bound with range length \(2B\), followed by the
original Gaussian domination, gives QZ5 with variance proxy
\(1+B^2/N\). It is harmless that this proxy exceeds the exact variance
by \(1/N\). The scalar \(Z_N\) is symmetric under simultaneous spin flip.
The query record counts draws and uses no more than \(N\) distinct spins.

## 4. Exact finite-count zeros: Theorem QZ1

For fixed \(N\), the operator identity is exact:
\[
 H_M(D)x^N=x^N\mathcal J_N(H_M;1/x).
\]
Both sides have coefficients
\({N\choose k}H_M^{(k)}(0)\) in degree \(N-k\).
The leading coefficient is \(H_M(0)=1\), so an identically zero
operator output cannot occur. Factoring \(H_M\) reduces real-rootedness
to \(P'-rP\). The gap logarithmic derivative, outer-root count when
\(r\ne0\), and Rolle's theorem when \(r=0\) cover that step; limits of
fixed-degree polynomials cover repeated roots.

Local uniform convergence of \(H_M\) pays convergence of every one of
the finitely many derivatives used. The limiting operator polynomial
remains monic of degree \(N\) and real-rooted. Reversing it cannot create
finite nonreal zeros when zero roots cause degree loss. Consequently
\(\mathcal J_N(F;it)\) is real-rooted, including odd \(N\).
At \(N=1\) it equals the constant one.

For \(w=u+iv\), \(u\ne0\),
\[
 \operatorname{Re}\tanh w
 =\frac{\sinh(2u)}{\cosh(2u)+\cos(2v)}
\]
has the sign of \(u\), and \(\cosh w\ne0\). QZ8 is therefore nonzero
in both open half-planes. The original entire expression QZ4, rather
than its meromorphic factorization, handles imaginary-axis poles of
\(\tanh\). No step assumes simple zeros.

Since \(|Z_N|\le B\), its entire moment generating function has order
at most one. Its zeros occur in imaginary pairs, with reciprocal
squares summable. Pairing the genus-one canonical factors gives
\(1+\lambda_{N,j}z^2\). The remaining linear exponential is removed
by evenness, the constant is one, and exponential type forbids a
quadratic Gaussian factor. Differentiation at zero gives exactly
\[
 \sum_j\lambda_{N,j}=\frac12 EZ_N^2
                   =\frac{1+v_N-1/N}{2}.
\]
This applies to the law of the actual observation, which has finite
support even when the location distribution is countable. It does
not require that observation law itself to be an Ising Gibbs measure.
It also does not replace an original tilt by \(X\) with a tilt by \(Z_N\).

## 5. Complex error, all admissible sources: Theorem QZ2

The condition \(N\ge c_0B^2\) makes
\(|Bz/N|\le A/\sqrt{c_0N}\) on the chosen fixed disk.
For \(N\) above a fixed threshold, both logarithms in QZ10 use one
analytic branch near one, uniformly in \(|m|=|X|/B\le1\).

The three Taylor costs after substitution are
\[
 \begin{split}
 N|w|^4&\le C_{A,c_0}/N,\\
 N|m||w|^3&\le C_{A,c_0}|X|/N,\\
 Nm^2|w|^2&\le C_A X^2/N.
 \end{split}
\]
The conditional binomial correction
\(-z^2X^2/(2N)\) is retained in the remainder; omitting it from the
comparison Gaussian does not claim exact conditional variance.
The remainder is pointwise bounded by
\(C(1+|X|+X^2)/N\), and also by a fixed constant because
\(|X|\le B\) and \(B^2/N\le c_0^{-1}\). Thus exponentiating it is
legitimate without a source-dependent exponential loss.

Original sub-Gaussianity uniformly bounds
\(E[e^{A|X|}(1+|X|+X^2)]\). Multiplying by
\(e^{zX+v_Nz^2/2}\) and averaging gives the displayed \(O(1/N)\)
error throughout the complex disk. The remaining bounded integers
\(N\) are covered by QZ2 and QZ5 after increasing the constant.
This is an all-source estimate at an actual finite budget. It does
not assume \(v_N\) converges, nor extend the disk with scale.

## 6. Complete weighted roots and the mass at zero: Theorem QZ3

Both actual root measures have finite mass and support in the stated
common interval. Specifically,
\[
 s_N\ge\tfrac12,\qquad t_N-s_N=\frac1{2N},\qquad
 s_N\le t_N\le K.
\]
The comparison measure \(\nu_N\) has mass \(t_N\). Its added atom at
zero accounts for the Gaussian quadratic term and is not an additional
finite-height zero of \(F_N\).

On \(|z|\le(4K)^{-1/2}\), summing the absolute factor logarithms gives
\[
 \sum_j|\log(1+\lambda_jz^2)|
 \le\frac{|z|^2\sum_j\lambda_j}{1-K|z|^2}\le\frac13.
\]
The same bound holds with the additional Gaussian term because its
mass and the original root mass sum to at most \(K\).
Both entire functions lie in the disk around one used in QZ16.
This pays the logarithm comparison before applying Cauchy's estimate.

The coefficient of \(z^{2m}\) in a root-product logarithm is
\((-1)^{m+1}S_m/m\). Therefore QZ17 has the exact factor
\(m(4K)^m/N\). The Gaussian term affects only \(m=1\), and the exact
mass discrepancy there is \(-1/(2N)\). This distinction is necessary:
an atom at zero contributes to the mass of a weighted root measure
and contributes zero to each strictly positive power moment.

After normalizing the two positive measures and scaling by \(K\),
the degree-\(j\) moment uses \(S_{j+1}\), not \(S_j\).
QZ17 and the lower bound on both masses give QZ18 with constants
uniform in \(j\). The degree-zero normalized discrepancy is exactly
zero. The already reviewed Jackson approximation has error \(C/n\),
degree at most \(2(n-1)\), and monomial coefficient cost \(C7^d\).
Multiplying this cost by QZ18 gives \(C(d+1)28^{d+1}/N\).
Choosing \(n\) as a sufficiently small multiple of \(\log(e+N)\)
pays the claimed Wasserstein error. Bounded \(N\) is harmless on a
fixed compact interval.

To return to unequal finite masses, write the integral difference as
\(s_N\) times a probability-measure difference plus
\((s_N-t_N)\int h\,d(\nu_N/t_N)\).
This pays exactly the separate \(O(\|h\|_\infty/N)\) term in QZ14.
A constant test function checks its necessity. The signed corrected
measure \(\mu_N-v_N\delta_0/2\) need not be positive; the manuscript
preserves that qualification.

### Multiplicities and the positive root window

Let the \(j\)-th descending roots in the two sequences be \(u>v\ge a\),
with \(\delta=u-v\). Put
\[
 f(\lambda)=
 \begin{cases}
 0,&\lambda\le v,\\
 (\lambda-v)/\delta,&v<\lambda<u,\\
 1,&\lambda\ge u,
 \end{cases}
 \qquad h(\lambda)=f(\lambda)/\lambda,
\]
with \(h=0\) near zero. In the sequence whose \(j\)-th root is \(u\),
the first \(j\) entries contribute at least \(j\) to
\(\sum f(\lambda_k)\). In the other sequence, only its first \(j-1\)
entries can contribute, and each contributes at most one. Hence the
two weighted integrals differ by at least one. This count remains
valid when either endpoint or interior roots have multiplicity.

On \((v,u)\),
\(h'(\lambda)=v/(\delta\lambda^2)\), so its absolute value is at
most \(1/(a\delta)\). Above \(u\), \(|h'|=1/\lambda^2\le
1/(a\delta)\), since \(u\ge a\) and \(u\ge\delta\).
Also \(\|h\|_\infty\le1/a\). The atom at zero contributes nothing.
QZ14 therefore bounds the integer gap by
\[
 \frac{C}{a\delta\log(e+N)}+\frac{C}{aN}.
\]
For large \(N\), this proves the claimed absolute root displacement;
increasing \(C_{a,c_0}\) covers bounded \(N\).
There are finitely many roots above \(a\), since their weighted mass
is bounded. No infinite-root count has been taken without truncation.

The conclusion requires both ordered roots to be in the displayed
positive window. It provides neither a persistent root in that window
nor a relative first-root bound if the largest root can tend to zero.

## 7. Actual spatial scale and scalar scope: QZ19--QZ22

The amended reference is nonnegative and bounded below on a unit cube.
For every real \(L\ge2\) it samples a nonempty macroscopic lattice cube,
so \(A_L>0\). The reviewed variance and sampled-mass comparisons give
\(B_L^2\asymp L^3/\chi_{\lfloor L\rfloor}\). The lower susceptibility
bound of order \(L^{4/3}\) and upper bound of order \(L^2\) give the
stated interval \(cL\le n_*(L)\le CL^{5/3}\).
Constants on any initial compact scale interval can be absorbed with
this nondegenerate fixed reference. The Gaussian's real-center
comparison has the separately checked uniform scope; no phase average
or integer-only scale is introduced.

If \(N_L/B_L^2\to q>0\), QZ2's budget condition holds with some fixed
\(c_0>0\) for all sufficiently large real \(L\). Moreover
\(N_L\asymp n_*(L)\), hence \(\log N_L\asymp\log L\).
The finite-scale estimates then give QZ21 without selecting a favorable
sequence of lattice spacings.

Under a subsequential original root-probability limit \(\Pi\), the
query probability limit is
\[
 \frac{q\Pi+\delta_0}{q+1}.
\]
The inverse affine map is unique when \(q\) is fixed. If the query
probabilities alone converge, compactness of the original probabilities
and injectivity show that all their subsequential limits coincide.
This is an equivalence of scalar-root subsequential ambiguity, not
a proof that either family converges.

The finite-measure version has the added mass \(1/(2q)\), which gives
the same added logarithmic quadratic \(z^2/(2q)\).
An atom already in \(\Pi\) at zero remains an original possibility.
Subtracting known query noise supplies no mass away from zero.
The common signed-Schwartz RQ sampler has a different sampling law;
the reviewed scalar positive-source theorem does not certify a
multivariate Lee--Yang random field.

## 8. Exact Poisson obstruction: QZ23--QZ24

Given the full original configuration, Poisson summation of the same
one-draw generating factor gives QZ23 exactly. The bound
\(|Z_{\rm P}|\le BM/N\) and the Poisson exponential moments justify
entireness on every compact complex set.

The original bounded nonzero \(X\) has positive even moments of every
order. Its moment generating function is therefore not a polynomial.
The fixed-source product QZ2 has no Gaussian exponential, so a finite
set of factors would be impossible. Its infinitely many imaginary
zero heights have no finite accumulation and are unbounded.

For any height \(\alpha>N/B\), the specified point \(z_\alpha\) has
strictly positive real part and satisfies
\[
 \frac NB\sinh(Bz_\alpha/N)
 =\frac NB\,i\cosh\!\bigl(\operatorname{arcosh}(\alpha B/N)\bigr)
 =i\alpha.
\]
The exponential prefactor in QZ23 never vanishes, and the second
factor does vanish there. This proves actual off-axis zeros at every
finite Poisson mean \(N>0\), for every source satisfying QZ1.
It is a failure of this random-count observation channel. It changes
no assertion about the original Ising partition function.

## 9. Outcome, remaining obligations and verification record

The complete new result controls the query-count change at one
original spatial scale. It preserves all finite-count scalar zeros,
quantifies the complete weighted-root effect of the sampling noise
and identifies a genuine obstruction to Poissonization.

This report does not certify convergence under physical dilation,
a fixed pure-power amplitude, an original non-Gaussian root floor,
the full field or all mixed moments, OS clustering, smooth separated
kernels, Euclidean or special conformal covariance. It does not turn
MR's vanishing finite-scale root bound into a positive limiting one.
The original task remains open and unrefuted.

No numerical experiment, mathematical checker, simulation, or old
checker rerun was used. The assessment consists of the exact
conditional identities, root geometry, coefficient bounds and source
checks described above. Metadata was computed with `uv run python`.
One metadata-only call initially used a shortened nonexistent RQ
filename and returned `FileNotFoundError` after printing the QZ
identity. The actual filename was found with `rg --files` and the
metadata call was corrected; no file was mutated by that failure.

Only this new review file was written for this assignment. The
reviewer did not edit the author's main manuscript, frozen
predecessors, rules or another unit, and performed no git operation.
The author's one scope correction is recorded in Section 1 and bound
by the final identity there.

