# Parity control of the original thermal response

Research date: 2026-10-08. A local Gram insertion removes singular response mass from the actual four-replica parity law and improves the original thermal-response floor to a length exponential. A separate two-sided comparison identifies the complete bond response with a positive parity-correlation excess. Spatial concentration then bounds the full critical response and the mean conditional-kernel remainder by \(CR^2\log R\).

The same argument gives relative stability under sufficiently small initial cooling. The prescribed staircase remains fixed and lies outside that stability regime. The positive lower bounds still vanish with scale; no nonzero continuum fourth amplitude is established.

The later [parity site contact theorem](parity-site-contact-limit.md) identifies a Gaussian white-noise limit for the vacuum parity site field, with all Schwartz moments, and proves non-tightness of its raw four-replica composite at the original field powers. It concerns a different observable and law from this note's source parity and thermal bond response; neither a Gaussian original spin limit nor source-law transport follows from that contact theorem.

## Original quantity

Retain the four prescribed nonzero nonnegative smooth profiles with disjoint compact supports, the original collar \(\Omega\), and \(W_R\). With \(b_R>0\) fixed under every coupling change, put

\[
\begin{gathered}
w_{i,R}(x)=b_Rf_i(x/R),\quad M_{i,R}=\sum_xw_{i,R}(x)\sigma_x,
\quad A_R=\prod_i\sum_xw_{i,R}(x),\quad
\omega_R(\boldsymbol x)=\frac{\prod_iw_{i,R}(x_i)}{A_R},\\
F_R(\theta)=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)
\cos\left(\sum_i\theta_{x_i}\right),\quad |F_R|\le1,\\
D_R(J)=-\operatorname{cum}_J(M_{1,R},M_{2,R},M_{3,R},M_{4,R}),
\qquad \bar c_R(J)=\langle F_R\rangle_J^{\rm clk}=\frac{D_R(J)}{2A_R}.
\end{gathered}
\tag{1}
\]

The physical and tangent cooling coordinates are

\[
\begin{gathered}
J_e(s)=\beta_c-s\mathbf1_{W_R}(e),\quad 0\le s\le\beta_c/2,
\quad u(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)},\\
a(s)=\tfrac12\sinh(2(\beta_c-s)),\qquad
\delta_R(u;W_R)=-\partial_u\log D_R(u)
=a(s)\frac{\mathcal R_R(s)}{D_R(s)},
\quad \mathcal R_R(s)=-\partial_sD_R(s).
\end{gathered}
\tag{2}
\]

For all sufficiently large \(R\), the results below prove

\[
\boxed{
cR^{-12}e^{-CR}\le\delta_R(0;W_R)\le CR^2\log R.}
\tag{3}
\]

The lower bound also holds uniformly throughout (2). The physical logarithmic response has the same bounds up to fixed constants, since \(a(s)\) is bounded above and away from zero. Constants depend on the fixed geometry and \(\beta_c\), not on \(b_R\) or the outer volume.

The [spatial response theorem](parity-spatial-response.md) refines the physical bond comparison to the exact identity \(\Delta_e=G_e^3\partial_{J_e}\log D_R+G_e^2B_{R,e}/D_R\), where \(B_{R,e}\) is the sum of the three products of original pair-energy covariances. It proves the critical global bounds \(\|\partial_J\log D_R\|_{\ell^3(E(\mathbb Z^3))}\le C\log R\) and \(\|B_R\|_3\le CD_R\log R\), retaining the true source entropy at cooled parameters. Its separate far-source result gives \(\sum_{a\in S_{1,R},b\in S_{2,R}}\Delta_R(a,b)\ge cR^{-4}\) for the original source supports \(S_{i,R}=\{x:f_i(x/R)>0\}\). That source-pair floor does not yet yield a polynomial nearest-neighbor collar response or change the original staircase.

## Local Gram insertion

