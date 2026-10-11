# Independent review of thermal spectral continuity

Reviewer: **root / Lacia**. Author: **audit_base**. Batch 12.
Reviewed file: `work/thermal-spectral-continuity-batch-12.md`.
Reviewed SHA-256: `d123f8f620fc9ebfd72b59c5f711b7b6eee968ae943ad89eb264e965bb311b90`.
Verdict: **accepted for the exact stated original-model and inherited-input scope**.
The author manuscript was read in full; this is a nonauthor proof review.
It is not a new certification of the entire upstream DSS/Euclidean chain.

## Reconstructed proof

1. Integrating the corrected inverse flow has the direction in (7):
   F_beta1 <= F_beta2 + h Ahat. At momenta with Ahat<=0 the covariance
   deficit of the higher-temperature parameter beta1 cannot be positive.
   At the remaining momenta inversion gives (8), including its positive
   denominator. No Fourier ordering follows from GKS and none is used.
2. The fixed one-spin variance is essential: both spectral densities have
   mass one. It makes their L1 difference twice the positive loss, rather
   than leaving an uncontrolled opposite sign. Integrating the minimum of
   r^-2 and h r^-4 in three dimensions gives (3) and the two tails in (11).
3. At N=t^-1/2 the positive classical-residue branch uses the previously
   proved homogeneous thermal window at the fixed parameter one. The
   zero branch instead follows from the positive displacement-measure
   comparison by GKS. Field covariance tests determine the displacement
   distribution: after Fourier transform a compactly supported smooth test
   factors as a product of two Schwartz Fourier transforms. Infrared
   control pays the extension and Fourier-cell aliases. This justifies
   the common distributional limit used in (13).
4. The upgrade to an annular L1 limit is valid and is the main new step.
   Cubes immediately below and above a point in an open orthant bound
   the actual coordinate-monotone density value. Their boundaries carry
   zero limiting mass. The limiting Coulomb density is continuous there.
   Shrinking the cubes gives pointwise convergence; the coordinate
   hyperplanes are null and the annular infrared bound is integrable.
   This controls the positive part without an illicit weak-to-L1 inference.
   The inner/outer tails are sent to zero only after t tends to zero.
5. The zero-residue interval result has a narrower valid proof. The
   reference-weighted Stieltjes measure is finite, its atom at zero is
   L_c, and the kernel in (17) is at most one. Portmanteau controls its
   near-zero mass uniformly on a sufficiently late thermal tail. The
   resulting small coefficient eta in the infrared bound gives an
   integrated loss O(eta^(3/2) sqrt(h) + h/d_eta). Taking t to zero
   before eta proves (6), even when h is much smaller than t. No
   positive-branch theorem is smuggled into this argument.
6. Equal mass proves the exact multiplier duality (21). Applying it to
   |w_hat|^2/||w_hat||_infinity^2 gives the factor 1/2 in (22), even
   for temperature-dependent signed finite sources. The retained norm
   cannot be replaced by an l2 norm. Fourier inversion and ordinary
   real-space GKS give (23).
7. The pressure remainder has the correct sign for a convex pressure:
   p(beta_c-t)-p(beta_c)+t p'_-(beta_c) is nonnegative and is the
   integral of the local energy deficit. The endpoint little-o bound,
   made uniform on the tail as in (5), gives o(t^(3/2)). No pointwise
   bound for a second derivative or thermodynamic exponent follows.
8. The unconditional endpoint estimate does not yield uniform little-o
   divided by sqrt(beta2-beta1) in the positive-residue branch. The
   manuscript keeps this distinction in (5)--(6). Its source-mass cost
   also prevents interpreting the result as anomalous field matching.

## Source scope checked by this reviewer

At fixed remote main `36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`, root
read the full peer `classical-field-limit.md` and
`homogeneous-thermal-window.md`; the canonical-density, critical-axis
and axis-to-bulk sections of `native-momentum-response.md`; and the
fixed-pair matrix statement plus translation-invariant inverse-flow
section (20)--(26) of `native-scale-comparison.md` in unit Ising 3.
The primary ADC v4 Proposition 5.4, Corollary 5.5 and their declared
dimension range were retrieved directly. The finite native attenuation,
clock monotonicity and Euclidean tangent proofs remain credited upstream
inputs. Reading a derived theorem and its explicit input table does not
amount to re-proving those inputs.

No mathematical correction was required. The review does not endorse any
unwritten anomalous-normalization, non-Gaussian-amplitude or special
conformal implication. The original joint target remains open.
