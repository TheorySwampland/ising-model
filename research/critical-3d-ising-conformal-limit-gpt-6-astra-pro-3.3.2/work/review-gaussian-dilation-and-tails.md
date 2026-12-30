# Independent review: positive-probe tails and Gaussian-dilation diagnostics

Reviewer: source_audit. Date: 2026-10-06.

Reviewed complete frozen draft: *gaussian-dilation-sign-diagnostics.md*,
by full_sequence, SHA256
cb76c968ab15eeeb0a479a067dce1f1c94256cd1168baf3206050f6e3e4906b7.
The packing and direct FKG tail ideas were proposed by this reviewer
and then written into a complete proof by the author. This review checks
that written proof and its scale quantifiers, separately from the initial
sketch. Sections 1–2 and 4–6 were also checked independently.

**Verdict.** The mathematical claims of the reviewed version pass. The
uniform packing estimate and its tangent-law consequences require
neither a correlation exponent nor a growing-window current limit.
The proof gives a lower tail bound for every scalar tangent of every
fixed nonzero nonnegative Schwartz probe in the prescribed critical
infinite free state. It does not establish that a scalar tangent is
non-Gaussian or unique. No correction to the frozen proof is requested.

## 1. Actual-state inputs and source audit

All native statements concern the nearest-neighbor ferromagnetic Ising
model on \(\mathbb Z^3\), at its fixed finite positive critical inverse
temperature, in the infinite-volume zero-field free state. Translation
invariance, spin-flip symmetry, FKG, GKS, and ordinary Ising pairing are
used in this state. Finite free-volume inequalities pass to the state
before a scale limit is taken. Symmetry of an arbitrary random field
would not suffice.

The essential scale-dependent input is Aizenman–Duminil-Copin,
[arXiv:1912.07973v4, Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6):
for nearest-neighbor ferromagnets in \(d>2\), all
\(\beta\le\beta_c\), and all \(L\ge\ell\ge1\),
\[
\frac{\chi_L}{L^2}\le\frac{C(d)}{\beta}\frac{\chi_\ell}{\ell^2}.
\]
At fixed \(\beta_c>0\), the inverse-temperature factor is absorbed
into the constant. Crucially, the constant is independent of \(L/\ell\).

The theorem's proof was independently inspected in the pinned older-unit
TeX source and recorded in *fourth-moment-variance-review.md*, Section 1.
The primary TeX has SHA256
0c232e43c16f80cd41f210b2f31fa64d479c225fc0df12a00cde037bca5082d6.
That review explicitly repairs a printed intermediate Fourier-prefactor
omission: carrying the Fourier volume through the scale change gives
\[
\widetilde\chi_L\le
C(L/\ell)^2(\widetilde\chi_\ell+C/\beta),
\]
and the constant term is absorbed using \(\widetilde\chi_\ell\ge1\).
The proof works below criticality first and reaches the critical state
by continuity. The faulty intermediate dimensional factor is not used.

MMS and this theorem imply
\[
G(z)\le C\frac{\chi_{\|z\|_\infty}}{\|z\|_\infty^3},
\qquad
\chi_L\le C(L/K)^2\chi_K\quad(L\ge K\ge1).
\tag{R.1}
\]
For the first assertion use \(G(z)\le q(\|z\|_\infty)\),
where \(q(n)=G(ne_1)\), bound \(n^3q(n)\) by a fixed-radius
susceptibility, and remove the radius adjustment with the second
assertion. Neither requires a pure-power correlation asymptotic.

