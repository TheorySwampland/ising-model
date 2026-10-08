# Conditional covariance and weighted junction response

Research date: 2026-10-08. The actual unit junction has an exact conditional-law reflection. Its stationary-energy bridge can therefore be written as an absolutely convergent difference of two conditional covariances, with the previous quadratic product absorbed exactly. In a compatible finite physical Ising cylinder, the first longitudinal moment of junction covariance equals a derivative of the full physical Perron overlap. These identities isolate the remaining estimates; they do not improve the native vector's inverse-square tail or prove its second inverse-gap moment.

A separate finite ferromagnetic cube shows that conditioning an allocation spin to plus can increase another allocation covariance, even with nonnegative rung fields. This blocks a general conditional-covariance ordering argument. It is not a counterexample to the sign of the actual junction's half-diagonal sum.

## Actual junction and conditional law

Use the physical bond column and canonical critical junction from [junction-ward-response.md](../work/junction-ward-response.md). In particular, \(X_n\in\{-1,1\}\), the selected rung coupling is \(-\beta\) for \(n\le0\) and \(+\beta\) for \(n\ge1\), and \(\beta=\beta_c\). Put

\[
s=\sinh(2\beta),\qquad b=\tanh\beta,\qquad
v_0=1-b^2=\operatorname{sech}^2\beta,
\qquad sv_0=2b.
\tag{1}
\]

Retain

\[
K_j=\operatorname{Cov}_J(X_1,X_{1+j}),\qquad
T(n,m)=\kappa_J(X_1,X_n,X_m),
\qquad C_J(n,m)=\operatorname{Cov}_J(X_n,X_m).
\]

The established response theorem gives \(\mu_JX_1=b\), \(K_j=K_{-j}\ge0\), \(\sum_jK_j<\infty\), and \(\sum_{n,m}|T(n,m)|<\infty\). Write \(C_X(k)\) for the common stationary energy covariance in the two plateaus.

Both events \(X_1=\pm1\) have positive probability. Define their actual conditional laws and the covariance difference

\[
\mu_J^\pm=\mu_J(\,\cdot\mid X_1=\pm1),\qquad
\Delta(n,m)=
\operatorname{Cov}_{\mu_J^+}(X_n,X_m)
-\operatorname{Cov}_{\mu_J^-}(X_n,X_m).
\tag{2}
\]

These are conditionings on one physical bond energy. They are not new homogeneous Gibbs states and are not signed exponential families on an infinite row.

## Bernoulli decomposition

For any bounded random variables \(Y,Z\) and a Bernoulli variable \(B\in\{\pm1\}\) with mean \(b\) and variance \(v_0>0\), the two-group decomposition of the third cumulant gives

\[
\kappa(B,Y,Z)
=\frac{v_0}{2}
\left[\operatorname{Cov}(Y,Z\mid B=+1)
-\operatorname{Cov}(Y,Z\mid B=-1)\right]
-\frac{2b}{v_0}\operatorname{Cov}(B,Y)\operatorname{Cov}(B,Z).
\tag{3}
\]

To verify the coefficient, put \(p_\pm=(1\pm b)/2\) and \(d_Y=\mathbb E(Y\mid B=+1)-\mathbb E(Y\mid B=-1)\). Then \(\operatorname{Cov}(B,Y)=v_0d_Y/2\). Conditioning the centered product on the two values of \(B\) yields the first term in (3), while the two conditional mean shifts contribute \(-v_0bd_Yd_Z/2\), exactly its second term.

Applying (3) with \(B=X_1\), and using (1), gives

\[
\boxed{
T(n,m)+sK_{n-1}K_{m-1}
=\frac{v_0}{2}\Delta(n,m).
}
\tag{4}
\]

Thus the connected finite-translation identity from the junction theorem becomes

\[
\boxed{
C_J(n,m)-C_J(n-1,m-1)=b\Delta(n,m).
}
\tag{5}
\]

