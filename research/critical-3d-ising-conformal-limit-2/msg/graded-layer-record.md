# Graded layer record and microscopic reconstruction

Date: 2026-10-07. This bounded note tests a proposed use of the actual [plane-trace normal modulus](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/plane-trace.md) to reconstruct a microscopic separator from graded native Gaussian or erasure records. It proves a lower bound on the normal-innovation cost and a quantitative failure of single-spin reconstruction throughout the grading range where that modulus gives a finite cost. An additional unit-Riesz second-moment premise makes the endpoint cost diverge. These statements do not rule out screening fixed macroscopic sources. The complete [independent review](graded-layer-record-review.md) passed all 23 numbered equations and their limit and scope qualifications.

## Setting

Work in the prescribed nearest-neighbor, zero-field, critical free Ising state on \(\mathbb Z^3\). Write \(x=(m,z)\in\mathbb Z\times\mathbb Z^2\), \(G(x)=\mathbb E\sigma_0\sigma_x\), and assume the explicit conditional power hypothesis

\[
p=2\Delta\in(1,2),\qquad
G(x)\le C(1+|x|_\infty)^{-p},\qquad
\kappa=3-p,\quad \zeta=2-p=\kappa-1.
\tag{1}
\]

The power hypothesis is not established here. Fix the normalization \(c>0\), a nonzero nonnegative \(g\in C_c^\infty(\mathbb R^2)\), and define the actual layer smear

\[
\Psi_a^m(g)=c a^{2-\Delta}\sum_z g(az)\sigma_{(m,z)}.
\tag{2}
\]

For a fixed physical width \(\epsilon>0\), let \(M_a=\lfloor\epsilon/a\rfloor\), with \(0<a\le\min(1,\epsilon)\). The observed strip is punctured at its central plane:

\[
I_{a,\epsilon}=\{(m,z):1\le |m|\le M_a,\ z\in\mathbb Z^2\}.
\tag{3}
\]

For a nonnegative layer profile \(V_{a,m}\), the site precision is \(s_{a,m}=c^2a^\kappa V_{a,m}\). A Gaussian record has

\[
Y_{m,z}=\sqrt{s_{a,m}}\sigma_{(m,z)}+Z_{m,z},
\tag{4}
\]

with independent standard Gaussian noises. The erasure alternative independently reveals each spin with probability \(\min(1,s_{a,m})\), retaining every reveal flag and revealed value. These are complete site-product records. Gaussian likelihoods add the actual signed fields \(\sqrt{s_{a,m}}Y_{m,z}\); their quadratic spin term is constant. Erasures give actual pins. No conditioning on a coarse linear combination is substituted for these records.

## Normal-innovation cost

For \(m\ne0\), coordinate MMS monotonicity and translation and reflection invariance give

\[
D_m(r):=G((0,r))-G((m,r))\ge0,
\qquad
D_m(0)\ge d_0:=1-G(e_1)>0.
\tag{5}
\]

The strict inequality follows from finite energy at finite \(\beta_c\). The exact variance identity is

\[
\mathbb E|\Psi_a^m(g)-\Psi_a^0(g)|^2
=2c^2a^{4-p}\sum_{z,w}g(az)g(aw)D_m(z-w).
\tag{6}
\]

Because \(g\ge0\), retain \(z=w\). For all sufficiently small \(a\), the Riemann sum satisfies \(a^2\sum_zg(az)^2\ge\frac12\|g\|_2^2\). Therefore, uniformly for every integer \(m\ne0\),

\[
\boxed{\quad
\mathbb E|\Psi_a^m(g)-\Psi_a^0(g)|^2
\ge c^2d_0\|g\|_2^2 a^\zeta.
\quad}
\tag{7}
\]

For the trace-subtracted normal-innovation cost

\[
\mathcal E_a(g;V)
:=a\sum_{1\le|m|\le M_a}V_{a,m}
     \mathbb E|\Psi_a^m(g)-\Psi_a^0(g)|^2,
\]

equation (7) gives the actual lower bound

\[
\boxed{\qquad
\mathcal E_a(g;V)\ge d_0\|g\|_2^2
             \sum_{1\le|m|\le M_a}s_{a,m}.
\qquad}
\tag{8}
\]

