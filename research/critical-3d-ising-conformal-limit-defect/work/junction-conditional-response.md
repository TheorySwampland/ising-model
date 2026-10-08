# Conditional junction response and its limitation

Research date: 2026-10-08. The actual critical unit junction has an exact reflection exchanging its two bond-conditioned laws. Its stationary-energy bridge is an absolutely convergent conditional-covariance difference. At finite free width, a weighted junction moment is exactly a derivative of the physical Perron overlap. Two separately scoped finite Ising obstructions exclude generic conditional-covariance ordering and a generic positive junction moment measure. None of these results identifies the native critical tail or its second inverse-gap endpoint.

## Canonical conditional bridge

Use the physical bond column and actual canonical junction of [junction-ward-response.md](junction-ward-response.md): the selected rung coupling is \(-\beta\) for rows \(n\le0\) and \(+\beta\) for \(n\ge1\), with \(\beta=\beta_c\). Put

\[
s=\sinh(2\beta),\qquad b=\tanh\beta,\qquad
v_0=\operatorname{sech}^2\beta,\qquad sv_0=2b,
\]
\[
K_j=\operatorname{Cov}_J(X_1,X_{1+j}),\qquad
T(n,m)=\kappa_J(X_1,X_n,X_m),\qquad
C_J(n,m)=\operatorname{Cov}_J(X_n,X_m).
\]

The established theorem gives \(\mu_JX_1=b\), \(K_j=K_{-j}\ge0\), \(\sum_jK_j<\infty\), and \(\sum_{n,m}|T(n,m)|<\infty\). Let \(C_X(k)\) be the common stationary energy covariance in the two plateaus. Define actual conditional laws and their covariance difference by

\[
\mu_J^\pm=\mu_J(\,\cdot\mid X_1=\pm1),\qquad
\Delta(n,m)=\operatorname{Cov}_{\mu_J^+}(X_n,X_m)
-\operatorname{Cov}_{\mu_J^-}(X_n,X_m).
\]

For a \(\{\pm1\}\)-valued variable \(B\) of mean \(b\) and variance \(v_0\), direct conditioning gives

\[
\kappa(B,Y,Z)
=\frac{v_0}{2}\left[\operatorname{Cov}(Y,Z\mid B=+1)
-\operatorname{Cov}(Y,Z\mid B=-1)\right]
-\frac{2b}{v_0}\operatorname{Cov}(B,Y)\operatorname{Cov}(B,Z).
\tag{1}
\]

Indeed \(\operatorname{Cov}(B,Y)=v_0[\mathbb E(Y\mid B=+1)-\mathbb E(Y\mid B=-1)]/2\), and the conditional mean shifts give the final term. Applying (1) at \(B=X_1\) absorbs precisely the quadratic correction in the existing connected relocation identity:

\[
\boxed{
T(n,m)+sK_{n-1}K_{m-1}=\frac{v_0}{2}\Delta(n,m),
\qquad C_J(n,m)-C_J(n-1,m-1)=b\Delta(n,m).
}
\tag{2}
\]

Consequently

\[
\sum_{n,m}|\Delta(n,m)|
\le\frac2{v_0}\left[\sum_{n,m}|T(n,m)|
+s\left(\sum_jK_j\right)^2\right]<\infty,
\]
\[
\boxed{C_X(k)=K_k+b\sum_{r=2}^\infty\Delta(r,r+k),\qquad k\ge0.}
\tag{3}
\]

The bridge follows by summing (2) from \(r=2\) to \(N\) and passing its upper covariance to the right plateau. The series is absolutely convergent. Neither conditional covariance tensor is separately asserted to have an anchored absolute double sum.

## Midpoint and conditional reflection

The bounded density

\[
\frac{d\mu_{\mathrm{mid}}}{d\mu_J}
=\cosh\beta\,e^{-\beta X_1}
=\frac{1+e^{-2\beta X_1}}2
\]

sets only the selected row-one coupling to zero. This is an actual critically dominated Gibbs state. The binary identity and the finite relocation density give, for bounded local \(F\),

