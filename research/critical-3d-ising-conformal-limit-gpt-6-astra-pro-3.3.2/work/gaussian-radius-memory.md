# Gaussian radius memory and recurrent variance growth

Date: 2026-10-06. Research batch 12. Model throughout: the prescribed infinite-volume free-box, zero-field, unit-coupling nearest-neighbor Ising state on Z³ at its critical inverse temperature. Every observation width is real. Other research units are read-only sources.

This note proves an unconditional recurrence theorem for the actual Gaussian variance. For every fixed 0 < ρ < 1/4, there is a constant aρ > 0 such that the widths with V_N ≥ aρ N^(9/2) have lower logarithmic density at least ρ. It also transfers the known critical exponent restriction to Gaussian variance regular variation without assuming an axial power law or a covariance scaling limit. The regular-variation endpoint requires a slowly varying factor bounded away from zero, but its convergence is not proved.

The mechanism is a positive inverse-radius moment. A critical correlation inequality forces that moment to compensate whenever the Gaussian susceptibility is unusually small. Its exact Laplace representation is a memory of smaller observation widths. A one-dimensional differential inequality for that memory yields the recurrence theorem.

## 1. Native notation and result

Write

\[
G(x)=\mathbb E\sigma_0\sigma_x,\qquad
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=\mathbb E\left(\sum_xw_N(x)\sigma_x\right)^2,
\qquad k_N=\frac12\partial_{\log N}\log V_N.
\tag{GM1}
\]

The positive Gaussian susceptibility, its displacement law, and its inverse-radius moment are

\[
\mathcal H_N=\sum_xG(x)e^{-|x|^2/(4N^2)},\qquad
\pi_N(x)=\frac{G(x)e^{-|x|^2/(4N^2)}}{\mathcal H_N},
\qquad
\mathcal I_N=\mathbb E_{\pi_N}\frac{N}{\sqrt{1+|x|^2}}.
\tag{GM2}
\]

Here |x| is the Euclidean norm. This π_N is a displacement law; it is distinct from the one-endpoint law f_N(x)(Gf_N)_x used in the fourth-defect flow. Section 2 gives its exact connection with the Gaussian pair law.

For a set E of widths, define

\[
\underline d_{\log}(E)
=\liminf_{T\to\infty}\frac1T\int_1^{e^T}\mathbf1_E(N)\frac{dN}{N}.
\tag{GM3}
\]

**Unconditional recurrence.** For every 0 < ρ < 1/4 there is a fixed aρ > 0 such that

\[
\boxed{\underline d_{\log}\{N:V_N\ge a_\rho N^{9/2}\}\ge\rho.}
\tag{GM4}
\]

In particular, limsup V_N/N^(9/2) is bounded below by a positive model-dependent constant. The theorem makes no assertion that the displayed lower bound holds at every sufficiently large width.

**Concentration and drift.** There is c > 0 such that, for all sufficiently large N,

\[
\boxed{\mathcal H_N^2(1+\mathcal I_N)\ge cN^3.}
\tag{GM5}
\]

If \(\mathcal H_{N_j}/N_j^{3/2}\to0\), then \(\mathcal I_{N_j}\to\infty\). Under the inverse-radius weighted probability measure

\[
\vartheta_N(x)=\frac{\pi_N(x)N}{\mathcal I_N\sqrt{1+|x|^2}},
\tag{GM6}
\]

the displacement divided by N then converges to zero in probability. The same assumption forces liminf k_N ≤ 2. A finite-width version, retaining the earlier-width supremum, is proved in Section 6.

**Gaussian regular variation.** Suppose, only for this conclusion, that for some α > 1,

\[
\frac{V_{\lambda N}}{V_N}\longrightarrow\lambda^{3+\alpha}
\qquad\text{for every fixed }\lambda>0.
\tag{GM7}
\]

Then

