# Complete nonauthor review: periodic conditional covariance, batch 12

Unit **Ising 3.3.8**. Manuscript author: **audit_geometry**.
Assigned independent reviewer: **audit_scale**.
Date: 2026-10-11 UTC.

**Decision: PASS after two explicit source-scope amendments.**
The complete PC1--PC42 manuscript, all its boundary/source sections and
the complete attempt record were read. The reviewer reconstructed the
period-seven Fourier calculation, actual conditional covariance,
contact coefficient and remainder, finite jets, and amplitude
composition. The two requested amendments identify an already used
susceptibility bound and the fixed-center form of an already used
amplitude theorem. The author made those amendments; no formula changed.

## 1. Frozen objects and review independence

The PASS decision binds the following final files:

| Object | SHA-256 |
|---|---|
| [periodic-schur-comparison-batch-12.md](../work/periodic-schur-comparison-batch-12.md), 27,294 bytes / 678 LF | 82a1513060b9374780e6e7e041df3096bdc6a3cd234588a002d4ca3198093ac4 |
| [periodic-attempt-batch-12.md](periodic-attempt-batch-12.md), 8,862 bytes / 167 LF | 82cee2d9ef76ca81379cc94e35b6166d2ddb4dcfa6859cf6beddff6be25a4f86 |

The initially read PC main had SHA-256
3cae81e0e047f541c0651bddd6ad37ba6770ab695871211ec06b9fe08c4fe873.
The reviewer then requested:

1. PC38 must identify PR08 PR2 for its quantitative susceptibility
   lower bound, rather than leave it under the SC09/AR10 general
   interface list.
2. PC42 keeps an arbitrary fixed real center. PR08 PR39 is originally
   centered at zero, so the actual fixed-center extension AR10
   AR41--AR43 must be named and read.

Both final amendments and the corresponding reading ledger were
rechecked. The source formulas supply exactly those two interfaces.
The reviewer did not contribute to the formation of the Fourier,
contact or composition proof before its author draft was complete.
Review suggestions about source scope are recorded as review, not as
another independent proof of the inherited ancestors.

Only this review file was written by the reviewer for this review.
No author or other-unit file was edited by the reviewer. No numerical,
symbolic, finite-graph or old mathematical checker was run.

## 2. Source intake and retained hypotheses

The complete period-seven ancestor
[PD main](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/periodic-decimation.md)
and complete
[PD review](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-periodic-decimation.md)
were read at the common initial main snapshot. The main Git blob is
3bf5b071186c27b871150722e05f392ff5f60def. Its actual infinite conditional
identification and signed-source localization statements agree with
the adopted PC2--PC5 interfaces.

The degree-five numerical transmission bound is inherited through the
specified PD/MP chain. This review does not claim a fresh reading of
the whole multi-port ancestor, its FSS primary source, or its Watson
certificate, and does not rerun that certificate.

The primary infrared source
[Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)
was freshly opened at Section 5.2, including (5.7)--(5.14) and
Proposition 5.2. The relevant result is the subcritical
nearest-neighbor infrared domination in dimension greater than two.
Its four-dimensional Gaussian conclusion is not an input.

The following own-unit source passages were read at their actual
scope: SC09 Sections 1--3, including SC2 and SC10--SC11; AR10
AR1--AR5 and the complete AR41--AR43 fixed-center amplitude argument;
PR08 Section 1 including PR2 and Section 7 through PR41. The proof
below checks the new composition algebra and adopts those previously
established source interfaces. It is not a fresh complete review of
every prior manuscript.

All expectations remain in the named infinite critical free,
zero-field, unit-coupling nearest-neighbor state. The retained law is
its actual marginal on S. Conditional Q mixing is not trace-law
mixing. Sources may be signed real Schwartz functions, N ranges over
all sufficiently large real values, and the lattice-coordinate center
is fixed during differentiation. No proposed anomalous exponent is
assumed in PC16--PC42.

## 3. PC1--PC15: actual spectrum and all seven aliases

The residues of \(0,\pm e_1,\pm e_2,\pm e_3\) under
\(x\mapsto x_1+2x_2+3x_3\bmod7\) are all seven residue classes.
Therefore the closed stars are a genuine partition. With
\(D_*=\{0,\pm e_1,\pm e_2,\pm e_3\}\),

\[
\sum_x\bar f_N(x)e^{-ipx}
=\left(\sum_{d\in D_*}e^{-ipd}\right)
  \sum_{s\in S}f((s-c_0)/N)e^{-ips}.
\]

The indicator of S supplies a factor \(1/7\), exactly cancelling the
factor 7 in the displayed form factor. This gives PC13 with all seven
shifted copies, not a single low-frequency approximation.

At zero, the symmetric star gives \(h(0)=1\) and \(\nabla h(0)=0\).
At every nonzero alias, the complete sum of seventh roots of unity
vanishes. Hence \(1-h=O(|p|^2)\) near zero, while \(h\) has at least a
first-order zero near each of the six nonzero aliases. Their torus
locations are distinct and stay a fixed positive distance apart.

