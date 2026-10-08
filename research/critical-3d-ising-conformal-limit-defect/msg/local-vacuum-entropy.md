# Local cooling and a vacuum entropy bound

Research date: 2026-10-08. For any nonnegative finite-support tangent-cooling vector \(f\), the actual critical vacuum normalization has centered cost
\[
\boxed{0\le B(f)\le C\sum_e f_e^{3/2}.}
\]
The constant depends only on the fixed critical model and its ordinary infrared bound. A local finite-cube comparison controls the energy change by the square root of a discrete maximal function. Hölder and an elementary maximal estimate then give the summation bound. No subadditivity of the vacuum cost or monotonicity of energy covariance is assumed.

## Finite local perturbation

Work in the prescribed homogeneous nearest-neighbor critical free Ising state \(\mu_c\) on \(\mathbb Z^3\). Put \(t_c=\tanh\beta_c\), \(a_c=t_c/(1-t_c^2)\), and choose \(K_*\ge1\) with
\[
G_c(x,y)\le K_* /(1+\|x-y\|_\infty).
\]
For a finite-support physical coupling decrease \(r=(r_e)\), \(0\le r_e\le\beta_c\), let \(G_r\) be the covariance in the bounded local spin tilt
\[
\mu_r(d\sigma)
=\frac{\exp[-\sum_e r_e\sigma_e]}
{\mu_c\exp[-\sum_e r_e\sigma_e]}\,\mu_c(d\sigma),
\tag{LE1}
\]
where \(\sigma_e\) is the product of the two endpoint spins. This includes complete deletion of any finite edge set. All intermediate couplings are nonnegative.

Anchor each unoriented edge uniquely as \(e=\{x,x+\mathbf e_i\}\), with \(i\in\{1,2,3\}\). Define its vertex aggregate and centered maximal function by
\[
R(x)=\sum_{i=1}^3r_{\{x,x+\mathbf e_i\}},\qquad
\mathsf M R(x)=\sup_{m\in\mathbb Z_{\ge0}}
\frac1{(2m+1)^3}\sum_{\|z-x\|_\infty\le m}R(z).
\tag{LE2}
\]
In particular \(R(x)\le\mathsf M R(x)\). These aggregates do not introduce new source profiles or a new current ensemble.

## Local cube comparison

