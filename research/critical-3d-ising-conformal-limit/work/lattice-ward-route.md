# Lattice Ward route

Status: exact finite-lattice identities and conditional quantitative routes; no restoration of rotations or conformal invariance is proved. Derived and checked 2026-09-29 for the nearest-neighbor spin model in [the problem](../input/problem.md).

## Result

A signed spin-flip operator gives a local Ward residual directly in the prescribed Ising model. Its continuum-generator error is \(O(a^{2-\Delta}+a^{3-2\Delta})\), which vanishes throughout the requested exponent interval. The same construction covers rotations and scalar special-conformal transformations. It reduces symmetry restoration to a definite estimate on a finite-star spin observable, without assuming a continuum action.

The main difficulty is a contact contribution: every individual residual has zero correlation with observables not containing its central spin. Consequently separated-point decay estimates for this residual cannot prove the required cancellation. A proposed global heat-bath norm criterion is rigorously excluded below: its microscopic norm is \(\Theta(a^{-5})\). This failure leaves the cancellation-sensitive inserted criterion open.

## Finite spin identity

Let \(\Lambda\subset\mathbb Z^3\) be a finite free-boundary box and

\[
\mu_\Lambda(\sigma)=Z_\Lambda^{-1}
\exp\!\left(\beta\sum_{\{x,y\}\in E_\Lambda}\sigma_x\sigma_y\right).
\]

Write \(\sigma^x\) for a flip at \(x\), \(h_x=\sum_{y\sim x}\sigma_y\), and

\[
q_x(\sigma)=\frac{\mu_\Lambda(\sigma^x)}{\mu_\Lambda(\sigma)}
=e^{-2\beta\sigma_xh_x}.
\]

For any real matrix \(A\) indexed by \(\Lambda\), set

\[
d_x=A_{xx},\qquad o_x=\sum_{y\ne x}A_{xy}\sigma_y,\qquad
r_x=-\frac12\sigma_x(A\sigma)_x,
\qquad
\mathcal L_A F=\sum_x r_x\,[F(\sigma^x)-F(\sigma)].
\]

The coefficients \(r_x\) may be negative. This is an algebraic operator, not a proposed Markov dynamics or a modification of the Ising Gibbs measure. Directly,

\[
\mathcal L_A\sigma_x=(A\sigma)_x.
\tag{1}
\]

Changing the summation variable \(\sigma\mapsto\sigma^x\) gives

\[
\mathbb E_\Lambda[\mathcal L_A F]
=\mathbb E_\Lambda[F W_A],
\qquad
W_A=\frac12\sum_x
\left[
\sigma_xo_x(1+q_x)+d_x(1-q_x)
\right].
\tag{2}
\]

In particular \(\mathbb E_\Lambda W_A=0\). This is exact at every \(\beta\), including \(\beta_c\), and for every function on the finite configuration space.

The residual is explicitly a local spin polynomial when \(A\) has nearest-neighbor off-diagonal entries:

\[
q_x=\prod_{y\sim x}
\left[\cosh(2\beta)-\sigma_x\sigma_y\sinh(2\beta)\right].
\tag{3}
\]

Thus no new composite field needs to be postulated merely to define it.

## Continuum generator

Use physical coordinates \(y=ax\). For \(v\in C_c^\infty(\mathbb R^3;\mathbb R^3)\), define central differences

\[
(D_{\mu,a}f)_x=\frac{f_{x+e_\mu}-f_{x-e_\mu}}{2a},
\qquad
B_a(v)=\frac12\sum_\mu(V_\mu D_{\mu,a}+D_{\mu,a}V_\mu),
\]

where \(V_\mu\) is multiplication by \(v_\mu(ax)\). Extend the box beyond the support of \(v\) and its neighboring sites. Then \(B_a(v)^T=-B_a(v)\), and

\[
(B_a)_{x,x+e_\mu}
=\frac{v_\mu(ax)+v_\mu(a(x+e_\mu))}{4a}.
\]

