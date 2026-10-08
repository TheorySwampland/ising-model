# Removing the actual metric innovation in fixed spin-field responses

Date: 2026-10-09. Unit Ising 3.3.10, fourth batch. Author: /root/weyl_contact.
Baseline: 3a3508a4335e81173eb42b3517cce6b2e4fddad2.
Status: MF1–MF25 independently reconstructed and approved by /root/exchange_stress; see [review-metric-field-response.md](review-metric-field-response.md). Exact new finite checks passed. The scope and remaining scalar/retained-law responses are preserved below.

The new result concerns the original critical free Ising state. For a smooth pointwise-traceless nearest-neighbor coupling source B_a, let M_a=E[B_a|all odd sites] and I_a=B_a−M_a. The **raw, unscaled** innovation I_a has vanishing pairings with every fixed product of normalized spin fields, under the stated field moments. The actual retained predictor M_a remains. A joint-characteristic version needs no field-moment premise.

The mechanism is a signed logarithmic variance bound for local spin-odd observables with two diagonal reflection-odd characters. A nonlinear strengthening is proved for an actual conditional-resampling path whose original odd marginal is held fixed by an explicit many-spin action. Its surviving conditional-field predictor is the cubic-scalar part. Neither result makes the complete NN coupling response vanish.

## 1. Original midpoint source and conclusions

Throughout μ=μ^f_{β_c}, β=β_c, on the original zero-field NN graph. Let E,O be the even and odd checkerboard sites; ν=μ|_O. Fix real q_i∈C_c^\infty(R³), i=1,2,3, with Σ_iq_i(z)=0 at every physical point. Define the genuine smooth midpoint coupling source

$$
k_{a,\{x,x+e_i\}}=q_i(a(x+e_i/2)),\qquad
B_a=\sum_e k_{a,e}\sigma_{e_-}\sigma_{e_+}.
\tag{MF1}
$$

At an even x write
$$
H_x=\sum_{y\sim x}\sigma_y,\quad m_x=\tanh(\beta H_x),
\quad A_{a,x}=\sum_{y\sim x}k_{a,\{x,y\}}\sigma_y,
$$
$$
M_a=\sum_{x\in E}m_xA_{a,x},\qquad
I_a=\sum_{x\in E}(\sigma_x-m_x)A_{a,x}.
\tag{MF2}
$$

Conditional independence of the even spins gives M_a=E[B_a|O] and E[I_a|O]=0. This known decomposition is credited in §7; it is not the new estimate.

Let Φ_a(f)=b_aΣ_xσ_xf(ax), |b_a|≤1. For F_a=Π_{r=1}^nΦ_a(f_r), f_r∈S, assume only the finite collection of uniform moments used below; the earlier continuous seminorm condition (M) is sufficient. Supports may overlap arbitrarily. Put

$$
\eta_a=|b_a|a^{-3/2}\sqrt{\log(2/a)},\qquad
\epsilon_a=\eta_a+b_a^2a^{-3}\quad(0<a\le1).
\tag{MF3}
$$

The results are
$$
\boxed{|\mu(I_aF_a)|\le C_{q,f,n,M}\epsilon_a,\qquad
\operatorname{Cov}_\mu(B_a,F_a)
=\operatorname{Cov}_\mu(M_a,F_a)+O(\epsilon_a).}
\tag{MF4}
$$

For every bounded measurable odd-record multiplier H_a with |H_a|≤1,
$$
\boxed{
|\mu[I_aH_a e^{i\Phi_a(f)}]|\le C_{q,f}\epsilon_a .
}
\tag{MF5}
$$

MF5 is unconditional and uniform in H_a, which may depend on a. It includes all finite joint characteristic functions by replacing f with a fixed real linear combination. Here “odd record” refers to the retained sites, not parity under global spin reversal.

For b_a=c a^{3−Δ}, 1/2<Δ<1, the error is
O(a^{3/2−Δ}sqrt(log(2/a))+a^{3−2Δ})→0. For the actual pair path dμ_{a,s}∝e^{sB_a}dμ,
$$
\left.\partial_s\mu_{a,s}(F_a)\right|_{s=0}
=\operatorname{Cov}_\mu(M_a,F_a)+O(\epsilon_a).
\tag{MF6}
$$
Thus a nonzero macroscopic response, if present, must be carried by M_a after this projection. The preceding microscopic Fisher lower bounds are not macro-field lower bounds.