Thus a bounded cost of this particular kind cannot coexist with diverging precision on even one noncentral microscopic layer. This is an energy diagnostic for the proposed trace-subtraction argument, not an identification of either sigma-field or an information divergence. A directly observed central plane would contribute zero to this cost; (8) intentionally makes no assertion about that plane.

The adopted trace theorem also gives the upper bound \(C_g|am|^\zeta\) for (6). For the power grade

\[
V_{a,m}=\alpha(a+|am|)^{-q},\qquad
s_{a,m}=\alpha c^2a^{\kappa-q}(1+|m|)^{-q},
\qquad \alpha>0,\ q\ge0,
\tag{9}
\]

this upper bound implies, when \(q<\kappa\),

\[
\mathcal E_a(g;V)
\le C_{g,q}\alpha a^{\kappa-q}
             \sum_{m=1}^{M_a}m^{\zeta-q}
\le C_{g,q}\alpha\epsilon^{\kappa-q}.
\tag{10}
\]

The condition is exactly integrability of \(t^{\zeta-q}\) at zero. At \(q=\kappa\), the same upper estimate instead contains \(1+\log(\epsilon/a)\), while (8) gives a positive multiple of \(\alpha\) from the first layer alone. These facts do not prove that the actual cost diverges with mesh at this endpoint. For \(q>\kappa\), (8) does prove divergence as \(a\downarrow0\) at fixed \(\alpha\), since \(s_{a,1}=\alpha c^2 2^{-q}a^{\kappa-q}\).

## Actual nonlinear single-spin bound

Here is the finite-record input, including its passage to the specified infinite record. In a finite free box \(\Lambda\ni0\), any finite collection \(J\) of native Gaussian records with precisions \(s_i\) satisfies

\[
\mathbb E\bigl(\mathbb E[\sigma_0\mid Y_J]\bigr)^2
\le\sum_{i\in J}s_i G_\Lambda(0,i)^2.
\tag{11}
\]

