# Finite geometric auxiliary transport with the scalar conformal weight

Date: 2026-10-09 (Asia/Shanghai). Author: root / Lacia. Sixth batch. Complete FT1–FT29 passed the [nonauthor review](review-finite-conformal-transport.md) by /root/trace_conformal. The author read the complete review and incorporated its two scope clarifications: the uniform normalization bound for the quantitative Gaussian-factor error, and restriction of the proposed invariance condition to the conformal actions required by the problem. No matrix or finite-time estimate required correction.

## 0. Result and scope

This note integrates a genuine spatial transport of the original Ising auxiliary field. It is complementary to the fifth-batch Hamiltonian flow: that flow preserves the original law and becomes the identity on the macroscopic field; the present **linear** flow implements a finite geometric action, with its complete, generally nontrivial, Radon–Nikodym density retained.

For any fixed compact smooth vector field v, any fixed real candidate dimension Δ, and any bounded time interval, an explicit finite matrix L_(a,s) and a positive normalized density R_(a,s) satisfy the following estimate when b_a²a^(−3)≤C_0 uniformly:

\[
 \mu[e^{i\Phi_a(U_{s,\Delta}f)}]-\mu[e^{i\Phi_a(f)}]
 =e^{q_{a,s}(f)/2}\nu[(R_{a,s}-1)e^{iY_a(f)}]
 +O_f(|b_a|a^{-1/2}+b_a^2a^{-3}).
 \tag{FT1}
\]

Here μ is the prescribed critical free NN spin state, ν its exact auxiliary marginal, and U is the scalar test-density action of the actual continuum flow of v. The estimate needs no original moment hypothesis (M). The exact matrix and density constructions permit arbitrary fixed Δ; the stated uniform error uses the displayed normalization bound. The finite-flow source consistency and the full RN identity are proved below. In the conformal cases required by the original problem, the weighted expectation on the right is **not** shown to vanish; arbitrary compact diffeomorphisms are not asserted or sought to be symmetries of the field.

For b_a=c a^(3−Δ), 1/2<Δ<1, the error in FT1 tends to zero. A two-segment construction handles any finite-admissible SCT point tuple, even when its straight parameter path meets infinity. This removes a source-discretization and finite-domain issue. It does not supply the missing stress, Weyl, or connecting-region response, nor any part of the still unproved existence and normalization of the final field.

The compact NN stencil is the same new stencil developed independently in this batch's [trace manuscript](trace-conformal-response.md). That manuscript supplies its exact tensor commutator, trace correction, and infinitesimal Ward interpretation. The present new work is the finite-time stability estimate, the actual positive density, and the quantitative finite conformal source bridge.

## 1. Exact original-state lift and a finite NN generator

Keep β=βc, λ>6β fixed, and put

\[
 B=\lambda I+\beta N,\qquad C=B^{-1},\qquad
 \alpha=\lambda+6\beta,\qquad \rho=\lambda-6\beta>0.
 \tag{FT2}
\]

The already proved and source-audited auxiliary construction is

\[
 \phi=B\sigma+\zeta,\quad \zeta\sim N(0,B),\qquad
 \psi=C\phi=\sigma+\eta,\quad\eta\sim N(0,C),
 \tag{FT3}
\]

where η is independent of the original σ. In particular

\[
 Y_a(f)=b_a f_a^{\mathsf T}C\phi,\qquad
 q_a(f,g)=b_a^2 f_a^{\mathsf T}C g_a,\qquad f_a(x)=f(ax).
 \tag{FT4}
\]

No new infinite-volume state is chosen. The inverse is the infinite inverse kernel, with exponential decay, not a finite-window inverse.

For v in C_c^\infty(R³;R³) define