Use the [common-parity construction](charged-cut-parity-response.md#common-parity-kernel). Two independent clock copies are four independent Ising replicas, with site parity \(p_x=\prod_{j=1}^4\sigma_x^{(j)}=(-1)^{\epsilon_x}\). Write \(\mathbb V_J\) for their vacuum law and \(\pi_J\) for its parity marginal; subscripts \(u\) denote the field in (2). In a finite free graph, average \(a,b\) uniformly over \(X_\epsilon=\epsilon+2(\mathbb Z/4\mathbb Z)^V\), and write

\[
\begin{gathered}
\chi_e(a)=\cos(\pi d_e\cdot a/4),\quad
K_\epsilon(a,b)=e^{4\sum_eJ_e\chi_e(a)\chi_e(b)},\quad
W_\epsilon=\mathbb E_{a,b}K_\epsilon,\\
C_q(a)=\cos(\pi q\cdot a/4),\quad
S_{q,e}(a)=\sin(\pi q\cdot a/4)\sin(\pi d_e\cdot a/4),\\
P_q=\frac{\mathbb E[C_q(a)K_\epsilon C_q(b)]}{W_\epsilon},\qquad
R_{q,e}=\frac{\mathbb E[S_{q,e}(a)K_\epsilon S_{q,e}(b)]}{W_\epsilon},
\quad 0\le P_q,R_{q,e}\le1.
\end{gathered}
\tag{4}
\]

Here \(d_e=\mathbf1_{e_-}-\mathbf1_{e_+}\). The original kernels \(P_R,R_{R,e}\) average these expressions with \(q=\sum_i\mathbf1_{x_i}\) and the unchanged \(\omega_R\).

Two tree overlaps provide the insertion. For a three-arm fan rooted at the marked source \(x_1\), joining it to the other three marks, let \(\phi_T=\prod_{f\in T}\chi_f\) and \(L=|T|\). For a second tree, use a central probe \(e=uv\), with two source arms attached to each hub. Uniform averaging over the tree's fixed-parity vertices gives, respectively,

\[
\mathbb E_\epsilon[C_q\phi_T]=2^{-L}p_{x_1},
\qquad
\mathbb E_\epsilon[S_{q,e}\phi_T]=2^{-L-1}(p_v-p_u).
\tag{5}
\]

To check the first overlap, expand all cosines into exponential modes. Each leaf forces its incident orientation; degree-two vertices force continuation; the root has total charge four. The reversed source mode gives the same parity phase. For the second, \(S_{q,e}=(C_{q-d_e}-C_{q+d_e})/2\). The forced orientations place total charge four at \(v\) and \(u\), respectively, giving the displayed difference.

Let \(I\) contain every graph edge incident to a tree vertex. The finite positive edge Gram expansion has coefficients \(\kappa_{f,0}\ge1\) and \(\kappa_{f,1}\ge2\sinh(2J_f)\). Select feature one on \(T\), zero on \(I\setminus T\), and retain all feature choices outside \(I\). Squaring (5) factors off the complete outside vacuum amplitude. Meanwhile \(W_\epsilon\le e^{4\sum_{f\in I}J_f}W_{\epsilon,\mathrm{out}}\). Canceling that outside amplitude proves

\[
\begin{gathered}
p_T(J)=4^{-L}\prod_{f\in T}[2\sinh(2J_f)]
e^{-4\sum_{f\in I}J_f}>0,\\
\boxed{P_q(\epsilon)\ge p_T(J)},\qquad
\boxed{R_{q,e}(\epsilon)\ge p_T(J)\mathbf1_{\{p_u\ne p_v\}}}.
\end{gathered}
\tag{6}
\]

The first inequality uses the source fan; the second uses the response tree. Ambient chords and cycles remain at their physical couplings. Their constant Gram feature supplies the isolation; no graph is physically deleted. Since \(|I|\le6(L+1)\) on the cubic lattice, couplings in \([\beta_c/2,\beta_c]\) give \(p_T\ge e^{-CL}\).

The [exact tree sector budget](parity-tree-sector-budget.md) now controls the complete isolated-tree ensemble even before this coarse normalization bound: its exact summed response certificate is at most \(Ce^{-cR}\delta_R(u;W_R)\) throughout the original cooling path. The exterior normalizer is retained, and the exact isolated source-fan ensemble is at most \(Ce^{-cR}\bar c_R(u)\). This limits those certificates while leaving richer incident-feature ensembles and the actual response outside the exponential cap.

## Original geometry and support

Choose fixed points \(z_i\) with \(f_i(z_i)>0\), and lattice points near \(Rz_i\). Continuity and the upper source-sum bound \(\sum_xf_i(x/R)\le C_iR^3\) give their unchanged tuple weight at least \(cR^{-12}\). Three fixed disjoint polygonal arms from \(z_1\), discretized in separated tubes, give a source fan of length \(O(R)\).

For a response tree, choose a fixed point in a ball compactly contained in \(\Omega\). A nearest lattice probe \(e_R=u_R(u_R+\mathbf e_1)\) lies in \(W_R\) eventually. Start the two \(u_R\)-arms along \(\pm\mathbf e_2\), the other two along \(\pm\mathbf e_3\) from \(u_R+\mathbf e_1\), and connect their separated exits to the four fixed source points by disjoint tubes outside the ball. Lattice approximation gives length \(O(R)\). Only the central probe is required to lie in \(W_R\).

Retaining this one positive term from the original mixture changes no source observable. Because all couplings on (2) lie in \([\beta_c/2,\beta_c]\), a common choice of constants gives

\[
\begin{gathered}
P_R(p,u)\ge p_R:=cR^{-12}e^{-CR},\qquad
R_{R,e_R}(p,u)\ge p_R\mathbf1_{\{p_{u_R}\ne p_{v_R}\}},\\
\pi_u(p_{u_R}\ne p_{v_R})
=\frac{1-G_{J(u)}(e_R)^4}{2}
\ge q_*:=\frac{1-\tanh^4(6\beta_c)}2>0.
\end{gathered}
\tag{7}
\]

The probability identity uses four independent replicas. Its lower bound follows by conditioning one spin on at most six neighbors. These estimates pass to the actual full-parity kernels by testing against nonnegative finite-parity cylinder functions: all undivided integrands are bounded local spin observables at fixed \(R,u\). Local convergence and a monotone-class argument suffice; full-parity finite-box conditional expectations need not converge pointwise.

In particular \(\partial_{J_{e_R}}\bar c_R=4\mathbb E_{\pi_u}R_{R,e_R}\ge4q_*p_R\). Dividing by \(0<\bar c_R\le1\), then using nonnegative edge responses and \(a(s)\ge\tfrac12\sinh\beta_c\), proves the lower bound in (3), uniformly on (2).

The source law \(\mu_{R,u}=P_R\pi_u/\bar c_R\) is now equivalent to \(\pi_u\). Its four-replica lift \(\widehat\mu_{R,u}=P_R\mathbb V_u/\bar c_R\) retains the vacuum conditional distribution given parity. Thus

\[
\begin{gathered}
p_R\le\frac{d\mu_{R,u}}{d\pi_u}\le p_R^{-1},\qquad
h_R(u):=D(\mu_{R,u}\Vert\pi_u)=D(\widehat\mu_{R,u}\Vert\mathbb V_u)
\le\eta_R(u):=\log\frac1{\bar c_R(u)}\le\log\frac1{p_R},\\
D(\pi_u\Vert\mu_{R,u})\le\log\frac{\bar c_R(u)}{p_R},\qquad
\partial_{J_e}\log D_R=4\mathbb E_{\mu_{R,u}}\frac{R_{R,e}}{P_R}.
\end{gathered}
\tag{8}
\]

There is no singular response mass on \(\{P_R=0\}\) in the original full lattice. Both entropy directions are at most \(CR+12\log R+C\). The earlier [source-star bound](fourth-monotone-response.md#four-source-normalization) retains the sharper critical estimate \(\eta_R(0)\le6\log R+C\). No logarithmic cooled bound follows. The finite-path singular-support example in the earlier note lacks the fan used here.

## Parity moment and bond comparison

For a finite set \(S\), write \(p_S=\prod_{x\in S}p_x\), \(q_S=\langle\sigma_S\rangle_J\), and \(h_S(\theta)=\cos(2\sum_{x\in S}\theta_x)\). Independence of the two vacuum clock copies and Ginibre covariance give

\[
\mathbb E_{\mu_{R,J}}p_S
=\frac{q_S^2}{\bar c_R}\langle F_Rh_S\rangle_{\rm clk},\qquad
\mathbb E_{\pi_J}p_S=q_S^4,\qquad
\mathbb E_\mu p_S-\mathbb E_\pi p_S
=\frac{q_S^2}{\bar c_R}\operatorname{Cov}_{\rm clk}(F_R,h_S)\ge0.
\tag{9}
\]

This is Walsh-moment domination, not sitewise stochastic domination. The finite moments also determine the unique fixed-scale exhaustion limit of the source parity law.

For \(e=uv\), put \(g_e=\cos(\theta_u-\theta_v)\), \(h_e=\cos(2\theta_u-2\theta_v)\), \(G_e=\langle\sigma_u\sigma_v\rangle_J\), \(C_e=\operatorname{Cov}_{\rm clk}(F_R,g_e)\), and \(Q_e=\operatorname{Cov}_{\rm clk}(F_R,h_e)\). Then
\(\Delta_e:=\mathbb E_\mu p_up_v-G_e^4=G_e^2Q_e/\bar c_R\ge0\).
The local Gram response vectors are \(v=\sin(\pi q\cdot a/4)\sin\alpha\) and \(2\cos\alpha\,v\), with \(\alpha=\pi d_e\cdot a/4\). On equal endpoint parity the second is zero; on opposite parity, \(\cos^2\alpha=1/2\). Restoring the edge yields

\[
W_pR_1=\cosh(2J_e)A+2\sinh(2J_e)B,\qquad
W_pR_2=2\sinh(2J_e)A+4\cosh(2J_e)B,
\quad A,B\ge0.
\tag{10}
\]

Here \(A,B\) are the two corresponding quadratic forms in the kernel with that edge omitted. On opposite parity, \(2\tanh(2J_e)R_1\le R_2\le2\coth(2J_e)R_1\). Averaging the source tuple and vacuum parity gives \(C_e=2\mathbb E_\pi R_1\) and \(Q_e=2\mathbb E_\pi R_2\). The upper inequality also holds after including equal parity, proving \(Q_e\le2\coth(2J_e)C_e\).

For the reverse bound, delete only \(e\), let \(\gamma_e=G_0(e)\), \(t=\tanh J_e\), \(d=1+t\gamma_e\), \(U=\operatorname{Cov}_0(F_R,g_e)\ge0\), and \(V=\operatorname{Cov}_0(F_R,h_e)\ge0\). The exact restored-edge polynomial gives

\[
\begin{aligned}
C_e&=\frac{1-t^2}{d^3}[(1-t\gamma_e)U+tV],\\
Q_e&=\frac{1-t^2}{d^4}[2t(1-\gamma_e^2)U+(1+2t\gamma_e+t^2)V].
\end{aligned}
\tag{11}
\]

Thus \(Q_e/C_e\), when defined, is a convex combination of \(2t(1-\gamma_e^2)/(1-t^2\gamma_e^2)\le2\) and \((1+2t\gamma_e+t^2)/(t(1+t\gamma_e))\ge2\). If \(C_e=0\), positivity forces \(U=V=Q_e=0\). The deleted endpoint has at most five incident couplings, so \(\gamma_e\le\gamma_*:=\tanh(5\beta_c)<1\).

Put \(t_- =\tanh(\beta_c/2)\), \(m_*=2t_-(1-\gamma_*^2)/(1-t_-^2\gamma_*^2)>0\). Since \(t\ge t_-\) along (2), the exact comparison is

\[
\boxed{
\tanh(2J_e)\frac{\Delta_e}{G_e^2}
\le\partial_{J_e}\log D_R
\le\frac2{m_*}\frac{\Delta_e}{G_e^2}.}
\tag{12}
\]

At criticality replace \(m_*\) by the sharper \(m_c=2t_c(1-\gamma_*^2)/(1-t_c^2\gamma_*^2)\), where \(t_c=\tanh\beta_c\). These are complete edge responses, including both parity sectors; no division by a source kernel is used in this comparison.

## Original orbit covariance

At criticality let \(\mathcal P_R(B)=\sum_{e\in B}\Delta_e/G_e^2\) and \(a_c=t_c/(1-t_c^2)\). For every original collar cut, the [normalized binary-orbit covariance](charged-cut-parity-response.md#binary-cut-response) \(\mathcal T_{R,B}\) satisfies

\[
\begin{gathered}
a_c\tanh(2\beta_c)\mathcal P_R(B)
\le\delta_R(0;B)\le\frac{2a_c}{m_c}\mathcal P_R(B),\\
|\mathcal T_{R,B}-\delta_R(0;B)|\le CR^6e^{-cR^2}.
\end{gathered}
\tag{13}
\]

The short response-tree routing can be uniform for a probe on every original cut. Their rescaled endpoints lie in the compact collar \(\{z:\operatorname{dist}_\infty(z,\partial P)\le2\eta\}\), at distance at least \(8\eta\) from the sources in the original geometry. Each fixed routing persists under small changes of its probe position by adjusting disjoint exit neighborhoods. Compactness and finitely many edge orientations give a finite family with bounded length and positive clearance, hence lattice trees of length at most \(CR\), uniformly in the cut.

For one such probe on each cut, (7) gives a response floor and the lower opposite-parity comparison following (10) gives \(\Delta_e\ge cR^{-12}e^{-CR}\). Consequently

\[
\boxed{
\mathcal T_{R,B_k}\ge cR^{-12}e^{-CR}-CR^6e^{-cR^2}
\ge c'R^{-12}e^{-C'R}>0,
\qquad
\sum_{k=1}^{M}\mathcal T_{R,B_k}\ge cR^{-11}e^{-CR},\quad M\asymp R.}
\tag{14}
\]

The estimates concern the normalized covariance under the actual critical reference. No cut independence is asserted, and the full window is not identified with the cut union. These response insertions are distinct from the [minimum-degree certificate family](cut-prefix-obstruction.md), whose earlier cap remains a statement about that family.

## Complete response and entropy

Use the proved [spatial score concentration theorem](spatial-score-concentration.md). For \(d_e=a(s)\mathbf1_{W_R}(e)\), define

\[
P(d)_{e\alpha,f\gamma}=\sqrt{|d_ed_f|}\,G_c(x_e^\alpha,x_f^\gamma),
\quad H_u^2=\operatorname{Tr}P(d)^2,\quad r_u=\|P(d)\|_{\rm op},
\quad B_R(u)=2H_u\sqrt{h_R(u)}+r_uh_R(u).
\tag{15}
\]

The four-replica bond-product score \(Z_d=\sum_ed_e[\prod_{j=1}^4Y_e^{(j)}-G_{J(u)}(e)^4]\), with \(Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)}\), obeys \(|\mathbb E_\nu Z_d|\le2H_u\sqrt{D(\nu\Vert\mathbb V_u)}+r_uD(\nu\Vert\mathbb V_u)\). With \(m_e=G_{J(u)}(e)\), its proof telescopes each centered product into \(\sum_{j=1}^4(Y_e^{(j)}-m_e)m_e^{4-j}\prod_{i<j}Y_e^{(i)}\). Conditional on preceding replicas, the coefficient magnitudes are at most \(|d_e|\). Backward conditional integration gives the fourfold single-score bound \(\log\mathbb E e^{\lambda Z_d}\le H_u^2\lambda^2/(1-r_u|\lambda|)\), for real \(|\lambda|r_u<1\); entropy optimization gives the displayed inequality. The sum of four physical centered scores has the same allowance. Independence is needed only under the vacuum reference.

