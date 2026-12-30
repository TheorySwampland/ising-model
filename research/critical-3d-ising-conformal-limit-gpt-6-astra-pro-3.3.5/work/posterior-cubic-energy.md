# Complete Gaussian prediction: the actual cubic energy and an explicit posterior approximation

2026-10-08 UTC. Ising 3.3.5, batch 16. Author: root. The nonauthor audit and its verdict are recorded separately in [the review](posterior-cubic-energy-review.md). The original fixed-power, full-mesh, non-Gaussian conformal-limit problem remains open.

This note turns the retained three-pin square energy into the asymptotic value of the **complete** original Gaussian nonlinear prediction advantage. It also approximates the actual posterior residual in its own output-law L² norm by an explicit cubic polynomial. No spin Gaussianity, positive Binder amplitude, or limiting point kernels are assumed.

The proof reuses unit 3.3.3's [GLM likelihood estimates](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-likelihood-moment-budget.md) and unit 3.3.4's [PC exact linear subtraction](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/full-posterior-cubic-reduction.md), [PT amplified Hermite tail](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-complete-posterior-tail.md), and [SW logarithmic window](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/posterior-strength-window.md). Those mechanisms and the window are their results. The new steps are a quantitative removal of the likelihood weight at the cubic normalization, retention of the unweighted Hermite orthogonality, replacement of the regression-residual source by the original source with a relative error, and the actual-output posterior approximation. All sources are pinned to the same starting ref in [the source record](../input/posterior-cubic-energy-source.json).

## 1. Original model, complete experiment, and conclusions

Use the prescribed critical free zero-field nearest-neighbor Ising state on Z³. Retain the same SQ radii and Gaussian source as [TE](three-pin-response.md):
\[
w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
X=\sum_xw_x\sigma_x,\quad F_i=E[X\sigma_i],\quad
\lambda=F_0,\quad V=EX^2,\quad q_i=w_i/\lambda,
\quad L=1+\log R.
\tag{PE1}
\]
At each fixed R the entire source is summable and bounded. Put
\[
U_X(i,j,k)=-\kappa_4(X,\sigma_i,\sigma_j,\sigma_k),\qquad
J_3(R)=\frac1{6V}\sum_{i,j,k}q_iq_jq_kU_X(i,j,k)^2.
\tag{PE2}
\]
The ordered sum includes all repeated labels. The retained finite fourth inequality gives U_X≥0, and TE proves, on this same SQ list,
\[
\frac23 r_R^3\delta_R^2\le J_3(R)\le C\delta_R^{2/3},\qquad
r_R=V/(W\lambda)\in[c,1],\quad
\delta_R=-\kappa_4(X)/(2V^2)\in[0,1].
\tag{PE3}
\]

Independently of the whole spin sample, take independent standard Gaussian variables Z_i and observe every coordinate
\[
Y_i=\sqrt{\alpha q_i}\sigma_i+Z_i.
\tag{PE4}
\]
Let m=E[X|Y] be the complete posterior, and let ℓ_lin be its orthogonal projection onto the closed linear span of all the Y_i. Define
\[
\mathcal A_G(R,\alpha)=E|m-\ell_{\rm lin}|^2
=E m^2-E\ell_{\rm lin}^2.
\tag{PE5}
\]
The expectation here and in all posterior approximation statements is under the actual Ising-plus-noise experiment.

For standard noise coordinates define the ordered Wick tensor
\[
H_{ijk}(y)=y_iy_jy_k-y_i\mathbf1_{j=k}
-y_j\mathbf1_{i=k}-y_k\mathbf1_{i=j}.
\]
The following cubic uses the original source, not a data-dependent or covariance-adjusted target:
\[
\mathcal C_{R,\alpha}(Y)=
-\frac{\alpha^{3/2}}6\sum_{i,j,k}
\sqrt{q_iq_jq_k}\,U_X(i,j,k)H_{ijk}(Y).
\tag{PE6}
\]
The sum means the L² limit of finite observation restrictions in the actual output law. Its existence is proved in §6. It is a cubic in microscopic coordinates; it is not asserted to be a polynomial of finitely many fixed smooth continuum tests.

