# Local cooling and vacuum entropy

Research date: 2026-10-08. For every nonnegative finite-support tangent-cooling vector \(f\), the critical vacuum normalization has centered cost
\[
\boxed{0\le B(f)\le C\sum_e f_e^{3/2}.}
\tag{1}
\]
The constant is independent of support size, location, and geometry. The proof localizes the critical nonlinear screen to a finite cube, then uses a discrete maximal function. It also gives a local bound for physical bond-energy changes. No subadditivity of the cost or monotonicity of energy covariance is used.

## Critical local scalar

Use the prescribed homogeneous nearest-neighbor critical free state \(\mu_c\), with \(t_c=\tanh\beta_c\), \(a_c=t_c/(1-t_c^2)\), and \(G_c(x,y)\le K_* /(1+\|x-y\|_\infty)\), \(K_*\ge1\). Write \(\sigma_e\) for the product of the two endpoint spins. For finite nonnegative \(f\), set
\[
t_e(f)=t_ce^{-f_e},\quad
J_e(f)=\operatorname{arctanh}t_e(f),\quad
r_e(f)=\beta_c-J_e(f)\le a_cf_e,
\]
\[
\Phi(f)=
\left[\mu_c\exp\left(-\sum_e r_e(f)\sigma_e\right)\right]^2
\prod_{e\in\operatorname{supp}f}
\left[\frac{\cosh\beta_c}{\cosh J_e(f)}\right]^2,
\]
\[
v_c=2a_c[G_c(0,\mathbf e_1)-t_c],\qquad
B(f)=v_c\sum_e f_e+\log\Phi(f).
\tag{2}
\]
The amplitudes \(f_e\) are finite but need not be small. This scalar is defined through a bounded local spin tilt. Its finite-volume source is the exact polynomial identity
\(\Psi_{0,G}(t)=[Z_G(J)/\prod_e\cosh J_e]^2\), where \(Z_G\) is the sourceless current normalizer. Taking the ratio and then the fixed-support free-box limit gives (2). No infinite vacuum-flow law is constructed.

## Local energy comparison

First consider arbitrary finite-support physical decreases \(0\le r_e\le\beta_c\). Let \(G_r\) be the covariance under the spin tilt by \(\exp(-\sum_e r_e\sigma_e)\). Anchor every edge uniquely as \(e=\{x,x+\mathbf e_i\}\), \(i=1,2,3\), and define
\[
R(x)=\sum_i r_{\{x,x+\mathbf e_i\}},\qquad
\mathsf M R(x)=\sup_{m\in\mathbb Z_{\ge0}}
\frac{\sum_{\|z-x\|_\infty\le m}R(z)}{(2m+1)^3}.
\]
Then
\[
\boxed{0\le G_c(e)-G_r(e)
\le C\min\{1,\sqrt{\mathsf M R(x)}\}.}
\tag{3}
\]
Complete deletion of finite edge sets is allowed in this physical-coupling statement.

