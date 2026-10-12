# Complete independent review: canonical axis cooling

Unit Ising **3.3.8**, batch **15**, 2026-10-12 UTC.
Reviewer: **/root/audit_response**.
Authors of the reviewed deduction: **audit_geometry and Lacia / root**,
with the separate formation roles recorded in the main.
Decision: **PASS** for AX1–AX30 at their explicit original-model,
adopted-input, and conditional spectral-shape scopes. No amendment to
the frozen mathematical main is required by this review.

## 1. Object, independence, and actual reading scope

I read the complete frozen
[axis-cooling-batch-15.md](../work/axis-cooling-batch-15.md),
including all six sections, AX1–AX30, every proof, the forward reference,
and the final unpaid requirements. The reviewed object is:

- **15,511 UTF-8 bytes; 399 LF**;
- SHA256 **0bb9b4fa25ced7ae96b0f01bb9168dd984330e7e6e0e8aad355958ae64236a10**.

I did not form the axis mollifier, its thermal estimate, or either
spectral bias. Before the author freeze I was assigned a different
source-only posterior-curvature investigation, now preserved in
[relative-curvature-attempt-batch-15.md](relative-curvature-attempt-batch-15.md).
The brief advance description of the intended AX result was not used
as a proof. I began this complete mathematical review only after root
sent the above frozen path and hash. Neither the failed formation
thread nor root's integration work supplies this independent vote.

The source pin is remote main
**e2b23524f92a8807ac1993f75d6ca8f174e81fa8**. I newly fetched the following
three files through the GitHub plugin at that exact pin. Each local
file's computed Git blob matches the returned remote blob exactly.

| Source | Actual semantic reading in this review | Exact Git blob |
| --- | --- | --- |
| [HC main](../work/homogeneous-cooling-window-batch-13.md) | Complete 467-LF manuscript. The AX deduction uses HC1–HC18; its all-moment extension is not a premise here. | `8cf9282c5ad138cafa45fd72715d50a5c1ff3723` |
| [HC nonauthor review](review-homogeneous-cooling-window-batch-13.md) | Complete 358-LF review, including its source and independence limits. | `005fe97833ead64407f78b724de74509618eb88d` |
| [OE main](../work/thermal-observation-escape-batch-14.md) | LF1–150, including the complete model/input sections, scalar OE3–OE4 proof, and endpoint discussion. The rest of OE was fetched but is not counted as newly read. | `453a7ed95f993a685c5a156c7143f6d4ecd14ab9` |

The corresponding local SHA256 values are respectively
`aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df`,
`b43e5837b0ee443b3e90ac152e919920952c62ddf3de1da5c4a11c3727434185`, and
`53088f52b7d9667cf009f7a585adce7671c12e5f33df143e47948b4b6c16be43`.

This is a complete independent review of the **new AX deduction**.
The positive transfer construction, canonical nonzero-momentum limit,
primary factor-one axis comparison, DSS inverse response, subcritical
susceptibility finiteness, and critical divergence remain the expressly
adopted antecedents in HC/OE. I have not newly read and recertified all
their primary proofs. The forthcoming spectral-jet companion is a
forward reference, not a premise or an object certified by this vote.

## 2. AX1–AX6: the actual model and the exact available order

The states, lattice couplings, and critical endpoint agree with the
owning unit's original input. The interval has a fixed positive lower
endpoint beta_*; no uniformity as beta_* tends to zero is claimed.
HC constructs the canonical critical density by the actual thermal
limit at every nonzero momentum, including the axis. Thus AX1 is about
the specified axis value, not a modification of an almost-everywhere
representative on a measure-zero set.

For the positive Stieltjes representation, differentiation at each
lambda>0 is legitimate by its integrability assumption, and

\[
0\le-\lambda S_\beta'(\lambda)
 =\int\frac{\lambda\,\nu_\beta(dt)}{(\lambda+t)^2}
 \le\int\frac{\nu_\beta(dt)}{\lambda+t}
 \le S_\beta(\lambda).
\]

