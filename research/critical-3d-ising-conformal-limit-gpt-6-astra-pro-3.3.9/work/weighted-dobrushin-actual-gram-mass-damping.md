# Rate-weighted Dobrushin control of the original actual Gram mass

Ising **3.3.9**. Candidate **WDM-author-v1**, 2026-10-12 UTC. Sole new mathematical author: **/root/source_split_review**. The parent assigned the original positive-time mean problem and its already closed CCS/RSM/GCL/ZMC/JVO boundary, without supplying a formula, proof, parameter or repair for this candidate. This complete candidate requires a newly designated complete nonauthor review after its final author freeze. No such review or author reception is pre-signed here.

## 1. Result and the extra hypothesis

An additional, explicit **rate-weighted Dobrushin condition** pays the original actual component-pair mass on a common positive-time interval. The proof first localizes the full-field deletion covariance by the deleted component's original mass, and then uses the already known Poincare inequality for the exact pair-output density. The resulting pair differential inequality preserves the same output and the full inverse third power. It also pays the original positive-time first mass and the uncontracted score square that appear in RSM.

This is a restricted class of finite pair ferromagnets, not a verification for the original critical three-dimensional model. The class includes growing weak-coupling graphs with arbitrarily many cycles and unbounded total observation rate. Neither the old initial Gram moment bounds nor a uniform independent matrix-variance bound is presented as a substitute for positive-time transport.

Let \(\Lambda\) be a finite loopless graph with finite pair couplings \(J_e\ge0\), free zero-field law \(\mu_\Lambda\), full source \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), and original rates \(q_i\ge0\). Retain
\[
G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad q_iF_i\le w_i,\quad
I=\{i:q_i>0\},\quad s_i=\sqrt{q_i}\sigma_i,\quad
A=(\sqrt{q_i}G_{ij}\sqrt{q_j})_{i,j\in I},\quad
0<\rho=\|A\|_{\rm op}\le1.
\tag{WDM1}
\]
The cap is on the full observation space, including source-free observed components. Adaptation on such a component is vacuous and is not used to infer this full cap. No bound on \(\sum_iq_i\) is assumed.

For conditional spin kernels only, let \(J_{ij}\) denote the total coupling between two distinct physical vertices, and define \(T_{ij}=\tanh J_{ij}\), \(T_{ii}=0\). If the original edge set has parallel edges, their individual current occupations are unchanged; summing their couplings here only writes the same single-site spin conditional. The extra assumption is the componentwise inequality
\[
Tq\le\eta q\quad\hbox{on every vertex of }\Lambda,
\qquad 0\le\eta<1.
\tag{WDM2}
\]
The original \(q\) in WDM1 is used in WDM2. It is not chosen afresh inside an output expectation.

Put
\[
K_{\eta,\rho}=\frac{8\rho}{(1-\eta)^2},\qquad
\omega_{\eta,\rho}(t)=\frac{K_{\eta,\rho}t}{1-4\rho t},\qquad
T_{\eta,\rho}=\frac1{4\rho+6K_{\eta,\rho}}
=\frac1{\rho[\,4+48/(1-\eta)^2\,]}.
\tag{WDM3}
\]
The conclusion below holds on the **inclusive** interval \(0\le t\le T_{\eta,\rho}\). For a family with \(\rho\le1\) and \(\eta\le\eta_0<1\), it therefore holds on the common interval \(0\le t\le[4+48/(1-\eta_0)^2]^{-1}\).

## 2. The exact original component and output laws

Write \(Z_U(h)=2^{-|U|}\sum_{\sigma_U}\exp(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i)\), \(Z_\varnothing=1\). Keep the complete original sourced-plus-vacuum current law, with every positive even occupation and every marked endpoint retained:
\[
Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2,
\qquad f_k=\sqrt{q_k}F_k>0.
\tag{WDM4}
\]
Here \(W_{xk}(C)\) sums the two factorial current weights on the induced component \(C\), with boundaries \((\{x\}\triangle\{k\},\varnothing)\) and connected complete positive-support union. The repeated channel \(x=k\) cancels parity but keeps the physical root, including the singleton weight \(W_{kk}(\{k\})=1\). This is the old RP law, not a newly sampled path, parity-only component, FK cluster or one-current law.

Extend all deleted observables by zero on their deleted set. Set
\[
\begin{gathered}
B_C=A-\widetilde{\operatorname{Cov}}_{0,\Lambda\setminus C}(s),\quad
M_C=\operatorname{tr}B_C=\sum_{i\in C\cap I}q_i,\quad
\tau_C=\|B_C\|_{\rm HS}^2,\\
\mathfrak a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)
                  =2f_kE_{Q_k}(B_C)_{ij},\quad
