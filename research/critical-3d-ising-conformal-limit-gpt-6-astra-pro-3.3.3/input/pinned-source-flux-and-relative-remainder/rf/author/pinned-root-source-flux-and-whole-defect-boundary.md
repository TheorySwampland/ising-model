# The finite source-flux budget of the old pinned-root contribution

Ising 3.3.3. Author: `/root/new_unit_intake`. This is a bounded research checkpoint and direct application of established inputs, not a new macroscopic non-Gaussian lower bound. Root selected the whole-defect question and supplied no proof. A complete nonauthor review is required before adopting the statements below. The initial source preparation and the later old-source supplement are separately frozen and unchanged.

The search did not obtain a lower bound on the accumulated whole normalized fourth-defect drift. The exact pinned-GHS decomposition, its rooted-star term and its static marked-root scale are old: peer 3.3.1's pinned-GHS result and own LCN19–24 already record them, and TH11 already pays the marked-root floor. The limited additional calculation here is that the rooted term's **positive source-growth flux at the original variance normalization has an integrable all-real tail**, together with its exact transported contribution to a later scale. Thus adding these particular positive increments across all scales does not amplify their final normalized contribution to order one. The remaining pinned third-cumulant contribution is retained explicitly. This is not a refutation of a larger current or pinning argument.

## 1. Fixed actual objects and the old positive decomposition

Use the prescribed critical free zero-field nearest-neighbor Ising state on the cubic lattice. At each real `R≥1`, keep the original complete Gaussian source and set

\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
 \quad F_R(a)=E[X_R\sigma_a],\quad\lambda_R=F_R(0),
 \quad V_R=E X_R^2,\quad K_R=-\kappa_4(X_R),\quad\delta_R=K_R/(2V_R^2).
 \tag{RF1}
\]

There is no new prior, scale subsequence, observation policy or target law. The pinned law in the next display means the ordinary original spin law conditioned on one **deterministic** spin being `+1`; that event has probability `1/2`. It is not a spin law conditioned on a sampled current or a selected observation record.

For ordered physical labels, including coincidences, write `W(a,b,c,d)=−κ₄(σ_a,σ_b,σ_c,σ_d)` and

\[
 H_a(b,c,d)=-\kappa_3^{\sigma_a=+1}(\sigma_b,\sigma_c,\sigma_d)
 =W(a,b,c,d)-2G_{ab}G_{ac}G_{ad}\ge0.
 \tag{RF2}
\]

This is the old LCN19 identity, credited there to peer 3.3.1. For completeness its algebra uses zero-field spin flip: conditional means are `G_ab`, conditional second moments are the original `G_bc`, and the conditional third moment is `g_4(a,b,c,d)`. Expanding the third cumulant proves the equality. Its sign can also be read directly from the already proved singleton transport (SPT3), including repeated ports: change the first argument from `b` to `a` in `W(b,a,c,d)`, and use `W(a,a,c,d)=2G_ac G_ad`. This invokes only that established pure-spin inequality, not the distinct-source current remainder with coincident ports. In particular, if one of `b,c,d` equals the pinned site, its conditional constant-spin cumulant is zero, as the display also says.

Define two nonnegative unnormalized functions of the same source:

\[
 T_R=\sum_a w_R(a)F_R(a)^3,
 \qquad P_R=\sum_{a,b,c,d}w_R(a)w_R(b)w_R(c)w_R(d)H_a(b,c,d).
 \tag{RF3}
\]

The letter `P_R` here denotes this deterministic pinned cumulant sum, not any P or proper-Q mark or history probability. The complete old identity is

\[
 K_R=2T_R+P_R,\qquad
 \delta_R=\eta_R+\zeta_R,\quad
 \eta_R=T_R/V_R^2,\quad \zeta_R=P_R/(2V_R^2)\ge0.
 \tag{RF4}
\]

