# A local fan removes singular parity response

Research date: 2026-10-08. The positive parity source kernel from [charged-cut parity response](../work/charged-cut-parity-response.md) has a strictly positive lower bound on the actual cubic lattice, uniformly in the outer volume. A finite three-arm tree supplies the bound. For the unchanged four smooth profiles and the entire prescribed cooling staircase,
\[
P_R(\epsilon,u)\ge cR^{-12}e^{-CR}
\quad\text{almost surely}.
\tag{1}
\]
Consequently the singular response term in that work's equation (17) is identically zero in the original model. This conclusion uses the geometry absent from the four-vertex path calibration. It does not give a sign or a useful macroscopic bound for the separate conditional-kernel remainder.

## Finite Gram notation

Let \(G=(V,E)\) be a finite graph with positive ferromagnetic couplings, and let \(\epsilon\in\{0,1\}^V\) be a fixed common parity field. Retain
\[
X_\epsilon=\epsilon+2(\mathbb Z/4\mathbb Z)^V,\qquad
\chi_e(a)=\cos\!\left(\frac{\pi}{4}(a_{e_-}-a_{e_+})\right),\qquad
K_\epsilon(a,b)=\exp\!\left(4\sum_{e\in E}J_e\chi_e(a)\chi_e(b)\right).
\]
All averages over \(a\in X_\epsilon\) are uniform and factor by vertex. For four distinct source vertices \(x_1,x_2,x_3,x_4\), put
\[
q=\sum_{i=1}^4\mathbf1_{x_i},\qquad
C_q(a)=\cos\!\left(\frac{\pi}{4}\sum_{i=1}^4a_{x_i}\right),\qquad
W_\epsilon=\mathbb E_{a,b}K_\epsilon(a,b),\qquad
A_{q,\epsilon}=\mathbb E_{a,b}[C_q(a)K_\epsilon(a,b)C_q(b)].
\tag{2}
\]
Then \(P_q=A_{q,\epsilon}/W_\epsilon\), with \(W_\epsilon>0\).

Write the finite edge Gram expansion as
\[
e^{4J_e\chi_e(a)\chi_e(b)}
=\sum_{n\in\mathcal N_e}\kappa_{e,n}\chi_e(a)^n\chi_e(b)^n,
\tag{3}
\]
where
\[
\begin{array}{c|c|c}
\epsilon_{e_-}=\epsilon_{e_+}&\mathcal N_e=\{0,1,2\}
&(\kappa_{e,0},\kappa_{e,1},\kappa_{e,2})
=(1,\sinh4J_e,\cosh4J_e-1)\\
\epsilon_{e_-}\ne\epsilon_{e_+}&\mathcal N_e=\{0,1\}
&(\kappa_{e,0},\kappa_{e,1})
=(\cosh2J_e,2\sinh2J_e).
\end{array}
\tag{4}
\]
In either case
\[
\kappa_{e,0}\ge1,\qquad
\kappa_{e,1}\ge2\sinh(2J_e)>0.
\tag{5}
\]
The global expansion of either amplitude in (2) is a sum of coefficient products times squared uniform feature averages. Every summand is nonnegative.

## Fan overlap

Suppose \(G\) contains a tree \(T\) formed by three simple paths from \(x_1\) to \(x_2,x_3,x_4\), internally vertex-disjoint and meeting only at \(x_1\). In particular \(x_1\) has degree three in \(T\), each other source is a leaf, and every remaining vertex has degree two. Let \(L=|E(T)|\) and \(S=V(T)\). The key exact overlap is
\[
\boxed{
\mathbb E_{a_S\in X_{\epsilon|S}}
\left[C_q(a)\prod_{e\in E(T)}\chi_e(a)\right]
=(-1)^{\epsilon_{x_1}}2^{-L}.}
\tag{6}
\]

To verify (6), expand \(C_q\) into its two exponential modes and each edge cosine into its two oriented modes. At a vertex, averaging \(e^{i\pi k a_v/4}\) over \(a_v=\epsilon_v+2j\), \(j=0,1,2,3\), gives zero unless \(k\in4\mathbb Z\); when it survives, it equals \(e^{i\pi k\epsilon_v/4}\). For the \(+q\) source mode, each leaf forces the edge orientation that contributes \(-1\) at that leaf. Every degree-two interior vertex then forces continuation toward the root. The accumulated edge contribution at \(x_1\) is \(+3\), and adding its source charge gives \(+4\). Thus exactly one orientation survives, with phase \((-1)^{\epsilon_{x_1}}\). The \(-q\) source mode has exactly the reversed surviving orientation, with the same phase. The two terms cancel the factor \(1/2\) from the source cosine and leave \(2^{-L}\) from the edge cosines.