The covariance-product correction has been absorbed, not discarded. The accepted summability inputs imply the additional absolute bound

\[
\sum_{n,m}|\Delta(n,m)|
\le\frac2{v_0}
\left[\sum_{n,m}|T(n,m)|
+s\left(\sum_jK_j\right)^2\right]<\infty.
\tag{6}
\]

Only the difference of the conditional covariances is asserted to have this anchored double sum.

Sum (5) at \((n,m)=(r,r+k)\) over \(2\le r\le N\). The lower covariance is \(K_k\), and local convergence to the right plateau identifies the upper limit as \(C_X(k)\). Consequently

\[
\boxed{
C_X(k)=K_k+b\sum_{r=2}^\infty\Delta(r,r+k),
\qquad k\ge0.
}
\tag{7}
\]

The series is absolutely convergent by (6). This is the previous stationary-energy bridge in conditional-covariance form, with precisely the same unresolved half-diagonal information.

There is an actual physical midpoint state that expresses the same difference as one third cumulant. Set

\[
\frac{d\mu_{\mathrm{mid}}}{d\mu_J}
=\cosh\beta\,e^{-\beta X_1}
=\frac{1+e^{-2\beta X_1}}2.
\]

This bounded insertion sets the selected coupling at row one to zero and leaves every other coupling unchanged. The actual finite-perturbation Gibbs state therefore remains critically dominated. The binary identity above and the relocation density imply

\[
\boxed{
\mu_{\mathrm{mid}}=\tfrac12(\mu_J^++\mu_J^-),
\qquad
\mu_{\mathrm{mid}}(F)
=\tfrac12[\mu_J(F)+\mu_J(\mathsf t_-F)].
}
\tag{7a}
\]

Its anchor mean is zero. Equation (3) at that zero mean gives

\[
\operatorname{Cov}_{\mathrm{mid}}(X_1,X_n)
=K_{n-1}/v_0,
\qquad
\Delta(n,m)=2\kappa_{\mathrm{mid}}(X_1,X_n,X_m),
\]

\[
\boxed{
C_X(k)=K_k+2b\sum_{r\ge2}
\kappa_{\mathrm{mid}}(X_1,X_r,X_{r+k}).
}
\tag{7b}
\]

This midpoint form retains absolute convergence. It also separates a limited sign that is available from an unavailable general covariance ordering. Writing \(m_r=\mu_JX_r\), (7a) gives \(m_{\mathrm{mid}}(r)=(m_r+m_{r-1})/2\). This is nonnegative for \(r\ge1\), by the established monotone junction profile and \(m_0=-b,m_1=b\). The two conditional means differ by \(2K_{r-1}/v_0\), so

\[
\boxed{
\Delta(r,r)
=-\frac{4m_{\mathrm{mid}}(r)K_{r-1}}{v_0}\le0,
\qquad r\ge1.
}
\tag{7c}
\]

This same-site statement supplies no off-diagonal or negative-semidefinite ordering for \(\Delta\).

## Exact conditional reflection

Let \(\mathsf R\) be the established compensated reflection of the actual junction: reflect \(x\mapsto2-x\) and \(n\mapsto1-n\), and reverse all spins in \(y\ge1\). It preserves \(\mu_J\) and sends \(X_n\) to \(-X_{1-n}\). Let \(\mathsf t_-\) translate observables down one longitudinal row, and define the involution on observables

\[
\mathsf S=\mathsf R\circ\mathsf t_-,
\qquad \mathsf S X_n=-X_{2-n}.
\]

Here composition means \(\mathsf S F=\mathsf R(\mathsf t_-F)\). The established finite relocation density and \(\mathsf R\)-invariance give

\[
\mu_J(\mathsf S F)
=\mu_J(e^{-2\beta X_1}F).
\]

