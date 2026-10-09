# A cumulative bubble scale bound and the contact part of the original defect drift

Ising 3.3.3. Author: `/root/new_unit_intake`. This is an analytic application of the old Gaussian/Hardy, MMS and positive four-defect contracts. Root selected the question and supplied no proof. The candidate-before-research source preparation is separately frozen and is not changed by this manuscript. A complete nonauthor review is required before adoption.

The useful increment is a cumulative comparison on every real scale for the actual covariance, followed by a positive interscale contact contribution to the actual fourth defect. The first comparison excludes integrable all-scale theta profiles without choosing a new SQ list. On a fixed H/SQ scale it also locates the past-scale part of the bubble budget. It does **not** exclude the still permitted inverse-logarithmic corridor, prove a lower bound for the accumulated full four-point radial drift, or transfer augmented/IIC collision to physical collision. The original problem remains OPEN.

## 1. Original objects and what is already paid

Use the prescribed infinite-volume free critical zero-field nearest-neighbor Ising state on Z³. All radii below observe this same state. For real R≥1 retain

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=\sum_xw_R(x)G(x),\quad
b_R=\sum_xw_R(x)G(x)^2,\quad
V_R=\sum_{a,b}w_R(a)w_R(b)G(a-b),
\qquad \theta_R=\frac{\lambda_R^2}{R^3b_R}.
\tag{TDI1}
\]

Here b is the bubble, not source variance. The complete source includes every repeated physical mark. Write W=−U₄≥0, K_R=−κ₄(X_R), and δ_R=K_R/(2V_R²). The old GW source comparisons give λ_{uR}≤u³λ_R, V_R≈R³λ_R, and the same dilation comparison for b because G² is positive definite. H2 gives b_R≥c log(2+R). MMS, in the exact H2/SB convention, gives G(y)≥G(x) whenever 3|y|∞≤|x|∞. All these are actual-state inputs, not hypotheses about an abstract covariance substituted for Ising.

For clarity, GHSC's normalized heat response vartheta_R(t), the NS finite changed-mark measure Gamma, and MI's scalar augmented collision subtraction are not θ. None enters the proofs below. SCC/LM supply the interpretation of θ as an existing reference-law certificate, not a physical-defect lower bound.

Define one auxiliary deterministic cumulative quantity, without changing any source law,

\[
f_R=\lambda_R^2/R^3,\qquad
S_R=1+\int_1^R f_s\,\frac{ds}{s}.
\tag{TDI2}
\]

## 2. The actual bubble is comparable to the cumulative Gaussian response

There are fixed positive constants c,C such that, for all real R≥1,

\[
\boxed{cS_R\le b_R\le CS_R.}
\tag{TDI3}
\]

This is a Gaussian version of a radial Hardy estimate. Its mechanism belongs to the old Hardy/MMS inputs; the following proof supplies the precise full-source and all-real comparison required here. It does not assert a pointwise asymptotic or differentiable power law for G.

First establish a deterministic bound for any nonnegative square-summable h on Z³:

\[
\int_1^\infty s^{-3}
 \left(\sum_xe^{-|x|^2/(4s^2)}h_x\right)^2\frac{ds}{s}
 \le C\sum_xh_x^2.
\tag{TDI4}
\]

Partition lattice points into A₀={|x|∞≤1} and A_j={2^{j−1}<|x|∞≤2^j}, j≥1; put u_j=(Σ_{A_j}h_x²)^{1/2}. For s∈[2^k,2^{k+1}], k≥0, Cauchy–Schwarz in each shell bounds the square root of the integrand without ds/s by

\[
s^{-3/2}\sum_x e^{-|x|^2/(4s^2)}h_x
 \le C\sum_{j\ge0} k_{j-k}u_j,\qquad
k_n=2^{3n/2}e^{-2^{2n-6}}.
\tag{TDI5}
\]

For j≥1 use |x|²≥2^{2j−2}, s²≤2^{2k+2} and |A_j|≤C2^{3j}. For j=0 the Gaussian may be discarded; k_{−k}≥e^{−1/64}2^{−3k/2} absorbs this finite shell. The sequence k belongs to ℓ¹(Z). Extending u by zero for negative indices, the elementary convolution bound ||k*u||₂≤||k||₁||u||₂ follows by Minkowski and translation invariance of ℓ². Summing over k, with interval length log2, proves TDI4. Finite h first and monotone convergence remove support restrictions.

Now fix R and set h_x=G(x)e^{−|x|²/(4R²)}. Its squared norm is exactly b_R. For 1≤s≤R,

\[
e^{-|x|^2/(2s^2)}
\le e^{-|x|^2/(4R^2)}e^{-|x|^2/(4s^2)}.
\tag{TDI6}
\]

TDI4 therefore bounds S_R−1 by Cb_R. Since b_R≥G(0)²=1, this proves S_R≤Cb_R. The full Gaussian tails of λ_s have been included, not replaced by a hard source cutoff.

