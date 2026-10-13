# Complete finite-probe likelihood and the paid quadratic response of dense original remeshing

Candidate ORR-v1. Unit Ising 3.3.1. Sole author: `/root/plane_core_successor`. Formed on 2026-10-13 UTC. Independent review pending; no new independent vote is recorded here.

## 0. Exact increment over the sources and its boundary

The critical free nearest-neighbor Ising law is kept throughout. The block-remeshing field difference, including its extra mesh gain, is already proved in unit 3.3.10's **dense-remeshing** DR11–DR16. The Gaussian representation of projected signed scores and separation of their first Gaussian component are already in the base unit's **projected-ward-score**, (3)–(8). Neither method is claimed as new.

This note combines those inputs for a different complete object: the positive Radon–Nikodym density of one simultaneous, possibly positive-density, block permutation. It proves a two-way chi-square bound for its actual finite Gaussian-observed field law, and pays the nonlinear part of that complete observed density after division by a squared mesh. There is no smallness assumption on the microscopic action change, its full density, or the number of permuted blocks. This is an actual original-model signed-response estimate, not a sufficient criterion containing an unproved error hypothesis.

For fixed block side, fixed finite probes, fixed noise, and the prescribed candidate normalization, the observed density minus one has norm O(a^(5/2−Delta)); its part above first Gaussian order has norm O(a^(5−2Delta)). Consequently the latter, even divided by a², vanishes. Its remaining first Gaussian component divided by a² is **not** proved to vanish or even to have a uniform norm bound. The a² is a comparison with the normalization that occurs in the actual plaquette Ward construction; the full simultaneous permutation is not identified with that Ward generator or with a stress insertion.

Thus this note does not settle the original rotation, special-conformal, stress-matching, field-existence or non-Gaussianity questions. A finite microscopic block displacement still tends to the identity in physical space. It is not a fixed macroscopic conformal map.

## 1. Original probability law and its complete finite density

Let mu be the specified infinite-volume free state at beta_c on Z³. Write E for the unoriented nearest-neighbor edges, once each. For each 0<a<=1 choose finitely many disjoint lattice cubes of side at most M_a, where M_a>=2 is an integer and a M_a<=1. Let pi_a permute vertices separately inside these cubes and fix the complement. The number and positions of cubes are arbitrary. Set

\[
(T_\pi\sigma)_x=\sigma_{\pi^{-1}x},\qquad
\nu_\pi=(T_\pi)_*\mu,\qquad E_\pi=\{\{\pi x,\pi y\}:\{x,y\}\in E\}.
\tag{ORR1}
\]

Only finitely many edges change. The exact density, with its complete normalization already included, is

\[
r_\pi(\sigma)=\frac{d\nu_\pi}{d\mu}(\sigma)
=\exp B_\pi(\sigma),\quad
B_\pi=\beta_c\left[
\sum_{e\in E_\pi\setminus E}\sigma_e-
\sum_{e\in E\setminus E_\pi}\sigma_e\right],\quad
\mu r_\pi=1.
\tag{ORR2}
\]

Here sigma_e is the product of its two endpoint spins. At each fixed a, a sufficiently large free box contains the support of pi and all changed edges. Permutation of its spins is a bijection and preserves its partition sum, proving ORR2 and the change-of-variables identity there. Taking the free thermodynamic limit, with that finite permutation fixed, passes the identity for cylinder functions because r_pi is a bounded local function. A monotone-class argument then gives the identity for every bounded measurable spin observable in the prescribed infinite state. No uniform bound on r_pi as a decreases is inferred or used. This argument is the already established finite-permutation identity, reproduced to fix its direction; it does not depend on the separate PRC review.

Fix an integer m>=1 and real Schwartz functions f_1,...,f_m. Repeated or linearly dependent probes are allowed. Keep the original definition

\[
\Phi_a(f)=b_a\sum_x f(ax)\sigma_x,\qquad
X_a=(\Phi_a(f_i))_{i=1}^m,\qquad
D_a=X_a\circ T_{\pi_a}-X_a.
\tag{ORR3}
\]

At fixed a these sums converge absolutely for every configuration. Initially b_a is any real scalar. Its later specialization to c a^(3−Delta) is a definition, not a premise that the corresponding field has a limit, a nonzero variance, or bounded moments.

Let G be a standard m-dimensional Gaussian independent of the original spins. For eta>0 set Z_a=X_a+eta G, and let P_a,Q_a be the laws of X_a+eta G and X_a+D_a+eta G, respectively. The same independent observation kernel is used at both endpoints. Their strictly positive Lebesgue densities are

