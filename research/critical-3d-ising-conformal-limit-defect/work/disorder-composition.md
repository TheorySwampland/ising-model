# Composition of finite Ising disorder costs

Research date: 2026-10-08. The finite free, zero-field Ising disorder ratio is a spin correlation in a positive multispin model on cycle coordinates. The general Griffiths–Kelly–Sherman inequality therefore gives a composition inequality for arbitrary sign fields. This is an application of classical multispin correlation positivity, not a claim that signed energy correlations are positive or that the composition principle is historically new.

## Finite theorem

Let \(G=(V,E)\) be a finite undirected graph, with free spins, zero external field, and dimensionless magnitudes \(0\le J_e<\infty\). For a sign field \(\eta\in\{\pm1\}^E\), write

\[
Z_\eta(J)=\sum_\sigma
\exp\left(\sum_{e=xy}J_e\eta_e\sigma_x\sigma_y\right),
\qquad
R_\eta(J)=\frac{Z_\eta(J)}{Z_+(J)},
\qquad F_\eta(J)=-\log R_\eta(J).
\tag{1}
\]

Sign fields multiply edgewise. Then, for every \(\eta,\theta\),

\[
\boxed{\quad
R_{\eta\theta}\ge R_\eta R_\theta,
\qquad
F_{\eta\theta}\le F_\eta+F_\theta,
\qquad
|F_\eta-F_\theta|\le F_{\eta\theta}.
\quad}
\tag{2}
\]

Every ratio is strictly positive and at most one. Equivalently, a sign change \(\theta\) in any signed background \(\eta\) satisfies

\[
\boxed{\quad
e^{-F_\theta}\le\frac{Z_{\eta\theta}}{Z_\eta}\le e^{F_\theta},
\qquad
\left|\log\frac{Z_{\eta\theta}}{Z_\eta}\right|\le F_\theta.
\quad}
\tag{3}
\]

The cost on the right is measured in the unfrustrated model with the same magnitudes. It does not contain \(R_\eta^{-1}\).

For each fixed sign field, \(F_\eta(J)\) is nondecreasing in every magnitude \(J_e\). Thus if \(0\le J_e\le\beta<\infty\), the right side of (3) can be replaced by the homogeneous-magnitude cost \(F_\theta(\beta)\) on the same graph.

## Cycle-coordinate representation

First suppose all \(J_e>0\), and put \(t_e=\tanh J_e\in(0,1)\). Let \(\mathcal C\subset\mathbb F_2^E\) be the cycle space of even edge subsets. The high-temperature expansion is

\[
Z_\eta
=2^{|V|}\prod_e\cosh J_e
\sum_{\omega\in\mathcal C}
\prod_e t_e^{\omega_e}\eta_e^{\omega_e}.
\tag{4}
\]