Since \(\mathsf S X_1=-X_1\) and \(e^{-2\beta}p_+=p_-\), applying this identity to \(F\mathbf1_{\{X_1=+1\}}\) proves

\[
\boxed{
\mu_J^-(\mathsf S F)=\mu_J^+(F),\qquad
\mu_J^+(\mathsf S F)=\mu_J^-(F).
}
\tag{8}
\]

The second equality also follows by applying the first one to \(\mathsf S F\). This is an equality of the two reflected conditional laws on all bounded local observables. Taking covariances gives

\[
\boxed{
\Delta(n,m)=-\Delta(2-n,2-m).
}
\tag{9}
\]

The two minus signs from the transformed energy variables cancel inside each covariance; the remaining sign exchanges the two conditioning laws.

There is an equivalent check using both relocation directions. The left relocation has density \(e^{2\beta X_0}\) and shifts observables up one row. Differentiating its finite-source identity gives

\[
C_J(n+1,m+1)-C_J(n,m)
=s\kappa_J(X_0,X_n,X_m)-s^2K_nK_m.
\]

Comparing with the right relocation at \((n+1,m+1)\), then using the compensated reflection, gives the exact paired relation

\[
\boxed{
T(n,m)+T(2-n,2-m)=-2sK_{n-1}K_{m-1}.
}
\tag{10}
\]

Equations (4) and (9) give the same formula directly. On a fixed lag \(k\ge0\), the pairing is \(r\mapsto2-k-r\). It exchanges the desired right tail \(r\ge2\) with \(r\le-k\), and preserves the finite central strip \(1-k\le r\le1\). Thus

\[
\sum_{r=1-k}^{1}\Delta(r,r+k)=0,
\qquad
\sum_{r\le-k}\Delta(r,r+k)
=-\sum_{r\ge2}\Delta(r,r+k),
\]

\[
\boxed{
\sum_{r=1-k}^{1}T(r,r+k)
=-s\sum_{j=0}^{k}K_jK_{k-j}.
}
\tag{11}
\]

The full conditional-covariance diagonal sums to zero. More generally, every finitely supported weight symmetric about \(r=(2-k)/2\) cancels against (9). Neither statement identifies either outer tail separately. An antisymmetric weight retains the conditional-covariance difference and receives no sign from this symmetry.

## Actual finite physical cylinder

The next identity is finite width. Choose a finite free transverse set \(W\subset\mathbb Z^2\) containing the selected bond \(\{(1,0),(1,1)\}\), invariant under both \((x,y)\mapsto(2-x,y)\) and \((x,y)\mapsto(x,1-y)\). The rectangular compatible exhaustions in [cylinder-perron-affinity.md](cylinder-perron-affinity.md) have these properties. Keep positive longitudinal couplings \(\beta\) and the original transverse straight background, except that the selected transverse bond has variable coupling \(h\in[-\beta,\beta]\).

For a slice configuration \(\sigma\in\{\pm1\}^W\), write its transverse potential as \(V_h(\sigma)=V_0(\sigma)+hX(\sigma)\). Let \(U\) be the physical transverse involution that reflects \(x\mapsto2-x\) and reverses spins in \(y\ge1\). Then \(V_0\circ U=V_0\) and \(X\circ U=-X\). In particular the \(\pm\beta\) endpoints are the actual two translated straight twists in this free cylinder.

Use the physical symmetric transfer matrices

\[
\mathcal V(\sigma,\tau)
=\exp\left(\beta\sum_{x\in W}\sigma_x\tau_x\right),
\qquad D_h=\operatorname{diag}(e^{V_h/2}),
\qquad T_h=D_h\mathcal V D_h.
\tag{12}
\]

The vertical kernel is a tensor product of the two-state Ising kernels, so it is positive definite. Every entry of \(T_h\) is positive as well. Its Perron eigenvalue \(\Lambda_h\) is simple, its normalized Perron vector \(\psi_h\) is strictly positive, and the remaining eigenvalues lie strictly between zero and \(\Lambda_h\). The transverse involution commutes with \(\mathcal V\), hence