\[
\mu_{\mathrm{mid}}=\tfrac12(\mu_J^++\mu_J^-),\qquad
\mu_{\mathrm{mid}}F=\tfrac12[\mu_JF+\mu_J(\mathsf t_-F)],
\]
\[
\operatorname{Cov}_{\mathrm{mid}}(X_1,X_n)=K_{n-1}/v_0,
\qquad \Delta(n,m)=2\kappa_{\mathrm{mid}}(X_1,X_n,X_m),
\]
\[
\boxed{C_X(k)=K_k+2b\sum_{r\ge2}\kappa_{\mathrm{mid}}(X_1,X_r,X_{r+k}).}
\tag{4}
\]

Here \(\mathsf t_-X_n=X_{n-1}\). In particular \(m_{\mathrm{mid}}(r)=(m_r+m_{r-1})/2\), where \(m_r=\mu_JX_r\). The known monotone profile has \(m_0=-b,m_1=b\), so \(m_{\mathrm{mid}}(r)\ge0\) for \(r\ge1\). Subtracting the two binary conditional variances yields the limited same-site sign

\[
\Delta(r,r)=-4m_{\mathrm{mid}}(r)K_{r-1}/v_0\le0,
\qquad r\ge1.
\tag{5}
\]

It supplies no off-diagonal or negative-semidefinite ordering.

Let \(\mathsf R\) be the compensated reflection \((x,n)\mapsto(2-x,1-n)\), with spin reversal in \(y\ge1\). Define \(\mathsf SF=\mathsf R(\mathsf t_-F)\), so \(\mathsf S^2=I\) and \(\mathsf SX_n=-X_{2-n}\). Reflection invariance and the relocation density give \(\mu_J(\mathsf SF)=\mu_J(e^{-2\beta X_1}F)\). Since \(\mathsf SX_1=-X_1\) and \(e^{-2\beta}(1+b)=1-b\), conditioning proves

\[
\boxed{
\mu_J^-(\mathsf SF)=\mu_J^+(F),\qquad
\mu_J^+(\mathsf SF)=\mu_J^-(F),\qquad
\Delta(n,m)=-\Delta(2-n,2-m).
}
\tag{6}
\]

Together with (2), this gives

\[
T(n,m)+T(2-n,2-m)=-2sK_{n-1}K_{m-1},
\qquad
\sum_{r=1-k}^{1}T(r,r+k)=-s\sum_{j=0}^{k}K_jK_{k-j}.
\tag{7}
\]

At lag \(k\ge0\), reflection pairs \(r\ge2\) with \(r\le-k\) and preserves the central strip \(1-k\le r\le1\). The central and full diagonal sums of \(\Delta\) vanish; the two outer sums are negatives of each other. Symmetric finitely supported weights about \((2-k)/2\) also cancel. None of these identities determines either outer tail separately.

## Weighted finite-cylinder identity

Choose a finite free transverse set \(W\) containing \(\{(1,0),(1,1)\}\), invariant under both \((x,y)\mapsto(2-x,y)\) and \((x,y)\mapsto(x,1-y)\). Keep longitudinal couplings \(+\beta_c\) and the original transverse straight background, except for the selected bond, whose coupling is \(h\in[-\beta_c,\beta_c]\). Write the slice potential as \(V_h=V_0+hX\). The physical transverse involution \(U\), consisting of the first reflection and spin reversal in \(y\ge1\), satisfies \(V_0\circ U=V_0\) and \(X\circ U=-X\).

With \(\beta=\beta_c\), use the actual symmetric transfer

\[
\mathcal V(\sigma,\tau)=e^{\beta\sum_{x\in W}\sigma_x\tau_x},
\qquad D_h=\operatorname{diag}(e^{V_h/2}),\qquad
T_h=D_h\mathcal V D_h.
\]

The positive vertical tensor is positive definite. Thus \(T_h\) has a simple Perron eigenvalue \(\Lambda_h\), a positive unit Perron vector \(\psi_h\), and normalized non-Perron eigenvalues in \((0,1)\). Moreover