\[
\boxed{\alpha\ge\frac32,\qquad
\liminf_{N\to\infty}\frac{V_N}{N^{9/2}}>0,\qquad
\mathcal I_N\longrightarrow
\frac{\Gamma((\alpha-1)/2)}{2\Gamma(\alpha/2)}.}
\tag{GM8}
\]

The liminf in (GM8) is allowed to be infinity. For the normalization exponent κ = (3+α)/2 and scaling dimension Δ = 3−κ, this yields κ ≥ 9/4 and Δ ≤ 3/4. In the original requested range, any successful exponent must therefore lie in 1/2 < Δ ≤ 3/4. Duminil-Copin–Panis already prove the corresponding restriction η ≤ 1/2 when the axial critical exponent exists. The new conditional input here is Gaussian variance regular variation, and the unconditional addition is (GM4).

## 2. The precise pair law and a spectral derivative bound

Completing the square in the actual variance gives

\[
V_N=\sum_zG(z)e^{-|z|^2/(4N^2)}
\sum_xe^{-|x-z/2|^2/N^2}.
\tag{GM9}
\]

Poisson summation of the inner sum gives, uniformly in z,

\[
\sum_xe^{-|x-z/2|^2/N^2}
=\pi^{3/2}N^3[1+\delta_N(z)],\qquad
\sup_z|\delta_N(z)|\le Ce^{-cN^2}\quad(N\ge1).
\tag{GM10}
\]

In fact δ_N(z) is the sum over nonzero m ∈ Z³ of e^(−π²N²|m|²)(−1)^(m·z). Hence

\[
V_N=\pi^{3/2}N^3\mathcal H_N(1+e_N),\qquad
e_N=\mathbb E_{\pi_N}\delta_N,\qquad |e_N|\le Ce^{-cN^2}.
\tag{GM11}
\]

The actual probability of displacement z under the pair weight w_N(x)w_N(y)G(x−y)/V_N is π_N(z)[1+δ_N(z)]/(1+e_N). This is a uniform relative comparison for large N. Consequently (GM5), all fixed-radius probability conclusions, and the inverse-radius conclusions can also be expressed for the actual pair law, with an exponentially small change. The inverse-radius observable is bounded by N, so its absolute comparison error is at most CNe^(−cN²).

There is an exact derivative bound for H that does not discard any Poisson term. Let ρ_G be the positive spectral probability measure of the covariance G on [−π,π)³. With s = N²,

\[
\frac{\mathcal H_{\sqrt s}}{(4\pi)^{3/2}s^{3/2}}
=\int\sum_{m\in\mathbb Z^3}e^{-s|p+2\pi m|^2}\rho_G(dp).
\tag{GM12}
\]

The right side is the Laplace transform of a positive locally finite measure with finite transform at every s > 0. Differentiation is justified on compact positive s-intervals by using a smaller positive exponential parameter to dominate any fixed energy power. Its derivative is nonpositive. On the other hand, termwise differentiation of the positive real-space sum H_N is nonnegative. Thus, exactly for every N > 0,

\[
\boxed{0\le h_N:=\partial_{\log N}\log\mathcal H_N\le3.}
\tag{GM13}
\]

In particular,

\[
h_N=\mathbb E_{\pi_N}\frac{|x|^2}{2N^2}.
\tag{GM14}
\]

Equations (GM10) and (GM14) also justify differentiating the relative error in (GM11). The direct derivative of δ is bounded by CN²e^(−cN²), and the derivative of its expectation adds Cov_π(δ,|x|²/(2N²)), whose absolute value is at most 6 sup|δ|. After absorbing the polynomial factor,

\[
|\partial_{\log N}e_N|\le Ce^{-cN^2},\qquad
\boxed{h_N=2k_N-3+O(e^{-cN^2}).}
\tag{GM15}
\]

The covariance spectral representation and square completion used here are already retained in the own-unit Gaussian variance proof. Their use above is written out to expose the exact derivative bound needed by the recurrence argument.

## 3. The critical inequality forces an inverse-radius response

