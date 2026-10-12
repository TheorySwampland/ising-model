# Thermal matrix response of the odd transfer mode

Date: 2026-10-12. Batch baseline: `5bde89b9`. The complete [entry](../ENTRY.md) was reread. This note addresses the missing relation between the actual vacuum energy spectrum and the thermal matrix element of a spin excitation. It derives a finite-cylinder relation for the original Ising transfer matrix, retaining its eigenvector, pressure, source-overlap, and pole normalizers. It does not obtain an area-uniform inequality for the full three-dimensional mass.

On a transverse square torus with \(A=L^2\) sites, let \(\lambda_0\) be the Perron eigenvalue of the symmetric transfer matrix, and \(\lambda_1\) its leading odd eigenvalue. Put

\[
r=\lambda_1/\lambda_0,\qquad
m_L=-\log r,\qquad
\tau_L=r+r^{-1}-2,\qquad
p_L=A^{-1}\log\lambda_0.
\]

The odd eigenvalue is simple and visible to every nonzero nonnegative spin source; the Walsh proof below establishes this rather than assuming an isolated finite-volume odd branch. Let \(f\) be its eigenfunction in the actual Doob transfer chain, normalized by \(E_\pi f^2=1\), and let \(\rho\) denote that chain's stationary pair law. The exact martingale-score argument proves