**Theorem.** There are a,C,R₀>0, depending only on the fixed model and the retained SQ constant, such that for every retained R≥R₀ and every
\[
0<\alpha\le a/(3\sqrt L),
\tag{PE7}
\]
one has
\[
\boxed{\quad
\left|\frac{\mathcal A_G(R,\alpha)}{\alpha^3V}-J_3(R)\right|
\le C\{\alpha\sqrt L\,J_3(R)+\alpha^2L^2\}.
\quad}
\tag{PE8}
\]
Moreover the complete posterior residual is approximated in the same original experiment:
\[
\boxed{\quad
\frac{E|m-\ell_{\rm lin}-\mathcal C_{R,\alpha}(Y)|^2}{\alpha^3V}
\le C\{\alpha\sqrt L\,J_3(R)+\alpha^2L^2\}.
\quad}
\tag{PE9}
\]
Constants are uniform in both the observation restriction and the free outer box during the proof. The bound can be large near the upper edge of PE7; validity there does not imply convergence.

Consequently, for **any prescribed** positive schedule on the same SQ radii with
\[
\alpha_R(1+\log R)\longrightarrow0,
\tag{PE10}
\]
the normalized complete advantage equals J_3(R)+o(1), and the normalized L² error in PE9 tends to zero. This includes every polynomial schedule R^{-ε}, ε>0, and every logarithmic schedule (1+log R)^{-1-θ}, θ>0. The latter admissible window already occurs in peer SW; the equality and posterior approximation above are the additional conclusions here.

TE's independently reviewed estimate also gives
\[
\left|\frac{\mathcal A_G(R,\alpha_R)}{\alpha_R^3V}-K_3(R)\right|
\le C\{\alpha_R\sqrt L\,J_3(R)+\alpha_R^2L^2
+\delta_R^{1/3}R^{-1/2}+R^{-1}\}\longrightarrow0.
\tag{PE11}
\]
K_3 is the original infinitesimal three-pin erasure energy, with TE's stated normalization. PE11 does not identify the complete finite-dose mask-adaptive erasure posterior with the Gaussian posterior.

## 2. Finite exact algebra and the original-source replacement

Fix R,α and a finite observed set I. Initially work in a finite free box H⊃I with target X_H=Σ_{x∈H}w_xσ_x. Keep the infinite-state λ and q in the precision. Suppress H in the algebra. Write S=diag(αq_i), u=√S σ_I, A=E uuᵀ, v=E Xu and b=(I+A)^{-1}v. All matrices are those of the original marginal in H, not a newly imposed free law on I. The exact densities relative to standard product Gaussian noise γ_I are
\[
\ell(y)=E e^{u\cdot y-|u|^2/2},\qquad
n(y)=E[Xe^{u\cdot y-|u|^2/2}],\qquad
h=n-\ell\,b\cdot y.
\tag{PE12}
\]
Here |u|²=Tr S is deterministic. The actual output density is ℓ and
\[
\mathcal A_{G,H,I}=\int h^2/\ell\,d\gamma_I.
\tag{PE13}
\]
This is the exact PC14–PC15 identity. In particular h itself is a numerator; it is not the posterior residual.

Put d=√S b and X°=X−Σ_{i∈I}d_iσ_i. Gaussian integration, including the multiplication by b·y, gives the generating identity
\[
\int h(y)e^{z\cdot y-|z|^2/2}\,d\gamma_I
=E[X^\circ e^{z\cdot u}]-(b\cdot z)Ee^{z\cdot u}.
\tag{PE14}
\]
Indeed the subtracted Gaussian integral is b·(u+z)e^{z·u}. Since E X°u=v−Ab=b, the first Hermite layer vanishes. Spin flip makes h odd. Thus, with h₃=ℋ₃h and e=h−h₃,
\[
h_3=\frac16\sum_{i,j,k\in I}
\kappa_4(X^\circ,u_i,u_j,u_k)H_{ijk},\qquad
\|h_3\|_2^2=\frac16\sum_{i,j,k\in I}
|\kappa_4(X^\circ,u_i,u_j,u_k)|^2,
\quad \langle h_3,e\rangle_\gamma=0.
\tag{PE15}
\]
The factor six is the ordinary ordered symmetric-tensor convention. It applies unchanged to double and triple repeated coordinates.

