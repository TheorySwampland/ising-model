# Small component mass does not bound an individual original posterior kernel

2026-10-09 UTC. Ising 3.3.5, development 42. **Author checkpoint, not frozen and not independently reviewed.** Authors: complex_strip_author and root. Complex_strip_author constructed the weakly connected star-block example and derived its actual-output kernel estimate. Root supplied the direction from initial Gram moments to the shared positive-time likelihood, and required the original source/rates, positive-current support, finite limiting order and small-Gram-weight boundary. Same_component_moment_check41 supplied author-side local handchecks of the main calculation and the additional small-weight boundary; it did not read this final checkpoint/source pair and supplies no complete independent review vote.

For every fixed \(t>0\), there are finite, connected, zero-field ferromagnets, strictly positive full sources, original rates \(q=w/\lambda\) with \(qF\le w\), and components \(C=D\) of positive probability under the original source-plus-vacuum root law, such that
\[
 q(C)+q(D)\longrightarrow0,\qquad
 \Psi_{k,C,C}(t)\longrightarrow+\infty .
\]
Here \(\Psi\) is exactly the original RP5 kernel, with the whole shared Gaussian output, original deletion ratio and initial Gram denominator.

Consequently a mass cutoff \(q(C)+q(D)\le L\), for any \(L>0\), does not give a dimension-independent componentwise upper bound on that kernel. This statement does **not** contradict an upper bound after averaging against \(\Pi_0\). The example can be chosen so that this particular component pair's weighted contribution tends to zero. The original positive-time relative budget and three-dimensional non-Gaussian conformal full scaling-limit problem remain OPEN.

## 1. The finite connected family and its original full source

Fix \(0<\theta<1\). For every integer \(N\ge2\), use \(N\) three-spin star blocks
\(\{v_r,a_r,b_r\}\), \(1\le r\le N\). The hub \(v_r\) joins each of \(a_r,b_r\) by an edge with coupling \(J_\star=\operatorname{arctanh}\theta\). Join consecutive hubs \(v_r,v_{r+1}\) by an edge of coupling \(\varepsilon>0\). All couplings are finite, positive and ferromagnetic.

For \(\delta>0\), retain the full source and its variance
\[
 X_{N,\delta}=\sum_{r=1}^N
       (\sigma_{a_r}+\sigma_{b_r}+\delta\sigma_{v_r}),\qquad
 V_{N,\delta,\varepsilon}=E_0X_{N,\delta}^2 .
\]
Define \(F_x=E_0X_{N,\delta}\sigma_x\) in this same finite graph and set
\[
 \lambda_{N,\delta,\varepsilon}=\max_xF_x,\qquad
 q_{a_r}=q_{b_r}=\frac1{\lambda_{N,\delta,\varepsilon}},\qquad
 q_{v_r}=\frac{\delta}{\lambda_{N,\delta,\varepsilon}} .
 \tag{KH1}
\]
Thus \(q=w/\lambda\) exactly and \(q_xF_x\le w_x\). Every rate and source coefficient is positive in every final graph. Also \(\lambda\ge1\), since a leaf's own source contribution to \(F_x\) is one and every zero-field pair correlation is nonnegative. There is no projection of \(X\), no replacement of \(V\), and no retuning of rates after drawing an output.

All \(3N\) spin coordinates are observed in the original experiment
\[
 Y_x(t)=\sqrt{tq_x}\sigma_x+Z_x,\qquad
 h_x(t,y)=\sqrt{tq_x}y_x,
\]
with independent standard Gaussian noises independent of the same original spin sample.

Let \(C_N=\{v_1,\ldots,v_N\}\) and take \(D_N=C_N\). Its mass is
\[
 M_N=q(C_N)=\frac{N\delta}{\lambda_{N,\delta,\varepsilon}}\le N\delta .
\]
Eventually \(\delta=\delta_N>0\) will be at most \(N^{-2}\). Hence \(M_N+M_N\le2/N\), independently of the choice of positive hub-path coupling.

## 2. A finite disconnected comparison, with the same output coordinates

Set \(\varepsilon=0\) temporarily. This is a comparison of finite partition functions, not a claim that \(C_N\) is then a possible connected root component. The blocks become independent.