T_0=\sum_{kij}\mathfrak a_{kij}^2,\\
g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\end{gathered}
\tag{WDM5}
\]
All labels are ordered physical labels; repetitions and positive diagonals remain. Zero-field domain comparison makes each symmetric \(B_C\) entrywise nonnegative, without making it PSD. Since both components contain the active root, \(g_k(C,D)\ge q_k^2>0\) and \(\mathfrak a_{kkk}=2f_kq_k>0\). Expansion of the original mean inside its square gives \(\sum\Pi_0=1\). There is exactly one \(g\) and the full \(T_0\).

If there is no active root, positive-coupling components factor, and every source tensor with an observed label in a source-free component vanishes. The raw one-source tensor is zero; no normalized \(\Pi_0\) or \(T_0^{-1}\) is formed. If \(I=\varnothing\), this convention also covers \(\rho=0\). An active model cannot have \(\rho=0\), because \(A_{ii}=q_i\).

On the full original observation space use \(O_t=ts+B_t^{\rm raw}\), with independent Brownian noise and the same original spin sample. With \(h_i=\sqrt{q_i}z_i\), define
\[
\begin{gathered}
\zeta_U(z)=E_{\mu_U}\exp\!\left(\sum_{i\in I\cap U}z_i\sqrt{q_i}\sigma_i\right),
\quad R_C(z)=\frac{\zeta_{\Lambda\setminus C}(z)}{\zeta_\Lambda(z)},\\
m=E_hs,\quad m_C=\widetilde E_{\Lambda\setminus C,h}s,\quad
d_C=m-m_C,\quad
\Delta_C=\nabla d_C
=\mathsf C_h-\mathsf C_{C,h},\\
\mathsf C_h=\operatorname{Cov}_h(s),\qquad
\mathsf C_{C,h}=\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s).
\end{gathered}
\tag{WDM6}
\]
Thus \(\nabla\log R_C=-d_C\) and \(B_C=\Delta_C(0)\). There is no nonzero-field PSD or entrywise deletion order in this notation.

For \(q_\Sigma=\sum_{i\in I}q_i\) and the centered Gaussian density \(\varphi_t\) of covariance \(t\mathrm{Id}\), the exact densities, pair mass and normalized auxiliary law are
\[
\begin{gathered}
p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z),\qquad
p^0_{C,t}(z)=\varphi_t(z)e^{-t(q_\Sigma-M_C)/2}\zeta_{\Lambda\setminus C}(z),\\
Z_{CD}(t)=E_{P_t}R_C^2R_D^2,\quad
\nu_{CD,t}(dz)=Z_{CD}(t)^{-1}p_t(z)R_C(z)^2R_D(z)^2\,dz,\\
p_tR_C^2R_D^2
=\varphi_te^{-tq_\Sigma/2}
 \zeta_{\Lambda\setminus C}^{\,2}\zeta_{\Lambda\setminus D}^{\,2}\zeta_\Lambda^{-3}
=e^{-t(M_C+M_D)}\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
\end{gathered}
\tag{WDM7}
\]
Deleted coordinates retain their pure Gaussian noise. Overlap is counted twice in \(M_C+M_D\). The full original inverse third power and both exterior factors remain. Each fixed finite-model \(Z_{CD}\) is positive and finite, but is not normalized to one. At \(t=0\), the actual law is \(\delta_0\) and \(Z_{CD}(0)=1\).

## 3. A finite weighted comparison proof at every real field

First handle zero rates. If \(q_i=0\), WDM2 gives \(\sum_jT_{ij}q_j=0\). Every term is nonnegative, so there is no positive coupling between \(I\) and its complement. Thus \(I\) is a union of entire positive-coupling components. Factors on \(\Lambda\setminus I\) in every normalized \(\zeta\) equal one. They remain part of the original spin and source laws, but have no observation signal. Active root currents cannot cross to them. Source-free **observed** components remain in \(I\) and in the full cap; their unchanged ratios cancel only when the original rooted component is elsewhere.

In this section matrices \(T\) are restricted to \(I\). In the weighted maximum norm \(\|v\|_q=\max_i|v_i|/q_i\), WDM2 implies \(\|Tv\|_q\le\eta\|v\|_q\). Consequently
\[
D=(\mathrm{Id}-T)^{-1}=\sum_{n\ge0}T^n,\quad
D\ge0,\quad D=D^{\mathsf T},\quad Dq\le\frac q{1-\eta}.
\tag{WDM8}
\]
For every \(U\subseteq I\), \(D_U=(\mathrm{Id}-T_U)^{-1}\) has the analogous properties, and its zero extension is entrywise bounded by \(D\). These are finite convergent walk sums. A model-dependent minimum positive rate is used only to justify convergence in this finite norm; it does not enter any final constant.