\[
 w_{a,i}(z)=v_i(z)-\frac{a^2}{24}\partial_i^2v_i(z),\qquad
 m_i(x)=\frac{w_{a,i}(a(x+e_i/2))}{2a},
 \tag{FT5}
\]
\[
 M_{x,x+e_i}=m_i(x),\quad M_{x+e_i,x}=-m_i(x),\quad
 \omega_a(x)=\frac23(M\mathbf1)_x.
 \tag{FT6}
\]

M is a real skew matrix. Its rows and columns, and the multiplier ω_a, are supported in a fixed physical compact collar. The exact finite sum obeys Σ_x ω_a(x)=0 by edge antisymmetry. Let D_a=diag(ω_a), κ=3/2−Δ, and

\[
 K_a=M_a-\kappa D_a,\qquad
 A_a=M_a+\kappa D_a=-K_a^{\mathsf T},\qquad
 L_{a,s}=e^{sK_a}.
 \tag{FT7}
\]

Choose a finite I_a containing all active rows and columns, and regard L as the identity outside I_a. Then

\[
 \det(L_{a,s}|_{I_a})=e^{s\operatorname{Tr}K_a}=1.
 \tag{FT8}
\]

The generator is not generally skew once κ is included. Its norm stability follows instead from the bounded symmetric multiplier:

\[
 \|e^{-sA_a}\|_{\ell^2\to\ell^2}
 \le e^{|\kappa|\,|s|\,\|\omega_a\|_\infty}.
 \tag{FT9}
\]

The O(a^(-1)) edge entries therefore cause no exponentially bad mesh dependence in this norm. The correction in FT5 is useful for the full trace estimate of the companion manuscript. The finite source theorem itself only needs the resulting second-order consistency.

## 2. Uniform smooth-source stability, with no microscopic chain rule

Extend all lattice operators to functions on R³ by the same physical shifts. In particular

\[
 (\mathcal M_a f)(z)
 =\sum_i\frac{
 w_{a,i}(z+ae_i/2)f(z+ae_i)
 -w_{a,i}(z-ae_i/2)f(z-ae_i)}{2a}.
 \tag{FT10}
\]

This extension restricts exactly to the matrix M on each coset z+aZ³. It is skew-adjoint on L²(R³), by change of variable in each shifted integral. Extend D_a by

\[
 \varpi_a(z)=\frac1{3a}\sum_i
 [w_{a,i}(z+ae_i/2)-w_{a,i}(z-ae_i/2)].
\]

For ω=(div v)/3, Taylor's theorem, with integral remainders on each fixed Schwartz seminorm, gives

\[
 \mathcal M_af
 =v\cdot\nabla f+\frac12(\operatorname{div}v)f
   +O_{\mathcal S}(a^2),\qquad
 \varpi_a=\omega+O_{\mathcal S}(a^4).
 \tag{FT11}
\]

The second formula follows from
[w(z+a/2)−w(z−a/2)]/a
=∂w+a²∂³w/24+O(a⁴), and the explicit subtraction in FT5. Thus, for
\[
 \mathcal A_\Delta=v\cdot\nabla+(3-\Delta)\omega,
\]
\[
 \mathcal A_a:=\mathcal M_a+\kappa\varpi_a
 =\mathcal A_\Delta+O_{\mathcal S}(a^2).
 \tag{FT12}
\]

All remainders here are linear operators bounded from a fixed higher Schwartz seminorm to the displayed one, uniformly for 0<a≤1. Nothing in FT11 is a Taylor expansion of σ, φ, or tanh φ.

For completeness, exponentiation preserves these uniform seminorm controls. Let
\[
 \|f\|_{m,\ell}^2
 =\sum_{|\gamma|\le\ell,\ |\alpha|\le m}
 \|z^\gamma\partial^\alpha f\|_2^2 .
\]
The edge formula implies uniformly
\[
 \|\mathcal M_a(w)f\|_{H^j}\le C_{j,w}\|f\|_{H^{j+1}}.
\]
In [∂^α,\mathcal M_a], every term has at least one derivative on a coefficient and at most |α| derivatives left on f after this first-order estimate. Also [z_j,\mathcal M_a] is an order-zero shift operator with compactly supported smooth coefficients: the displacement a cancels its denominator. Iterating the commutators yields
\[
 \sum_{\alpha,\gamma}
 \|[z^\gamma\partial^\alpha,\mathcal A_a]f\|_2^2
 \le C_{m,\ell,v,\Delta}\|f\|_{m,\ell}^2 .
 \tag{FT13}
\]
Compact coefficient support pays any polynomial weights in these commutators. The multiplier κvarpi_a and its derivatives are uniformly bounded.