For the reverse comparison, first compare b_R with the cube bubble B_R=Σ_{|x|∞≤R}G(x)². Choose one numerical K large enough that 2^{3/2}e^{−K²/4}≤1/2. The outside part of b_{R/K} is at most e^{−K²/4}b_{√2R/K}≤b_{R/K}/2. The old positive-definite Gaussian dilation bound gives b_{R/K}≥K^{−3}b_R. Thus B_R≥b_R/(2K³), and B_R≤e^{3/2}b_R. These bounds hold also when R/K<1 because the Gaussian spectral dilation formula holds at every positive width.

If |x|∞ lies in a dyadic shell of size r≥2, MMS on |y|∞≤|x|∞/3 and the lower Gaussian weight there imply

\[
G(x)\le C\lambda_r/r^3.
\tag{TDI7}
\]

Consequently that shell contributes at most Cf_r to B_R. The bounded inner cube contributes a constant. Each dyadic shell with outer radius r≤R/2 can be charged to [r,2r]: monotonicity of λ gives f_s≥f_r/8 there. The possible final partial shell and its immediate predecessor can instead be charged to [R/2,R]; the fixed-dilation bound λ_R≤8λ_{R/2} implies f_s≥f_R/64 on this interval, and their contributions are at most Cf_R. These intervals have uniformly bounded overlap, and bounded R is absorbed by the inner constant. Thus B_R≤CS_R, completing TDI3.

## 3. A cumulative theta constraint without a new scale selection

Since dS_R/dlogR=f_R, TDI3 gives

\[
c\log\frac{S_R}{S_r}
\le\int_r^R\theta_s\,\frac{ds}{s}
\le C\log\frac{S_R}{S_r},\qquad 1\le r\le R.
\tag{TDI8}
\]

In particular, after changing only constants,

\[
c\log\frac{b_R}{b_r}-C
\le\int_r^R\theta_s\,\frac{ds}{s}
\le C\log\frac{b_R}{b_r}+C.
\tag{TDI9}
\]

No derivative comparison db_R/dlogR≈f_R has been assumed. Such a pointwise comparison would require its own argument. TDI8 follows instead from the comparison of the full cumulative functions, so inner-scale history is retained.

Combining with the old H2 lower bound, at every real R≥1,

\[
\int_1^R\theta_s\,\frac{ds}{s}
\ge c\log\log(2+R)-C.
\tag{TDI10}
\]

The cumulative integral therefore diverges, also when evaluated at the members of any already fixed unbounded H/SQ or deficit-collapse family. This excludes an eventually integrable all-real theta envelope, for example C/(logR)^{1+ε} with fixed ε>0. It does not exclude such small values on a sparse set, prove a pointwise all-real inverse-logarithmic floor, or exclude θ of order 1/logR. No new SQ subsequence is chosen. The earlier theta preparation's all-scale strict-growth/selector consequence remains an old consequence; TDI10 does not reassign its authorship.

## 4. What part of the cumulative budget lies before a fixed H/SQ scale

At an unchanged H-regular endpoint R, use precisely NB12 and its fixed constants. For all 1≤s≤R, the inner bound and the outer constant bound, summed against the complete Gaussian w_s, give

\[
\lambda_s\le C\lambda_R(s/R)^{3/2},\qquad f_s\le Cf_R.
\tag{TDI11}
\]

Indeed Σ_x w_s(x)(1+|x|∞)^{−3/2}≤Cs^{3/2}, including the onsite term. The outer NB12 bound contributes at most Cλ_R(s/R)³, which is no larger than the displayed upper bound. The conversion χ_R≤Cλ_R uses the positive Gaussian on the original cube. All constants are the same fixed H-class constants; no intermediate s is asserted to belong to H.

Thus the normalized increment of the **deterministic scale budget** satisfies

\[
0\le\frac{S_R-S_r}{S_R}
\le C\theta_R\log(R/r),\qquad 1\le r\le R.
\tag{TDI12}
\]

For example, on a given collapse family with L_R=log(1/δ_R)→∞, suppose also θ_R L_R→0. For any 0<ω_R<L_R with ω_R→∞, take exactly the old GW lower window endpoint r_R=max{R₀,R exp[−(L_R−ω_R)/7]}. GW already proves small physical deficit on [r_R,R]. TDI12 says that this same interval carries o(1) of S_R. It does not say that it carries o(1) of a physical current's mass or that earlier scales have positive deficit. This is a precise remaining-history diagnosis: accumulated bubble growth cannot be assigned to that certified collapse window without an additional estimate. No incompatibility of the two premises is claimed.

## 5. A positive increment in the actual four-defect, and its scale loss

Use the exact old GW centering. With y₁=0, put

\[
Q(y)=\sum_{j=2}^4|y_j|^2-\frac14\left|\sum_{j=2}^4 y_j\right|^2,
\qquad
C_R=\sum_{y_2,y_3,y_4}W(0,y_2,y_3,y_4)e^{-Q(y)/(2R^2)}.
\tag{TDI13}
\]