For one block, the tree variables \(\sigma_{v_r}\), \(\sigma_{v_r}\sigma_{a_r}\), and \(\sigma_{v_r}\sigma_{b_r}\) are independent; the first is uniform and the other two have mean \(\theta\). Thus
\[
 G_{va}=G_{vb}=\theta,\qquad G_{ab}=\theta^2,\qquad
 F_v=2\theta+\delta,\quad
 F_a=F_b=1+\theta^2+\theta\delta.
\]
For \(0\le\delta\le1-\theta\), the last value is maximal, since their difference is
\((1-\theta)(1-\theta-\delta)\). Therefore
\[
 \lambda_\delta=1+\theta^2+\theta\delta,\qquad
 q_a=q_b=\lambda_\delta^{-1},\quad q_v=\delta/\lambda_\delta,
\]
\[
 V_{N,\delta,0}
 =N(2+2\theta^2+4\theta\delta+\delta^2)>0.
 \tag{KH2}
\]
These are the exact finite full-source quantities in the comparison graph.

The comparison \(\delta\downarrow0\) below is also finite. Its hub signal tends to zero, but its output remains present as an independent Gaussian coordinate. Each single-block density is on the same \(\mathbb R^3\), and each \(N\)-block density is on the same \(\mathbb R^{3N}\), throughout. The final construction returns to strictly positive \(\delta_N,\varepsilon_N\).

## 3. Original kernel and single-block quantities

For any finite deletion set \(C\), use the normalized original partitions
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
       \exp\{\sum_{e\subset U}J_e\sigma_e+\sum_{x\in U}h_x\sigma_x\},
 \qquad Z_\varnothing=1,
\]
and the original ratio
\[
 \alpha_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\qquad
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}{\alpha_C}.
\]
Put \(D_q=\operatorname{diag}(q)\). Extend complement means and covariances by zero on \(C\), and let
\[
 d_C=\sqrt{D_q}(m-\widetilde m^{\,C}),\quad
 \mathsf B_{C,h}=\sqrt{D_q}
       (\operatorname{Cov}_h\sigma-\operatorname{Cov}_{\Lambda\setminus C,h}
                                       \widetilde\sigma)\sqrt{D_q},
\]
\[
 \mathsf H_C=\mathsf B_{C,h}-2d_Cd_C^{\mathsf T},\qquad
 g(C,C)=\|\mathsf B_{C,0}\|_{\rm HS}^2.
\]
At any active component pair \(C=D\), RP5 is exactly
\[
 \Psi_{k,C,C}(t)
 =\frac{E_{P_t}[R_C(h(t,Y))^4
                       \|\mathsf H_C(h(t,Y))\|_{\rm HS}^2]}
        {g(C,C)} .
 \tag{KH3}
\]
The expectation uses one actual output \(P_t\), and the initial denominator is unchanged. The expression has no root dependence beyond the support requirement on \(C\).

For clarity the original root and Gram probabilities in the final positive-parameter graph are
\[
 Q_k(C)=\frac{M_{X,k}(C)\alpha_C^2}{F_k},\qquad
 M_{X,k}(C)=\sum_xw_xW_{xk}(C),
\]
\[
 T_0=\sum_{i,j,k}q_iq_jq_k
         \kappa_{4,0}(X,\sigma_i,\sigma_j,\sigma_k)^2,\qquad
 \Pi_0(k,C,C)=\frac{4q_kF_k^2}{T_0}Q_k(C)^2g(C,C).
\]
Here \(W_{xk}\) is the original complete union two-current weight, with the marked endpoint rule verified explicitly in Section 6. The sums in \(T_0\) are ordered and include all coincidences. In particular
\(\kappa_{4,0}(X,\sigma_k,\sigma_k,\sigma_k)=-2F_k\), so
\(T_0\ge4q_k^3F_k^2>0\) for every final root. The full normalization remains \(J=T_0/(6V)\); \(V\ge F_k^2>0\).

To recall its density normalization explicitly, on the common full output space,
\[
 R_C(h(t,y))=e^{-tq(C)/2}\frac{p_{C,t}^0(y)}{p_t(y)}.
\]
Thus the numerator of KH3 is
\[
 e^{-2tq(C)}
 \int\frac{[p_{C,t}^0(y)]^4}{p_t(y)^3}
             \|\mathsf H_C(h(t,y))\|_{\rm HS}^2\,dy .
\]
Here \(p_{C,t}^0\) is precisely the induced-complement signal with zero signal on \(C\). The fourth power of \(R_C\) already includes the factor \(e^{-2tq(C)}\); it must not be inserted again.