Fix \(e=\{x,x+\mathbf e_i\}\) and an integer \(L\ge2\). Let
\[
\Lambda_L(x)=\{z:\|z-x\|_\infty<L\},\qquad
\Gamma_L(x)=\{z:\|z-x\|_\infty=L\},
\]
and, for a second edge \(g\), put
\[
d(e,g)=\min_{u\in e,\,v\in g}\|u-v\|_\infty.
\]
The [critical nonlinear deletion and prediction comparison](../work/boundary-prediction-screen.md#nonlinear-prediction-screen), applied to the finite separating shell \(\Gamma_L(x)\), gives
\[
0\le G_c(e)-G_{\Lambda_L(x),c}^{\mathrm f}(e)
\le\frac{12K_*}{2L-1}\le\frac{12K_*}{L}.
\tag{LE3}
\]
The two endpoint distances to the shell are \(L\) and \(L-1\). Deleting the shell leaves precisely the finite free interior component, so no infinite-boundary comparison is needed.

The two-point correlation \(G_r(e)\) is at least its free weak-cube counterpart by GKS and domain monotonicity. Interpolate the interior physical couplings along \(J_g(s)=\beta_c-sr_g\), \(0\le s\le1\). The finite four-spin Lebowitz inequality gives
\[
\operatorname{Cov}_{\Lambda_L,J(s)}(\sigma_e,\sigma_g)
\le G_{\Lambda_L,J(s)}(u_e,u_g)G_{\Lambda_L,J(s)}(v_e,v_g)
+G_{\Lambda_L,J(s)}(u_e,v_g)G_{\Lambda_L,J(s)}(v_e,u_g)
\le\frac{2K_*^2}{(1+d(e,g))^2}.
\]
Every finite intermediate two-point factor is bounded by the full critical one. This includes shared endpoints and \(g=e\), since the repeated-label inequality is valid and the diagonal correlation equals one. Integrating after fixing the cube yields
\[
\boxed{
0\le G_c(e)-G_r(e)
\le\frac{12K_*}{L}
+2K_*^2\sum_{g\in E(\Lambda_L(x))}
\frac{r_g}{(1+d(e,g))^2}.
}
\tag{LE4}
\]
Coupling changes outside the cube do not enter the finite interpolation. They are covered by comparing the weak full model with the free weak interior.

If \(g\) is anchored at \(z\), the endpoint shifts give
\(d(e,g)\ge\max\{0,\|z-x\|_\infty-2\}\). Hence
\[
\frac1{(1+d(e,g))^2}
\le\frac9{(1+\|z-x\|_\infty)^2}.
\]
The anchor of every interior edge lies in \(\Lambda_L(x)\). The weighted sum in (LE4) is therefore at most
\[
9\sum_{\|z-x\|_\infty<L}
\frac{R(z)}{(1+\|z-x\|_\infty)^2}
\le C L\,\mathsf M R(x).
\tag{LE5}
\]
For the last inequality, group the vertices into dyadic radius shells. Each radius-\(2^j\) ball has mass at most \((2^{j+1}+1)^3\mathsf M R(x)\), while its shell weight is \(O(2^{-2j})\). Summing the resulting geometric series through radius \(L\) gives \(CL\mathsf M R(x)\); the radius-zero term is covered by \(R(x)\le\mathsf M R(x)\).

If \(0<\mathsf M R(x)\le1/4\), choose \(L=\lceil(\mathsf M R(x))^{-1/2}\rceil\). The two terms in (LE4)–(LE5) are then at most \(C\sqrt{\mathsf M R(x)}\). If \(\mathsf M R(x)=0\), let \(L\to\infty\). For larger maximal values use the bound \(0\le G_c(e)-G_r(e)\le1\). Thus
\[
\boxed{
0\le G_c(e)-G_r(e)
\le C\min\{1,\sqrt{\mathsf M R(x)}\}.
}
\tag{LE6}
\]
The bound is independent of the support size, shape, and location of \(r\). Complete edge deletion is permitted. Every differentiation used to prove it occurred in a finite cube.

## Vacuum polynomial through a spin tilt

Now let \(f_e\ge0\) have finite support and finite amplitudes. Cool tangents by
\[
t_e(f)=t_ce^{-f_e},\qquad
J_e(f)=\operatorname{arctanh}t_e(f),\qquad
r_e(f)=\beta_c-J_e(f).
\]
Then \(0\le r_e(f)\le a_cf_e\), since the derivative of \(\operatorname{arctanh}(t_ce^{-u})\) has absolute value at most \(a_c\). Define the critical vacuum normalization directly by the finite local spin expression
\[
\Phi(f)=
\left[\mu_c\exp\left(-\sum_e r_e(f)\sigma_e\right)\right]^2
\prod_{e\in\operatorname{supp}f}
\left[\frac{\cosh\beta_c}{\cosh J_e(f)}\right]^2.
\tag{LE7}
\]
This positive scalar is the fixed-perturbation limit of the finite vacuum residue-polynomial ratio. With \(Z_G(J)\) denoting the sourceless current normalizer, the finite polynomial identity is
\[
\Psi_{0,G}(t)=\left[\frac{Z_G(J)}{\prod_{e\in E(G)}\cosh J_e}\right]^2.
\]
It is the square of the Ising even-subgraph polynomial. Thus the factors and exponent two in (LE7) are retained exactly. No global infinite vacuum-flow probability law is introduced.

Let \(G_f=G_{r(f)}\), and put
\[
\nu_e(f)=2a_e(f)[G_f(e)-t_e(f)],\qquad
a_e(f)=\frac{t_e(f)}{1-t_e(f)^2},
\qquad
v_c=2a_c[G_c(0,\mathbf e_1)-t_c].
\tag{LE8}
\]
Finite local-spin differentiation of (LE7) gives \(-\partial_{f_e}\log\Phi(f)=\nu_e(f)\). In finite volume these are vacuum residue degree means, with each degree in \([0,2]\). Their fixed-perturbation limits have the same bounds. The accepted positive vacuum degree comparison gives
\(0\le\nu_e(f)\le v_c\): distinct-edge derivatives in \(\log t_g\) are \(2a_ea_g\operatorname{Cov}_{\mathrm{Ising}}(\sigma_e,\sigma_g)\ge0\), and the diagonal derivative is a degree variance. This is monotonicity of the mean degree, not of the energy covariance.

Define
\[
B(f)=v_c\sum_e f_e+\log\Phi(f).
\tag{LE9}
\]
Finite-volume Jensen and the fixed local limit give \(B(f)\ge0\). Equivalently, direct differentiation along \(uf\), followed by the finite sum, yields
\[
\boxed{
B(f)=\int_0^1\sum_e f_e[v_c-\nu_e(uf)]\,du.
}
\tag{LE10}
\]
This also proves nonnegativity through the mean comparison. The identity involves only finite sums and finite local tilts.

## Local degree bound

Aggregate tangent decreases as
\[
F(x)=\sum_{i=1}^3 f_{\{x,x+\mathbf e_i\}}.
\]
The maximal aggregate of the physical changes obeys \(\mathsf M R(f)(x)\le a_c\mathsf M F(x)\). For an edge anchored at \(x\), expanding (LE8) gives
\[
\begin{aligned}
v_c-\nu_e(f)
={}&2a_c[G_c(e)-G_f(e)]
+2[a_c-a_e(f)][G_f(e)-t_e(f)]\\
&-2a_c[t_c-t_e(f)].
\end{aligned}
\]
Here \(0\le G_f(e)-t_e(f)\le1\) by the retained-edge GKS comparison, and
\(0\le a_c-a_e(f)\le C\min\{f_e,1\}\). Since \(f_e\le F(x)\le\mathsf M F(x)\), (LE6) and the nonpositive last term imply
\[
\boxed{
0\le v_c-\nu_e(f)
\le C\min\{1,\sqrt{\mathsf M F(x)}\}.
}
\tag{LE11}
\]
In particular, \(\mathsf M(uF)=u\mathsf M F\), so (LE10) gives
\[
B(f)\le\frac{2C}{3}
\sum_x F(x)\sqrt{\mathsf M F(x)}.
\tag{LE12}
\]
The factor \(2/3\) is the integral of \(\sqrt u\) on \([0,1]\). Dropping the clipping in (LE11) only enlarges this bound.

The finite-cube estimate also retains a more local form. For an edge anchored at \(x\), set
\[
\mathcal P_f(e)=\inf_{L\in\mathbb Z,\ L\ge2}
\left\{\frac1L+
\sum_{g\in E(\Lambda_L(x))}
\frac{f_g}{(1+d(e,g))^2}\right\}.
\tag{LE13}
\]
The smooth own-edge term above is absorbed by the summand \(g=e\), which is present in every such cube. Consequently
\[
0\le v_c-\nu_e(f)\le C\min\{1,\mathcal P_f(e)\},
\qquad
B(f)\le C\sum_e f_e\int_0^1
\min\{1,\mathcal P_{uf}(e)\}\,du.
\tag{LE14}
\]
This potential retains the perturbation's local spatial distribution. Letting \(L\to\infty\) also bounds \(\mathcal P_f(e)\) by the full weighted sum over \(g\); it does not assert subadditivity of \(B\).

## Maximal estimate and summation

Here is the needed discrete maximal estimate with no additional model input. For nonnegative finite-support \(F\), the positive-level set \(\{\mathsf M F>\lambda\}\) is finite. Choose a witnessing centered cube at each of its vertices. A greedy largest-radius selection gives disjoint cubes whose triple-radius enlargements cover all witnesses. Every enlargement has at most twenty-seven times the original volume. Therefore
\[
|\{\mathsf M F>\lambda\}|
\le\frac{27}{\lambda}\sum_xF(x).
\tag{LE15}
\]
To justify finiteness, a witnessing cube has volume below \(\|F\|_1/\lambda\) and meets the finite support. Its radius and its center's distance from that support are consequently bounded.

The part \(F\mathbf1_{\{F\le\lambda/2\}}\) has maximal value at most \(\lambda/2\). Applying (LE15) to its complement gives
\[
|\{\mathsf M F>\lambda\}|
\le\frac{54}{\lambda}
\sum_{x:\,F(x)>\lambda/2}F(x).
\]
For \(p>1\), layer cake and Tonelli now imply
\[
\sum_x[\mathsf M F(x)]^p
\le\frac{54p\,2^{p-1}}{p-1}\sum_xF(x)^p.
\tag{LE16}
\]
In particular, the displayed factor is \(162\sqrt2\) when \(p=3/2\).

Hölder with exponents \(3/2\) and \(3\), followed by (LE16), gives
\[
\sum_xF(x)\sqrt{\mathsf M F(x)}
\le\left(\sum_xF(x)^{3/2}\right)^{2/3}
\left(\sum_x[\mathsf M F(x)]^{3/2}\right)^{1/3}
\le C\sum_xF(x)^{3/2}.
\]
Finally, \((a+b+c)^{3/2}\le\sqrt3(a^{3/2}+b^{3/2}+c^{3/2})\), and each unoriented edge has one anchor. Combining this with (LE12) proves
\[
\boxed{
0\le B(f)\le C\sum_e f_e^{3/2}
\quad\text{for every nonnegative finite-support }f.
}
\tag{LE17}
\]
The amplitudes need not be uniformly small. The independent elementary bound \(B(f)\le v_c\sum_e f_e\) follows from \(\Phi(f)\le1\), or from (LE10).

## Scope and verification

For uniform tangent cooling \(f=\tau\mathbf1_W\), (LE17) gives \(B(f)/\tau\le C\sqrt\tau\,|W|\). Thus the new summation theorem recovers the uniform-window volume estimate; it does not claim an extra source-scale gain for the unchanged thermal shell. Its improvement is the dependence on the full nonuniform amplitude vector and the local potential (LE14), with no diameter or supremum-amplitude factor. Original source profiles and their normalization are unaffected when the bound is used inside their exact entropy identity.

For example, one edge of amplitude one and \(n\) other edges of amplitude \(n^{-1/2}\) have \(\|f\|_1\sqrt{\|f\|_\infty}=1+n^{1/2}\), while \(\sum_e f_e^{3/2}=1+n^{1/4}\). The new upper envelope is smaller by an unbounded factor on this deterministic family. This compares the proved budgets; it does not assert a matching asymptotic for the actual entropy.

The proof concerns finite-support changes in the actual critical spin state and its finite vacuum normalization scalar. It constructs neither an infinite vacuum-flow law nor an infinite perturbation. It gives no upper bound on the random complete query count or source-scale retained-edge loss, and no positive continuum fourth deficit.

The research lead and joint-source reviewer independently reconstructed the local cube, maximal-function, and summation argument before this source was written. The [complete actual-file review](local-vacuum-entropy-review.md) passed (LE1)–(LE17), the clarified correlation comparison and polynomial normalization, the local potential, maximal constants, and finite-support scope. It discloses the development contribution. No numerical experiment, covariance-monotonicity assumption, shared-navigation edit, or commit was used.