Here is a self-contained version of the classical single-site Dobrushin comparison used below. At a site \(i\), the plus probability with local field \(a\) is \((1+\tanh a)/2\). Flipping neighbor \(j\) changes its total variation by at most \(T_{ij}\). Changing only the field at \(i\) by \(\delta\) changes it by at most \(|\delta|/2\). Turning on one boundary contribution \(0\mapsto\pm J_{ia}\) changes it by at most \(T_{ia}\), since that interval lies inside an interval corresponding to a full neighbor flip.

Take two finite Gibbs measures with the same internal couplings on \(U\), and let \(b_i\) bound the total variation difference of their site-\(i\) kernels at the same surrounding configuration. Run a joint single-site heat-bath chain, choosing sites uniformly and using a maximal Bernoulli coupling at the chosen site. This finite chain has a stationary distribution; each marginal is the unique invariant Gibbs law of its strictly positive finite heat-bath chain. If \(p_i\) is its probability of a spin mismatch, stationarity and the telescoping neighbor comparison give
\[
p_i\le\sum_{j\in U}(T_U)_{ij}p_j+b_i,\qquad
p\le D_Ub.
\tag{WDM9}
\]
For the second statement, iterate the first and let \(T_U^np\to0\), using WDM8. This is a written coupling argument, not a simulation or an assumption about random-current association.

A field increment \(\delta\) only at \(j\) has \(b_i\le\mathbf1_{\{i=j\}}|\delta|/2\). Since a spin expectation differs by at most \(2p_i\), differentiation of the finite spin sums gives
\[
|\operatorname{Cov}_{U,h}(\sigma_i,\sigma_j)|\le(D_U)_{ij}.
\tag{WDM10}
\]
The covariance is also nonnegative at every real field: increasing one field permits a monotone single-site coupling because the couplings are ferromagnetic; an invariant coupling on ordered spin pairs proves monotonicity of every spin mean, and differentiation gives the claimed sign. This is the usual finite spin association fact, not an FKG assertion for current supports.

Fix any deleted set \(C\), put \(C_I=C\cap I\), \(U=I\setminus C_I\), and define
\[
\ell_i(C)=\sum_{a\in C_I}D_{ia},\qquad
(D_UT_{U,C_I}\mathbf1)_i\le\ell_i(C)\quad(i\in U).
\tag{WDM11}
\]
The inequality counts walks staying inside \(U\) until their last step into \(C_I\); they are a subset of the walks in \(D_{ia}\). It remains valid for empty \(U\) or empty \(C_I\), with empty sums.

Condition the full field law on a configuration \(\xi\) in \(C_I\). The outside law is the induced law on \(U\) with extra field \(\sum_{a\in C_I}J_{ia}\xi_a\) at \(i\). Relative to the free induced law at the same original \(h\), its local discrepancy obeys \(b_i\le\sum_{a\in C_I}T_{ia}\). WDM9–11, uniformly in \(\xi\), then a mixture over the actual \(\xi\), give for \(i,j\in U\)
\[
\begin{gathered}
|E_h\sigma_i-E_{U,h}\sigma_i|\le2\ell_i,\\
|E_h(\sigma_i\sigma_j)-E_{U,h}(\sigma_i\sigma_j)|
\le2(\ell_i+\ell_j).
\end{gathered}
\tag{WDM12}
\]
For the product bound, under the same coupling the two products differ by at most twice the indicator that either coordinate differs. This includes \(i=j\); the actual product discrepancy then vanishes, while the upper bound remains valid.

The product of the two means differs by at most \(2(\ell_i+\ell_j)\), because each spin mean has absolute value at most one. If \(\delta^{\rm spin}_{C,ij}\) denotes the full-minus-zero-extended-complement spin covariance, WDM10 and WDM12 therefore imply
\[
|\delta^{\rm spin}_{C,ij}|\le4(\ell_i+\ell_j),
\qquad
|\delta^{\rm spin}_{C,ij}|\le D_{ij},
\qquad i,j\in I.
\tag{WDM13}
\]
When one index is deleted, the first inequality follows from covariance magnitude at most one and \(\ell_i\ge D_{ii}\ge1\) on a deleted index. For the second inequality, the full and complement covariances are both in \([0,D_{ij}]\); their difference has absolute value at most \(D_{ij}\), with no factor two. The same reasoning covers all diagonal and repeated entries.