Only the raw-kernel diagnostic additionally uses
\[
n^2G(ne_1)/\log n\longrightarrow\infty.
\tag{R.2}
\]
The source is the read-only equal-standing unit's
[axial logarithmic growth proof](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md).
Its complete argument was independently checked in
*even-and-all-local-projection-review-source-audit.md*. The primary
critical reflected inequality is Duminil-Copin–Panis,
[arXiv:2404.05700v2, Theorem 1.3](https://arxiv.org/html/2404.05700v2).
The axial spectral representation, sliding comparison, and
zero-versus-positive lower-limit dichotomy enter that proof explicitly.
It gives all-integer growth without an exponent or selected regular
scales. The packing and tail proof does not need (R.2).

The repeated-label current identities were checked against
Aizenman–Duminil-Copin,
[arXiv:1912.07973v4, Sections 3.1–3.2](https://arxiv.org/html/1912.07973v4),
including the switching lemma and four-point identity. The independent
*signed-cumulant-current-response-review-source-audit.md* retains the
component-parity argument for repeated endpoint labels. Infinite-state
meeting probabilities here mean the retained finite-volume endpoint
kernel determined by its spin-correlation ratio. The proof does not
infer convergence of a nonlocal connectivity event from a merely local
current limit.

## 2. Quadratic covariance and the binary-endpoint gap

For positive linear sources \(S=A+B+C\), both \(AB\) and
\[
S^2-2AB=A^2+B^2+C^2+2AC+2BC
\]
have nonnegative spin-monomial coefficients. Reduction by
\(\sigma_x^2=1\) preserves this property even with overlapping labels.
GKS2 therefore gives
\(\operatorname{Cov}(S^2,AB)\ge2\operatorname{Var}(AB)\).
Cauchy–Schwarz and another GKS2 application yield
\[
\operatorname{Var}(S^2)\ge4\operatorname{Var}(AB)
\ge4\{V_A V_B-\operatorname{Cov}(A,B)^2\}.
\tag{R.3}
\]
The zero-variance case is trivial. Absolute summability permits the
passage from finite sums by uniform convergence.

The covariance comparisons have the correct powers. A fixed bump
with a positive plateau satisfies
\(V_\eta(M)\ge cM^3\chi_{\lfloor cM\rfloor}\).
Two exact lattice translates separated by order \(RM\) have
cross covariance at most
\[
CM^6\frac{\chi_{RM}}{(RM)^3}
\le CM^3\chi_M/R
\le (C/R)V_\eta(M).
\tag{R.4}
\]
The constant is independent of large \(M\) and \(R\).
Euclidean versus maximum norms changes only dimensional constants.
The Schwartz convolution envelope and a dyadic shell sum give
\(V_{f,N}\le C_fN^3\chi_{\lfloor N\rfloor}\): shell mass grows
by at most \(2^{2j}\) under (R.1), so envelope exponent \(s>2\)
suffices.

The two subprobes use rounded lattice centers and exact integer
translations. They therefore have exactly equal variances, and their
supports remain inside a positive ball of \(f\) and disjoint for
all sufficiently large real \(N\). Their sum is dominated by the
source coefficient at every site, exactly. Taking \(R\) large and
then fixing a sufficiently small physical radius proves
\[
\operatorname{Var}(Y_{f,N}^2)=2-\mathcal B_{f,N}\ge\delta_f>0.
\]
Fourth-power uniform integrability follows from the own-variance
pairing envelope and passes the bound to every scalar tangent. This
excludes the symmetric variance-one two-point law. It supplies no
lower bound on \(\mathcal B_{f,N}\) away from zero.

## 3. Packing with uniform count and real-scale quantifiers

The Section 3 geometry was checked with both parameters free. For
\(k=\lceil m^{1/3}\rceil\), take \(m\) centers of the
\(k^3\)-cell subdivision of a cube on which \(f\ge a_f>0\).
With \(\rho_m=\ell/(4k)\), centers are separated by at least
\(8\rho_m\) and lie at least \(4\rho_m\) from the boundary.
Rounding \(Nu_i\) causes bounded lattice error, which is small
relative to \(M=\rho_mN\) once \(M\) exceeds a fixed constant.
The bump supports are then disjoint and contained in the positive cube,
uniformly in \(m\).

All blocks use the same real lattice scale \(M\) and differ by
exact integer translations, so all variances equal \(a_f^2V_\eta(M)\).
Since each bump coefficient is at most \(a_f\), the remainder in
\(S_{f,N}=\sum_iA_{i,N}+C_N\) has nonnegative coefficients
exactly. This is a coefficientwise decomposition; the proof correctly
does not claim a pointwise inequality between random spin sums.

Uniformly once \(M\) exceeds a fixed constant, floors have bounded
relative error and (R.1) at the actual scale ratio gives
\[
\frac{V_{i,N}}{V_{f,N}}
\ge c_f\frac{M^3\chi_{\lfloor cM\rfloor}}
                 {N^3\chi_{\lfloor N\rfloor}}
\ge c_f(M/N)^5
\ge c_f^{\rm var}m^{-5/3}.
\tag{R.5}
\]
The comparison direction is correct. There is one all-scale comparison
constant, rather than an iterated constant whose exponent depends on
\(m\). Since \(\rho_m\ge\ell/(8m^{1/3})\), one condition
\(N\ge C_fm^{1/3}\) ensures all geometric, floor, and plateau
requirements. This verifies the theorem for every integer \(m\ge1\)
and every real \(N\) in the stated range.

No fixed-support current mixing theorem is being extrapolated to
growing supports. Only spin inequalities valid for each finite
collection and the all-scale susceptibility comparison are used.

## 4. FKG tail event, tangent passage, and moment growth

The constants in the event argument are correct. Pairing gives
\(\mathbb EA_i^4\le3V_i^2\). Paley–Zygmund at \(V_i/2\)
then gives \(\mathbb P(A_i^2\ge V_i/2)\ge1/12\).
Spin-flip symmetry, with a strictly positive threshold, yields
\[
\mathbb P(A_i\ge\sqrt{V_i/2})\ge1/24.
\]
Also \(\mathbb P(C_N\ge0)\ge1/2\). The remainder event is
explicitly included. All \(m+1\) events are increasing because
their coefficients are nonnegative. Iterated FKG gives joint
probability at least \(\tfrac12\,24^{-m}\), without independence.
On their intersection,
\[
Y_{f,N}\ge
\sum_{i=1}^m\sqrt{\frac{V_{i,N}}{2V_{f,N}}}
\ge c_fm^{1/6}.
\tag{R.6}
\]
Global spin flip supplies the negative tail.

At fixed \(N\), Schwartz coefficients lie in \(\ell^1\), so
the remainder is a bounded increasing function. Uniform finite-support
truncation and bounded continuous increasing approximations to closed
threshold indicators justify FKG, including atoms at thresholds.
The order of limits in the draft is valid.

For each fixed \(m\), the scale threshold is eventually satisfied
along any \(N_j\to\infty\). The set
\([c_fm^{1/6},\infty)\) is closed, so Portmanteau has the needed
direction:
\[
\mathbb P(Y_f\ge c_fm^{1/6})
\ge\limsup_j\mathbb P(Y_{f,N_j}\ge c_fm^{1/6})
\ge\tfrac12\,24^{-m}.
\tag{R.7}
\]
Choosing \(m=\max\{1,\lceil(x/c_f)^6\rceil\}\) gives
\[
\mathbb P(Y_f\ge x),\quad \mathbb P(Y_f\le-x)
\ge \exp[-C_f(1+x^6)]\quad(x\ge0).
\tag{R.8}
\]
The constants are uniform over all scalar tangent laws. No continuity
of their distribution functions is assumed.

The pairing MGF envelope passes to the limit and yields
\(M_{Y_f}(t)\le e^{t^2/2}\). Using the appropriate tail in
(R.8) and maximizing \(|t|x-C_f x^6\), at
\(x=(|t|/(6C_f))^{1/5}\), gives
\[
c_f'|t|^{6/5}-C_f''\le\log M_{Y_f}(t)\le t^2/2.
\tag{R.9}
\]
The additive constant handles small \(t\), including zero.

The independent multinomial argument also passes. The coefficient
of \(\prod_{i=1}^m A_i^2\) is \((2m)!/2^m\), without an
extra \(m!\). All discarded terms have nonnegative expectation by
GKS1. Repeated GKS2 gives
\[
\mathbb EY_{f,N}^{2m}
\ge\frac{(2m)!}{2^m}(c_f^{\rm var}m^{-5/3})^m,
\qquad
\|Y_{f,N}\|_{2m}\ge c_f^{\rm mom}m^{1/6}.
\tag{R.10}
\]
Each fixed moment passes by the higher-moment pairing envelope.
Both proofs exclude bounded support of any scalar tangent. They allow
Gaussian laws and supply no non-Gaussian Binder anchor.

## 5. Gaussian small-width expansion

For \(q=e^{-1/(2N^2)}\), the random source
\(\sum_xq^{|x|^2}\sigma_x\) converges in bounded random variables
locally uniformly for \(|q|<1\). Its moments are analytic. The
second moment equals one at zero and remains nonzero in a sufficiently
small complex disk, justifying the analytic Binder quotient.

For the six-neighbor sum \(A\), write
\(a=\mathbb E\sigma_0A\), \(v=\mathbb EA^2\).
The second-shell contributions cancel from
\(\mathbb ES^4-(\mathbb ES^2)^2\), leaving coefficient
\(4(v-a^2)\). Thus
\(\mathcal B(q)=2-4(v-a^2)q^2+O(q^3)\).
Condition on the even sublattice: \(\sigma_0\) is fixed and its
six odd neighbors are conditionally independent with variance at least
\(\operatorname{sech}^2(6\beta_c)\). Consequently
\[
v-a^2=\mathbb E(A-a\sigma_0)^2
\ge6\operatorname{sech}^2(6\beta_c)>0.
\]
The chain rule \(\partial_{\log N}q=q/N^2\) gives precisely
the leading derivative \(-8(v-a^2)q^2/N^2\). Cauchy estimates
control the remainder as \(O(q^3/N^2)\). This proves actual
small-width decrease, with no conclusion about large widths.

## 6. Endpoint diagnostics and the unresolved averaged sign

For repeated labels, the meeting likelihoods are
\[
r(0,0;x,x)=G(x)^2,\qquad
r(0,2x;x,x)=G(x)^2/G(2x).
\]
For nonzero \(x\), positivity and finite energy give
\(0<G(2x)<1\). GKS gives \(G(2x)\ge G(x)^2\), consistent
with the ratio being a probability. The relative spreads are
\(|x|^2\) and \(2|x|^2\), respectively, so the likelihood can
increase with spread. Four coincident endpoints have likelihood one,
excluding the opposite universal pointwise sign as well.

The raw kernels are
\[
K_4(0,0,x,x)=2G(x)^2,\qquad
K_4(0,0,0,2x)=2G(2x),
\]
at relative spreads \(|x|^2\) and \(3|x|^2\). The infrared
upper bound and (R.2) imply
\(G(2Le_1)/G(Le_1)^2\to\infty\). The violation is unbounded.
The draft correctly identifies the differing coincidence patterns;
it does not refute an estimate restricted to distinct separated
macroscopic endpoints.

The two-site endpoint table was recalculated. The unconditioned
weights are the coefficients of \((1+2gq+q^2)^2\). Inserting
meeting changes only the count-two weight, to \(6g^2q^2\);
the total loses \(2(1-g^2)q^2>0\). Both extreme count
probabilities strictly increase after conditioning, so neither
distribution stochastically dominates the other.

That statistic is the **absolute** endpoint radius \(M|x|^2\),
not the relative spread \(R_4\). The draft keeps this distinction.
It also correctly explains that conditioning full Gaussian endpoints
to \(\{0,x\}\) does not disprove a stochastic order for the
unconditioned full Gaussian endpoint law.

None of these diagnostics decides the exact large-width comparison
\[
\mathbb E_{4,N}R_4\le2\mathbb E_{2,N}R_2+3N^2.
\]
The small-width sign lies outside that regime. The positive-probe
tail theorem constrains all possible scalar tangents but does not
prove full-sequence convergence, non-Gaussianity, fixed pure-power
amplitude, or conformal covariance.

## 7. Provenance and audit boundary

The tail derivation is an application of the native bounds, pairing,
and FKG; no first-discovery claim is made. Relevant primary context
includes Camia–Garban–Newman,
[arXiv:1307.3926v1, Theorem 1.2](https://arxiv.org/html/1307.3926v1),
which gives sharper tails for an already constructed planar critical
magnetization field. That two-dimensional result depends on its own
scaling and planar inputs and is not imported here.

This is an analytic proof audit. Existing units and pinned sources
were read only. The reviewed version is identified by its SHA256
above. Any subsequently added Lee–Yang spectral corollary requires
its own checked derivation or an explicit review addendum.