Put q(n) = G(ne₁), χ_R = Σ_{|x|∞≤R}G(x), and J_R = Σ_{0≤j≤⌊R⌋}(j+2)q(j). The primary input is

\[
1\le C q(n)[\chi_{4n}+nJ_{4n}]
\qquad(n\ge n_0).
\tag{GM16}
\]

This is Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3, equation (1.13), at βc. Their sharp length is infinite there. The state is the same free-volume state. The fixed βc and dimension-dependent constants are absorbed in C. The MMS comparisons used below are q decreasing and q(|x|₁) ≤ G(x) ≤ q(|x|∞).

Fix N sufficiently large and n = ⌊N⌋. For all sites in the cube of radius ⌊n/3⌋, MMS gives G(x) ≥ q(n). Their Gaussian weight in H_N is bounded below by a fixed positive number. Counting the cube proves

\[
q(n)\le C\frac{\mathcal H_N}{N^3}.
\tag{GM17}
\]

Similarly, the Gaussian factor is bounded below on the cube of radius 4n, so χ_(4n) ≤ C H_N.

Set

\[
\mathcal K_N=\sum_x\frac{G(x)e^{-|x|^2/(4N^2)}}{\sqrt{1+|x|^2}}
=\frac{\mathcal H_N\mathcal I_N}{N}.
\tag{GM18}
\]

There is a uniform bound J_(4n) ≤ C K_N. For a complete radial count, group j into blocks 3r,3r+1,3r+2. The contribution of one block to J is at most C(r+1)q(3r). The shell |x|∞ = r has 24r²+2 sites for r ≥ 1. Every such site satisfies G(x) ≥ q(3r) and √(1+|x|²) ≤ √3(r+1). When r ≤ 4n/3+1, its Gaussian weight is bounded below by a fixed positive constant. The shell's contribution to K_N therefore bounds the corresponding block from below, up to a fixed constant. The block r = 0 is bounded by 9 and is absorbed by the x = 0 term K_N ≥ 1. Truncating the final block only decreases J.

Inserting these three comparisons into (GM16) proves (GM5). No pointwise power law or ratio asymptotic has been used.

There is also a fixed positive lower bound on I_N for N ≥ 1. The map u ↦ (1+u)^(−1/2) is convex, so Jensen and (GM14) give

\[
\mathcal I_N
\ge\frac{N}{\sqrt{1+\mathbb E_{\pi_N}|x|^2}}
\ge\frac{N}{\sqrt{1+6N^2}}\ge\frac1{\sqrt7}.
\tag{GM19}
\]

Thus the factor 1+I_N in (GM5) can be replaced by I_N after changing the fixed constant. At the other end, I_N ≤ N. Equation (GM5) then implies the elementary lower bound H_N ≥ cN for N ≥ N₀. Stronger retained susceptibility bounds are available, but the following argument does not need them.

If y_N = H_N/N^(3/2) tends to zero along a sequence, (GM5) gives I_N ≥ c/y_N²−1 on that sequence. For any ε > 0, the probability (GM6) satisfies

\[
\vartheta_N\{|x|>\varepsilon N\}
\le\frac1{\varepsilon\mathcal I_N}.
\tag{GM20}
\]

This proves the stated concentration. It is a concentration of the inverse-radius weighted displacement law. It does not assert concentration of π_N itself, or of the full spin field.

## 4. Exact smaller-width memory

The elementary gamma integral and Tonelli's theorem give

\[
\mathcal K_N
=\frac1{\sqrt\pi}\int_0^\infty
s^{-1/2}e^{-s}\,
\mathcal H_{(N^{-2}+4s)^{-1/2}}\,ds.
\tag{GM21}
\]

Indeed, apply the identity (1+r²)^(−1/2) = π^(−1/2)∫₀∞s^(−1/2)e^(−s(1+r²))ds to each nonnegative summand of (GM18). With u = (1+4N²s)^(−1/2), this becomes