To see this directly, run the channels as \(dY_i(t)=\sqrt{s_i}\sigma_i\,dt+dW_i(t)\), \(0\le t\le1\). Their paths have their endpoints as sufficient statistics. The innovation martingale for the conditional mean has quadratic variation density
\(\sum_i s_i\operatorname{Cov}(\sigma_0,\sigma_i\mid Y(t))^2\). At every time the posterior is the original ferromagnetic Ising graph with signed site fields. The native signed-field comparison bounds each covariance between zero and \(G_\Lambda(0,i)\). The prior mean is zero, so integrating the quadratic variation proves (11). This is the Gaussian dose argument from [product-record stability, equation (6)](product-record-stability.md#gaussian-precision-increment).

For independent erasures with probabilities \(r_i\), the corresponding bound is

\[
\mathbb E\bigl(\mathbb E[\sigma_0\mid Y_J]\bigr)^2
\le\sum_{i\in J}r_i G_\Lambda(0,i)^2.
\tag{12}
\]

Indeed, expose the records sequentially. Given the previous pins, the half-difference between the two conditional means obtained by pinning \(\sigma_i\) to its two values is at most \(G_\Lambda(0,i)\), by the finite-change signed-field comparison and domain monotonicity. When this site is revealed, the squared conditional-mean increment has conditional expectation at most \(G_\Lambda(0,i)^2\), since \(\operatorname{Var}(\sigma_i\mid\text{past})\le1\). The independent flag multiplies this by \(r_i\). Orthogonality of the martingale increments proves (12), including a site already determined by the past. These are the same exact influence estimates as [the erasure dose bound](product-record-stability.md#erasure-increment).

First fix \(a,\alpha,\epsilon,q\) and a finite transverse patch. Exhaust the finite free boxes. Domain monotonicity gives \(G_\Lambda(0,i)\le G(i)\). Finite-spin marginals converge in total variation, hence so do their induced finite-record experiments. The optimal squared prediction risk for the bounded target \(\sigma_0\) is continuous under this convergence: predictors can be clipped to \([-1,1]\), making every loss at most \(4\). Thus (11)–(12) pass to the infinite free state. Then increase the transverse patch. Conditional expectations converge in \(L^2\) by the martingale convergence theorem. Consequently either full record in (3), with the precision (9) and erasure probabilities \(\min(1,s_{a,m})\), obeys

\[
\rho_a:=\mathbb E\bigl(\mathbb E[\sigma_0\mid Y]\bigr)^2
\le\sum_{1\le|m|\le M_a}s_{a,m}
                   \sum_{z\in\mathbb Z^2}G((m,z))^2.
\tag{13}
\]

This order uses finite records before box exhaustion and only then takes the countable record. The right side is finite for every fixed \(a\): since \(p>1\), the power bound in (1) gives

\[
\sum_{z\in\mathbb Z^2}G((m,z))^2
\le C_p(1+|m|)^{2-2p}.
\tag{14}
\]

For example, the square \(|z|_\infty\le |m|\) contributes at most \(C(1+|m|)^{2-2p}\), and the outer shells contribute \(C\sum_{n>|m|}n^{1-2p}\) of the same order.

Combining (9), (13), and (14) yields

\[
\boxed{\quad
\rho_a\le
C\alpha a^{\kappa-q}
\sum_{m=1}^{M_a}(1+m)^{2-2p-q}.
\quad}
\tag{15}
\]

Put \(q_*=3-2p\). For \(0\le q<\kappa\), summing this elementary series gives all three cases:

\[
\rho_a\le C_{p,q}\alpha
\begin{cases}
a^{\kappa-q}, & q>q_*,\\[2pt]
a^p\log(2+\epsilon/a), & q=q_*,\\[2pt]
a^p\epsilon^{q_*-q}, & q<q_*.
\end{cases}
\tag{16}
\]

Constants may depend on the fixed normalization and the power-bound constant. The last two cases occur only when \(q_*\ge0\). Every displayed expression tends to zero as \(a\downarrow0\) at fixed \(\alpha,\epsilon\). In the first case this uses \(q<\kappa\); in the other cases it uses \(p>0\).

These bounds concern the optimal nonlinear predictor using the entire native record. In particular, the posterior of the central spin tends to its fair prior in averaged total variation:

\[
\mathbb E\left\|
\mathcal L(\sigma_0\mid Y)-\tfrac12(\delta_{-1}+\delta_{+1})
\right\|_{\rm TV}
=\tfrac12\mathbb E|\mathbb E[\sigma_0\mid Y]|
\le\tfrac12\sqrt{\rho_a}.
\tag{17}
\]

Adding the central layer at the same precision changes the dose by at most \(C\alpha a^{\kappa-q}\), so the same vanishing conclusion holds. No such addition is needed for (15)–(17).

## Endpoint and strength order

The condition \(q<\kappa\) is sharp for vanishing single-spin information in the family (9). At \(q=\kappa\), the neighboring site \(e_1\) has the mesh-independent precision \(s_*=\alpha c^2 2^{-\kappa}>0\). The full Gaussian record is at least as informative as that one coordinate. Its best linear predictor already gives

\[
\rho_a\ge\frac{s_*G(e_1)^2}{1+s_*}>0.
\tag{18}
\]

For the erasure record, the same coordinate gives \(\rho_a\ge\min(1,s_*)G(e_1)^2>0\). Here \(G(e_1)>0\) by the ferromagnetic nearest-neighbor coupling. The endpoint therefore cannot be added to (16), even though the central plane is absent. If \(s_*\ge1\), the erasure record in fact observes the entire first layer exactly. Equation (8) does not exclude a fully pinned erasure layer at bounded fixed \(\alpha\); its cost is defined using the declared profile \(V\), while the erasure probabilities are capped. The normal-modulus upper bound has not controlled the mesh cost at this endpoint.

For every fixed \(q<\kappa\), equation (16) implies

\[
\lim_{\alpha\to\infty}\limsup_{a\downarrow0}\rho_a=0.
\tag{19}
\]

This is the prescribed order, with \(\epsilon\) fixed. The estimates are not uniform over unbounded strengths depending on the mesh. If a joint choice makes the first-layer precision diverge, (8) forces the trace-subtracted innovation cost to diverge as well. At \(q=\kappa\), increasing \(\alpha\) likewise forces that cost to grow at least linearly in \(\alpha\).

## Conditional endpoint cost

There is a sharper endpoint conclusion under an additional, explicit second-moment premise. Suppose that along an actual mesh sequence \(a_j\downarrow0\), the bulk field \(\Phi_a(f)=c a^{3-\Delta}\sum_xf(ax)\sigma_x\) has second moments converging, for every pair of compact smooth tests, to those of the unit Riesz kernel \(|x-y|^{-p}\). No Gaussian law is assumed.

Write \(v_a(m)=\mathbb E|\Psi_a^m(g)-\Psi_a^0(g)|^2\). For every fixed \(t>0\), the adopted normal-modulus and trace-covariance arguments give

\[
\begin{aligned}
v_{a_j}(\lfloor t/a_j\rfloor)&\longrightarrow v(t),\\
v(t)&=2\iint g(z)g(w)
\left[|z-w|^{-p}-(t^2+|z-w|^2)^{-p/2}\right]\,dz\,dw.
\end{aligned}
\tag{20}
\]

For the passage using only the stated second-moment premise, approximate each layer by a normal bulk mollifier of fixed width \(h\). The uniform \(L^2\) error is \(O(h^{\zeta/2})\), up to a Riemann-sum error vanishing at fixed \(h\). At fixed \(h\), replace the moving center \(a_j\lfloor t/a_j\rfloor\) by \(t\); this test-function change tends to zero in Schwartz seminorms, so the uniform bulk covariance bound makes its \(L^2\) error vanish. Now apply the assumed bulk second-moment convergence and then send \(h\downarrow0\). The Riesz plane singularity is integrable because \(p<2\), giving (20) without any law-convergence or Gaussian premise.

Set \(A_g(r)=\int g(z)g(z-r)\,dz\). The kernel \(K_p(u)=|u|^{-p}-(1+|u|^2)^{-p/2}\) is nonnegative and integrable on \(\mathbb R^2\); polar integration gives \(\int K_p=2\pi/(2-p)\). Since \(|A_g(r)|\le\|g\|_2^2\) and \(A_g(r)\to\|g\|_2^2\) as \(r\to0\), scaling \(z-w=tu\) in (20) and using dominated convergence yields

\[
\frac{v(t)}{t^\zeta}
=2\int A_g(tu)K_p(u)\,du
\longrightarrow \frac{4\pi}{2-p}\|g\|_2^2>0
\qquad(t\downarrow0).
\tag{21}
\]

At \(q=\kappa\), fix \(0<\eta<\epsilon/2\). On an interval \([am,a(m+1))\) the positive-layer contribution to the cost is the integral of \(\alpha(a+a\lfloor t/a\rfloor)^{-\kappa}v_a(\lfloor t/a\rfloor)\). For sufficiently small \(a\), every such interval meeting \([\eta,\epsilon/2]\) belongs to the observed strip. Nonnegativity, (20), and Fatou's lemma therefore give

\[
\liminf_{j\to\infty}\mathcal E_{a_j}(g;V)
\ge\alpha\int_\eta^{\epsilon/2}t^{-\kappa}v(t)\,dt.
\tag{22}
\]

By (21) and \(\kappa=1+\zeta\), this integral diverges logarithmically as \(\eta\downarrow0\). Consequently, for every fixed \(\alpha>0\),

\[
\boxed{\qquad
\liminf_{j\to\infty}\mathcal E_{a_j}(g;V)=+\infty
\quad\text{at }q=\kappa,
\quad\text{under the additional Riesz second-moment premise.}
\qquad}
\tag{23}
\]

The order is fixed \(\eta\), then \(a_j\downarrow0\), then \(\eta\downarrow0\). No lower rate proportional to \(\log(1/a_j)\) is asserted. A fully revealed first erasure layer at this endpoint can coexist with this divergent total normal-innovation cost. For the endpoint cost, the power hypothesis alone still gives only the lower bound and growing upper estimate preceding (11).

Thus the grading range \(q<\kappa\), where the normal modulus supplies a finite uniform cost, leaves even the central microscopic spin unreconstructed in the stated order. The additional Riesz second-moment premise rules out a bounded endpoint cost. Single-spin nonrecovery does not imply failure to predict a normalized bulk source, and no lower bound on the macroscopic screening error has been established here. The full signed-likelihood screening problem remains open.