## 4. The mass-localized full-field deletion estimate

Multiply the two bounds in WDM13 and sum every ordered pair. Since \(\Delta_C(i,j)=\sqrt{q_iq_j}\,\delta^{\rm spin}_{C,ij}\), symmetry of \(D\) gives
\[
\begin{split}
\|\Delta_C(z)\|_{\rm HS}^2
&\le4\sum_{ij}q_iq_jD_{ij}(\ell_i+\ell_j)
=8\sum_iq_i\ell_i(Dq)_i\\
&\le\frac8{1-\eta}\sum_iq_i^2\ell_i
\le\frac{8\rho}{1-\eta}\sum_iq_i\ell_i\\
&=\frac{8\rho}{1-\eta}\sum_{a\in C_I}(Dq)_a
\le K_{\eta,\rho}M_C.
\end{split}
\tag{WDM14}
\]
Here \(q_i=A_{ii}\le\rho\). This proof applies at every real field and every fixed deleted set, not only at zero field or only for components. It makes no positivity claim about \(\Delta_C\). If \(M_C=0\), zero-rate factorization makes the deletion score and covariance on \(I\) identically zero. No estimate on an independent variance of the random mark \(B_C\) has entered WDM14.

## 5. The exact pair law supplies the small-time score factor

The old AC input is used with its actual law and constant. Ding–Song–Sun Corollary 1.3, finite spin association and zero-field induced-domain comparison imply, entrywise and at every real field,
\[
0\le\mathsf C_h,\mathsf C_{C,h},\mathsf C_{D,h}\le A,
\qquad
0\preceq\mathsf C_h,\mathsf C_{C,h},\mathsf C_{D,h}\preceq\rho\mathrm{Id}.
\tag{WDM15}
\]
The second inequality follows by testing the first on absolute vectors and using that each covariance is PSD. It is not a Loewner inequality with \(A\), or between full and deleted covariances.

Differentiating the logarithm of WDM7 gives exactly
\[
\nabla^2[-\log\nu_{CD,t}]
=t^{-1}\mathrm{Id}+3\mathsf C_h-2\mathsf C_{C,h}-2\mathsf C_{D,h}
\succeq(t^{-1}-4\rho)\mathrm{Id}.
\tag{WDM16}
\]
For \(0<t\rho<1/4\), this yields Poincare constant at most \(t/(1-4t\rho)\). Every normalized zero-field induced moment-generating function is even under simultaneous \(z\mapsto-z\). Hence this pair density is even and \(E_{\nu_{CD,t}}d_C=E_{\nu_{CD,t}}d_D=0\).

For completeness, the finite functional step has the following standard proof. For potential \(V=-\log\nu\) of curvature \(a=t^{-1}-4\rho>0\), use the reversible proof diffusion with generator \(\Delta-\nabla V\cdot\nabla\). Its globally Lipschitz drift and derivative flow give \(|\nabla P_uf|^2\le e^{-2au}P_u|\nabla f|^2\). Invariance, convergence under positive curvature, and integration by parts give \(\operatorname{Var}_\nu f=2\int_0^\infty E_\nu|\nabla P_uf|^2du\le a^{-1}E_\nu|\nabla f|^2\). The potential is a quadratic plus a finite-spin log expression with bounded gradient and Hessian; its Gaussian tails justify cutoffs. This proof diffusion is not the observation innovation and does not change the actual output law. The argument is the classical principle already specialized in AC, not a new Poincare theorem.

Apply it to each coordinate of the bounded smooth odd score, then use WDM14. Restoring the original pair normalizer when returning to actual expectations yields
\[
E_{\nu_{CD,t}}\|d_C\|^2
\le\frac{t}{1-4\rho t}E_{\nu_{CD,t}}\|\Delta_C\|_{\rm HS}^2
\le\omega_{\eta,\rho}(t)M_C,
\quad
E_{P_t}[R_C^2R_D^2\|d_C\|^2]
\le Z_{CD}(t)\omega_{\eta,\rho}(t)M_C.
\tag{WDM17}
\]
The analogous formula holds for \(D\), under the **same** normalized pair density. No replacement by a separate output or an unweighted component average has occurred.

## 6. Original pair damping and original marked means

