# A local response tree improves the endpoint floor

Research date: 2026-10-08. A two-hub tree improves the actual normalized response bound in the unchanged thermal window from the retained area-exponential floor to
\[
\frac{\mathcal R_R(s)}{Q_R(s)}
\ge cR^{-12}e^{-CR},
\qquad
\delta_R(u(s);W_R)\ge cR^{-12}e^{-CR},
\qquad
0\le s\le\beta_c/2.
\tag{1}
\]
Here \(Q_R=D_R\) is the original mixed fourth deficit, \(\mathcal R_R(s)=-Q_R'(s)\), and \(u(s)=\log[\tanh\beta_c/\tanh(\beta_c-s)]\). The prescribed staircase lies in this interval. In particular the bound holds at the actual critical endpoint, \(s=0\). This is a bound on the actual response, not only on an interpolation certificate. It still vanishes with \(R\), and does not supply a source-scale constant or a nonzero continuum fourth amplitude.

The derivation was proposed by the bulk-bridge lead and independently reconstructed in the quartic-response lane, including separate checks of the overlap, original-window geometry, and parity probability. The proof uses the finite local Gram insertion from [parity fan support](parity-fan-support.md), with a different feature vector: its response lower bound holds on the opposite-parity event at the probe edge. The source fan's all-parity positivity statement remains separate.

## Response kernel

Use the finite parity Gram notation
\[
C_q(a)=\cos\!\left(\frac{\pi q\cdot a}{4}\right),\qquad
\chi_f(a)=\cos\!\left(\frac{\pi d_f\cdot a}{4}\right),\qquad
K_\epsilon(a,b)=e^{4\sum_fJ_f\chi_f(a)\chi_f(b)},
\qquad
W_\epsilon=\mathbb E_{a,b}K_\epsilon(a,b),
\]
where \(a,b\) are uniform on \(X_\epsilon=\epsilon+2(\mathbb Z/4\mathbb Z)^V\). For a probe edge \(e=uv\), orient \(d_e=\mathbf1_u-\mathbf1_v\), and set
\[
S_{q,e}(a)=
\sin\!\left(\frac{\pi q\cdot a}{4}\right)
\sin\!\left(\frac{\pi d_e\cdot a}{4}\right)
=\frac{C_{q-d_e}(a)-C_{q+d_e}(a)}2,
\qquad
R_{q,e}(\epsilon)=
\frac{\mathbb E_{a,b}[S_{q,e}(a)K_\epsilon(a,b)S_{q,e}(b)]}{W_\epsilon}.
\tag{2}
\]
The finite Gram expansion gives \(0\le R_{q,e}\le1\).

For the unchanged original tuple law \(\omega_R\), write
\[
R_{R,e}=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)R_{q_{\boldsymbol x},e},
\qquad
\bar c_R=\frac{D_R}{2A_R}\le1.
\]
The exact normalization from [charged-cut parity response](../work/charged-cut-parity-response.md#common-parity-kernel) is
\[
\partial_{J_e}\bar c_R=4\mathbb E_{\pi_J}R_{R,e},
\qquad
\partial_{J_e}\log D_R
=\frac{4\mathbb E_{\pi_J}R_{R,e}}{\bar c_R},
\tag{3}
\]
where \(\pi_J\) is the actual common-parity law of four independent Ising replicas. Each edge derivative is nonnegative.

## Two-hub overlap

Take four distinct marked leaves \(x_1,x_2,x_3,x_4\), with \(q=\sum_i\mathbf1_{x_i}\). Let \(T\) consist of the central probe edge \(e=uv\), two simple arms from \(u\) to \(x_1,x_2\), and two from \(v\) to \(x_3,x_4\). The arms are pairwise disjoint except at their designated hub and do not otherwise touch the central edge. Thus \(u,v\) have degree three in \(T\), every other nonleaf vertex has degree two, and \(T\) is a tree. Let \(L=|E(T)|\), \(S=V(T)\), and \(\phi_T=\prod_{f\in E(T)}\chi_f\).

Uniform averaging over the fixed-parity angles on \(S\) gives
\[
\mathbb E[C_{q-d_e}\phi_T]=(-1)^{\epsilon_v}2^{-L},
\qquad
\mathbb E[C_{q+d_e}\phi_T]=(-1)^{\epsilon_u}2^{-L}.
\tag{4}
\]
For completeness, expand each cosine into its two exponential modes. The \(+q\) charge at each leaf forces the orientation contributing \(-1\) there; every degree-two interior vertex forces continuation along that arm. The two arms contribute \(+2\) at each hub. If the central oriented mode contributes \(s\in\{-1,1\}\) at \(u\) and \(-s\) at \(v\), the total exponents for \(q-d_e\) are \(1+s\) at \(u\) and \(3-s\) at \(v\). The fixed-parity average requires multiples of four, forcing \(s=-1\); the exponents are then \(0,4\), with phase \((-1)^{\epsilon_v}\). For \(q+d_e\), the exponents are \(3+s,1-s\), forcing \(s=1\) and phase \((-1)^{\epsilon_u}\). The reversed source modes give the same respective phases, canceling the factor \(1/2\) from each source cosine.

Consequently
\[
\boxed{
\mathbb E[S_{q,e}\phi_T]
=2^{-L-1}\bigl[(-1)^{\epsilon_v}-(-1)^{\epsilon_u}\bigr],
\qquad
\bigl(\mathbb E[S_{q,e}\phi_T]\bigr)^2
=4^{-L}\mathbf1_{\{\epsilon_u\ne\epsilon_v\}}.}
\tag{5}
\]

## Local isolation

Let \(I\) be the set of all graph edges incident to \(S\). Expand each edge kernel in the finite positive Gram basis
\[
e^{4J_f\chi_f(a)\chi_f(b)}
=\sum_n\kappa_{f,n}\chi_f(a)^n\chi_f(b)^n,
\qquad
\kappa_{f,0}\ge1,\qquad
\kappa_{f,1}\ge2\sinh(2J_f).
\]
The exact coefficient table is in [parity fan support, equations (3)–(5)](parity-fan-support.md#finite-gram-notation). Keep label one on every edge of \(T\), label zero on \(I\setminus E(T)\), and all labels unrestricted outside \(I\). Equation (5) factors the source feature average from the unrestricted outside vacuum sum. The denominator obeys the pointwise comparison \(K_\epsilon\le e^{4\sum_{f\in I}J_f}K_{\epsilon,\mathrm{out}}\). The outside vacuum amplitude therefore cancels, giving
\[
\boxed{
R_{q,e}(\epsilon)\ge
p_T(J)\mathbf1_{\{\epsilon_u\ne\epsilon_v\}},
\qquad
p_T(J)=
4^{-L}\prod_{f\in E(T)}[2\sinh(2J_f)]
\exp\!\left(-4\sum_{f\in I}J_f\right).}
\tag{6}
\]
Every omitted Gram term is nonnegative. Extra graph edges and ambient cycles remain present; their label-zero contribution implements the local isolation without changing the physical couplings.

On the cubic lattice, \(|I|\le6(L+1)\). If \(\beta_c/2\le J_f\le\beta_c\) on all relevant edges, then
\[
p_T(J)\ge
e^{-24\beta_c(L+1)}\rho_*^L,
\qquad
\rho_*=\min\left\{1,\frac{\sinh\beta_c}{2}\right\}>0.
\tag{7}
\]
This bound is independent of the exterior volume and parity pattern.

## Original probe and source

Retain exactly the open collar \(\Omega\), thermal window \(W_R\), and four profiles from [the original thermal geometry](../work/fourth-monotone-response.md#fixed-source-excluding-geometry). Choose a fixed point \(z\) in a ball whose closure is contained in \(\Omega\). This ball contains no source support. Let \(u_R\) be a nearest lattice point to \(Rz\), let \(v_R=u_R+\mathbf e_1\), and let \(e_R=u_Rv_R\). For all sufficiently large \(R\), the rescaled midpoint of \(e_R\) lies in \(\Omega\), so \(e_R\in W_R\).

Choose fixed points \(p_i\) with \(f_i(p_i)>0\), and lattice points \(x_i(R)\) within bounded distance of \(Rp_i\). With the original normalization
\[
\omega_R(\boldsymbol x)=
\frac{\prod_i b_Rf_i(x_i/R)}
{\prod_i\sum_x b_Rf_i(x/R)},
\]
the same elementary profile bound as in [parity fan support](parity-fan-support.md#original-profile-and-staircase) gives
\[
\omega_R(x_1(R),x_2(R),x_3(R),x_4(R))\ge cR^{-12}.
\tag{8}
\]
This retains one positive summand in the unchanged mixture.

A two-hub tree with these leaves and central edge \(e_R\) can be routed with
\[
L_R=|E(T_R)|\le C_{\rm tree}R.
\tag{9}
\]
To see this explicitly, inside a sufficiently small source-free ball about \(Rz\), start the two \(u_R\)-arms along \(+\mathbf e_2\) and \(-\mathbf e_2\), and the two \(v_R\)-arms along \(+\mathbf e_3\) and \(-\mathbf e_3\), for lengths proportional to \(R\). The four initial segments are disjoint except at their designated hubs and avoid the central edge. Their four separated macroscopic exits can be joined to \(p_1,p_2,p_3,p_4\) by disjoint polygonal curves outside the ball in three dimensions. Choose separated narrow tubes, approximate the scaled curves by lattice paths, and connect the rounded endpoints inside their private endpoint neighborhoods. All arm lengths are \(O(R)\); loop erasure, if needed within one tube, keeps them simple and preserves disjointness.

Only the probe edge must belong to \(W_R\). Every other fan edge remains at its actual coupling, whether inside or outside the window. Throughout physical weakening \(0\le s\le\beta_c/2\),
\[
J_f(s)=
\begin{cases}
\beta_c-s,&f\in W_R,\\
\beta_c,&f\notin W_R,
\end{cases}
\qquad
\frac{\beta_c}{2}\le J_f(s)\le\beta_c.
\tag{10}
\]
Equations (7)–(10) therefore yield the original mixed-kernel lower bound
\[
R_{R,e_R}(\epsilon,s)
\ge cR^{-12}e^{-CR}\,
\mathbf1_{\{\epsilon_{u_R}\ne\epsilon_{v_R}\}}
\tag{11}
\]
in every sufficiently large outer box, uniformly in \(s\) in this interval.

## Parity probability and critical passage

Let \(G_J(e)=\langle\sigma_u\sigma_v\rangle_J\). The parity product at a vertex is the product of its four replica spins, so replica independence gives exactly
\[
\pi_J(\epsilon_u\ne\epsilon_v)
=\frac{1-G_J(e)^4}{2}.
\tag{12}
\]
Conditioning one Ising spin on all the others gives
\[
|G_J(e)|
\le\tanh\!\left(\sum_{f\ni u}J_f\right)
\le\tanh(6\beta_c).
\]
Thus, uniformly in the graph, \(s\), and probe position,
\[
\pi_J(\epsilon_u\ne\epsilon_v)
\ge
q_*:=\frac{1-\tanh^4(6\beta_c)}2>0.
\tag{13}
\]
The same one-site conditional bound holds in the actual critical Gibbs state and its finite-window tilts.

Pass (11) to that actual state at fixed \(R,s\) before normalizing the derivative. Set \(g_e(\theta)=\cos(d_e\cdot\theta)\). In a finite box, \(R_{R,e_R}\) is the conditional expectation, given parity, of the bounded local observable
\[
Y_{R,e_R}
=\frac{[F_R(\Theta)-F_R(\Phi)]
[g_{e_R}(\Theta)-g_{e_R}(\Phi)]}{4}.
\]
Test (11) against every nonnegative finite-parity cylinder function. Local convergence of its undivided spin expectations passes the inequality to the critical state with the prescribed finite-window tilt, and the monotone-class argument gives the same conditional-kernel inequality there. Alternatively, its averaged version already suffices: the exact covariance identity passes directly and gives
\[
\partial_{J_{e_R}}\bar c_R(s)
=4\mathbb E_{\pi_{J(s)}}R_{R,e_R}
\ge cR^{-12}e^{-CR}.
\tag{14}
\]
Here \(q_*\) has been absorbed into \(c\). No infinite partition function is differentiated, and no growing-scale limit precedes the fixed-\(R\) passage.

The source fan bound ensures \(0<\bar c_R(s)\le1\) along this interval. Dividing (14) by \(\bar c_R(s)\) can only strengthen its lower bound, so
\[
\boxed{
\partial_{J_{e_R}}\log D_R(s)\ge cR^{-12}e^{-CR}.}
\tag{15}
\]
The source normalization \(D_R=2A_R\bar c_R\) is unchanged.

## Actual thermal floor

All edge derivatives of \(\log D_R\) are nonnegative. Because \(e_R\in W_R\),
\[
\frac{\mathcal R_R(s)}{Q_R(s)}
=
\sum_{f\in W_R}\partial_{J_f}\log D_R(s)
\ge\partial_{J_{e_R}}\log D_R(s)
\ge cR^{-12}e^{-CR}.
\tag{16}
\]
For tangent cooling, \(a(s)=\tfrac12\sinh(2(\beta_c-s))\ge\tfrac12\sinh\beta_c>0\), and therefore
\[
\boxed{
\delta_R(u(s);W_R)
=a(s)\sum_{f\in W_R}\partial_{J_f}\log D_R(s)
\ge cR^{-12}e^{-CR}
\ge c'e^{-C'R}.}
\tag{17}
\]
The last inequality absorbs the polynomial prefactor into the exponential for sufficiently large \(R\). Both bounds apply in particular at \(s=0\), and uniformly along the unchanged staircase \(s_R=\beta_c/(2n_R)\).

The earlier [charged-cut endpoint floor](../work/stopping-residual-charge-bonus.md#endpoint-in-the-unchanged-thermal-collar) is \(cR e^{-CR^2}\). The present construction gives a length-exponential floor for the actual response on the same profiles and window. It bypasses the minimum-degree cut-certificate limitation by inserting a local response tree into the positive Gram numerator. It supplies no uniform positive macroscopic response, no bound removing the separate conditional-kernel term from the thermal energy identity, and no continuum fourth-amplitude conclusion.

The complete manuscript passed the [independent actual-file review](parity-fan-response-review.md). The coordinating investigator and research lead also read and reconstructed the full proof.