For PC9, each subcritical spectral density is dominated by one
\(C/\mathcal E\) when \(\beta\ge\beta_c/2\). In dimension three that
majorant is integrable. Finite free-box two-point correlations are
continuous in \(\beta\) and increase in both volume and \(\beta\).
Commuting those two suprema proves their subcritical pointwise limit
is the specified critical free correlation. Their mass-one spectral
measures therefore converge weakly, because their Fourier
coefficients converge and trigonometric polynomials are dense.
The common integrable measure domination passes through weak
convergence. This proves the critical density statement without
assigning an absolutely convergent critical Fourier series or adding
a critical uniqueness premise.

The Poisson formula retains the phases from the real center; their
moduli are one. Choosing sufficiently many fixed Schwartz derivatives
gives the displayed uniform PC14 bound, including the full reciprocal
lattice tail. Its rescaled integrals give respectively

\[
\int|F_N|^2=O(N^3),\qquad
\int |p|_{\mathbb T}^2|F_N|^2=O(N),\qquad
\int |p|_{\mathbb T}^{-2}|F_N|^2=O(N^5).
\]

The last expression is integrable at zero in dimension three. These
are the correct three powers needed later.

**Decision: PC1--PC15 pass.**

## 4. PC16--PC26: signed relocation and the common observable

On the central torus ball, squaring the \(O(|p|^2)F_N\) term and
multiplying by the infrared weight \(O(|p|^{-2})\) leaves
\(O(|p|^2)|F_N|^2\), whose integral is \(O(N)\).
Every wrongly centered Fourier bump on that ball is
\(O_m(N^{3-m})\).

On a nonzero alias ball, the spectral weight is uniformly bounded.
The matching bump carries the first-order form-factor zero, so its
squared integral is again \(O(N)\). The remaining six bumps have
the rapid bound. Outside all seven balls every bump is rapid and
the spectral weight is bounded. The finite sum-of-squares inequality
therefore proves PC16. This uses the signed relocation coefficients
before any absolute-envelope bound; an envelope alone would lose
this order.

Cauchy--Schwarz with the \(O(N^5)\) variance of a smooth original
source gives the \(O(N^3)\) cross covariance. Two relocation sources
give \(O(N)\). Expanding
\(\bar M(f)=M(f)-M(d(f))\) gives PC18 with the stated signs.

The averaged conditional covariance K is positive semidefinite and
entrywise nonnegative. PD's symmetric row bound gives its
\(\ell^2\) operator norm at most \(C_*\), also for real signed
coefficients. Total covariance is exact. The squared common-cell
coefficient sum is seven times a sublattice sum of squared source
values, hence \(O(N^3)\). Therefore PC22 and PC23 follow for the same
source-independent \(\Psi_s\), on the same original trace law.
Only the conditional-projection loss before relocation is a positive
semidefinite difference; the main text correctly does not assign that
sign to the full comparison.

Dividing by the original reference variance \(N^3\chi_{\lceil N\rceil}\)
gives PC24, with no pure-power normalization substituted.

For localization, the needed positive envelope variance \(O(N^5)\)
can be checked directly from the polynomial spatial tail: dominate
successive annuli by boxes of radii \(2^{j+1}N\), use the inherited
box variance \(O(r^5)\), and sum their \(L^2\) norms with coefficients
\(O(2^{-8j})\). The series converges. This also handles the
non-smooth absolute common-cell source without a differentiability
assumption on that source.

PC4 then gives an \(L^2\) localization error
\(O(\epsilon_RN^{5/2})\). The covariance difference between U and its
local approximant is
\(O((\epsilon_R+\epsilon_R^2)N^5)\), proving PC25.
The stated radius makes \(\epsilon_R=O(N^{-3}\log^3 N)\);
its contribution is \(O(N^2\log^3N)=O(N^3)\).
The physical radius tends to zero. No derivative of this integer
radius is used.

The Schur-complement warning has the correct direction. Projection
onto all trace-measurable square-integrable variables has a smaller
residual than projection onto a finite linear span of retained spins.
An upper bound on the former cannot be promoted to an upper bound
on the latter.

**Decision: PC16--PC26 and the Schur boundary pass.**

## 5. PC27--PC34: contact coefficient and its remainder

The residual variables have zero conditional mean, so their
covariance is precisely K and they are orthogonal to all
trace-measurable \(L^2\) variables. Simultaneous S-translation
invariance and covariance symmetry imply \(q(-z)=q(z)\).
Entrywise positivity implies \(q(z)\ge0\). The displacement between
two star points differs from their center displacement by at most
two lattice steps, so the inherited exponential estimate gives an
exponential bound on q and all its polynomial moments.

The equality between the two sums defining \(\gamma\) uses the
partition of every \(y\in\mathbb Z^3\) as \(z+e\), with
\(z\in S,e\in D_*\). The factor \(1/7\) is the sublattice density.
For \(x\in Q\), the single-site DLR conditional mean before averaging
over the other spins has modulus at most \(\tanh(6\beta_c)\).
The tower property gives the same bound for \(m_x(\tau)\).
Therefore each of the six Q representatives contributes at least
\(\operatorname{sech}^2(6\beta_c)\) to its own diagonal K entry.
All other terms are nonnegative. This verifies both strict positivity
and the lower coefficient in PC28. Six row-sum bounds give its upper
coefficient.

