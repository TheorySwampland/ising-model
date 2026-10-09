# Complete nonauthor review of magnetic path entropy, batch 11

Unit **Ising 3.3.8**. Reviewer **root / Lacia**. Author **flow11**.
Date 2026-10-09 UTC.

**Verdict: PASS for PF7–PF16 and PF23–PF35 in their stated original-model
path-space and entire-magnetic-marginal scope.** No mandatory mathematical
correction is required. This is a lower bound on complete microscopic path
entropy for the specified reference dynamics and marginal protocol. It neither
constructs such a finite-entropy transport nor selects a scaling-limit law.

## 1. Exact object, independence and reading

The accepted author object is
[physical-flow-batch-11.md](../work/physical-flow-batch-11.md):
24,924 bytes / 626 LF, SHA256
ea904b57f712d8916dc7f0c9404b2ef20c94410c2cb9e3d72a6ce07e4f2c0852,
Git blob a59334016e0236c11d68ebf1c42d5d956d9dadc4.
The entire main was read in consecutive ranges 1–240, 241–460 and 461–626.
The whole [author attempt record](flow-attempts-batch-11.md), 19,821 bytes /
346 LF, SHA256 b72c577e81869178d355e859979ab42842136f30edb3e726edd034ad6caf8d62,
blob 7edadd10063cc8d135570b8d3a93920487ae6188, was read in ranges 1–175
and 176–346. No omitted display tail is treated as read.

Root assigned the broad physical-flow task, received its progress summaries,
and asked the author to pay unrestricted rates, the infinite reference and
actual marginals. Root did not supply PF's martingale, hyperbolic duality,
arsinh optimization, chosen potential or endpoint proof before its freeze.
The author froze PF before receiving root's separate DI manuscript for review.
This is one complete nonauthor review, not a claim of blinded assessment.
It adds no independent vote to root's own DI proof or to any previous source.

Root freshly read the complete repository guide and three unit inputs at
batch11 intake. The initial own-unit files and rules are unchanged at the
fixed 3f4424e14234e47fa5fc8c49252d5959a7e515cd snapshot. The full original
problem, including fixed pure power, all real meshes, strong S′ law, all
Schwartz mixed moments, non-Gaussianity, scalar OS/clustering and full
finite-image Möbius covariance, remains the target.

The retained SC09/CT10 complete main and formal-review source chain was read
in previous batches. Fresh SC09 reads in this review were 175–260 and
335–520: Gaussian alias normalization, exact source difference and original
real-field passage/metric. The positive scale-speed proof and complete SC09
review are retained previously checked antecedents, not newly reread in full.
The current PF proof reconstructs its coefficient estimate and lower variance
directly. CT/QS/LE's white-noise and limiting-score theorems are not premises
of the path entropy argument. No new critical mixing or spectral-gap theorem
is imported.

## 2. Infinite reference dynamics and finite potentials

PF3 uses flip rates c_x=(1−σ_x m_x)/2. These are resampling attempts
at rate one with null attempts discarded, not flips forced at rate one.
The distinction matters for the sinh² coefficient. The reference rates are
bounded by one and depend on finitely many nearest neighbors. A backward
graphical dependency exploration from finitely many target coordinates in a
finite interval is dominated by a finite-rate branching process with bounded
offspring. Such a process has finitely many births in finite time almost
surely. Thus the construction genuinely defines the original infinite-lattice
reference process without a finite-box exterior replacement.

At each frozen time μ_h is invariant for the frozen generator on cylinder
functions by one-site DLR. The manuscript correctly declines to infer that
the time-inhomogeneous reference has the moving marginal μ_h_s. This is a
fundamental distinction: the target law P imposes that marginal at every s,
whereas Q^h uses those local rates and only shares the initial marginal.

For a deterministic potential F_s=S_{u_s} with one common finite support,
the jump-Itô formula for exp(F_s(σ_s)) has precisely the drift in PF8.
Multiplication by its finite-variation compensator gives the martingale.
The absolute bound for its logarithm follows from the bounded potential,
its integrated time derivative and the finite number of sites in its
exponential generator. The resulting process is bounded above on [0,T],
so it is a true, normalized martingale. Infinitely many outside attempts
do not change F. The author does not assert this martingale by substituting
an unproved infinite-volume Girsanov expression for a controlled rate.

