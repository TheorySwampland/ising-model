# Complete nonauthor review of source order and critical root dilation

Unit **Ising 3.3.8**. Batch 09. Date: 2026-10-09 UTC.
Reviewer: **root / Lacia**. Manuscript author: **zero09**.

**Decision: PASS for RD1–RD43 with their stated restrictions.**
No mathematical repair was required. The source-order theorem, complete
ordered-root covariance budget, fixed-center physical-scale estimate,
positive velocity measure, real-scale extension and retained failure
were independently reconstructed. None of these results selects a
critical exponent, fixed amplitude or non-Gaussian conformal field law.

## 1. Reviewed object and independence

The accepted manuscript is
[root-dilation-batch-09.md](../work/root-dilation-batch-09.md):

- 30,180 bytes / 785 LF;
- SHA-256 08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582;
- Git blob 848916f16eb5b3327a2efb78b4341c4bca61eaa9.

The complete manuscript and the complete
[zero-attempts-batch-09.md](zero-attempts-batch-09.md)
were read without truncation. The attempt record was
12,704 bytes / 254 LF, SHA-256
a39dcae937c46a462ea33bcc651aa0d159ac21c8a22c0b92396e444aa36945d8,
Git blob fa06a0bd4ff89674315dd616154fda3c82889075.
The author's correction of a source hash and the explicit collision count
occurred before the reviewed freeze.

The reviewer assigned the physical-dilation target and communicated
source and workspace boundaries. The author independently supplied the
Cayley approximation, root comparison and velocity measure. The reviewer
provided no proof step before freeze. Work by this reviewer on QZ09 is
a separate fixed-query-count argument and is not a premise of RD09.
The original input and AGENTS.md were read completely in this batch;
AGENTS2.md was not read. No frozen manuscript or other unit was edited
during this review.

## 2. The exact finite Lee–Yang premise

The primary paper was opened directly:
David Ruelle, *Characterization of Lee–Yang polynomials*,
Annals of Mathematics 171 (2010), 589–603,
[publisher PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p16-p.pdf),
DOI 10.4007/annals.2010.171.589.

The actual relevant reading covers Section 1's disk definition and
coefficientwise product; Proposition 2(c) and its Appendix reference;
the characterization proof encountered in Sections 3 and 5;
Section 6(a)'s closure; Section 7(a)'s pair-interaction construction;
and Appendix A.1–A.4. The finite unit-disk assertion, not an interaction
derivative theorem, is the adopted premise.

The extracted appendix text loses some minus-sign glyphs. The
unit-disk case needed here can also be verified directly, avoiding
any dependence on an ambiguous sign in the more general contraction
formula. For \(q=e^{-2J}\in(0,1]\), the edge polynomial
\[
 1+q(z_x+z_y)+z_xz_y
\]
is nonzero when both variables have modulus less than one:
\[
 |1+qz_x|^2-|q+z_x|^2=(1-q^2)(1-|z_x|^2)\ge0.
\]
At a zero the second variable would have modulus at least one;
the vanishing-denominator case is harmless. The unit-disk Asano
step in A.4 follows because the two roots of
\(A+(B+C)z+Dz^2\) have modulus at least one, so \(|A/D|\ge1\);
hence \(A+Dz\) is nonzero in the disk. Applying this to each paired
variable proves closure of the coefficientwise product. Combining
the edge factors yields exactly the Ising disagreement weights;
unconnected vertices contribute \(1+z_x\). Positive normalization
does not change zeros. This checks the convention in RD9.

A screenshot request for three relevant PDF pages returned only text
placeholders, without image content. No visual inspection of those
pages is claimed. The readable text and the direct unit-disk calculation
above pay the actual premise. The rest of the general classification
or general closed-set contraction is not newly reconstructed here.

The source theorem applies to the same finite Ising function for all
nonnegative source directions. A change of edge interactions would
change that function. Nothing in this review uses CJN's disputed
auxiliary construction or an unretrieved Shlosman theorem.

## 3. Stable-polynomial root order, with all multiplicities

For RD1, the leading coefficient in \(t\) is nonzero and independent
of \(s\). Thus real specialization in \(s\) cannot produce the zero
polynomial or change its degree. Hurwitz gives absence of upper-half-plane
roots, and reality then forces all roots to be real.

