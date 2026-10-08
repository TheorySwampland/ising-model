# Cavity refinement of retained compensation

Research date: 2026-10-08. This proof sharpens the accepted retained-compensation cap by subtracting the exact cooling response forced by each edge's own tangent. Its time-resolved cavity envelope is no larger than the accepted time-resolved cap. A closed affine envelope is no larger than the accepted averaged cap, and its part proportional to the actual baseline loss has original-law mean at most \(\tau\mathbb E N\). The remaining background profile measures cooling of other edges. The proof preserves the four original profiles, normalization, stopping law, thermal window, and staircase. It does not prove an upper fraction of the actual entropy term for the remaining compensation.

## Original law and local quantity

Use the notation and fixed-window local-spin limits of the accepted [compensation theorem](../work/retained-cost-compensation.md). In particular, \(\zeta_0\) is the original critical law of the complete adaptive charge-stopping record, including the original independent seed when present. Its queried set \(F\) includes queried zero residues. Set

\[
N=|F\cap W|,\qquad
T=\sum_{e\in F\cap W}h(\eta_e),\qquad 0\le T\le2N,
\]

where \(h(0)=0\), \(h(1)=h(3)=1\), and \(h(2)=2\). No record is resampled or reweighted below.

Let \(t_c=\tanh\beta_c\), \(a_c=t_c/(1-t_c^2)\), and let \(v_c\in(0,1)\) be the full critical vacuum mean degree. For fixed finite \(F\), cool every tangent in the original finite window \(W\) to \(t_ce^{-u}\). Write \(\nu_e(u)\) for the full vacuum mean and \(\nu_e^F(u)\) for the mean after deleting \(F\), with \(\nu_e^F(u)=0\) if \(e\in F\). For \(e\in W\), define

\[
\begin{gathered}
\ell_e(u,F)=\nu_e(u)-\nu_e^F(u)\ge0,\qquad
\ell_e(F)=v_c-\nu_e^F(0)\in[0,v_c],\\
m_e(u)=v_c-\nu_e(u),\qquad
\epsilon_e(\tau)=\frac1\tau\int_0^\tau m_e(u)\,du,\\
\mathcal M_0(F)=\sum_{e\in W}\ell_e(F),\qquad
\mathcal M_0^{\rm ret}(F)=\sum_{e\in W\setminus F}\ell_e(F),\\
\mathcal C_\tau(F)=\sum_{e\in W}
\left[\ell_e(F)-\frac1\tau\int_0^\tau\ell_e(u,F)\,du\right].
\end{gathered}
\tag{CV1}
\]

Thus \(\mathcal M_0=v_cN+\mathcal M_0^{\rm ret}\). All full-background profiles \(m_e,\epsilon_e\) are independent of \(F\). The accepted mean monotonicity gives \(0\le\nu_e^F(u)\le\nu_e^F(0)\le v_c\) and \(0\le\nu_e(u)\le v_c\). Its homogeneous comparison gives \(\epsilon_e\le\epsilon_c(\tau)\to0\).

All finite identities below pass at fixed \(W,F,\tau\) through the established bounded local-spin tilt. The edge means and their derivatives are local spin expressions. Finite deletion and finite cooling are local changes of the prescribed critical state. No infinite vacuum-flow law is introduced. At the final averaging step, every cost is bounded at fixed \(W\), so the accepted critical record-law passage applies even though no moment of the full queried set is assumed.

## Exact single-edge cooling

For a retained edge of tangent \(t\), let \(g\) be the endpoint two-point function with that edge removed. The cavity identity is

\[
\nu=\frac{2tg}{1+tg}.
\]

Equivalently, the finite even-subgraph polynomial is \(A+tB\), and the vacuum residue polynomial is its square. Its edge degree is binomial with two trials and success probability \(p=tB/(A+tB)=\nu/2\). Keeping every other tangent fixed and multiplying this one by \(e^{-u}\) changes a baseline mean \(v\) to

\[
b_u(v)=\frac{ve^{-u}}{1-v/2+(v/2)e^{-u}},
\qquad s_u(v)=v-b_u(v).
\tag{CV2}
\]

Cooling any additional edges can only decrease their cavity correlation by GKS. Consequently