Choose any basis \(c_1,\ldots,c_d\) of \(\mathcal C\), where \(d=|E|-|V|+\#\{\text{connected components}\}\). Write

\[
\omega=\bigoplus_{i=1}^d u_i c_i,
\qquad u_i\in\{0,1\},
\qquad \tau_i=(-1)^{u_i}.
\]

This is a bijection from \(2^d\) Ising spin assignments to the even edge subsets. Define

\[
\Gamma_e=\{i:e\in c_i\},
\qquad
b_e=-\frac12\log t_e>0,
\qquad
D_\eta=\{i:\prod_{e\in c_i}\eta_e=-1\}.
\]

With the empty spin product equal to one,

\[
(-1)^{\omega_e}=\tau_{\Gamma_e},
\qquad
t_e^{\omega_e}=\sqrt{t_e}\,e^{b_e\tau_{\Gamma_e}},
\qquad
\prod_e\eta_e^{\omega_e}=\tau_{D_\eta}.
\tag{5}
\]

Consequently the complete normalization is

\[
Z_\eta
=\left(2^{|V|}\prod_e\cosh J_e\sqrt{t_e}\right)
\sum_{\tau\in\{\pm1\}^d}
\exp\left(\sum_e b_e\tau_{\Gamma_e}\right)\tau_{D_\eta}.
\tag{6}
\]

There is no extra \(2^{-d}\) factor: the unnormalized dual spin sum already enumerates the cycle space once. A bridge has \(\Gamma_e=\varnothing\), and its factor \(\sqrt{t_e}e^{b_e}=1\), as required. A forest has \(d=0\), a single empty dual assignment, and \(R_\eta=1\).

Let \(\langle\cdot\rangle_*\) denote the normalized dual measure with exponent \(\sum_e b_e\tau_{\Gamma_e}\). Equation (6) gives

\[
\boxed{\quad R_\eta=\langle\tau_{D_\eta}\rangle_*.\quad}
\tag{7}
\]

Repeated interaction supports can be combined by adding their positive coefficients. Supports of odd cardinality, including one-spin fields, are allowed. No dual global spin-flip symmetry is assumed.

The basis is only a parametrization. Gauge-equivalent primal sign fields have the same cycle holonomies and hence the same ratio. No planarity or geometric dual lattice is required for (7).

## Positive multispin inequality

The classical general inequality is due to Kelly and Sherman, [“General Griffiths' Inequalities on Correlations in Ising Ferromagnets”](https://doi.org/10.1063/1.1664600), Journal of Mathematical Physics 9 (1968), 466–484. The precise version needed here is supplied by the following self-contained proof.

On finitely many spins \(s_i=\pm1\), take any probability measure proportional to

\[
\exp\left(\sum_{B}a_Bs_B\right),\qquad a_B\ge0,
\tag{8}
\]

where the supports \(B\) may have any cardinality. For any \(A,B\),

\[
\langle s_A\rangle\ge0,
\qquad
\langle s_As_B\rangle-\langle s_A\rangle\langle s_B\rangle\ge0.
\tag{9}
\]

For the first inequality, expand the exponential under the product uniform spin measure. All coefficients are nonnegative, and every monomial has expectation zero or one.

For the second, take an independent copy \(s'\) and set

\[
u_i=(s_i+s_i')/2,\qquad v_i=(s_i-s_i')/2.
\]

Under the original product uniform measure, the four pairs \((u_i,v_i)=(1,0),(-1,0),(0,1),(0,-1)\) are equally likely. Every single-site monomial \(u_i^pv_i^q\) has nonnegative expectation: it vanishes if both exponents are positive, or if its one positive exponent is odd; otherwise it has expectation one or \(1/2\). Products of these moments are also nonnegative.

Furthermore,

\[
s_B+s_B'
=2\sum_{\substack{D\subset B\\|D|\ \mathrm{even}}}u_{B\setminus D}v_D,
\qquad
s_A-s_A'
=2\sum_{\substack{D\subset A\\|D|\ \mathrm{odd}}}u_{A\setminus D}v_D.
\tag{10}
\]

The doubled exponent and the product \((s_A-s_A')(s_B-s_B')\) are polynomials with nonnegative coefficients in \(u,v\). Expanding the exponential therefore gives a nonnegative unnormalized expectation of this product. All expansions are absolutely convergent because there are finitely many bounded variables and finite coefficients. After normalization,

\[
2\operatorname{Cov}(s_A,s_B)
=\mathbb E[(s_A-s_A')(s_B-s_B')]\ge0.
\]

This proves (9) for odd and even interaction supports alike. It is monomial correlation positivity; an FKG lattice condition for arbitrary increasing functions of the multispin model is neither asserted nor needed.

## Composition and magnitude comparison

The cycle characters obey

\[
D_{\eta\theta}=D_\eta\mathbin\triangle D_\theta,
\qquad
\tau_{D_{\eta\theta}}=\tau_{D_\eta}\tau_{D_\theta}.
\]

Apply (9) in the positive dual law to obtain the first inequality in (2). Positivity of \(Z_\eta\) gives \(R_\eta>0\), while (7) gives \(R_\eta\le1\). Taking logarithms proves subadditivity.

Since \(\eta=(\eta\theta)\theta\) and \(\theta=(\eta\theta)\eta\), applying subadditivity twice proves the reverse triangle inequality. Apply it to the pair \(\eta,\eta\theta\) to obtain (3). Iteration gives

\[
F_{\eta_1\cdots\eta_m}\le\sum_{j=1}^mF_{\eta_j}
\tag{11}
\]

for every fixed finite collection of sign fields.

For \(J_e>0\), differentiating the dual correlation gives

\[
\frac{\partial R_\eta}{\partial J_e}
=-\frac{\operatorname{Cov}_*(\tau_{D_\eta},\tau_{\Gamma_e})}
{\sinh(2J_e)}
\le0.
\tag{12}
\]

Thus \(F_\eta\) is coordinatewise nondecreasing in the magnitudes. This is also consistent with the previously proved raw-moment domination, which gives \(\partial_{J_e}F_\eta=\langle\sigma_e\rangle_+-\eta_e\langle\sigma_e\rangle_\eta\ge0\).

If some \(J_e=0\), do not substitute an infinite \(b_e\) into (6). Instead approximate those magnitudes by positive values and pass (2), (3), and monotonicity by continuity of the finite spin partition functions. Their ratios remain strictly positive because all original couplings are finite. This handles zero edges and any change of the effective cycle space after deleting them.

The function \(d(\eta,\theta)=F_{\eta\theta}\) is a gauge-invariant pseudometric on sign fields. If every magnitude is strictly positive, it vanishes precisely on equal gauge classes: a nonempty dual character has expectation strictly below one under the full-support finite dual law. No assertion about a continuum metric is intended.

## Finite sign flips in infinite volume

Let \(J_e\le\beta<\infty\) be a fixed nonnegative magnitude field on \(\mathbb Z^3\), and let \(\kappa_e=\eta_eJ_e\), with no finite-support assumption on \(\eta\). For a finite edge set \(D\), let \(\theta^D_e=-1\) on \(D\) and \(+1\) elsewhere, and define the bounded local tilt

\[
\mathcal D_D^\kappa(\sigma)
=\exp\left[-2\sum_{e\in D}\kappa_e\sigma_e\right].
\tag{13}
\]

Write \(\mu_J^{\mathrm f}\) for the ferromagnetic free-box limit and

\[
R_J^{\mathrm f}(D)=\mu_J^{\mathrm f}(\mathcal D_D^J),
\qquad F_J^{\mathrm f}(D)=-\log R_J^{\mathrm f}(D).
\]

This free limit exists for nonnegative couplings: every even finite spin moment increases when free volumes and positive couplings are added, by (9), while odd moments vanish. These moments determine the local marginals and give the same limit along every exhaustion. The usual finite-range DLR passage makes it a Gibbs state. The finite insertion is bounded above and below by positive constants, so \(R_J^{\mathrm f}(D)>0\).

The cost has a direct monotone-volume check as well. Add new vertices with all new edge magnitudes initially zero; their independent-spin factors cancel in \(R_{\theta^D}\). Increasing the new magnitudes and using (12) can only increase \(F_{\theta^D}\). Meanwhile

\[
0\le F_{\theta^D,\Lambda}\le2\sum_{e\in D}J_e
\]

uniformly in every box containing \(D\). Thus its free-volume limit is finite and exhaustion-independent.

Let \(\mu_\kappa\) be any local weak limit along a subsequence of free signed boxes. For boxes containing every endpoint of \(D\),

\[
\frac{Z_{\eta\theta^D,\Lambda}}{Z_{\eta,\Lambda}}
=\mu_{\kappa,\Lambda}^{\mathrm f}(\mathcal D_D^\kappa).
\]

Apply (3), then pass along that subsequence using local convergence. This proves

\[
\boxed{\quad
e^{-F_J^{\mathrm f}(D)}
\le\mu_\kappa(\mathcal D_D^\kappa)
\le e^{F_J^{\mathrm f}(D)},
\qquad
\big|-\log\mu_\kappa(\mathcal D_D^\kappa)\big|
\le F_J^{\mathrm f}(D).
\quad}
\tag{14}
\]

Magnitude monotonicity also passes to this limit, giving

\[
F_J^{\mathrm f}(D)\le F_\beta^{\mathrm f}(D),
\tag{15}
\]

where the right side uses homogeneous positive coupling \(\beta\). Thus the same unfrustrated cost bounds every free-limit signed background with \(|\kappa_e|\le\beta\).

The tilted law \(\mathcal D_D^\kappa\,d\mu_\kappa/\mu_\kappa(\mathcal D_D^\kappa)\) is Gibbs for the sign-flipped couplings. It is also the local limit of the corresponding sign-flipped free boxes along the same subsequence, by the finite tilt identity. No quotient of two separately selected infinite partition functions is used.

At \(\beta\le\beta_c\), the unit's [signed uniqueness theorem](thermodynamic-limit.md) identifies these free limits with the unique Gibbs state for every \(|\kappa|\le\beta\). Hence (14) then applies to the canonical state without a subsequence or boundary-selection qualification. At larger \(\beta\), this note proves (14) for free-box limits only; it does not silently extend it to every possible Gibbs state.

In the unfrustrated infinite-volume reference, finite masks satisfy

\[
F_J^{\mathrm f}(D_1\mathbin\triangle D_2)
\le F_J^{\mathrm f}(D_1)+F_J^{\mathrm f}(D_2),
\qquad
|F_J^{\mathrm f}(D_1)-F_J^{\mathrm f}(D_2)|
\le F_J^{\mathrm f}(D_1\mathbin\triangle D_2).
\tag{16}
\]

For any fixed finite collection, prove these inequalities first in one common free box and then pass all bounded local insertions to the limit. The background \(\eta\) in (14) may be infinite, but its modification \(D\) must remain finite in this passage. Growing geometric families can subsequently use uniform bounds on the unfrustrated right side.

## Uniform critical geometry comparison

For every deterministic zero-field coupling field \(\kappa\) with \(|\kappa_e|\le\beta_c\), the canonical state is unique. Combining (14)–(15) at \(\beta=\beta_c\) gives the background-independent estimate

\[
\boxed{\quad
\left|\log\mu_\kappa\left(
e^{-2\sum_{e\in D}\kappa_e\sigma_e}\right)\right|
\le F_{\beta_c}^{\mathrm f}(D).
\quad}
\tag{17}
\]

The finite set \(D\) defines a dual plaquette chain, whose boundary is a finite closed dual \(1\)-chain \(\mathcal L(D)\). On the full cubic lattice, the unfrustrated cost depends only on this flux boundary, by the already proved surface-gauge identity. Thus the right side of (17) is \(F_{\rm hom}(\mathcal L(D))\), independent of the original background and of the sheet representing the finite change.

If \(\mathcal L(D)=\varnothing\), the finite sign change is pure gauge and the right side is exactly zero. Hence the expectation in (17) equals one. This is a partition-ratio identity, not a fidelity or total-variation claim: a gauge change can still change the spin law and its raw spin observables.

The [planar prism bound](planar-prism-bound.md) therefore transfers directly. If the changed flux is the boundary of a nonempty finite coordinate-plane plaquette set of area \(A\) and perimeter \(P>0\), then

\[
\left|\log\mu_\kappa(\mathcal D_D^\kappa)\right|
\le\beta_cK_{\rm IR}P
\left[3+\log\left(1+\frac{2A}{P}\right)\right].
\tag{18}
\]

The original sheet \(D\) and the background need not themselves be planar. Only the finite changed flux needs the displayed planar representative.

Likewise the separately proved [nonplanar loop bound](nonplanar-loop-bound.md) transfers to every finite changed flux of supported edge length \(\ell>0\). With \(m=\lceil\log_2\ell\rceil\),

\[
\left|\log\mu_\kappa(\mathcal D_D^\kappa)\right|
\le4\beta_cK_{\rm IR}\ell
\left[3m+\frac{\log2}{2}m(m+1)\right]
=O\!\left(\ell\log^2(2+\ell)\right).
\tag{19}
\]

The geometric estimates in (18)–(19) are inputs from their linked proofs; this section only transfers them by the exact comparison (17). No symmetry of the arbitrary background is needed.

For finite sign masks \(A,B\), define \(R_\kappa(D)=\mu_\kappa(\mathcal D_D^\kappa)\) and the four-ratio logarithm

\[
M_\kappa(A,B)=
\log R_\kappa(A\mathbin\triangle B)
-\log R_\kappa(A)-\log R_\kappa(B).
\]

The exact tilt composition gives

\[
M_\kappa(A,B)
=\log R_{\kappa^A}(B)-\log R_\kappa(B),
\]

where \(\kappa^A\) reverses \(\kappa\) on \(A\). Apply (17) to both backgrounds and then exchange \(A,B\):

\[
\boxed{\quad
|M_\kappa(A,B)|
\le2\min\{F_{\beta_c}^{\mathrm f}(A),F_{\beta_c}^{\mathrm f}(B)\}.
\quad}
\tag{20}
\]

For disjoint masks this is the connected logarithm of the two ordinary flip insertions. For overlapping masks its definition uses sign composition and the appropriately changed background on the second flip. The estimate has no separation improvement and makes no sign claim for \(M_\kappa\).

## Geometry and positivity boundary

Branch surfaces added modulo two multiply their primal sign fields. Whenever the already checked gauge and topology identification assigns a cost to the resulting defect boundary, (11) and (16) give subadditivity for that composition. Equation (14) also bounds the magnitude of a finite deformation free-energy increment in an arbitrary critical signed background by the corresponding unfrustrated insertion cost.

This does not make relative disorder ratios supermultiplicative in a signed background. A simple counterexample is a single cycle: choose \(\eta,\theta,\psi\) to flip three different edges. If \(r=(1-\prod_e t_e)/(1+\prod_e t_e)\in(0,1)\), every odd-holonomy pattern has ratio \(r\) and every even one has ratio one. Thus

\[
\frac{Z_{\eta\theta\psi}Z_\eta}
{Z_{\eta\theta}Z_{\eta\psi}}=r^2<1.
\tag{21}
\]

Here the two additional flips have disjoint support, so their positive insertion observables really do have negative covariance in the signed background. In the dual description the background inserts \(\tau_{D_\eta}\), a signed weight, to which (9) does not apply.

For overlapping masks, the pointwise product of two original exponential flip densities is not the density for their symmetric difference; only the cycle characters have the stated group multiplication law. Keeping this distinction prevents a false signed-energy GKS conclusion.

The theorem controls partition-function costs and finite deformation ratios. It does not give positivity of arbitrary signed energy responses, a continuum displacement field, or a non-Gaussian bulk limit.