In a single disconnected block, delete only its hub and use a subscript \(\delta\) for these same quantities and its actual three-coordinate output law. For fixed \(t>0\), put
\[
 u_\delta(t)=E_{P_{\delta,t}}R_\delta^4,\qquad
 v_\delta(t)=E_{P_{\delta,t}}[R_\delta^4\|d_\delta\|^2],\qquad
 g_\delta=\|\mathsf B_{\delta,0}\|_{\rm HS}^2 .
 \tag{KH4}
\]
The zero-field weighted deletion matrix has hub diagonal \(\delta/\lambda_\delta\), two hub--leaf entries \(\theta\sqrt{\delta}/\lambda_\delta\), leaf--leaf off-diagonal entry \(\theta^2/\lambda_\delta\), and zero leaf diagonals. Consequently
\[
 g_\delta
 =\frac{\delta^2+4\delta\theta^2+2\theta^4}{\lambda_\delta^2},
 \qquad
 g_0=\frac{2\theta^4}{(1+\theta^2)^2}>0 .
\]
The factor four counts both orders of each of the two hub--leaf pairs. No positive-semidefinite deletion order is used.

## 4. A strictly positive one-block likelihood growth factor

Set \(\beta=\theta^2\), \(r=(1+\beta)^{-1}\), and at \(\delta=0\) write
\[
 x=\sqrt{tr}\,y_a,\quad y=\sqrt{tr}\,y_b,\quad
 U=\tanh x,\quad W=\tanh y,\quad a=\beta UW .
\]
The prior leaf pair has probabilities
\(\mathbb P(\sigma_a=e,\sigma_b=f)=(1+\beta ef)/4\).
Deleting the hub leaves independent uniform leaf spins. Including the hub's unchanged pure Gaussian output coordinate, their densities are
\[
 p_{0,t}^0(y_v,y_a,y_b)
 =\varphi_3(y_v,y_a,y_b)e^{-tr}\cosh x\cosh y,
\]
\[
 p_{0,t}(y_v,y_a,y_b)=p_{0,t}^0(y_v,y_a,y_b)(1+a),
 \qquad R_0=(1+a)^{-1}.
 \tag{KH5}
\]
Here \(\varphi_3\) is the standard Gaussian density on all three output coordinates. The factor \(e^{-tr}\) is \(e^{-t(q_a+q_b)/2}\); the hub rate is zero only in this finite comparison. In particular no ambient Gaussian coordinate or normalizing factor is lost.

Under \(p_{0,t}^0\), the two leaf outputs are independent and individually symmetric. Thus \(a\) has a symmetric distribution and \(|a|\le\beta<1\). The exact density change and elementary rational identity give
\[
 \begin{aligned}
 u_0(t)
 &=E_{p_{0,t}^0}(1+a)^{-3}\\
 &=E_{p_{0,t}^0}
       \frac{(1+a)^{-3}+(1-a)^{-3}}2\\
 &=E_{p_{0,t}^0}\frac{1+3a^2}{(1-a^2)^3}>1 .
 \end{aligned}
 \tag{KH6}
\]
For \(t>0\), \(a\ne0\) almost everywhere, and the last integrand is then strictly greater than one. This is an exact density calculation. It does not replace any component mean square by a second moment or use a time Taylor expansion.

The full and deleted leaf means give the explicit differences
\[
 \delta_a^C=\frac{\beta W(1-U^2)}{1+\beta UW},\qquad
 \delta_b^C=\frac{\beta U(1-W^2)}{1+\beta UW}.
\]
At zero hub rate its weighted mean-difference coordinate is zero. Therefore
\[
 \|d_0\|^2
 =\frac{r\beta^2
       \{W^2(1-U^2)^2+U^2(1-W^2)^2\}}{(1+\beta UW)^2}>0
 \quad\hbox{almost everywhere},
 \qquad v_0(t)>0 .
 \tag{KH7}
\]
All these integrals are finite: \(1+a\ge1-\beta>0\) and the weighted mean differences are bounded.

For the positive-rate approximation, \(u_\delta(t)\to u_0(t)\),
\(v_\delta(t)\to v_0(t)\) and \(g_\delta\to g_0\) as \(\delta\downarrow0\). These are single-block finite-dimensional continuity statements. One explicit domination is as follows. Here
\(\alpha_{\{v\}}=1-\theta^2\), and for every real field,
\[
 Z_{\{v,a,b\}}(h)\ge Z_{\{a,b\}}(h),
\]
because averaging the hub factor gives
\(\cosh(h_v+J_\star(\sigma_a+\sigma_b))\ge1\).
Thus \(0<R_\delta\le(1-\theta^2)^{-1}\), uniformly for \(\delta\) in a compact interval. Also \(\|d_\delta\|^2\le4\sum q_x\) in the three-coordinate block, and its actual output density is bounded by a fixed integrable Gaussian times \(e^{c(|y_v|+|y_a|+|y_b|)}\). Pointwise continuity and this domination prove the stated limits.