## 2. Signed logarithmic variance for a spin-odd local source

Let g depend on the six neighbors ±e_1,±e_2,±e_3, be odd under global spin flip, and be odd under both spatial reflections with normals v=e_1−e_2 and w=e_1+e_2. Write g_x for its translate. For arbitrary finite real or complex coefficients c_x supported in a lattice cube of side at most R≥2,
$$
\boxed{
\mu\left|\sum_xc_xg_x\right|^2
\le C_g\log(2+R)\sum_x|c_x|^2 .
}
\tag{MF7}
$$
The finite-support logarithm is part of the bound; no bounded full-lattice ℓ² covariance operator is claimed.

**Reflection and ordinary slicing.** Use the two cosets r+Λ, r=0,e_1, where Λ=Zv+Zw+Ze_3. An anchor is r+nv+mw+ℓe_3. In direction v, reflection in the integer site plane v·z=v·r+n sends g at layer n to minus g at layer zero, with unchanged tangential index (m,ℓ). The lowest endpoint projection is v·r+2n−1≥v·r+n for every n≥1. Complete closed-half-space RP therefore gives C_n≼0 for the entire finite tangential covariance matrix, including n=1. Base reflection and translation give C_n=C_{−n}=C_n^T.

For completeness, let D_n=−C_n≽0. Fejér variance positivity for L^{-1/2}Σ_{j=1}^LX_j gives 2Σ_{n≥1}D_n≼C_0. The finite matrix Fourier series converges absolutely and its multiplier lies between 0 and 2C_0. Parseval bounds the variance of arbitrary, different coefficient arrays on different layers by twice the sum of their single-layer variances. Apply this in v and then in w, always in ordinary covariance. This costs four and leaves e_3 lines. Combining the two cosets costs another factor two. No two OS forms are multiplied.

**The new terminal estimate.** Expand g in odd Walsh monomials of degrees 1,3,5. For separated translates, each product consists of two odd spin groups. Every perfect matching in the ferromagnetic Ising pairing upper bound has a cross-group pair. All other two-point factors are at most one. The actual critical bound G(y)≤C/(1+|y|) gives
$$
|\mu[g_0g_{ne_3}]|\le C_g(1+|n|)^{-1}.
\tag{MF8}
$$
The overlapping cases are bounded directly. The line Schur sum to diameter R is O(log(2+R)), proving MF7. The preceding even bilinear difference had an r^{-2} line kernel; it would be wrong to reuse its summability here.

We also use the weaker bound for any fixed local spin-odd observable p:
$$
\mu\left|\sum_xc_xp_x\right|^2
\le C_p R^2\sum_x|c_x|^2 .
\tag{MF9}
$$
The same pairing argument gives |μ[p_xp_y]|≤C/(1+|x−y|); the three-dimensional Schur sum is O(R²).

Finite families of fixed observables are handled by an L² triangle/Cauchy–Schwarz bound. Thus a position-dependent local function is first expanded in a fixed finite Walsh basis of its required reflection character. Varying parameters change only coefficient arrays; they do not change the stationary source used in the matrix argument. Restriction of c_x to E is legitimate because all coefficient arrays are allowed. The translation family here is in the full original μ; no e_3-translation invariance of the retained odd marginal is asserted. At even anchors these neighbor functions are O-measurable, so their resulting L²(μ) norm equals their L²(ν) norm.

## 3. Original conditional contact, including all collisions

Set S_i(x)=σ_{x+e_i}+σ_{x−e_i} and
$$
g_{ij,x}=(1-m_x^2)[S_i(x)-S_j(x)].
\tag{MF10}
$$
Each g_{ij} is spin-odd and odd under its two diagonal reflections. Tracelessness gives
$$
(1-m_x^2)A_{a,x}
=q_1(ax)g_{13,x}+q_2(ax)g_{23,x}+r_{a,x}.
\tag{MF11}
$$
The remainder is a finite sum of fixed odd Walsh monomials with coefficients O(a), because q_i(ax±ae_i/2)−q_i(ax)=O(a). They are supported in a fixed enlarged physical compact set. Apply MF7 to the first two terms and MF9 with R=O(a^{-1}) to the remainder:
$$
\boxed{
\left\|b_a\sum_{x\in E}f(ax)(1-m_x^2)A_{a,x}\right\|_2
\le C_{q,f}\eta_a .
}
\tag{MF12}
$$
For the last term, the squared coefficient norm is O(a²a^{-3}); multiplying by R² gives O(a^{-3}). Its L² cost is thus |b_a|a^{-3/2}, within MF12. Actual edge midpoints have not been silently replaced.