Since \(G_{J(u)}(e)\ge t_-\), (12) gives the following full-response and mean-remainder bounds, with \(C_{\rm cmp}=2/(m_*t_-^2)\):

\[
\boxed{
0\le\delta_R(u;W_R)\le C_{\rm cmp}B_R(u),\qquad
-B_R(u)\le\mathcal K_R(u)\le(1+C_{\rm cmp})B_R(u),
\quad \mathcal K_R(u)=\mathbb E_{\mu_{R,u}}[-\partial_u\log P_R(p,u)].}
\tag{16}
\]

Indeed, \(\delta_R\le C_{\rm cmp}\sum_ea(s)\Delta_e=C_{\rm cmp}\mathbb E_{\widehat\mu}Z_d\). This controls the complete derivative. Its exact physical-energy identity is still \(\delta_R=T_R+\mathcal K_R\), where \(T_R\) is the source-lift minus vacuum mean of \(\sum_{e\in W_R}a(s)\sum_{j=1}^4Y_e^{(j)}\). The physical score bound gives \(|T_R|\le B_R\), proving the second part of (16). It bounds the absolute value of the mean remainder, not the mean of its absolute value, and assigns no sign.

The score theorem supplies \(H_u,r_u\le C\|d\|_{\ell^{3/2}(E)}\le CR^2\). Equations (8) and (16) therefore give

