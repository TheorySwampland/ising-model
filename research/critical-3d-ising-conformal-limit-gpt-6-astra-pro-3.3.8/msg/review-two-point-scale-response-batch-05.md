# Complete nonauthor review of the two-point scale response

Unit **Ising 3.3.8**, batch 05. Reviewer: **root**. Author: **curvature05**.
Review date: 2026-10-09 UTC.

**Disposition: PASS for the exact version below, without a required mathematical
correction.** This is a complete, nonblind, nonauthor review of
[two-point-scale-response-batch-05.md](../work/two-point-scale-response-batch-05.md).
The reviewer gave the author a scope reminder about radial autocorrelation and
pointed out relevant peer priority. The reviewer did not derive or write TP's
center separation, radius identities, two-width identity, Tauberian argument,
or comparison covariance. Those scope and provenance comments are not counted
as independent mathematical contributions to the author proof.

| Identity | Reviewed frozen object |
| --- | --- |
| UTF-8 bytes / literal LF | 27,503 / 741 |
| SHA256 | `fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab` |
| Git blob SHA1 | `83d66debbf7ea1c9f3c2835690b296813972484e` |
| Complete reading | Physical lines 1–270, 271–530, and 531–741, with no truncated result |

The full repository AGENTS and the three own-unit inputs were reread at the
start of this batch. Their complete problem remains the target. The Gaussian
covariance comparison in Section 7 is a scope test; it is not a
critical Ising counterexample.

## 1. Scope, ancestry, and the two positive laws

Every unconditional TP calculation uses the same original infinite-volume
critical free two-point function, with translation invariance, evenness,
nonnegative entries, and positive definiteness. These properties hold before
introducing the Gaussian observation. The normalization of the eventual field
is still the already fixed compact reference. The torus measure has mass one
because G(0)=1. It need not have a density and G need not be summable.

TP4 correctly extends that measure periodically from a half-open cell. Poisson
summation of the summable lattice Gaussian may be integrated against a finite
positive torus measure, giving the stated full-space integral over every alias.
The prefactor is `(2 pi)^(3/2) L^3`. Compact positive L intervals give a summable
majorant for every fixed derivative on both sides.

The spatial derivative of log H is `2 E T`; the spectral derivative of log Z
is `-2 E S`. Consequently their means sum to 3/2 exactly. The two moment
generating formulas are also correct: the spatial one uses
`H(L/sqrt(1-q))/H(L)`, and the spectral one uses
`(1-q)^(-3/2) H(sqrt(1-q)L)/H(L)`. Termwise positivity in position and in
frequency gives their bounds for all positive L, including the smaller
argument. No unjustified large-L cutoff is crossed in TP8.

Differentiating an expectation includes the derivative of its radius variable:
`D T=-2T` and `D S=2S`. It follows that

\[
D E T=2(\operatorname{Var}T-E T),\qquad
D E S=2(E S-\operatorname{Var}S).
\]

This verifies TP10 and the factor two later used in TP19. Positivity of a
variance cannot give a sign to either variance-minus-mean difference. TP11 is
an actual change of probability on one displacement lattice with unchanged
support. Raising its density to p and using TP8 gives TP12 on precisely the
printed interval. It is not a comparison of distribution-valued field laws.

The all-ratio bounds already appear in the cited SD/GW antecedents and are
properly credited. Root read the full pinned GW main and its relevant review
arguments this batch, including the exact Fourier powers. TP reproduces the
elementary argument it needs. Root does not claim a new complete audit of SD
or the unused critical sliding theorem through that citation chain. No
critical susceptibility exponent is an input of TP2–TP28.

## 2. Center sampling: the sign and every fixed derivative

Completing the square in the actual pair source leaves
`exp(-|z|^2/(2L^2))` and the center lattice shifted by z/2. Its Fourier modes
are `exp(-pi^2 L^2 |n|^2/2) exp(i pi n dot z)`, with prefactor
`c0 L^3`, `c0=(pi/2)^(3/2)`. These factors give TP13 without an approximation.

The crucial sign is checked at the right stage. A single shifted center sum
can be smaller than its integral. After summing in z, however, the coefficient
H_xi is the Fourier transform of the product of two positive definite
sequences. Its spectral representation is the positive periodized Gaussian
integrated against the original positive measure. Thus H_xi is nonnegative.
Evenness makes it real, and entrywise G positivity gives `H_xi <= H` by the
triangle inequality. Every nonzero mode in TP15 is therefore nonnegative.
This proves `a(L)>=0`; it does not rely only on a pointwise positive G.