\[
\boxed{
\nu_e^F(u)\le b_u(v_c-\ell_e(F)),\qquad
\nu_e(u)\le b_u(v_c).}
\tag{CV3}
\]

The first inequality also holds for a queried edge, since then both its sides are zero. The single-edge formula may first use the corresponding finite-box baseline mean; continuity of \(b_u\) gives (CV3) in the prescribed local limit. This does not compare a finite-box mean directly with an infinite homogeneous mean.

Define the nonnegative full-background remainder

\[
r_e(u)=b_u(v_c)-\nu_e(u)=m_e(u)-s_u(v_c)\ge0.
\tag{CV4}
\]

It is exactly the additional decrease of this edge's full mean caused by cooling the other edges of \(W\), relative to cooling this edge alone. This interpretation concerns means; it does not assert monotonicity of any covariance difference.

The following elementary properties hold on \(0\le v\le v_c<1\). With \(x=e^{-u}\) and \(c=(1-x)/2\),

\[
b_u'(v)=\frac{x}{(1-cv)^2}\le1,\qquad
b_u''(v)=\frac{2cx}{(1-cv)^3}\ge0.
\tag{CV5}
\]

Indeed \(1-cv\ge(1+x)/2\ge\sqrt x\). Thus \(s_u\) is increasing, \(b_u\) is convex, and \(b_u(0)=0\). Also \(b_u(v)\ge e^{-u}v\).

## Time-resolved cavity envelope

For \(0\le z\le v_c\), define

\[
\begin{aligned}
\widehat\eta_{e,u}(z)
&=\min\{z,\ m_e(u)-s_u(v_c-z)\}\\
&=\min\{z,\ z-b_u(v_c)+b_u(v_c-z)+r_e(u)\},\\
\widehat\psi_{e,\tau}(z)
&=\frac1\tau\int_0^\tau\widehat\eta_{e,u}(z)\,du.
\end{aligned}
\tag{CV6}
\]