Every spin atom has \(\|s\|^2=q_\Sigma\). Thus its posterior mean given \(O_t=z\) is \(m(z)\), without explicit \(t\) dependence, and a time-independent smooth test satisfies
\[
\frac d{dt}E_{P_t}f(z)
=E_{P_t}\mathscr Lf(z),\qquad
\mathscr L=\tfrac12\Delta+m\cdot\nabla.
\tag{WDM18}
\]
For the present finite-spin ratios, \(f\) and its needed derivatives have exponential-linear growth, and the finite Gaussian mixture justifies differentiation on compact time intervals and the one-sided endpoint at zero. This is the original observation generator, distinct from the proof diffusion used above.

The diagonal spin identities give \(\operatorname{tr}\mathsf C_h=q_\Sigma-\|m\|^2\) and \(\operatorname{tr}\mathsf C_{C,h}=q_\Sigma-M_C-\|m_C\|^2\). Together with \(\nabla\log R_C=-d_C\), they give
\[
\mathscr L(R_C^2)=R_C^2[-M_C+\|d_C\|^2].
\tag{WDM19}
\]
The product rule has cross term \(\nabla R_C^2\cdot\nabla R_D^2=4R_C^2R_D^2d_C\cdot d_D\). With \(W=M_C+M_D\), the exact original pair equation is therefore
\[
\begin{split}
Z_{CD}'(t)
&=Z_{CD}(t)E_{\nu_{CD,t}}
[-W+\|d_C\|^2+\|d_D\|^2+4d_C\cdot d_D]\\
&=Z_{CD}(t)E_{\nu_{CD,t}}
[-W+3(\|d_C\|^2+\|d_D\|^2)-2\|d_C-d_D\|^2]\\
&\le-[1-3\omega_{\eta,\rho}(t)]WZ_{CD}(t).
\end{split}
\tag{WDM20}
\]
The common-output negative difference term is retained in the exact identity before the upper bound. A pointwise sign for \(d_C\cdot d_D\) is not asserted. WDM20 estimates the combined score contribution with its small-time factor and the same deleted masses; it does not separate it into a uniform independent matrix variance times an unrelated bound.