This proves the logarithmic derivative bound used later and retains
the nonnegative constant term. It also proves AX5 with coefficient one
for every real M>=N. No regular variation or lower spectral residue is
being assumed.

The two statements in AX4 have different justifications. HC7 gives the
scale-adapted bulk bound at the **same** beta. Positive Gaussian-source
GKS, followed by HC10 at both temperatures, gives only
S_beta(N^-2)<=C S_c(N^-2). That paid constant comparison suffices here.
It is not Fourier temperature order. HC11 and critical susceptibility
divergence give S_N tending to infinity along the full real scale.

AX6 is HC17 for the fixed positive profile phi, with HC10's critical
variance normalization restored. Its constant is uniform for all
sufficiently large real M and for the permitted homogeneous
temperatures. This permits choosing M after N and h are specified.

## 3. AX7–AX13: Gaussian aliases and the actual axis value

I checked the Fourier normalization. For phi(u)=exp(-|u|^2), Poisson
summation has the coefficient pi^(3/2) M^3 and exponent
-M^2|p+2 pi ell|^2/4 in AX9. Also

\[
Z_M=\sum_x e^{-2|x|^2/M^2}\asymp M^3,
\qquad \int W_{M,N}\,dm=1
\]

with the stated normalized torus measure, by Parseval. These are
uniform estimates for real M in the required range.

Choosing nearest periods in each coordinate leaves uniformly summable
Gaussian tails, including the two nearest periods at a cell boundary.
After squaring and dividing by Z_M this yields AX10. For sufficiently
large N the displacement of the center from zero is small. On the
whole displayed Brillouin cube, wrapping its first coordinate can
change |k-k_N| by only a uniform factor; the remaining coordinates are
centered at zero. Thus the conversion from torus distance to ordinary
distance in AX13 is valid globally, with uniform constants. No aliases
are omitted.

On E, k_1 is between 3r_N/4 and 5r_N/4, while each other coordinate has
absolute value at most r_N/4. In particular both axis arguments in AX2
are comparable to r_N and differ from it by at most C|k-k_N|. They lie
in the small-momentum sandwich domain when N is sufficiently large.
The exact relation 2(1-cos r_N)=N^-2 and the logarithmic Stieltjes bound
then give AX12. Both sides of the factor-one sandwich are essential:
they yield relative local axis resolution without angular derivatives
of the bulk density. The additive C_0 survives this step.

The Gaussian first moment is O(M^-1); since Nr_N is uniformly
comparable to one, its contribution to AX12 is
O(eta S_beta(N^-2)). On E's complement, positivity bounds
|g_beta-S_beta(N^-2)| by their sum. It is invalid to replace g_beta by a
uniform supremum there, because the complement contains zero. The
manuscript instead uses the correct HC7 envelope.

After q=Nk, AX13 has exactly the eta^-3 prefactor. The center q_N stays
in a fixed neighborhood of e_1, and the excluded ball has a uniformly
positive radius. On |q|<=3, |q|^-2 is locally integrable in dimension
three, so that entire part is at most
C eta^-3 exp(-c/eta^2). On |q|>3 the weight is one; splitting the
Gaussian exponent retains the separation factor and leaves an integral
O(eta^3). Both bounds are O(eta) for 0<eta<=eta_0. The omitted constant
S_beta term is paid by the same Gaussian tail. This proves AX11 with
the displayed additive constant. No value assigned at k=0 affects it.

## 4. AX14–AX21: thermal cost and all real scales

The modulated lattice source is absolutely summable at every finite M.
Consequently its covariance double sum and the Fourier representation
can be interchanged absolutely. The equality in AX14 has the correct
normalization; the two possible Fourier signs give the same integral
because G_beta, and hence the canonical density, is even.

Writing Delta G=G_c-G_beta, entrywise GKS gives