\[
T_{-h}=UT_hU,
\qquad\Lambda_{-h}=\Lambda_h,
\qquad\psi_{-h}=U\psi_h,
\qquad O_W(h)=\langle\psi_h,\psi_{-h}\rangle>0.
\tag{13}
\]

The overlap is the affinity of the two full physical stationary slice laws \(\psi_h^2\) and \(\psi_{-h}^2\). No infinite-width overlap is assumed.

Let the actual infinite-longitudinal cylinder junction have potential \(V_{-h}\) for rows at most zero and \(V_h\) for rows at least one. Set

\[
K_{W,h}(k)=\operatorname{Cov}_{J,W,h}(X_1,X_{1+k}),
\qquad k\ge0,
\qquad b_h=\tanh h,\quad v_h=\operatorname{sech}^2h.
\]

All sums below converge absolutely at each fixed finite \(W\), by the finite transfer gap. The compatible fold also gives \(K_{W,h}(k)\ge0\) for \(0\le h\le\beta\), by the same allocation association as for the canonical junction. This sign is not a statement about individual transfer spectral weights.

## Junction spectral identity

Put \(A_h=T_h/\Lambda_h\), \(\psi=\psi_h\), and \(w=\psi_{-h}\). Since \(D_he^{-hX}=D_{-h}\), the Perron equations give

\[
A_he^{-hX}w=e^{hX}w.
\]

For \(h>0\), expand \(e^{\pm hX}=\cosh h\pm X\sinh h\). With
\(Q(A_h)=(I-A_h)(I+A_h)^{-1}\), this yields

\[
\boxed{
(I-A_h)w=-b_h(I+A_h)Xw,
\qquad Xw=-b_h^{-1}Q(A_h)w.
}
\tag{14}
\]

In particular \(\langle\psi,Xw\rangle=0\). The actual row-one marginal is

\[
\nu_{W,h}(\sigma)
=\frac{e^{hX(\sigma)}\psi(\sigma)w(\sigma)}
{\cosh h\,O_W(h)}.
\tag{15}
\]

Indeed its unnormalized left vector is \(D_h\mathcal V D_{-h}w=\Lambda_he^{hX}w\), while the right vector is \(\psi\). The normalization in (15) follows from the preceding orthogonality, or directly from \(U\)-symmetry of \(\psi w\). Thus \(\nu_{W,h}X=b_h\).

To the right of row one the physical Markov transition is the Doob transform of \(A_h\) by \(\psi\). Since \((1+b_hX)(X-b_h)=v_hX\), (15) gives

\[
\boxed{
K_{W,h}(k)=\frac{v_h}{O_W(h)}
\langle Xw,A_h^kX\psi\rangle,
\qquad K_{W,h}(0)=v_h.
}
\tag{16}
\]

For an orthonormal eigenbasis \(u_\alpha\) of \(A_h\) off the Perron vector, write \(\rho_\alpha\in(0,1)\), \(c_\alpha=\langle u_\alpha,w\rangle\), and \(x_\alpha=\langle u_\alpha,X\psi\rangle\). Equations (14)–(16) give the finite cross-spectral expansion

\[
K_{W,h}(k)=\sum_\alpha B_\alpha\rho_\alpha^k,
\qquad
B_\alpha=-\frac{v_h}{b_hO_W(h)}
\frac{1-\rho_\alpha}{1+\rho_\alpha}c_\alpha x_\alpha.
\tag{17}
\]

Degenerate eigenspaces can be grouped, so no choice of differentiable eigenvectors is needed. No sign is imposed on \(B_\alpha\), and no complete monotonicity of \(K_{W,h}\) is used.

## Weighted moment and physical overlap