Entropy duality is valid for every P on the common path space. If P≪Q^h,
using the probability Z_TQ^h and nonnegative entropy gives
H(P|Q^h)≥E_P log Z_T, with the same conclusion when the left side is
infinite. If P is singular, the inequality is immediate. No Markov or rate
representation of P appears. The bounded log Z_T avoids an integrability
ambiguity in this step.

The endpoint-minus-time-derivative identity PF10 uses the derivative of
E_{μ_h_s}F_s. Differentiation is legitimate under C²([0,T];ℓ¹), since
all source sums and densities have bounded norms on this fixed compact
interval. It yields Cov_h(S_ḣ,S_u) with the displayed positive sign.
The **whole marginal path** hypothesis, rather than just its endpoints,
is exactly what permits this replacement inside E_P.

## 3. Local Hamiltonian, spatial sum and exact conjugate

Given all spins except x, the two values have probabilities (1±m_x)/2.
Each probability times its flip rate is v_x/4. Therefore

\[
 E_h[c_x(e^{-2u_x\sigma_x}-1)\mid\sigma_{\ne x}]
 =\frac{v_x}{4}(e^{-2u_x}+e^{2u_x}-2)
 =v_x\sinh^2u_x.
\]

This confirms the factor one in PF7. In particular no factor two from
the resampling clock or discrete half derivative is missing.

For an AC(ℓ¹) potential its sup norm is bounded on a compact time interval.
The penalty is bounded by CΣu_x² and the covariance by
2||ḣ||₁||u||₁. Truncating u on increasing fixed finite cubes therefore
passes both integrated terms. Only the potential is truncated. The original
Gibbs laws and the full reference dynamics remain the same, as required.

Differentiating ud−v sinh²u gives the unique optimizer
u=(1/2)arsinh(d/v). Its value is exactly PF13. The derivative and second
derivative of the resulting cost are (1/2)arsinh(d/v) and
1/(2√(v²+d²)). Integrating the second derivative between zero and |d|
gives both bounds in PF15; the denominator 4(v+|d|) is a valid lower
bound and does not presume d is small.

For a finite coordinate set the optimizing coefficient path is C¹:
Ṁ_x is C¹, and the conditional-variance expectation is positive and C¹.
Its uniform finite-time lower bound follows from the deterministic bound
|local field|≤6β_c+sup||h||∞. These are valid finite-support test
potentials. Increasing that coordinate set gives PF16 by monotone
convergence. The right side may indeed be infinite. The stated criterion
∫Σ|Ṁ_x|²=∞ then implies infinite entropy because |Ṁ_x| is uniformly
bounded by 2sup||ḣ||₁ and v≤1. The theorem does not silently infer that
divergence from the unit's χ_R≥cR⁴/³ estimate.

PF16 is the exact optimum of the deterministic **linear-potential** test
class. There is no converse asserting that these tests exhaust the full
entropy or construct its minimizer. The remaining correlation dynamics can
make the true minimum larger or infinite.

## 4. Original Gaussian tangent and tilt lower bound

At fixed center c the tangent is
W=θ̇Y+θℓ̇Z. The original identities EY²=1, EYZ=0 and
s_*≤EZ²≤s^* give its exact r² and its uniform two-coordinate
comparison. In particular θ=0 erases the pure scale direction as claimed.

The coefficients are linear combinations of g/A and
(2|x−c|²/L²−k)g/A. The Gaussian polynomial supremum is bounded, and
its squared sampled sum is at most CΣg², uniformly in the real center
and all large real scales. Hence ||ḣ||∞≤Cr/A and
||ḣ||₂²≤Cr² M₂/A²=Cr²/τ. Both estimates apply to the tangent
itself, including arbitrarily small r; no absolute alias error is
subtracted from it. The definitions τ=A²/M₂ and ε=A/M₂ give
τ/A=ε exactly and τ≈χ_L, ε≈√(χ_L/L³).

