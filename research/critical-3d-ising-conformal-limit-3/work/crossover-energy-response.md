# Native energy control along the actual cooling path

Written 2026-10-12 from the clean batch baseline `63a39a23`. The complete [entry](../ENTRY.md) was reread. This note continues [native-energy-curvature.md](native-energy-curvature.md), retaining the original spin law, source normalizers, bounded local cooling, and every boundary edge. The proof below is a development of the adopted input, not an independent review of it.

On \(A_c>0\), the actual cooled energy has the uniform bound

\[
\boxed{\sup_{0\le\theta\le\theta_0}
\operatorname{Var}_{Q_\theta}(E_B)
\le C_{\theta_0}\left[N^3+N^4(D_N^{\rm env})^{1/8}\right]
=o(N^4),\qquad \theta_0<1.}
\tag{1}
\]

In particular (1) holds throughout the true source-variance crossover. A stronger estimate in a definite preceding window gives

\[
\boxed{\theta_NN^2\left[N^{-1/2}+(D_N^{\rm env})^{1/8}\right]\longrightarrow0
\quad\Longrightarrow\quad
\sup_{0\le\theta\le\theta_N}
\left\{D_{\rm KL}(\mu\Vert Q_\theta)+D_{\rm KL}(Q_\theta\Vert\mu)\right\}
\longrightarrow0.}
\tag{2}
\]

Thus the full-spin cooling window improves from the preceding logarithmic sufficient window to an explicit power of the original fourth deficit. No presumed temperature-dependent normalization or pointwise lower bound on \(G_\theta\) enters the argument.

The zero-amplitude alternative is addressed separately below. Combining it with (1) makes the uniform statement \(\operatorname{Var}_{Q_\theta}(E_B)=o(N^4)\), and fixed \(\theta=t/N^2\) full-spin entropy convergence, unconditional within the adopted native covariance theorem. These conclusions still do not bound the energy at the larger normalization \(\theta_N^*\).

A second deduction pays the quadratic-response budget of the all-boundary local insertion \(T_\theta\) through that true crossover. It upgrades the preceding positive fourth-response ratio to absolute integrated vanishing, and gives a finite absolute fourth-response budget. Its negative response still has neither a vanishing estimate nor a positive absolute lower bound.

## Actual path and unchanged source

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\). As before, \(B_N\) is the fixed buffered cube around the original smooth positive source, and

\[
F_B=\{\{u,v\}:u\sim v,\ \{u,v\}\cap B_N\ne\varnothing\},
\qquad
E_B=\beta_c\sum_{e\in F_B}\sigma_e,
\qquad
\frac{dQ_\theta}{d\mu}
=\frac{e^{-\theta E_B}}{\mu e^{-\theta E_B}}.
\tag{3}
\]

Choose the same kind of fixed nonnegative smooth envelope \(g\) as in the preceding note, strictly positive on a neighborhood of every scaled endpoint of \(F_B\). Keep its original critical normalization:

\[
V_N^{\rm env}=\mu\left(\sum_ug(u/N)\sigma_u\right)^2,
\qquad c_u=\frac{g(u/N)}{\sqrt{V_N^{\rm env}}},
\qquad X^{\rm env}=\sum_uc_u\sigma_u,
\qquad D=D_N^{\rm env}=3-\mu(X^{\rm env})^4.
\]

For the actual cooled law define

\[
b_\theta=E_\theta(X^{\rm env})^2,
\qquad \Delta_\theta=-\kappa_{4,Q_\theta}(X^{\rm env}),
\qquad
\mathcal A_\theta=\operatorname{Cov}_\theta((X^{\rm env})^2,E_B)
=-b_\theta'.
\tag{4}
\]

The adopted fourth-only coupling comparison gives \(0\le\Delta_\theta\le D\). On \(A_c>0\), the inherited classical field theorem gives \(V_N^{\rm env}\asymp N^5\), \(D\to0\), and \(c_u\ge cN^{-5/2}\) at every energy endpoint. The original probe used to define \(\theta_N^*\) is unchanged and need not equal this envelope.

## Thermal response without a potential lower bound