Taking the real part of the energy identity for ∂_sF=−\mathcal A_aF, the skew term drops. The multiplier and FT13 give
\[
 \|e^{-s\mathcal A_a}f\|_{m,\ell}
 \le C_{T,m,\ell,v,\Delta}\|f\|_{m,\ell},
 \qquad |s|\le T,\quad 0<a\le1.
 \tag{FT14}
\]
One can first use smooth compact functions and then complete; for each fixed a the shift operator is bounded on each weighted Sobolev space. Sobolev embedding, with two additional derivatives in dimension three, transfers FT14 to the Schwartz topology.

Let F_s be the complete continuum flow of v. Since v is compact and smooth, F_s is a smooth diffeomorphism equal to the identity outside a fixed compact set, uniformly for bounded s. The exact continuum propagator is
\[
 (U_{s,\Delta}f)(z)
 =J_{F_{-s}}(z)^{\,1-\Delta/3}f(F_{-s}z)
 =e^{-s\mathcal A_\Delta}f(z).
 \tag{FT15}
\]
It too is uniformly continuous on Schwartz space. Duhamel's identity and FT12–FT14 now prove
\[
 e^{-s\mathcal A_a}f-U_{s,\Delta}f
 =-\int_0^s e^{-(s-r)\mathcal A_a}
   (\mathcal A_a-\mathcal A_\Delta)U_{r,\Delta}f\,dr
 =O_{\mathcal S,T}(a^2).
 \tag{FT16}
\]
The same estimate holds after one s derivative. Negative s follows by the oriented integral or reversing the generator. This supplies a uniform finite-time estimate, not only a formal expansion at zero.

## 3. Conjugating to the physical field costs only a² on a slow source

The extended inverse \mathcal C_a is the convergent shift Neumann series, and
\[
 \mathcal B_a=\alpha I+\beta a^2\Delta_a,\qquad
 \mathcal C_a=\alpha^{-1}I+O_{\mathcal S}(a^2).
 \tag{FT17}
\]
Weighted translations in the Neumann series grow polynomially in the path length, while (6β/λ)^n decays geometrically. This proves uniform continuity on every required Schwartz seminorm and justifies FT17.

Define the exact source operator
\[
 P_{a,s}=B L_{a,s}^{\mathsf T}C
        =B e^{-sA_a}C.
 \tag{FT18}
\]
Its smooth extension is \mathcal B_a e^{-s\mathcal A_a}\mathcal C_a. FT14–FT17 imply, uniformly on |s|≤T,
\[
 \boxed{\quad
 P_{a,s}f_a=(U_{s,\Delta}f)_a+a^2(g_{a,s})_a,
 \quad g_{a,s}\text{ uniformly Schwartz}.
 \quad}
 \tag{FT19}
\]
The derivative ∂_sg_(a,s) is uniformly Schwartz as well. The B and C factors are essential: dropping them before this estimate changes the exact source.