\[
\boxed{
\mathcal I_N=\frac1{\sqrt\pi}\int_0^1
\frac{\mathcal H_{uN}}{\mathcal H_N}
\frac{\exp[-(u^{-2}-1)/(4N^2)]}{u^2\sqrt{1-u^2}}\,du.}
\tag{GM22}
\]

This representation uses only actual smaller Gaussian observation widths in the same fixed state.

For the recurrence argument write N = e^t, t ≥ 0, and

\[
y(t)=e^{-3t/2}\mathcal H_{e^t}.
\tag{GM23}
\]

Equation (GM13) gives

\[
-\frac32\le\partial_t\log y(t)\le\frac32.
\tag{GM24}
\]

The part of K_N in (GM21) corresponding to widths R < 1 is uniformly bounded. In the R-variable its integrand is

\[
\frac1{\sqrt\pi}\,
\frac{\mathcal H_R\exp[-(R^{-2}-N^{-2})/4]}{R^2\sqrt{1-R^2/N^2}}\,dR.
\tag{GM25}
\]

For N ≥ 2 and R < 1, H_R ≤ H_1, the square-root denominator is bounded below, and e^(−1/(4R²)) makes the integral finite. After division by N^(1/2), this contributes at most Ce^(−t/2).

For 1 ≤ R ≤ N substitute R = e^(t−s). Omitting only the exponential factor, which is at most one, yields

\[
\frac{\mathcal K_{e^t}}{e^{t/2}}
\le Ce^{-t/2}+
\frac1{\sqrt\pi}\int_0^t
\frac{e^{-s/2}y(t-s)}{\sqrt{1-e^{-2s}}}\,ds.
\tag{GM26}
\]

When 0 ≤ s ≤ 1, the lower derivative bound in (GM24) gives y(t−s) ≤ e^(3s/2)y(t). The integral of e^s/√(1−e^(−2s)) over [0,1] is finite. When s ≥ 1, the denominator is bounded below. Consequently

\[
\frac{\mathcal K_{e^t}}{e^{t/2}}
\le C\left[y(t)+e^{-t/2}+
\int_0^t e^{-(t-r)/2}y(r)\,dr\right]
\qquad(t\ge\log2).
\tag{GM27}
\]

Choose one fixed z₀ ≥ 1 and define

\[
Z(t)=z_0e^{-t/2}+\int_0^t e^{-(t-r)/2}y(r)\,dr,
\qquad Z'(t)=y(t)-\frac12Z(t).
\tag{GM28}
\]

Increase z₀ if necessary so that z₀ ≥ y(0)/2. This is a fixed ultraviolet head, independent of t. Combining (GM5), (GM18), and (GM27), with fixed constants absorbed, proves that for some c₀ > 0 and every sufficiently large t,

\[
\boxed{y(t)[y(t)+Z(t)]\ge c_0.}
\tag{GM29}
\]

The inequality keeps the smaller-width memory. Dropping Z from it would be an invalid pointwise lower bound on y.

## 5. A differential inequality gives positive logarithmic density

Two elementary facts about the actual function Z suffice.

First, Z(t) ≥ y(t)/2 for every t ≥ 0. Set R(t) = 2Z(t)−y(t). Equations (GM24) and (GM28) imply

\[
R'(t)=2y(t)-Z(t)-y'(t)
\ge\frac12y(t)-Z(t)=-\frac12R(t).
\tag{GM30}
\]

The initial value is nonnegative by construction. Multiplication by e^(t/2) proves the claim. It follows that

\[
\partial_t\log Z(t)=\frac{y(t)}{Z(t)}-\frac12\le\frac32.
\tag{GM31}
\]

Second, Z has a positive eventual lower bound. Suppose (GM29) holds on [t₀,∞). Whenever Z ≤ √c₀/2 on this interval, (GM29) forces y ≥ √c₀/2: if both were smaller than √c₀/2 their product y(y+Z) would be at most c₀/2. Hence Z' ≥ √c₀/4 in that region. Starting from any positive Z(t₀), it reaches √c₀/2 in finite time if it is smaller initially, and the same strict derivative at the boundary prevents a downward crossing. Thus there is t₁ < ∞ such that