For any fixed derivative order, the Gaussian derivative is a polynomial of
that order in T times the same Gaussian. TP9 bounds its absolute sum by H
times a fixed constant, uniformly in the frequency. The reciprocal-H
recursion is consequently legitimate. Differentiating a nonzero theta mode
introduces a polynomial in `L^2 |n|^2`; the exponential absorbs it uniformly
for L>=2. The same recursion for the logarithm is harmless since `exp(a)>=1`.
The weaker fixed exponent `c=pi^2/8` in TP17 is safe for every fixed order,
with its order-dependent prefactor.

The formulas for k_g and k_g' now follow directly. Both spectral and spatial
expressions have the same sign in front of their variance-minus-mean term.
The Gaussian center remainder is integrable against every fixed polynomial
of log L, in particular the weight in TP20. The survivor is still a statistic
of the original long-distance covariance. TP20 proves no bound on its
weighted absolute integral.

TP21 follows by retaining each of the two nonnegative variances: the better
of their two lower bounds is `-2 min(E T,E S)`. Integrating the mean bound and
using the endpoint center errors gives TP22's exponentially accurate lower
power three. Its upper power six is the earlier exact source estimate. No
uncontrolled constant is hidden when the endpoint ratio is large.

## 3. Source-pair interpretation and covariance at unequal widths

TP23 is a probability because all its weights are nonnegative and its total
mass is exactly V_g. The shift of the center lattice depends on z, but its
theta multiplier differs from one uniformly. This proves the claimed total
variation comparison for the displacement marginal. The center itself is
compared only through fixed polynomial moments and bounded-frequency
characteristic functions; the text correctly does not assert total variation
convergence from a discrete center to a continuous Gaussian.

In the characteristic numerator, the leading transform is
`exp(-|q|^2/8)`, so the limiting center covariance is I/4. Every nonzero mode
has exponent `-pi^2 L^2 |n|^2/2 + pi L n dot q/2`. On a fixed q ball,
including each fixed q derivative leaves an exponentially summable error.
This proves TP24 uniformly for bounded F, without requiring regularity of F
or any claim about the spin field's Gaussianity.

For two widths the square completion has center variance parameter
`R^2=L^2 M^2/(L^2+M^2)` and phase parameter
`eta=M^2/(L^2+M^2)`. The displacement Gaussian has width
`S=sqrt((L^2+M^2)/2)`. Thus the zero-mode ratio to V_g(S) is exactly

\[
\frac{\pi^{3/2}R^3}{c_0 S^3}
=\left(\frac{2LM}{L^2+M^2}\right)^3.
\]

This independently checks the power three in TP26. The phase-dependent
coefficients remain H_xi>=0. Since `R>=min(L,M)/sqrt(2)`, the error in its
value is uniform over every ratio. On a fixed compact ratio interval,
frequency derivatives cost fixed powers of z and of the widths, controlled
by TP9 and absorbed by the theta exponent. This justifies exactly the more
restricted derivative claim TP28. No uniform derivative claim at arbitrary
ratios has been smuggled into it.

Under the separately assumed variance ratio limit, substitution in TP26 gives
`[2b/(1+b^2)]^(3-kappa)`. A slowly varying factor cancels, as stated. Thus
TP30 is a useful consistency condition but cannot on its own fix a scalar
amplitude.

## 4. Full radial Tauberian argument and the fixed reference

The review checked the actual earlier choice: RC1 fixes a nonnegative radial
compact smooth plateau. Its autocorrelation is radial. No continuous
rotation invariance of the critical state is inferred from this choice, and
the theorem explicitly disallows applying a scalar radial transform to an
arbitrary nonradial autocorrelation.

Under the stated ratio hypothesis with rho>0, the Gaussian transform of the
radial measure omega_L is `H(L/sqrt(2s))/H(L)` and hence tends to
`(2s)^(-rho/2)`. Compact masses are uniformly bounded using the normalized
transform at s=1/2. The tail estimate with s/2 controls passage from vague
limits to every positive Gaussian Laplace transform. These two facts justify
subsubsequence extraction from any real scale sequence and passage of the
transforms; no unstated uniform angular measure is needed.

For uniqueness, multiplying by `exp(-r^2)` gives a finite measure. Its push
under `u=exp(-r^2)` has moments of all nonnegative integer orders determined
by the transforms at positive integers. Polynomial approximation on [0,1]
then determines it. The finite tail bound and that push recover the original
locally finite measure uniquely. The density in TP38 has the required
transform because