The equation for the deterministic regression coefficients is
\[
(I+SG_I)d=SF_I.
\]
On the weighted supremum norm max_i|z_i|/w_i, the norm of SG_I is at most α, since F_i≤λ. Also ||SF_I||_{w,∞}≤α. The Neumann series therefore yields the inherited PC18 bound
\[
|d_i|\le r_\alpha w_i,\qquad r_\alpha=\alpha/(1-\alpha).
\tag{PE16}
\]
At finite H, F_i≤λ follows from finite-free domination and the original Gaussian convolution maximum. The same original normalization is used throughout.

Let U°=−κ₄(X°,σ_i,σ_j,σ_k) and U=−κ₄(X,σ_i,σ_j,σ_k). By linearity, the nonnegative all-label fourth kernel and PE16 give the **pointwise relative** bound
\[
|U^\circ(i,j,k)-U(i,j,k)|\le r_\alpha U(i,j,k).
\tag{PE17}
\]
Set A₀=||C_{H,I}||²_{L²(γ)}, where C_{H,I} is PE6 using X_H and indices in I. Then
\[
A_0=\alpha^3V_H J_{H,I},\qquad
\big|\|h_3\|_2^2-A_0\big|\le(2r_\alpha+r_\alpha^2)A_0,
\qquad
\|h_3-C_{H,I}\|_2^2\le r_\alpha^2 A_0.
\tag{PE18}
\]
Here J_{H,I} is defined by its displayed square sum; no monotonicity of fourth cumulants in H is assumed. PE17–PE18 are the source replacement needed to recover the original J₃, rather than only a constant multiple of a Binder upper bound.

## 3. Quantitative removal of the actual likelihood weight

Let κ=||A|| and T=||A||²_HS. The retained original-SQ bound GLM9–10 gives, uniformly in H,I,
\[
\kappa\le\alpha,\qquad T\le C_0\alpha^2L.
\tag{PE19}
\]
For clarity the finite likelihood input GLM5–6 is
\[
E_\gamma\ell^{-r}\le e^{T[rj(\kappa)+r^2/2]},\qquad
E_\gamma\ell^p\le e^{Tp(p-1)/(2(1-p\kappa)^2)},
\tag{PE20}
\]
for r≥0 and p≥1, pκ<1, where j(κ)=[−log(1−κ)−κ]/κ² and j(0)=1/2. These are likelihood moments of the original output. Their finite proof uses DSS arbitrary-field covariance comparison, FKG, evenness of log ℓ, and two successive Poincaré inequalities under its actual exponential tilts. No Loewner comparison Cov_h≤G is required: entrywise domination followed by absolute vectors gives the needed scalar operator bound.

Take a<1/8 in PE7, decreased once if necessary. The positive and inverse second moments in PE20, and Eγℓ=1, imply
\[
\|\ell-1\|_2+\|\ell^{-1}-1\|_2\le C\alpha\sqrt L,
\quad \|\ell\|_2+\|\ell^{-1}\|_2\le C.
\tag{PE21}
\]
In detail, ||ℓ−1||²₂=Eℓ²−1≤e^{CT}−1. Jensen gives Eℓ^{-1}≥1, so
\[
\|\ell^{-1}-1\|_2^2
=E\ell^{-2}-2E\ell^{-1}+1
\le E\ell^{-2}-1\le e^{CT}-1.
\]
Since α²L is uniformly bounded in PE7, e^{CT}−1≤C T. The constants have no trace or observation-dimension factor. This quantitative estimate is needed because mere convergence of the output marginal to noise would not, by itself, control a posterior divided by α³V.

## 4. Entire tail, retained orthogonality, and energy equality

The amplified-experiment construction PT16–PT19 supplies an exact finite OU preimage h=P_{c^{-1/2}}g with c=η/α≥3, and
\[
\|g\|_2^2\le
\frac{3\eta(2+\eta^2)}{1-2\eta}\,V_H
\exp\{\eta^2C_0L/(1-2\eta)^2\},
\]
\[
\|e\|_4^2\le (3\alpha/\eta)^5\|g\|_2^2.
\tag{PE22}
\]
The preimage retains the gradient correction in PT16 and the original weak experiment's optimizer b. Its source estimate uses the original positive X_H under the stronger likelihood tilt. These details are substantive; OU contraction of n alone would not control h.