Fix \(\theta_0<1\). First work in a finite outer free box \(H\) containing the energy edges and envelope support, with its native couplings cooled on \(F_B\). All relevant couplings are at least \((1-\theta_0)\beta_c>0\). Retain the coefficients \(c_u\) from (4), and write

\[
b_H=E_{H,\theta}(X^{\rm env})^2,
\qquad \Delta_H=-\kappa_{4,H,\theta}(X^{\rm env}),
\qquad \delta_H=\frac{\Delta_H}{2b_H^2}.
\]

Let \(S\) be the native marked parity component drawn with this source and its actual finite variance normalizer \(b_H\). The adopted arbitrary-observer inequality [NB2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.md), in the explicit finite form recorded in [native-spectral-rate.md, equation (11)](native-spectral-rate.md#genuine-finite-box), gives

\[
\left(E_{\rm native}|S\cap V(F_B)|\right)^2
\le4\delta_H\sum_{x,y\in V(F_B)}G_{H,\theta}(x,y)^2.
\tag{5}
\]

The source potential is positive in the connected finite graph, as required by NB2. The inequality cancels that potential exactly; no lower bound for it is being imported. GKS gives \(G_{H,\theta}(x,y)\le G_c(x-y)\), and the infrared bound gives

\[
\sum_{x,y\in V(F_B)}G_{H,\theta}(x,y)^2\le CN^4.
\tag{6}
\]

The exact bond-deletion response [native-capacity.md, equation (6)](../../critical-3d-ising-conformal-limit-2/msg/native-capacity.md#local-response-lower-bound) gives, for \(e=\{u,v\}\in F_B\) and \(t_e=\tanh((1-\theta)\beta_c)\),

\[
\operatorname{Cov}_{H,\theta}((X^{\rm env})^2,\sigma_e)
\le b_H\frac{1-t_e^2}{t_e}\,
\min\{P_{\rm native}(u\in S),P_{\rm native}(v\in S)\}.
\tag{7}
\]

Summing with bounded degree and using (5)–(6) therefore proves

\[
\mathcal A_{H,\theta}
\le C_{\theta_0}b_HE_{\rm native}|S\cap V(F_B)|
\le C_{\theta_0}N^2b_H\sqrt{\delta_H}
\le C_{\theta_0}N^2\sqrt{\Delta_H}.
\]

Raw fourth-deficit monotonicity gives \(\Delta_H\le D\). Exhausting the outer free boxes at fixed \(N,\theta\) yields precisely the bounded local tilt (3), so

\[
\boxed{0\le\mathcal A_\theta\le C_{\theta_0}N^2\sqrt{\Delta_\theta}
\le C_{\theta_0}N^2\sqrt D,
\qquad 0\le\theta\le\theta_0.}
\tag{8}
\]

For the first inequality one may retain \(\Delta_H\) before passing to the limit. The factor \(b_H\) cancels the standardized-defect denominator exactly. Consequently (8) does not require \(b_\theta\) to be bounded below, nor does it assume a new infinite-volume localization theorem for the inhomogeneous native record.

## Dispersion with an unknown envelope potential

At a fixed \(Q_\theta\), \(0\le\theta\le\theta_0\), apply the already proved marked-edge Gram identity to \(e=\{a,b\}\). Define

\[
H_u=\sqrt{G_\theta(u,a)G_\theta(u,b)},
\qquad r_u=\sqrt{G_\theta(u,a)/G_\theta(u,b)},
\qquad W_e=\sum_uc_uH_u,
\]

\[
A_e=\operatorname{Cov}_\theta((X^{\rm env})^2,\sigma_e).
\tag{9}
\]

The adopted DSS matrix theorem passes to this actual local tilt. The native edge coupling supplies a uniform bound above and below for \(r_u\), depending only on \(\theta_0\). Accordingly the preceding Gram vectors \(z_u\) and their \(c_uH_u\)-weighted barycenter obey

\[
\operatorname{Cov}_\theta(\sigma_e,\sigma_u\sigma_v)
\asymp H_uH_v\|z_u-z_v\|^2,
\qquad
\sum_uc_uH_u\|z_u-\bar z_e\|^2\le C\frac{A_e}{W_e}.
\tag{10}
\]

Only the upper bound \(H_u\le C/(1+|u-a|)\) is available automatically. Repeating the paid near–far calculation with that upper bound, and keeping its formerly bounded denominator, gives

\[
\operatorname{Var}_{Q_\theta}(E_B)
\le C\left[N^3R+\frac{N^{5/2}}R
\sum_{e\in F_B}\frac{A_e}{W_e}\right],
\qquad R\ge1.
\tag{11}
\]

The potentially small \(W_e\) can be eliminated at a cost. Lebowitz gives

\[
A_e\le2\left(\sum_uc_uG_\theta(u,a)\right)
\left(\sum_uc_uG_\theta(u,b)\right)
\le C W_e^2,
\]

where the last step again uses the adjacent-edge ratio. Thus

\[
\sum_e\frac{A_e}{W_e}
\le C\sum_e\sqrt{A_e}
\le CN^{3/2}\sqrt{\mathcal A_\theta}.
\tag{12}
\]

Combining (11)–(12) and choosing \(R=\max\{1,N^{1/2}\mathcal A_\theta^{1/4}\}\) proves

\[
\boxed{\operatorname{Var}_{Q_\theta}(E_B)
\le C\left[N^3+N^{7/2}\mathcal A_\theta^{1/4}\right].}
\tag{13}
\]

Equation (8) now proves (1). This is uniform control of the actual energy along a fixed cooling interval, including the true crossover once \(\theta_N^*\le\theta_0\).

There is also a path budget retaining the actual envelope variance loss. Since \(\int_0^t\mathcal A_\theta\,d\theta=1-b_t\), Hölder's inequality in (13) gives

\[
\int_0^t\operatorname{Var}_{Q_\theta}(E_B)\,d\theta
\le C\left[N^3t+N^{7/2}t^{3/4}(1-b_t)^{1/4}\right],
\qquad 0\le t\le\theta_0.
\tag{14}
\]

This uses the envelope's actual cooled variance, not the original probe's prescribed crossover value.

## Capture of the envelope potential in a definite window

The unknown denominator in (11) has its original lower bound throughout a quantitatively specified interval. Choose \(\rho>0\) so that \(g\) is bounded below on every ball of radius \(2\rho\) around the scaled energy endpoints. Let \(0\le h\in C_c^\infty\) be nonzero and supported in a ball of radius \(\rho/2\). Its relevant lattice translates are coefficientwise bounded by a fixed multiple of \(g(\cdot/N)\).

Critical translation invariance, the entrywise sign \(-U_4\ge0\), and \(V_{h,N},V_N^{\rm env}\asymp N^5\) imply

\[
\delta_{h,N}:=\frac{-\kappa_{4,\mu}(\sum_xh(x/N)\sigma_x)}{2V_{h,N}^2}
\le C D.
\tag{15}
\]

Integer translations suffice here, so no unproved continuous translation of the sampled source is used. The homogeneous theorem [native-spectral-rate.md, equation (3)](native-spectral-rate.md#result), applied to this fixed \(h\), supplies

\[
1-\frac{V_{h,N}(\beta)}{V_{h,N}(\beta_c)}
\le C\left[(\beta_c-\beta)N^2\sqrt{\delta_{h,N}}\right]^{1/3}.
\tag{16}
\]

Take \(\beta=(1-\theta)\beta_c\). There is a fixed sufficiently small \(\kappa>0\) such that

\[
\theta N^2\sqrt D\le\kappa
\quad\Longrightarrow\quad
V_{h,N}(\beta)\ge\tfrac12V_{h,N}(\beta_c)\ge cN^5.
\tag{17}
\]

The original homogeneous comparison retains its finite-box and cooled source normalizers. Here (17) only uses its resulting actual homogeneous variance. Since all source displacements lie in a ball of radius \(\rho N\), Cauchy–Schwarz for the discrete autocorrelation gives

\[
V_{h,N}(\beta)
\le\|h(\cdot/N)\|_{\ell^2}^2
\sum_{|z|\le\rho N}G_\beta(z)
\le CN^3\chi_{\rho N}(\beta).
\]

Therefore \(\chi_{\rho N}(\beta)\ge cN^2\) in (17). Every coupling of the actual locally cooled law is at least \(\beta\). GKS comparison with the actual homogeneous \(\beta\) state and the envelope plateau now imply, at every energy endpoint \(a\),

\[
\sum_uc_uG_\theta(u,a)
\ge cN^{-5/2}\sum_{|z|\le\rho N}G_\beta(z)
\ge cN^{-1/2}.
\tag{18}
\]

The adjacent-edge ratio gives the same lower bound for \(W_e\). This pays the needed potential by a truncated susceptibility; it does not assert \(G_\theta(u,v)\ge c/(1+|u-v|)\).

Insert (18) in (11), then use (8). The sharper conclusion is

\[
\boxed{\theta N^2\sqrt D\le\kappa
\quad\Longrightarrow\quad
\operatorname{Var}_{Q_\theta}(E_B)
\le C\left[N^3+N^4D^{1/4}\right].}
\tag{19}
\]

The constants also cover \(\theta=0\). Equation (19) is asserted on the intersection of the capture window with \([0,\theta_0]\).

## Full-spin entropy in the stronger window

Let \(p_N(\theta)=\log\mu e^{-\theta E_B}\). Its exact second derivative is \(p_N''(\theta)=\operatorname{Var}_{Q_\theta}(E_B)\). The symmetric relative entropy of the full spin laws therefore equals

\[
\begin{aligned}
\mathfrak D_N(\theta)
&:=D_{\rm KL}(\mu\Vert Q_\theta)+D_{\rm KL}(Q_\theta\Vert\mu)\\
&=\theta\,[\mu E_B-E_\theta E_B]
=\theta\int_0^\theta\operatorname{Var}_{Q_u}(E_B)\,du.
\end{aligned}
\tag{20}
\]

All normalizers are those of (3). The entire integration interval satisfies the capture condition when its right endpoint does. Hence (19) gives

\[
\boxed{\mathfrak D_N(\theta)
\le C\theta^2\left[N^3+N^4D^{1/4}\right],
\qquad
\|Q_\theta-\mu\|_{\rm TV}
\le C\theta N^2\left[N^{-1/2}+D^{1/8}\right].}
\tag{21}
\]

Pinsker's inequality supplies the second estimate, and nonnegativity of the two entropy directions bounds each by the first. The proof pays finite exponential tilting through its actual full-path variance; it does not infer entropy convergence from a variance estimate only at zero.

If the hypothesis in (2) holds, then

\[
\theta_NN^2\sqrt D
\le\left[\theta_NN^2(N^{-1/2}+D^{1/8})\right]D^{3/8}
\longrightarrow0.
\]

Also \(\theta_NN^{3/2}\to0\), so \(\theta_N\to0\). Thus its interval is eventually inside (17) and below \(\theta_0\), proving (2). This sufficient window contains every fixed multiple of \(N^{-2}\), and permits a growing multiple without a prescribed defect rate.

For any self-adjoint heat-bath spectral projection and contraction \(P_s^\theta\) at the actual \(Q_\theta\), (19) also gives

\[
\sup_{0\le\theta\le\theta_N}
\left\|\theta_N P_s^\theta\mathbf1_{\{K_\theta<\lambda\}}
(E_B-E_\theta E_B)\right\|_2^2
\le C\theta_N^2[N^3+N^4D^{1/4}]\longrightarrow0
\tag{22}
\]

under (2), for arbitrary choices \(s\ge0,\lambda>0\), including scale-dependent ones. This concerns the sufficient window \(\theta_N\), not the actual crossover normalization.

## Zero classical amplitude and the unconditional consequence

The adopted [native momentum theorem](native-momentum-response.md) gives \(|x|G_c(x)\to A_c\) uniformly in direction. If \(A_c=0\), then

\[
B_N^{(2)}:=\sum_{|z|\le CN}G_c(z)^2=o(N).
\tag{23}
\]

Indeed, outside a fixed radius the summand is bounded by \(\varepsilon^2/(1+|z|)^2\); shell counting gives \(\limsup B_N^{(2)}/N\le C\varepsilon^2\), and then \(\varepsilon\downarrow0\). The finite inner contribution divided by \(N\) vanishes.

For every \(0\le\theta\le1\), GKS and Lebowitz bound each marked-edge covariance row by a constant times this critical bubble sum. The shifts by adjacent endpoints can be handled by Cauchy–Schwarz, or by the critical nearest-neighbor GKS ratio. Thus

\[
\boxed{\sup_{0\le\theta\le1}
\operatorname{Var}_{Q_\theta}(E_B)
\le CN^3B_N^{(2)}=o(N^4),\qquad A_c=0.}
\tag{24}
\]

No Gaussian hypothesis for the anomalously normalized field is used. On the other alternative, (1) supplies the same conclusion on each fixed interval \([0,\theta_0]\), \(\theta_0<1\). The dichotomy therefore proves, without selecting \(A_c\),

\[
\boxed{\sup_{0\le\theta\le\theta_0}
N^{-4}\operatorname{Var}_{Q_\theta}(E_B)\longrightarrow0
\quad\text{for every fixed }\theta_0<1.}
\tag{25}
\]

Combining (25) with (20) proves unconditional full-spin entropy convergence, in both directions and total variation, uniformly for \(0\le\theta\le T/N^2\), at every fixed \(T<\infty\). This is an additional conclusion relative to the preceding note's positive-amplitude statement.

## Quadratic-response budget of the all-boundary insertion

Return to the original probe and its unchanged normalization:

\[
X=\sum_xa_x\sigma_x,
\qquad a_x=f(x/N)/\sqrt{V_N},
\qquad V_N=\mu\left(\sum_xf(x/N)\sigma_x\right)^2.
\]

In this section write \(b=E_\theta X^2\), \(\Delta=-\kappa_{4,Q_\theta}(X)\), \(D_0=\Delta(0)\), and

\[
\mathcal A_N(\theta)=\operatorname{Cov}_\theta(X^2,E_B)=-b'(\theta),
\qquad A_{ij}=\operatorname{Cov}_\theta(X^2,\sigma_i\sigma_j),
\qquad F_i=E_\theta(\sigma_iX).
\tag{T1}
\]

These are distinct from the envelope quantities in (4). Retain the original crossover \(b(\theta_N^*)=b_*\), and the complete insertion \(T_\theta\) of [collective-composite-response.md](collective-composite-response.md#a-sign-controlled-local-even-insertion). Thus \(Y_B=V(F_B)\), \(\alpha=(y,i)\) with \(y\in Y_B\), \(i\sim y\), \(L_\alpha=\mathcal N(y)\setminus\{i\}\), and

\[
T_\theta=-\sum_\alpha\left[c_{\alpha,\varnothing}
+\sum_{\substack{P\subset L_\alpha\\|P|=2}}c_{\alpha,P}\sigma_P
+\sum_{\substack{C\subset L_\alpha\\|C|=4}}c_{\alpha,C}\sigma_C\right].
\tag{T2}
\]

Fix the inherited small \(\theta_0\) so that all boundary coefficient signs hold: \(|c_{\alpha,P}|\le1\), \(0<c_{\alpha,C}\le1\), and the regrouped pair coefficient satisfies \(r_{\alpha,P}\ge d_*/2>0\). The actual \(\theta_N^*\to0\) is eventually below this \(\theta_0\). The inherited quadratic bounds are

\[
2d_*\mathcal S_\theta\le C_T:=\operatorname{Cov}_\theta(T_\theta,X^2)
\le4\mathcal S_\theta,
\qquad
\mathcal S_\theta=\sum_{y\in Y_B}
\sum_{\substack{\{i,j\}\subset\mathcal N(y)}}A_{ij}.
\tag{T3}
\]

The new upper comparison is

\[
\boxed{C_T\le C\mathcal A_N(\theta),
\qquad 0\le\theta\le\theta_0.}
\tag{T4}
\]

To prove it, contract the adopted marked-pair DSS matrix with the nonnegative original source coefficients. The matrix

\[
Q^X_{ij}=-\kappa_4(\sigma_i,\sigma_j,X,X)
\]

is positive semidefinite, with diagonal \(2F_i^2\). Its unit Gram vectors \(v_i\) therefore give the exact identity

\[
A_{ij}=F_iF_j\|v_i-v_j\|^2.
\tag{T5}
\]

GKS across a native edge gives \(\tau F_y\le F_i\le\tau^{-1}F_y\) for \(i\sim y\), with \(\tau=\tanh((1-\theta_0)\beta_c)>0\). The squared triangle inequality in (T5) yields

\[
A_{ij}\le\frac2\tau(A_{iy}+A_{yj}),
\qquad i,j\in\mathcal N(y).
\tag{T6}
\]

Summing bounded multiplicities gives \(\mathcal S_\theta\le C\sum_{e\in F_B^+}A_e\), where \(F_B^+=\{e:e\cap V(F_B)\ne\varnothing\}\). This edge set includes an additional exterior shell. It cannot simply be identified with \(F_B\).

The new [boundary-local-response.md](boundary-local-response.md) pays precisely this shell. Its proof retains the exact normalized two-replica Ising law, introduces overlap colours \(\eta=\sigma\tau\), and represents a remote pair/edge covariance as twice the probability that two differently coloured Edwards–Sokal clusters connect the source pair to the edge endpoints. In a fixed \(5^3\) box around an exterior endpoint, the two first-entry paths can be rerouted disjointly to the inward cooled edge. A uniform lower probability for every admissible local completion includes the cluster-count factor and the actual exterior connectivity. The source's macroscopic buffer puts every source site outside each such box; repeated source labels contribute zero covariance. The full construction and the finite free-volume passage are supplied in that note, equations (3)–(12).

Its resulting actual-law inequality is

\[
\sum_{e\in F_B^+}A_e\le C\sum_{e\in F_B}A_e
=\frac C{\beta_c}\mathcal A_N(\theta).
\tag{T7}
\]

Equations (T3), (T6), and (T7) prove (T4), including every boundary star. The inherited lower comparison and the exact variance derivative now give

\[
\boxed{
c(1-b_*)-C\theta_N^*
\le\int_0^{\theta_N^*}C_T\,d\theta
\le C(1-b_*).}
\tag{T8}
\]

This is both a lower and an upper budget at the actual crossover. Its proof uses no classical-amplitude hypothesis beyond any later application requiring \(D_0\to0\).

## Absolute fourth-response budget

Use the exact regression quantities of [native-energy-curvature.md](native-energy-curvature.md#exact-regression-numerator-and-its-one-sided-estimate):

\[
v=b+\varepsilon^2,\qquad L=2v^2-\Delta,
\qquad \rho=\frac{\kappa_6(X)-8v\Delta}{L},
\qquad
R_T=4\mathcal K_T-\mathcal B_T-\rho C_T.
\tag{T9}
\]

Every expectation is under the actual \(Q_\theta\), with independent Gaussian observation noise of variance \(\varepsilon^2\). The preceding pointwise one-sided theorem and (T8) prove, on \(A_c>0\),

\[
\boxed{\int_0^{\theta_N^*}(R_T)_+\,d\theta
\le C_\varepsilon(1-b_*)\left(N^{-1}+D_0\right)
\longrightarrow0.}
\tag{T10}
\]

The formerly unpaid denominator in the relative statement is now controlled. A separate bound pays a finite budget for the absolute response, including its negative part:

\[
\boxed{|R_T|\le C_\varepsilon C_T,
\qquad
\int_0^{\theta_N^*}|R_T|\,d\theta\le C_\varepsilon(1-b_*).}
\tag{T11}
\]

Here \(\varepsilon>0\) is arbitrary and fixed. The proof of (T11) uses the inherited ordered raw Wick increment theorem, with its finite normalized coupling scope, rather than a sign for an eighth cumulant.

### Finite normalized quadratic increment

Hold the coefficients of (T2) fixed at the current \(\theta\), and put

\[
dQ_t=\frac{e^{tX^2/2}}{Z(t)}dQ_\theta,
\qquad Z(t)=E_\theta e^{tX^2/2}.
\]

For a local pair \(P\), the raw Wick increment theorem, differentiated in its positive pair-heating direction, gives

\[
0\le\operatorname{Cov}_\theta(\sigma_P,X^{2m})
\le m\gamma_m b^{m-1}A_P,
\qquad \gamma_m=(2m-1)!!.
\tag{T12}
\]

Repeated source labels are included. For \(0\le t<1/b\), summing the nonnegative series gives

\[
0\le\operatorname{Cov}_\theta(\sigma_P,e^{tX^2/2})
\le\frac t2(1-bt)^{-3/2}A_P.
\tag{T13}
\]

For a local quartet \(C\), let \(g_P(t)=E_t\sigma_P\), \(g_C(t)=E_t\sigma_C\). The increasing raw fourth Wick remainder implies

\[
\begin{aligned}
0\le g_C(t)-g_C(0)
&\le\sum_{\{P,Q\}\in\mathcal P_2(C)}
\left[g_P(t)g_Q(t)-g_P(0)g_Q(0)\right]\\
&\le\sum_{\substack{P\subset C\\|P|=2}}[g_P(t)-g_P(0)].
\end{aligned}
\tag{T14}
\]

The last step uses \(0\le g_P(0)\le g_P(t)\le1\). Multiplying by the same actual normalizer \(Z(t)\) on every term proves

\[
0\le\operatorname{Cov}_\theta(\sigma_C,e^{tX^2/2})
\le\frac t2(1-bt)^{-3/2}
\sum_{\substack{P\subset C\\|P|=2}}A_P.
\tag{T15}
\]

GKS makes every Taylor coefficient on the left nonnegative. At \(t=1/2\), using \(b\le1\), its fourth-degree coefficient therefore gives

\[
0\le\operatorname{Cov}_\theta(\sigma_C,X^4)
\le32\sum_{\substack{P\subset C\\|P|=2}}A_P.
\tag{T16}
\]

The derivative of (T14) at zero likewise bounds \(\operatorname{Cov}_\theta(\sigma_C,X^2)\) by that pair sum. Consequently

\[
\left|\operatorname{Cov}_\theta(\sigma_C,X^4-6bX^2)\right|
\le32\sum_{\substack{P\subset C\\|P|=2}}A_P.
\tag{T17}
\]

For a pair, \(\operatorname{Cov}_\theta(\sigma_P,X^4-6bX^2)=-C_P\), where \(C_P\ge0\) is its fourth-deficit derivative. GKS also gives \(C_P\le6bA_P\le6A_P\). In (T2), a pair belongs to three quartets within each five-neighbor set. Thus

\[
\left|\operatorname{Cov}_\theta(T_\theta,X^4-6bX^2)\right|
\le(6+3\cdot32)\sum_{\alpha,P}A_P
\le\frac{204}{d_*}C_T.
\tag{T18}
\]

Finally, the scalar Lee–Yang bound \(0\le\kappa_6(X)\le10b\Delta\), together with \(\Delta\le2b^2\), \(b\le1\), and \(\Delta\le D_0\), gives \(|\rho|\le C_\varepsilon D_0\). This proves (T11) by (T8). Neither (T14) nor (T15) is a coefficientwise inequality for the difference of their two sides; the coefficient extraction in (T16) uses only positivity of the left-hand series and its value at a fixed positive argument.

### The remaining negative clock covariance

There is an exact positive representation of the negative term. For two independent spin replicas, define

\[
f_C=-\tfrac12\operatorname{Re}\prod_{i\in C}(\sigma_i+i\tau_i),
\qquad
F_X=-\tfrac12\operatorname{Re}(X_\sigma+iX_\tau)^4,
\qquad
\Lambda_C=\operatorname{Cov}^{\rm clk}(f_C,F_X)\ge0.
\]

The last sign is the inherited real-clock-character covariance positivity. The centered replica decomposition used in the preceding note gives exactly

\[
\boxed{R_T
=-\sum_{\alpha,P}r_{\alpha,P}C_P
-2\sum_{\alpha,C}c_{\alpha,C}\Lambda_C
+6\sum_{\alpha,C}c_{\alpha,C}
\sum_{\{P,Q\}\in\mathcal P_2(C)}A_PA_Q
-\rho C_T.}
\tag{T19}
\]

The last two terms have integrated absolute value \(O_\varepsilon(N^{-1}+D_0)\) on \(A_c>0\), by the original bound \(\max_PA_P\le C/N\) and (T8). The first two terms are nonpositive. Equation (T11) therefore gives a finite budget for their combined magnitude. It does not make that magnitude vanish or keep it away from zero. In particular the boundary transfer theorem for quadratic spin sums cannot be applied to \(\Lambda_C\) without a separate positive representation and comparison.

## A finite posterior length for the local insertion

The same increment argument controls the full noisy posterior for every fixed \(\varepsilon>1\). For \(m\ge2\), choose \(t=(1-1/m)/b\) in (T15), and retain its nonnegative \(X^{2m}\) coefficient. Since \((1-1/m)^{-(m-1)}\le e\) and \(2^{m-1}m!\le C\sqrt m\,\gamma_m\),

\[
\operatorname{Cov}_\theta(\sigma_C,X^{2m})
\le C m^2\gamma_m b^{m-1}
\sum_{\substack{P\subset C\\|P|=2}}A_P.
\tag{T20}
\]

The \(m=1\) case follows from (T14). Combining (T20), (T12), and the fixed coefficients of (T2) yields

\[
\left|E_\theta[(T_\theta-E_\theta T_\theta)X^{2m}]\right|
\le C m^2\gamma_m b^{m-1}C_T.
\tag{T21}
\]

The zeroth moment vanishes and odd moments vanish by spin-flip symmetry. For \(Z=X+\varepsilon G\), Jensen's inequality gives its actual density lower bound
\(p_Z(z)\ge e^{-b/(2\varepsilon^2)}\varphi_{\varepsilon^2}(z)\). Hermite orthogonality with this paid denominator, exactly as in the inherited heat-bath projection argument, proves

\[
\begin{aligned}
\|E_\theta[T_\theta-E_\theta T_\theta\mid Z]\|_2^2
&\le e^{b/(2\varepsilon^2)}
\sum_{m\ge1}
\frac{|E_\theta[(T_\theta-E_\theta T_\theta)X^{2m}]|^2}
{(2m)!\varepsilon^{4m}}\\
&\le C C_T^2\sum_{m\ge1}m^4\varepsilon^{-4m}.
\end{aligned}
\tag{T22}
\]

The series converges for \(\varepsilon>1\). All observables are bounded at fixed \(N\), so the exact Gaussian expansion is legitimate before its uniform estimate. Therefore

\[
\boxed{\int_0^{\theta_N^*}
\|E_\theta[T_\theta-E_\theta T_\theta\mid X+\varepsilon G]\|_2\,d\theta
\le C_\varepsilon(1-b_*),\qquad \varepsilon>1.}
\tag{T23}
\]

Orthogonal projection away from the constants and \(Z^2\) can only decrease this norm. Thus (T23) also supplies a finite length for the full regression residual. After \(s=\theta/\theta_N^*\), it is the same bound for the actual insertion \(\theta_N^*T_{s\theta_N^*}\). This is an \(L^1\) time budget of actual posterior \(L^2\) norms; it does not prove an \(L^2\) time bound, full-spin tightness of that insertion, or vanishing posterior residual.

## Remaining crossover factor

Let \(\theta_N^*\) still denote the actual crossover of the original fixed probe, with \(E_{Q_{\theta_N^*}}X_N^2=b_*\). It tends to zero, so (1) applies uniformly through it. For the actual slow energy from [collective-composite-response.md](collective-composite-response.md#an-explicit-shrinking-spectral-sector), the resulting estimate is only

\[
\sup_{0\le\theta\le\theta_N^*}
\left\|\theta_N^*P_{s_N}^\theta
\mathbf1_{\{K_\theta<\lambda_N\}}
(E_B-E_\theta E_B)\right\|_2^2
\le C(\theta_N^*N^2)^2\left[N^{-1}+D^{1/8}\right].
\tag{26}
\]

No established estimate bounds the right side. The source crossover may lie beyond the capture window, and (2) has not been shown for \(\theta_N^*\). Consequently the present uniform bare-energy control does not establish tightness, uniform integrability, or bounded low-frequency energy mass at the true crossover. The separate insertion budget (T8) pays absolute positive fourth-response vanishing and finite negative response, but still has no negative response floor. The original non-Gaussian conformal-limit problem remains unresolved.
