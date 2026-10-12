# Complete independent review of local critical heating

Reviewer: **survey_late**, Ising 3.3.2, 2026-10-12 UTC.

**Decision: PASS on the stated inherited input; no mandatory correction.**
The complete [canonical manuscript](local-energy-heating-continuation.md),
all eight sections, equations (1)–(21), unnumbered conclusions, source
qualifications, and the finite-check description were read and checked.

## 1. Exact subject and reviewer scope

This review binds the following canonical bytes:

| Item | Value |
| --- | --- |
| Path | work/local-energy-heating-continuation.md |
| UTF-8 bytes | 16374 |
| LF count | 331 |
| SHA256 | 3c5cf590c21341ecabe06912b81e8b06b76f45b9a5bd78ac7458d0836ea8cfa5 |
| Git blob | 944588a69d7fd3440feb4003c6d76a29afe332f9 |
| Coverage | Entire statement and proof, (1)–(21) |

The reviewer previously helped derive a separate local-cooling comparison.
That participation is disclosed: this is not an independent first discovery
or re-certification of that cooling argument. The reviewer did **not**
participate in constructing the new heating continuation or signed-profile
theorem. The early heating draft was frozen before its first complete
review; its SHA256 was
c52aa13c30cf78dac3465445db71353c6128d0bf1a7cf6af81094cd5cce6d91e.
This canonical text, including its added cooling proof, all-real likelihood
moments, and conditional Schwartz-moment statement, then received the present
new complete review. The prior draft vote is not silently transferred.

The original critical-energy estimate (3) is an explicit adopted input.
The reviewer read the operative all-branch proof in legacy unit 3
crossover-energy-response.md, including its equations (23)–(25), and the
positive-branch native-energy-curvature.md proof through (16). The reviewer
also fully read unit 3.3.7 thermal-geometry.md. These reads were at the
manuscript's fixed remote main
070dcdf05c3784093e896738009e50a0c6670f56. They do not amount to a new audit of
every ancestor of the DSS marked-edge, Euclidean-tangent, or classical-field
theorems. The manuscript states this dependency correctly.

## 2. Finite Ising and matrix scope: (4)–(9)

The pairing inequality is valid for repeated labels: deleting two identical
spin labels leaves a lower-order product, and the full nonnegative pairing
sum contains the subfamily pairing those two labels together. Because the
coefficients of \(H^k\) are nonnegative, the Gaussian comparison applies
termwise before centering. The equal first moments justify subtracting the
same linear trace. The sufficient condition \(u\|B\|_{\rm op}<1\) pays
absolute Gaussian exponential summability for indefinite \(B\).

A nonnegative diagonal of \(A\) is harmless. It contributes a deterministic
constant to the spin energy, which disappears from its centered variable
and normalized likelihood. It remains in the Gaussian trace budget, possibly
making that bound larger. Repeated-label Wick comparison, the replica
contractions, and the continuation still hold. No inverse of \(G\) is used;
its positive-semidefinite square root suffices.

The factors in the two-replica argument are correct. Although
\(H=\sigma^{\mathsf T}A\sigma/2\), its replica variable is
\(Z=\sigma^{\mathsf T}A\tau\), so
\[
EZ^2=\operatorname{Tr}(AGAG)=T.
\]
Applying four-spin Wick domination in each independent replica gives
\[
EZ^4\le3T^2+6\operatorname{Tr}B^4\le9T^2.
\]
For the two-replica likelihood,
\[
E[L(\sigma)L(\tau)-1]^2=(1+q)^2-1=2q+q^2.
\]
Cauchy–Schwarz against the same \(Z^2\) proves (9), with its stated
constant \(3T\). Entrywise nonnegativity, not positive-semidefiniteness of
\(A\), is the essential hypothesis.

For a fixed finite support and parameter, all tilted observables are bounded
local functions. Free outer-volume limits therefore give exactly the stated
normalized local tilts. The matrix inequalities pass through that finite
support limit. The subsequent scale limit introduces no finite-box boundary
replacement.

## 3. Continuation and compact uniformity: (10)–(14)

With \(T_{N,s}\le2C\) and
\(\delta\le(8\sqrt{2C})^{-1}\), one has
\(4\delta\|B_{N,s}\|_{\rm op}\le1/2\). Equation (6) thus bounds
\(E e^{4\delta Y_{N,s}}\) uniformly. The exponentials at \(\delta\) and
\(2\delta\) converge to one in probability and are uniformly integrable.
This proves (11) using only a one-sided positive exponential estimate.

Convexity supplies the separate center control:
\[
0\le g_s'(\delta)
\le[g_s(2\delta)-g_s(\delta)]/\delta.
\]
It is valid because the fixed-scale energy is bounded and the log Laplace
transform smooth. The argument does not differentiate its Gaussian upper
bound. Vanishing TV transfers convergence in probability to the next actual
law, and this center estimate recenters it there. The normalizer identity
(13) retains exactly the needed \(\delta(m_s-m_0)\) term.

The number of steps for a fixed terminal parameter is finite. At its nodes,
\[
T_{N,s_j}\le C\prod_{i<j}(1+o_N(1)).
\]
For this finite product the bound is eventually \(2C\), so the same step
length remains available. One can equivalently maintain
\(\limsup_NT_{N,s_j}\le C\) as the induction invariant. There is no assertion
uniform over a number of steps diverging with the scale.