\[
T_{-h}=UT_hU,\qquad\psi_{-h}=U\psi_h,\qquad
A_h=T_h/\Lambda_h,\qquad O_W(h)=\langle\psi_h,\psi_{-h}\rangle>0.
\]

The overlap is the affinity of the two full physical stationary slice laws. For \(0\le h\le\beta_c\), take the actual cylinder junction with \(-h\) below row one and \(+h\) from row one upward, and put \(K_{W,h}(k)=\operatorname{Cov}(X_1,X_{1+k})\) for \(k\ge0\), \(b_h=\tanh h\), and \(v_h=\operatorname{sech}^2h\). Its row-one marginal and covariance are

\[
\nu_{W,h}(\sigma)
=\frac{e^{hX(\sigma)}\psi_h(\sigma)\psi_{-h}(\sigma)}
{\cosh h\,O_W(h)},\qquad
\boxed{K_{W,h}(k)=\frac{v_h}{O_W(h)}
\langle X\psi_{-h},A_h^kX\psi_h\rangle.}
\tag{8}
\]

The compatible fold gives \(K_{W,h}(k)\ge0\), and \(K_{W,h}(0)=v_h\). Finite width gives absolute convergence of every weighted longitudinal sum here.

For \(h>0\), the Perron equation for \(\psi_{-h}\) gives

\[
A_he^{-hX}\psi_{-h}=e^{hX}\psi_{-h},\qquad
X\psi_{-h}=-b_h^{-1}(I-A_h)(I+A_h)^{-1}\psi_{-h}.
\tag{9}
\]

On the complement of \(\psi_h\), Perron differentiation gives

\[
\psi_h'=\tfrac12(I-A_h)^{-1}(I+A_h)(X-a_h)\psi_h,
\qquad a_h=\langle\psi_h,X\psi_h\rangle.
\]

For normalized non-Perron eigenvectors \(u_\alpha\), set \(c_\alpha=\langle u_\alpha,\psi_{-h}\rangle\), \(x_\alpha=\langle u_\alpha,X\psi_h\rangle\), and let \(\rho_\alpha\) be the corresponding eigenvalues. Equations (8)–(9) yield

\[
K_{W,h}(k)=\sum_\alpha B_\alpha\rho_\alpha^k,
\quad B_\alpha=-\frac{v_h}{b_hO_W(h)}
\frac{1-\rho_\alpha}{1+\rho_\alpha}c_\alpha x_\alpha,
\quad O_W'=\sum_\alpha c_\alpha x_\alpha
\frac{1+\rho_\alpha}{1-\rho_\alpha}.
\tag{10}
\]

No sign is imposed on the cross-spectral coefficients \(B_\alpha\). Combining these formulas with \((1+\rho)^2/(1-\rho)^2=1+4\sum_{k\ge1}k\rho^k\) proves

\[
\boxed{-\partial_h\log O_W(h)
=\tanh h+2\sinh(2h)\sum_{k\ge1}kK_{W,h}(k),\qquad 0<h\le\beta_c.}
\tag{11}
\]

At fixed \(W\), the Perron gap persists through zero and \(O_W(0)=1\). Therefore

\[
\boxed{-\log O_W(h)=\log\cosh h
+2\int_0^h\sinh(2u)\sum_{k\ge1}kK_{W,u}(k)\,du,\qquad0\le h\le\beta_c.}
\tag{12}
\]

The established [polynomial cylinder affinity](../msg/cylinder-perron-affinity.md) bounds this nonnegative integral by \(O(1+\log|W|)\) at \(h=\beta_c\). It does not bound the endpoint derivative uniformly in width. No positive limiting overlap or exchange of the width limit with differentiation is used.

## Finite conditional-ordering obstruction