\[
\left|\sum_{x,y}\phi(x/M)\phi(y/M)
 e^{ir_N(x_1-y_1)}\Delta G(x-y)\right|
\le\sum_{x,y}\phi(x/M)\phi(y/M)\Delta G(x-y).
\]

The right side is exactly the positive Gaussian variance increment.
It is finite at every finite M even at the critical endpoint, since
the coefficients are summable and |G|<=1. Dividing by Z_M and applying
AX6 proves AX15. No sign is asserted for the Fourier integral's own
temperature difference. Passing from finite coefficient truncations,
if desired, uses these deterministic summable tails and requires no
new critical-volume estimate.

With M=N/eta, AX5 gives S_c(M^-2)<=eta^-2 S_N. Its extra square root in
AX15 costs another eta^-1, giving exactly

\[
|I_\beta-I_c|/S_N\le C\sqrt{hS_N}\,\eta^{-3}.
\]

The oscillation has modulus one in the real-space comparison. The
proof therefore never applies HC's Schwartz seminorm bound to a
profile whose modulation frequency grows with eta^-1.

Using AX11 twice and the already paid S_beta<=C S_N comparison yields
AX19. For 0<epsilon<=eta_0^8, eta=epsilon^(1/8) balances eta with
sqrt(epsilon) eta^-3. For larger epsilon the constant comparison in
AX4 bounds the left side, and increasing C absorbs it in AX17. At h=0
the equality is exact, so no infinite resolving scale is used. These
cases prove AX17 for every sufficiently large real N and every
allowed h, with constants independent of both.

The direction of AX18 is also correct. At k_N the adjacency symbol is
6-N^-2>0. HC13 gives
S_beta^-1<=S_c^-1+h(6-N^-2), whose inversion implies the stated lower
bound with 6. It does not give an upper Fourier temperature order.

For q in a fixed compact subset of (0,infinity), the replacement scale
N/sqrt(q) remains uniformly large. Stieltjes positivity compares
S_c(qN^-2) and S_N from both sides by constants depending only on that
compact set. Applying AX17 proves AX21. For the final normalized-ratio
claim, the denominator S_beta(N^-2)/S_N is bounded away from zero once
d_N is small; subtracting the two quotients then costs only C_(a,b)d_N.
This uses no derivative, continuity, or monotonicity of the schedule h_N.

## 5. AX22–AX23 and Corollary 3: which spectral law is preserved

AX22 is a probability measure, including the mass a_beta/S_beta(lambda)
at y=1. A finite spectral point t maps into [0,1); a possible t=0 atom
maps to zero. The algebraic identity

\[
\frac{\lambda+t}{q\lambda+t}
 =\frac1{q+(1-q)t/(\lambda+t)}
\]

proves AX23 for the continuous part, and the kernel is one at the
constant-term atom. No constant term or possible zero atom is lost.

Every kernel in AX23 is continuous and bounded on [0,1] for fixed q>0.
Compactness therefore permits taking a common subsequence of the two
moving probability measures. AX21 makes their limiting transforms
equal. For x=1-y, the expansion of 1/(1+(q-1)x) converges uniformly for
|q-1|<1, and determines every x moment. Equality of the transforms on
[1,2] therefore makes all polynomial integrals equal, and polynomial
density identifies the two measures. This proves convergence of their
distance in any metric inducing weak convergence on [0,1].

The cluster-set assertion is consequently valid along any common
sequence of real scales tending to infinity. It is stronger than
comparing a single source variance but does not select a unique
critical spectral law. No derivative estimate from the companion
manuscript is needed for this argument.

## 6. AX24–AX30: susceptibility bias, rare tails, and entropy

At strictly subcritical beta, susceptibility finiteness makes the
Fourier series continuous at zero. Thus S_beta(0)=chi_beta. Monotone
convergence in the Stieltjes representation gives
a_beta+integral nu_beta(dt)/t=chi_beta<infinity; in particular nu_beta
has no atom at zero. The proposed pi is a probability measure on
(0,1], allowing accumulation near zero and a constant-term atom at one.