For a candidate exponent \(\Delta\), put

\[
A_a(v,\Delta)=B_a(v)
+\operatorname{diag}\left[
\left(\frac{\Delta}{3}-\frac12\right)
\operatorname{div}v(ax)
\right].
\tag{4}
\]

For each fixed smooth test function, central-difference Taylor expansion yields, uniformly on a fixed compact support,

\[
A_a^T f
=T_vf+O(a^2),
\qquad
T_vf=-v\cdot\nabla f+
\left(\frac{\Delta}{3}-1\right)(\operatorname{div}v)f.
\tag{5}
\]

For rotations, take \(v(y)=(-y_2,y_1,0)\) near the test supports; its divergence is zero. For a special conformal generator, take

\[
v_b(y)=2(b\cdot y)y-|y|^2b,
\qquad
\operatorname{div}v_b=6b\cdot y.
\]

The diagonal in (4) is then \((2\Delta-3)b\cdot ax\) near those supports. The expression \(T_{v_b}\) is exactly the test-function adjoint of the scalar primary generator
\(v_b\cdot\nabla+2\Delta\,b\cdot y\).

A compact cutoff may be imposed outside a neighborhood of all test supports. If two matrices agree in every row where some test is nonzero, then their \(\mathcal L_A F\) agree for a product of the corresponding spin smears. Equation (2) makes their inserted residual expectations identical. Thus no limit across a distant cutoff surface is required for this comparison.

## Vanishing product error

Put \(w_a=c\,a^{3-\Delta}\), \(Y_j=\Phi_a(f_j)=w_a\sum_x\sigma_xf_j(ax)\), and \(F=\prod_{j=1}^nY_j\), initially for \(f_j\in C_c^\infty\). Expanding the finite spin-flip increments gives

\[
\mathcal L_AF
=\sum_j\Phi_a(A^Tf_j)\prod_{\ell\ne j}Y_\ell
+\mathcal R_{a,n}.
\tag{6}
\]

For a subset \(S\subset\{1,\ldots,n\}\) of size \(k\ge2\), its exact contribution to the remainder is

\[
(-1)^{k+1}2^{k-1}w_a^k
\left[\sum_x
\sigma_x^{k+1}(A\sigma)_x\prod_{j\in S}f_j(ax)\right]
\prod_{\ell\notin S}Y_\ell.
\tag{7}
\]

The bracket is \(O(a^{-3})\), uniformly over spin configurations, for the matrices (4). To check this, write \(g=\prod_{j\in S}f_j\).

* For even \(k\), its off-diagonal part is
  \(\sum_xg_x\sigma_x(B_a\sigma)_x
  =\frac12\sum_{x,y}(B_a)_{xy}(g_x-g_y)\sigma_x\sigma_y\).
  Nearest-neighbor differences of \(g\) are \(O(a)\), cancelling the \(O(a^{-1})\) matrix entries.
* For odd \(k\), its off-diagonal part is
  \(\sum_xg_x(B_a\sigma)_x=-\sum_x\sigma_x(B_ag)_x\),
  and \(B_ag=O(1)\).
* The diagonal part is a sum of \(O(1)\) terms over \(O(a^{-3})\) sites.

Assuming uniform absolute moments of the lower-order smears, (7) therefore gives

\[
|\mathbb E\mathcal R_{a,n}|
\le C\sum_{k=2}^n a^{k(3-\Delta)-3}
=O(a^{3-2\Delta}).
\tag{8}
\]

These lower-moment bounds follow conditionally from the moment convergence required by the problem. Equation (5) also gives the deterministic smear error
\(|\Phi_a(A_a^Tf-T_vf)|\le C_fa^{2-\Delta}\).
Combining these facts proves the conditional identity

\[
\mathbb E[W_{A_a}F]
=\sum_j
\mathbb E\!\left[
\Phi_a(T_vf_j)\prod_{\ell\ne j}\Phi_a(f_\ell)
\right]
+O(a^{2-\Delta}+a^{3-2\Delta}).
\tag{9}
\]