\[
p_a(z)=\mu\varphi_\eta(z-X_a),\qquad
p_a^\pi(z)=\mu\varphi_\eta(z-X_a-D_a),\qquad
R_a(z)=p_a^\pi(z)/p_a(z).
\tag{ORR4}
\]

In particular this is the complete law on the m observation coordinates, not a truncation in polynomial degree. The exact original microscopic density obeys

\[
R_a(Z_a)=\mathbb E_{\mu\otimes\gamma_m}[r_{\pi_a}(\sigma)\mid Z_a].
\tag{ORR5}
\]

Indeed integrating either side against a bounded function of Z gives the same pushforward expectation by ORR2. The Gaussian noise does not replace the original spins or their exterior law.

## 2. The already paid original source bound, in its needed exponential form

For a real Schwartz function f put q_8(f)=sup_z (1+|z|)^8 |grad f(z)|. Reindexing the original spin sum gives

\[
D_a(f)=b_a\sum_x j_f(x)\sigma_x,\qquad
j_f(x)=f(a\pi_a x)-f(ax),\qquad
\sum_{x\in B}j_f(x)=0
\quad\hbox{for each permuted cube }B.
\tag{ORR6}
\]

The critical-state input is precisely the signed-source Gaussian domination in **series-decoration** SD4–SD8 and its full review: for each real finite source j,

\[
\mu e^{t\sigma\cdot j}\le
\exp\{t^2\mathfrak E(j)/(2\beta_c)\},\qquad
\mathfrak E(j)=\int_{[-\pi,\pi]^3}
\frac{|\widehat j(k)|^2}{2\sum_l(1-\cos k_l)}\frac{dk}{(2\pi)^3}.
\tag{ORR7}
\]

Only the finite **zero-total-charge** case is needed here. In the cited derivation classical gradient Gaussian domination on even tori is passed to the specified critical free state using critical Gibbs-state uniqueness. There is no numerical value of beta_c, anomalous infrared improvement, or new-state Gaussian domination in this use. The broader compensation argument in SD is not needed for ORR6.

The cube Poincare and source estimates of **dense-remeshing** DR13–DR15 give

\[
\mathfrak E(j_f)\le C M_a^2\|j_f\|_2^2
\le C M_a^4 a^{-1}q_8(f)^2.
\tag{ORR8}
\]

To recall exactly the extra gain: subtract the average of a finite test h in each cube, apply its internal-edge Poincare inequality, and sum the disjoint internal edge budgets. The dual Dirichlet formula then gives the first inequality. The physical displacement is at most sqrt(3) a M_a; the mean-value theorem with comparable Schwartz weights gives |j_f(x)|<=C a M_a q_8(f)(1+|ax|)^(-8). Squaring and summing the integrable weight over the entire lattice gives the second inequality. Thus neither the number of cubes nor an exterior volume enters the constant. A bound on displacement without this cube decomposition is not the stated hypothesis.

Apply this to each real linear combination of the fixed probes. There is a fixed C_beta such that, with

\[
V_a=C_\beta b_a^2M_a^4a^{-1}\sum_{i=1}^m q_8(f_i)^2,
\qquad
\mathbb E e^{u\cdot D_a}\le e^{V_a|u|^2/2}\quad(u\in\mathbb R^m).
\tag{ORR9}
\]

This joint exponential bound follows by q_8(sum_i u_i f_i)<=|u|(sum_i q_8(f_i)^2)^(1/2) and ORR7. It is stronger than invoking DR's fixed-p consequence without control of its p dependence. V_a=0 forces D_a=0 almost surely; all conclusions below are then exact with zero error.

## 3. Exact projected likelihood and its quadratic remainder

In this section write X,D,V,Z for the objects above and suppose V>0. Gaussian translation gives, without any independence between X and D,

\[
L(\sigma,G)=\exp\{G\cdot D/\eta-|D|^2/(2\eta^2)\},\qquad
R(Z)=\mathbb E[L\mid Z].
\tag{ORR10}
\]

For example, multiply by p(z), condition on the latent spins given Z=z, and use phi_eta(z-X-D)/phi_eta(z-X)=L at G=(z-X)/eta. This proves ORR10 directly. The equality with ORR5 is an equality after projection; r_pi and L are not claimed equal as random variables.

Define the actual first Gaussian component and the remaining observed density by

\[
A(Z)=\mathbb E[G\cdot D/\eta\mid Z],\qquad
E(Z)=R(Z)-1-A(Z)
=\mathbb E[L-1-G\cdot D/\eta\mid Z].
\tag{ORR11}
\]

The letter E here denotes a scalar remainder and is unrelated to the lattice edge set in Section 1. Before conditioning on Z, exact Gaussian integration at a fixed D gives, for t=|D|²/eta²,