For fixed upper-half-plane \(s\), all complex \(t\)-roots have
nonpositive imaginary parts. The imaginary part of the logarithmic
derivative is strictly negative in the upper \(t\)-half-plane.
Therefore \(1+\varepsilon\partial_t\) preserves stability for
positive \(\varepsilon\), and preserves the leading coefficient.

The multiplicity removal is sufficient as stated. At each application,
a root of multiplicity \(m\ge2\) survives with multiplicity \(m-1\);
away from old roots the logarithmic-derivative equation is strictly
decreasing on each gap and has only simple solutions. Thus after at
most \(d\) applications every root is simple, at every fixed real
\(s\). A simple real root extends holomorphically near that parameter.
If its real derivative were positive, changing \(s\) to \(s+i\eta\)
would move the root into the upper half-plane for small positive
\(\eta\), contradicting stability. This proves nonincrease.

Coefficientwise convergence as \(\varepsilon\downarrow0\) and the
fixed nonzero leading coefficient give convergence of all ordered real
roots with multiplicity. Passing the inequality between two arbitrary
real parameters proves RD1 for collisions as well. No global analytic
label through a collision is assumed.

## 4. The Cayley approximation and positive-ray crossing count

RD10–RD12 have the correct half-plane orientation. If
\(\operatorname{Im}h_x>0\), then
\[
 \left|\frac{1+ih_x/n}{1-ih_x/n}\right|<1,
 \qquad 1-ih_x/n\ne0.
\]
Factoring each spin's contribution therefore gives RD11 exactly.
Global spin flip removes every odd total degree, so the coefficients
are real. Even \(n\) additionally makes the leading \(t\)-coefficient
of \(F_n(ta+sd)\) deterministic and nonzero when every \(a_x>0\).
The degree is exactly \(Nn\), independent of \(s\).

The graph intersection argument covers more than the first zero.
For a positive root \(q_k(0)\), the continuous function
\(q_k(ut)-t\) is strictly decreasing for \(t\ge0\), and crosses
exactly once, no later than \(q_k(0)\). A negative starting root
cannot cross on the positive ray. Root ordering gives the ordering
of these crossings.

The manuscript's explicit multiplicity payment is valid. At a
crossing \(t_0\), monotonicity implies
\[
 |t-q_k(ut)|\ge |t-t_0|
\]
for every graph meeting there, on either side of \(t_0\). If \(m\)
graphs meet, the other factors remain nonzero, so the absolute
polynomial is bounded below by a positive constant times
\(|t-t_0|^m\). Its analytic zero order is therefore at most \(m\),
not at least \(m\). The line polynomial \(F_n(t(a+ud))\) is
even and real-rooted, has degree exactly \(Nn\), and equals one
at zero. It has exactly \(Nn/2\) positive roots counting multiplicity.
There are also exactly \(Nn/2\) positive starting graphs. Every
positive polynomial zero is a graph crossing. The total count
forces equality of order and graph multiplicity at every crossing.

This resolves the main collision risk. Merely drawing ordered root
curves would not have supplied this count.

For fixed finite dimension the approximation converges locally
uniformly to the original characteristic function. Rouché on
disjoint neighborhoods, followed by real ordering, passes each
fixed positive root with its multiplicity. Positivity regularization
\(a+\varepsilon\boldsymbol1\) then allows zero coefficients.
The zero source itself is correctly covered by appended zero
inverse-square roots.

## 5. Infinite free state, infinite sources and the exact covariance budget

For a fixed pair \(0\le a\le b\) of summable sources, the finite-box
spin sums are uniformly bounded by \(\|b\|_1\). Cylinder convergence
of the free state and deterministic source-tail control give
pointwise entire-transform convergence. The same compact exponential
bound and, equivalently, uniform continuity in the source supply
locally uniform convergence. Each finite root index therefore
passes separately by the argument above. No growing index limit
is hidden in this passage.

The fixed bounded-source factorization in MR2 gives
\(\sum_jr_j=V/2\), with no quadratic exponential. The root order
immediately yields the exact comparable-source budget RD14.

For noncomparable nonnegative sources, define \(a_-=\min(a,b)\)
and \(a_+=\max(a,b)\). Both root families lie coordinatewise between
the same ordered families for these envelopes. Hence
\[
 |r_j(a)-r_j(b)|\le r_j(a_+)-r_j(a_-).
\]
Positive summation and the variance sum convert this into
\([V(a_+)-V(a_-)]/2\). Bilinearity gives
\[
 V(a_+)-V(a_-)
 =\operatorname{Cov}(S_{a_++a_-},S_{a_+-a_-})
 =\operatorname{Cov}(S_{a+b},S_{|a-b|}).
\]
The factor \(1/2\) in RD15 is correct. Covariance Cauchy–Schwarz
supplies the last displayed bound. A signed difference cannot
replace the absolute envelope in this proof.