All identities pass first from free finite boxes to the specified free state: at fixed \(a\), every observable here depends on finitely many spins. The estimates use no change in \(\beta_c\), coupling, or Gibbs prescription.

Consequently, if the stipulated joint moment limit exists and

\[
\mathbb E_{\beta_c}^{\mathrm f}
\left[W_{A_a(v,\Delta)}\prod_j\Phi_a(f_j)\right]\longrightarrow0
\tag{10}
\]

for all the required tests and generators, then its moments satisfy the corresponding Ward identity. For rotation generators this gives full continuous rotational covariance of the moment kernels by integration along rotations. For special conformal generators it gives the scalar identity used in the [finite Möbius lemma](conformal-bridge.md#finite-möbius-lemma), once smoothness and similarity covariance are established. This proves no existence or non-Gaussianity statement about the limit.

## Contact obstruction

Let \(w_{A,x}\) denote the \(x\)-summand in (2). Conditional on all spins except \(\sigma_x\),

\[
\mathbb E[w_{A,x}\mid\sigma_{\Lambda\setminus\{x\}}]=0.
\tag{11}
\]

One proof uses the two conditional probabilities and their flip ratio \(q_x\). Equivalently, with \(t_x=\tanh(\beta h_x)\),

\[
w_{A,x}
=\frac{(o_x+d_xt_x)(\sigma_x-t_x)}{1-t_x^2}.
\tag{12}
\]

Thus \(\mathbb E[w_{A,x}\prod_j\sigma_{z_j}]=0\) whenever none of the \(z_j\) equals \(x\). A separated-point scaling-dimension estimate for \(w_{A,x}\) is therefore empty information. Inserting the smeared product in (10) sums the contact terms over macroscopically many sites, and that collective contribution need not vanish.

This rules out the shortcut “the residual has no separated-point correlations, therefore the Ward identity holds.” A viable stress-tensor route must control these contacts and show the correct symmetric stress response; conformal covariance additionally requires the appropriate trace or improvement identity.

## Autocorrelation obstruction

One initially plausible approach was a quantitative bound independent of the particular external test functions. In a finite free box, use the reversible heat-bath generator with fixed per-site rate convention

\[
(\mathcal KF)(\sigma)=
\sum_x\frac{1-\sigma_xt_x}{2}
[F(\sigma^x)-F(\sigma)].
\]

It preserves exactly the same Ising measure. On its mean-zero subspace define

\[
\Xi_{\Lambda,a}(v,\Delta)
=\left\langle W_{A_a},(-\mathcal K)^{-1}W_{A_a}\right\rangle_\Lambda
=\int_0^\infty
\mathbb E_\Lambda[W_{A_a}(\sigma(0))W_{A_a}(\sigma(t))]\,dt.
\tag{13}
\]

Finite irreducibility makes the inverse and integral well defined. The Dirichlet form and Cauchy–Schwarz give

\[
|\mathbb E_\Lambda[FW_{A_a}]|^2
\le
\mathcal E_\Lambda(F,F)\,\Xi_{\Lambda,a},
\qquad
\mathcal E_\Lambda(F,F)
=\frac12\sum_x
\mathbb E_\Lambda\!\left[
\frac{1-\sigma_xt_x}{2}
(F(\sigma^x)-F(\sigma))^2
\right].
\tag{14}
\]

The spin-flip increment of each smear is \(O(a^{3-\Delta})\). The required moments are uniform over finite free boxes: dominate each \(|f_j|\) by a fixed nonnegative smooth compactly supported function, expand its even smear moments, and use Griffiths monotonicity to bound each finite-free-box even spin correlation by its infinite-free-state counterpart. The stipulated infinite-state moment convergence therefore supplies the bounds, including all moments through order \(2n-2\) needed for a degree-\(n\) probe. Summing the Dirichlet form over \(O(a^{-3})\) sites proves

\[
\mathcal E_\Lambda(F,F)=O(a^{3-2\Delta}).
\tag{15}
\]

Hence a volume-uniform bound

\[
\sup_{\Lambda}
\Xi_{\Lambda,a}(v,\Delta)=o(a^{2\Delta-3}),
\tag{16}
\]

over sufficiently large free boxes containing the fixed physical supports, would imply (10). However, (16) is impossible for the present microscopic score whenever \(\beta>0\), \(v\) is nonzero, and \(\Delta>-1\). In fact there are constants independent of \(a\) and of sufficiently large free boxes such that

\[
c_1a^{-5}\le\Xi_{\Lambda,a}(v,\Delta)\le c_2a^{-5}.
\tag{UV}
\]

**Proof of the lower bound.** Put \(C_\beta=\cosh(2\beta)\), \(S_\beta=\sinh(2\beta)\). Expand \(W_A\) in the unique multilinear spin basis, using (3) and \(\sigma_x^2=1\). Each residual is supported in a seven-site nearest-neighbor star and is invariant under simultaneous spin reversal, so its multilinear degree is even and at most six. For an interior center \(x\) and one neighbor \(z\), the coefficient of

\[
P_{x,z}=\sigma_x\prod_{\substack{y\sim x\\y\ne z}}\sigma_y
\]

is exactly

\[
\kappa_{x,z}
=\frac12\left[
S_\beta^4\left(
C_\beta^2\sum_{y\ne x}(B_a)_{xy}-(B_a)_{xz}
\right)
+C_\beta S_\beta^5d_x
\right].
\tag{UV1}
\]

The two off-diagonal contributions come from the fourth- and sixth-order terms of (3). The diagonal contribution has a positive sign because the fifth-order term of \(q_x\) has a negative sign in \(-d_xq_x/2\).

The off-diagonal row sum is \(O(1)\), and \(d_x=O(1)\). On an open physical patch where \(|v_\mu|\) is bounded below, choose \(z=x+e_\mu\). Then
\((B_a)_{xz}=v_\mu(ax)/(2a)+O(1)\), so
\(|\kappa_{x,z}|\ge c/a\) for small \(a\).

The monomial \(P_{x,z}\) has a unique center: its support contains one site of one lattice parity and five sites of the other parity. A different nearest-neighbor star cannot produce the same centered six-site support; a six-neighbor monomial without its center has all sites of one parity. Since the entire polynomial has degree at most six, no larger monomial can reduce to \(P_{x,z}\) upon fixing exterior spins.

Choose \(\asymp a^{-3}\) such centers in the patch, separated by at least seven lattice steps, and take their seven-site star blocks. Conditional on every spin outside these blocks, their Gibbs measures are independent. Each block's conditional density relative to the uniform spin measure is at least \(e^{-72\beta}\): an interior seven-site star has six internal and thirty outgoing bonds.

Every monomial of \(W_A\) has graph diameter at most two. After exterior conditioning, \(W_A\) therefore decomposes into a constant plus one polynomial for each independent block. Each block polynomial retains the coefficient \(\kappa_{x,z}\). Comparison with uniform measure and orthogonality of the multilinear spin basis imply that its conditional variance is at least a constant times \(\kappa_{x,z}^2\). The conditional-variance identity now gives

\[
\operatorname{Var}_\Lambda W_A\ge c a^{-3}a^{-2}=c a^{-5}.
\tag{UV2}
\]

A single spin flip affects only boundedly many local summands of \(W_A\), each of size \(O(a^{-1})\). There are \(O(a^{-3})\) active sites, so
\(\mathcal E_\Lambda(W_A,W_A)\le C a^{-5}\).
Spectral Cauchy–Schwarz for the positive operator \(-\mathcal K\) gives

\[
\Xi_{\Lambda,a}\ge
\frac{(\operatorname{Var}_\Lambda W_A)^2}
{\mathcal E_\Lambda(W_A,W_A)}
\ge c a^{-5}.
\]

**Proof of the upper bound.** Let \(\gamma_x=(1-\sigma_xt_x)/2\). At fixed finite \(\beta\), \(\gamma_x\) is uniformly bounded below by \(1/(1+e^{12\beta})\). The exact signed-generator identity and weighted Cauchy–Schwarz give, for any \(F\),

\[
|\mathbb E_\Lambda[W_AF]|^2
\le 2\left(\sum_x\mathbb E_\Lambda\frac{r_x^2}{\gamma_x}\right)
\mathcal E_\Lambda(F,F).
\]

The parenthesized sum is \(O(a^{-5})\). Taking the variational supremum over \(F\) proves the upper bound in (UV), without a spectral-gap estimate.

Since \(a^{-5}/a^{2\Delta-3}=a^{-2\Delta-2}\to\infty\) when \(\Delta>-1\), the proposed rate (16) is decisively ruled out. This is a failed estimate for the raw microscopic score, not a failure of the desired Ising limit.

There is a second check on its excessive strength. A global norm bound like (16) would imply the Ward identity for every smear, including one supported outside the region where the cutoff \(v\) is a true conformal generator. With the requested two-point kernel, choose \(x\) in a rotation patch and \(y\) outside \(\operatorname{supp}v\). Then

\[
v(x)\cdot\nabla_x|x-y|^{-2\Delta}
=-2\Delta\,v(x)\cdot(x-y)|x-y|^{-2\Delta-2}
\]

is nonzero for suitable \(y\). Smooth bumps at those points give a nonzero limiting inserted residual. Thus even apart from microscopic noise, a fixed compact cutoff cannot become a global symmetry for arbitrary probes. Criterion (10) is restricted to tests where the cutoff equals the desired generator; it remains unaffected by this objection.

## Exact Gaussian lift

An independent representation exposes a different obstruction. Write \(J=\beta\,\mathrm{Adj}_\Lambda\), choose \(\alpha>6\beta\), and set \(M=\alpha I+J\), \(Q=M^{-1}\), \(m_0=\alpha+6\beta\). The joint weight

\[
\exp[-\phi^TQ\phi/2+\phi\cdot\sigma]
\]

has precisely the Ising spin marginal, because Gaussian integration produces
\(\exp(\sigma^TM\sigma/2)\) and its diagonal term is constant. Its continuous marginal has

\[
S(\phi)=\frac12\phi^TQ\phi-\sum_x\log\cosh\phi_x.
\]

Under this exact coupling,
\(\phi=M\sigma+\eta\), where \(\eta\sim N(0,M)\) is independent of \(\sigma\). For
\(\Psi_a(f)=(c/m_0)a^{3-\Delta}\sum_xf(ax)\phi_x\),
the difference from \(\Phi_a(f)\) has deterministic part \(O(a^{2-\Delta})\) and Gaussian variance \(O(a^{3-2\Delta})\), for support away from the box boundary. Thus this lift preserves the proposed smeared limit and its moments if the stipulated spin moment bounds hold.

For every antisymmetric real matrix \(L\), ordinary finite-dimensional integration by parts gives

\[
\mathbb E[dF(L\phi)]=\mathbb E[F R_L],
\qquad
R_L=\frac12\phi^T[Q,L]\phi
-\sum_x\tanh\phi_x(L\phi)_x.
\tag{17}
\]

Take the uncut lattice rotation \(L=X_1D_{2,a}-X_2D_{1,a}\), where \(X_j\) is multiplication by \(ax_j\). In the infinite-lattice bulk,

\[
[M,L]=0
\tag{18}
\]

exactly: \([\mathrm{Adj},X_j]=2a^2D_{j,a}\), and the mixed terms cancel. On a rectangular free box, with \(P_j\) the upper-face projector minus the lower-face projector,

\[
[M,L]=\frac{\beta}{a}(X_1P_2-X_2P_1),
\qquad
[Q,L]=-Q[M,L]Q.
\tag{19}
\]

The remaining bulk issue is the failure of a discrete chain rule for \(U=\log\cosh\). On an oriented bond put

\[
B(s,t)=\frac{t-s}{2}[U'(s)+U'(t)]-[U(t)-U(s)],
\qquad
H(t)=U(t)-\frac12tU'(t).
\]

The exact identity

\[
\frac12[U'(s)t-U'(t)s]=H(t)-H(s)+B(s,t)
\]

rewrites the potential term in (17) as a sum of \(v_\mu(ax)B(\phi_x,\phi_{x+e_\mu})/a\), plus explicit telescoping boundary terms, for \(v=(-y_2,y_1,0)\). Although

\[
|B(s,t)|\le\frac{\|U'''\|_\infty}{12}|t-s|^3
=\frac{|t-s|^3}{9\sqrt3},
\]

microscopic increments do not shrink:

\[
\operatorname{Var}(\phi_x-\phi_{x+e_\mu}\mid\sigma)=2(\alpha-\beta).
\tag{20}
\]

Therefore the disappearance of the Gaussian component after smearing does not justify dropping the nonlinear lattice defect. Inserted cancellations or renormalization estimates are still required. Neither the separate free-box boundary terms nor the infinite uncut sums in this discussion may be discarded without estimates. Compactly supported generators avoid defining those sums but retain their total residual in (17).

## Anisotropy comparison

The elementary nearest-neighbor symbol has the expansion

\[
\frac{2}{a^2}\sum_\mu(1-\cos ap_\mu)
=|p|^2-\frac{a^2}{12}\sum_\mu p_\mu^4+O(a^4|p|^6).
\]

In dimension three,
\(H_4(p)=\sum_\mu p_\mu^4-\frac35|p|^4\)
is harmonic and isolates the first nonspherical cubic invariant. This identifies a candidate lattice anisotropy channel, not its interacting scaling dimension. Bounds on the bare quadratic symbol alone do not control (2) or (17).

[Campostrini–Pelissetto–Rossi–Vicari, cond-mat/9705086](https://arxiv.org/abs/cond-mat/9705086) study spatial anisotropy using series and field-theory methods, explicitly starting with critical behavior characterized by a rotationally invariant fixed point. Their estimates motivate anisotropy irrelevance but do not establish the residual bound for this fixed Ising model. [Capponi et al., 1612.07721](https://arxiv.org/abs/1612.07721) study lattice translation Ward identities and stress-tensor renormalization in a three-dimensional scalar theory. That provides a methodological comparison; it is not a theorem constructing the present spin model's stress tensor.

Using conformal spin bounds to declare the \(H_4\) channel irrelevant would assume the symmetry currently being sought. The present route leaves the inserted cancellation (10) as the concrete target. A projected or renormalized score, or a contact-sensitive symmetric-stress decomposition, would be needed to remove the microscopic obstruction; the raw norm criterion (16) must not be reused.

## Check

Independent subagents verified (2), the diagonal term in (4), the antisymmetry gain in (8), and the Gaussian-lift signs, commutator, and bond defect. A second review checked the heat-bath inverse, time-integral and Dirichlet conventions and required the explicit volume-uniform moment justification. Further independent review identified both obstructions to (16); the coefficient (UV1), separated-block variance bound and spectral inequality were checked independently before replacing the proposed criterion by the failed-route record above.

The durable standard-library script [ward-check.py](ward-check.py) uses exact rational arithmetic at \(e^\beta=2\). It checks (2) and (6)–(7) over all 256 configurations of a free \(2\times2\times2\) box, with a discretized special-conformal matrix and rational \(\Delta=7/10\). It also checks every omitted-neighbor coefficient in (UV1) by enumeration of all 128 seven-site-star states, with arbitrary rational off-diagonal entries and a nonzero diagonal. Run it from the research unit with:

    uv run --no-project python work/ward-check.py

Both enumerations passed exactly. They verify finite algebraic signs and normalization at the stated parameter; the displayed proofs establish the general identities and obstruction.