\[
\delta_R(u;W_R),\ |\mathcal K_R(u)|
\le CR^2[\sqrt{\eta_R(u)}+\eta_R(u)],\qquad
\eta_R(u)\le\min\{6\log R+C+L_R(u),\ CR+12\log R+C\}.
\tag{17}
\]

At criticality, (17) proves the upper bound in (3) and \(|\mathcal K_R(0)|\le CR^2\log R\). At cooled parameters the actual thermal loss \(L_R(u)=\log[D_R(0)/D_R(u)]\) remains in the logarithmic allowance, alongside the separate fan cap.

## Initial cooling stability

At fixed \(R\), the bounded finite-window tilt and positive source mean give \(\eta_R'(u)=\delta_R(u;W_R)\ge0\). Since \(\sqrt\eta+\eta\le2(\eta+1)\), (17) and Gronwall imply

\[
\boxed{
0\le L_R(u)\le[\eta_R(0)+1](e^{CR^2u}-1),\qquad
e^{-[\eta_R(0)+1](e^{CR^2u}-1)}
\le\frac{D_R(u)}{D_R(0)}\le1.}
\tag{18}
\]

Thus \(D_R(u_R)/D_R(0)\to1\) whenever \(u_RR^2\log R\to0\). The original staircase has \(n_R\le\lfloor R\rfloor\), so \(s_R\ge\beta_c/(2R)\) and \(\tau_R=u(s_R)\ge\beta_c/(2a_cR)\). It lies outside this sufficient stability regime. Neither the path nor the four source profiles have been replaced.

## Limit and review

The local insertion inequalities, source moments, and deleted-edge identities pass through fixed-scale free exhaustion as bounded local spin identities before positive source normalization is divided out. Conditional parity inequalities pass through finite cylinder tests. The common smooth conditional local-tilt version justifies the kernel derivative and its source mean throughout (2). Concentration is applied directly to the actual critically dominated four-replica laws with finite edge supports. No infinite outward partition function or interchange of growing scale with volume is used.

The detailed sources are [fan support](../msg/parity-fan-support.md), [response-tree floor](../msg/parity-tree-response-floor.md), [parity moment comparison](../msg/parity-moment-response.md), and [full-response stability](../msg/parity-response-stability.md). All four passed the [complete independent actual-file review](../msg/parity-fan-response-review.md) and were also read and reconstructed by the research lead. The spatial score dependency has its separate [source and canonical audit](../msg/spatial-score-concentration-review.md). This canonical consolidation and its three scoped pointer additions passed the [actual-file integration audit](../msg/parity-fan-response-review.md#canonical-integration-audit).

The new source-support statement removes a specific singular term in the original model, while (16) retains and controls the mean conditional-kernel term. The response lower bound remains exponentially small; the upper bound and initial-cooling estimate do not establish a nonzero macroscopic response, a critical thermal exponent, or a surviving continuum fourth amplitude.