The Gaussian Loewner consequence concerns an ordered covariance
matrix in the source's quadratic profile:
\(Q_2\succeq Q_1\) implies \(Q_2^{-1}\preceq Q_1^{-1}\),
hence pointwise source order at the same center. It does not
require aligned principal axes or change the Ising interaction.

## 6. Whole-sequence logarithmic-scale estimate and its mass term

RD17 is the actual derivative of \(g_{L,c}/\Gamma_L\), with the
center held fixed. It retains the reference derivative
\(-k_\Gamma g/\Gamma\). The old signed Schwartz covariance envelope
applies to the positive envelope of this derivative, uniformly
over real centers; the uniform bound on \(k_\Gamma\) differentiates
the genuine reference variance, never the rounded susceptibility.

On each compact scale interval, the coefficient derivatives are
uniformly summable. Thus the pointwise inequality
\[
 |a_t-a_s|\le\int_s^t|\dot a_u|\,du
\]
and positivity of \(G\) can be combined with the covariance Hilbert
triangle inequality. This gives the uniform \(C|t-s|\) bound in
RD19 even on a long interval. RD15 then gives RD20; the independent
total-mass bound supplies its truncation at a constant.

The Wasserstein conversion RD22 is correctly normalized. For
one-Lipschitz \(f\) with \(f(0)=0\), \(xf(x)\) is \(2K\)-Lipschitz,
and \(|f|\le K\). The unnormalized difference costs
\(2K\sum|\Delta\lambda_j|/s_*\); changing the denominator costs
at most \(K\sum|\Delta\lambda_j|/s_*\). These give \(3K/s_*\).
The actual variance mass \(v\) is retained in RD23. Its inclusion
prevents a change of field normalizer from being mistaken for
convergence.

The explicit power-sum factor \(mK^{m-1}\) and the common-disk
logarithm denominator in RD24–RD25 follow by applying the scalar
mean-value bound before summing absolute differences. They do
not require simple roots or finite support of the root measure.

## 7. Positive bare-root velocity includes the full infinite tail

All Gaussian bare coefficients increase with \(t=\log L\).
Every \(r_j(t)\) is therefore nondecreasing. For \(s<t\), its
increment is bounded by \([V(t)-V(s)]/2\); smoothness of the
original variance first gives continuity and local absolute
continuity of each coordinate.

More decisively, nonnegative summation on each interval gives
\(\sum_jdr_j=dV/2\) as locally finite measures. The uniqueness
of a measure from interval values and Tonelli imply
\(\sum_jr'_j=V'/2\) on one common full-measure set. There is
no lost derivative mass at infinitely many small roots, and
no differentiation of an uncontrolled root series.

The normalization in RD29 is then literal:
\(\lambda'_j=r'_j/\Gamma^2-2k_\Gamma\lambda_j\).
Its total absolute derivative is bounded by
\(B+|k_\Gamma|v\), which is uniformly finite by the stated
original covariance envelopes. No positive sign is asserted
for normalized velocities.

