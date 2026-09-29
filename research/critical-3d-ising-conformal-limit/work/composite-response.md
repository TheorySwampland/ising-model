# Local composite and thermal response

Written 2026-09-29 for the exact critical free nearest-neighbor Ising state in [the problem](../input/problem.md). Two quantitative facts limit what can be inferred from the [fixed local odd projection](local-odd-projection.md). The single-site DLR innovation has a strictly positive, finite-range covariance, although its projection onto the macroscopic spin field vanishes. Its exact variance excludes discarding it after multiplication by a lattice Laplacian factor in \(L^2\). Also, all thermal-response terms in which an energy edge approaches either external spin within a shrinking physical distance vanish at the proposed energy normalization. These statements use no Ursell-function coupling monotonicity and do not prove or disprove Gaussianity.

## DLR innovation

Write \(\beta=\beta_c\), \(G(x)=\mathbb E[\sigma_0\sigma_x]\), and
\[
h_x=\beta\sum_{u\sim x}\sigma_u,\qquad
\eta_x=\sigma_x-\tanh h_x,\qquad
v=\mathbb E[\operatorname{sech}^2h_0].
\]
Single-site conditioning gives
\[
\mathbb E[\eta_x\mid \sigma_y:y\ne x]=0,\qquad
\mathbb E[\eta_x\sigma_y]=v\mathbf1_{\{x=y\}}.
\tag{1}
\]
Thus \(\lambda_\eta=0\) in the local odd projection theorem, with exact zero spin correlation outside its center. Moreover, \(\eta_y\) is measurable without \(\sigma_x\) unless \(y=x\) or \(y\sim x\). Consequently its own covariance is supported on nearest neighbors:
\[
\mathbb E[\eta_0\eta_x]=
\begin{cases}
v,&x=0,\\
-b,&|x|_1=1,\\
0,&|x|_1>1.
\end{cases}
\tag{2}
\]
The constant \(b\) is strictly positive. For a fixed neighbor \(e\), put
\[
S_e=\sum_{\substack{u\sim e\\u\ne0}}\sigma_u,\qquad
d_e=\frac{\tanh[\beta(S_e+1)]-\tanh[\beta(S_e-1)]}{2}.
\]
The coefficient of \(\sigma_0\) in \(\tanh h_e\), with the other spins fixed, is \(d_e>0\). Hence
\[
b=\mathbb E[\operatorname{sech}^2h_0\,d_e]>0.
\]
Translation and cubic symmetry make \(b\) independent of the chosen edge.

The covariance in (2) has a strictly positive zero-frequency value:
\[
\boxed{\quad
m_\eta:=v-6b
\ge 3a_5^2\operatorname{sech}^{10}(6\beta)>0,
\qquad
a_5=\frac{\tanh^5(2\beta)}
{2[1+\tanh^2(2\beta)][1+3\tanh^2(2\beta)]}.
\quad}
\tag{3}
\]
Here \(a_5\) is the coefficient of every five-spin monomial in the exact six-neighbor Walsh expansion of \(\tanh(\beta\sum_{i=1}^6\sigma_i)\); equivalently,
\[
a_5=\frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}.
\]
The rational expression in (3) follows from the double- and triple-angle identities and proves its positivity for every finite \(\beta>0\).

To prove the lower bound, condition on all odd-sublattice spins. The even-sublattice spins are then independent, with conditional means \(\tanh h_x\) and variances at least \(s=\operatorname{sech}^2(6\beta)\). This conditional product law follows directly from the nearest-neighbor Gibbs specification: every finite even set has no internal edges and its conditional distribution already depends only on the odd spins.

For finitely supported real weights \(r_x\), let \(Q=\sum_xr_x\eta_x\). Conditional on the odd spins, the even-center terms have degree at most one in the even spins. Each odd-center term contributes six degree-five monomials, all with coefficient \(-a_5r_x\). A five-element subset of \(N(x)\) belongs to no other odd center's neighborhood: two distinct vertices of the same parity in \(\mathbb Z^3\) have at most two common neighbors. There is no degree-six term. After replacing each even spin by its centered value plus its conditional mean, these degree-five coefficients therefore remain unchanged.

Distinct centered monomials are orthogonal under the conditional product measure, so
\[
\operatorname{Var}(Q\mid\text{odd spins})
\ge 6a_5^2s^5\sum_{x\ {\rm odd}}r_x^2.
\]
Conditioning on the even spins gives the analogous inequality with the two parities exchanged. Total variance and the larger of these two bounds yield the stronger coercivity statement
\[
\operatorname{Var}\!\left(\sum_xr_x\eta_x\right)
\ge3a_5^2s^5\sum_xr_x^2.
\tag{4}
\]
Taking \(r_x=\mathbf1_{\Lambda_L}(x)\), dividing by \(|\Lambda_L|\), and using (2) proves (3). This proof concerns the specified infinite-volume Gibbs state and does not require a thermodynamic limit for a current measure.

