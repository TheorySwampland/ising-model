# Information retained by the original source parity

Research date: 2026-10-08. Complete discrete parity retains the thermal information of the original positive four-source lift under sufficiently weak finite spatial changes. The source family keeps the vacuum conditional spin kernel at each parameter. This permits exact source Fisher and relative-entropy identities, followed by an optimized two-step Hölder estimate using the actual source density ceiling.

For an initial segment of the unchanged physical cooling path of length \(\varepsilon R^{-2}\), the two source information losses are \(O(\varepsilon^2R^{-1}(1+\log R)^4)\). A single baseline vacuum conditional kernel reconstructs the full source lift in both directed relative entropies and with total-variation error \(O(\varepsilon R^{-1/2}(1+\log R)^2)\). The accepted initial-cooling Gronwall estimate supplies the logarithmic source ceiling. The prescribed staircase is not replaced or placed in this weak regime.

## Original source family

Fix the original four nonnegative profiles and their independently summed lattice weights, their normalization \(A_R\), and the scale \(R\). Let \(d\) be a finite real edge field. Consider the actual canonical cubic ferromagnets

\[
J_u=J_0+ud,\qquad 0\le u\le1,\qquad
\beta_c/2\le J_{u,e}\le\beta_c
\quad\text{for every physical edge }e.
\tag{1}
\]

Let \(\mathbb V_u=\mu_{J_u}^{\otimes4}\), \(p_x=\prod_{j=1}^4\sigma_x^{(j)}\), and \(\pi_u=\mathbb V_u|_p\). The original normalized clock insertion is \(F_R\); set \(X_R=[F_R(\Theta)+F_R(\Phi)]/2\) using the same two clock copies as in [the positive parity construction](charged-cut-parity-response.md#common-parity-kernel). Assume \(c_0>0\), as in the original application; the support argument below also gives \(c_u>0\) throughout (1). The actual Gram kernel, normalization, parity source, and physical lift are

\[
\begin{gathered}
P_u(p)=\mathbb E_{\mathbb V_u}(X_R\mid p),\qquad
0\le P_u\le1,\qquad
c_u=\mathbb E_{\mathbb V_u}X_R=\frac{D_R(J_u)}{2A_R}>0,\qquad
\eta_u=\log\frac1{c_u},\\
\mu_u^{\rm src}(dp)=\frac{P_u(p)}{c_u}\pi_u(dp),\qquad
\nu_u(d\sigma)=\frac{P_u(p)}{c_u}\mathbb V_u(d\sigma).
\end{gathered}
\tag{2}
\]

The symbols \(\mu_u^{\rm src}\) and \(\nu_u\) always denote these original source laws. The latter is not a product of four source laws and is not asserted to be a physical source Gibbs dynamics. Its conditional distribution given parity is exactly the vacuum conditional kernel \(K_u=\mathbb V_u(\,\cdot\,\mid p)\). The input \(\eta_u\) is the logarithm of the density ceiling \(P_u/c_u\le e^{\eta_u}\), not the actual relative entropy.

## Common support and bounded scores

Put

\[
B=\sum_ed_e\sum_{j=1}^4Y_e^{(j)},\qquad
Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)},\qquad
|B|\le4\|d\|_1.
\]

The accepted bounded physical tilt and conditional construction give common versions

\[
\begin{gathered}
b_u(p)=\mathbb E_{\mathbb V_0}(e^{uB}\mid p)>0,\qquad
a_u(p)=\mathbb E_{\mathbb V_0}(X_Re^{uB}\mid p),\\
P_u=\frac{a_u}{b_u},\qquad
c_u=\frac{\mathbb E_{\pi_0}a_u}{\mathbb E_{\mathbb V_0}e^{uB}},\qquad
\mu_u^{\rm src}(dp)=\frac{a_u(p)}{\mathbb E_{\pi_0}a_u}\pi_0(dp),\\
K_u(d\sigma\mid p)=\frac{e^{uB}}{b_u(p)}K_0(d\sigma\mid p),
\qquad \nu_u=\mu_u^{\rm src}K_u.
\end{gathered}
\tag{3}
\]