The original signed-source Gaussian domination, in the same normalization as the earlier [Gaussian loop bridge](gaussian-loop-bridge.md), gives for any uniformly Schwartz g and any fixed finite p
\[
 \|b_a\sigma(g_a)\|_p\le C_{p,g}|b_a|a^{-5/2}.
\]
The lattice inverse-Laplacian energy is O(a^(-5)); this already proved estimate uses only the original state and the ordinary infrared bound. Consequently
\[
 \boxed{\quad
 \|\Phi_a(P_{a,s}f)-\Phi_a(U_{s,\Delta}f)\|_p
 \le C_{p,T,f}|b_a|a^{-1/2}.
 \quad}
 \tag{FT20}
\]
Here and below Φ_a(Pf) abbreviates b_a σ(P f_a), so no interpolation choice is hidden. At the target exponent the bound is O(a^(5/2−Δ)). It also holds with the supremum over |s|≤T inside Lp: the error is zero at s=0, and the derivative version of FT19 can be integrated using Minkowski.

The actual continuous auxiliary path \phi_s=L_(a,s)\phi satisfies
\[
 Y_a(f;\phi_s)
 =b_a\psi^{\mathsf T}P_{a,s}f_a
 =\Phi_a(P_{a,s}f)+b_a\eta(P_{a,s}f_a).
\]
Uniform Schwartz sampled ℓ² bounds and C≤ρ^(-1)I give
\[
 \boxed{\quad
 \left\|\sup_{|s|\le T}
 |Y_a(f;\phi_s)-\Phi_a(U_{s,\Delta}f)|\right\|_p
 \le C_{p,T,f}|b_a|a^{-3/2}.
 \quad}
 \tag{FT21}
\]
For the Gaussian supremum use its value at zero and integrate its derivative; both source families have ℓ² norm O(a^(-3/2)). The original Gaussian η is independent of σ throughout this calculation. This does **not** claim a new independent Gaussian decomposition after sampling fresh spins from the changed endpoint law.

Every fixed finite collection of tests and times has the corresponding joint characteristic comparison, with no M. Under M, uniform continuity of original field moments on Schwartz space and Hölder give arbitrary fixed polynomial comparisons. No arbitrary-order original moment bound is inferred from FT21.

## 4. The exact positive finite density in the prescribed infinite state

The finite conditional action, proved in the previous [auxiliary-flow manuscript](auxiliary-chain-response.md), §4, is
\[
 S_I(z)=\frac12z^{\mathsf T}C_{II}z
 +(c^{\rm out})^{\mathsf T}z-\sum_{x\in I}\log(2\cosh z_x),
 \qquad
 c_x^{\rm out}=\sum_{y\notin I}C_{xy}\phi_y.
 \tag{FT22}
\]
The conditional law is proportional to e^(−S_I(z))dz. Exponential locality makes the outside sum legitimate; C_II is the restriction of the infinite inverse. The prior proof derives this density by cylinder integration by parts and disintegration, so no formal infinite product action is used.

Since L fixes the outside, FT8 and finite change of variables give
\[
 \boxed{\quad
 R_{a,s}(\phi)
 =\exp\{S_I(\phi_I)-S_I((L_{a,-s}\phi)_I)\},
 \qquad
 E_\nu[R_{a,s}\mid\phi_{I^c}]=1 .
 \quad}
 \tag{FT23}
\]
It is the RN density of (L_(a,s))_*ν with respect to ν. This definition is independent of enlarging I beyond all active rows and columns: the added action terms cancel, including their linear cross terms. It retains the complete log-cosh potential, the outside coefficient and all quadratic terms.

For bounded measurable F,
\[
 E_\nu[R_{a,s}F(\phi)]=E_\nu[F(L_{a,s}\phi)].
 \tag{FT24}
\]
There is no claim that R=1, that R tends to one in TV, or that a norm of R above L¹ stays bounded with the mesh. Such a bound is not used.

Apply FT24 to e^(iY_a(f)). Conditioning on the original σ in FT3 gives the exact formula
\[
 \boxed{\quad
 E_\nu[R_{a,s}e^{iY_a(f)}]
 =e^{-q_{a,s}(f)/2}\,
   E_\mu[e^{i\Phi_a(P_{a,s}f)}],
 \quad
 q_{a,s}(f)=b_a^2(P_{a,s}f_a)^{\mathsf T}C(P_{a,s}f_a).
 \quad}
 \tag{FT25}
\]
In particular 0≤q_(a,s)(f)≤C_(T,f)b_a²a^(-3), and
|q_(a,s)(f)−q_a(f,f)|≤C_(T,f)b_a²a^(-3).

