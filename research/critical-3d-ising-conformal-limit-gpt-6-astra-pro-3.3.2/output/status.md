# Current status

Updated: 2026-10-06. Initial source snapshot: `f0b3f4bdf6165b10c6b543626709258e0f2dc13d`.

## Original obligations

| Obligation | State | Remaining mathematical issue |
|---|---|---|
| Fixed pure power, one constant, and 1/2 < Δσ < 1 | Open | Exponent existence, regular variation, and finite nonzero amplitude are separate statements; none has been proved for the prescribed state. |
| Full convergence in S′ and all Schwartz mixed moments | Open | Variance-normalized tightness and automatic mixed-moment convergence have been rechecked. Uniqueness of the full limiting law remains missing. |
| Non-Gaussian law | Open | No actual-model scale-uniform non-Gaussian witness has been supplied. |
| Required OS properties of the final field | Open as a conjunction | The fixed-power final field is not constructed. Several inherited tangent-field packages retain their own hypotheses and review status. |
| Smooth separated correlations and all allowed Möbius maps | Open | Covariance identification or scale invariance alone does not establish the higher conformal hierarchy. |

## Retained actual-model results

The [local odd-field proof](../work/local-odd-field-projection.md) and its [independent review](../work/review-local-odd-field-projection.md) establish the following for the exact prescribed critical free nearest-neighbor state.

* For every pair of fixed real local odd observables F,H, the ratio E[F τ_xH]/G(x) tends to L(F)L(H), along all distant endpoints and directions. The linear amplitude functional satisfies L(σ_v)=1; odd monomials have strictly positive amplitudes.
* With the reference spin variance normalization b_N, the residual b_N Σ_x[τ_xF−L(F)σ_x]f(x/N) tends to zero along all positive real N→∞, in every finite L^p, with every mixed residual moment, and in law in strong S′. The all-moment estimate is proved by GKS parity toggles before applying ordinary spin pairing.
* A fixed finite strictly positive bond perturbation has a finite positive far-field amplitude ratio. The source-incident single-edge current tends to Poisson(β_c), with an exact total variation error in terms of G(x−v)/G(x)−1. Joint edge independence is not asserted.
* The inspected additive gradient and strict logarithmic lower-growth bound give uniform relative translation stability for displacements of size O(log |x|). They do not control displacements proportional to |x|.

These use Panis v1's qualitative current IIC and fixed-window mixing in d≥3. Uniform exponential current bounds justify all unbounded local insertions. The proof's constants and limit order have been checked; no growing-support version of the IIC theorem is presumed.

## Conditional full-sequence improvement

The [Lee–Yang coordinate theorem](../work/lee-yang-coordinates.md) identifies scalar standardized law convergence with convergence of every ordered normalized inverse-square zero mass p_j, equivalently ℓ¹ convergence of the squared masses. It retains escaping variance as the Gaussian exponential in the canonical entire function; it does not assume that every abstract parameter sequence defines a probability law.

The entire function can be approximated uniformly from its first J roots with error at most |z|⁴ exp(|z|²/2)/(32J). The exact geometric response has budget J_f(t)=Σ_j p_j²|ℓ_j−k_f|. Its high-index tail is at most 2L_f/(J+1), with L_f bounded along fine scales. Thus a cutoff J(t)=ceil((1+t)^(1+ε)) makes the omitted tail integrable. The new estimate still needed is convergence or a suitable integrable centered response for the retained low roots of each determining positive probe.

The [fourth-moment theorem](../work/fourth-moment-variance-reconstruction.md) removes the separate relative-variance premise when a non-Gaussian anchor exists. For an anchor h with fourth deficit at least b_*>0, the deficits of h and h+m⁻¹τ_(m³)f recover V_a(f)/V_a(h) with error C(m⁻²+a), uniformly in sufficiently large m and fine a. Native cross covariance is O(1/R), and the lattice-rounding correction is applied only to the already reconstructed variance.

Consequently, full standardized positive-source shape convergence plus one non-Gaussian source implies the full variance-normalized non-Gaussian field limit, all mixed Schwartz moments, covariance uniqueness, and regular variation. These are conditional implications. Neither premise has been established for the prescribed model.

## Block scales and source responses

The [growing-block theorem](../work/growing-block-normalization.md), independently checked in [two](../work/review-growing-block-full-sequence.md) [reviews](../work/review-growing-block-source-audit.md), gives for symmetric cube averaging \(T_{R,N}\) and the normalized reference probe

\[
\|X_N(T_{R,N}\psi-\psi)\|_{L^p}
\asymp_{p,\psi}\min\{1,(R/N)^2\},
\quad R\in\mathbb N,\quad N\ge N_0,
\]

for every fixed finite \(p\ge1\). For \(R\le N\), the corresponding upper estimate holds for every Schwartz test. For \(R/N\to\infty\), the reference residual variance is \(1+O(N/R)\). These actual-model bounds compare smoothing at one observation scale; they give no ratio between the normalizers at two observation scales. They rule out replacing macroscopic blocking by fixed-local projection.

A repaired diagonal construction gives some slowly growing local supports with residual convergence on every Schwartz test and in strong S′. Its thresholds use a test-uniform covariance seminorm and compensate for the varying moment constants. It gives no prescribed polynomial support scale. For majority, the earlier absolute Walsh-coefficient constant grows exponentially with block volume even after projection normalization. The subsequent convex-order theorem below replaces that moment bound by polynomial constants; the earlier exponential calculation remains valid for its specified coefficient constant.