\[
Z(t)\ge\frac{\sqrt{c_0}}2\qquad(t\ge t_1).
\tag{GM32}
\]

Fix η > 0 with η² < c₀/3, and put

\[
b_\eta=\frac12-\frac{\eta^2}{c_0-\eta^2}>0,
\qquad E_\eta=\{t\ge t_1:y(t)\ge\eta\}.
\tag{GM33}
\]

On the complement of Eη, (GM29) gives Z ≥ (c₀−η²)/y, so

\[
\partial_t\log Z\le
\frac{\eta^2}{c_0-\eta^2}-\frac12=-b_\eta.
\tag{GM34}
\]

Use (GM31) on Eη and integrate. If mη(T) is the Lebesgue measure of Eη ∩ [t₁,T], then

\[
\log Z(T)-\log Z(t_1)
\le\left(\frac32+b_\eta\right)m_\eta(T)-b_\eta(T-t_1).
\tag{GM35}
\]

The lower barrier (GM32) controls the left-hand side from below by a constant independent of T. Dividing and taking the liminf proves

\[
\boxed{\liminf_{T\to\infty}\frac{m_\eta(T)}{T-t_1}
\ge\frac{b_\eta}{3/2+b_\eta}.}
\tag{GM36}
\]

The bound tends to 1/4 as η decreases to zero. For example η² = c₀/9 gives bη = 3/8 and density at least 1/5. Given any ρ < 1/4, choose a sufficiently small fixed η. Equation (GM11) then transfers H_N ≥ ηN^(3/2) to V_N ≥ aρN^(9/2) on the same tail of widths. This proves (GM4).

This argument does not use regular variation, a limiting value of k, or an estimate of the critical exponent. In particular, it still applies if the variance has recurrent changes of its effective power.

## 6. A low variance requires accumulated smaller-width growth failure

Fix δ > 0 and define the actual finite-width ratio

\[
D_\delta(N)=\sup_{1\le R\le N}
\frac{\mathcal H_R}{\mathcal H_N}\left(\frac NR\right)^{1+\delta}.
\tag{GM37}
\]

Dδ(N) ≥ 1. In (GM22), first restrict to uN ≥ 1 and bound the ratio by Dδ(N)u^(1+δ). The resulting integral is bounded by

\[
\frac{D_\delta(N)}{\sqrt\pi}\int_0^1
\frac{u^{\delta-1}}{\sqrt{1-u^2}}\,du
=C_\delta D_\delta(N)<\infty.
\tag{GM38}
\]

The remaining part is at most CN/H_N by the R < 1 estimate in Section 4. The already derived H_N ≥ cN and Dδ ≥ 1 absorb this part. Thus I_N ≤ CδDδ(N). Inserting this bound in (GM5) gives

\[
\boxed{D_\delta(N)\ge c_\delta\frac{N^3}{\mathcal H_N^2}.}
\tag{GM39}
\]

The constants do not depend on N or on the scale R attaining the supremum. Since H is smooth and positive, the logarithm of (GM37) is exactly

\[
\log D_\delta(N)=\sup_{1\le R\le N}
\int_{\log R}^{\log N}[1+\delta-h_{e^u}]\,du.
\tag{GM40}
\]

Combining (GM15), (GM39), and the integrability of the Gaussian error proves

\[
\boxed{
\sup_{1\le R\le N}\int_{\log R}^{\log N}
\left[2+\frac\delta2-k_{e^u}\right]du
\ge\log\frac{N^{3/2}}{\mathcal H_N}-C_\delta.}
\tag{GM41}
\]

The bound is useful precisely on low-variance widths. If H_N/N^(3/2) tends to zero along a sequence, the right side diverges. The earlier-width comparison Dδ then diverges as well, and any widths approaching its maximum must satisfy R/N → 0, since H_R/H_N ≤ 1 and the expression in (GM37) is bounded on every fixed ratio interval R/N ≥ ε.