For PC30 the relevant product is \(f(u)g(u+z/N)\). Every fixed
derivative has an \(L^1\) bound uniform in the shift, by putting the
f derivative in \(L^1\) and the g derivative in \(L^\infty\).
Poisson summation on the covolume-seven sublattice therefore has a
uniform \(O(N^{3-m})\) remainder for fixed \(m>3\), including all
real centers. This uniformity permits summation against q.

Averaging z and \(-z\) removes the first Taylor term. The second
derivative remainder is at most \(C|z|^2/N^2\), valid even for
large z because the global second derivatives of g are bounded.
The finite second moment of q makes the total error \(O(N)\).
This proves PC29 with the displayed normalization.

The total original/coarse covariance difference also contains the
two original-relocation cross terms minus the relocation-relocation
term. PC31 has exactly those signs. Under the current PC inputs
that additional term is merely \(O(N^3)\); the manuscript correctly
does not absorb it into an \(o(N^3)\) contact remainder.

After multiplying by \(N^{-3/2}\), the residual covariance is
\(\gamma\int fg+O(N^{-2})\). Its cross covariance with a
variance-normalized original source is bounded by
\(CN^3/(N^{3/2}\Gamma_N)=C\chi_{\lceil N\rceil}^{-1/2}\).
The proposed pure-power cross bound is
\(O(N^{\Delta-3/2})\), which vanishes throughout the requested
range. Neither assertion identifies a limiting residual law or
proves independence.

**Decision: PC27--PC34 pass.**

## 6. PC35--PC42: actual jets and absolutely summable scale error

The same \(\Psi_s\) is used for every N. Differentiating only the
absolutely summable source arrays gives PC35 in every fixed
\(L^p\), with the real center held fixed. Thus a fixed derivative of
a covariance difference is a finite binomial sum of the already
estimated bilinear differences. This proves PC36 without
differentiating a big-O estimate.

For the Gaussian, every fixed source derivative is a polynomial
times the Gaussian and is dominated by a fixed multiple of a wider
Gaussian. Positivity of the original two-point function and the
fixed-ratio variance bound give all required numerator and variance
jets. The exact reciprocal differentiation formula then bounds every
fixed derivative of \(1/V\) by \(C_j/V\). Combining it with PC36
yields \(D^j((W-V)/V)=O(\chi^{-1})\). Eventually W is positive,
and the ordinary derivative formulas for \(\log(1+(W-V)/V)\)
give PC39 for every fixed order. No derivative of the rounded
susceptibility function was taken.

The speed is exactly the source-derivative variance divided by the
source variance, minus the squared logarithmic slope. Applying the
same bilinear and reciprocal-jet calculation to
\(\mathscr Dg,\mathscr Dg\) proves PC40. It is a covariance
calculation for the actual nonlinear observable; no finite-tilt
Ising, GHS or Lee--Yang property of \(\Psi\) is required.

The explicit PR2 lower bound now pays
\(\chi_{\lceil e^t\rceil}^{-1}=O(e^{-4t/3})\).
Therefore the speed difference, and every claimed fixed jet error,
is absolutely integrable in logarithmic scale. Positivity of the
original speed implies eventual positivity of the coarse speed.

The amended citation AR41--AR43 supplies the actual fixed-center
identity
\[
s_c=3-k_c+\tfrac12k_c'+e_c,\qquad e_c\in L^1(dt).
\]
Its original proof keeps the slope endpoint. If the log amplitude
converges, bounded second derivative makes its first derivative
converge to zero. Conversely, convergence of the centered speed
primitive yields convergence of \(b-b'/2\); the actual bounded
slope excludes the exponentially growing homogeneous solution and
recovers b from the one-sided exponential integral. PC39 equates
the original and coarse amplitude limits, and PC41 changes the
centered primitive by an absolutely convergent integral.
This proves PC42 without deleting an endpoint or presuming a
limit of the slope.

**Decision: PC35--PC42 pass with the two recorded source-scope
amendments.**

## 7. Final scope decision

The new paid results are the signed periodic relocation norm, the
two-point comparison for PD's same source-independent observable,
the quantitative conditional contact covariance, and the explicitly
credited finite-jet/amplitude composition. The earlier PD field
transfer and conditional-projection loss are not reassigned as new.

The manuscript does not prove a contraction of an iterated map.
The actual induced trace interaction is many-body; \(\Psi_s\) is a
bounded nonlinear function of the retained configuration, not a
nearest-neighbor Ising spin. Coordinate relabeling does not change
those facts. The original exponent, pure-power amplitude, signed
scale cancellation, non-Gaussian witness, full field convergence and
full OS/Möbius conjunction remain unpaid.

**Final mathematical decision: PASS for the complete frozen
PC1--PC42 manuscript at the stated adopted-input scope.**
This review is analytic reconstruction and precise source checking;
it does not certify an ancestor that was not freshly read or
claim a machine-checked theorem.