Subtract the s=0 formula in FT25 and multiply by e^(q_(a,s)/2):
\[
 \begin{aligned}
 \mu[e^{i\Phi_a(P_{a,s}f)}]-\mu[e^{i\Phi_a(f)}]
 ={}&e^{q_{a,s}/2}\nu[(R_{a,s}-1)e^{iY_a(f)}]\\
 &+\big(e^{(q_{a,s}-q_a)/2}-1\big)
        \mu[e^{i\Phi_a(f)}].
 \end{aligned}
 \tag{FT26}
\]
When b_a²a^(-3) is bounded, the last term is O(b_a²a^(-3)). FT20 and |e^(iu)−e^(iv)|≤|u−v| prove FT1. No multiplication of a merely small Gaussian field difference by R is attempted.

At fixed a, all finite source derivatives can instead be taken using the exact Gaussian normal polynomial with covariance
q_(a,s)(f_r,f_t)=b_a²(Pf_r)^T C(Pf_t).
This gives
\[
 E_\nu[R_{a,s}\mathscr H_{q_{a,s}}
            (Y_a(f_1),\ldots,Y_a(f_n))]
 =E_\mu\prod_r\Phi_a(P_{a,s}f_r).
 \tag{FT27}
\]
The products on the right approach the corresponding U-transformed products with error O(a²) under M, by FT19 and the original seminorm moment bound. This is a polynomial identity with a specified subtraction; it is not an assertion that the transformed auxiliary marginal is Gaussian.

## 5. Every finite-admissible SCT tuple has a safe finite construction

Write K_b(x)=(x−|x|²b)/(1−2b·x+|b|²|x|²). The group law K_bK_c=K_(b+c) is an exact rational identity. For fixed nonzero x, the only singular parameter is
b=I(x)=x/|x|²; x=0 has no finite singular parameter.

Let x_1,...,x_n be distinct finite points and suppose K_bx_j are finite. Both parameter endpoints 0,b avoid the finite set P={I(x_j):x_j≠0}. Choose c so that neither closed segment [0,c] nor [c,b] meets P. Such c exists: the forbidden choices are a finite union of rays or line segments, which cannot cover R³. Hence
\[
 K_b=K_{b-c}K_c
 \tag{FT28}
\]
has two autonomous SCT stages whose trajectories at every x_j stay finite. The finitely many trajectories are compact. By continuity, there are disjoint sufficiently small compact neighborhoods of the x_j whose entire two-stage trajectories stay in fixed compact sets and uniformly away from the respective poles.

For each stage multiply its polynomial SCT vector field by a compact smooth cutoff equal to one on an open neighborhood of that stage's trajectory set. Its actual continuum flow agrees with that SCT stage throughout those neighborhoods, including all local Jacobians. FT15 then supplies exactly the scalar factor
J_(K^-1)^(1−Δ/3)=Ω_(K^-1)^(3−Δ).

Apply the matrix construction to the two cutoff fields. More generally, for a finite list of desired point flows F_1,...,F_r, use auxiliary product L_1...L_r, so its transpose gives the **source-ordered** product P_r...P_1. Uniform Schwartz bounds and FT19 give the same O(a²) source error for that fixed product and the continuum action U_(F_r)...U_(F_1). The order is specified because source transposition reverses auxiliary products; no false time-dependent generator commutation is used. The positive density is defined by the same finite change of variables for the full product, still with determinant one.

Thus FT1 has a concrete finite auxiliary realization for every allowed SCT point tuple on sufficiently small test neighborhoods, including tuples for which the straight K_(tb) path crosses infinity. This alone does not establish a kernel limit or its covariance.