To obtain the liminf assertion about k, suppose instead that liminf k_N > 2. Equation (GM15) then gives h_N ≥ 1+δ for a fixed δ > 0 on a tail N ≥ R₀. Integration yields H_R/H_N ≤ (R/N)^(1+δ) for R₀ ≤ R ≤ N. The same argument as (GM38), with the fixed smaller-width head R < R₀ retained, bounds I_N uniformly; the head is O(N/H_N), which tends to zero under this growth bound. Equation (GM5) gives H_N ≥ cN^(3/2) on the entire tail. Therefore

\[
\boxed{
\liminf_{N\to\infty}\frac{V_N}{N^{9/2}}=0
\quad\Longrightarrow\quad
\liminf_{N\to\infty}k_N\le2.}
\tag{GM42}
\]

This does not order k_N at all large scales. It describes a concrete oscillation requirement for any sequence of deep variance minima compatible with the critical inequality.

## 7. Regular variation gives a gamma radius and a finite inverse moment

Assume (GM7), with α > 1. Equation (GM11) implies H_(λN)/H_N → λ^α. In particular, for every s ≥ 0,

\[
\mathbb E_{\pi_N}\exp\left[-s\frac{|x|^2}{4N^2}\right]
=\frac{\mathcal H_{N/\sqrt{1+s}}}{\mathcal H_N}
\longrightarrow(1+s)^{-\alpha/2}.
\tag{GM43}
\]

The limit is the Laplace transform of a gamma probability law with shape α/2 and unit rate. For completeness, (GM14) gives tightness of the nonnegative radial variables. Every subsequential weak limit has the displayed Laplace transform, since e^(−sλ) is bounded and continuous. Laplace-transform uniqueness follows, for example, by pushing λ to e^(−λ) ∈ [0,1] and using density of polynomials there; the total mass and the values at positive integers determine the pushforward law. Thus every subsequence has that same gamma limit.

This gives a self-contained radial Tauberian consequence as well. Let M(R) = Σ_{|x|≤R}G(x). The bounded function e^λ 1_{λ≤r²/4} has only one discontinuity, and the gamma limit has no atom there. Hence

\[
\frac{M(rN)}{\mathcal H_N}
=\mathbb E_{\pi_N}\left[e^{|x|^2/(4N^2)}\mathbf1_{|x|\le rN}\right]
\longrightarrow
\frac{r^\alpha}{2^\alpha\Gamma(1+\alpha/2)}
\qquad(r>0).
\tag{GM44}
\]

This identifies the Euclidean radial cumulative mass. It does not identify angular dependence or prove a pointwise asymptotic for G.

To pass the singular inverse-radius moment, use the exact positive formula (GM22). Here is the needed uniform small-width bound without invoking an external Tauberian theorem. Choose ε ∈ (0,α−1). From H_(2R)/H_R → 2^α, there is R₀ such that H_R/H_(2R) ≤ 2^(−α+ε) for R ≥ R₀. Iteration and monotonicity of H then imply

\[
\frac{\mathcal H_{uN}}{\mathcal H_N}\le C_\varepsilon u^{\alpha-\varepsilon}
\qquad(R_0\le uN\le N).
\tag{GM45}
\]

For the last dyadic step, choose the integer m with 2^(−m−1) < u ≤ 2^(−m), compare H_(uN) to H_(2^(−m)N), and absorb the single factor 2^(α−ε). Each scale in the iterated inequality is at least R₀. This also shows H_N/N → ∞.

The integrand in (GM22) on uN ≥ R₀ is dominated by C u^(α−ε−2)/√(1−u²), which is integrable at both endpoints. For each fixed u ∈ (0,1), its limit is u^(α−2)/√(1−u²). The part uN < R₀ is O(N/H_N), because the version of (GM25) on the fixed interval R < R₀ is uniformly integrable once N ≥ 2R₀; it tends to zero. Dominated convergence therefore yields