Differentiate the normalized positive Perron vector in \(h\), with \(\langle\psi,\psi'\rangle=0\). Because \(T_h'=(XT_h+T_hX)/2\), finite-dimensional Perron differentiation gives, on the orthogonal complement of \(\psi\),

\[
\psi'
=\frac12(I-A_h)^{-1}(I+A_h)(X-a_h)\psi,
\qquad a_h=\langle\psi,X\psi\rangle.
\tag{18}
\]

Since \(w=U\psi\), \(O_W'=2\langle w,\psi'\rangle\). Thus

\[
O_W'(h)=\sum_\alpha c_\alpha x_\alpha
\frac{1+\rho_\alpha}{1-\rho_\alpha}.
\]

Combine this with (17) and use
\((1+\rho)^2/(1-\rho)^2=1+4\sum_{k\ge1}k\rho^k\). The exact weighted identity is

\[
-\frac{v_h}{b_h}\partial_h\log O_W(h)
=K_{W,h}(0)+4\sum_{k\ge1}kK_{W,h}(k),
\]

\[
\boxed{
-\partial_h\log O_W(h)
=\tanh h+2\sinh(2h)\sum_{k=1}^\infty kK_{W,h}(k),
\qquad 0<h\le\beta.
}
\tag{19}
\]

The finite spectral calculation is valid even when some coefficients in (17) are negative. It does not replace a cross-spectral measure by a positive one.

At fixed \(W\), the Perron data and weighted covariance sum are continuous through \(h=0\); a finite gap persists on a neighborhood of zero. Since \(O_W(0)=1\), integration gives

\[
\boxed{
-\log O_W(h)
=\log\cosh h
+2\int_0^h\sinh(2u)
\left[\sum_{k=1}^\infty kK_{W,u}(k)\right]du,
\qquad 0\le h\le\beta.
}
\tag{20}
\]

In particular, the established polynomial cylinder affinity bound controls this nonnegative integral by \(O(1+\log|W|)\) at \(h=\beta\). It supplies neither a width-uniform bound for the endpoint derivative in (19) nor a width-uniform weighted junction moment. Such an endpoint estimate would be additional information, not a differentiation of the known overlap bound. Moreover, even a weighted junction estimate would still have to control the conditional-covariance term in (7) before giving the stationary native endpoint.

## A finite obstruction to conditional ordering

The conditional term cannot be assigned a universal sign from allocation association or a purported GHS inequality for allocation variables. Consider an actual free cubic cube: its two opposite square faces carry identical ferromagnetic edge coupling \(J>0\); corresponding vertices are joined by four rungs. Label each face cyclically by \(1,2,3,4\), write its spins as \(\sigma_i,\tau_i\), and put \(\eta_i=\sigma_i\tau_i\). Initially all four rung couplings are zero, so the faces are independent. Let \(t=\tanh J\) and \(D=1+t^4\).

The elementary even-subgraph expansion of one four-cycle gives

\[
g_{12}=g_{23}=g_{34}=g_{41}
=\frac{t(1+t^2)}D,
\qquad g_{13}=g_{24}=\frac{2t^2}D,
\qquad \mathbb E(\sigma_1\sigma_2\sigma_3\sigma_4)=\frac{2t^2}D.
\tag{21}
\]

The empty and complete cycles give the denominator \(1+t^4\); the two paths give each two-point numerator, and the two opposite-edge matchings give the four-point numerator. Therefore the zero-rung allocation moments are \(C_{ij}:=\mathbb E_0\eta_i\eta_j=g_{ij}^2\) and \(Q_4:=\mathbb E_0\eta_1\eta_2\eta_3\eta_4=4t^4/D^2\). Every odd allocation moment vanishes by flipping one entire face. Direct subtraction gives

\[
\boxed{
\kappa_{4,0}(\eta_1,\eta_2,\eta_3,\eta_4)
=Q_4-C_{12}C_{34}-C_{13}C_{24}-C_{14}C_{23}
=\frac{2t^4(1+t^2)^2(1-6t^2+t^4)}{(1+t^4)^4}>0
}
\tag{22}
\]