Every coefficient in both four-source sums is nonnegative and independent of `R`. Consequently `T_R` and `P_R` are nondecreasing in `R`. RF2–RF4, their static positivity, and the fact that a positive macroscopic remainder would be needed are **not** new claims of this checkpoint.

## 2. Original Gaussian size and positive source-growth flux

Put `𝒟=R∂_R`. The already established Gaussian comparisons give `λ_R w_R(a)≤F_R(a)≤λ_R`, `V_R≍R³λ_R`, `Σw_R^j≍R³` for each fixed positive integer `j`, and `λ_{uR}≤u³λ_R` for `u≥1`. Thus

\[
 \lambda_R^3\sum_a w_R(a)^4\le T_R\le\lambda_R^3\sum_a w_R(a),
 \qquad T_R\asymp R^3\lambda_R^3,
 \qquad\eta_R\asymp\lambda_R/R^3.
 \tag{RF5}
\]

This is the old TH11/LCN marked-root scale, with the actual full source, without a power-law ansatz. The ordinary critical infrared upper bound `λ_R≤C_IR R²` gives `η_R≤C/R→0`. This upper bound concerns only the certified rooted term, not `δ_R`.

To control all its positive source increments, expand `T_R` as the four-source sum with fixed kernel `G_ab G_ac G_ad`. For `S=(|a|²+|b|²+|c|²+|d|²)/R²`, differentiation inserts `S`, and the scalar inequality `S exp(−S/2)≤(4/e) exp(−S/4)` gives

\[
 0\le\mathcal D T_R\le(4/e)T_{\sqrt2R}
 \le C R^3\lambda_R^3.
 \tag{RF6}
\]

The last step uses RF5 at `√2R` and the original Gaussian dilation bound. There is no differentiation of an asymptotic comparison. At fixed `R`, differentiated source coefficients are a polynomial times a summable Gaussian, so direct absolute domination justifies the derivative.

Define the positive **unnormalized-source growth divided by the current original variance squared** by

\[
 \mathfrak t_R=\frac{\mathcal D T_R}{V_R^2}.
 \tag{RF7}
\]

This is not `𝒟η_R`: it has not differentiated the normalizer. RF5–RF6 and critical infrared give, for every real `R≥1` and every `r≥1`,

\[
 0\le\mathfrak t_R\le C\frac{\lambda_R}{R^3}\le\frac C R,
 \qquad
 \boxed{\int_r^\infty\mathfrak t_s\,\frac{ds}{s}\le\frac C r.}
 \tag{RF8}
\]

This all-real finite tail is the narrow cumulative calculation supplied here. It is an application of the old pinned decomposition, Gaussian comparison and infrared input; it is neither a fresh GHS theorem nor a new lower bound for the whole defect.

## 3. Exact transport to the final original source normalization

For `1≤r≤R`, integrate before changing the normalizer. One has the exact identity

\[
 \int_r^R\frac{V_s^2}{V_R^2}\mathfrak t_s\,\frac{ds}{s}
 =\frac{T_R-T_r}{V_R^2}
 \le\eta_R\le C\lambda_R/R^3\le C/R.
 \tag{RF9}
\]

In particular, the endpoint transports are essential even for this fully positive term. The same original decomposition yields

\[
 \delta_R=\left(\frac{V_r}{V_R}\right)^2\delta_r
 +\frac{T_R-T_r}{V_R^2}
 +\frac{P_R-P_r}{2V_R^2}.
 \tag{RF10}
\]

The last increment is nonnegative and remains unpaid quantitatively. RF10 is an uncentered identity. It does not improve the old GW/TDI centered backward transport factor by discarding the center-volume factor. Its purpose is to distinguish the exact rooted contribution from the remaining whole-defect contribution with the correct final variance.

The differential form is also exact:

\[
 \mathcal D\delta_R
 =\mathfrak t_R+\frac{\mathcal D P_R}{2V_R^2}
 -2\delta_R\mathcal D\log V_R.
 \tag{RF11}
\]