Given all spins except σ_x, exact Bernoulli integration by parts is
E[(σ_x−m_x)F|outside]=(1−m_x²)(F_+−F_-)/2.
The half-difference equals σ_x[F(σ)−F(σ^x)]/2 pointwise. Expanding the field product gives the exact formula
$$
\begin{split}
\mu(I_aF_a)
={}&\sum_{\varnothing\ne J\subseteq\{1,\ldots,n\}}
(-1)^{|J|+1}2^{|J|-1}b_a^{|J|}\\
&\times\mu\!\left[
\sum_{x\in E}(1-m_x^2)A_{a,x}\sigma_x^{|J|+1}
\prod_{r\in J}f_r(ax)
\prod_{r\notin J}\Phi_a(f_r)\right].
\end{split}
\tag{MF13}
$$
The |J|=1 terms use MF12 and the L² norm of the remaining field product. Every |J|≥2 term is bounded by C|b_a|^{|J|}a^{-3}, using local boundedness, the finite source support and the remaining moments. Since |b_a|≤1, this proves MF4. Arbitrary overlap and σ_x²=1 are preserved exactly, not excluded.

H_a is unaffected by an even-site flip. Expanding 1−exp(−2ib_af(ax)σ_x) in the same identity gives
$$
\mu[I_aH_ae^{i\Phi_a(f)}]
=i\mu\!\left[
H_ae^{i\Phi_a(f)}
b_a\sum_{x\in E}f(ax)(1-m_x^2)A_{a,x}\right]
+O(b_a^2a^{-3}).
\tag{MF14}
$$
The multiplier has modulus at most one, proving MF5 without M.

Finite-support identities are first obtained in sufficiently large free boxes. At fixed a the perturbation support is finite and the Schwartz sums converge absolutely with a deterministic bound. This permits the prescribed free-state limit and source truncation removal. Arbitrary bounded O-measurable multipliers are included by the conditional kernel identity, not by an assumed weak convergence of non-cylinder observables.

## 4. Nonlinear conditional resampling and cubic projection

Keep the same actual midpoint A_{a,x}. Choose a common interval |s|≤s_0 on which β+sk_{a,e}>0 for all a,e. Set
$$
U_{a,s}=\sum_{x\in E}
[\ell(\beta H_x+sA_{a,x})-\ell(\beta H_x)],
\qquad \ell(t)=\log(2\cosh t),
$$
$$
\boxed{\frac{d\widehat\mu_{a,s}}{d\mu}
=\exp[sB_a-U_{a,s}].}
\tag{MF15}
$$
The density is exactly normalized because its conditional expectation given O is one. Its odd marginal is ν; its conditional even spins are independent with means m_{a,s,x}=tanh(βH_x+sA_{a,x}). This is an actual finite-range many-spin Gibbs action, with the explicit counterterm −U_{a,s}. The physical pair law μ_{a,s} instead has odd marginal dν_{a,s}∝e^{U_{a,s}}dν.

Define the symmetric-star approximation L_x(q)=Σ_iq_i(ax)S_i(x) and its cubic-averaged conditional mean
$$
\bar m_{s,x}
=\frac16\sum_{\pi\in S_3}
\tanh\!\left(\beta H_x+s\sum_iq_i(ax)S_{\pi(i)}(x)\right).
\tag{MF16}
$$
It equals m_x outside the q-support. It is an explicit retained-record function.

The finite function space invariant under each exchange σ_{+e_i}↔σ_{−e_i} and odd under global spin flip has dimension 13. The S_3-invariant subspace has dimension four. The complement of cubic averaging is spanned by ranges of I−τ_{ij}: the orthogonal complement of their sum is exactly the common fixed space of these generating transpositions. Every (I−τ_{ij})p is odd under both corresponding diagonal reflections; those reflections differ only by within-axis exchanges.