## Local insertion bound

Let \(I=I_G(S)\) be all edges of \(G\) having at least one endpoint in \(S\), including every fan edge. Let \(G_{\rm out}\) retain the vertices \(V\setminus S\) and all edges with both endpoints there, and denote its parity vacuum amplitude by \(W_{\epsilon,{\rm out}}\). This is a positive finite number.

In the source Gram expansion choose edge label \(n_e=1\) on \(E(T)\), label \(n_e=0\) on \(I\setminus E(T)\), and leave every label outside \(I\) unrestricted. The uniform feature average factors between \(S\) and its complement. Applying (6), squaring, and summing all outside labels gives
\[
A_{q,\epsilon}
\ge
4^{-L}
\left(\prod_{e\in E(T)}\kappa_{e,1}\right)
\left(\prod_{e\in I\setminus E(T)}\kappa_{e,0}\right)
W_{\epsilon,{\rm out}}.
\tag{7}
\]
This step retains the whole vacuum Gram sum outside a finite neighborhood of the fan.

For the vacuum denominator, the pointwise bound \(|\chi_e(a)\chi_e(b)|\le1\) gives
\[
K_\epsilon(a,b)
\le
\exp\!\left(4\sum_{e\in I}J_e\right)K_{\epsilon,{\rm out}}(a,b),
\qquad
W_\epsilon\le
\exp\!\left(4\sum_{e\in I}J_e\right)W_{\epsilon,{\rm out}}.
\tag{8}
\]
Combining (5), (7), and (8) yields the parity-uniform bound
\[
\boxed{
P_q(\epsilon)\ge
p_T(J):=
4^{-L}\prod_{e\in E(T)}[2\sinh(2J_e)]
\exp\!\left(-4\sum_{e\in I}J_e\right)>0.}
\tag{9}
\]
No factor depending on the outer volume remains.

For a subgraph of the cubic lattice, \(|I|\le6|S|=6(L+1)\). If every coupling incident to the fan is at most \(J_+\) and every fan coupling is at least \(J_->0\), define
\[
\rho_-=\min\left\{1,\frac{\sinh(2J_-)}2\right\}.
\]
A convenient weaker form of (9) is
\[
P_q(\epsilon)\ge
e^{-24J_+(L+1)}\rho_-^L.
\tag{10}
\]
The truncation in \(\rho_-\) merely keeps this displayed lower bound manifestly at most one.

## Original profile and staircase

Retain the exact nonnegative profile weights and normalization
\[
w_{i,R}(x)=b_Rf_i(x/R),\qquad
\omega_R(\boldsymbol x)=
\frac{\prod_iw_{i,R}(x_i)}
{\prod_i\sum_xw_{i,R}(x)},\qquad
P_R=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)P_{q_{\boldsymbol x}}.
\tag{11}
\]
Choose once and for all four points \(p_i\) with \(f_i(p_i)>0\), one in each prescribed disjoint support. For sufficiently large \(R\), choose \(x_i(R)\in\mathbb Z^3\) within bounded distance of \(Rp_i\). Continuity at the chosen points and the elementary upper bound \(\sum_x f_i(x/R)\le C_iR^3\) give
\[
\omega_R(x_1(R),x_2(R),x_3(R),x_4(R))\ge cR^{-12}.
\tag{12}
\]
The common \(b_R\) cancels. This uses one positive summand of the original mixture; it changes no source weight or physical observable.

There is a fixed embedded polygonal three-arm tree in \(\mathbb R^3\) from \(p_1\) to \(p_2,p_3,p_4\), whose arms meet only at \(p_1\). It can be chosen rectilinear after a small perturbation, with mutually separated narrow tubes outside a small root neighborhood. Scaling the tubes by \(R\) permits nearest-neighbor lattice paths in them, connected to the chosen source vertices by bounded endpoint adjustments; the three paths can be kept disjoint in the root neighborhood by using three distinct outgoing lattice directions. The resulting lattice fan \(T_R\) has
\[
|E(T_R)|\le C_{\rm fan}R.
\tag{13}
\]
All constants depend only on the fixed source geometry. The finite outer graph may be any sufficiently large box containing this fan and its incident edges.