The conditional finite-domain completion from conformal generators to inversion and all Möbius maps was already supplied by unit 3.3.5, [ward-bridge.md §5.4](https://github.com/TheorySwampland/ising-model/blob/b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md). The elementary two-segment SCT parameter construction here is an implementation for the new finite matrices, not a claim of a new general theorem that local conformal generators suffice.

## 6. The unclosed physical estimate and the role of the companion trace calculation

For the explicit positive density above, restrict now to a vector field or fixed finite product whose continuum action on the relevant probe trajectory neighborhoods agrees with a specified allowed similarity or SCT, as in §5. Only in these conformal cases is the following a remaining target response:
\[
 \boxed{\qquad
 \nu[(R_{a,s}-1)e^{iY_a(f)}]\longrightarrow0 .
 \qquad}
 \tag{FT29}
\]
FT29 is open in those conformal cases, even though the deterministic source transport has been paid. For target normalization, FT1 makes its vanishing equivalent to the corresponding finite transformed characteristic difference. For a general compact vector field v, FT1 is instead an exact response comparison with a controlled error; uncorrected invariance under such a general diffeomorphism is not a requirement of the CFT problem and is not proposed as a missing theorem. Its Ward equation includes the stress insertion displayed in the companion manuscript.

At s=0,
\[
 \left.\partial_s R_{a,s}\right|_0
 =\nabla S_I(\phi_I)\cdot(K_a\phi)_I
\]
because TrK=0. It contains both the commutator tensor score from M and the scalar score from −κD. The companion trace manuscript identifies those scores, their Gaussian contacts and their connection to the same actual Q⁰. Neither the scalar trace nor the complete log-cosh variation is discarded here. A pointwise-in-s vanishing infinitesimal estimate alone would also require a justified integration bound before proving FT29.

Two failed shortcuts are now explicit. Preserving the entire auxiliary action by replacing Kφ with a Hamiltonian score velocity gives the already proved macroscopically trivial path, not FT15. Conversely, replacing the exact positive density FT23 by one simply because the mesh transport is accurate would assume the desired invariance. Likewise, sampling conditional spins at Lφ does not allow reuse of the original independent Gaussian noise identity at that new endpoint without a separate weighted estimate.

The candidate Δ remains arbitrary in the construction; the method does not choose a critical exponent. The original fixed pure-power moment premise, full real-mesh existence and uniqueness, nonzero non-Gaussianity, all OS requirements, smooth separated kernels, canonical contacts, same nonzero stress amplitude and SCT connecting-region response remain open.

## 7. Sources, verification and handoff

The full owned ENTRY, input/problem.md and input/README.md were read at the sixth-batch baseline b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9. All 133 owned baseline files matched their remote blobs before work. Other units remain read-only.

Direct adopted inputs are the previous Gaussian-loop bridge G1–G5 and G10–G14, the previous auxiliary-flow conditional density AC20, and their already completed independent reviews. Those results themselves attribute the exact HS lift to the fully read peer 3.3.5 auxiliary-field and auxiliary-ward manuscripts. No new theorem from the screened peer batch-23 report or from an unrelated Gaussian observation channel is used.

The new general NN stencil and exact trace bookkeeping are shared input from /root/trace_conformal's present manuscript. FT13–FT21, FT23–FT27 and the finite composition construction are proved in this note. Root freshly read peer ward-bridge §5.4 only at the pinned baseline, blob 012ba182ac3aca7fd27f89137657ab0c60225f9a, to keep prior finite-domain attribution accurate; this is not a new full audit of that entire peer manuscript.

The relevant new verification risk is uniform finite-time stability and source/density ordering, so the requested nonauthor review should reconstruct the weighted Sobolev commutator estimate, the transpose in FT18, the determinant/outside action in FT23, Gaussian source covariance in FT25, and source-product order in §5. No finite numerical trajectory or repeated old checker can establish those uniform estimates.