## Exact residual scale

For every finitely supported \(r\), (2) gives
\[
\operatorname{Var}\!\left(\sum_xr_x\eta_x\right)
=m_\eta\sum_xr_x^2+
b\sum_{x\in\mathbb Z^3}\sum_{j=1}^3(r_{x+e_j}-r_x)^2.
\tag{5}
\]
Let \(f\) be a nonzero real compact smooth or Schwartz test and use the candidate spin normalization
\[
\Psi_a(f)=c\,a^{3-p/2}\sum_xf(ax)\eta_x,\qquad p=2\Delta_\sigma.
\]
The bounded covariance operator in (2) defines the sum in \(L^2\) also for Schwartz weights. Riemann summation and a first-order difference expansion in (5) give
\[
\operatorname{Var}\Psi_a(f)
=c^2m_\eta a^{3-p}\int f^2
+O_f(a^{5-p}).
\tag{6}
\]
No two-point power law is needed for this calculation. In the target exponent range \(p<3\), it proves a sharp \(L^2\) decay rate for this particular local odd residual. But
\[
\operatorname{Var}[a^{-2}\Psi_a(f)]
\sim c^2m_\eta a^{-1-p}\int f^2\longrightarrow\infty.
\tag{7}
\]
Thus the actual DLR innovation cannot be discarded in an \(a^{-2}\)-amplified \(L^2\) passage. Divergence of this second moment alone does not disprove distributional tightness. The subsequent [innovation white-noise theorem](innovation-white-noise.md) supplies the missing higher-moment argument: conditional centering and ergodicity give a nondegenerate Gaussian limit at scale \(N^{-3/2}\), independent of every normalized spin tangent. It follows that the amplification in (7) escapes in absolute value in probability. This stronger conclusion uses more than the finite-range covariance (2).

There is an equivalent covariance-level diagnosis. With normalized Haar measure \(dk\) on the lattice Fourier torus, the innovation has spectral density
\[
A(k)=m_\eta+2b\sum_{j=1}^3(1-\cos k_j).
\]
The cross spectral measure of \(\sigma\) and \(\eta\) is \(v\,dk\) by (1). Positivity of their joint covariance, or completing the square using the bounded inverse of \(A\), implies
\[
d\mu_\sigma(k)\ge\frac{v^2}{A(k)}\,dk.
\tag{8}
\]
This statement does not assume that the spin spectral measure has a density. The lower bound is bounded at \(k=0\), since (3) proves \(A(0)>0\). It therefore gives no canonical \(1/|k|^2\) singularity. In particular, treating this local nonlinear innovation as if it were the massless inverse-covariance operator of a limiting Gaussian field would add an unsupported identification.

## Finite local perturbation