\[
\boxed{
(r')^2\le A p_L''(\beta)\,J_L,
\qquad
J_L=E_\rho[f(s)^2f(t)^2]-r^2E_\pi f^4
\le(1-r^2)E_\pi f^4.
}
\tag{R1}
\]

The score variance is exactly the vacuum thermal susceptibility per longitudinal step. The factor \(1-r^2\) improves the raw pair-observable Cauchy–Schwarz bound, and its proof uses the original transfer chain, not an independently chosen quantum Hamiltonian. Equivalently,

\[
\boxed{
(\tau_L')^2
\le A p_L''(\beta)\frac{(1-r^2)^3}{r^4}E_\pi f^4.
}
\tag{R2}
\]

The transverse area in (R1)–(R2) remains present. The preceding bulk result \(m_\beta p''(\beta)\to0\) therefore does not by itself turn these finite-cylinder inequalities into a bound on the bulk spin-pole derivative.

There is a second exact native description. In Walsh variables the even and odd transfer blocks are positive parity kernels. Toggling one transverse site identifies the odd kernel with a one-column diagonal Feynman–Kac tilt of the even one. This exposes a concrete change of measure behind the odd diagonal energy insertion. Half of the corresponding interpolation is physical column heating up to infinite coupling; continuing it reaches transmission parameters greater than one. The original vacuum estimates for couplings at most \(\beta_c\) do not control that full interpolation.

## Finite-cylinder thermal score bridge

The following identities concern the actual ferromagnetic Ising transfer matrix on a fixed finite transverse section. They give a response estimate involving the vacuum thermal curvature and a normalized odd-eigenfunction innovation. The estimate retains the transverse area explicitly. It does not provide a bound uniform in that area or justify differentiating a transverse exhaustion limit.

### Transfer normalization

Let the transverse section have \(A\) sites, and write its spin configurations as \(s,t\in\{-1,1\}^A\). Let \(H_\parallel(s)\) be the sum of tangential nearest-neighbor spin products, using free or periodic transverse boundary conditions and no external field. For homogeneous coupling and transfer in the remaining direction, set

\[
B(s,t)=\frac12H_\parallel(s)+\sum_{x=1}^{A}s_xt_x+\frac12H_\parallel(t),
\qquad
T_\beta(s,t)=e^{\beta B(s,t)}.
\tag{M1}
\]

Thus \(B\) is the energy assigned to one transfer slab, including half the tangential energy of each bounding layer. It is independent of \(\beta\). Take \(\beta>0\). The matrix \(T_\beta\) is symmetric, entrywise positive, and positive definite: it is a positive diagonal congruence of the tensor product of the matrices \((e^{\beta ab})_{a,b\in\{-1,1\}}\), whose eigenvalues are \(2\cosh\beta\) and \(2\sinh\beta\).

Let \(\lambda_0>0\) be its Perron eigenvalue, and normalize its positive eigenvector by \(\langle v_0,v_0\rangle=1\). Define

\[
R=\frac{T_\beta}{\lambda_0},
\qquad
P(s,t)=\frac{R(s,t)v_0(t)}{v_0(s)},
\qquad
\pi(s)=v_0(s)^2,
\qquad
\rho(s,t)=\pi(s)P(s,t)=v_0(s)R(s,t)v_0(t).
\tag{M2}
\]

Then \(P\) is a reversible Markov kernel, \(\pi\) is its stationary probability, and \(\rho\) is the symmetric stationary pair law. Multiplication by \(v_0\) identifies \(L^2(\pi)\) unitarily with the transfer Hilbert space. In particular, \(P\) is positive definite on \(L^2(\pi)\), and its constant eigenfunction has eigenvalue one.

Write

\[
\ell_A=\log\lambda_0,
\qquad
p_A=\frac{\ell_A}{A},
\qquad
a=\ell_A'=E_\rho B,
\qquad
C(s,t)=B(s,t)-a,
\qquad
Q=R'.
\tag{M3}
\]

The derivative here and below changes the homogeneous coupling at fixed transverse section. Direct differentiation gives \(Q(s,t)=R(s,t)C(s,t)\), so \(\langle v_0,Qv_0\rangle=0\).

### Vacuum curvature and ground-state score

The inverse of \(I-R\) below is taken on \(v_0^\perp\); the inverse of \(I-P\) is taken on the mean-zero subspace of \(L^2(\pi)\). Differentiating \(Rv_0=v_0\), with \(\langle v_0,v_0'\rangle=0\), yields

\[
v_0'=(I-R)^{-1}Qv_0.
\qquad
b(s):=E_\rho[C(s,t)\mid s]
=\frac{(Qv_0)(s)}{v_0(s)},
\qquad
u(s):=\frac{v_0'(s)}{v_0(s)}=(I-P)^{-1}b(s).
\tag{M4}
\]

Both \(b\) and \(u\) have zero \(\pi\)-mean. Let

\[
\operatorname{Dir}(g,h)
=\langle g,(I-P)h\rangle_\pi
=\frac12E_\rho[(g(s)-g(t))(h(s)-h(t))],
\qquad
\operatorname{Dir}(g)=\operatorname{Dir}(g,g).
\tag{M5}
\]

Twice differentiating the Perron eigenvalue gives the exact thermal curvature

\[
\begin{aligned}
H_A:=\ell_A''
&=\operatorname{Var}_\rho(B)
  +2\langle Qv_0,(I-R)^{-1}Qv_0\rangle\\
&=\operatorname{Var}_\rho(B)
  +2\langle b,(I-P)^{-1}b\rangle_\pi\\
&=\operatorname{Var}_\rho(B)+2\operatorname{Dir}(u)
=A p_A''.
\end{aligned}
\tag{M6}
\]

For completeness, \(T_\beta''(s,t)=B(s,t)^2T_\beta(s,t)\). The Perron second-derivative formula therefore supplies \(E_\rho B^2\), and subtracting \((\ell_A')^2\) gives the variance in (M6). The remaining term is \(2\langle v_0',Qv_0\rangle\), which gives the displayed resolvent after (M4).

This resolvent involves genuine vacuum-to-even-state weights. Indeed, \(v_0\) is spin-flip even, and \(Q\) preserves spin-flip parity. If \(\{v_\alpha\}\) is an orthonormal eigenbasis of \(R\), with eigenvalues \(r_\alpha\) and \(r_0=1\), its contribution is

\[
2\langle Qv_0,(I-R)^{-1}Qv_0\rangle
=2\sum_{\substack{\alpha\ne0\\v_\alpha\text{ even}}}
\frac{|\langle v_\alpha,Qv_0\rangle|^2}{1-r_\alpha}.
\tag{M7}
\]

The contact term \(\operatorname{Var}_\rho(B)\) remains part of \(H_A\); it is not discarded or absorbed into a purported odd-state matrix element.

### Markov score

Differentiate the transition probability, rather than the stationary pair probability. Its score is

\[
S(s,t):=\partial_\beta\log P(s,t)
=C(s,t)+u(t)-u(s).
\tag{M8}
\]

The conditional mean vanishes exactly:

\[
E_\rho[S(s,t)\mid s]
=b(s)+(Pu)(s)-u(s)=0.
\tag{M9}
\]

Since \(C\) is symmetric and \(u(t)-u(s)\) is antisymmetric under interchange of \(s,t\), their inner product in \(L^2(\rho)\) is zero. Hence

\[
E_\rho S^2
=\operatorname{Var}_\rho(B)
  +E_\rho(u(t)-u(s))^2
=H_A.
\tag{M10}
\]

Thus the conditional transition Fisher information is exactly the cylinder thermal curvature. The stationary pair score is instead \(C+u(s)+u(t)\); interchanging those two scores would change the argument.

### Odd-eigenfunction innovation

At a parameter where a normalized spin-flip odd eigenpair can be chosen differentiably, let

\[
Rv_1=rv_1,
\qquad
\langle v_1,v_1\rangle=1,
\qquad
f=\frac{v_1}{v_0},
\qquad
Pf=rf,
\qquad
E_\pi f=0,
\qquad
E_\pi f^2=1,
\qquad
m_A=-\log r.
\tag{M11}
\]

Here \(0<r<1\). A simple odd eigenvalue suffices. At a degeneracy, the identities apply to a differentiable eigenbranch after diagonalizing the perturbation within that eigenspace; no global differentiability through crossings is asserted for an arbitrary odd branch. For the leading odd branch of the connected square transverse torus, the positive Walsh construction below proves simplicity and analyticity for every \(\beta>0\). The normalization \(E_\pi f^2=1\) is retained throughout.

The finite-dimensional Feynman--Hellmann identity and the pair representation give

\[
\begin{aligned}
r'
&=\langle v_1,Qv_1\rangle
=E_\rho[C(s,t)f(s)f(t)]\\
&=E_\rho[S(s,t)f(s)f(t)]\\
&=E_\rho\big[S(s,t)f(s)(f(t)-rf(s))\big].
\end{aligned}
\tag{M12}
\]

The second equality between scores uses symmetry: the product \(f(s)f(t)\) is symmetric, so its inner product with \(u(t)-u(s)\) vanishes. The last equality uses (M9), which makes \(E_\rho[Sf(s)^2]=0\). In particular, no derivative of an arbitrarily normalized excitation observable has been substituted for the eigenvalue derivative.

Set

\[
M_4=E_\pi f^4,
\qquad
M_{22}=E_\rho[f(s)^2f(t)^2],
\qquad
D=\operatorname{Dir}(f^2)=M_4-M_{22}.
\tag{M13}
\]

Since \(E[f(t)\mid s]=rf(s)\), the innovation in (M12) has squared norm

\[
\begin{aligned}
J_A
&:=E_\rho\big[f(s)^2(f(t)-rf(s))^2\big]\\
&=M_{22}-r^2M_4
=(1-r^2)M_4-D
\ge0.
\end{aligned}
\tag{M14}
\]

Cauchy--Schwarz now proves the exact finite-cylinder bridge

\[
\boxed{
r'^2\le H_AJ_A,
\qquad
m_A'^2\le\frac{A p_A''}{r^2}
\big[(1-r^2)M_4-\operatorname{Dir}(f^2)\big]
\le\frac{A p_A''(1-r^2)M_4}{r^2}.
}
\tag{M15}
\]

The right side of the first bound contains the actual vacuum curvature (M6)--(M7). Its second factor is an actual normalized odd-state innovation. A spectral-gap factor is gained compared with the raw pair variance, but \(A\) has not disappeared. Since \(\tau_A=r+r^{-1}-2\) has derivative \(\tau_A'=-(1-r^2)r'/r^2\), (M15) also proves the squared-mass form (R2).

### Dirichlet refinement

Expanding the fourth power and using \(E_\rho[f(s)^3f(t)]=rM_4\) gives

\[
K:=E_\rho(f(s)-f(t))^4
=2M_4-8rM_4+6M_{22}
=8(1-r)M_4-6D.
\tag{M16}
\]

Consequently,

\[
\operatorname{Dir}(f^2)
=\frac43(1-r)M_4-\frac16K
\le\frac43(1-r)M_4.
\tag{M17}
\]

There is also a direct symmetric-score formulation. The identity \(2f(s)f(t)=f(s)^2+f(t)^2-(f(s)-f(t))^2\) gives

\[
r'=\langle b,f^2\rangle_\pi
-\frac12\operatorname{Cov}_\rho\big(B,(f(s)-f(t))^2\big)
=\operatorname{Dir}(u,f^2)
-\frac12\operatorname{Cov}_\rho\big(B,(f(s)-f(t))^2\big).
\tag{M18}
\]

Writing \(V=\operatorname{Var}_\rho(B)\), one obtains

\[
|r'|
\le\sqrt{\frac{H_A-V}{2}\,\operatorname{Dir}(f^2)}
 +\frac12\sqrt{V\,\operatorname{Var}_\rho((f(s)-f(t))^2)}.
\tag{M19}
\]

All factors in this refinement have specified measures and normalizations. In particular, the ground-state score is not dropped when centering the slab energy.

### Area obstruction and exact Ising benchmark

The raw pair variance obeys an exact lower bound in the actual finite-cylinder model. Because \(P\) is positive on \(L^2(\pi)\) and \(E_\pi f^2=1\),

\[
\begin{aligned}
\Gamma_A
&:=\operatorname{Var}_\rho(f(s)f(t))
=M_{22}-r^2\\
&=1-r^2+\langle f^2-1,P(f^2-1)\rangle_\pi
\ge1-r^2.
\end{aligned}
\tag{M20}
\]

Thus \(\Gamma_A\) cannot supply an inverse-area factor along any exhaustion for which \(r\) tends to a number strictly below one. The improved \(J_A\) in (M14) need not supply that factor either, even when \(M_4\) is uniformly bounded.

An exact ferromagnetic Ising benchmark makes this last issue explicit. Set the tangential coupling to zero, retain \(A\) independent vertical chains, and differentiate their common vertical coupling \(\beta\). This is an anisotropic benchmark, not the homogeneous three-dimensional target and not a counterexample to its conjectured conclusion. In this model,

\[
\lambda_0=(2\cosh\beta)^A,
\qquad
v_0(s)=2^{-A/2},
\qquad
r=\tanh\beta,
\qquad
f(s)=\frac1{\sqrt A}\sum_{i=1}^A s_i.
\tag{M21}
\]

The eigenvalue \(r\) is degenerate, but this displayed eigenfunction is normalized and differentiable, and the whole corresponding eigenspace has the same eigenvalue derivative. Direct independent-pair moments give

\[
\begin{gathered}
M_4=3-\frac2A,
\qquad
M_{22}=1+2\left(1-\frac1A\right)r^2,
\qquad
\Gamma_A=1+\left(1-\frac2A\right)r^2,\\
J_A=1-r^2,
\qquad
H_A=A(1-r^2),
\qquad
r'=1-r^2.
\end{gathered}
\tag{M22}
\]

Accordingly, the first inequality in (M15) reads \((1-r^2)^2\le A(1-r^2)^2\): it loses exactly the area \(A\), despite \(M_4\le3\).

In this same benchmark the missing factor is visible as an energy-sector projection. Put \(\tau_i=s_it_i\), so the \(\tau_i\) are independent under \(\rho\), each with mean \(r\), and let

\[
\mathcal E=\operatorname{span}\{\tau_i-r:1\le i\le A\}
\subset L^2(\rho),
\qquad
C=\sum_{i=1}^A(\tau_i-r).
\tag{M23}
\]

Here \(b=u=0\), so \(S=C\). With \(F=f(s)f(t)\), the off-diagonal terms \(s_it_j\), \(i\ne j\), are orthogonal to every \(\tau_k-r\). Hence orthogonal projection onto \(\mathcal E\) gives

\[
\Pi_{\mathcal E}(F-r)=\frac CA,
\qquad
\left\|\Pi_{\mathcal E}(F-r)\right\|_{L^2(\rho)}^2
=\frac{1-r^2}{A}.
\tag{M24}
\]

The same projection holds for the innovation \(f(s)(f(t)-rf(s))\), because its subtracted term is orthogonal to each centered bond variable. Projecting before Cauchy--Schwarz therefore recovers \(r'^2=(1-r^2)^2\) exactly. This computation isolates the additional estimate a general area-uniform argument would need: control of the normalized excitation's component seen by energy observables. A bound on its total fourth moment alone does not give this projection estimate.

### Fourth-moment limitation

No area-uniform bound on \(M_4\) is proved here. Ordinary spin Lebowitz inequalities do not apply to a conditional-replica representation without an additional argument. Indeed, for four independently sampled endpoints conditional on a common starting layer,

\[
\pi(s)\prod_{i=1}^4P^n(s,t_i)
=\lambda_0^{-4n}v_0(s)^{-2}
\prod_{i=1}^4\big[T_\beta^n(s,t_i)v_0(t_i)\big].
\tag{M25}
\]

The reciprocal root weight is essential. Writing \(T(s,t)=e^{U(s)/2+V(s,t)+U(t)/2}\) and \(q(s)=e^{-U(s)/2}v_0(s)\), the four initial transfer factors and \(v_0^{-2}\) combine to the central weight \(e^{U(s)}q(s)^{-2}\). Ferromagnetism of the original transfer matrix does not by itself permit deleting this compensation or treating it as another ferromagnetic interaction. For example, the elementary ferromagnetic partial partition function \(q(s_1,s_2)=2\cosh[J(s_1+s_2)]\) has an effective pair coefficient \(\tfrac12\log\cosh(2J)>0\), while \(q^{-2}\) contributes the negative coefficient \(-\log\cosh(2J)\). This example explains the limitation of the replica argument; it makes no claim that the normalized odd eigenfunction of the target model violates a fourth-moment bound.

### Transverse exhaustion limitation

Every displayed response identity above is a finite-cylinder identity at fixed \(A\). To apply it to the infinite-volume spin mass, one must separately identify an appropriate spin-visible odd eigenbranch, establish the required mass convergence under the chosen transverse exhaustion, and justify any passage of derivatives or integrated response estimates to that limit. Pointwise convergence of eigenvalues or of pressures alone does not justify convergence of their derivatives.

Even if \(r_A\to e^{-m_\beta}<1\) and \(p_A''\to p''(\beta)<\infty\) at a fixed subcritical temperature are supplied independently, (M15) still contains \(A J_A\). Neither \(J_A=O(A^{-1})\) nor a corresponding energy-sector projection estimate has been obtained for the homogeneous model. The proposed use of a cylinder whose transverse length is comparable to \(m_\beta^{-1}\) would also require uniform finite-size mass comparison, thermal-curvature control, and careful treatment of the changing cylinder size; these are additional inputs, not consequences of the score calculation.

The result established here is therefore the finite-cylinder bridge (M15), with the exact vacuum curvature, excitation normalization, and area dependence preserved. The infinite-volume spin-pole response link remains unresolved. No independent review is claimed.

## Native parity transfer and the missing thermal matrix element

Work first on an infinite cylinder with square transverse torus \(\mathbb T_L^2\), \(L\ge3\), and \(A=L^2\) spins in a layer. Its horizontal graph has \(2A\) undirected nearest-neighbor bonds. The common inverse temperature is \(\beta>0\), with

\[
U(\sigma)=\sum_{\{x,y\}\in E_h}\sigma_x\sigma_y,
\qquad
T_\beta(\sigma,\tau)
=\exp\!\left\{\beta\left[\tfrac12U(\sigma)
+\sum_x\sigma_x\tau_x+\tfrac12U(\tau)\right]\right\}.
\tag{P1}
\]

Thus \(T=DBD\), with \(D(\sigma)=e^{\beta U(\sigma)/2}\) and \(B(\sigma,\tau)=e^{\beta\sum_x\sigma_x\tau_x}\). The transfer matrix is symmetric and positive definite. Its top eigenvalue \(\Lambda_e\) is simple, with a normalized strictly positive eigenvector \(v_e\); global spin flip makes that vector even.

### Positive Walsh sector

In the orthonormal Walsh basis indexed by subsets \(S\subset\mathbb T_L^2\), put

\[
t=\tanh\beta,\qquad z=\log t<0,
\qquad
Z_Q(t)=\sum_{\substack{\eta\subset E_h\\\partial\eta=Q}}t^{|\eta|}.
\tag{P2}
\]

The vertical matrix \(B\) is diagonal, with eigenvalue \((2\cosh\beta)^At^{|S|}\), and the \((S,T)\) entry of \(D^2\) is \((\cosh\beta)^{2A}Z_{S\triangle T}(t)\). Consequently the positive matrix

\[
W=B^{1/2}D^2B^{1/2}
=c_A(\beta)K_t,
\quad c_A(\beta)=2^A(\cosh\beta)^{3A},
\]

\[
K_t(S,T)=t^{(|S|+|T|)/2}Z_{S\triangle T}(t)
\tag{P3}
\]

has the same eigenvalues as \(T\). The equality follows from the factorizations \(T=CC^{\mathsf T}\), \(W=C^{\mathsf T}C\), where \(C=DB^{1/2}\).

The matrix \(K_t\) preserves the parity of \(|S|\). Both parity blocks are entrywise strictly positive: for any two subsets of the same parity, their symmetric difference is the boundary of an edge set in the connected horizontal graph. Let their Perron roots be \(\kappa_e,\kappa_o\), with positive Euclidean-unit eigenvectors \(u_e,u_o\). The corresponding eigenvalues of \(T\) are

\[
\Lambda_e=c_A\kappa_e,\qquad
\Lambda_o=c_A\kappa_o,
\qquad
v_p=\frac{DB^{1/2}u_p}{\sqrt{\Lambda_p}}
\quad(p=e,o).
\tag{P4}
\]

The vectors \(v_p\) are Euclidean-unit eigenvectors of the original spin transfer matrix. The odd Perron root is simple, and \(0<\Lambda_o<\Lambda_e\). All these finite matrices and their Perron data are analytic in \(\beta>0\). Define the finite-cylinder spin mass

\[
m_L=-\log(\Lambda_o/\Lambda_e)
=p_e(z)-p_o(z),\qquad p_p(z)=\log\kappa_p(e^z).
\tag{P5}
\]

### The actual source and pole normalization

Take a nonzero nonnegative layer source \(M_w=\sum_xw_x\sigma_x\). Define the odd–even insertion matrix

\[
K_t^w(S,T)=t^{(|S|+|T|)/2}
\sum_xw_xZ_{S\triangle T\triangle\{x\}}(t).
\]

The normalized matrix element in the original spin basis is exactly

\[
\boxed{
\psi_w:=\langle v_o,M_wv_e\rangle
=\frac{u_o^{\mathsf T}K_t^wu_e}{\sqrt{\kappa_o\kappa_e}}>0.
}
\tag{P6}
\]

Indeed, the numerator before division by \(\sqrt{\Lambda_o\Lambda_e}\) is \(u_o^{\mathsf T}B^{1/2}DM_wDB^{1/2}u_e\). The observable \(M_w\) commutes with \(D\), and multiplication by \(\sigma_x\) toggles the Walsh subset at \(x\), giving precisely \(c_AK_t^w\). Strict positivity follows from the same horizontal parity-graph argument as above. Thus the largest odd eigenvalue is actually visible to every such spin source.

Let \(r_L=\Lambda_o/\Lambda_e=e^{-m_L}\). The cylinder correlation has leading term \(\psi_w^2r_L^{|n|}\). More fully, its transfer expansion is the sum of \(|\langle v_\alpha,M_wv_e\rangle|^2(\Lambda_\alpha/\Lambda_e)^{|n|}\) over odd eigenvectors. Its normal Fourier transform therefore has a simple lowest Stieltjes pole at

\[
\tau_L=\frac{(1-r_L)^2}{r_L}=2(\cosh m_L-1)
\]

with residue

\[
\boxed{Z_{w,L}=\frac{1-r_L^2}{r_L}\psi_w^2
=2\sinh(m_L)\,\psi_w^2.}
\tag{P7}
\]

The source normalization has not disappeared. In particular the transverse-zero source is \(w_x=A^{-1/2}\), whereas a single-site source has a different residue. Neither the Perron-vector overlap alone nor its square is the Stieltjes residue.

### An exact parity occupation law

For a sector \(p\in\{e,o\}\), retain the marked horizontal edge set in each transfer step. Its stationary edge probability is

\[
\rho_p(S,T,\eta)
=\frac{u_p(S)u_p(T)}{\kappa_p}
t^{a(S,T,\eta)},
\qquad
a(S,T,\eta)=\frac{|S|+|T|}{2}+|\eta|,
\tag{P8}
\]

where \(S,T\) have parity \(p\) and \(\partial\eta=S\triangle T\). This is a normalized positive probability because \(u_p^{\mathsf T}K_tu_p=\kappa_p\). Its two state marginals are \(u_p(S)^2\), and

\[
0\le a\le3A,\qquad
p_p'(z)=E_{\rho_p}a.
\tag{P9}
\]

The last identity is the Perron Feynman–Hellmann formula with the actual eigenvector and eigenvalue normalizers. It gives

\[
\boxed{
-\partial_\beta m_L
=z'(\beta)\left[E_{\rho_o}a-E_{\rho_e}a\right],
\qquad z'(\beta)=\frac{1-t^2}{t}.
}
\tag{P10}
\]

GKS applied to the original cylinder spin correlation makes \(m_L\) nonincreasing in \(\beta\), so the displayed occupation contrast is nonnegative. It is an odd-sector mean contrast, not a vacuum variance.

Both sector pressures are convex in \(z\). One direct verification, with \(u_{p,\alpha}\) an orthonormal eigenbasis of the same parity block, is

\[
p_p''(z)=\operatorname{Var}_{\rho_p}(a)
+2\sum_{\alpha\ne p}
\frac{|u_{p,\alpha}^{\mathsf T}(\partial_zK_t)u_p|^2}
{\kappa_p(\kappa_p-\kappa_{p,\alpha})}\ge0.
\tag{P11}
\]

All denominators are positive because the sector Perron root is simple and largest. Equivalently, this curvature is the limiting occupation variance per longitudinal step of the positive marked-sector path measure.

### A finite-cylinder bridge with its area cost

The original transfer ordering gives \(p_e(z)\ge p_o(z)\) for all \(z<0\). For \(h>0\) with \(z+h<0\), convexity of \(p_o\) and this ordering imply

\[
\boxed{
0\le-\partial_zm_L(z)
\le\frac{m_L(z)}h
+\frac{p_e(z+h)-p_e(z)-hp_e'(z)}h
=\frac{m_L(z)}h
+\frac1h\int_0^h(h-s)p_e''(z+s)\,ds.
}
\tag{P12}
\]

Thus native parity positivity does compare the odd thermal slope with a vacuum curvature. If \(p_e''\le V\) on the chosen interval, it gives \(-m_{L,z}\le m_L/h+Vh/2\); choosing \(h=\sqrt{2m_L/V}\), when that interval is available, gives \(-m_{L,z}\le\sqrt{2m_LV}\).

The curvature in (P12) is extensive. To retain its normalization explicitly, put

\[
\mathcal C_L(\beta)=A^{-1}\partial_\beta^2\log\Lambda_e(\beta).
\tag{P13}
\]

This is the physical cylinder energy susceptibility per site. The exact common factor in (P3) gives

\[
\log\Lambda_e=A\log2+3A\log\cosh\beta+p_e(z(\beta)),
\]

\[
\boxed{
p_e''(z)=
\frac{A\mathcal C_L(\beta)-3A\operatorname{sech}^2\beta
-z''(\beta)p_e'(z)}{z'(\beta)^2},
\qquad
z''(\beta)=-\frac{1-t^4}{t^2}<0.
}
\tag{P14}
\]

Since \(0\le p_e'\le3A\), every fixed compact temperature interval inside \((0,\infty)\) has the upper bound

\[
0\le p_e''(z)\le C A[1+\mathcal C_L(\beta)].
\tag{P15}
\]

The optimized form of (P12) consequently retains a factor of order \(\sqrt A\). Removing that factor would require another estimate; it is not removed by a small bulk specific-heat amplitude. Any application restricted to a subcritical vacuum interval must also keep \(z+h\) inside that interval.

### An exact one-column interpolation

There is further native locality in the relation between the two sector matrices. Identify odd subsets with even subsets by toggling one fixed site \(x\). Their horizontal symmetric differences are unchanged. Hence

\[
\boxed{
K_o\ \text{under this identification}=Q_xK_eQ_x,
\qquad
Q_x(S)=t^{(1-2\mathbf1_{\{x\in S\}})/2}.
}
\tag{P16}
\]

This identifies the odd Perron problem with a one-column diagonal tilt of the actual even parity kernel. For a separate parameter \(s\), define

\[
D_s(S)=\exp\!\left\{\tfrac s2(1-2\mathbf1_{\{x\in S\}})\right\},
\qquad
F(z,s)=\log\lambda_{\rm PF}(D_sK_e(e^z)D_s).
\tag{P17}
\]

Then \(p_e(z)=F(z,0)\), \(p_o(z)=F(z,z)\), and the exact missing occupation contrast is

\[
\boxed{
p_o'(z)-p_e'(z)
=\int_0^zF_{zs}(z,s)\,ds+F_s(z,z).
}
\tag{P18}
\]

All these pressures have positive marked-path representations. In particular \(F\) is jointly convex in \((z,s)\), its Hessian is positive semidefinite, and \(|F_s|\le1\). The mixed derivatives in (P18), however, concern the tilted path, not only its vacuum endpoint \(s=0\).

The physical range of this interpolation is explicit. Its reduced kernel is \(e^s\) times the even kernel in which only the vertical transmission in column \(x\) has changed to

\[
t_x=t e^{-2s}.
\tag{P19}
\]

For \(z/2\le s\le0\), this is a genuine ferromagnetic column heating, reaching \(t_x=1\), or an infinitely coupled column after removing the common transfer factor, at \(s=z/2\). For \(z\le s<z/2\), one has \(t_x>1\), which is not the transmission of a physical ferromagnetic Ising coupling. Even the physical half need not stay below \(\beta_c\).

On the full subset space, toggling \(x\) conjugates the kernel at \(s\) to that at \(z-s\) and exchanges parity. Therefore the two sector Perron roots coincide at the midpoint \(s=z/2\). This does not turn the remaining half of (P18) into a vacuum correlation estimate within the original bounded-coupling class. Applying such an estimate there would change its hypotheses.

### Which matrix element the vacuum spectrum measures

The distinction can also be written in the original spin transfer basis, without changing the model. Define the self-adjoint insertion

\[
\mathsf H_\beta=T_\beta^{-1/2}T_\beta'T_\beta^{-1/2}.
\]

The exact thermal mass identity is

\[
\boxed{
-m_L'(\beta)=
\langle v_o,\mathsf H_\beta v_o\rangle
-\langle v_e,\mathsf H_\beta v_e\rangle.
}
\tag{P20}
\]

For the actual symmetric slab energy

\[
e_n=\tfrac12U(\sigma_n)
+\sum_x\sigma_{n,x}\sigma_{n+1,x}
+\tfrac12U(\sigma_{n+1}),
\]

the stationary cylinder covariance at separation \(n\ge1\) is

\[
\boxed{
\operatorname{Cov}(e_0,e_n)
=\sum_{\substack{\alpha\ne e\\\alpha\ {m even}}}
\left(\frac{\Lambda_\alpha}{\Lambda_e}\right)^n
|\langle v_\alpha,\mathsf H_\beta v_e\rangle|^2.
}
\tag{P21}
\]

Indeed, the uncentered two-insertion expression is \(\Lambda_e^{-n-1}\langle v_e,T' T^{n-1}T'v_e\rangle\); expand in the original normalized eigenbasis. At separation zero the contact is instead \(\Lambda_e^{-1}\langle v_e,T''v_e\rangle-\langle v_e,\mathsf H_\beta v_e\rangle^2\). The even parity of \(\mathsf H_\beta\) accounts for the sector restriction in (P21).

Vacuum energy spectral weights therefore measure off-diagonal matrix elements from \(v_e\) into the even sector. The Feynman–Hellmann identity (P20) requires an odd diagonal matrix element. Equations (P8)–(P10) identify it as a native positive-sector occupation contrast; equations (P16)–(P19) identify an exact local interpolation to it. No bound on that full interpolation by the vacuum endpoint has been established.

All assertions in this section are finite-cylinder identities or inequalities. They are prior to transverse exhaustion. The explicit area factor in (P15) prevents (P12) from yielding an area-uniform bulk bound by simply taking \(L\to\infty\) at fixed \(\beta\). Likewise, passage of local spin moments or weak source spectral measures alone does not justify differentiating the limiting lowest pole or replacing its source residue by an unnormalized eigenvector coordinate. No such interchange is made here, and no energy-pole assumption is used. The remaining requirement is an area-uniform control of the normalized odd thermal matrix element, or of the exact column-tilted covariance in (P18), that is strong enough to survive fixed-temperature transverse exhaustion before the critical limit.

## What passes to the transverse limit

At each fixed \(\beta<\beta_c\), subcritical uniqueness identifies the local limit of the periodic transverse cylinders with the prescribed homogeneous free state. For a fixed finitely supported transverse spin source, its transfer measure has total mass at most the square of the source's \(\ell^1\) norm. Its fixed normal-distance moments converge with the local spin moments. Compactness on \([0,1]\), followed by uniqueness of the Hausdorff moment problem, therefore passes this *source-weighted measure* to the actual infinite-state transfer measure. This is the same fixed-source mechanism used in the inherited spin and energy transfer constructions.

That statement does not preserve the largest spectral point together with its individual weight: a finite-cylinder leading weight can tend to zero. In particular, (P7) makes the source dependence explicit when comparing a fixed local source with the area-normalized plane source. The already adopted infinite-volume one-particle pole theorem remains an input in its original scope; it does not supply convergence of normalized finite-cylinder odd eigenfunctions or of the fourth moment \(M_4\). No identification of those objects is made here.

Even if one separately supplies fixed-temperature convergence of the finite-cylinder masses and thermal curvatures, (R2) has the small-mass form

\[
(\tau_L')^2
\le C\,(A m_L^2)\,[m_Lp_L''(\beta)]\,M_4.
\tag{R3}
\]

The factor \(A m_L^2\) diverges under transverse exhaustion at a fixed positive bulk mass. Choosing an area comparable to a correlation area would change that order of limits and require a uniform finite-size approximation of the mass, its response, and the normalized odd mode. None is implied by the vacuum estimate \(m_\beta p''(\beta)\to0\).

The independent-chain calculation identifies a linear energy-response projection that removes the unnecessary directions in one exact model. For a connected two-layer graph, the full algebra of bond products determines the spin pair up to joint reversal, so projecting onto that entire algebra would not provide the required suppression of an even innovation. The unresolved estimate concerns the linear thermal-response sector, or another controlled localization of the normalized excitation, rather than a formal conditional expectation onto all energy data.

## Provenance and remaining scope

Positive finite Ising transfer, the actual subcritical bulk pole, and the preceding vacuum energy spectral bounds are inherited background. The score calculation here uses finite-dimensional differentiation with the actual Doob-chain normalization. Its new inequality is (M15), including the mass-gap factor and its exact innovation cost. The positive Walsh-sector construction, source-residue formula, convex-sector inequality, and single-column interpolation give a second native representation of the same response. Neither substitutes a generic Hamiltonian family for the original transfer matrix.

The thermal-score and parity investigators developed the sections in parallel. Their full derivations were read when integrated. No independent review or mathematical numerical test was organized; the Markdown style skill remains in use. All repository edits are confined to this research unit, and no index or commit is changed by this note's author.

The result is a finite-cylinder thermal matrix-element bridge with its unpaid area and excitation costs exposed. No estimate here controls the odd diagonal matrix element by bulk vacuum energy weights uniformly through transverse exhaustion. Consequently the sign of \(A_c\), an anomalous spin amplitude, and the original non-Gaussian conformal-limit target remain unresolved.