On \(0\le t\le T_{\eta,\rho}\), \(6K_{\eta,\rho}t\le1-4\rho t\), so \(\omega_{\eta,\rho}(t)\le1/6\). The denominator is strictly positive even at the final endpoint. Integrating WDM20 gives
\[
Z_{CD}'(t)\le-\tfrac12WZ_{CD}(t),\qquad
Z_{CD}(t)\le e^{-(t-s)W/2}Z_{CD}(s)\quad
(0\le s\le t\le T_{\eta,\rho}).
\tag{WDM21}
\]
In particular \(Z_{CD}(t)\le e^{-tW/2}\). At zero, direct WDM19 gives the sharper \(Z_{CD}'(0)=-W\). If \(W=0\), the exact ratio is one by the factorization already described; the inequalities include this case.

For any fixed nonnegative finite component/root mark \(\Phi(k,C,D)\), define the original, generally unnormalized functional
\[
\mathcal A_t(\Phi)=E_{\Pi_0}E_{P_t}[R_C^2R_D^2\Phi],\quad
L(t)=\mathcal A_t(1),\quad
\mathcal M_r(t)=\mathcal A_t(W^r).
\]
Finite component-set sums and WDM21 prove, without changing any outer law,
\[
\boxed{\quad
\mathcal A_t(\Phi)\le
\mathcal A_s(e^{-(t-s)W/2}\Phi),\qquad
\frac d{dt}\mathcal A_t(\Phi)\le-\tfrac12\mathcal A_t(W\Phi).
\quad}
\tag{WDM22}
\]
These statements use one \(g\), the full \(T_0\), the original root and endpoint sums, and one shared actual output throughout. In particular \(L\), \(\mathcal M_1\), and every such fixed nonnegative marked mean decrease on this interval.

Set \(c=1+\rho\). The old GM8–9 first moment, with source-active norm at most the full \(\rho\), gives the following new positive-time consequences of WDM22:
\[
L(t)\le1,\qquad
\mathcal M_1(t)\le\mathcal M_1(0)\le2c\le4,\qquad
\int_0^T\mathcal M_1(t)\,dt\le2[1-L(T)],
\qquad 0\le T\le T_{\eta,\rho}.
\tag{WDM23}
\]
The initial bound is credited to GM, not newly proved as an initial theorem here. The integral is a true actual positive-time mass budget.

Similarly, the old DC7/HM14 initial fee transfers in its exact scope:
\[
\mathcal A_t(W^2+\tau_C+\tau_D)
\le6+12\rho+18\rho^2\le36,\qquad
\int_0^T\mathcal M_2(t)\,dt
\le2[\mathcal M_1(0)-\mathcal M_1(T)]\le4c.
\tag{WDM24}
\]
Here \(\tau_C,\tau_D\) are the fixed initial deletion marks, not moving-field covariances. The first inequality inherits precisely DC's old zero-field fourth-deletion premise, CJN at \(k=2\) with repeated pins; it uses no higher-order CJN assertion. The second follows directly from WDM22 with \(\Phi=W\). WDM14–23 and the next exponential fee do not depend on that fourth-deletion premise.

At any time in the interval, a nonnegative exponent \(u\le t/2\) also gives
\[
\boxed{\qquad
\mathcal A_t(e^{uW})
\le E_{\Pi_0}e^{-(t/2-u)W}\le1.
\qquad}
\tag{WDM25}
\]
This is an **unnormalized original actual weighted exponential fee**. No division by \(L(t)\) is made. It is not a bare-\(Q_k\) linear exponential theorem and not a linear exponential estimate for the zero-time law at a fixed positive exponent. At \(t=0\), only \(u=0\) is included. A common positive exponent on \([t_0,T_{\eta,\rho}]\) requires \(t_0>0\) and \(u\le t_0/2\). On such an interval the actual fixed-power marked tails are uniformly integrable, by \(x^r\mathbf1_{\{x>H\}}\le C_{r,u}e^{-uH/2}e^{ux}\) for \(r>0\). There is no zero-time UI conclusion obtained by ignoring that restriction.

## 7. The uncontracted score and the exact RSM mass slot

Use the unchanged root weights \(\beta_k=4f_k^2/T_0\) and \(U_k(z)=E_{Q_k}[R_C^2B_C]\). These \(\beta_k\) need not sum to one. Write
\[
\mathcal E_{\rm sc}(t)=
E_{\Pi_0}E_{P_t}[R_C^2R_D^2(\|d_C\|^2+\|d_D\|^2)],
\quad
\mathcal G(t)=\sum_k\beta_kE_{P_t}\|\nabla U_k\|_{\rm HS}^2.
\]
The original common-output expansion, including every ordered matrix and derivative index, gives
\[
\begin{gathered}
\mathcal G=4E_{\Pi_0}E_{P_t}[R_C^2R_D^2d_C\cdot d_D]\ge0,\\
\mathcal E_{\rm sc}\le\omega_{\eta,\rho}(t)\mathcal M_1(t),\qquad
0\le\mathcal G\le2\mathcal E_{\rm sc}
\le2\omega_{\eta,\rho}(t)\mathcal M_1(t)
\le4c\,\omega_{\eta,\rho}(t).
\end{gathered}
\tag{WDM26}
\]
The nonnegative sign for \(\mathcal G\) arises after the original Gram/component sum as a square. Its upper bound uses \(2d_C\cdot d_D\le\|d_C\|^2+\|d_D\|^2\), without a fixed-pair cross sign or PSD deletion order. This pays the previously trace-costed full score square in AC20 **under WDM2**. It does not assert a new general-graph version without that hypothesis.

RSM14's exact balance is \(L'=-\mathcal M_1+\mathcal E_{\rm sc}+\mathcal G\). Its old lower bound, inherited from GL's Gram-averaged comparison and GM9, remains
\[
L(t)\ge E_{\Pi_0}e^{-tW}\ge e^{-2ct}.
\]
It is not a fixed-pair lower bound or a forest-only assertion. Combining it with WDM23 yields the explicit payment of RSM's positive mass term:
\[
\mathcal M_1(t)\le2c\,e^{2ct}L(t),\qquad
32\mathfrak a_\rho(t)\mathcal M_1(t)
\le64c\,\mathfrak a_\rho(t)e^{2ct}L(t),
\quad
\mathfrak a_\rho(t)=\frac{4\rho t(e^{2\rho t}-1)}{1-\rho t}.
\tag{WDM27}
\]
Thus the mass part of RSM22's retained signed cumulative integral is paid for this class. Its other term \(\widehat{\mathcal R}_{\rm cov}\) is not assigned a sign or estimated by WDM27.