Choose a fixed finite basis from these ranges. Parameter-dependent q and s only change its bounded coefficients. MF7 applies componentwise with arbitrary spatial coefficients. The actual-midpoint correction and its s derivative are O(a) in a fixed odd Walsh space and use MF9. Uniformly on the fixed s interval,
$$
\left\|b_a\sum_{x\in E}f(ax)
[m_{a,s,x}-\bar m_{s,x}]\right\|_{L^2(\nu)}
\le C|s|\eta_a,
$$
$$
\left\|b_a\sum_{x\in E}f(ax)
[\partial_sm_{a,s,x}-\partial_s\bar m_{s,x}]\right\|_{L^2(\nu)}
\le C\eta_a .
\tag{MF17}
$$
The factor |s| in the first bound follows from vanishing at s=0 and the second bound. Equivalently it follows from uniformly bounded derivative coefficients in the fixed finite basis. Uniformity uses bounded profiles, their fixed compact support and a common parameter interval, not a variance estimate in a changing odd law.

The four surviving cubic-scalar basis functions are, with P_i=σ_{+e_i}σ_{−e_i},
$$
\sum_iS_i,\qquad
\sum_{i\ne j}P_iS_j,\qquad
S_1S_2S_3,\qquad
\sum_iS_i\prod_{j\ne i}P_j .
\tag{MF18}
$$
They correspond to the four cubic orbits of odd Walsh subsets, of degrees 1,3,3,5. This scalar sector is retained; it has not been matched to a single continuum spin operator.

## 5. Finite characteristic response and the scalar remainder

Put c_x=b_af(ax). The exact conditional characteristic function is
$$
C_{a,s}(O)=
e^{ib_a\sum_{x\in O}f(ax)\sigma_x}
\,\prod_{x\in E}[\cos c_x+i m_{a,s,x}\sin c_x].
\tag{MF19}
$$
Each factor has modulus at most one. The product is absolutely defined at fixed a since Σ|c_x|<∞; only finitely many factors depend on s. Let
$$
\bar\Phi_{a,s}(f;O)=
b_a\sum_{x\in O}f(ax)\sigma_x+
b_a\sum_{x\in E}f(ax)\bar m_{s,x}.
\tag{MF20}
$$
Conditional centered bounded-spin noise has characteristic error at most CΣc_x², uniformly in its means. The first MF17 bound then gives
$$
\boxed{
\left|\widehat\mu_{a,s}[H_ae^{i\Phi_a(f)}]
-\nu[H_ae^{i\bar\Phi_{a,s}(f)}]\right|
\le C[|s|\eta_a+b_a^2a^{-3}].
}
\tag{MF21}
$$
This holds for fixed finite s. Its scalar predictor remains s-dependent.

For a conditional factor z_x=cos c_x+i m_{a,s,x}sin c_x,
$$
\partial_sz_x-i c_x(\partial_sm_{a,s,x})z_x
=O(|\partial_sm_{a,s,x}|c_x^2).
$$
Differentiate the finite set of parameter-dependent factors and telescope these errors without dividing by z_x. The bounded factor products and the derivative part of MF17 imply
$$
\boxed{
\partial_s\widehat\mu_{a,s}[H_ae^{i\Phi_a(f)}]
=i\nu\!\left[
H_a C_{a,s}\,
b_a\sum_{x\in E}f(ax)\partial_s\bar m_{s,x}
\right]+O(\epsilon_a).
}
\tag{MF22}
$$
H_a is independent of s, bounded by one and O-measurable, and may vary with a. The statement covers all finite joint characteristic functions. The main multiplier C_{a,s} is kept: replacing it by the scalar-predictor phase before multiplying a potentially large scalar derivative would require a further estimate.

