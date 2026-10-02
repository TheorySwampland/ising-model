# Uniform annular information under a bounded bond perturbation

Written 2026-10-02. A perturbation of the critical Ising couplings with bounded total variation becomes undetectable through a countable family of noisy outward annular field probes. The bound is uniform in the number of annuli, in the number and location of the perturbed bonds, and in their distance from the probe supports. The power-normalized theorem uses the two-point power upper bound supplied by the full scaling hypothesis of [source transport](current-source-transport.md). An unconditional corollary below uses the actual variance normalization and the proved susceptibility bound instead.

The comparison concerns the original model and its bounded bond perturbations. It does not compare the original and Kelvin-transformed models, nor allow a growing total coupling budget. In particular it does not establish the entropy upper bound required by [Kelvin entropy amplification](kelvin-entropy-amplification.md).

The later [vector FK coupling refinement](annular-weakening-information.md) removes the fixed-budget restriction for bond weakening and for signed changes satisfying its positive-part covariance condition. It gives bounds linear in the weakening budget, allows a weighted countable angular family, and improves the unconditional baseline-normalized rate using strict susceptibility growth. Those conclusions use a different coupling argument; the arbitrary signed bounded-budget theorem below remains valid without the additional positive-part condition.

## Statement

Let the baseline state be the critical zero-field free state on \(\mathbb Z^3\), with nearest-neighbor coupling \(\beta_c>0\). Assume, for some \(1/2<\Delta<1\),

\[
G(x,y)=\langle\sigma_x\sigma_y\rangle_0
\le C_G(1+|x-y|)^{-2\Delta}.
\tag{1}
\]