For the actual tilt H=θY, simultaneous spin flip of two independent
zero-field copies leaves (W−W′)² fixed and replaces exp(H+H′) by its
cosh. Thus

\[
 \operatorname{Var}_{\mu_h}W
 =\frac{E[(W-W')^2e^{H+H'}]}{2(Ee^H)^2}
 \ge e^{-\theta^2}E W^2.
\]

The last inequality uses Ee^{θY}≤e^{θ²/2}. This is valid for the
signed tangent and any bounded real θ; no pointwise positivity of W or
upper covariance matrix domination is needed. It verifies PF23 with the
stated e⁻A₀² constant.

## 5. Arbitrary-speed potential and endpoint bound

Take u=γḣ with γ=a₀τ/(1+C₀εr). The coefficient bound shows
||u||∞≤a₀, and γ/τ≤a₀. No velocity bound is imposed. Since h is C²
as an ℓ¹ path, its tangent in L²(μ₀) is differentiable, and its norm r
is locally Lipschitz, including at zero. The displayed γ and u are therefore
AC on the compact time interval and are covered by the preceding truncation.
No division by r is hidden at a zero tangent.

The signed term becomes γ Var_h W≥γe⁻A₀²r². On |u_x|≤1 the exact
penalty is at most Cγ²r²/τ. Choosing a₀ once, sufficiently small depending
on A₀ and the fixed envelope constants, leaves at least half the positive
term. This proves PF26 with its all-speed denominator. Replacing it by a
quadratic cost for arbitrarily large speed would be unjustified; the author
does not do so.

For the endpoint estimate the entire path, not only its endpoints, remains
in [R,bR]. The original fixed-ratio comparison therefore bounds τ below
by cχ_R and ε above by C√(χ_R/R³). The Hilbert-space fundamental theorem
gives ∫r≥||S_{h_T}−S_{h_0}||₂=√Q. For f(r)=r²/(1+ar),
f′≥0 and f″=2/(1+ar)³. Jensen in time gives
(∫r)²/(T+a∫r), which is increasing in ∫r≥0. Substitution yields
PF31, including Q=0 and arbitrarily small nonzero Q.

SC20 gives the endpoint interpretation PF34. On a fixed ratio window its
min(log-ratio²,1) is comparable, with b-dependent constants, to log-ratio².
Opposite signs and zero amplitudes are covered by its separate amplitude
term. Thus nonzero fixed endpoint amplitude and fixed nonzero relative width
in fixed positive time do force a diverging susceptibility-order lower bound.
The proof does not require the path itself to avoid zero amplitude.

For PF35 the path is h_s=θa_{e^s,c}, θ≠0. Then r²=θ²s_c, bounded
above and below, while ε→0. PF26 integrates χ_{e^s} and the retained
χ_{e^s}≥ce⁴ˢ/³ to give the stated exponential lower bound on every
finite interval. The reference is initialized at that interval's left
magnetic marginal. No infinite-time finite-entropy path is asserted.

## 6. Scope and verification

The author fully read 3.3.10's SD proof/review for attribution and overlap.
Root read those declarations in the complete PF/log, not a fresh full SD
proof in this review. No SD theorem, its auxiliary parameter, or its unread
ancestors are premises of PF7–PF35. This review certifies the reconstructed
PF argument and the stated distinction between its all-path whole-marginal
hypothesis and a special controlled-process claim; it is not an exhaustive
independent novelty audit of the other unit.

The result blocks an information-negligible, bounded-time exact magnetic
transport using this microscopic reference at a nonvanishing endpoint
distance. It does not prove different macroscopic field laws, construct the
transport, give a matching upper cost or relaxation time, identify a critical
dynamic exponent, or make the centered amplitude integral Cauchy. Large or
infinite microscopic path entropy is compatible with the original static
scaling-limit problem. These limits are stated consistently in PF.

**New mathematical programs: zero. Old checker reruns: zero.** The review
recomputed the graphical construction, finite-potential martingale, signed
entropy pairing, hyperbolic coefficient, convex conjugate, actual tangent,
unrestricted-speed suppression and endpoint minimization analytically.
Exact bytes and Git identities only bind the accepted objects; they are not
additional proof checks. The frozen main and author log were not edited.
