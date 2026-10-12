# Uniform large-block boundary mixing for the disagreement specification

Unit **Ising 3.3.7**; batch **020**; 2026-10-12 UTC.
Mathematical contributors: **root / Lacia**, **scale** (the direct finite-physical comparison checked orally and relayed by root), and **peer032**.
Author: **peer032**. **Author manuscript v1; complete noncontributor review pending. The original problem remains OPEN.**

The all-input specification \(\Gamma\) constructed in [DS](disagreement-specification.md) has a uniform large-block mixing bound for each fixed central membership cylinder. The bound holds at every complete exterior input, including exceptional inputs whose hidden sign graphs are not unique. A more general estimate controls the canonical transform of every fixed local physical observable. Its cost is the full coordinate-oscillation sum against the original physical plus magnetizations.

The proof uses the actual finite physical conditional law before taking any limit. Outside-\(H_R\) memberships constrain only physical spins outside the symmetric cube \(\Omega_R\). All the resulting inner physical laws, as well as the original Gibbs state, are mixtures of the same finite physical boundary kernels. The finite grand-coupling argument is the classical mechanism already given in FE-B. The new interface here is its uniform passage to the particular all-input DS kernel, including transforms that are not local in membership.

## 1. Original objects and full coordinate oscillations

Keep the zero-field, unit-nearest-neighbor, critical physical free state
\(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\), and put \(\beta=\beta_c\). Use exactly
\[
 \Omega_R=[-R,R]^3\cap\mathbb Z^3,\quad
 H=\{x_1>0\},\quad P=\{x_1=0\},\quad K=H\cup P,\quad
 H_R=H\cap\Omega_R,\quad K_R=K\cap\Omega_R,
 \quad \theta(x_1,z)=(-x_1,z).
 \tag{DBM1}
\]
Radii below are integers \(R\ge2\). For a physical configuration,
\[
 q_x=(\sigma_x-\sigma_{\theta x})/2,\quad
 r_x=(\sigma_x+\sigma_{\theta x})/2\quad(x\in H),\qquad
 r_p=\sigma_p\quad(p\in P),\qquad
 D(\sigma)=\{x\in H:\sigma_x\ne\sigma_{\theta x}\}.
 \tag{DBM2}
\]
Let \(\rho\) be the law of this \(D\) under the single original physical state \(\mu\). It is not an independent-replica or current-weighted prior.

The q graph has vertex set \(D\), with coefficient \(2\beta\) on its upper nearest-neighbor edges. The t graph has vertex set
\(S(D)=(H\setminus D)\cup P\); its upper and upper-to-plane coefficients are \(2\beta\), and its plane-to-plane coefficients are \(\beta\). There is no q-plane edge. Write
\[
 \kappa_D=\nu_D^{q,\mathrm f}\otimes\nu_D^{t,\mathrm f},\qquad
 T(F)(D)=\kappa_D(F\circ\Psi),\qquad
 \Psi_x=r_x+q_x,\quad \Psi_{\theta x}=r_x-q_x,\quad\Psi_p=r_p .
 \tag{DBM3}
\]
Missing sign coordinates are zero. DS5 supplies these canonical zero-field free kernels on **every** deterministic domain, their Borel dependence on \(D\), and their local free-volume limits. An arbitrary assignment on an exceptional set cannot replace this canonical choice. For bounded local physical \(F\), \(T(F)\) is a bounded Borel membership function; it can depend on the entire \(D\), not merely the memberships meeting the support of \(F\).

For a bounded real physical observable \(F\) supported on a finite set \(I\), let \(\sigma^i\) denote a flip of the one physical spin at \(i\), and define its **full flip amplitude**
\[
 \delta_i F=\sup_{\sigma}|F(\sigma)-F(\sigma^i)|,\qquad
 \mathcal E_R(F)=\sum_{i\in I}\delta_iF\,m^+_{\Omega_R}(i)
 \quad(I\subset\Omega_R).
 \tag{DBM4}
\]
One may use any finite support containing the actual support; the added oscillations are zero. For a real membership cylinder \(g(D)=g(D\cap S)\), \(S\subset H\) finite, define
\[
 \delta_x^D g=\sup_{D\subset H}|g(D)-g(D\triangle\{x\})|,\qquad
 \mathcal B_R(g)=2\sum_{x\in S}\delta_x^Dg\,m^+_{\Omega_R}(x)
 \quad(S\subset H_R).
 \tag{DBM5}
\]
These are full amplitudes, with no factor one half in their definitions. In particular a membership flip is different from FE17's sign flip with membership held fixed.