These are the same conditional amplitudes as [the finite-window construction](charged-cut-parity-response.md#critical-construction-and-review), now on the finite linear path (1). The positive source support is common along this path. Here is an explicit justification for signed coefficient fields \(d\).

The finite Gram expansion has the five nonnegative edge coefficients
\(1,\sinh4J,\cosh4J-1,\cosh2J,2\sinh2J\).
Every nonconstant one is positive and increasing on the interval in (1), and

\[
0\le\partial_J\log\kappa(J)\le C_\kappa:=4\coth\beta_c.
\tag{4}
\]

Their logarithmic derivatives are respectively \(0,4\coth4J,4\coth2J,2\tanh2J,2\coth2J\), proving (4). Write \(d=d_+-d_-\), with disjoint nonnegative parts. Each positive coefficient product, each source amplitude, and its total normalization therefore satisfy, for \(u\ge v\),

\[
e^{-C_\kappa(u-v)\|d_-\|_1}
\le\frac{a_u}{a_v}
\le e^{C_\kappa(u-v)\|d_+\|_1}
\quad\text{on their common positive support}.
\tag{5}
\]

At finite volume, \(a_u\) is the source Gram amplitude at \(u\) divided by the vacuum amplitude at zero. Zero feature amplitudes contribute zero at every parameter; all coupling coefficients that change here stay positive. This proves common support and (5) before taking a limit.

At fixed \(R\) and fixed finite perturbation support, test these nonnegative amplitude inequalities against finite-parity cylinder events. The bounded physical tilt and local canonical convergence pass them to the actual amplitudes in (3). Use rational parameters first. Boundedness of \(B\) gives a common analytic version of \(a_u,b_u\) by their conditional power series, so continuity extends the inequalities simultaneously to all parameters. No pointwise limit of finite-volume conditionals given the entire parity field is assumed.

The same two bounds apply to \(\mathbb E_{\pi_0}a_u/\mathbb E_{\pi_0}a_v\). Division consequently gives

\[
\boxed{
\left|\log\frac{d\mu_u^{\rm src}}{d\mu_v^{\rm src}}\right|
\le C_\kappa|u-v|\|d\|_1.
}
\tag{6}
\]

The conditional density \(K_u/K_v\) in (3) is also bounded above and below, since \(B\) is bounded. Thus all full source laws \(\nu_u\), and all observed source laws \(\mu_u^{\rm src}\), are mutually absolutely continuous on their respective common supports. Their log densities have bounded parameter derivatives at fixed support, so every Fisher quantity and relative entropy used below is finite. Common support is proved directly; it is not inferred from a relative-entropy upper bound.

## Actual source Fisher loss

Define the matching-vacuum conditional variance

\[
U_u(p)=\operatorname{Var}_{K_u(\cdot\mid p)}B.
\]

Let \(\dot L_u^{\rm src}\) be the score of \(\nu_u\) with respect to the fixed reference \(\nu_0\), and let \(\dot l_u^{\rm src}\) be the score of \(\mu_u^{\rm src}\) with respect to \(\mu_0^{\rm src}\). Formula (3) gives

\[
\dot L_u^{\rm src}
=\dot l_u^{\rm src}(p)+B-\mathbb E_{K_u}B.
\]

The last summand has conditional mean zero. Orthogonality in \(L^2(\nu_u)\) therefore proves the exact actual-source Fisher gap

\[
\boxed{
\mathcal I_\nu(u)-\mathcal I_{\rm par}^{\rm src}(u)
=\mathbb E_{\mu_u^{\rm src}}U_u,
\quad
\mathcal I_\nu(u)=\mathbb E_{\nu_u}(\dot L_u^{\rm src})^2,\quad
\mathcal I_{\rm par}^{\rm src}(u)
=\mathbb E_{\mu_u^{\rm src}}(\dot l_u^{\rm src})^2.
}
\tag{7}
\]

Equivalently, the term \(\partial_u\log P_u-\partial_u\log c_u\) occurs in both full and observed source scores and cancels from their difference. No sign for that term is required.

For comparison with the accepted local-score notation, set
\(T_u=B-\mathbb V_uB\), \(m_e(u)=\mu_{J_u}Y_e\),
\(Z_u=\sum_e[d_e/m_e(u)^3](p_{e_-}p_{e_+}-m_e(u)^4)\), and \(S_u^\pi=\mathbb E_{\mathbb V_u}(T_u\mid p)\).
Here \(H_a=\sum_ea_e[\prod_jY_e^{(j)}-m_e(u)^4-m_e(u)^3\sum_j(Y_e^{(j)}-m_e(u))]\) uses the matching background. The exact identity \(Z_u=T_u+H_{d/m(u)^3}\) from [the local-score theorem](parity-local-score.md#local-parity-score-and-information-loss), together with (7), now interprets the previously proved source-weighted projection budget as

\[
\boxed{
\mathbb E_{\mu_u^{\rm src}}(S_u^\pi-Z_u)^2
+\mathcal I_\nu(u)-\mathcal I_{\rm par}^{\rm src}(u)
=\mathbb E_{\nu_u}H_{d/m(u)^3}^2.
}
\tag{8}
\]

Here \(S_u^\pi\) remains the vacuum parity score; it is not identified with the observed source score. The Fisher interpretation follows from the explicitly defined source family and its score cancellation, in addition to the earlier conditional-variance identity.

## Accepted vacuum bounds

Use the finite critical labelled-endpoint matrix of [the spatial score theorem](spatial-score-concentration.md#endpoint-kernel):

\[
P(d)_{e\alpha,f\gamma}
=\sqrt{|d_ed_f|}\,G_c(x_e^\alpha,x_f^\gamma),\qquad
H^2=\operatorname{Tr}P(d)^2,\qquad
r=\|P(d)\|_{\rm op},\qquad
H,r\le C_{\rm sc}\|d\|_{3/2}.
\tag{9}
\]

Shared physical endpoints retain their separate labels. Write \(m_-=\tanh(\beta_c/2)>0\). Let \(C_0=1152\sqrt{\mathcal B}\), where \(\mathcal B=(2K_{\rm IR})^4[12+312(\pi^2/6-1)]\), as in [the remainder moment theorem](parity-local-score.md#actual-field-and-theorem). The accepted matching conditional-variance estimate is

\[
\boxed{
\|U_u\|_{L^p(\pi_u)}
\le C_U p^4\|d\|_2^2,\qquad p\ge1,\qquad
C_U=16C_0^2m_-^{-6}.
}
\tag{10}
\]

This follows from \(U_u\le\mathbb E_{\mathbb V_u}[H_{d/m(u)^3}^2\mid p]\), conditional Jensen, and the all-moment remainder bound. Its complete proof and the following density estimate are already retained in [the vacuum information theorem](parity-thermal-information-transfer.md#conditional-variance-moment).

For \(\alpha>1\) and \(\alpha|v-u|r<1\), that theorem gives

\[
\left\|\frac{d\pi_v}{d\pi_u}\right\|_{L^\alpha(\pi_u)}
\le\exp\!\left[
\frac{\alpha(v-u)^2H^2}{1-\alpha|v-u|r}
\right].
\tag{11}
\]

Only the vacuum estimate (11) is imported. It is not asserted for source densities without the separate source-ceiling step below, and no full source entropy is replaced by four times a single-copy entropy.

## Optimized endpoint-source transport

Fix \(0\le s<t\le1\), put \(\ell=t-s\), choose \(\alpha>1\) with \(\alpha\ell r<1\), and define

\[
\beta_\alpha=\frac{\alpha}{\alpha-1},\qquad
\Lambda_\alpha(\ell)
=\frac{\alpha\ell^2H^2}{1-\alpha\ell r},\qquad
\eta_*=\max\{\eta_s,\eta_t\}.
\tag{12}
\]

For either endpoint \(v\in\{s,t\}\), every \(u\in[s,t]\), and any real \(p\ge1\), two applications of Hölder give

\[
\begin{aligned}
\mathbb E_{\mu_v^{\rm src}}U_u
&\le e^{\eta_v/p}\|U_u\|_{L^p(\pi_v)}\\
&\le e^{[\eta_v+\Lambda_\alpha(\ell)]/p}
\|U_u\|_{L^{p\beta_\alpha}(\pi_u)}\\
&\le C_U\beta_\alpha^4p^4
e^{[\eta_v+\Lambda_\alpha(\ell)]/p}\|d\|_2^2.
\end{aligned}
\tag{13}
\]

For the first step, the endpoint source density \(\rho_v=P_v/c_v\) has mean one and satisfies \(0\le\rho_v\le e^{\eta_v}\). Thus \(\|\rho_v\|_{p/(p-1)}\le e^{\eta_v/p}\); at \(p=1\), use the density ceiling directly. For the second step, apply Hölder with exponents \(\alpha,\beta_\alpha\) to \(U_u^p(d\pi_v/d\pi_u)\), then take a \(p\)-th root and use (11). In particular, the density cost appears divided by \(p\).

Choosing \(p=1+\eta_v+\Lambda_\alpha(\ell)\) proves

\[
\boxed{
\mathbb E_{\mu_v^{\rm src}}U_u
\le eC_U\beta_\alpha^4
\bigl[1+\eta_v+\Lambda_\alpha(\ell)\bigr]^4\|d\|_2^2.
}
\tag{14}
\]

This choice is permitted by the real-order moment estimate (10). For a matching parameter, the first Hölder step alone, with \(p=1+\eta_u\), gives

\[
\boxed{
0\le\mathcal I_\nu(u)-\mathcal I_{\rm par}^{\rm src}(u)
\le eC_U(1+\eta_u)^4\|d\|_2^2.
}
\tag{15}
\]

Neither estimate needs a lower bound on full or observed Fisher information; no relative-loss claim follows without one.

## Both directed source entropy gaps

For the conditional exponential family in (3), a common kernel based at \(s\) has log normalizer
\(A_p(u)=\log\mathbb E_{K_s(\cdot\mid p)}e^{(u-s)B}\).
Boundedness of \(B\) gives \(A_p''(u)=U_u(p)\). The accepted conditional entropy identities, or direct integration of this second derivative, are

\[
\begin{aligned}
D(K_t(\cdot\mid p)\Vert K_s(\cdot\mid p))
&=\int_s^t(u-s)U_u(p)\,du,\\
D(K_s(\cdot\mid p)\Vert K_t(\cdot\mid p))
&=\int_s^t(t-u)U_u(p)\,du.
\end{aligned}
\tag{16}
\]

Define the full-versus-observed source information losses

\[
\begin{aligned}
\mathcal G_{\rm src}(t,s)
&=D(\nu_t\Vert\nu_s)
-D(\mu_t^{\rm src}\Vert\mu_s^{\rm src}),\\
\mathcal G_{\rm src}(s,t)
&=D(\nu_s\Vert\nu_t)
-D(\mu_s^{\rm src}\Vert\mu_t^{\rm src}).
\end{aligned}
\tag{17}
\]

The common-support argument makes these finite differences legitimate. Relative-entropy disintegration using \(\nu_u=\mu_u^{\rm src}K_u\) and (16) proves

\[
\boxed{
\begin{aligned}
\mathcal G_{\rm src}(t,s)
&=\int_s^t(u-s)\mathbb E_{\mu_t^{\rm src}}U_u\,du,\\
\mathcal G_{\rm src}(s,t)
&=\int_s^t(t-u)\mathbb E_{\mu_s^{\rm src}}U_u\,du.
\end{aligned}}
\tag{18}
\]

The endpoint source laws are different in the two directions. Substituting (14) consequently gives

\[
\boxed{
0\le\mathcal G_{\rm src}(t,s),\mathcal G_{\rm src}(s,t)
\le\frac{eC_U}{2}\beta_\alpha^4\ell^2
\bigl[1+\eta_*+\Lambda_\alpha(\ell)\bigr]^4\|d\|_2^2.
}
\tag{19}
\]

The logarithmic density ceiling has produced a fourth power, not its exponential. This is an absolute information-loss estimate for the original source family.

## One baseline reconstruction kernel

Keep the vacuum kernel \(K_0\) fixed and define
\(\widetilde\nu_t=\mu_t^{\rm src}K_0\).
The kernel depends only on the known vacuum baseline. It depends on neither the interpolation parameter nor the source profiles. Both \(\nu_t\) and \(\widetilde\nu_t\) have parity marginal \(\mu_t^{\rm src}\), so disintegration gives

\[
\begin{aligned}
D(\nu_t\Vert\widetilde\nu_t)
&=\int_0^t u\,\mathbb E_{\mu_t^{\rm src}}U_u\,du
=\mathcal G_{\rm src}(t,0),\\
D(\widetilde\nu_t\Vert\nu_t)
&=\int_0^t(t-u)\mathbb E_{\mu_t^{\rm src}}U_u\,du.
\end{aligned}
\tag{20}
\]

The reverse reconstruction entropy also uses \(\mu_t^{\rm src}\). It is generally not \(\mathcal G_{\rm src}(0,t)\), whose endpoint law is \(\mu_0^{\rm src}\).

Assume \(\alpha r<1\), and put \(\eta_{\max}=\sup_{0\le u\le1}\eta_u\). This supremum is finite at fixed support by (3)–(6). Define
\(\mathcal A_\alpha=1+\eta_{\max}+\Lambda_\alpha(1)\).
Equation (14), followed by Pinsker with \(\|\cdot\|_{\rm TV}=\tfrac12\|\cdot\|_1\), yields uniformly for \(t\in[0,1]\)

\[
\boxed{
\begin{aligned}
D(\nu_t\Vert\widetilde\nu_t),D(\widetilde\nu_t\Vert\nu_t)
&\le\frac{eC_U}{2}\beta_\alpha^4
\mathcal A_\alpha^4\|d\|_2^2,\\
\|\nu_t-\widetilde\nu_t\|_{\rm TV}
&\le\frac{\sqrt{eC_U}}2\beta_\alpha^2
\mathcal A_\alpha^2\|d\|_2.
\end{aligned}}
\tag{21}
\]

The factor in the second line is \(\sqrt{D/2}\) after insertion of the first-line bound. Reconstruction is through a regular conditional kernel on the complete discrete parity record; this is not an algorithm for sampling that kernel or recovery from continuum parity white noise.

## Weak initial segment of the original cooling

Return to the homogeneous critical baseline and unchanged original window \(W_R\), with \(|W_R|\le C_WR^3\). Fix a sufficiently small constant \(\varepsilon>0\), and set

\[
s_R^{\rm w}=\varepsilon R^{-2},\qquad
d_e=-s_R^{\rm w}\mathbf1_{W_R}(e),\qquad
J_\theta=\beta_c-\theta s_R^{\rm w}\mathbf1_{W_R},
\quad0\le\theta\le1.
\tag{22}
\]

For large \(R\), this lies in (1). It is the initial segment of the original physical cooling \(J(s)=\beta_c-s\mathbf1_{W_R}\), with \(s=\theta s_R^{\rm w}\); it is not a surrogate window or a replacement staircase.

Use its original tangent coordinate \(u_{\rm cool}(s)=\log[\tanh\beta_c/\tanh(\beta_c-s)]\), and write \(\eta_R(s)=\log[2A_R/D_R(J(s))]\) for the ceiling in the physical coordinate. The accepted [initial-cooling Gronwall estimate](parity-response-control.md#initial-cooling-stability), together with the unchanged source normalization, gives

\[
\eta_R(s)
\le[\eta_R(0)+1]e^{CR^2u_{\rm cool}(s)}-1,\qquad
\eta_R(0)\le6\log R+C.
\tag{23}
\]

Since \(u_{\rm cool}(s)\le Cs\) on this weak interval, (23) implies
\(\sup_{0\le\theta\le1}\eta_R(\theta s_R^{\rm w})\le C_\varepsilon(1+\log R)\).
Only this logarithmic ceiling is used. The stronger condition that would make the deficit ratio converge to one is not asserted at the scale (22).

The deterministic spatial norms satisfy

\[
\|d\|_{3/2}\le C_W^{2/3}\varepsilon,\qquad
\|d\|_2^2\le C_W\varepsilon^2R^{-1},\qquad
H,r\le C_{\rm sc}C_W^{2/3}\varepsilon.
\tag{24}
\]

Choose \(\varepsilon\) so that \(2C_{\rm sc}C_W^{2/3}\varepsilon<1\). With \(\alpha=\beta_\alpha=2\), \(\Lambda_\alpha(1)\) is uniformly bounded. Equations (15), (19), and (21) therefore prove

\[
\boxed{
\begin{gathered}
\sup_{0\le s<t\le1}
\{\mathcal G_{\rm src}(t,s),\mathcal G_{\rm src}(s,t)\}
\le C_\varepsilon\varepsilon^2R^{-1}(1+\log R)^4,\\
\sup_{0\le t\le1}
\{D(\nu_t\Vert\mu_t^{\rm src}K_0),
D(\mu_t^{\rm src}K_0\Vert\nu_t)\}
\le C_\varepsilon\varepsilon^2R^{-1}(1+\log R)^4,\\
\sup_{0\le t\le1}\|\nu_t-\mu_t^{\rm src}K_0\|_{\rm TV}
\le C_\varepsilon\varepsilon R^{-1/2}(1+\log R)^2.
\end{gathered}}
\tag{25}
\]

The Fisher loss has the same first-line order when differentiated with respect to the normalized parameter \(\theta\) of (22). With respect to the physical cooling coordinate \(s\), its score uses \(d=-\mathbf1_{W_R}\), and the corresponding bound is \(CR^3(1+\log R)^4\). The entropy and reconstruction statements over the weak physical interval are invariant under this reparameterization.

The critical vacuum baseline is the same for every \(R\) and every choice of the original profiles, so \(K_0\) can be fixed once independently of them. Each endpoint source parity law is absolutely continuous with respect to \(\pi_0\), by its finite physical tilt followed by its parity density in (2). A single \(\pi_0\)-almost-sure version of \(K_0\) therefore serves all these laws; no intersection of uncountably many parameter-dependent exceptional sets is needed.

The prescribed original staircase has physical endpoint at least \(c/R\), so it need not satisfy the small endpoint-kernel condition used here. No assertion of vanishing source information loss along that staircase, no improved full response order, and no lower bound for the continuum fourth amplitude follows from (25).

The separate [conditional information floor](parity-conditional-information-floor.md#original-cooling-staircase) proves a complementary limitation for the unchanged original staircase: reconstruction of the original source lift through the fixed critical \(K_0\) has total-variation error at least \(1-e^{-\kappa R}\to1\), while both directed reconstruction KL divergences are at least \(cR\). More generally, vanishing total-variation error through such physical baseline kernels requires the actual coupling difference to vanish in \(\ell^2\). This does not rule out adaptive reconstruction kernels.

The separate [physical energy record theorem](parity-energy-record-reconstruction.md#exact-energy-and-quantization) reconstructs this same source lift over the full original physical interval \(0\le u\le s_R\) after augmenting parity by total cooling energy \(E\), or a width-\(\Delta\) quantization of its parity-centered residual. One fixed critical kernel conditioned on the augmented record gives both directed reconstruction KL bounds \(u^2\Delta^2/8\), total-variation error at most \(u\Delta/4\), and physical-coordinate Fisher loss at most \(\Delta^2/4\); exact \(E\) makes these losses zero. These statements do not estimate or cancel the observed source score \(\partial_u\log P_u-\partial_u\log c_u\) or improve the full thermal response.

## Scope and provenance

The new step is the quantitative composition for the actual original source family: its fixed-support Gram comparison makes both full and observed source scores legitimate, the parity-measurable source term cancels from their difference, and endpoint source ceilings combine with vacuum density transport at an optimized moment order. The proof gives both directed source information gaps and both directed reconstruction entropies without changing the source law.

The matching conditional-variance moment, vacuum density bound, conditional exponential-family identities, and initial-cooling Gronwall estimate are credited above as accepted inputs. Their old proofs are not repeated or counted as new. In particular, the logarithmic ceiling in (23) requires only the already proved Gronwall bound over \(O(R^{-2})\) initial cooling; it does not claim a new deficit-ratio limit.

The finite_audit coordinating branch proposed the source-family composition and original-path application. The slice_markov author independently reconstructed the normalization, support passage, optimized Hölder bound, Fisher cancellation, both reconstruction directions and their endpoint weights, the Pinsker coefficient, and the physical-parameter qualification before writing this source. The source_information_check branch separately reconstructed the proposed inequalities and support argument. The research lead's prior vacuum information theorem is a credited proof input, not a development review of this source. These are development checks, not an independent actual-file manuscript review. The completed [nonparticipating actual-file review](../msg/parity-source-information-transfer-review.md) passes all twenty-five equations and their stated scope.

The [complete source](../msg/parity-source-information-transfer.md) and this canonical version retain all twenty-five equations, their full proofs, and the original-source scope. The completed [nonauthor correspondence and pointer audit](../msg/parity-source-information-transfer-review.md#canonical-correspondence-and-pointer-audit) passes the canonical transfer and both scoped pointers. No shared-navigation file, old verifier, numerical scan, or commit was changed by this promotion.