These functions are nonnegative and increasing in \(z\), vanish at \(z=0\), and satisfy \(\widehat\eta_{e,u}(v_c)=m_e(u)\), hence \(\widehat\psi_{e,\tau}(v_c)=\epsilon_e\). Nonnegativity follows from \(m_e(u)\ge s_u(v_c)\ge s_u(v_c-z)\). The derivative of the second branch in the second line is \(1-b_u'(v_c-z)\ge0\); the first branch is increasing as well.

Equation (CV3) gives

\[
\ell_e(u,F)\ge
\nu_e(u)-b_u(v_c-\ell_e(F)).
\]

Combine this with \(\ell_e(u,F)\ge0\). Subtracting from \(\ell_e(F)\) proves the recordwise estimate

\[
\boxed{
\ell_e(F)-\ell_e(u,F)
\le\widehat\eta_{e,u}(\ell_e(F))
\le\min\{\ell_e(F),m_e(u)\}.}
\tag{CV7}
\]

The second inequality uses \(s_u\ge0\). In particular, with the accepted \(\psi_{e,\tau}(z)=\tau^{-1}\int_0^\tau\min\{z,m_e(u)\}\,du\),

\[
\boxed{
\mathcal C_\tau(F)
\le\sum_{e\in W}\widehat\psi_{e,\tau}(\ell_e(F))
\le\sum_{e\in W}\psi_{e,\tau}(\ell_e(F)).}
\tag{CV8}
\]

This directly refines (RC7) of the accepted theorem. A queried edge contributes exactly \(\epsilon_e\), both to the actual signed compensation and to the displayed cavity cap. The signed compensation itself can be negative.

## Closed affine envelope

Put \(p_c=v_c/2\), and define

\[
\begin{gathered}
d_c(\tau)=\frac1\tau\int_0^\tau s_u(v_c)\,du
=v_c+\frac2\tau\log(1-p_c+p_ce^{-\tau}),\\
\alpha_\tau=\frac{d_c(\tau)}{v_c},\qquad
\rho_e(\tau)=\frac1\tau\int_0^\tau r_e(u)\,du
=\epsilon_e(\tau)-d_c(\tau)\ge0,\\
\varphi_{e,\tau}(z)=\min\{z,\alpha_\tau z+\rho_e\}
=\alpha_\tau z+\min\{(1-\alpha_\tau)z,\rho_e\}.
\end{gathered}
\tag{CV9}
\]

For \(\tau>0\), \(0<\alpha_\tau<1\). The expression for \(d_c\) follows by integrating \(b_u(v_c)=-2\partial_u\log(1-p_c+p_ce^{-u})\). The lower bound \(b_u(v_c)\ge e^{-u}v_c\) gives

\[
0\le\alpha_\tau\le A_\tau
:=1-\frac{1-e^{-\tau}}\tau
=\frac1\tau\int_0^\tau(1-e^{-u})\,du
\le\frac\tau2.
\tag{CV10}
\]

Convexity and \(b_u(0)=0\) imply

\[
b_u(v_c-z)\le\left(1-\frac z{v_c}\right)b_u(v_c).
\]

Substitute this into (CV6), integrate, and use concavity of \(y\mapsto\min\{z,y\}\). The resulting comparison is

\[
\boxed{
0\le\widehat\psi_{e,\tau}(z)
\le\varphi_{e,\tau}(z)
\le\min\{z,\epsilon_e\},
\qquad 0\le z\le v_c.}
\tag{CV11}
\]

For the last inequality, \(\alpha_\tau z+\rho_e\le\alpha_\tau v_c+\rho_e=\epsilon_e\). The affine cap is increasing, vanishes at zero, and equals \(\epsilon_e\) at \(v_c\), because \(\epsilon_e\le v_c\). The cavity cap is therefore no larger than both the old time-resolved cap and the new affine cap. No ordering between those latter two caps is needed or asserted.

Summing the affine bound gives the explicit recordwise refinement

\[
\boxed{
\mathcal C_\tau(F)
\le\alpha_\tau\mathcal M_0(F)
+\sum_{e\in W}\min\{(1-\alpha_\tau)\ell_e(F),\rho_e\}
\le\sum_{e\in W}\min\{\ell_e(F),\epsilon_e\}.}
\tag{CV12}
\]

Both outer bounds contain the exact queried contribution \(\sum_{e\in F\cap W}\epsilon_e\). An equivalent split of the middle expression is

\[
\sum_{e\in F\cap W}\epsilon_e
+\alpha_\tau\mathcal M_0^{\rm ret}(F)
+\sum_{e\in W\setminus F}
\min\{(1-\alpha_\tau)\ell_e(F),\rho_e\}.
\tag{CV13}
\]

The exact original-law score identity is

\[
\delta_0=\mathbb ET-\mathbb E\mathcal M_0(F)\ge0.
\]

Together with \(T\le2N\) and (CV10), it replaces the first term of (CV12) by a query-count term with a linear cooling coefficient:

\[
\boxed{
\begin{aligned}
\mathbb E_{\zeta_0}\mathcal C_\tau(F)
&\le 2\alpha_\tau\mathbb E_{\zeta_0}N
+\mathbb E_{\zeta_0}\sum_{e\in W}
\min\{(1-\alpha_\tau)\ell_e(F),\rho_e\}\\
&\le\tau\mathbb E_{\zeta_0}N
+\mathbb E_{\zeta_0}\sum_{e\in W}\min\{\ell_e(F),\rho_e\}.
\end{aligned}}
\tag{CV14}
\]

This is an unconditional upper bound for the actual signed compensation, not an additional hypothesis on the record. The second line is a useful decomposition of that bound, but need not be smaller than the earlier full affine expression after its first term has been enlarged.

The remaining deterministic profile has an exact background sum. For the accepted centered full-vacuum scalar \(B_0^W(\tau)\),

\[
\boxed{
\sum_{e\in W}\rho_e
=\frac{B_0^W(\tau)}\tau-|W|d_c(\tau)\ge0.}
\tag{CV15}
\]

Thus the affine refinement removes the explicit single-edge binomial response from the background profile. It does not supply a source-scale upper estimate for the remaining clipped sum relative to the actual entropy term.

## Baseline prediction observer

This section makes the cap improvement observable using precisely the accepted baseline prediction kernel, distance screen, and enclosing sets. Let \(U=V(F)\), \(\Sigma_D=\partial_{\rm in}D\), and define, for each finite \(D\supseteq U\),

\[
z_e^D(F)=
\begin{cases}
v_c,&e\cap D\ne\varnothing,\\
\min\{v_c,2a_cP_{\Sigma_D}^c(x,y)\},
&e=xy,\ e\cap D=\varnothing,
\end{cases}
\qquad
z_e^{\rm dist}(F)
=\min\left\{v_c,\frac{24a_cK_*}{1+2d_e(U)}\right\}.
\tag{CV16}
\]

The accepted [prediction deletion bound](../work/boundary-prediction-deletion.md#nonlinear-deletion-bound) and [distance screen](../work/boundary-prediction-screen.md#nonlinear-prediction-screen) give \(\ell_e(F)\le z_e^D(F)\) and \(\ell_e(F)\le z_e^{\rm dist}(F)\). Both inputs equal \(v_c\) on queried edges. When \(F=\varnothing\), define every observer below to be zero.

For any collection of increasing nonnegative functions \(h_e:[0,v_c]\to\mathbb R_+\) with \(h_e(0)=0\), put

\[
\mathfrak O_h(F)
=\min\left\{
\inf_{\substack{D\supseteq U\\D\ {\rm finite}}}
\sum_{e\in W}h_e(z_e^D(F)),
\quad\sum_{e\in W}h_e(z_e^{\rm dist}(F))
\right\}.
\tag{CV17}
\]

Then \(\sum_e h_e(\ell_e(F))\le\mathfrak O_h(F)\). Apply this to \(h_e=\widehat\psi_{e,\tau}\), \(h_e=\varphi_{e,\tau}\), and \(h_e(z)=\min\{z,\epsilon_e\}\). The last choice is exactly the accepted edge-dependent averaged-cap observer \(\mathfrak A_{\boldsymbol\epsilon}\). Equations (CV8) and (CV11) give

\[
\boxed{
\mathcal C_\tau(F)
\le\mathfrak O_{\widehat\psi}(F)
\le\mathfrak O_\varphi(F)
\le\mathfrak A_{\boldsymbol\epsilon}(F).}
\tag{CV18}
\]

Moreover \(\mathfrak O_{\widehat\psi}\le\mathfrak O_\psi\), where \(\psi\) is the accepted time-resolved cap. Every queried edge contributes exactly \(\epsilon_e\) to all four observers. The accepted bounds therefore also apply:

\[
\mathfrak O_{\widehat\psi},\ \mathfrak O_\varphi
\le\mathfrak R_W(F)+\sum_{e\in F\cap W}\epsilon_e,
\qquad
\mathfrak O_{\widehat\psi},\ \mathfrak O_\varphi
\le\frac{B_0^W(\tau)}\tau.
\tag{CV19}
\]

For a uniform-profile version, replace \(\rho_e\) in (CV9) by \(\epsilon_c(\tau)-d_c(\tau)\ge\rho_e\); it is still no larger than the accepted uniform averaged cap. No comparison of prediction kernels across cooled backgrounds is used.

Keep the actual \(S(\tau)=[L(\tau)+D_{\rm KL}(\zeta_0\Vert\zeta_\tau)]/\tau\). The exact entropy identity remains

\[
\delta_0=S(\tau)-\mathbb E_{\zeta_0}\mathcal C_\tau(F).
\]

Consequently the concrete observer refinement yields

\[
\boxed{
\delta_0\ge
\left[S(\tau)-\mathbb E_{\zeta_0}\mathfrak O_{\widehat\psi}(F)\right]_+
\ge
\left[S(\tau)-\mathbb E_{\zeta_0}\mathfrak O_\varphi(F)\right]_+.}
\tag{CV20}
\]

It inherits the accepted improvement over the former retained observer. Neither (CV14) nor (CV20) proves that its remaining correction is a useful upper fraction of actual \(S\).

## Off-edge response interface

The following exact differential formula records what remains after single-edge response. It is a separate interface, not a replacement for the proved cap.

For the full and deleted cooled spin backgrounds, write \(G_u\) and \(H_u\). For edge probes \(e=xy\), \(f=zw\), put

\[
\begin{gathered}
C_G(e,f;u)=\operatorname{Cov}_{G_u}(\sigma_x\sigma_y,\sigma_z\sigma_w),
\qquad C_H(e,f;u)=\operatorname{Cov}_{H_u}(\sigma_x\sigma_y,\sigma_z\sigma_w),\\
P_G(e,f;u)=G_u(x,z)G_u(y,w)+G_u(x,w)G_u(y,z),\\
P_H(e,f;u)=H_u(x,z)H_u(y,w)+H_u(x,w)H_u(y,z),\\
\Gamma_{ef}(u)=P_G(e,f;u)-P_H(e,f;u)\ge0.
\end{gathered}
\tag{CV21}
\]

The accepted [clock identity and positive character monotonicity](../work/spatial-energy-response.md#clock-proof) write each covariance as \(c_--c_+\) and its two-propagator sum as \(c_-+c_+\). Since each \(c_\pm\) increases from \(H_u\) to \(G_u\),

\[
\boxed{|C_G(e,f;u)-C_H(e,f;u)|\le\Gamma_{ef}(u).}
\tag{CV22}
\]

This holds for arbitrary pair probes, including repeated endpoint labels. It does not assert that the covariance difference has a sign.

Set \(Q=F\cap W\), \(K=W\setminus F\), and \(a(u)=t_ce^{-u}/(1-t_c^2e^{-2u})\). Distinct retained-edge degree covariances equal \(2a(u)^2\) times their Ising energy covariance. The diagonal degree variance is \(\nu(1-\nu/2)\), by the binomial formula. Hence, for \(e\in K\), exact normalized differentiation gives

\[
\begin{aligned}
\ell_e'(u,F)
={}&-\kappa_e(u)\ell_e(u,F)\\
&-2a(u)^2\sum_{f\in K\setminus\{e\}}
[C_G(e,f;u)-C_H(e,f;u)]\\
&-2a(u)^2\sum_{f\in Q}C_G(e,f;u),\\
\kappa_e(u)
={}&1-\frac{\nu_e(u)+\nu_e^F(u)}2\in[1-v_c,1].
\end{aligned}
\tag{CV23}
\]

A queried \(f\) has zero degree in the deleted graph, so its contribution is the full \(C_G\). Replacing that term by \(C_G-C_H\) would be incorrect: the spin energy probe in \(H_u\) need not have zero covariance even when its interaction edge was deleted.

Put

\[
\mathcal B_e(u,F)
=\sum_{f\in K\setminus\{e\}}\Gamma_{ef}(u)
+\sum_{f\in Q}C_G(e,f;u)\ge0,
\qquad
k_\tau(u)=\frac{1-e^{-(\tau-u)}}\tau.
\]

Equation (CV22), \(\kappa_e\le1\), and \(\ell_e\ge0\) imply

\[
\ell_e'(u,F)+\ell_e(u,F)\ge-2a(u)^2\mathcal B_e(u,F).
\]

Integrating with the factor \(e^u\), then averaging over \([0,\tau]\), gives

\[
\boxed{
\mathcal C_\tau(F)
\le\sum_{e\in Q}\epsilon_e
+A_\tau\mathcal M_0^{\rm ret}(F)
+2\int_0^\tau k_\tau(u)a(u)^2
\sum_{e\in K}\mathcal B_e(u,F)\,du.}
\tag{CV24}
\]

Here \(\int_0^\tau k_\tau(u)\,du=A_\tau\le\tau/2\). In particular, the retained off-edge term contains the deletion gain of two-propagator products, rather than two unrelated covariance envelopes. The queried-edge term remains separate.

## Baseline transport boundary

For completeness, (CV24) has a finite-dimensional interface linear in actual baseline pair losses. Let \(V=V(W)\), let \(A\) be the symmetric adjacency matrix of the edges in \(W\) on \(V\), and let \(G\) be the restriction of the full critical propagator \(G_c\) to \(V\times V\). Put

\[
D(u,F)=G_u-H_u\quad\hbox{on }V\times V,
\qquad E_u=\exp(a_cuGA).
\]

All entries of \(D\), \(G\), and \(A\) are nonnegative; no positive-semidefinite claim for \(D\) is used. For arbitrary endpoint probes \(x,y\in V\), normalized differentiation and (CV22) give

\[
D'(u,F)\le a_c[GA D(u,F)+D(u,F)AG]
\quad\hbox{entrywise}.
\]

Indeed the queried-edge derivatives are \(-a(u)C_G(xy,f;u)\le0\) and can be dropped in an upper bound. Expanding the retained two-propagator difference and using \(G_u\le G\) gives the displayed matrix inequality. Its positive linear evolution proves

\[
\boxed{D(u,F)\le E_uD(0,F)E_u^{\mathsf T}\quad\hbox{entrywise}.}
\tag{CV25}
\]

The ordered edge-pair sum has the exact trace identity

\[
\sum_{e,f\in W}\Gamma_{ef}(u)
=\operatorname{Tr}[A G_u A D(u,F)]
-\tfrac12\operatorname{Tr}[A D(u,F)A D(u,F)]
\le\operatorname{Tr}[A G A E_uD(0,F)E_u^{\mathsf T}].
\tag{CV26}
\]

The subtracted trace is nonnegative because its entrywise expansion has only nonnegative factors. Enlarging the retained sum to all ordered edge pairs is allowed because \(\Gamma_{ef}\ge0\). Also define

\[
J_W=\sup_{f\in W}\sum_{e\in W}P_c(e,f).
\]

The energy covariance bound and \(G_u\le G_c\) give \(\sum_{e\in K,f\in Q}C_G(e,f;u)\le J_WN\). Therefore

\[
\begin{aligned}
\mathcal C_\tau(F)\le{}&\sum_{e\in Q}\epsilon_e
+A_\tau\mathcal M_0^{\rm ret}(F)\\
&+2a_c^2\int_0^\tau k_\tau(u)
\operatorname{Tr}[A G A E_uD(0,F)E_u^{\mathsf T}]\,du
+2a_c^2A_\tau J_WN.
\end{aligned}
\tag{CV27}
\]

The trace is linear in the actual baseline pair-loss matrix \(D(0,F)\), so its original-law expectation is obtained by replacing that matrix with \(\mathbb E_{\zeta_0}D(0,F)\). This is an interface for a separate annealed pair-loss estimate.

For the original window of diameter \(O(R)\), the standing inverse-distance spin bound gives \(J_W\le CR\) and \(\|GA\|_\infty\le CR^2\). The resulting coarse evolution bound grows as \(\exp(CuR^2)\), while the queried interaction allowance is at most \(C\tau R\mathbb EN\). The original staircase retains its integer cap \(n_R\le\lfloor R\rfloor\), so its accepted [parameter conversion](../work/query-retained-cost.md#original-staircase-and-whole-correction) gives \(\tau_R\ge\beta_c/(2a_cR)\). These estimates therefore do not yield a vanishing source-scale allowance on that staircase. They are limitations of this upper envelope; they are not lower bounds on the actual compensation or on its error.

## Proof status

The main result is the proved cavity and affine refinement (CV7)–(CV20), including the explicit original-law bound (CV14). The off-edge formulas (CV22)–(CV27) are scoped interfaces and do not close an actual-entropy upper budget. This source preserves all original-law and source conventions, and makes no claim of positivity of the compensated bracket or of a nonzero continuum fourth deficit.

The hub and thermodynamic-limit contributors developed and checked the cavity caps and off-edge formulas. The research lead contributed the single-edge cavity comparison and pointed out the accepted clock-response interface. These were development contributions, distinct from the [complete nonparticipating actual-file review](cavity-retained-compensation-review.md), which passes (CV1)–(CV27), including the exact envelope, original-law averaging, queried-edge separation, integration and trace factors, critical passage, and staircase scope. No mathematical correction was required. The source development and its review used no numerical experiment, canonical edit, navigation edit, or commit.

The complete proof is now promoted to the [canonical cavity refinement](../work/cavity-retained-compensation.md), retaining (CV1)–(CV27), the full proof, and its original-law and scope qualifications. The promotion changes only destination-relative links and canonical provenance; the earlier [retained-compensation theorem](../work/retained-cost-compensation.md) has one narrow pointer to it. The original independent reviewer's [canonical correspondence addendum](cavity-retained-compensation-review.md#canonical-correspondence-addendum) passes the complete proof transfer, source backlink, and exact single-pointer diff without correction.