Only sufficiently small positive \(\delta\) are asserted to satisfy \(u_\delta(t)>1\); no such assertion is made for all \(\delta\).

## 5. The full shared-record Hessian retains the mixed block directions

For \(\varepsilon=0\), all \(N\) blocks use the same \(\lambda_\delta\). Their actual outputs are independent, and for \(C_N\) equal to all hubs,
\[
 R_{C_N}=\prod_{r=1}^NR_{\delta,r},\qquad
 d_{C_N}=(d_{\delta,1},\ldots,d_{\delta,N}),\qquad
 g(C_N,C_N)=Ng_\delta .
\]
Both the full and complement covariance matrices are block diagonal. Accordingly the off-diagonal block of the **original** posterior Hessian is
\[
 (\mathsf H_{C_N})_{rs}
 =-2d_{\delta,r}d_{\delta,s}^{\mathsf T}
 \qquad(r\ne s).
\]
The sum over ordered pairs of distinct blocks is part of its actual Hilbert--Schmidt square. Retaining those nonnegative squared entries in KH3 yields
\[
 \begin{aligned}
 E_{P_{\delta,t}^{\otimes N}}
       R_{C_N}^4\|\mathsf H_{C_N}\|_{\rm HS}^2
 &\ge4N(N-1)v_\delta(t)^2u_\delta(t)^{N-2},\\
 \Psi_{N,\delta,0}(t)
 &\ge
 \frac{4(N-1)v_\delta(t)^2u_\delta(t)^{N-2}}{g_\delta}.
 \end{aligned}
 \tag{KH8}
\]
The factor \(N(N-1)\) counts ordered matrix blocks; no factor is removed by treating \(C,D\) as unordered. The product expectation is justified by independence of the actual outputs of distinct disconnected blocks, not by replacing the two components' shared output with independent output records.

Let \(u_0=u_0(t)>1\), \(v_0=v_0(t)>0\), and
\(\eta=(u_0-1)/2>0\). For every sufficiently small positive \(\delta\),
\[
 u_\delta\ge1+\eta,\qquad v_\delta\ge v_0/2,\qquad
 0<g_\delta\le2g_0.
\]
For each fixed \(N\), choose \(0<\delta_N\le N^{-2}\) in this range and also \(\delta_N\le1-\theta\). This can be done from the single-block limits; there is no assertion of continuity uniform over a growing output space. Then
\[
 \Psi_{N,\delta_N,0}(t)
 \ge\frac{(N-1)v_0^2}{2g_0}(1+\eta)^{N-2}
 \longrightarrow+\infty .
 \tag{KH9}
\]
The comparison still keeps the whole \(3N\)-coordinate record. The next step restores the positive hub path for each fixed \(N,\delta_N\).

## 6. Restore a genuine positive-probability complete union component

Fix \(N\) and the chosen \(\delta_N>0\). The finite correlations \(F_x\) are continuous in \(\varepsilon\), so their maximum \(\lambda_{N,\delta_N,\varepsilon}\), all original rates, and \(V\) are continuous. The initial Gram denominator remains positive near zero because its limiting value is \(Ng_{\delta_N}>0\).

The expectation in KH3 is continuous as well. For fixed \(N\), there are finitely many bounded spin atoms; on a compact interval of \(\varepsilon\), the zero-field ratio \(\alpha_{C_N}\) has a positive minimum. Averaging the hub spins in the conditional finite partition gives
\(Z_\Lambda(h)\ge Z_{\Lambda\setminus C_N}(h)\): the average of the exponent's hub-dependent terms under independent uniform hub spins is zero, and the elementary inequality \(e^x\ge1+x\) gives an average at least one. Hence \(R_{C_N}\le1/\alpha_{C_N}\). The weighted covariance and mean-difference entries are bounded, and finite Gaussian shifts with rates in a compact set have a common integrable envelope. This proves continuity of KH3 by dominated convergence, only for this fixed finite \(N\).

Choose \(\varepsilon_N>0\) sufficiently small that the connected graph retains at least half the lower bound in KH9. The final family then has
\[
 q(C_N)+q(D_N)\le2/N,\qquad
 \Psi_{v_1,C_N,C_N}(t)
 \ge\frac{(N-1)v_0^2}{4g_0}(1+\eta)^{N-2}
 \longrightarrow+\infty .
\]
There is no requirement that the admissible \(\varepsilon_N\) be bounded below or chosen by an \(N\)-uniform continuity estimate.