For a real local odd observable \(O\), write \(\lambda_O\) for the projection coefficient in [the local odd theorem](local-odd-projection.md#statement). That theorem follows from [Panis, arXiv:2406.15243v2, Theorems 2.5 and 3.1](https://arxiv.org/html/2406.15243v2#S2.SS1), using bounded parity insertions; the [archived source](../input/arxiv/2406.15243v2/source/SusceptibilityV1.tex) fixes the version.

Choose a finite edge set \(D\), write \(b_e=\sigma_u\sigma_v\) for \(e=\{u,v\}\), and put
\[
R_\delta=\exp\!\left(\sum_{e\in D}\delta_e b_e\right),\qquad
\mathbb E_\delta F=\frac{\mathbb E[FR_\delta]}{\mathbb E R_\delta}.
\]
This is the exact state obtained by changing only those finitely many couplings: the identity in each sufficiently large free box passes to the prescribed infinite-volume limit, since the tilt is bounded and local. For ferromagnetic perturbations require \(\beta+\delta_e\ge0\). Since \(OR_\delta\) is again a fixed local odd function,
\[
\lim_{|x|\to\infty}
\frac{\mathbb E_\delta[O\sigma_x]}{G(x)}
=\frac{\lambda_{OR_\delta}}{\mathbb E R_\delta}.
\tag{9}
\]
Whenever the denominator below is nonzero, normalization by the perturbed anchored two-point function instead gives
\[
\lambda_\delta(O):=
\lim_{|x|\to\infty}
\frac{\mathbb E_\delta[O\sigma_x]}
{\mathbb E_\delta[\sigma_0\sigma_x]}
=\frac{\lambda_{OR_\delta}}{\lambda_{\sigma_0R_\delta}}.
\tag{10}
\]
In particular the denominator is nonzero in a neighborhood of \(\delta=0\), where its value is one. Arbitrary finite deletions cannot be included without this caveat: they might isolate \(0\).

The finite-spin functions have finite Walsh expansions with coefficients analytic in \(\delta\). The finitely many base correlation ratios, and the resulting derivatives of their linear combinations, converge uniformly on compact parameter sets. For (10), restrict further to compact sets where its limiting denominator stays away from zero. Differentiating at zero is therefore justified by finite-dimensional algebra, without assuming differentiability of an asymptotic along the homogeneous temperature path:
\[
\left.\partial_{\delta_e}
\frac{\lambda_{OR_\delta}}{\mathbb E R_\delta}\right|_0
=\lambda_{Ob_e}-G(v-u)\lambda_O,
\]
\[
\left.\partial_{\delta_e}\lambda_\delta(O)\right|_0
=\lambda_{Ob_e}-\lambda_O\lambda_{\sigma_0b_e}.
\tag{11}
\]
These are different derivatives. If the observable itself depends differentiably on \(\delta\), its own derivative contributes the additional term \(\lambda_{\partial_{\delta_e}O|_0}\), as it must for coupling-dependent conditional means or subtractions.

For a single edge \(e=\{0,u\}\), \(\lambda_{\sigma_0b_e}=\lambda_{\sigma_u}=1\), so the full formula is particularly simple:
\[
\lambda_\delta(O)=
\frac{\lambda_O+\tanh(\delta)\lambda_{Ob_e}}
{1+\tanh(\delta)},\qquad
\frac{d}{d\delta}\lambda_\delta(O)
=e^{-2\delta}(\lambda_{Ob_e}-\lambda_O).
\tag{12}
\]
For \(O=\sigma_0\) or \(O=\sigma_u\), this derivative vanishes. At the same time the derivative of the amplitude relative to the unperturbed \(G(x)\) equals \(1-G(u)>0\). Finite energy gives the strict inequality \(G(u)<1\). Thus a positive local endpoint response can represent a change of microscopic amplitude while the normalized local spin projection stays fixed.

Nonzero derivatives of the relative coefficient also exist. For a fixed site \(r\), set
\[
D_r=\lambda_{\sigma_r\sigma_0\sigma_u}-G(u).
\]
GKS and the four-point upper bound, followed by the fixed-shift correlation ratio limit, give
\[
0\le D_r\le G(r)+G(r-u),\qquad D_0=D_u=1-G(u).
\]
Thus \(\partial_\delta\lambda_\delta(\sigma_r)|_0=D_r-[1-G(u)]\), which is strictly negative at all sufficiently distant fixed \(r\) whenever \(G(r)\to0\). These derivatives describe the amplitude around a finite defect; they do not differentiate the spatially homogeneous critical family.

## Vanishing contact contribution

Assume the candidate covariance upper bound
\[
G(x)\le C(1+|x|)^{-p},\qquad 0<p<3.
\tag{13}
\]
Take nonnegative compact smooth \(f,h\), a coordinate unit vector \(u\), and define
\[
w_x=c\,a^{3-p/2}f(ax),\qquad
q_z=c^2a^{3-p}h(az),\qquad
X_a=\sum_xw_x\sigma_x,\qquad
E_a=\sum_zq_z[b_z-G(u)],
\]
where \(b_z=\sigma_z\sigma_{z+u}\). Expanding the thermal response yields nonnegative terms
\[
\operatorname{Cov}(X_a^2,E_a)
=\sum_{z,x,y}q_zw_xw_y
\operatorname{Cov}(\sigma_x\sigma_y,b_z).
\tag{14}
\]
GKS supplies nonnegativity. The four-point upper bound gives
\[
\operatorname{Cov}(\sigma_x\sigma_y,b_z)
\le G(x-z)G(y-z-u)+G(x-z-u)G(y-z).
\tag{15}
\]
These inequalities hold in finite free graphs and pass to the prescribed infinite-volume state by finite-spin convergence; they do not require coupling monotonicity of a fourth cumulant.

Let \(\mathcal C_{a,R}\) be the contribution to (14) from tuples for which either \(x\) or \(y\) lies within lattice distance \(R\ge1\) of either endpoint of \(b_z\). For \(1\le R\le a^{-1}\),
\[
\boxed{\qquad
0\le\mathcal C_{a,R}\le C_{f,h}(aR)^{3-p}.
\qquad}
\tag{16}
\]
Indeed, \(F_z:=\sum_yw_yG(y-z)\le C_fa^{p/2}\) uniformly over the macroscopic compact set of energy endpoints, and
\[
\sum_{\operatorname{dist}(x,\{z,z+u\})\le R}
w_x[G(x-z)+G(x-z-u)]
\le C_fa^{3-p/2}R^{3-p}.
\]
Use these bounds in (15), sum \(q_z\) with \(\sum_zq_z=O(a^{-p})\), and use a union bound for the two external labels. This proves (16).

Consequently every shrinking physical collision neighborhood, including \(R=R(a)\to\infty\) with \(aR(a)\to0\), makes a vanishing contribution. A positive normalized thermal response must receive weight from configurations in which the energy edge remains a macroscopic distance from both external spin insertions. The fixed-support derivatives in (11) do not estimate those configurations.

The precise contact scale also follows directly. Put \(g=G(u)\). The part of (14) with \(x=z\) is exactly
\[
S_a=\sum_zq_zw_z(F_{z+u}-gF_z),
\tag{17}
\]
since \(\operatorname{Cov}(\sigma_z\sigma_y,b_z)=G(y-z-u)-gG(y-z)\). If in addition
\[
G(x)=A|x|^{-p}(1+o(1))
\quad\text{uniformly in direction},\qquad A>0,
\]
then, with \(I_pf(z)=\int |z-y|^{-p}f(y)\,dy\),
\[
S_a=c^4A(1-g)a^{3-p}
\int h(z)f(z)I_pf(z)\,dz+o(a^{3-p}).
\tag{18}
\]
The two-point upper bound and \(p<3\) control the integrable singularity in the uniform Riemann-sum limit \(F_z=cAa^{p/2}I_pf(az)+o(a^{p/2})\) on that compact set.

The union of the four possibilities \(x=z,z+u\) and \(y=z,z+u\) has leading term four times (18). More precisely its value is
\[
2(S_a+S'_a)-2(1-g^2)\sum_zq_zw_zw_{z+u},
\]
where \(S'_a=\sum_zq_zw_{z+u}(F_z-gF_{z+u})\) has the same leading asymptotic, and the subtracted overlap is \(O(a^{6-2p})=o(a^{3-p})\). When \(hf\not\equiv0\), the leading coefficient is strictly positive. Thus the nonzero local derivative \(1-g\) is visible at a scale that vanishes in (14).

## Scope

The finite local perturbation in (9) has a fixed support. Differentiation along a homogeneous temperature change would sum over all edges and is not justified by that finite-dimensional argument. The explicit estimate (16) shows why growing a local neighborhood submacroscopically does not repair the missing response lower bound.

Likewise, the strictly positive DLR innovation covariance in (3) is compatible with its zero local odd projection and with the \(L^2\) field equivalence proved previously. Equation (7) locates the failure of the stronger amplified approximation in the exact model. Neither fact controls the full microscopic boundary conditional regression, whose support and coefficients may grow with the observation scale.

There is nevertheless a quantitative extension beyond fixed support. Under \(G(x)\asymp(1+|x|)^{-p}\), \(1<p\le3/2\), the separately proved [current-mixing bound](quantitative-current-mixing.md) gives error \(C_p/\sqrt{\log(N/n)}\) when \(N\ge n^{A_p}\), with \(A_p=1728p^2/(p-1)^7\). Its parity-insertion estimate controls growing bulk or plane odd composites whenever their insertion norm \(K_a=o((\log(1/a))^{1/4})\) and \(n_a^{A_p}\le a^{-\zeta}/2\) for some fixed \(0<\zeta<1\). This is a proved restricted growing-support approximation, independent of Gaussianity and Ursell monotonicity. It does not cover unrestricted boundary regression or supply the rate excluded for the DLR innovation by (7).

## Review

The local-lambda reviewer read the full written proof of (9)–(18) and passed the finite-tilt derivatives, denominator caveat, growing-neighborhood bound, endpoint inclusion-exclusion, and uniform Riemann-sum limit. The Ward route's innovation reviewer read the written proof of (1)–(8) and passed the DLR covariance, arbitrary-weight degree-five coercivity, spectral-measure inequality, and exact scaling variance; the requested missing plus sign in (6) was corrected. The quantitative current extension has its own two independent reviews recorded in the linked note. No positive macroscopic thermal response or Gaussian-exclusion conclusion is claimed.