To prove it, let \(\Lambda_L(x)=\{z:\|z-x\|_\infty<L\}\), \(L\ge2\) an integer. Deleting its finite radius-\(L\) shell leaves the free interior. The [nonlinear prediction screen](boundary-prediction-screen.md#nonlinear-prediction-screen) bounds the critical boundary error by \(12K_* /(2L-1)\). The weak full correlation dominates the free weak-cube correlation. Finite interpolation of the interior physical couplings, followed by Lebowitz and critical GKS domination, therefore gives
\[
G_c(e)-G_r(e)
\le\frac{12K_*}{L}
+2K_*^2\sum_{g\in E(\Lambda_L(x))}
\frac{r_g}{(1+d(e,g))^2},
\tag{4}
\]
where \(d(e,g)\) is the minimum endpoint distance in sup norm. The bound includes repeated or shared endpoints.

For an edge \(g\) anchored at \(z\), one has \(d(e,g)\ge\max\{0,\|z-x\|_\infty-2\}\). Thus its kernel is at most \(9/(1+\|z-x\|_\infty)^2\). Dyadic shells bound the sum in (4) by \(CL\mathsf M R(x)\). Choose \(L=\lceil(\mathsf M R(x))^{-1/2}\rceil\) when the maximal value lies in \((0,1/4]\), send \(L\to\infty\) when it is zero, and use the correlation cap for the remaining range. This proves (3). All derivatives occur in fixed finite cubes.

## Degree and local potential

Let \(G_f=G_{r(f)}\), and put
\[
\nu_e(f)=2a_e(f)[G_f(e)-t_e(f)],\qquad
a_e(f)=\frac{t_e(f)}{1-t_e(f)^2}.
\]
Differentiating (2) gives \(-\partial_{f_e}\log\Phi(f)=\nu_e(f)\). The finite vacuum-degree comparison and local limit give \(0\le\nu_e(f)\le v_c\). Its off-diagonal derivative in \(\log t_g\) is \(2a_ea_g\operatorname{Cov}_{\mathrm{Ising}}(\sigma_e,\sigma_g)\ge0\); the diagonal derivative is a degree variance. Therefore
\[
B(f)=\int_0^1\sum_e f_e[v_c-\nu_e(uf)]\,du\ge0.
\tag{5}
\]
This identity uses only finite sums and local spin tilts.

With \(F(x)=\sum_i f_{\{x,x+\mathbf e_i\}}\), the physical maximal aggregate is at most \(a_c\mathsf M F(x)\). The exact degree expansion is
\[
\begin{aligned}
v_c-\nu_e(f)
={}&2a_c[G_c(e)-G_f(e)]
+2[a_c-a_e(f)][G_f(e)-t_e(f)]\\
&-2a_c[t_c-t_e(f)].
\end{aligned}
\]
The last term is nonpositive, \(0\le G_f(e)-t_e(f)\le1\), and \(a_c-a_e(f)\le C\min\{f_e,1\}\). Since \(f_e\le F(x)\le\mathsf M F(x)\), (3) yields
\[
0\le v_c-\nu_e(f)\le C\min\{1,\sqrt{\mathsf M F(x)}\},
\qquad
B(f)\le\frac{2C}{3}\sum_xF(x)\sqrt{\mathsf M F(x)}.
\tag{6}
\]
The factor \(2/3\) comes from integrating \(\sqrt u\), using \(\mathsf M(uF)=u\mathsf M F\).

The unoptimized cube bound also gives a local nonlinear potential:
\[
\mathcal P_f(e)=\inf_{L\in\mathbb Z,\ L\ge2}
\left\{\frac1L+
\sum_{g\in E(\Lambda_L(x))}\frac{f_g}{(1+d(e,g))^2}\right\},
\]
\[
v_c-\nu_e(f)\le C\min\{1,\mathcal P_f(e)\},\qquad
B(f)\le C\sum_e f_e\int_0^1\min\{1,\mathcal P_{uf}(e)\}\,du.
\tag{7}
\]
The own-edge summand absorbs the smooth degree correction. The potential preserves the spatial distribution of the decreases.

## Summation and scope

For nonnegative finite-support \(F\), disjoint-cube selection and triple-radius covering give
\(|\{\mathsf M F>\lambda\}|\le27\|F\|_1/\lambda\). Truncating \(F\) at \(\lambda/2\) and integrating the resulting bound gives
\[
\sum_x[\mathsf M F(x)]^p
\le\frac{54p\,2^{p-1}}{p-1}\sum_xF(x)^p,
\qquad p>1.
\tag{8}
\]
Finite support makes every positive-level set finite, and Tonelli justifies the integration. At \(p=3/2\), the constant is \(162\sqrt2\). Hölder with exponents \(3/2\) and \(3\) then bounds the sum in (6) by \(C\sum_xF(x)^{3/2}\). Finally,
\(F(x)^{3/2}\le\sqrt3\sum_i f_{\{x,x+\mathbf e_i\}}^{3/2}\), proving (1).

The independent bound \(B(f)\le v_c\sum_e f_e\) remains available. For uniform cooling \(f=\tau\mathbf1_W\), (1) recovers \(B(f)/\tau\le C\sqrt\tau\,|W|\); it gives no further gain for the unchanged thermal shell alone. For one amplitude equal to one and \(n\) others equal to \(n^{-1/2}\), its budget is \(1+n^{1/4}\), compared with \(1+n^{1/2}\) from \(\|f\|_1\sqrt{\|f\|_\infty}\). This compares upper envelopes, not entropy asymptotics.

The theorem is for finite-support positive changes in the actual critical state. It constructs neither an infinite perturbation nor an infinite vacuum law. It does not bound the random query count or the source-scale retained loss, and gives no positive continuum fourth deficit. The original four-profile normalization is unchanged whenever this scalar is used in its entropy identity.

The [complete source](../msg/local-vacuum-entropy.md) and [independent actual-file review](../msg/local-vacuum-entropy-review.md) pass the local cube and anchor, finite-spin normalization, degree conversion, maximal constants, and summation. The [canonical addendum](../msg/local-vacuum-entropy-review.md#canonical-consolidation-addendum) passes this complete consolidation and its finite-support scope. No numerical experiment, shared-navigation edit, or commit was used.