For every \(\varepsilon_N>0\), \(C_N\) is in the support of the original \(Q_{v_1}\). Retain the repeated marked endpoint \(x=k=v_1\), whose positive source coefficient is \(\delta_N\). On the induced hub path choose one current with occupation two on each edge and the other current zero. Each parity source set is empty, their complete union is connected on all of \(C_N\), and their weight is
\[
 \prod_{r=1}^{N-1}\frac{\varepsilon_N^2}{2!}>0.
\]
This is the original source-plus-vacuum complete union rule, including the marked repeated endpoint. Therefore \(M_{X,v_1}(C_N)>0\), \(Q_{v_1}(C_N)>0\), and
\(\Pi_0(v_1,C_N,C_N)>0\). Also \(q_{v_1}>0\), \(F_{v_1}>0\) and \(T_0>0\), so all normalizations are legitimate in each final graph.

## 7. Why this does not refute the actual averaged budget

For each fixed \(N\ge2,\delta_N>0\), every complete connected union on the induced hub path must occupy every path edge in at least one of the two currents. Each source endpoint in \(C_N\) has weight \(\delta_N\). Dropping parity constraints gives the direct bound
\[
 0\le M_{X,v_1}(C_N)
 \le N\delta_N
       \left(\sum_{n+m\ge1}
               \frac{\varepsilon^{n+m}}{n!\,m!}\right)^{N-1}
 =N\delta_N(e^{2\varepsilon}-1)^{N-1}\longrightarrow0.
\]
In the same finite limit \(F_{v_1}\to2\theta+\delta_N>0\) and
\(\alpha_{C_N}\to(1-\theta^2)^N>0\), so the original normalization gives
\(Q_{v_1}(C_N)\to0\). Meanwhile \(T_0\) has a strictly positive limit, \(g(C_N,C_N)\) a finite positive limit, and the kernel KH3 a finite limit for that fixed \(N\). The Gram factor cancels exactly in the specified pair's contribution:
\[
 \Pi_0(k,C_N,C_N)\Psi_{k,C_N,C_N}(t)
 =\frac{4q_kF_k^2}{T_0}Q_k(C_N)^2
       E_{P_t}[R_{C_N}^4\|\mathsf H_{C_N}\|_{\rm HS}^2].
\]
Consequently
\[
 \Pi_0(v_1,C_N,C_N)\Psi_{v_1,C_N,C_N}(t)
 \longrightarrow0\qquad(\varepsilon\downarrow0).
 \tag{KH10}
\]
If desired, in the same finite-\(N\) choice above make \(\varepsilon_N\) still smaller so that this particular weighted contribution is at most \(1/N\), while retaining the half lower bound for the unweighted kernel. These two open-neighborhood requirements are compatible.

Thus the example rules out
\[
 \sup\{\Psi_{k,C,D}(t):
       \text{finite adapted models and supported pairs with }
       q(C)+q(D)\le L\}<\infty
\]
for every \(t,L>0\). It does not rule out a bound on
\(E_{\Pi_0}[\Psi(t)\mathbf1_{\{q(C)+q(D)\le L\}}]\), or on the full signed average, that retains the component-event probabilities and deletion geometry. It also does not refute a mass-dependent expression that is allowed to diverge as mass tends to zero; the failed proposed interface is the usual bounded-mass uniform domination.

The component mass records only rates of vertices actually deleted. A hub can have a very small rate while its deletion changes correlations of other observed spins. In the product comparison, that change produces a likelihood growth factor in every leaf pair, and the mixed block directions survive in the genuine Hessian square. Initial mass moments alone do not describe this deletion influence. A positive result must still use additional cancellation or the rarity of the original current event in the shared-output average.

## 8. Source and execution record

The direct old premise is this unit's RP1--5 setup in work/root-pair-posterior-budget.md, immutable input commit 601aac3804579cd5739063b1ae66197deb2ac26f, identical to batch35-root-pair-budget-exploration.md. Its full 266 LF were read in the continuing author session. The pair kernel KH3 is RP5 specialized to \(C=D\); all finite block formulas and continuity arguments needed here are supplied above. No new external theorem is adopted.

GM40/HM41 motivate testing mass truncation under \(\Pi_0\). Their initial moment bounds are not used as proof premises for this kernel obstruction, and no development-41 independent review status is presumed. The comparison does not change the original cubic-lattice law or claim to be its counterexample; it tests a proposed uniform interface over the stated finite adapted class.

All mathematics is by hand. No mathematical program, enumeration, simulation, symbolic or numerical checker, or old test was run. Only new batch42 checkpoint/source artifacts may be written; no older freeze, canonical, other-unit or remote file is modified. This is not a frozen or adopted research batch. The exact checkpoint/source identities and author-side check status are recorded separately for root's readback.