The only vanishing critical input is the already credited FE4:
\[
 m^+_{\Omega_R}(i)\longrightarrow0
 \quad\text{for every fixed physical site }i.
 \tag{DBM6}
\]
Here \(m^+_{\Omega_R}\) belongs to the original \(\beta_c\) physical cube with all-plus exterior and no internal field. FE attributes DBM6 to ADS, Theorem 1.2 and Corollaries 1.4--1.5. No critical rate is adopted or derived here. Original physical Gibbs uniqueness is also an already paid consequence of that input, not a new theorem of this note.

## 2. Uniform statement at every complete exterior

For \(B=H_R\) and a complete exterior \(\eta\subset H\setminus H_R\), use DS13's notation
\[
 \Gamma_{H_R}T(F)(\eta)
 =\sum_{A\subset H_R}\Gamma_{H_R}(A\mid\eta)\,T(F)(\eta\cup A).
 \tag{DBM7}
\]
The input inside \(H_R\) is immaterial. The same convention applies to a cylinder \(g\).

**Theorem DBM-A, canonical physical transform.** For every integer \(R\ge2\), every bounded real local physical \(F\) with support \(I\subset\Omega_R\), and every complete exterior \(\eta\),
\[
 \boxed{\quad
 \left|\Gamma_{H_R}T(F)(\eta)-\mu(F)\right|
 \le\mathcal E_R(F)
 =\sum_{i\in I}\delta_iF\,m^+_{\Omega_R}(i).
 \quad}
 \tag{DBM8}
\]
Thus its supremum over all such \(\eta\) has the same bound.

**Corollary DBM-B, membership cylinders.** For every real cylinder \(g(D\cap S)\), \(S\subset H_R\),
\[
 \boxed{\quad
 \sup_{\eta\subset H\setminus H_R}
       |\Gamma_{H_R}g(\eta)-\rho(g)|
 \le2\sum_{x\in S}\delta_x^Dg\,m^+_{\Omega_R}(x).
 \quad}
 \tag{DBM9}
\]
Let \((\Gamma_{H_R}^{\eta})_S\) be the marginal law on memberships in \(S\) after that update. With total variation equal to the supremum over events,
\[
 \sup_{\eta\subset H\setminus H_R}
 \|(\Gamma_{H_R}^{\eta})_S-\rho_S\|_{\mathrm{TV}}
 \le\min\left\{1,\ 2\sum_{x\in S}m^+_{\Omega_R}(x)\right\}.
 \tag{DBM10}
\]
Each expectation difference is also bounded by the global range of its underlying observable. Empty supports and constant functions give zero without division.

No absolute continuity, typical-domain support, hidden uniqueness or DLR property is imposed on the exterior input. The finite-\(R\) bounds are quantitative in the displayed original magnetizations; fixed-support convergence follows from DBM6.

## 3. One physical expectation interval, with the correct coefficient

Let \(\gamma_R^\tau\) be the original physical Ising kernel in \(\Omega_R\) with exterior spins \(\tau\). Only the finitely many outside nearest neighbors of \(\Omega_R\) matter. Its field at an inside site is
\[
 h_i(\tau)=\beta\sum_{\substack{j\sim i\\j\notin\Omega_R}}\tau_j,
 \qquad
 -h_i^+\le h_i(\tau)\le h_i^+,\quad
 h_i^+=\beta\,\#\{j\sim i:j\notin\Omega_R\}.
 \tag{DBM11}
\]
All spins on the plane inside \(\Omega_R\) are ordinary internal physical spins. The plane is not an additional boundary and is not removed.

For any two boundary patterns \(\tau,\tau'\), couple their finite kernels and the two extreme kernels \(\gamma_R^-,\gamma_R^+\) by common single-site heat-bath updates and common uniforms. The conditional plus probability increases with the neighboring spins and with the local field. Starting the two middle chains between the extreme chains keeps both there, even if \(\tau,\tau'\) are not comparable. A stationary Cesàro limit of this finite joint chain has the four correct Gibbs marginals; each individual finite Gibbs sampler has its unique stationary law. No mixing-time estimate is needed.