The [source-response bridge](../work/iic-lee-yang-response-bridge.md) and its [review](../work/review-iic-lee-yang-response.md) prove that fixed local odd projection survives all fixed-order geometric derivatives and all compact entire source jets. Separate variance normalization preserves this equivalence when the projection amplitude is nonzero.

The same note gives an exact two-endpoint positive-source example in the prescribed critical state. When the two lowest normalized zeros merge, every fixed entire source derivative of two source paths can agree asymptotically while their individual centered root velocities have different limits. Both root coordinates still converge, and this is not a counterexample to the fixed smooth-probe scale-limit target. The stable transferred object is the signed response of a separated zero cluster:

\[
\partial_t\sum_{\lambda_j\in\Gamma}h(\lambda_j)
=-\frac1{2\pi i}\oint_\Gamma h'(z)\frac{\partial_t\varphi_t(z)}{\varphi_t(z)}\,dz.
\]

The formula remains valid through internal mergers when the contour stays uniformly zero free. Local replacement transfers this response; its convergence, vanishing, or integrability for the spin family is still unproved.

## Convex order removes the exponential moment loss

The [coordinate-oscillation theorem](../work/lipschitz-local-odd-moment-comparison.md) and its [two](../work/review-lipschitz-moments-full-sequence.md) [reviews](../work/review-lipschitz-moments-source-audit.md) prove the following. For any real odd spin function F, let \(a_i\) be one-half of its coordinate oscillation and \(H_F=\sum_i a_i\sigma_i\). Then

\[
\mathbb E\Phi(F)\le\mathbb E\Phi(H_F)
\quad\text{for every finite convex }\Phi,
\qquad
\mathbb E F^{2m}\le(2m-1)!![\operatorname{Var}H_F]^m.
\]

The convex comparison uses FKG and spin-flip symmetry; the final moment estimate also uses the ordinary linear-spin pairing theorem. No monotonicity of F is required. The direct odd-power expansion supplies an independent proof of the even-moment comparison. This is convex domination by an Ising linear source; it is not full convex domination by a Gaussian variable.

For a local odd O, set \(A_O=\sum_i a_i(O)\). The signed smeared-field bound becomes

\[
\mathbb E\left|b_N\sum_x\tau_xO f(x/N)\right|^{2m}
\le(2m-1)!!A_O^{2m}[Q_N^+(f)]^m.
\]

This replaces the inverse-correlation Walsh constant and gives \(|L(O)|\le A_O\). Majority on m spins has \(A=m\), and its spin-projection-normalized field has moment constant at most \(m^2\). Its residual constant is at most \(m^2+1\). The independent supplement also proves a replica convex-order bound for arbitrary centered functions, with Gaussian even-moment proxy \(2\operatorname{Var}H_F\).

The moment cost has therefore improved from exponential to polynomial for majority. The rate of covariance cancellation for a growing support is still unproved. Linear averages already have \(A=L=1\) at every radius while retaining the macroscopic convolution residual, so uniform moment bounds cannot by themselves close that gap.

## Evidence and next estimates

The [source audit](../work/source-audit.md) checks the original quantifiers, critical Gibbs-state uniqueness, the published two-point lower inequality, normalized compactness, and the distinctions between regular variation, amplitude, and law shape. The available nonlinear lower inequality has growing slack throughout the candidate interior exponent range; it cannot be treated as an asymptotically saturated equation.

The current route has reached an explicit obstruction: its available decoupling error contains r²/m. With all radii proportional to the observation scale n, that bound grows like n and gives no contraction. Dividing by a susceptibility would require a lower occupation or correlation estimate after deleting explored backbone edges; the available Griffiths comparison is an upper bound. Section 8 preserves this attempted argument and its exact missing estimate.

The remaining estimates on the present route are concrete and independent:

1. Establish full-scale convergence of the low normalized root coordinates for a countable determining positive cone, or an adequate macroscopic signed cluster-response bound. Individual-root estimates must account for the proved merger instability. The omitted high roots already have a uniform summable budget at the displayed cutoff.
2. Establish one persistent non-Gaussian anchor, for example a positive limiting fourth deficit. A finite-scale non-Gaussian variable does not supply this uniform conclusion.
3. After regular variation identifies κ, establish a finite signed integral of k_ψ(t)−κ, where k_ψ=½∂_t log V_ψ. This is equivalent to a positive finite limit of e^(−2κt)V_ψ(t), and remains separate from regular variation.

The strict target exponent range and the full OS/Möbius assertions also retain their own obligations. No unreviewed endpoint or arbitrary-tangent package is imported to discharge them.

## Verification and retained scope

Complete independent reviews accompany the local-odd, Lee–Yang, fourth-moment, block-scale, source-response, and convex-moment proofs. The [finite-check report](research-identities.json) records 52,269 passing comparisons, including 19,078 exact rational comparisons. These validate finite identities and implementations, with explicit binary64 and truncation limits. They do not establish the open asymptotic inputs.

The source audit records the accepted IIC version's unchanged needed quantifiers and its theorem renumbering. All source theorem applications remain tied to their actual state, dimension, and order of limits.

No claim is made that the original problem, either initial priority, or a non-Gaussian subsequence has been established. No proof in another unit is modified by this work.