Use the already established SW choice η=a/√L. The exponent in PE22 is bounded, and the remaining factor is O(η^{-4}). Thus
\[
B:=\|e\|_4^2\le C\alpha^5V_HL^2.
\tag{PE23}
\]
At α=η/3 the second OU factor is the identity and the same contraction holds. This proves PE23 on the closed upper edge of PE7 without a continuity argument. The bound concerns the entire tail of degrees at least five, not a finite-degree truncation followed by an unjustified infinite sum.

Let A₃=||h₃||²₂ and D=||ℓ^{-1}−1||₂. Gaussian hypercontractivity gives ||h₃||²₄≤27A₃. Since ⟨h₃,e⟩γ=0, the **only** cross term after expanding PE13 is weighted by ℓ^{-1}−1. Hölder therefore gives
\[
\left|\mathcal A_{G,H,I}-A_3\right|
\le B+D\{27A_3+2\sqrt{27A_3B}+B\}.
\tag{PE24}
\]
We used ||e||²₂≤B for the unweighted tail. The estimate keeps this orthogonality before inserting the weight; replacing the square by a two-term inequality would lose the coefficient one of the leading energy.

For bounded D, 2√(27A₃B)≤27A₃+B. Combining PE18, PE21, PE23 and α≤α√L yields
\[
\left|\mathcal A_{G,H,I}-A_0\right|
\le C\{\alpha\sqrt L\,A_0+\alpha^5V_HL^2\}.
\tag{PE25}
\]
After the limit passage in §6 and division by α³V, this is PE8. Notice that the energy error retains J₃ in its first term; its proof does not replace J₃ by an assumed positive or limiting amplitude.

## 5. A cubic approximation in the actual output law

The actual residual is h/ℓ. First compare it with h₃ as a polynomial evaluated on the same observed Y. Pointwise algebra and a two-term square inequality give
\[
E_p|h/\ell-h_3|^2
\le2\int e^2/\ell\,d\gamma
+2\int h_3^2(\ell+\ell^{-1}-2)\,d\gamma.
\tag{PE26}
\]
The second factor ℓ+ℓ^{-1}−2=(ℓ−1)²/ℓ is nonnegative. By PE21 its L²(γ) norm is at most Cα√L. Hence
\[
E_p|h/\ell-h_3|^2
\le C\{B+\alpha\sqrt L\,A_3\}.
\tag{PE27}
\]
This pays the discrepancy between a density numerator and an actual polynomial estimator explicitly.

For the source replacement, PE18 and third-chaos hypercontractivity imply
\[
E_p|h_3-C_{H,I}|^2
\le\|\ell\|_2\|h_3-C_{H,I}\|_4^2
\le C\alpha^2 A_0.
\tag{PE28}
\]
Combine PE27–PE28 and take §6 limits to prove PE9. No new posterior random variable or comparison experiment is introduced; both m−ℓ_lin and the explicit cubic are functions of the identical full Gaussian record.

## 6. Outer volume, full source, and countably many observations

All preceding calculations start with fixed R,α,η and finite I⊂H. The parameter λ is always the original infinite-state value. First exhaust H with the full positive source on H. A deterministic ℓ¹ source cutoff reduces convergence of each fixed mixed moment to the finite-marginal free-volume convergence. Consequently V_H→V and every fixed-index U_{X_H}→U_X. Fourth cumulants were never ordered in the couplings. For fixed I, densities and their first-moment numerators are finite Gaussian mixtures with the same integrable exponential-linear envelope; the bounded full source supplies the needed domination. The finite regression coefficients and polynomial tensors converge as well. This passes PE25 and PE26–PE28 to the prescribed infinite spin state at fixed I.

Now increase I to all sites at fixed R,α. The complete posterior and complete linear predictors converge in L²(p) by increasing closed subspaces. Equivalently, GLM constructs the mean-one full likelihood martingale; its positive and inverse moments and mutual absolute continuity hold at this fixed summable precision. No Gaussian noise realization is required to lie in ℓ².