This is the only scaling input used below; once (1) is assumed, no field-law limit or higher-moment convergence is needed. Under the full scaling and pure-power covariance hypotheses retained in [the bond-defect note](source-bond-defect.md#separated-scaling-hypothesis), (1) follows from the [locally uniform lattice two-point limit](lattice-higher-point-convergence.md). Indeed, for any sequence \(|x_k|\to\infty\), use the mesh \(a_k=|x_k|^{-1}\) and a subsequence on which \(a_kx_k\) converges on the unit sphere. The normalized correlations remain bounded there. Enlarging the constant covers bounded distances. A single selected tangent does not by itself give this all-distance lattice estimate.

Fix a real \(f\in C_c^\infty(\mathbb R^3\setminus\{0\})\), constants \(c>0\), \(R>1\), and \(\sigma>0\). Choose \(0<r_*<r^*<\infty\) with

\[
\operatorname{supp}f\subset\{z:r_*\le|z|\le r^*\}.
\]

For \(r_j=R^j\), \(j\ge0\), define the outward annular signal and its independent Gaussian observation by

\[
U_{a,j}=\sum_x b_{jx}\sigma_x,
\qquad
b_{jx}=c a^{3-\Delta}r_j^{\Delta-3}f(ax/r_j),
\qquad
Z_{a,j}=U_{a,j}+\xi_j,
\quad \xi_j\sim N(0,\sigma^2).
\tag{2}
\]

Let \(E_a\) be any finite collection of existing nearest-neighbor lattice bonds, with changes \(\delta_e\) satisfying

\[
\beta_c+\delta_e\ge0,
\qquad \sum_{e\in E_a}|\delta_e|\le L.
\tag{3}
\]

The set, its locations, and its cardinality may depend on \(a\); the constant \(L\) is fixed. Let \(P_{a,n}\) and \(\widetilde P_{a,n}\) be the laws of \((Z_{a,0},\ldots,Z_{a,n-1})\) in the baseline and perturbed states. The latter state is defined by finite spin reweighting of the former.

For sufficiently small \(a\), uniformly in \(n\ge1\) and all perturbations satisfying (3),

\[
\boxed{
D(\widetilde P_{a,n}\Vert P_{a,n}),\quad
D(P_{a,n}\Vert\widetilde P_{a,n})
\le C_L\varepsilon_\Delta(a),
}
\tag{4}
\]

where the constant also depends on the fixed data in (1)–(2), and

\[
\varepsilon_\Delta(a)=
\begin{cases}
a^{2\Delta},&\Delta<3/4,\\
a^{3/2}\log(1/a),&\Delta=3/4,\\
a^{3-2\Delta},&\Delta>3/4.
\end{cases}
\tag{5}
\]

Every exponent is positive. There is no lower bound on the fixed noise variance beyond \(\sigma^2>0\). If both endpoints of every perturbed bond satisfy \(|ax|\le r_*/2\), the right side improves to \(C_La^{2\Delta}\) throughout \(1/2<\Delta<1\).

## Site observation lemma

Work first on any finite zero-field ferromagnetic graph, with possibly inhomogeneous nonnegative couplings \(J\). Write \(G_J(u,x)=\langle\sigma_u\sigma_x\rangle_{J,0}\). Observe a finite site set \(S\) through

\[
Y_x(\tau)=\sqrt{t_x}\,\tau\sigma_x+W_x(\tau),
\qquad x\in S,\quad0\le\tau\le1,
\tag{6}
\]

where \(t_x\ge0\) and the Brownian motions are independent of the spins. At time one this is the independent channel \(\sqrt{t_x}\sigma_x+N(0,1)\).

The posterior spin law at time \(\tau\), conditioned on the observation filtration, has the original couplings \(J\) and site fields \(h_x=\sqrt{t_x}Y_x(\tau)\). The term \(-\tau\sum_x t_x\sigma_x^2/2\) in its likelihood is constant. The endpoint observations are sufficient for this posterior. Direct Itô differentiation of the finite posterior sum gives, for every spin observable \(F\),

\[
d\langle F\rangle_h
=\sum_{x\in S}\sqrt{t_x}\,
\operatorname{Cov}_h(F,\sigma_x)\,dI_x(\tau),
\tag{7}
\]

where \(dI_x=dY_x-\sqrt{t_x}\langle\sigma_x\rangle_h d\tau\) are the innovation Brownian increments. Consequently the martingale isometry gives

\[
\operatorname{Var}_J\!\left(\mathbb E_J[F\mid Y(1)]\right)
=\int_0^1\sum_{x\in S}t_x\,
\mathbb E_J\!\left[\operatorname{Cov}_h(F,\sigma_x)^2\right]d\tau.
\tag{8}
\]

For a bond \(e=\{u,v\}\), let \(B_e=\sigma_u\sigma_v\). Ferromagnetic monotone coupling of the conditional laws given \(\sigma_x=+1\) and \(\sigma_x=-1\) proves

\[
|\operatorname{Cov}_h(B_e,\sigma_x)|
\le\operatorname{Cov}_h(\sigma_u,\sigma_x)
+\operatorname{Cov}_h(\sigma_v,\sigma_x).
\tag{9}
\]

Indeed, if \(p=\mathbb P_h(\sigma_x=+1)\), each covariance is \(2p(1-p)\) times the corresponding difference of conditional expectations. In the ordered coupling, \(|\sigma_u^+\sigma_v^+-\sigma_u^-\sigma_v^-|\le(\sigma_u^+-\sigma_u^-)+(\sigma_v^+-\sigma_v^-)\). This also covers \(x=u\) or \(x=v\).

The [Ding–Song–Sun covariance inequality, Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3#S1), states that

\[
0\le\operatorname{Cov}_h(\sigma_u,\sigma_x)\le G_J(u,x)
\tag{10}
\]

for arbitrary signed external fields on a finite ferromagnetic graph. Its [archived source](../input/arxiv/2107.09243v3/source/main.tex), Corollary `C:corr`, supplies precisely this scope. No monotonicity along a mixed-sign field ray is required.

Combining (8)–(10), for \(A=\sum_e\delta_eB_e\), gives

\[
\operatorname{Var}_J\!\left(\mathbb E_J[A\mid Y(1)]\right)
\le\sum_{x\in S}t_x
\left[\sum_e|\delta_e|\{G_J(u_e,x)+G_J(v_e,x)\}\right]^2.
\tag{11}
\]

Thus the right side is at most

\[
4\left(\sum_e|\delta_e|\right)^2
\sup_u\sum_{x\in S}t_xG_J(u,x)^2.
\tag{12}
\]

The estimate does not depend on the number of observed sites. The Gaussian channel is introduced before taking a linear combination of observations, which is what keeps every posterior ferromagnetic.

## Dominating all annular observations

Fix \(a,n\). Let \(S\) be the finite lattice set in the union of the first \(n\) annular supports and set

\[
t_x=\kappa a^{3-2\Delta}|ax|^{2\Delta-3},
\qquad x\in S.
\tag{13}
\]

The constant \(\kappa\) will depend on the fixed probe and noise, but not on \(a,n\). Let \(B=(b_{jx})\), \(D=\operatorname{diag}(t_x)\). For \(q_j=a/r_j\),

\[
\sum_x\frac{b_{jx}^2}{t_x}
=\frac{c^2}{\kappa}\,
q_j^3\sum_x |q_jx|^{3-2\Delta}f(q_jx)^2
\le\frac{C_f}{\kappa}.
\tag{14}
\]

The compact support gives a uniform Riemann-sum upper bound for \(0<q_j\le a\le a_0\). Every lattice site belongs to at most a fixed number \(K\) of the annular supports: the possible \(j\)'s lie in an interval of length \(\log(r^*/r_*)/\log R\). Therefore, for every real vector \(v\), pointwise Cauchy–Schwarz at each site yields

\[
v^TBD^{-1}B^Tv
=\sum_x\left(\sum_jv_j\frac{b_{jx}}{\sqrt{t_x}}\right)^2
\le\frac{KC_f}{\kappa}\sum_jv_j^2.
\tag{15}
\]

Choose \(\kappa\ge KC_f/\sigma^2\). The vector

\[
BD^{-1/2}Y(1)+\eta,
\qquad
\eta\sim N\!\left(0,\sigma^2I-BD^{-1}B^T\right),
\tag{16}
\]

with independent \(\eta\), then has exactly the law of the first \(n\) observations in (2), for every spin prior. The covariance in (16) is positive semidefinite by (15). This constructs one observation channel, independent of the coupling interpolation, from the site observations to the desired noisy probes. In particular, conditional-expectation contraction transfers (11)–(12) to these probes. Signs of \(f\) cause no change in the argument.

## Uniform lattice sum

Put \(p=3-2\Delta\), \(q=4\Delta\), and \(T=r_*/a\). Formula (13) is simply \(t_x=\kappa|x|^{-p}\), and every \(x\in S\) satisfies \(|x|\ge T\). By (1),

\[
\sup_u\sum_{x\in S}t_xG(u,x)^2
\le C\sup_u\sum_{|x|\ge T}|x|^{-p}(1+|x-u|)^{-q}
\le C\varepsilon_\Delta(a).
\tag{17}
\]

Here is the uniform convolution estimate, including the lattice diagonal. If \(|u|\le T/2\), then \(|x-u|\ge|x|/2\) and the sum is at most \(CT^{3-p-q}=CT^{-2\Delta}\). Otherwise write \(U=|u|>T/2\) and split into three regions. On \(|x-u|\le U/2\), one has \(|x|\asymp U\), and the sum is bounded by

\[
CU^{-p}\sum_{|y|\le U/2}(1+|y|)^{-q}
\le C
\begin{cases}
U^{-2\Delta},&q<3,\\
U^{-3/2}\log(2+U),&q=3,\\
U^{-p},&q>3.
\end{cases}
\tag{18}
\]

On the remainder with \(|x|\le2U\), bound the second factor by \(CU^{-q}\) and use \(\sum_{|x|\le2U}|x|^{-p}\le CU^{3-p}\), omitting \(x=0\). On \(|x|>2U\), compare \(|x-u|\) to \(|x|\) and sum the tail. Both remainders are at most \(CU^{-2\Delta}\). Since \(U>T/2\), (17) follows in all three regimes. The first case also proves the sharper \(Ca^{2\Delta}\) estimate when all relevant endpoints satisfy \(|au|\le r_*/2\).

The supremum in (17) is over all lattice locations. No compactness assumption on the defect locations, separation from the annuli, or bound on their number has entered it.

## Coupling interpolation and entropy

On a finite free box containing the probe supports and all perturbed bonds, interpolate by \(J_e(\theta)=\beta_c+\theta\delta_e\), \(0\le\theta\le1\). This path is ferromagnetic by (3). The [bounded-budget correlation comparison](source-bond-defect.md#bounded-remote-perturbation) applies to every two-point function, without a remoteness requirement:

\[
G_{J(\theta)}(u,x)
\le e^{L\coth\beta_c}G_{\mathrm{box},0}(u,x)
\le e^{L\coth\beta_c}G(u,x).
\tag{19}
\]

The first inequality follows by comparison to positive coupling increments and the bound \(\partial_{J_e}\log G\le\coth\beta_c\) along that increasing path. The second is free-domain monotonicity. Comparison of spin-measure densities alone would not prove (19), since \(\sigma_u\sigma_x\) is a signed observable.

Let \(p_\theta\) be the positive density of the noisy probe vector and \(A=\sum_e\delta_eB_e\). Differentiating its finite spin mixture gives the projected score and Fisher information

\[
\partial_\theta\log p_\theta(z)
=\mathbb E_\theta[A-\mathbb E_\theta A\mid Z=z],
\qquad
I_\theta=\operatorname{Var}_\theta\!\left(\mathbb E_\theta[A\mid Z]\right).
\tag{20}
\]

Equations (12), (16), (17), and (19) prove, uniformly in \(n,\theta\) and the free box,

\[
I_\theta\le C L^2e^{2L\coth\beta_c}\varepsilon_\Delta(a).
\tag{21}
\]

Since \(|A|\le L\), the spin density ratio between interpolation parameters \(\theta,\theta'\) lies between \(e^{-2L|\theta-\theta'|}\) and \(e^{2L|\theta-\theta'|}\). The same bounds hold for the observation densities. Cauchy–Schwarz and \(p_1-p_0=\int_0^1\partial_\theta p_\theta\,d\theta\) now give

\[
\begin{aligned}
\chi^2(p_1\Vert p_0)
&=\int\frac{(p_1-p_0)^2}{p_0}\,dz\\
&\le\int_0^1\int\frac{(\partial_\theta p_\theta)^2}{p_0}\,dz\,d\theta
\le e^{2L}\int_0^1 I_\theta\,d\theta.
\end{aligned}
\tag{22}
\]

Replacing \(p_0\) in the denominator by \(p_1\) proves the reverse bound. Finally \(D(P\Vert Q)\le\chi^2(P\Vert Q)\) proves (4) in finite volume, and the improved endpoint-location rate follows from the sharper case of (17).

For fixed \(a,n,E_a\), exhaust the lattice by free boxes first. The joint laws of the finitely many spins used by the probes and reweighting converge; finite reweighting and Gaussian convolution pass to the specified infinite-volume states. Lower semicontinuity of relative entropy passes (4) to those states. Every constant above is independent of the box, so no finite-box lower correlation bound or quantitative exhaustion rate is needed.

## Countable observation and limit

The countable vectors \((Z_{a,j})_{j\ge0}\) are well defined in both states. Relative entropy on this countable product is the supremum of the entropies of its initial finite projections. Thus (4) also holds for the entire outward annular sequence. In particular its two laws approach one another in total variation as \(a\downarrow0\). This is a comparison uniform in the observation count, stronger than a separate fixed-dimensional statement. Countability here ranges over the outward scales of the fixed probe \(f\).

The fixed inner radius in (2) matters. The argument does not allow adding arbitrarily small annuli at a fixed mesh while retaining the same bound. It also keeps \(L\) fixed: the constants in (19) and (22) grow with the coupling budget. A sheet or volume of order-one changes, or a proposed Kelvin change of lattice geometry, is outside the theorem. No conclusion about existence, uniqueness, non-Gaussianity, or conformal covariance of a critical scaling limit follows from (4).

## Infrared endpoint

The same proof is valid at \(\Delta=1/2\). At this endpoint, (1) is known for the specified critical model by the infrared bound and MMS comparison: see [Duminil-Copin–Panis, equation (1.6) and footnote 1](https://arxiv.org/html/2404.05700v2), or its [archived source](../input/arxiv/2404.05700v2/source/mainv3.tex), equation `eq: Infrared bound`. Thus for the normalization \(b_{jx}=c a^{5/2}r_j^{-5/2}f(ax/r_j)\), both relative entropies in (4) are unconditionally at most \(C_La\), uniformly over the countable outward annular sequence. This normalization may have a zero field limit; the endpoint observation theorem does not give a nonzero critical scaling limit or the stronger power bound assumed for \(\Delta>1/2\).

## Variance-normalized corollary

Fix the nonnegative compact smooth normalizer \(\psi\) from [normalization flow](normalization-flow.md#setup), equal to one on a ball containing \([0,1]^3\). Define its baseline variance normalization

\[
b(q)=\left\{\operatorname{Var}_0\!\left(\sum_x\sigma_x\psi(qx)\right)\right\}^{-1/2}.
\tag{23}
\]

Keep the punctured test \(f\), \(R\), and \(\sigma\) fixed as above, but replace the signals in (2) by

\[
\widehat U_{a,j}=b(q_j)\sum_x\sigma_xf(q_jx),
\qquad q_j=a/R^j.
\tag{24}
\]

The same baseline \(b(q_j)\) is used in the perturbed state. Thus these signals use the normalization of the existing nonzero compactness family, with the punctured observation test \(f\) independent of the normalizing test \(\psi\).

The [unconditional susceptibility and normalization estimate](susceptibility-bound.md#normalization-consequence) gives \(b(q)\le Cq^{13/6}\) for small \(q\). Choose instead \(t_x=\kappa|x|^{-4/3}\) on the union of the observed supports. The required row estimate is

\[
\sum_x\frac{b(q_j)^2f(q_jx)^2}{t_x}
=\frac{b(q_j)^2q_j^{-13/3}}{\kappa}
\left[q_j^3\sum_x|q_jx|^{4/3}f(q_jx)^2\right]
\le\frac C\kappa.
\tag{25}
\]

The finite overlap argument (15) again constructs the required Gaussian observation channel with \(\kappa\) independent of \(a,n\). The unconditional infrared bound gives \(G(u,x)^2\le C(1+|x-u|)^{-2}\). Apply the three-region argument of (17)–(18) with exponents \(p=4/3\) and \(q=2\): both are less than three and their sum is \(10/3\), so the resulting uniform convolution bound is \(C(r_*/a)^{-1/3}\).

It follows, with no scaling-limit or critical-exponent assumption, that the laws of the noisy vectors built from (24) satisfy

\[
\boxed{
D(\widehat{\widetilde P}_{a,n}\Vert\widehat P_{a,n}),\quad
D(\widehat P_{a,n}\Vert\widehat{\widetilde P}_{a,n})
\le C_La^{1/3}.
}
\tag{26}
\]

All the perturbation, uniformity, exhaustion, and countable-observation conclusions above apply unchanged. The result controls the actual variance-normalized lattice family without selecting a limiting field law.

## Review

Two independent readers reviewed the complete proof and the variance-normalized corollary. Their checks covered the finite-state filtering identity, conditional monotone coupling at coincident endpoints, arbitrary-field scope of Ding–Song–Sun, signed-probe channel domination, convolution bounds uniform over all defect locations, positive-coupling comparison, both entropy directions, free-box exhaustion, and the countable-product passage. The archived Ding–Song–Sun and infrared statements were read directly, and the existing susceptibility proof was checked for the exact baseline normalizer. The conditional power-bound theorem and both unconditional normalization consequences passed review. The fixed probe, fixed inner radius, and bounded total coupling budget remain part of every conclusion.