\[
\mathbb E_G(L-1)^2=e^t-1,\quad
\mathbb E_G\big(L-1-G\cdot D/\eta\big)^2=e^t-1-t,\quad
\mathbb E_G\left[(G\cdot D/\eta)(L-1-G\cdot D/\eta)\right]=0.
\tag{ORR12}
\]

Indeed E_G L=1, E_G L²=e^t, E_G[(G dot D/eta)L]=t and E_G(G dot D/eta)²=t. These are finite Gaussian integrals, evaluated by completing the square, with no computational verification. Orthogonality need not survive conditional projection; the following bounds only use conditional Jensen.

Set q=V/eta². A second independent standard Gaussian H and ORR9 imply

\[
\mathbb E e^{s|D|^2}
=\mathbb E_H\mathbb E e^{\sqrt{2s}H\cdot D}
\le\mathbb E_H e^{sV|H|^2}
=(1-2sV)^{-m/2},\qquad 0\le 2sV<1.
\tag{ORR13}
\]

Tonelli justifies the order since the integrand is positive. For q<=1/8 let W=|D|²/V. Then E exp(W/4)<=2^(m/2), and

\[
e^{qW}-1-qW\le\tfrac12q^2W^2e^{qW}
\le128q^2e^{W/4}.
\tag{ORR14}
\]

For the last inequality use q<=1/8 and W² exp(−W/8)<=256 for W>=0. This explicitly controls the quadratic remainder; subtracting an unknown first moment from an upper bound on a moment-generating function would not have justified it.

Conditional Jensen, ORR12–ORR14 and the covariance consequence E|D|²<=mV now prove

\[
\boxed{\quad
\|R-1\|_{L^2(P)}^2\le(1-2q)^{-m/2}-1\le C_m q,
\quad \|A\|_{L^2(P)}^2\le m q,
\quad \|E\|_{L^2(P)}\le C_m q,
\qquad q\le1/8 .\quad}
\tag{ORR15}
\]

Constants depend only on m in this displayed reduction. The covariance consequence follows from the second derivative at zero of the directional bound in ORR9; its exponential tails justify that derivative. It is not a coefficientwise comparison at arbitrary higher order.

## 4. Two directions and actual signed tests

The reverse comparison uses the same latent sigma with base vector X'=X+D and reverse displacement D'=-D. The generic Gaussian argument requires no special property of the base vector. ORR9 holds for D' with the same V, so it also proves

\[
\chi^2(Q\Vert P)+\chi^2(P\Vert Q)\le C_m q,
\qquad
D_{\rm KL}(Q\Vert P)+D_{\rm KL}(P\Vert Q)\le C_m q.
\tag{ORR16}
\]

The KL inequalities use D_KL<=chi² in each direction. This proof does not move the original Gaussian-domination inequality to the inhomogeneous state nu_pi; it uses the two endpoints of the one original coupling. Each likelihood is complete for its stated finite observation law.

For every measurable F with finite L²(P) norm, the actual signed insertion obeys

\[
\left|\mathbb E[(r_\pi-1)F(Z)]
-\mathbb E[(G\cdot D/\eta)F(Z)]\right|
\le C_m q\,\|F\|_{L^2(P)}.
\tag{ORR17}
\]

All expectations use the original mu and independent observation noise. ORR15 gives integrability of the changed expectation by Cauchy–Schwarz, so the assertion for unbounded L² tests follows by truncation from the bounded identity. For smooth F with bounded first derivatives, the first Gaussian term is exactly E[D dot grad F(X+eta G)] by conditional Gaussian integration by parts. Thus ORR17 pays a nonlinear remainder of the actual signed field response, not just a difference of formal Hamiltonians. It does not say this first response vanishes.

## 5. The prescribed normalization and the unclosed first term

Now set b_a=c a^(3−Delta), c>0, 1/2<Delta<1; hold the probe list and eta>0 fixed. The theorem needs no existence, variance, covariance-convergence or moment hypothesis at this normalization. The paid parameter is

\[
q_a=C_{\beta,c,\mathbf f,\eta}M_a^4a^{5-2\Delta}.
\tag{ORR18}
\]

For any family satisfying M_a^4 a^(3−2Delta)->0, the small-q condition holds eventually, and ORR15 gives simultaneously

\[
\left\|\frac{R_a-1}{a}\right\|_{L^2(P_a)}
\le C M_a^2a^{3/2-\Delta}\longrightarrow0,
\qquad
\left\|\frac{R_a-1-A_a}{a^2}\right\|_{L^2(P_a)}
\le C M_a^4a^{3-2\Delta}\longrightarrow0.
\tag{ORR19}
\]