whenever \(0<t<\sqrt2-1\).

Now give only rung four a positive coupling \(h\), leaving the other three rung couplings zero. With \(u=\tanh h\), its exact allocation density relative to the zero-rung law is \(1+u\eta_4\). Thus the means of \(\eta_i\), \(i=1,2,3\), become \(uC_{i4}\), their raw pair moments remain \(C_{ij}\), and their raw triple moment becomes \(uQ_4\). Consequently

\[
\boxed{
\kappa_h(\eta_1,\eta_2,\eta_3)
=u\kappa_{4,0}(\eta_1,\eta_2,\eta_3,\eta_4)
+2u^3C_{14}C_{24}C_{34}>0,
\qquad h>0.
}
\tag{23}
\]

This is an exact positive-field counterexample to GHS for the allocation variables, although every physical coupling is nonnegative. It holds at the actual critical face coupling \(J=\beta_c\): the accepted [critical coupling bound](../work/even-current-component.md#critical-coupling-bound) gives \(\tanh\beta_c\le\beta_c\le95/288<\sqrt2-1\). Taking \(0<h\le\beta_c\) makes the entire finite physical model critically dominated.

It also directly obstructs generic conditional-covariance ordering. Put \(m_1=\mathbb E_h\eta_1=uC_{14}>0\), \(v_1=1-m_1^2>0\), and let \(\Delta_h\) be the covariance of \((\eta_2,\eta_3)\) conditional on \(\eta_1=+1\), minus that conditional on \(\eta_1=-1\). Rearranging (3) gives

\[
\boxed{
\Delta_h
=\frac{2\kappa_h(\eta_1,\eta_2,\eta_3)}{v_1}
+\frac{4m_1}{v_1^2}
\operatorname{Cov}_h(\eta_1,\eta_2)
\operatorname{Cov}_h(\eta_1,\eta_3)>0.
}
\tag{24}
\]

The first term is strictly positive by (23), and the covariances in the second are nonnegative by the established allocation lattice condition for this fold. Thus a plus allocation pin can increase a different allocation covariance. This finite cube is neither the infinite sharp junction nor a counterexample to the sign of its particular half-diagonal sum in (7). It excludes the general ordering shortcut that would otherwise supply that sign without additional junction structure.

## Scope and review

Equations (2)–(11) concern the actual canonical infinite-volume unit junction, using its already established relocation density, compensated reflection, and anchored third-response summability. Equations (12)–(20) concern actual finite free physical Ising cylinders with the stated compatible involutions and variable seam strength. Equations (21)–(24) are a separate exact critically dominated finite-cube obstruction. These scopes are not interchanged.

The stationary bridge retains an absolutely summable conditional-covariance difference whose half-diagonal has no proved sign or improved decay. Conditional reflection only pairs opposite tails. The finite-width weighted moment is an overlap derivative; the known overlap estimate controls its integral, not its endpoint uniformly in width. No positive infinite-plane overlap, complete monotonicity of junction covariance, improved native inverse-square tail, or native second inverse-gap conclusion follows.

The conditional symmetry and weighted identity were independently reconstructed during development by the coordinating lattice-response author; a separate transfer reviewer checked the spectral coefficients, the factor \(2\sinh(2h)\), and the integrated formula. The finite-cube fourth cumulant was supplied by a delegated analytic calculation, then reconstructed from the displayed cycle moments; the exact finite-field strengthening (23) and the conditional-ordering consequence were independently checked by the coordinating author. These are development checks. The separate [independent actual-file review](junction-conditional-response-review.md) passed all equations (1)–(24), including the midpoint statements (7a)–(7c), without a mathematical correction. No previous numerical scan, proof, or test was rerun, and no navigation or peer file was changed.
