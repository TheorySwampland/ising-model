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

## Evidence and next estimate

The [source audit](../work/source-audit.md) checks the original quantifiers, critical Gibbs-state uniqueness, the published two-point lower inequality, normalized compactness, and the distinctions between regular variation, amplitude, and law shape. The available nonlinear lower inequality has growing slack throughout the candidate interior exponent range; it cannot be treated as an asymptotically saturated equation.

The current route has reached an explicit obstruction: its available decoupling error contains r²/m. With all radii proportional to the observation scale n, that bound grows like n and gives no contraction. Dividing by a susceptibility would require a lower occupation or correlation estimate after deleting explored backbone edges; the available Griffiths comparison is an upper bound. Section 8 preserves this attempted argument and its exact missing estimate.

The full-sequence investigation is separately checking normalized positive-source Lee–Yang coordinates and a fourth-moment method to reconstruct relative variances from a non-Gaussian anchor. Those conditional results will be recorded with their complete proofs and reviews in the next batch. No low-root convergence, persistent non-Gaussian anchor, or signed pure-amplitude drift estimate is currently established.

No claim is made that the original problem, either initial priority, or a non-Gaussian subsequence has been established. No proof in another unit is modified by this work.