The original-source cubic coefficients are square summable by PE2–PE3. Finite cubic restrictions are Cauchy in L²(γ), and third-chaos hypercontractivity makes them Cauchy in L⁴(γ). Uniform positive second likelihood moments give
\[
E_p|C_I-C_J|^2
\le C\|C_I-C_J\|_4^2
\le C\|C_I-C_J\|_2^2\longrightarrow0.
\tag{PE29}
\]
For any pair of finite restrictions the expectation can first be evaluated in their union window; its likelihood moment has the same uniform bound. This constructs PE6 on the actual complete experiment and proves convergence there, rather than only in the reference measure.

The positive finite tensor sums J_I increase to J₃. Taking the L² limits of the two predictors and of C_I in the already uniform inequalities gives PE8–PE9. The finite g and its derivatives need not be constructed on the countable observation space. Finally R varies only on the retained SQ list and α may follow PE10. Neither a new field-law subsequence nor a new normalization is selected.

## 7. Consequences, source roles, and remaining obstruction

The inequalities PE3 and PE8 show that on any schedule PE10 a positive limsup, or a uniform positive lower bound, for the normalized complete Gaussian advantage is equivalent to the respective statement for J₃ and for the Binder defect on the same radii. This is a relation between the remaining positive-amplitude questions. It supplies none of their positive premises.

TE and [NL](three-pin-native-link.md) identify J₃ as a weighted square of means of original fixed-endpoint sourced-plus-vacuum deletion responses. PE8 therefore connects that original deletion quantity to a complete actual Gaussian prediction experiment. It does not replace the average before squaring by a second moment of random deletion geometry. It also does not identify this complete Gaussian advantage with the original single-current marked-odd native gain studied in [the parallel batch-16 branch](native-gain-response.md).

The logarithmic window and entire high Hermite tail were already established by 3.3.4 PC/PT/SW; 3.3.3 GLM already notes that T→0 gives likelihood moment convergence. The additional quantitative uses here are PE17–PE18, PE21 at the cubic normalization, PE24–PE25 with retained orthogonality, and PE26–PE29 for an actual cubic estimator. No priority over every low-SNR expansion in the literature is claimed.

The preliminary route through fixed-R Taylor coefficients alone could identify a cubic coefficient, but it could not exchange the noise-strength and scale limits. The above uniform tail is essential. A second preliminary route using only Cauchy–Schwarz on the weighted h₃/e cross term gives a weaker square-root tail error; retaining the exact unweighted orthogonality yields PE8. These failed shortcuts remain distinct from the proved argument.

The missing positive amplitude, all-real-scale transfer of SQ estimates, the original full strong-S′ field law and fixed exponent, and the complete Möbius covariance including special conformal transformations remain open. No finite-strength posterior approximation, fixed finite smooth-record sufficiency, or full erasure/Gaussian posterior-law equivalence is claimed.

## 8. Actual finite calibration

The author wrote and ran [batch16_posterior_cubic_check.py](../check/batch16_posterior_cubic_check.py) once; its [saved output](../check/batch16_posterior_cubic_check.json) passed. Eight original finite zero-field ferromagnetic graphs, with 342 spin configurations altogether, use exact rational high-temperature weights. A direct expansion of the finite output density and its reciprocal through degree six in √α checks 24 posterior series coefficients. Independently formed ordered cubic tensors check 171 repeated-inclusive entries, and 513 fixed-strength relative source comparisons check PE17–PE18. Hidden spins remain in their original marginal law. The normalization Λ=64 in these fixtures is explicitly a finite calibration, not the critical λ_R.

For three finite models and four strengths each, Gaussian quadrature at orders 28 and 40 evaluates the actual residual square and its error against PE6 directly in the original output law. The maximum difference between the two quadrature orders is 6.884683795282953×10⁻¹⁸ in the displayed normalized quantities. These floating checks are not interval-certified integrals, a critical simulation, or a substitute for the uniform SQ estimates and countable-record proof. No claim of an independent nonauthor execution is made here.