In particular fixed block side gives both conclusions throughout the requested exponent interval. The second estimate is uniform over all F_a with L²(P_a) norm at most one in ORR17 after division by a². It includes tests depending on a; it is not merely pointwise convergence of characteristic functions.

The remaining estimate provided here is only

\[
\left\|\frac{A_a}{a^2}\right\|_{L^2(P_a)}
\le C M_a^2a^{1/2-\Delta}.
\tag{ORR20}
\]

Even for fixed M this upper bound does not give boundedness or vanishing in the target interval. A divergent upper bound is not a lower bound or a field obstruction. The actual original conditional first response remains to be estimated; changing its notation does not pay it.

The Gaussian algebra, including ORR15–ORR17, holds for any eta>0 with q<=1/8, even if eta depends on a. No limit with vanishing noise is claimed without the corresponding displayed q and scaled-q conditions. The primary conclusions ORR18–ORR20 fix a positive noise level; they do not hide a response by sending noise to infinity. Nor are constants uniform in a growing probe dimension.

## 6. Concrete density-scale distinction and exact nonconclusions

Apply the theorem to the disjoint plaquette cycles on anchors 4Z³ in a fixed physical box from DR17. They fit disjoint side-two cubes, so M=2. Their number is of order a^(-3). The prior, completely read DR6–DR9/DR18 theorem gives full-spin total variation tending to one for those actual laws. ORR15–ORR16 instead give, for every fixed finite smooth noisy probe list,

\[
\chi^2(Q_a\Vert P_a)+\chi^2(P_a\Vert Q_a)
\le C a^{5-2\Delta}\longrightarrow0.
\tag{ORR21}
\]

The full-law separation is old DR credit; it is not reported as a new consequence of the separate PRC manuscript. The new assertion concerns the complete observed likelihood and its a²-scaled quadratic remainder. It does not bound an unobserved external spin record, a growing list of microscopic observations, or raw spin-density norms.

In particular ORR19 has not identified

\[
a^{-2}(r_{\pi_a}-1)
\quad\hbox{with}\quad
(2a^2)^{-1}\sum_x h_x(r_{\pi_x}-r_{\pi_x^{-1}}),
\tag{ORR22}
\]

the latter being the signed local-cycle sum in the existing **exchange-stress** construction. A complete simultaneous positive density contains all cross-block nonlinear factors; no identity deleting them before observation has been used. Nor has the first response A_a been matched to a single normalized stress tensor. The prior base projected-Ward note controls the analogous Gaussian remainder for its already specified local score by a different microscopic cancellation; its Ward identification is not transferred to ORR22's left side.

The existing **finite-conformal-transport** pays finite auxiliary source transport but explicitly leaves FT29's original signed conformal response open. The existing **retained-transport-response** pays scalar-leg replacement and real odd-cycle collisions, leaving its stress matching open. Neither is an operative premise of this theorem; both were read completely with their complete reviews to distinguish the missing quantity. The own-unit **gaussian-observation-transport** concerns coordinatewise readouts and their posterior diffusion; its pure-field posterior argument is not used for the dense smooth probes here.

All original O1–O5 remain OPEN, including the true macroscopic rotation/SCT response and all fixed-power full-real scaling-limit requirements. The only new candidate registered here is the explicitly bounded finite-probe signed density result ORR10–ORR21 on the actual original coupling, with the already proved source estimates ORR7–ORR9 credited to their sources.

## 7. Source and review record

The direct source bodies and their exact identities are preserved in `sources/` and `remote/`, pinned to remote main `35f87d3788a8f96c278efccab56869ddf112e7c2`. The individual reading ledger distinguishes complete new reads, comparison-only sources, classical primary ancestry and the old PRC chain. No source checker, simulation, CAS, mathematical program, helper, or Git CLI was executed. The displayed derivations were done by hand; programs were limited to self-written text/JSON/byte/hash administration.

Operative adopted input: **series-decoration** SD4–SD8 plus the stated Dirichlet variational formula; **dense-remeshing** DR13–DR15. The complete reviews were actually read, including their contribution exclusions. The microscopic-separation example additionally cites old DR6–DR9/DR18. Gaussian translation, elementary Gaussian integration, conditional Jensen, and the explicit exponential remainder estimate are reconstructed above; no historical-priority claim is made for these general identities. The base projected-Ward mechanism is explicitly prior credit.

Root supplied the O5 research target, ordering and preservation requirements, not formulas or repairs. No potential reviewer received this candidate's unfrozen mathematics. The first saved draft preceded receipt of the separate PRC review. That review was then actually received and accepted in its own frozen chain; ORR makes no mathematical use of that review. This sole-author self-check supplies zero independent review votes and supplies no new votes for any ancestor.