Along the prescribed shell weakening \(0\le s\le s_R=\beta_c/(2n_R)\le\beta_c/2\), the physical couplings are \(\beta_c-s\) on the unchanged thermal window \(W_R\) and \(\beta_c\) elsewhere. Equivalently the tangent coordinate is \(u=\log[\tanh\beta_c/\tanh(\beta_c-s)]\). Thus \(J_-=\beta_c/2\) and \(J_+=\beta_c\) work uniformly throughout the entire original staircase. The fan need not be contained in \(W_R\).

Apply (10) to \(T_R\), then retain the single summand in (12). This proves, in every sufficiently large outer box and for every parity pattern,
\[
\boxed{
P_R(\epsilon,u)\ge p_R:=cR^{-12}e^{-CR},
\qquad
0\le u\le\tau(s_R).}
\tag{14}
\]
The bound concerns the original mixed fourth source, rather than a substituted point-source observable.

## Critical passage and normalized response

Fix \(R\) and a cooling value \(u\). Let \(X_R=[F_R(\Theta)+F_R(\Phi)]/2\), and let \(\mathbb V_u\) be the actual four-Ising product state with the corresponding finite-window local tilt. In a finite box, \(P_R\) is the conditional expectation of \(X_R\) given the full parity field. Therefore, for any nonnegative function \(H\) of finitely many parity variables, (14) gives
\[
\mathbb E_{\mathbb V_u}[X_RH(\epsilon)]
\ge p_R\mathbb E_{\mathbb V_u}H(\epsilon)
\tag{15}
\]
first in that box. Both integrands are bounded local spin observables at fixed \(R\), so local convergence passes (15) to the actual state. A monotone-class argument then gives \(P_R(\epsilon,u)\ge p_R\) almost surely under the actual full-parity law \(\pi_u\). This establishes (1), without assuming pointwise convergence of finite-box full-parity conditional expectations. The already established smooth conditional local-tilt construction gives a common version over the compact cooling interval if desired; the response identities only require each fixed \(u\).

In particular, with \(\bar c_R=\mathbb E_{\pi_u}P_R\), the source law \(\mu_{R,u}=P_R\pi_u/\bar c_R\) is equivalent to \(\pi_u\), and
\[
p_R\le \frac{d\mu_{R,u}}{d\pi_u}
=\frac{P_R}{\bar c_R}\le p_R^{-1}.
\tag{16}
\]
Here \(p_R\le P_R,\bar c_R\le1\). In particular \(D_{\rm KL}(\pi_u\Vert\mu_{R,u})\le\log(\bar c_R(u)/p_R)\le\log(1/p_R)\). Combining the forward estimate with the previously retained entropy bound gives
\[
D_{\rm KL}(\mu_{R,u}\Vert\pi_u)
\le
\min\left\{
\log\frac{2A_R}{D_R(0)}+L_R(u),\;
\log\frac1{p_R}
\right\},
\qquad
L_R(u)=\log\frac{D_R(0)}{D_R(u)}.
\]
Thus both directions are at most \(\log(1/p_R)\le CR+12\log R+C\). The sharper critical source-to-vacuum bound \(6\log R+C\) remains available at \(u=0\); no logarithmic cooled bound follows.

For every edge \(e\), the response kernel \(R_{R,e}\) satisfies \(0\le R_{R,e}\le1\). The singular part therefore vanishes exactly:
\[
\boxed{
\mathbb E_{\pi_u}\!\left[R_{R,e}\mathbf1_{\{P_R=0\}}\right]=0,
\qquad
\partial_{J_e}\log D_R
=4\mathbb E_{\mu_{R,u}}\frac{R_{R,e}}{P_R}.}
\tag{17}
\]
The quotient is finite and at most \(p_R^{-1}\). For any fixed finite window, the same conclusion holds after summing its tangent-weighted edge responses.

The separate thermal identity still reads
\[
-\partial_u\log D_R
=
\mathbb E_{\widehat\mu_{R,u}}\mathcal E_W^{(4)}
-\mathbb E_{\mathbb V_u}\mathcal E_W^{(4)}
+\mathbb E_{\mu_{R,u}}[-\partial_u\log P_R].
\tag{18}
\]
Strict support does not remove the last term. The fan bound supplies an exponentially small floor, and hence an exponentially large pointwise bound on \(R_{R,e}/P_R\); this does not improve the previously retained window-size bound on the conditional logarithmic rate. No improved macroscopic endpoint lower bound is claimed.

The complete manuscript passed the [independent actual-file review](parity-fan-response-review.md). The coordinating investigator and research lead also read and reconstructed the full proof.