\[
\mathcal I_N\longrightarrow
\frac1{\sqrt\pi}\int_0^1\frac{u^{\alpha-2}}{\sqrt{1-u^2}}\,du
=\frac{\Gamma((\alpha-1)/2)}{2\Gamma(\alpha/2)}.
\tag{GM46}
\]

The beta integral is finite exactly in the range α > 1 used here. The additive 1 in √(1+|x|²) is retained throughout the convergence argument.

Since I_N is now uniformly bounded, (GM5) proves H_N ≥ cN^(3/2) for every sufficiently large N. A regularly varying H of index α < 3/2 has H_N/N^(3/2) → 0: this follows by the same dyadic argument, now choosing an upper growth exponent strictly below 3/2. Such α is impossible. If α = 3/2 and H_N = N^(3/2)L(N), then liminf L(N) > 0. If α > 3/2, the same elementary regular-variation comparison gives H_N/N^(3/2) → ∞. Equation (GM11) proves (GM8).

At the endpoint α = 3/2, no argument above proves that L(N) converges or remains bounded above. A finite positive constant L is compatible with all displayed estimates. In particular, the retained strict axial estimate n²q(n)/log n → ∞ does not exclude a profile q(n) of order n^(−3/2): n^(1/2)/log n tends to infinity. The critical bubble's divergence also permits this endpoint. Thus replacing Δ ≤ 3/4 by a strict inequality would be unsupported.

## 8. Source and reading record

The complete own-unit files read for this route were work/gaussian-variance-spectral-coercivity.md, work/weighted-radial-moment-growth.md, work/gaussian-pinning-residual.md, and work/gaussian-law-flow-gradient-energy.md, all in the batch-11 snapshot at commit 963ae7ef54f2d3bf9b47753747e2bd0b19d5be41. The fixed target and ENTRY.md were read. The source audit was searched for previous Tauberian and oscillation results to avoid presenting those reductions as new.

Primary Duminil-Copin–Panis: https://arxiv.org/html/2404.05700v2 . Theorem 1.3 and its whole derivation from Theorem 1.2 were reread, together with §§2.1–2.2, including the reflected-current switching and the random-domain cancellation. The finite proof preserves the source and vacuum partition functions before the full-domain GKS comparison. The critical free-state prescription and L(βc) = ∞ were checked. Theorem 1.5 and its proof already establish η ≤ 1/2 under existence of the axial exponent; that statement is credited to the authors.

Primary Aizenman–Duminil-Copin: https://arxiv.org/html/1912.07973v4 . Section 5.1 supplies the MMS comparisons; its statement and the accompanying reflection argument were reread. Section 5.3 and the proof of Theorem 5.6 were also reopened, but the sliding infrared comparison is not required for (GM4)–(GM46). The present proof keeps the elementary Gaussian prefactors explicitly. The use of a positive covariance spectral measure in (GM12) is the elementary lattice covariance representation already fully derived in the own-unit proof.

The gamma integral, the smaller-width change of variables, the recurrence differential inequality, the singular-moment passage, and the radial Tauberian step are derived in this note. No asymptotic rate of a current limit, microscopic inverse-covariance approximation, simulation, or comparison field is imported.

## 9. What remains for the original normalization

The new theorem rules out a variance that stays below every fixed multiple of N^(9/2), gives quantitative recurrence of widths above that threshold, and constrains the low-variance alternative by an explicit memory and an accumulated exponent deficit. Under variance regular variation it gives the stronger all-tail lower bound and the exact inverse-radius limit.

It does not prove regular variation, existence of a limiting k, or convergence of the centered primitive ∫(k_N−κ)dN/N. Even at α = 3/2, a slowly varying amplitude bounded away from zero need not converge. At every allowed interior exponent α > 3/2, (GM5) is compatible with a wide range of slowly varying amplitudes. A fixed pure-power amplitude still requires an additional estimate that controls the actual centered scale drift. The full non-Gaussian field limit and its conformal covariance remain unresolved.
