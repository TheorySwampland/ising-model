# Weyl source contacts, spin noise, and the trace residual

Status: exact finite Ising identities and a conditional vanishing collision bound. No stress tensor, local Weyl symmetry, or conformal scaling limit is constructed. Date: 2026-10-09, Ising 3.3.10; author: /root/weyl_contact.

The diagonal part of the signed spin-flip score was already present in the native [lattice Ward route, Eqs. (2), (12)](https://github.com/TheorySwampland/ising-model/blob/b8490728fd7e6368fde0f9ba0a750b19ee18b92c/research/critical-3d-ising-conformal-limit/work/lattice-ward-route.md). That identity is not claimed as new. This note develops its exact conditional uniqueness, the distinction between field multiplicity and parity at a repeated lattice site, a real spin-noise/decorated-Ising realization, and its use in the trace residual coupled to the dimension-four translation score. The conclusions use only the finite positive Gibbs law and the explicit moment hypotheses below.

## 1. The finite local score exists, including zero conditional field

Let a finite graph carry an Ising law with finite couplings and fields. For a vertex x, condition on every other spin and write

$$
h_x=H_x+\sum_{y\sim x}K_{xy}\sigma_y,\qquad
m_x=\tanh h_x,\qquad q_x=1-m_x^2>0.
$$

In the original zero-field nearest-neighbor model, h_x=βΣ_{y∼x}σ_y and q_x≥sech²(6β). Let σ^x denote a flip and let

$$
\rho_x(\sigma)=\frac{\mu(\sigma^x)}{\mu(\sigma)}
=e^{-2\sigma_xh_x}.
$$

Define the spin-parity operator and its Gibbs adjoint score by

$$
N_xF=\frac{F(\sigma)-F(\sigma^x)}2,\qquad
\boxed{\ W_x=\frac{1-\rho_x}2
=\frac{m_x(\sigma_x-m_x)}{q_x}.\ }
\tag{1.1}
$$

Changing the spin variable gives the exact identity

$$
\boxed{\ \langle W_xF\rangle=\langle N_xF\rangle,\qquad
\langle W_x\rangle=0.\ }
\tag{1.2}
$$

For any distinct-site monomial σ_A=Π_{y∈A}σ_y,

$$
\langle W_x\sigma_A\rangle
=\mathbf 1_{\{x\in A\}}\langle\sigma_A\rangle.
\tag{1.3}
$$

Thus Σ_xω_xW_x implements the weighted number of distinct field locations, exactly. It is even under global spin reversal when H=0 and has support in the ordinary seven-site star. At fixed finite β its norm is at most (e^{12β}−1)/2. This bound is microscopic; it says nothing about tightness of its unscaled spatial sum.

### Proposition 1.1: conditional uniqueness

Among real functions of σ_x and its conditioned environment, W_x is the unique score satisfying

$$
\mathbb E[W_x\mid\sigma_{x^c}]=0,\qquad
\mathbb E[W_x\sigma_x\mid\sigma_{x^c}]=m_x.
\tag{1.4}
$$

Indeed every centered two-point function has the form c(σ_{x^c})(σ_x−m_x). The second equation forces c=m_x/q_x. Equivalently, its two values are m_x/(1+m_x) and −m_x/(1−m_x). At m_x=0 they are both zero, because the desired conditional spin moment is also zero. No division by m_x is involved.

For a finite set B and any prescribed weights ω_x, the same argument on the Walsh basis shows that Σ_{x∈B}ω_xW_x is the unique full-configuration score which realizes (1.3) for every A. All Walsh monomials span the finite function space, and μ has full support.

### What is impossible

There is no source-independent normalized probability score which counts arbitrary *unreduced* repetitions of the same spin by the ordinary Euler rule. Already F=1 and the same function F=σ_x² would demand respectively ⟨W⟩=0 and ⟨Wσ_x²⟩=2. Likewise a derivation on the spin algebra with Dσ_x=σ_x cannot satisfy Leibniz, because D(σ_x²)=2 contradicts σ_x²=1.

Enlarging the finite block of the score does not change this contradiction. It is an obstruction only to the stated exact finite-lattice multiplicity requirement. Continuum separated field insertions and smeared products can avoid it, as quantified next.

## 2. Exact collision formula for arbitrary overlapping smears

Set

$$
Y_r=\Psi_a(f_r)=b_a\sum_x\sigma_x f_r(ax),\qquad
F_a=\prod_{r=1}^nY_r,
$$

and let ω be smooth and compactly supported. Schwartz f_r are allowed to overlap. At a fixed x put

$$
\widehat Y_{r,x}=Y_r-b_af_r(ax)\sigma_x,\qquad
\mathcal W_a(\omega)=\sum_x\omega(ax)W_x.
$$

The operator N_x retains precisely the odd powers of σ_x in the expansion in the variables \widehat Y_{r,x}. In contrast, the formal Euler operation counts every chosen factor. Consequently

$$
\boxed{
\begin{aligned}
\langle\mathcal W_a(\omega)F_a\rangle
={}&\sum_{r=1}^n
\left\langle\Psi_a(\omega f_r)\prod_{s\ne r}Y_s\right\rangle
-\mathfrak C_{a,n}(\omega;\mathbf f),\\
\mathfrak C_{a,n}
={}&2\sum_x\omega(ax)
\sum_{\substack{S\subset\{1,\ldots,n\}\\ |S|\ge2}}
\left\lfloor\frac{|S|}2\right\rfloor b_a^{|S|}
\left(\prod_{r\in S}f_r(ax)\right)
\left\langle\sigma_x^{|S|}
\prod_{r\notin S}\widehat Y_{r,x}\right\rangle .
\end{aligned}}
\tag{2.1}
$$

This is an exact identity, with its sign retained. The collision term need not have one sign when ω or the probes change sign. For n=2 it is the deterministic expression

$$
\mathfrak C_{a,2}=2b_a^2\sum_x\omega(ax)f_1(ax)f_2(ax).
\tag{2.2}
$$

For pairwise disjoint probe supports all terms in \mathfrak C vanish identically.

### Proposition 2.1: the full prescribed range has a vanishing collision budget

Suppose b_a→0 and the finitely many original smeared fields appearing here have bounded absolute moments of each fixed required order. Then

$$
|\mathfrak C_{a,n}|
\le C\sum_{k=2}^n |b_a|^ka^{-3}
=O(|b_a|^2a^{-3}).
\tag{2.3}
$$

Proof: Hölder and
| \widehat Y_{r,x} |≤|Y_r|+|b_a|\|f_r\|_\infty
give uniform bounds for the remaining products. For every fixed S,
Σ_x|ω(ax)|Π_{r∈S}|f_r(ax)|≤C_Sa^{-3}.
There are finitely many subsets. These arguments apply to Schwartz probes even though they have infinite support: at fixed a all their lattice sums converge absolutely, so finite truncation passes by domination.

For the target normalization b_a=c a^{3−Δ}, the error is

$$
\boxed{\ O(a^{3-2\Delta})\longrightarrow0
\quad\text{for every }\Delta<3/2.\ }
\tag{2.4}
$$

In particular it vanishes throughout the requested interval (1/2,1). The first-batch [one-bump moment transfer](moment-transfer.md) supplies the required moment hypotheses if its one positive bump variance premise is available; no new premise about energy correlations or stress is introduced here.

The normalization in \mathcal W_a is the dimension-three sum Σ_x, with no a³ factor. Its single spin contact sums to a finite field-weight response. Applying the generic bounded-contact estimate a^{-3}|b_a| would discard the extra conditional identity (1.4) and miss this finite action.

The order of limits is the prescribed one: finite free boxes to the infinite free Gibbs state at fixed a and finite score support, then the lattice limit. For Schwartz fields one may first truncate their sums at fixed a. Bounds (2.3) concern a fixed compact support of ω; they are not an estimate as that support tends to infinity.

### Proposition 2.2: its raw dimension-three variance is of volume order

For the actual nearest-neighbor model at any fixed β>0, and every nonzero real ω∈C_c^\infty, there are positive constants c,C such that, for all sufficiently small a,

$$
c a^{-3}\le
\operatorname{Var}\mathcal W_a(\omega)
\le C a^{-3}.
\tag{2.5}
$$

This is a W-specific normalization of the microscopic contact obstruction already present for general scores in the native Ward route. It rules out a uniform raw L² bound. Variance divergence alone is not used here to claim failure of probability tightness.

For the upper bound, if x≠y are not nearest neighbors, W_y is independent of the central spin σ_x, so the conditional centering of W_x gives ⟨W_xW_y⟩=0. The bounded local score and the bounded degree therefore give
Var \mathcal W≤C_βΣ_xω(ax)²=O(a^{-3}).

For the lower bound, retain the centers S=3Z³ and condition on all other spins, initially in a sufficiently large free box. These centers have no connecting edges, so their conditional spins are independent. Every star contains at most one retained center, because distinct centers have graph distance at least three. Consequently the weighted score sum is an affine function

$$
\mathcal W_a=A_0+\sum_{z\in S}A_z\sigma_z
$$

of the retained spins, with A_z measurable in their complement. The conditional variance is Σ_zq_zA_z². Choose a fixed open ball U on which ω has one sign and |ω|≥ε>0. For z with az∈U staying away from its boundary, all six neighboring weights have the same sign and absolute value at least ε/2 once a is small.

On the event that all 24 other spins in the graph-distance-two ball around z are +, direct expansion of the local flip ratios gives

$$
A_z=\frac{\sinh(12\beta)}2\,\omega(az)
+\frac{e^{-10\beta}\sinh(2\beta)}2
\sum_{y\sim z}\omega(ay).
\tag{2.6}
$$

Both coefficients are positive and the weights have the same sign. Hence |A_z|≥(ε/2)sinh(12β), and q_z=sech²(6β). Each of those 24 spins has conditional probability at least p_*=(1+e^{12β})^{-1} of being +. Repeated conditional expectation gives an unconditional event probability at least p_*^{24}, uniformly in the free outer box and its size. There are at least c_Ua^{-3} such retained centers. Taking the expectation of the conditional variance proves the lower bound. The bound passes to the prescribed infinite free state at fixed a. No critical mixing estimate enters.

## 3. A real finite probability transformation realizes the score

For nonnegative finite weights ω_x, start independent flip processes of rate ω_x/2 and apply them to a sample from μ. Equivalently, put

$$
\tau_x=\eta_x\sigma_x,\qquad
\mathbb E\eta_x=p_x(t)=e^{-t\omega_x},
$$

where the η_x are independent of one another and of σ. The marginal law ν_t of τ is a genuine probability law for t≥0. At t=0,

$$
\left.\frac d{dt}\frac{d\nu_t}{d\mu}\right|_0
=-\sum_x\omega_xW_x.
\tag{3.1}
$$

This follows directly from
\dot\nu_0(\sigma)=Σ_x(ω_x/2)[μ(\sigma^x)−μ(\sigma)].
The sign matters: positive noise attenuates field amplitudes, so its score is −\mathcal W.

For any distinct-site set A there is an exact finite identity

$$
\boxed{\ \mathbb E_{\nu_t}\tau_A
=\left(\prod_{x\in A}p_x(t)\right)\langle\sigma_A\rangle_\mu.\ }
\tag{3.2}
$$

### Ferromagnetic decoration

For 0≤p_x<1 this transformation has an explicit Ising realization. Add one leaf spin τ_x at each selected original vertex and retain every original coupling between σ spins. Add the coupling

$$
J_x\sigma_x\tau_x,\qquad J_x=\operatorname{arctanh}p_x\ge0.
$$

Summing the leaf spins gives the configuration-independent factors 2cosh J_x, so the original σ marginal remains exactly μ. Conditional on σ, the leaf spin mean is p_xσ_x and different leaves are independent. The endpoint p_x=1 is the deterministic identification τ_x=σ_x, or the J_x→∞ limit.

This is a real local auxiliary ferromagnetic model, but its graph has additional spins and edges. The observed leaf marginal generally has effective interactions beyond nearest neighbors. It is not another copy of the original nearest-neighbor cubic model with its coordinates merely moved.

For signed ω, as needed for ω=2b·x, (3.1) remains an exact algebraic tangent. Negative flip rates do not define a Markov process. A two-sided real probability deformation with that bounded tangent can instead be chosen explicitly:

$$
\mu_s^\omega(d\sigma)=
\frac{\exp[s\mathcal W_a(\omega)]}
{\langle\exp[s\mathcal W_a(\omega)]\rangle_\mu}\mu(d\sigma).
\tag{3.3}
$$

At fixed a the score has finite support and is bounded, so this finite tilt is well-defined for every real s. Its tangent is +\mathcal W. Formula (3.3) is an auxiliary multi-spin Gibbs path; neither uniform control as a→0 nor criticality away from s=0 is asserted.

### Proposition 3.1: finite noise gives the field weight modulo vanishing microscopic collisions

Let p_x=p(ax)∈[0,1], with p smooth and all its derivatives bounded, and suppose the original fields Ψ_a(pf_r) have the fixed absolute moment bounds needed below. Under the joint coupling define

$$
\Psi_a^\eta(f)=b_a\sum_x\eta_x\sigma_xf(ax)
=\Psi_a(pf)+\zeta_a(f).
$$

Conditional on σ, the summands of ζ are independent and centered. The elementary bounded-variable exponential estimate gives

$$
\mathbb E[e^{t\zeta_a(f)}\mid\sigma]
\le\exp\!\left(\frac{t^2b_a^2}{2}\sum_xf(ax)^2\right),
\qquad
\|\zeta_a(f)\|_{2k}\le C_k |b_a|a^{-3/2}.
\tag{3.4}
$$

The estimate follows, for example, by the convex secant bound for a centered variable of interval length 2 followed by multiplication of its exponential moments; its Gaussian tail integral yields the stated moment bound. No property of the Ising correlations enters.

Expand the product of the sums Ψ_a(pf_r)+ζ_a(f_r). Conditional centering annihilates all terms with exactly one ζ. Hölder and (3.4) bound every term with k≥2 noises by C_k(|b_a|a^{-3/2})^k times the required original moments. Hence if |b_a|a^{-3/2}→0,

$$
\boxed{
\mathbb E_{\nu}\prod_r\Psi_a^\eta(f_r)
-\mathbb E_\mu\prod_r\Psi_a(pf_r)
=O(|b_a|^2a^{-3}).
}
\tag{3.5}
$$

Thus the field weight is obtained by a concrete probability transformation at all fixed moments, with the same collision power as (2.3). This holds for arbitrary sparse mesh sets under the displayed uniform moments. It constructs no remeshing comparison with the original law: the limiting field under ν is the original limiting field with the explicitly imposed amplitude p.

## 4. Exact source normalization and the finite collision counterterms

There is a useful generating-function version which identifies precisely what a source-dependent correction must do. In a finite graph write

$$
Z_\mu(J)=\left\langle e^{\sum_xJ_x\sigma_x}\right\rangle_\mu.
$$

A direct conditional noise average gives

$$
Z_{\nu_t}(J)=
\left[\prod_x\frac{\cosh J_x}{\cosh J_x(t)}\right]
Z_\mu(J(t)),\qquad
J_x(t)=\operatorname{arctanh}\!\bigl(p_x(t)\tanh J_x\bigr).
\tag{4.1}
$$

For real finite J and t≥0 the formula is regular. Its t derivative at zero is

$$
-\langle\mathcal W(\omega)e^{J\cdot\sigma}\rangle
=\sum_x\omega_x
\left[\sinh^2J_x\,Z_\mu(J)
-\sinh J_x\cosh J_x\,\partial_{J_x}Z_\mu(J)\right].
\tag{4.2}
$$

The derivative of an exact source amplitude change J_x↦e^{-tω_x}J_x is instead −Σ_xω_xJ_x∂_{J_x}Z_\mu. Their difference is

$$
\sum_x\omega_x
\left[\sinh^2J_x\,Z_\mu
-(\sinh J_x\cosh J_x-J_x)\partial_{J_x}Z_\mu\right].
\tag{4.3}
$$

The first term starts at J_x², the second at J_x³. Differentiating them generates precisely local multiple-source contacts. For example the second derivative at one site supplies the nonzero term (2.2). A fixed source-independent score cannot remove this discrepancy at all source orders because of σ_x²=1.

By contrast, the explicit source-coupled family

$$
\left\langle\exp\!\left(\sum_xe^{t\omega_x}J_x\sigma_x\right)\right\rangle_\mu
\tag{4.4}
$$

implements the ordinary Euler action exactly at every order. Its source-free probability law is unchanged; it changes the definition/coupling of the field insertion. Calling (4.4) a metric stress response would insert an unproved relation between a chosen field normalization and the metric dependence of the original Hamiltonian. It is legitimate as operator normalization, with that distinction retained.

## 5. Scalar mixing: nearest-neighbor thermal response cannot equal this score

For the complete cubic star let c_β=cosh(2β), s_β=sinh(2β), and e_k denote the kth elementary symmetric polynomial in its six neighboring spins. Expanding the actual flip ratio gives

$$
\boxed{
W_x=\frac{1-c_\beta^6}{2}
+\frac12\sum_{k=1}^{6}(-1)^{k+1}
c_\beta^{6-k}s_\beta^k\,\sigma_x^k e_k .
}
\tag{5.1}
$$

Its degree-two sector contains both nearest-neighbor center bonds and pairs of distinct neighbors:

$$
\frac12c_\beta^5s_\beta\,\sigma_x e_1
-\frac12c_\beta^4s_\beta^2 e_2.
\tag{5.2}
$$

The remaining sectors have degrees four and six, in addition to the identity term. In particular the Walsh coefficient of the product of all six neighbors is

$$
-\frac12s_\beta^6\ne0\quad(\beta>0).
\tag{5.3}
$$

### Proposition 5.1: an exact nearest-neighbor action tangent is excluded

A centered tangent obtained by varying only nearest-neighbor pair couplings and the partition function has Walsh degree at most two. It therefore cannot equal W_x, or realize (1.3) on every spin monomial. The latter statement follows from the uniqueness in Proposition 1.1.

The same obstruction persists for the constant spatial sum on a sufficiently large periodic box, even if an arbitrary finite-range lattice divergence is added. Such a divergence has zero total sum. In Σ_xW_x the coefficient of the six-neighbor octahedral set centered at a given x is (5.3): the other degree-six terms consist of a center and five neighbors, whose centroid differs from their center by ±e_i/6, so no integer translate has the centroid of the six-neighbor octahedron. No other translated octahedron has the same support. Thus the coefficient cannot cancel, whereas a sum of pair-coupling tangents has no degree-six coefficient.

This is an exact finite-algebra obstruction, not a statement that the degree-four and degree-six sectors survive as separated continuum operators. Indeed the complete combination W_x is a conditional DLR contact. Removing those sectors individually before proving the necessary insertion cancellation would lose that contact identity.

The decomposition narrows a trace-matching ansatz to an explicit combination of identity, bilinear, four-spin, and six-spin scalar responses. It does not establish that the actual renormalized metric trace equals that combination, or that a thermal direction is tuned away at β_c.

## 6. Combined conformal score with the correct normalizations

Use the first-batch translation score

$$
P_j(x)=\frac{\sigma_x-m_x}{q_x}
\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,\qquad
\mathcal P_a(v)=a^{-1}\sum_{x,j}v_j(ax)P_j(x).
$$

Let v be smooth and compactly supported, ω=(div v)/3, and set

$$
\boxed{\ \mathcal C_a(v)=\mathcal P_a(v)+
\Delta\,\mathcal W_a(\omega).\ }
\tag{6.1}
$$

For arbitrary overlapping Schwartz probes, under their fixed moment bounds,

$$
\begin{aligned}
\langle\mathcal C_a(v)F_a\rangle
={}&-\sum_r\left\langle
\Psi_a\!\left(v\cdot\nabla f_r+(3-\Delta)\omega f_r\right)
\prod_{s\ne r}Y_s\right\rangle\\
&+O(|b_a|a^{-1}+|b_a|^2a^{-3}).
\end{aligned}
\tag{6.2}
$$

For b_a=c a^{3−Δ}, the error is O(a^{2−Δ}+a^{3−2Δ}), as in the native general-matrix construction. If the moment bound is uniform in a continuous Schwartz seminorm of the probe, as supplied by the first-batch one-bump theorem, the first error improves to O(a²): apply that bound to the O_{\mathcal S}(a²) central-difference remainder. In that setting (6.2) has error O(a²+|b_a|²a^{-3}) for arbitrary overlapping probes. These estimates are not new symmetry theorems; they record precisely how the previously defined P and the Weyl score fit the same convention.

Proof of the translation part, including overlap: take
(Aσ)_x=Σ_jv_j(ax)(σ_{x+e_j}−σ_{x-e_j})/(2a).
Its adjoint score is \mathcal P_a(v), by conditional expectation or the finite flip identity. Expanding the flip of F_a gives the ordinary one-field action −Σ_rΨ_a(Σ_jD_{j,a}^{sym}(v_jf_r))Π_{s≠r}Y_s plus terms

$$
(-1)^{k+1}2^{k-1}b_a^k
\left[\sum_x g(ax)\sigma_x^{k+1}(A\sigma)_x\right]
\prod_{r\notin S}Y_r,\qquad g=\prod_{r\in S}f_r,\quad k=|S|\ge2.
\tag{6.3}
$$

For even k the bracket pairs the two orientations of each nearest-neighbor bond and has coefficients
[g(ax)v_j(ax)−g(a(x+e_j))v_j(a(x+e_j))]/(2a).
For odd k, discrete summation by parts moves the difference to gv_j.
Both brackets are bounded by C a^{-3}, so their total expectation is O(|b_a|²a^{-3}). Taylor expansion of the central difference has O(a²) error on a fixed compact support; the deterministic spin sum error is O(|b_a|a^{-1}). Combine this with (2.1).

For compactly supported probes and a genuine SCT v_b=2(b·x)x−|x|²b on their neighborhood, ω_b=2b·x. Formula (6.2) identifies its correct scalar-primary source action. It does not say the left side tends to zero. The general Schwartz identity (6.2) remains valid for compact v, but a compact v cannot agree with a noncompact SCT on the full support of a general Schwartz function; that application requires a separately controlled probe truncation.

### A compatible actual stress residual

To avoid a half-edge shift in the following exact algebra, choose the centered-divergence convention for a putative symmetric stress candidate Q^a_{ij}(x):

$$
T_a(k)=\sum_xk_{ij}(ax)Q^a_{ij}(x),\qquad
(\delta^{sym}Q^a)_j(x)=
\frac12\sum_i[Q^a_{ij}(x+e_i)-Q^a_{ij}(x-e_i)].
$$

Define the two residual insertions

$$
\begin{aligned}
\mathcal R^{div}_a(v)
&=a^{-1}\sum_{x,j}v_j(ax)
[P_j(x)+(\delta^{sym}Q^a)_j(x)],\\
\mathcal R^{tr}_a(\omega)
&=\sum_x\omega(ax)[\operatorname{tr}Q^a(x)+\Delta W_x].
\end{aligned}
\tag{6.4}
$$

Then exact summation by parts yields

$$
\boxed{
\mathcal C_a(v)=
\sum_xQ^a_{ij}(x)
[D^{sym}_{i,a}v_j(ax)-\omega(ax)\delta_{ij}]
+\mathcal R^{div}_a(v)+\mathcal R^{tr}_a(\omega).
}
\tag{6.5}
$$

The candidate convention differs from the forward divergence in the first-batch ledger; a concrete forward-edge candidate would require the corresponding shifted testing and contact analysis, not an unestimated replacement.

For a quadratic genuine SCT, the central difference is exactly ∂_iv_j. Symmetry of Q and the conformal Killing equation make the first integrand vanish pointwise wherever the full difference stencil lies in the genuine SCT region. For a compact extension, it remains in the deformation-gluing region. The correct new trace input is therefore

$$
\langle\mathcal R^{tr}_a(\omega)F_a\rangle\longrightarrow0
\tag{6.6}
$$

together with the correctly normalized divergence residual and the actual signed gluing-stress estimate. The three are coupled conditions on the same Q. Merely setting \mathcal W to zero would erase the necessary field-weight contact.

For this separated gluing statement, choose compact probe support K and an open set U with K compactly contained in U, and require v=K_b on U. The exact central-difference claim applies at centers z whose neighboring points z±ae_i all lie in U. If the candidate Q^a at a center depends on spins within physical radius r_a, require a+r_a<dist(K,U^c) for small a. Only under this buffer does the nonzero gluing kernel pair exclusively with stresses whose full spin support avoids K. Merely locating the center of Q outside the source support is insufficient. These hypotheses make no infinite-cutoff limit or Schwartz truncation automatic.

### Why the trace equation by itself is easy and insufficient

The contact-only choice Q^a_{ij}=−(Δ/3)δ_{ij}W_x makes \mathcal R^{tr} exactly zero. All its separated stress-spin insertions vanish. It has no reason to satisfy the divergence residual, and (6.5) places the entire conformal source action into that remaining residual.

In a hypothetical mixed-insertion limit, this choice would give
G_{ij}(z;X)=−(Δ/3)δ_{ij}Σ_rδ(z−x_r)S_n(X).
Its trace has the desired primary contact, while its divergence is the derivative-delta term
−(Δ/3)Σ_r∂_jδ(z−x_r)S_n, rather than the canonical translation contact.
This is an actual lattice realization of the linked-contact warning in the first-batch [stress dipole note, §5](special-conformal-flux.md): a trace contact cannot be tuned independently of the divergence Ward structure.

## 7. Provenance, checks, and next use

All finite assertions above are derived here. The background source used for the already existing general signed-flip identity and continuum generator error is the native lattice Ward route at commit b8490728fd7e6368fde0f9ba0a750b19ee18b92c. The first-batch local notes [normalization audit](../msg/ward-normalization-audit.md), [geometric deformation](geometric-deformation.md), and [special-conformal flux](special-conformal-flux.md) were read completely. The original unit entry and both input documents were read completely. No other unit was modified.

The exact finite check in [weyl_contact.py](../check/weyl_contact.py) uses a seven-spin free star at e^{2β}=2, with rational probabilities. It independently verifies the flip-ratio and conditional formulas (including zero conditional fields), every distinct-site monomial response, the collision identity for overlapping linear probes, the actual noise tangent, the decorated-noise monomial and generating laws, and the nonzero degree-six Walsh coefficient. Seven additional two-step-ball evaluations verify the coefficients in (2.6). Output: [weyl_contact.json](../check/weyl_contact.json). These are algebraic checks at a convenient noncritical β; no finite check is offered as evidence for a critical exponent or a limiting stress estimate.

The exchange branch completed an independent proof review: [review-weyl-contact.md](review-weyl-contact.md). Its requested separation clarification was incorporated in §6: compact probe support, the full central-difference stencil, and the actual physical support of Q must leave a positive gluing gap. The review found no finite algebra, source collision, or normalization error.

The immediate useful target is now an actual Q^a for which both mixed residuals in (6.4) are small. W supplies the required local scalar contact with explicit microscopic mixing. Independent spin noise supplies a physical auxiliary realization of that contact, but it does not identify the response of the original nearest-neighbor model under a metric deformation. The first-batch geometric calibration and the present contact construction leave the same nontrivial remeshing/stress response to be proved.