In this coupling the extremes are ordered, and zero-field spin reversal gives
\[
 P(\sigma_i^+\ne\sigma_i^-)
 =\frac{E\sigma_i^+-E\sigma_i^-}{2}
 =m^+_{\Omega_R}(i).
 \tag{DBM12}
\]
If the two middle configurations differ at \(i\), the extremes differ there. Telescoping single-coordinate physical flips therefore gives
\[
 |\gamma_R^\tau(F)-\gamma_R^{\tau'}(F)|
 \le E|F(\sigma^\tau)-F(\sigma^{\tau'})|
 \le\sum_{i\in I}\delta_iF\,m^+_{\Omega_R}(i)
 =\mathcal E_R(F).
 \tag{DBM13}
\]
Let \(J_R(F)\) be the closed convex hull of
\(\{\gamma_R^\tau(F):\tau\}\). Its length is at most \(\mathcal E_R(F)\). Every mixture of these kernels has its \(F\)-expectation in the same interval.

For nonmonotone \(F\), the endpoints of this expectation interval are not asserted to be \(\gamma_R^-(F)\) and \(\gamma_R^+(F)\). The argument compares every pair of boundary kernels first. Comparing two mixtures then costs the length of one interval, not twice that length. This is exactly the arbitrary-function coupling mechanism of FE-B, here used on the original physical cube.

## 4. The actual finite exterior-membership conditioning

Fix \(R\), a complete \(\eta\subset H\setminus H_R\), and an integer \(n>R\). Let \(\mu_n\) be the original free physical law on \(\Omega_n\), with membership marginal \(\rho_n\). Consider the event
\[
 E_{R,n}(\eta)=
 \{D(\sigma)\cap(H_n\setminus H_R)=\eta\cap H_n\}.
 \tag{DBM14}
\]
Every such finite pattern has positive probability: assign signs to each disjoint reflected pair realizing its prescribed bit, and use positivity of all finite physical Gibbs weights. No uniform lower bound on that event probability is required.

If \(x\in H_n\setminus H_R\), then both \(x\) and \(\theta x\) lie outside \(\Omega_R\), because the cube is reflection invariant. Thus DBM14 is measurable with respect to the physical spins in \(\Omega_n\setminus\Omega_R\). It does not constrain any inside physical spin, including any plane spin. Since \(n>R\), every neighbor of \(\Omega_R\) lies inside \(\Omega_n\), so the finite free-box conditional kernel in \(\Omega_R\) is exactly \(\gamma_R^\tau\), with the original couplings and with all its crossing edges retained.

For \(F\) supported in \(\Omega_R\), the tower property and this finite physical Markov property give
\[
 \mu_n(F\mid E_{R,n}(\eta))
 =\mu_n\bigl(\gamma_R^{\,\sigma_{\Omega_n\setminus\Omega_R}}(F)
                         \mid E_{R,n}(\eta)\bigr)
 \in J_R(F).
 \tag{DBM15}
\]
The original infinite-volume state is also a mixture of the same kernels, by its ordinary physical DLR equation:
\(\mu(F)=\mu(\gamma_R^\sigma F)\in J_R(F)\).
Consequently, simultaneously for every finite pattern and every \(n>R\),
\[
 \left|\mu_n(F\mid E_{R,n}(\eta))-\mu(F)\right|
 \le\mathcal E_R(F).
 \tag{DBM16}
\]
The probabilities of rare exterior events have not been divided into this error. They only define which probability mixture of the same boundary kernels is taken.

## 5. Fixed-exterior passage for the nonlocal-in-membership transform

For a full deterministic \(D\), let \(\kappa_{D,n}\) be the product of the finite free sign laws on \(D\cap H_n\) and \(((H\setminus D)\cap H_n)\cup(P\cap\Omega_n)\), using the unchanged DS2 couplings. Expectations of a physical cylinder are taken through the finite inverse fold. For \(n\) containing its support, the exact finite physical fold identifies this product with the conditional sign law under \(\mu_n\) given all memberships in \(H_n\).

DS14 supplies the actual finite membership conditional probabilities. Disintegrating the same physical conditional law first over the finitely many inside patterns gives the exact identity
\[
 \mu_n(F\mid E_{R,n}(\eta))
 =\sum_{A\subset H_R}
       \Gamma_{H_R,n}(A\mid\eta)\,
       \kappa_{\eta\cup A,n}(F\circ\Psi).
 \tag{DBM17}
\]
The two factors on the right belong to one original finite physical experiment. The common old q/t partition factors cancel in DS14, with every raw new-sign factor retained. There is no new membership weight, independent replica, or replacement exterior sign prior.

Hold \(R,\eta\) fixed. For each of the finitely many \(A\subset H_R\), \(D=\eta\cup A\) is one fixed complete deterministic domain. DS5's canonical free construction gives
\[
 \kappa_{\eta\cup A,n}(F\circ\Psi)
       \longrightarrow \kappa_{\eta\cup A}(F\circ\Psi)
       =T(F)(\eta\cup A).
 \tag{DBM18}
\]
Indeed the physical \(F\) uses finitely many folded coordinates. Their membership assignments are fixed once \(A,\eta\) are fixed, and their finite sign-pattern probabilities converge in both sectors. Products of the two finite local limits converge, so every function of these finite signs has the claimed expectation limit. This uses canonical free limits on all domains, not uniqueness on a \(\rho\)-full set.

At the same fixed inputs, DS15 gives
\(\Gamma_{H_R,n}(A\mid\eta)\to\Gamma_{H_R}(A\mid\eta)\).
Its positive normalizer was paid in DS12: for \(b=|H_R|\) the finite insertion weights are between \(2^be^{-12\beta b}\) and \(2^be^{12\beta b}\), and their sum is at least \(4^be^{-12\beta b}\). Those bounds justify the fixed-block quotient limit; their exponential size is not an extra term in DBM16, which concerns an already normalized actual probability law.

Passing the finite sum in DBM17 therefore gives
\[
 \lim_{n\to\infty}\mu_n(F\mid E_{R,n}(\eta))
       =\Gamma_{H_R}T(F)(\eta).
 \tag{DBM19}
\]
This is the required treatment of \(T(F)\)'s full membership dependence. DS15 alone would not justify replacing a varying physical sign expectation; DBM18 supplies that additional limit. Conversely we never pretend that \(T(F)\) itself is a membership cylinder.

Apply DBM16 before this passage. Its right side is independent of \(n,\eta\), so DBM19 proves DBM8 at each complete \(\eta\), and hence proves the stated supremum bound. Uniform convergence of the finite kernels in \(\eta\) is not assumed: the logic is a pointwise limit for every fixed input of inequalities with one common bound. There is no integral of a changing kernel against \(\rho_n\), no exchange of tail sigma fields, and no limiting candidate measure \(\nu\) in this step.

The plane causes no omitted factor in DBM17--19. It is always in the t graph; its inside spins are summed, its plane-to-plane edges have coefficient \(\beta\) once, and no plane membership is conditioned. Thus \(F\) may have arbitrary plane coordinates as well as either reflected half.

## 6. Membership amplitudes and the total-variation convention

For \(g(D\cap S)\), define the local physical observable
\[
 F_g(\sigma)=g\bigl((\mathbf1_{\{\sigma_x\ne\sigma_{\theta x}\}})_{x\in S}\bigr).
 \tag{DBM20}
\]
Its support is contained in the disjoint union \(S\cup\theta S\), inside \(\Omega_R\). Every \(\kappa_D\) reconstructs the membership \(D\) deterministically, even at exceptional domains. Hence
\[
 T(F_g)(D)=g(D),\qquad \mu(F_g)=\rho(g),\qquad
 \delta_xF_g=\delta_{\theta x}F_g=\delta_x^Dg\quad(x\in S),
 \tag{DBM21}
\]
and all other physical oscillations are zero. A flip at either member of a reflected pair toggles precisely that pair's membership bit. Every finite membership pattern can be realized by physical signs, so the suprema in the two amplitudes agree, not just bound one another.

Reflection preserves the cube, its all-plus exterior and its original interactions. Thus
\(m^+_{\Omega_R}(\theta x)=m^+_{\Omega_R}(x)\).
Using DBM21 in DBM8 proves DBM9 with exactly the displayed factor two.

For an arbitrary event \(C\subset\{0,1\}^S\), take \(g=\mathbf1_C\); then each \(\delta_x^Dg\le1\). Taking the supremum over this finite event space gives DBM10, capped by the elementary probability bound one. This uses TV as \(\sup_C|P(C)-Q(C)|=\tfrac12\sum|P-Q|\), not the unhalved \(\ell^1\) norm. Empty \(S\) has the same deterministic marginal on its single pattern and TV zero.

## 7. Fixed supports and the short membership-uniqueness consequence

For a fixed \(F\) or \(g\), all sites and all oscillation amplitudes in DBM4--5 are fixed. The finite sum and DBM6 imply
\[
 \sup_\eta|\Gamma_{H_R}T(F)(\eta)-\mu(F)|\longrightarrow0,\qquad
 \sup_\eta|\Gamma_{H_R}g(\eta)-\rho(g)|\longrightarrow0
 \quad(R\to\infty),
 \tag{DBM22}
\]
where \(R\) is eventually large enough to contain the support. The relevant supremum at each \(R\) is over all complete memberships outside \(H_R\).

As a consequence there is a direct proof of the already established DPL-B statement for this same specification. Let \(\nu\) be any probability measure with \(\nu\Gamma_B=\nu\) for every finite \(B\subset H\). For a fixed membership cylinder \(g\), invariance with \(B=H_R\) and DBM9 give
\[
 |\nu(g)-\rho(g)|
 =\left|\int\nu(dD)\,[\Gamma_{H_R}g(D)-\rho(g)]\right|
 \le2\sum_{x\in S}\delta_x^Dg\,m^+_{\Omega_R}(x)
 \longrightarrow0.
 \tag{DBM23}
\]
All finite membership marginals agree, so the laws on the countable product space agree: \(\nu=\rho\). DS28 already supplies \(\rho\Gamma_B=\rho\), and therefore the compatible probability-law set is exactly \(\{\rho\}\).

This proof does not presuppose \(\nu\ll\rho\), a typical hidden-domain set, or quasilocality. It uses the uniform bound, not an integral of a merely \(\rho\)-almost-sure estimate. It is a shorter critical-model consequence, not a new original-Ising uniqueness theorem and not an additional independent proof vote for DPL.

[DPL](disagreement-physical-lift.md) still supplies its broader structural result: the canonical lift of an arbitrary \(\Gamma\)-DLR law satisfies every original physical DLR equation by finite insertion and Gibbs reconstruction, before the critical uniqueness input is used. DBM23 neither needs that reconstruction nor replaces its finite-positive-temperature structural scope.

## 8. Growing observables retain their whole cost

Let \(a\) index a family of bounded local physical observables \(F_a\), each with finite support \(I_a\), and choose an integer \(R(a)\ge2\) containing that support. Set
\[
 A_a=\sum_{i\in I_a}\delta_iF_a,\qquad
 K_a=\max\bigl(\{0\}\cup\{|i|_\infty:i\in I_a\}\bigr),\qquad
 M(r)=m^+_{\Omega_r}(0)\downarrow0 .
 \tag{DBM24}
\]
If \(r(a)\ge2\) and \(R(a)\ge K_a+r(a)\), then
\(i+\Omega_{r(a)}\subset\Omega_{R(a)}\) for every source site. Original plus-boundary domain comparison and translation invariance give
\[
 \sup_\eta|\Gamma_{H_{R(a)}}T(F_a)(\eta)-\mu(F_a)|
 \le\sum_{i\in I_a}\delta_iF_a\,m^+_{\Omega_{R(a)}}(i)
 \le A_a M(r(a)).
 \tag{DBM25}
\]
There is no minus-one shell offset here: the physical inner cube in DBM15 is \(\Omega_R\) itself, since all membership information being imposed is outside that cube.

Thus vanishing is paid only if the displayed product tends to zero. For membership cylinders \(g_a\) the corresponding amplitude is \(2\sum_x\delta_x^Dg_a\); for TV on a growing \(S_a\) the safe cost is \(2|S_a|M(r(a))\), capped by one. Any additional observable normalization is already part of its \(\delta_iF_a\) and must remain there.

A nonquantitative deterministic diagonal choice is possible: for prescribed \(\varepsilon_a>0\) tending to zero, choose an integer \(r(a)\ge2\) with \(M(r(a))\le\varepsilon_a/(1+A_a)\). DBM6 ensures existence at each \(a\), so DBM25 is at most \(\varepsilon_a\). This gives no polynomial, logarithmic or \(O(a^{-1})\) radius, and no result that a fixed positive buffer in rescaled physical coordinates suffices. The case \(A_a=0\) is already exact.

The fact that \(T(F)\) may be nonlocal in membership does not extend the theorem to an arbitrary nonlocal physical \(F\). Physical infinite-source limits would require their own approximation and normalization costs.

## 9. Scope, sources and formation

The new estimate concerns a fixed central observable while the resampled membership block grows to \(H_R\). It is distinct from DS30's comparison of a fixed resampled block \(B\) while a matching surrounding membership collar grows. DBM8--10 do not remove DS30's \(2e^{24\beta|B|}\) in that different estimate, assert everywhere quasilocality, or identify a finite-range or absolutely summable membership potential. Nor do they imply uniqueness on every deterministic doubled-coupling hidden graph.

No positive normalized macroscopic response, fourth deficit, scaling exponent, fixed pure-power normalization, full-real-mesh non-Gaussian field/moment limit, OS/clustering, smooth separated kernel or complete Möbius/SCT covariance is proved or refuted. In particular the new upper mixing estimate is not a Gaussian-exclusion argument. The original complete target remains **OPEN**.

The exact local source identities and actual reading ranges are recorded in the [author handoff](../msg/disagreement-boundary-mixing.md). The direct inputs are:

- **DS**, blob **2248ab50f5dc6272e899f28c9f6c147c04c82a23**: DS5's all-domain free construction and Borel kernels; DS12's fixed-block positive normalizer; DS14's actual finite conditional law; DS15's pointwise all-input passage; DS13's kernel action; DS28's existence of the actual \(\rho\)-DLR law. The present author read all 451 LF. The finite physical fold and its classical Percus--Lebowitz ancestry remain credited through DS; they are not new identities here.
- **FE**, blob **472d046e9bea742c81ca75decdf775766e6328f4**: FE4's already credited critical plus-magnetization input, FE-B's arbitrary-function common-update coupling, and FE35's translated-cube comparison. The present author read all 381 LF. No new read or full audit of the ADS paper, critical rate or external theorem is claimed.
- **FSC**, blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**: its already identified actual \(\rho\)-conditional product and physical reconstruction are consistent with DBM3. The present author read all 232 LF. DBM17--19 use DS's canonical free construction on every domain directly; they do not rely on typical-domain uniqueness, the exceptional arbitrary extension of FSC, or its FK completion.
- **DPL**, blob **ec4e19d5d2bbce898edb353439e39aeea252e146**: the already established membership-uniqueness conclusion and the separate general physical-DLR lift are retained at their actual scopes. The present author read all 267 LF. Neither DPL's insertion lemma nor its physical lift is a premise of DBM8--10 or the short argument DBM23.

Root proposed the uniform membership and canonical-physical-transform interfaces, their target coefficients, the finite exterior-conditioning route and the direct membership-uniqueness consequence. Root relayed scale's oral check of that direct physical proof; scale is therefore a mathematical contributor even though the interrupted long-context attempts do not supply a manuscript or new independent reading evidence here. Peer032 checked the complete four local source mains, supplied the explicit physical expectation interval, finite posterior/sign-kernel limit at each complete input, full-flip accounting, all-domain nonlocal-transform passage and growing-cost statement, and wrote this manuscript.

All three are contributors. Existing source review roles do not supply this new manuscript's complete noncontributor review, which remains pending. No candidate formulas or repair request were sent by this author to a proposed noncontributor reviewer before this freeze.

Only this new manuscript and its author handoff are in the write scope. No earlier frozen own file, peer file, shared file or rule was modified. No mathematical program, simulation, enumeration, CAS, formal prover, old diagnostic, publication or Forum action was used. Python is used only through uv run for document identity and readback checks.
