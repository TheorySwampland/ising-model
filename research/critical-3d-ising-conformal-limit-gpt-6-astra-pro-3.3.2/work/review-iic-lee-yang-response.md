# Independent audit: IIC to entire source response and native root instability

Reviewed [IIC to source-response bridge](iic-lee-yang-response-bridge.md) in full, together with the positive-source simplicity synopsis in the new unit's `work/lee-yang-coordinates.md`, Section 7. This review checks the new deductions; it does not promote the unresolved full-sequence or pure-power target to a theorem.

## Verdict

All substantive arguments in the response-bridge note pass. In particular, the two-endpoint example is an exact example in the prescribed critical cubic state, not a replacement model. It disproves the stated support-uniform individual-root-velocity inference while respecting the note's limitation to varying sources. It does not disprove the requested fixed smooth-probe geometric-scale budget.

## Fixed-local derivative and entire-jet bridge

The identity for each derivative of `V(t)` is the ordinary Leibniz identity for finite sums on compact t intervals. Positive-probe comparison and the common covariance seminorm give `|V^(r)| <= C_r V`, which indeed bounds `b^(r)/b` and every fixed derivative of `k`. The exact derivative identity (2.3) therefore reapplies local-odd residual convergence to the fixed tests `g, Ag, ..., A^r g`; it does not differentiate an unspecified small remainder.

The phase-insertion bound (2.5) holds uniformly over all real phases because only the modulus-one exponential remains. Compact complex phase sets in (3.1) are controlled by the established Gaussian moment envelopes. Each differentiated difference contains a residual derivative, and Hölder with a fixed exponential moment bound controls the other factors. The constants may depend on the fixed local representative, test list, and derivative orders, as stated.

For own normalization, the second-moment instance of the entire-jet theorem gives `Q_F -> L(F)^2` and every positive-order derivative `Q_F^(r) -> 0`. The square-root chain rule then proves (3.3), including derivatives of all fixed orders. No Lee–Yang property for a general nonlinear local odd representative is needed or claimed.

## Root differentiation and exact two-spin calculations

Differentiating the normalized root equation gives

\[
-\partial_t\log\lambda_j
=\frac{\mathbb E[\dot Y_t\sin(\lambda_jY_t)]}
{\mathbb E[Y_t\sin(\lambda_jY_t)]},
\qquad \dot p_j=2p_jv_j.
\]

The signs in (4.2) are correct. The finite-support source simplicity used there is stated with a finite-support-dependent lower bound, not a growing-support-uniform one; the example does not contradict it.

Spin-flip symmetry yields the exact endpoint marginal `(1+g st)/4`. From it the equal-weight normalized characteristic function, root location, root slope `sqrt(2g/(1+g))`, and deficit `(1+3g)/(1+g)` follow directly. At equal weights, source symmetry together with homogeneity makes the centered velocity zero, so the note correctly does not infer velocity instability solely from the small slope.

For imbalance `epsilon=c sqrt(g)`, the variance is exactly `2[(1+g)+(1-g)epsilon^2]`. The root equation (5.7) and its rewritten form (5.9) have the correct signs. In a fixed neighborhood of pi, strict convexity, negativity at pi, and positivity at both endpoints yield exactly two roots. Uniform convergence to `1+cos(s)` excludes an earlier root outside that neighborhood. The equation first gives `delta=O_C(sqrt(g))`; its Taylor expansion then gives

\[
\delta^2/g=4+\pi^2c^2+O_C(\sqrt g).
\]

Thus both expansions in (5.8) are uniform for `|c|<=C`. Implicit differentiation (5.10) is correct: its two denominators have leading terms `+sqrt(g)D(c)` and `-sqrt(g)D(c)`, respectively. Since `D(c)>=2`, division remains uniform even as c passes through zero. The limits in (5.12) and (5.13), including their opposite signs, follow.

The generating function (5.6) is analytic uniformly for epsilon in a sufficiently small complex neighborhood of the chosen real u interval: its variance factor has zeros only at `epsilon=+/- i sqrt((1+g)/(1-g))`, away from that neighborhood. Cauchy estimates or a real shift integral therefore give (5.14) with the claimed `O(sqrt(g))` error for every fixed derivative order. Those convergent entire jets coexist with distinct first-root velocity limits, precisely as claimed. The cancellation and absolute-response constant in (5.15) also check: each p tends to `4/pi^2`, and the two limiting velocities are `+/- pi c/D(c)`.

## Cluster contours and quantifiers

The argument-principle formula (6.1) counts multiplicities. The author clarified during review that the contour and its closed interior lie in the open right half-plane, making the notation as a sum over positive spin zeros exact. Its derivative is the integral of `h partial_z(phi_t/phi)`; closed-contour integration by parts gives the minus sign in (6.2). Decomposing the difference of the two ratios gives exactly the two terms in (6.3), with denominators delta and delta squared. A merging zero inside a contour causes no denominator problem on the contour itself.

The subsequential formulation requires no derivative convergence: entire compactness supplies a boundary separation, and the fixed geometric moment bounds supply the needed uniform bound on the numerator. Hence it transfers representative-independence of the cluster response without claiming that the response converges or vanishes.

The final support warning is necessary and correctly stated. The fixed-support spin difference has leading amplified field `-U_t(v dot grad g)`, not zero. The separate growing-block note now proves the stronger all-radius reference-probe estimate

\[
\|X_N(T_{R,N}\psi-\psi)\|_p
\asymp_{p,\psi}\min\{1,(R/N)^2\}
\]

for each finite p, with the explicitly proved native assumptions. The response-bridge note may cite this stronger form, but its current Gaussian-test lower-limit reference is already correct.

With the author's contour-location clarification included, no further correction to the response-bridge note is required by this review.