Tracelessness gives the pointwise cancellation
$$
\partial_s\bar m_{0,x}
=(1-m_x^2)\frac{\sum_iq_i(ax)}3H_x=0.
\tag{MF23}
$$
Uniform local Taylor bounds give ||∂_s\bar m_{s,x}||∞≤C|s|. Its expansion in the fixed scalar odd basis and MF9 imply
$$
\left\|b_a\sum_{x\in E}f(ax)\partial_s\bar m_{s,x}\right\|_2
\le C|b_a||s|a^{-5/2}.
\tag{MF24}
$$
Integrating MF22 therefore proves the unconditional finite-path bound
$$
\boxed{
\left|\widehat\mu_{a,s}[H_ae^{i\Phi_a(f)}]
-\mu[H_ae^{i\Phi_a(f)}]\right|
\le C\{|s|\epsilon_a+s^2|b_a|a^{-5/2}\}.
}
\tag{MF25}
$$

For the target power, the fixed joint-characteristic responses vanish uniformly along s=s_a if s_a²a^{1/2−Δ}→0; a sufficient condition is s_a=o(a^{(Δ−1/2)/2}). At fixed nonzero s, MF25 does not imply the original field law is unchanged; MF21 instead leaves the specified scalar predictor. This distinction is essential.

## 6. Remaining physical response and scope

MF4 removes a conditional contact from the actual NN response. The surviving physical derivative is Cov(M_a,F_a), not zero or an independent noise. Along the full pair path, the retained measure is ν_{a,s}, not ν. MF7, MF9 and MF17 were proved in the original critical free state and cannot simply be reused under ν_{a,s} because the local coupling change is small.

MF15, on the other hand, fixes ν by an explicit action, so MF17–MF25 are genuine nonlinear estimates for that action. Its counterterm derivative is the retained predictor at the corresponding parameter. This separates conditional contact subtraction from metric invariance. The preceding local bond-dual probes detect that predictor microscopically; no lower bound in the smooth-field topology is inferred from them.

The new uniform signed source bound is only L². Polynomial MF4 needs the moments of the remaining original fields, exactly as specified. There is no implied all-order composite-source bound, stress normalization, scalar-operator uniqueness, full trace/divergence primitive, or SCT covariance.

## 7. Proven inputs, prior work and checks

Internal inputs were used with their proofs:

* [diagonal-shear-variance.md](diagonal-shear-variance.md), D2–D7, and [its independent review](review-diagonal-shear-variance.md): two-coset geometry and ordinary matrix slicing. Section 2 reconstructs them for spin-odd sources and changes the final line power.
* [moment-transfer.md](moment-transfer.md), §3: the self-contained finite random-current proof of the Ising pairing upper bound, including repeated sites. Its one-bump hypothesis is not used for MF8–MF9.
* [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Theorem 5.6 and (5.36)–(5.37), directly checked in the preceding independent review: the NN d>2, β≤β_c real-space upper bound applies in d=3. No four-dimensional scaling result is used.
* [metric-source-projection.md](metric-source-projection.md), MP2–MP4: the exact conditional specification and known predictor/innovation decomposition. Its Fisher/KL lower bounds are not premises here.

Peer 3.3.5 metric-pressure-response.md and metric-predictor-response.md were fetched at baseline 3a3508a4335e81173eb42b3517cce6b2e4fddad2; their blobs are unchanged: fcfc1420c0bf9fe2a6a4f53d795db6b4a767b267 and 84ebed7ba02a307205b3fb12d39a91d4fc56560d. The checkerboard decomposition and real tilted contact-pressure results are prior work. The present argument instead controls the raw innovation against fixed smooth spin probes and identifies the nonlinear scalar conditional-field predictor. Their critical-uniqueness, pressure and inherited stress-variance hypotheses are not adopted.

[metric_field_response.py](../check/metric_field_response.py) was run successfully, with exact Fraction [output](../check/metric_field_response.json). It checks only new finite identities: local reflection characters, invariant-space ranks, the cubic scalar expansion, the exact overlapping-source contact coefficients, and the normalized fixed-record density. These checks do not establish infinite-volume bounds or continuum limits; the analytic arguments above do. The [independent review](review-metric-field-response.md) reconstructs those analytic arguments and their precise model/parameter scope, without redundant enumeration.

AGENTS and the complete ENTRY/input/problem/input/README were read for this batch. AGENTS2, other units, old main manuscripts and shared indexes were not modified. The complete all-mesh non-Gaussian conformal-limit problem remains open.