\[
\int_0^\infty e^{-sr^2}r^{\rho-1}\,dr
=\tfrac12s^{-\rho/2}\Gamma(\rho/2).
\]

Its coefficient is therefore
`rho/[2^(rho/2) Gamma(1+rho/2)]`, with no extra surface-area factor: omega_L
is already the pushforward of all lattice positions under their radius.
The limiting radial measure has been identified on the full real axis by
uniqueness of every extracted limit, rather than by retaining one chosen
subsequence.

The source quadrature error is uniform in all allowed displacements z/L.
Their parameter lies in a fixed compact ball, so the smooth products have
uniform Schwartz seminorms. Outside that ball both the actual source product
and its continuum autocorrelation vanish. Multiplying the uniform
`O(L^(3-N))` error by the local correlation mass costs at most
`exp(2 R_psi^2) H(L)`. TP39 follows with an arbitrary fixed polynomial error
after the original normalization.

Applying the full radial measure convergence to the continuous compact
autocorrelation gives TP35. Its positive value follows from psi>=0 and
`F_psi(0)>0`. The Gaussian pure-power premise then implies the required ratio
hypothesis with `rho=2 kappa-3`, and all constants in TP41 agree with TP15.
This is a conditional amplitude transfer to the already fixed reference.
It proves neither the premise nor angular isotropy, and regular variation
alone still retains a slowly varying factor.

## 5. The strengthened oscillatory comparison and its limits

TP42's mixture has strictly positive scalar weights and the printed constant
normalizes G(0) to one. Each Gaussian kernel is positive definite on the
lattice; positive mixtures preserve that property. The result is also
entrywise positive, radial, and decreasing in radius. Thus it really obeys
both positivity structures used in TP, unlike a positive Laplace function
with no verified covariance realization.

For the heat transform, the nonzero Poisson modes integrated over u contribute
only O(1): near u+a=0 the bound contains `exp(-c/(u+a))`, and away from zero
the theta remainder is uniformly bounded. The weight `u^(alpha-1)` is
integrable at zero. Substituting u=a v into the zero mode, and extending its
upper limit to infinity, also costs O(1) because alpha<3/2. The complex
factor has modulus one there, so the same absolute estimate pays the
oscillatory part.

The resulting variance prefactor is
`c_alpha pi^3 2^(-alpha) L^(6-2 alpha)`, and the error is O(L^3), which is
strictly smaller than the leading power. The reviewer opened the primary
[NIST beta-function identities](https://dlmf.nist.gov/5.12), including
5.12.1 and 5.12.3 and their positive-real-part conditions, and
[the gamma definition and zero-free statement](https://dlmf.nist.gov/5.2).
They verify the beta coefficient and its nonvanishing in precisely the
parameter range used. No numerical special-function evaluation was needed.

The modulus of the complex beta integral is bounded by its positive real
counterpart. Hence the bracket is positive for eta<1 but is nonconstant
periodic in log L. This excludes every fixed positive pure-power amplitude
for this comparison covariance. Taking alpha=3/4 places the variance-root
power at 9/4, without realizing the original Ising law. The author explicitly
does not claim reflection positivity, every Ising inequality, or DLR for the
comparison. This is a valid failure of the specified TP3-only inference,
not a disproof of the full problem.

## 6. Final disposition and executed checks

| Reviewed part | Disposition |
| --- | --- |
| TP1–TP12: original state, full spectral aliases, radius laws and density bounds | PASS |
| TP13–TP22: positive center correction, all fixed physical jets and curvature factors | PASS |
| TP23–TP30: source-pair interpretation, unequal widths and ratio-limit consequence | PASS |
| TP31–TP41: actual remaining statistic, exact radial hypothesis and full amplitude bridge | PASS |
| TP42–TP44: simultaneous positive covariance example and beta constants | PASS within its declared comparison scope |
| Target, sources, limits and priority | PASS; original critical problem remains unresolved |

The review used complete analytic derivation and exact file-identity checks.
**New mathematical programs executed for this review: zero. Old checkers
rerun: zero.** Python via uv was used for byte/LF/hash metadata only. There is
no fitted exponent, simulated critical sample, lattice truncation test, or
numerical extrapolation behind the acceptance.

The frozen author's mathematical bytes were not edited by this reviewer.
The acceptance attaches to the exact hash above; a substantive revision
requires its own documented review. The useful next estimate remains signed
cancellation or weighted integrability of the original separation-radius
balance, together with the independent non-Gaussian and full-field uniqueness
requirements of the complete problem.