More explicitly, keep \(a_k=E_{Q_k}R_C^2>0\), the exact root conditional weights \(\pi_{k,z}(C)=Q_k(C)R_C(z)^2/a_k(z)\), \(\widehat d_k=E_{\pi_{k,z}}d_C\), and \(\widetilde B_k=E_{\pi_{k,z}}B_C-E_{Q_k}B_C\). RSM12's root-score part is exactly
\[
(\mathcal W_k)_{ij\ell}
=(\widetilde B_k)_{ij}(\widehat d_k)_\ell
 -(\widetilde B_k)_{i\ell}(\widehat d_k)_j,\qquad
\mathcal W_{\rm act}=2\sum_k\beta_kE_{P_t}[a_k^2\|\mathcal W_k\|_{\rm HS}^2].
\]
All original ordered slots are summed. This conditional notation is an exact inner expectation, not a substitute for the outer original law. RSM17 already states
\(\int_0^T\mathcal W_{\rm act}\le8\mathfrak a_\rho(T)L(T)+8\int_0^T\mathfrak a_\rho\mathcal M_1+\int_0^T\mathfrak e_\rho L\), where
\[
\begin{gathered}
\delta_\rho(t)=e^{2\rho t}-1,\quad
\mathfrak b_\rho(t)=\delta_\rho(t)\log2,\\
\mathfrak e_\rho(t)
=4\mathfrak b_\rho(t)(1+e^{2ct})
 +16\mathfrak a_\rho(t)\delta_\rho(t)e^{2ct}.
\end{gathered}
\]
Inserting only the paid mass slot gives
\[
\int_0^T\mathcal W_{\rm act}(t)\,dt
\le8\mathfrak a_\rho(T)L(T)
 +\int_0^T[\mathfrak e_\rho(t)
          +16c\,\mathfrak a_\rho(t)e^{2ct}]L(t)\,dt,
\quad 0\le T\le T_{\eta,\rho}.
\tag{WDM28}
\]
The older complete signed RSM22 reduction is used only on its own additional terminal range, for example \(T\le\min\{T_{\eta,\rho},1/64\}\). This application neither drops its signed covariance remainder nor claims a uniform independent CCS matrix variance. WDM's direct likelihood bound is already proved without using that signed remainder as a premise.

## 8. A finite class with genuinely growing cycle rank

Fix \(0<\eta_0<1\) and a finite positive coupling \(J\) with \(6\tanh J\le\eta_0\). Take the finite three-dimensional nearest-neighbor torus \((\mathbb Z/n\mathbb Z)^3\), \(n\ge5\), with coupling \(J\) on every edge, full source \(w_i=1\), and susceptibility \(\chi_n=\sum_jG_{ij}\), independent of \(i\). Choose this family's original rates \(q_i=1/\chi_n\). Then
\[
F_i=\chi_n,\quad q_iF_i=w_i=1,\quad
A=qG,\quad \rho=1,\quad
Tq=6\tanh J\,q\le\eta_0q.
\tag{WDM29}
\]
Indeed \(G\) is symmetric nonnegative with constant row sum \(\chi_n\), so its operator norm is exactly that row sum; the constant vector attains it. Every root is active. This is a legitimate full-source, full-observation family of the original finite contract, with no later source or rate change.

The graph has \(n^3\) vertices, \(3n^3\) edges and cycle rank \(2n^3+1\). WDM10 at zero and the row sum of \(D\) give \(\chi_n\le(1-6\tanh J)^{-1}\), hence
\[
\sum_iq_i=\frac{n^3}{\chi_n}\ge(1-\eta_0)n^3\longrightarrow\infty.
\tag{WDM30}
\]
Thus the common WDM time interval and actual bounds above are independent of both cycle rank and total observation rate. This is not another bounded-cycle or pendant-piece theorem.

Finite free cubic boxes at the same weak coupling also give examples: with full \(w=1\), take the constant rate \(q=(\max_iF_i)^{-1}\). Then \(qF_i\le1\), \(\rho=q\|G\|_{\rm op}\le q\max_iF_i=1\), and \(Tq\le\eta_0q\). This is a specified adapted family, not a claim that the prescribed original Gaussian profile has been replaced by a constant profile in the target problem.

Neither example uses the original critical coupling together with its full Gaussian rate profile and original infinite \(\lambda_R\). In fact the extra condition fails along the usual full Gaussian finite-box exhaustion at every fixed radius. For any fixed real \(R\ge1\), full rates \(q_x=e^{-|x|_2^2/(2R^2)}/\lambda_R\), and any positive nearest-neighbor coupling \(J_*>0\), a box containing \(x=ne_1\) and \(x-e_1\) has
\[
\frac{(Tq)_x}{q_x}
\ge\tanh J_*\,\frac{q_{x-e_1}}{q_x}
=\tanh J_*\,\exp\!\left(\frac{2n-1}{2R^2}\right)
\longrightarrow\infty\quad(n\to\infty).
\tag{WDM31}
\]
The original \(\lambda_R\) cancels exactly; it is not changed. Thus WDM2 is not an available uniform hypothesis for that prescribed exhaustion, even at a weak positive coupling. This is a limitation of the present sufficient assumption, not a failure of the original actual \(L\), \(\mathcal M_1\), or a critical-model counterexample. Arbitrary sparse observation sets also cannot be silently completed: a zero-rate vertex adjacent to a positive-rate vertex already violates WDM2.