The trace and center increments sum to zero over the finite partition.
Their compact-parameter uniformity is also justified: \(m_s\) is increasing
by convexity, and \(T_s\) is a polynomial with nonnegative coefficients in
the nonnegative correlations, each increasing by GKS. Thus their deviations
from the initial value are bounded by their terminal deviations. Convexity
gives the analogous bound for \(g_0\). Running to \(2S\) correctly pays the
original-base forward \(\chi^2\) identity.

## 4. Actual profiles, cooling, and signed likelihoods: (1)–(3), (15)–(18)

The constants \(K,L\) are fixed before the supremum over profiles and
translated cubes. The full marked-cube energy in (3) dominates the variance
of each nonnegative bounded subprofile by GKS positivity of energy
covariances. Enlarging the fixed macroscopic cube by a fixed factor and
translating it preserve the required vanishing. The squared-Coulomb shell
sum has order \(R\) per endpoint and \(O(R^3)\) endpoints, canceled by
\(R^{-4}\) in (15). These facts supply one uniform initial trace bound and
one uniform initial convergence in probability.

The new presentation of the already-known cooling step is valid. For
\(0\le u\le2S\), all perturbed couplings remain nonnegative at sufficiently
large \(R\), uniformly over the class. GKS gives
\(G_{R,-u}\le G_c\) entrywise, hence \(T_{R,-u}\le T_{R,0}\).
Expanding (6) at each of these actual bases gives
\(\ell_R''(u)=\operatorname{Var}_{\mu_{R,-u}}H_R\le T_{R,0}/2\).
Integrating twice proves the constant \(C_{K,L}u^2/4\) in (16).
Its value at \(2S\) supplies uniform integrability at \(S\).

The signed split (17) is centered throughout under the same original
\(\mu_c\). Hölder therefore combines the two positive-profile statements
without using GKS in a signed intermediate comparison. Convexity bounds the
log Laplace transform on a compact real interval by its endpoint values.
The sequential argument is sufficient for profiles, locations and bounded
parameters that vary arbitrarily with the real scale.

All density formulas in (18) are exact, including negative real \(p\).
At each fixed scale the likelihood is positive and bounded above and below,
so those moments exist. In particular,
\[
\chi^2(\mu_c\Vert\mu_{R,s})
=e^{g_R(s)+g_R(-s)}-1
\]
uses both signs of the original log Laplace transform. The reverse moments
under the tilted law have the stated exponent
\(g_R((1-p)s)+(p-1)g_R(s)\). Both relative entropies and TV then follow
with the displayed constants.

The additional claim about all fixed absolute energy moments is justified.
The signed \(Y_R\) tends to zero in original probability, while (2) bounds
\(E e^{M|Y_R|}\le e^{g_R(M)}+e^{g_R(-M)}\) uniformly for every fixed \(M\).
Consequently \(|Y_R|^p e^{S|Y_R|}\) is uniformly integrable and its expectation
tends to zero for each fixed \(p>0,S\). Since \(e^{g_R(s)}\ge1\), this
controls the absolute moment under every \(|s|\le S\) tilted law. In
particular the actual centered energy variance there vanishes. The same
argument is uniform over the stated profile class.

## 5. Field and moment scope: (19)–(21)

Whole-configuration TV contracts under every measurable observation map.
Equation (20) is exactly original-law Cauchy–Schwarz against the forward
likelihood error; it does not require a moment bound under the heated law.
For the finite real sources in (21), pairing gives
\[
E_{\mu_c}|M_i|^{2m}\le(2m-1)!!\,c_i^{2m}V^m.
\]
Hölder bounds the squared product by
\((2m-1)!!\,V^m\prod_i c_i^2\), proving the claimed constant.
Absolutely summable lists pass by fixed-scale truncation, retaining their
actual variance envelope.

Thus the mixed-moment transfer has precisely its stated normalization
premise. It neither proves an unknown anomalous envelope bound nor weakens
the original question to finitely many tests. The pre-existing
variance-normalized envelope is credited as such; no new full review of
that ancestor is claimed here. Field-law transfer alone does not establish
existence, the pure power, non-Gaussianity, or Möbius covariance.

## 6. Prior scope, finite checks, and conclusion

At the pinned remote snapshot, thermal-geometry.md really uses positive
coupling increments, but its finite-box vanishing statement requires
\(sL^2\to0\). Legacy unit 3's full-spin fixed-strength theorem uses
\(e^{-\theta E_B}\); its other positive rank-one source insertions are
different observables. The new work therefore correctly identifies (9)
and the finite-step reuse of the actual-law budget as its added mechanism.
This is a scope check of inspected repository sources, not an exhaustive
historical-priority assertion.

The reviewer read the complete finite-check script and saved JSON, but did
not rerun them. They exhaustively enumerate the finite spin configurations
and replica pairs using floating-point arithmetic and explicit tolerance.
The reported twelve cases and counts match the script. These regressions
check the finite algebra and indefinite-matrix case; they do not certify
the inherited critical limit (3).

No mandatory change was found in this canonical manuscript. The theorem
is accepted with (3) as its visible inherited original-model input and with
the exact local-support and normalization scopes above. The original
fixed-power non-Gaussian conformal-limit problem remains **OPEN**.