This C is a centered four-defect sum, not a capacity or NS compensator. It is finite: Q≥(Σ_{j=2}^4|y_j|²)/4, W is bounded, and R is fixed. The subfamily (y₂,y₃,y₄)=(z,0,z), z∈Z³, has Q=|z|² and W(0,z,0,z)=2G(z)². Hence

\[
C_R=2b_R+D_R,\qquad
D_R=\sum_{(y_2,y_3,y_4)\notin\{(z,0,z):z\in\mathbb Z^3\}}
 W(0,y_2,y_3,y_4)e^{-Q(y)/(2R^2)}.
\tag{TDI14}
\]

D_R is a fixed nonnegative sum and is nondecreasing in R. In particular

\[
\boxed{C_R\ge C_r+2(b_R-b_r),\qquad R\ge r\ge1.}
\tag{TDI15}
\]

This is an interscale contact increment, not a replacement of the whole defect by its repeated sector. The exact repeated-label identity and its static full-Gaussian floor are already in NA13–15; GW owns the centering. TDI15 is their direct positive-measure increment application.

Define the actual scalar a_R=K_R/(R³C_R). The old shifted-Gaussian center sum bounds give fixed 0<c≤a_R≤C for R≥1. This definition retains the exact lattice shifts rather than treating their sums as a continuum integral. Since δ_R=a_RR³C_R/(2V_R²), TDI15 gives the original-source inequality

\[
\boxed{
\delta_R\ge
\frac{a_R}{a_r}\left(\frac Rr\right)^3
 \left(\frac{V_r}{V_R}\right)^2\delta_r
+\frac{a_RR^3}{V_R^2}(b_R-b_r).
}
\tag{TDI16}
\]

The second term is genuinely positive when b grows. Its normalization is essential. Uniform Gaussian comparisons make its scale at most a fixed multiple of b_R/(R³λ_R²)=1/(R⁶θ_R); this is a description of this term's upper scale, not an upper bound on δ. TDI9 may express b_R/b_r through cumulative theta, but does not remove the R³/V_R² factor.

For a local version, differentiation at fixed R is permitted by Gaussian domination. TDI14 gives dC_R/dlogR≥2 db_R/dlogR. Thus

\[
\frac{d\log\delta_R}{d\log R}
\ge 3-2\frac{d\log V_R}{d\log R}
 +\frac{d\log a_R}{d\log R}
 +\frac{2b_R}{C_R}\frac{d\log b_R}{d\log R}.
\tag{TDI17}
\]

The multiplier 2b_R/C_R≤1 is retained. It is comparable to NA's repeated-sector mass divided by the full δ, not identically one and not the original unconditioned four-mark prior. Dropping it would turn a contact contribution into an unjustified full four-point drift bound. Bounded a_R pays only its endpoint logarithm in an integral; it is not a new derivative sign.

## 6. Strongest paid conclusion and remaining actual input

TDI3–10 give an all-real cumulative restriction on the actual theta profile; TDI12 locates its inherited scale budget on the unchanged H/SQ family; TDI15–17 give a positive contact increment of the actual defect. The methods are explicit applications of old radial Hardy/Gaussian positivity and exact repeated-label identities. They are not new current switching, new collision inequalities or a literature-wide novelty claim.

The direct original-law floor δ_R≥cλ_R/R³ is already TH11, stronger than the repeated-pair floor in many regimes, and must not be claimed here as new. TH's complete main and review were read after the initial source-preparation freeze and are recorded in the additive source ledger. No use is made of a new GHS/pinning lower bound. An exploratory thought about such a bound was set aside upon locating TH11, rather than turned into a second claim of the same consequence.

The unresolved estimate is control of the accumulated **whole** normalized four-point drift beyond these vanishing contact or marked-root budgets. GHSC's exact signed primitive still needs a lower bound; SCC/LM's reference overlap still needs its actual physical transfer/subtraction payment. A lower bound for the integral of theta does not provide either. The permitted inverse-logarithmic H/SQ corridor and a slowly vanishing physical deficit remain compatible with all conclusions proved here. No actual Ising counterexample, improved macroscopic non-Gaussian amplitude, uniqueness or conformal covariance is asserted.

At each fixed real R, spin moments are first defined by fixed finite marks/free outer exhaustion and complete summable source restoration. All sums and source derivatives in this note are then deterministic absolutely convergent expressions in the same infinite state. Finite-support approximations justify the auxiliary ℓ² Hardy bound. No critical pressure is differentiated, no conditional-current spin law is used, and no scale family is changed in a limit.

Execution: analytic proof only, zero mathematical programs and zero received helpers. Metadata and source-navigation operations are separately recorded. The author holds old theta-preparation, NA/FKM-review and other historical roles as disclosed in the frozen preparation; no ancestor gets a new vote. The present manuscript remains an unreviewed author candidate until a separate complete nonauthor review is frozen.