Take a free physical cube whose two opposite four-cycle faces have coupling \(J>0\), and put \(\eta_i=\sigma_i\tau_i\) on its four rungs. Initially all rung couplings vanish. Set \(t=\tanh J\) and \(D=1+t^4\). On one face, adjacent correlations are \(t(1+t^2)/D\), opposite correlations and the four-spin moment are \(2t^2/D\). Independence of the faces makes \(C_{ij}:=\mathbb E_0\eta_i\eta_j\) the squares of those correlations. Direct subtraction gives

\[
\kappa_{4,0}(\eta_1,\eta_2,\eta_3,\eta_4)
=\frac{2t^4(1+t^2)^2(1-6t^2+t^4)}{(1+t^4)^4}>0,
\qquad 0<t<\sqrt2-1.
\tag{13}
\]

Give only rung four a coupling \(h>0\). Its normalized density is \(1+u\eta_4\), with \(u=\tanh h\), so the three means become \(uC_{i4}\), their raw pairs are unchanged, and their raw triple is \(u\mathbb E_0\eta_1\eta_2\eta_3\eta_4\). Hence, in the same range for \(t\),

\[
\boxed{\kappa_h(\eta_1,\eta_2,\eta_3)
=u\kappa_{4,0}+2u^3C_{14}C_{24}C_{34}>0.}
\tag{14}
\]