## 9. Source, formation and remaining scope

The following are distinct prior inputs and new deductions. AC v2 already proves the exact pair density, full-field covariance cap and normalized-pair Poincare step. The single-site comparison in §3 is classical Dobrushin theory; a modern primary presentation is Rebeschini–van Handel, *Comparison Theorems for Gibbs Measures*, §2.3, Corollary 2.6. The finite coupling proof needed here is supplied in full. GM pays the initial first moment; DC/HM pay the stated initial second/deletion fee. RSM supplies the exact mass/gradient balance and the specified cumulative root-score interface. Their authors and prior reviewers retain their credit.

The candidate's new restricted-class step is WDM14's full-field rate-mass localization and its combination with that exact even pair law to obtain WDM20–28. WDM29–31 verify the finite examples and the exact boundary of this assumption. This is not a new general functional inequality or a new initial moment theorem. CCS/GCL/ZMC/JVO are read for the current scope and obstruction. JVO's actual variance obstruction rules out a shortcut in the general class; it is not inverted into a lower bound on this score/covariance product.

My new author-phase reading is: complete CCS main167/review205/actual acceptance82; complete RSM main311/review347/actual acceptance101; complete GCL main285/actual acceptance102; complete ZMC main265/actual acceptance82; complete AC v2 main431/review383; complete GM main245 and DC main153; and JVO actual acceptance77. Earlier personal complete JVO main217/freeze251/review265/delivery279, RP main266 and GL main330 reads are reused as prior reading, not counted as new. Other metadata guards are not semantic reads, and unlisted ancestor reviews or actual receptions are not claimed newly read.

For the two primary sources I personally inspected DSS v3's finite model and Corollary 1.3, including its adjacent mixed-field warnings, at the returned theorem/setup ranges; and Rebeschini–van Handel's classical comparison statement, metric convention and adjacent finite-norm discussion. Neither paper's entire proof was newly audited. DSS Corollary 1.3 is the explicit external field-covariance premise; no higher field cumulant or signed-ray monotonicity is extracted from it. The source-scope record gives exact URLs and actual returned ranges.

After the independent checkpoint had been written, the parent supplied a newly published MGT locator at fixed public commit 0264c38e7e5305df813ed61a9260a68ca1680189. I then read its entire 270-LF main, Git blob 0b50d54aad2461efd3b0d8a1419802f449c5f85b. MGT controls the large-microscopic-magnetization part of the original critical Gaussian actual fee, with its common H/SQ-envelope restriction for vanishing; it leaves the complementary part unpaid. It is bounded published-source comparison, not a premise here. I did not read its review or actual acceptance, did not count it as an independently checked closed theorem, and did not backfill that later reading into this checkpoint or any old freeze.

The present author previously authored QTM/QFM/GMR/CGE/DHT/FLE/BCX and reviewed, among others, JVO and PLM. The parent authored JVO and reviewed some of those prior manuscripts. Those historical cross-relations do not make the parent or an old reviewer a contributor to WDM. No forming WDM formula, proof or repair was requested from another agent; only target-level progress and already public source locators were exchanged. No future reviewer was selected during formation.

The positive-time payments here are finite and conditional on WDM1–2; WDM31 identifies a family where that extra assumption fails. The full moving tensor still contains \(\Delta_C(z)-2d_C(z)d_C(z)^{\mathsf T}\), a signed pair contraction and the inverse original \(g\); WDM does not replace it by \(B_C\) or infer its relative bound from \(L\). General MC9, general signed covariance accumulation, the actual critical Gaussian full-observation passage, fixed positive normalized fourth amplitude, and the original pure-power non-Gaussian conformal full scaling limit remain **OPEN**.

Only new scratch text and administrative identities are written. No mathematical program, simulation, enumeration, CAS, received checker, AGENTS2, peer/canonical/shared edit, remote write or forum action was used. The complete final main and author-freeze require actual final full self-reading and an all-input guard before formal handoff; those later acts are recorded only after they occur.

Primary sources: [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3); [Rebeschini–van Handel author PDF](https://web.math.princeton.edu/~rvan/dobrushin130819.pdf), also [arXiv:1308.4117](https://arxiv.org/abs/1308.4117).