The denominator \(B=V'/(2\Gamma^2)\) is strictly positive at
each finite scale: the diagonal terms \(g_x\dot g_xG(0)\)
already form a positive sum. A uniform lower bound on \(B\)
is not needed for the extension theorem; positivity and
continuity give a local positive lower bound on each compact
time interval. The manuscript does not claim more here.

## 8. The Stieltjes representation at every real scale

The positive atomic measure \(\Omega_t\) is initially defined
on the common full-measure set of root differentiability.
Its mass is exactly one by the derivative budget above.

To differentiate the logarithmic product at a fixed real field,
integrate first in time: the derivative of each logarithmic
factor is bounded by
\(\theta^2|\lambda'_j|\). The sum of these bounds is locally
integrable. Thus the product logarithm is absolutely continuous
with the claimed derivative almost everywhere. Adding
\(k_\Gamma\theta\partial_\theta p\) cancels precisely the
normalization contribution, leaving the positive resolvent
in RD31. The convention at \(\theta=0\) follows from
\(v'/2+k_\Gamma v=B\).

The original bounded summable source and its derivatives make
the left side continuous in time and field on compact intervals.
A common full-measure set can be chosen first at rational fields.
Continuity then covers all real fields. Compactness of probability
measures on \([0,K]\), and uniqueness from the complete family
of resolvents, determine a unique weakly continuous extension
to every time. It is not a choice of differentiable root labels
at exceptional times.

At a fixed time the large-field bound follows directly from
the original response identity RD33:
\[
 |\partial_tp+k_\Gamma\theta\partial_\theta p|
 \le |\theta|\,\|\dot g\|_1/\Gamma.
\]
Dividing by \(\theta^2B\) and sending \(\theta\to+\infty\)
shows \(\Omega_t(\{0\})=0\). The coefficient of this bound
is not uniform in large physical scale, so this does not
exclude an atom at zero in a limiting response measure.

The support refinement and complete monotonicity RD34 are valid.
The conditional response-deficit implication RD35 has the
correct denominator \(u(1-\varepsilon)\). Its hypothesis is
explicitly unpaid. Differentiating
\(\delta=12\sum\lambda_j^2\) gives
\[
 \delta'+4k_\Gamma\delta
 =24B\int\lambda\,d\Omega,
\]
with the stated coefficient. Continuity of both sides extends
that equality to every real scale.

## 9. Persistence, dense scales and the failed signed shortcut

RD37 and RD38 use the comparable-source root increment budget
and keep the full ratio \((\Gamma_L/\Gamma_M)^2\).
The normalized first-height inequality RD39 has the correct
direction. Integrating only the known upper bound on
\(k_\Gamma\) gives the one-sided persistence RD40.

The two-sided relative estimate RD41 genuinely has the
growing factor \(L^{5/3}\): apply the logarithmic mean-value
bound using the finite-scale lower floor at both endpoints.
It must not be described as a uniform relative estimate.

If logarithmic gaps between a convergent increasing scale
sequence shrink to zero, RD23 controls every intervening
real scale. This is a valid conditional interpolation
statement. A fixed geometric ratio has nonvanishing gap,
and the present estimate does not select a limit on it.
Nor does weak convergence of the variance-weighted measure
require \(\ell^1\) convergence of its ordered root vector:
variance can move to an increasing number of smaller roots.

The root-index evolution RD42 follows by differentiating
\(2r_j/V\) on the common full-measure set and uses \(V'>0\).
Its new-variance distribution \(w_j=2r'_j/V'\) remains
unidentified. Positivity alone closes no autonomous equation.

For RD43, the two-spin formula is exact. At \(d=0\) or
\(2\pi\), the segment \(0\le p\le\pi/2\) has positive
numerator \(\cos p+q\); along \(p=0\), all \(d\) have
numerator at least \(1-q>0\). Thus the two stated endpoints
are connected to the origin within the positive component.
Their midpoint has negative numerator \(-q\).
This rigorously defeats convexity of that component in
the full signed source space. It is neither a critical
three-dimensional counterexample nor a statement about an
unneeded positive-cone norm.

## 10. Antecedent scope and release decision

MR07's adopted fixed-source product, root convention and
critical reference comparison were reread directly in
MR1–MR14, and its complete 507-LF formal review was read.
CR08's complete adopted covariance/derivative blocks
(physical lines 251–352 and 487–536) were read, together
with the complete 289-LF formal review. A combined display
briefly truncated part of the covariance block; that exact
part was reread from the saved complete result.
The old full ancestry was not reverified without a new risk.

| Used predecessor | SHA-256 |
| --- | --- |
| MR07 manuscript | b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3 |
| MR07 formal review | b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21 |
| CR08 manuscript | 489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b |
| CR08 formal review | f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f |

ZT08's phase result is continuing context, previously fully read
and independently reviewed by this reviewer. It is not a premise
of the new source order or physical-scale argument; its entire
proof was not rerun for this review. Ruelle's primary finite
Lee–Yang theorem was checked in the scope recorded in Section 2.

No mathematical program was executed, and no old checker was
rerun. Byte/hash inspection and source retrieval are provenance
operations. This review leaves the author's main file unchanged.

The reviewed result is an original-model source-order theorem
and a quantitative physical-scale root estimate. The positive
response representation is also unconditional at each finite
scale. A centered scale cancellation, recurring positive
critical root floor, full-sequence scalar or field selection,
fixed pure-power amplitude, all mixed Schwartz moments, full
OS properties and finite-image Möbius covariance remain
unproved. The PASS applies to the exact object in Section 1
and does not promote those open obligations to consequences.