This includes \(J=\beta_c\), since the accepted [critical coupling bound](even-current-component.md#critical-coupling-bound) gives \(\tanh\beta_c\le\beta_c\le95/288<\sqrt2-1\). Choose \(0<h\le\beta_c\); every physical coupling is then nonnegative and critically dominated, with the other three rungs still zero.

For \(m_1=\mathbb E_h\eta_1>0\) and \(v_1=1-m_1^2\), (1) gives the conditional covariance difference

\[
\operatorname{Cov}_h(\eta_2,\eta_3\mid\eta_1=+1)
-\operatorname{Cov}_h(\eta_2,\eta_3\mid\eta_1=-1)
=\frac{2\kappa_h(\eta_1,\eta_2,\eta_3)}{v_1}
+\frac{4m_1\operatorname{Cov}_h(\eta_1,\eta_2)
\operatorname{Cov}_h(\eta_1,\eta_3)}{v_1^2}>0.
\tag{15}
\]

Allocation association makes the covariance product nonnegative. This disproves a general allocation GHS inequality and a general covariance-decreasing rule for plus allocation pins. It is a finite-cube statement, not a sign counterexample for the canonical half-diagonal in (3).

## Finite longitudinal-spectrum obstruction

A separate [exact physical-cylinder theorem](../msg/junction-kernel-spectral-obstruction.md) uses

\[
W=\{0,1,2\}\times\{0,1\},\qquad
\beta_0=\operatorname{artanh}(1/10)<\beta_c.
\]

Every longitudinal and horizontal-in-the-slice bond has coupling \(+\beta_0\). The three transverse rung magnitudes are \(\beta_0\), with signs \((+,-,-)\) in the left plateau and \((+,+,-)\) in the right plateau. They differ only at the central rung \(X=s_{1,0}s_{1,1}\). The actual involution \((Us)_{x,y}=(-1)^ys_{2-x,y}\) exchanges the plateaus, preserves the positive longitudinal tensor, and sends \(X\) to \(-X\). The strict comparison with \(\beta_c\) uses the conditional-influence contraction at \(\operatorname{artanh}(1/8)\), whose six-neighbor influence sum is \(3/4<1\); no numerical critical temperature is assumed.

Let \(K_j^{(0)}\) be this cylinder's actual junction covariance. Its even extension is pointwise nonnegative, and its physical transfer is positive definite, but there is a rational polynomial \(p(x)=\sum_{i=0}^{19}a_ix^i\) such that

\[
\boxed{\sum_{i,j=0}^{19}a_ia_jK_{i+j}^{(0)}<0.}
\tag{16}
\]

The [exact verifier](junction-kernel-spectral-certificate.py), [saved rational witness](junction-kernel-spectral-certificate.json), and [independent certificate review](../msg/junction-kernel-spectral-obstruction-review.md) establish (16). The physical transfer is reduced exactly to a positive integer matrix on twenty symmetry orbits. Rational Perron enclosures and outward-rounded dyadic arithmetic at 1536-bit precision certify an unnormalized numerator at most \(-2^{-419}\); the physical test divides that numerator by the strictly positive denominator \(\cosh^2\beta_0\,\mathcal O(r)\) defined in the full certificate. The polynomial has degree nineteen, so only \(K_0^{(0)},\ldots,K_{38}^{(0)}\) are used. The full source retains the exact matrix, enclosure proof, artifact hashes, and verification record; this consolidation does not rerun the verifier.

A positive moment measure on \([0,1]\) would make (16) an integral of \(p^2\), which is impossible. The full source also proves that nonnegative alternating finite differences would imply the same polynomial-square positivity by Bernstein polynomial approximation. Thus complete monotonicity fails in this actual critically dominated cylinder. This does not exclude a different Fourier representation of the even extension.

The coupling is \(\beta_0\), not \(\beta_c\). The example obstructs an inference based only on compatible Ising transfer structure, finite relocation, and allocation association throughout the dominated class. It proves no failure for an all-critical finite cylinder or the full critical junction, and it determines no canonical half-diagonal sign or native critical tail.

## Scope and review

The [junction plane-response theorem](junction-plane-response.md) supplies additional geometry for the actual critical junction: the nonnegative response to the conditioned bond has exact mass \(2G_c(0,2r+1,0)/\sinh(2\beta_c)\) on each entire allocation depth plane. It gives an ordered conditional coupling with finite expected discrepancies on that plane and a depth-uniform transverse-tail modulus. In that coupling, \(\Delta\) is exactly a sum of discrepancy–common-field covariances. Neither the finite plane mass nor this representation supplies the missing longitudinal spread or signed half-diagonal decay estimate.

The [two-source junction theorem](junction-two-source-response.md) evaluates the limiting conditional log partition-function ratio for independent inward half-line coupling increments, with the row-one coupling held at \(+\beta_c\). Its pressure formula covers unequal, equal, and reversed plateaus and has uniform \(C^2\) approximation at rate \(O(N^{-1/5}(1+\log N)^{4/5})\). The Hessian is an absolutely convergent whole-quadrant sum of the actual source state's conditional-covariance difference. These contractions do not select a fixed lag or determine the native half-diagonal tail.

The [longitudinal localization theorem](junction-longitudinal-localization.md) gives the absolute tail bound \(\sum_{r\ge L}|\Delta(r,r+k)|\le4v_0^{-1}\sum_{j\ge L+k-1}K_j\) and native bridge error at most \(2[a-m_{L+k-1}]\), for \(L\ge2\), \(k\ge0\). It also supplies a depth-uniform longitudinal plane-tail modulus and a compact Hilbert–Schmidt conditional covariance-difference form on \(\ell^2\) plane profiles. The resulting \(O((L+k)^{-1})\) truncation bound controls neither the retained growing junction covariance at inverse-square scale nor the native second inverse-gap endpoint.

The canonical identities (1)–(7), the finite-width overlap identities (8)–(12), the critical-face finite cube (13)–(15), and the weakened-coupling cylinder (16) retain separate domains. The midpoint's same-site sign supplies no off-diagonal ordering; conditional reflection only pairs opposite tails. The overlap estimate controls an integral, not a uniform endpoint derivative. Neither finite obstruction replaces a missing estimate specific to the original critical junction.

The [complete conditional source](../msg/junction-conditional-response.md) and its [independent actual-file review](../msg/junction-conditional-response-review.md) passed all identities, constants, and scope statements. The [spectral source](../msg/junction-kernel-spectral-obstruction.md) and its [independent exact-certificate review](../msg/junction-kernel-spectral-obstruction-review.md) passed the actual physical model, rational verification, and complete-monotonicity conclusion. This compact canonical consolidation adds no mathematics. Its [separate actual-file review](../msg/junction-conditional-response-review.md#canonical-promotion-review) passed all sixteen formulas and both continuation pointers, with no correction required. No verifier, old proof, test, or numerical scan was rerun during promotion.