Dividing its spectral density into AX22 yields dmu/dpi=y/r with
r=S_beta(lambda)/chi_beta. The equality also holds at y=1. Equivalently
r=integral y dpi. These facts justify AX24; the two normalizations are
different moving probability measures.

Twice AX23 at q=2 minus one gives exactly y/(2-y), proving AX25 and
0<=b_N<=1. The compact-q error bounds the corresponding cooled integral
from below by b_N-Cd_N. The integrand is at most b_u off A_u and at most
one on A_u. Solving that affine bound proves mu_beta(A_u)>=q_N, with
q_N in [0,1]. On A_u, 1<=1/y<=1/u, so AX24 gives

\[
r q_N\le r\mu_\beta(A_u)
 \le\pi_\beta(A_u)
 \le(r/u)\mu_\beta(A_u)\le r/u.
\]

Thus the claimed order S_N/chi_beta requires, and correctly retains,
a positive lower bound for q_N with fixed u. It is not a conclusion
for arbitrary critical shapes.

I checked the scalar OE3–OE4 argument directly in its stated adopted
subcritical setting. Lebowitz bounds each native edge's derivative
contribution by its two cross pairings. Summing the three positive
coordinate directions and those two orientations gives 6chi^2.
GKS gives nonnegative derivative terms, and a larger still
subcritical parameter dominates their sums on a compact interval.
Integrating -partial_beta(1/chi)<=6 up to the divergent critical
endpoint gives chi_(beta_c-h)>=1/(6h), in the required direction.
Together with AX17 this proves AX28 and r tending to zero in AX20's
window. The section appropriately excludes h=0 from this probability
normalization.

For each fixed strictly subcritical beta and lambda>0, mu is absolutely
continuous with respect to pi with density y/r. Its logarithm gives
AX29 exactly. The potentially negative integral is finite since

\[
\int(-\log y)\,d\mu
 =r^{-1}\int y(-\log y)\,d\pi\le (er)^{-1}.
\]

The positive part is bounded by log(1/r); hence there is no undefined
infinity-minus-infinity operation in that identity. The upper entropy
bound in AX29 follows because log y<=0.

Binary data processing on A_u gives, with a=mu(A_u) and p=pi(A_u),
D>=a log(1/p)-log 2. If p=0, then a=0 and the claimed lower bound is
trivial with q_N=0; otherwise the displayed derivation applies
directly. When r<u, p<=r/u<1 and log(u/r)>0. Substituting a>=q_N gives
AX30 with the correct direction. A positive lower bound on b_N along
an unbounded family permits fixing u with b_u below it, after which
d_N tending to zero gives a positive q_N floor on that family. AX28
then gives the stated c log(1/(h_NS_N))-C lower bound there.

This is a conditional entropy divergence and a conditional rare-tail
lower bound. Neither positivity of b_N on the original full scale
family nor a reverse-entropy rate is proved or used. A possible
classical-residue shape is correctly left as a case where the
condition can fail.

## 7. Final scope and execution record

The new unconditional deduction, at the explicitly adopted actual-model
antecedents, is canonical-axis thermal stability AX17–AX21 and the
preservation of observation-biased spectral cluster sets. The bias
identity and finite-scale probability/entropy inequalities are exact;
the nonvanishing tail and entropy-growth consequence retains its
separate positive-shape assumption.

No temperature derivative is identified with a physical dilation
derivative. No critical spectral shape, anomalous exponent, fixed
pure-power amplitude, all-real-mesh law uniqueness, non-Gaussian
witness, or required OS/Moebius limit is certified. The original
conformal scaling-limit problem remains **OPEN**.

This review used analytic verification and file-identity calculations.
No numerical simulation or executable mathematical checker was used as
proof. The author's frozen main and all peer units were read-only.
The final reviewed main remains SHA256
**0bb9b4fa25ced7ae96b0f01bb9168dd984330e7e6e0e8aad355958ae64236a10**.