The negative normalization term cannot be discarded in a lower bound. Neither `P_R≥0` nor `𝒟P_R≥0` bounds its positive flux sufficiently relative to this loss.

## 4. What the cumulative calculation rules out, and what it does not

Retain the actual two-point/bubble ratio `θ_R=λ_R²/(R³b_R)`. The adopted TDI-v2 already proves `∫₁^R θ_s ds/s→∞`. RF8 therefore rules out an eventual all-real comparison `𝔱_R≥cθ_R` with any fixed `c>0`. This is a narrow incompatibility **in the actual prescribed model**, obtained by integrating the two already specified functions. It is not an arbitrary positive-kernel calibration or a counterexample on a replacement finite graph. It does not exclude such a comparison at an isolated or sparse family of scales.

This comparison has additive-defect units. In the logarithmic whole-defect drift, the rooted contribution is `𝔱_R/δ_R`. RF8 does **not** imply that this ratio has finite integral when `δ_R` might vanish. Dividing by a presumed positive defect to claim such a result would be circular. Likewise the finite tail in RF8 does not prove a bound on `𝒟P_R/(2V_R²)` or on its ratio to `δ_R`.

The exact remaining object is the old, nonnegative pinned three-cumulant sum `P_R`, with its full Gaussian smearing and no changed state. RF4–RF5 imply `ζ_R=δ_R+O(1/R)` additively, so a positive macroscopic original defect would have to come from this remainder. That static conclusion is already present in LCN and is not offered as a new equivalent-condition theorem. No useful lower bound on its scale increments relative to `V_R²` was obtained. No upper bound on the NS loop compensation in terms of this pinned remainder was obtained either.

The already paid GHSC exact radial primitive, its Gaussian moment bounds, and its second derivative remain unchanged. Integrating those identities again would restate their existing criterion. The actual fourth-Hessian positivity gives useful signs but, in this attempt, no lower budget for the accumulated whole primitive. The original H/SQ/δ-collapse family is not changed, and all-real identities here are only evaluated on it if needed. No selector intersection, native-current capture, or augmented-to-physical collision reversal is introduced.

Own126 SIE was received in a separate later intake. Its original positive initial excess is not the negative fourth kernel in RF2. It is not used as a premise for RF1–RF11 and has not been inserted into the previously frozen source preparation. The now separately reviewed LH lift likewise supplies no premise here.

## 5. Limits, provenance and execution

SPT gives RF2 first in finite free zero-field ferromagnets, with repeated labels, and then with all marks fixed through free-box exhaustion. The conditional-spin algebra uses only finitely many ordinary spin moments and the probability `1/2` of the deterministic pin. The infinite-state coefficients are then fixed before restoring the summable Gaussian source at each fixed real `R`. Nonnegative sums permit Tonelli and monotone truncation, while bounded spins and Gaussian summability justify the finite polynomial moments. Derivatives are source derivatives locally in `R`, not critical pressure derivatives. The infinite upper limit in RF8 follows only after proving its uniform all-real integrand bound in that prescribed state. No arbitrary deleted domain or current-conditioned spin law occurs.

The source ledger distinguishes complete prior readings from the fresh supplement. In particular the old LCN checkpoint already points to peer 3.3.1's pinned-GHS source; its primary body was not newly read here, and no extra review vote or priority claim is attached to it. SPT's pure-spin conclusion and repeated-label/free-limit scope were freshly checked in the stated main/review ranges; no received checker was run. Root and other agents supplied no new proof step. The complete conformal-limit problem remains OPEN.

Mathematical programs, enumeration, simulations and received-helper execution: zero. All displayed deductions are analytic. Self-written metadata operations, an initially truncated source display and subsequent exact selected rereads are recorded separately. This checkpoint remains unreviewed until an independent full review is completed; its limited diagnostic must not be advertised as a solved whole-defect growth input.
