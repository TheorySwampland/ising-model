# P42: two proposed observed-core/free-deletion transfers fail in finite Ising models

Ising 3.3.1; complete bounded author candidate by root and `p42_signed_bridge`, 2026-10-09 UTC. Scratch only, pending a new independent nonauthor review. Root proposed the two transfer tests, the connected four-vertex simplification and the connected-core path family. This author reconstructed their complete normalized spin calculation, prediction formulas, positive-weight perturbation and source boundaries. No reviewer contributed a candidate or repair.

The result below excludes two general finite-model transfers. It does not exclude a bound using the actual original NS law, full Gaussian weights, queried-source genealogy or the final active core. No original O1–O5 obligation is solved or refuted.

## 1. The two precise tests and the prior screening identity

Let H be a finite free zero-field Ising graph, with positive finite ferromagnetic couplings, and let w>=0. Keep the same vertex set and the same coefficients in both graphs. Write M_w=sum_i w_i sigma_i, V_H=E_H M_w^2, and

\[
P_H(A)=E_H\bigl[E_H(M_w\mid\sigma_A)^2\bigr].
\]

Let K be obtained by deleting edges each having at least one endpoint in A. The proposed transfers are

\[
P_H(A)\le P_K(A)+C(V_H-V_K),
\tag{DG1?}
\]
\[
\operatorname{Cov}_H(M_w^2,\sigma_S)
\le C\{P_K(A)+V_H-V_K\},\qquad S\subset A\text{ even}.
\tag{DG2?}
\]

The requested C would be uniform in the size of the core and number of deletions. The counterexamples keep the edge coupling fixed; the first has four vertices and two deletions, and the second keeps two deletions while the observed core is connected. For DG1? with arbitrary nonnegative w, a one-edge prediction/deletion obstruction already appears in own `work/boundary-prediction-and-screening.md`, section 4, equation (17). It is credited as prior evidence, not registered as a new finding here. The present distinct test includes the two-graph even-source quadratic covariance DG2?.

For any such two graphs define Q_H(A)=E_H Var_H(M_w|sigma_A), with Q_K analogously. Total variance gives exactly

\[
P_H(A)-P_K(A)=(V_H-V_K)+Q_K(A)-Q_H(A).
\tag{DG3}
\]

Conditional on sigma_A, both exterior models have the same internal graph B=H[A^c]=K[A^c], but generally different boundary fields and different averaging marginals on A. [DSS Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3#S1) bounds each fixed-field connected spin covariance above by its zero-field value, including mixed-sign fields. For w>=0 it bounds each of Q_H and Q_K above by V_B(w restricted to A^c); it does not order them or control their difference by V_H-V_K. In the special case that K deletes every A-to-exterior edge, Q_K=V_B and the nonnegative suppression V_B-Q_H remains in DG3. This is the same type of suppression term retained in the prior screening identity. No Loewner covariance bound or monotonicity along a mixed-sign field ray is assumed.

The DSS statement is only explanatory here. The counterexamples that follow are proved directly from finite normalized spin laws and do not depend on its theorem or ancestry.

## 2. A connected four-vertex counterexample, with exact positive-weight formulas

Take the path with vertices in order a,u,v,b, every edge of coupling J>0, and put t=tanh J in (0,1). Let A={a,b}, S={a,b}, and delete the two leaf edges au and vb to obtain K. Thus K consists of the surviving uv edge and the two isolated observed spins a,b. Set

\[
M_\varepsilon=\sigma_u+\sigma_v+\varepsilon(\sigma_a+\sigma_b),
\qquad \varepsilon\ge0.
\tag{DG4}
\]

All four coefficients are strictly positive if epsilon>0. The two deleted edges are incident to A, as requested. The source correlation g_H(S)=t^3 is strictly positive.

Here is an exact normalized representation of the H law. Sample sigma_a uniformly in {+1,-1}, and independently sample the three edge variables zeta_1=sigma_a sigma_u, zeta_2=sigma_u sigma_v and zeta_3=sigma_v sigma_b with P(zeta_i=s)=(1+ts)/2. The spin reconstruction is a bijection. Equivalently the partition function is 16 cosh(J)^3. The K partition function is 16 cosh(J); summing a free leaf in H contributes the constant 2 cosh J, so the uv marginal is exactly unchanged after the two deletions.

In particular,

\[
E_H\sigma_u\sigma_v=t,\quad E_H\sigma_a\sigma_b=t^3,
\quad E_H\sigma_a\sigma_u=E_H\sigma_v\sigma_b=t,
\quad E_H\sigma_a\sigma_v=E_H\sigma_u\sigma_b=t^2,
\quad E_H\sigma_u\sigma_v\sigma_a\sigma_b=t^2.
\tag{DG5}
\]

Put d=t+t^2, r=t^3 and alpha=d/(1+r). Spin flip and path reflection show E_H[sigma_u+sigma_v|sigma_a,sigma_b]=alpha(sigma_a+sigma_b): the value is zero on opposite boundary spins, and its correlation with sigma_a fixes alpha. Direct conditioning yields the same formula. Therefore

\[
\boxed{
P_H(A)=2(1+r)(\alpha+\varepsilon)^2,\qquad
P_K(A)=2\varepsilon^2,\qquad
V_H-V_K=4\varepsilon d+2\varepsilon^2r.
}
\tag{DG6}
\]

For example V_K=2+2t+2epsilon^2; the cross term in V_H is 4epsilon(t+t^2), and its observed-spin term is 2epsilon^2(1+t^3). Consequently

\[
P_H-P_K=(V_H-V_K)+\frac{2(t+t^2)^2}{1+t^3}.
\tag{DG7}
\]

For the even-source covariance, expand M_epsilon^2 and use DG5. The two pairs sharing the nearer observed endpoint each give t^2(1-t^2); the two pairs sharing the farther endpoint each give t(1-t^4). The result is

\[
\boxed{
\begin{split}
\operatorname{Cov}_H(M_\varepsilon^2,\sigma_a\sigma_b)
={}&2t^2(1-t^2)\\
&+4\varepsilon\{t^2(1-t^2)+t(1-t^4)\}
+2\varepsilon^2(1-t^6).
\end{split}}
\tag{DG8}
\]

At epsilon=0, P_K=V_H-V_K=0, while P_H>0 and DG8>0. Thus neither proposed inequality can hold even with any finite constant for all nonnegative w on this one fixed connected graph. For epsilon>0, the right-hand quantities in DG1? and DG2? tend to zero as epsilon decreases, while their left-hand obstruction remains strictly positive. Hence requiring strictly positive coefficients does not supply a constant uniform over those coefficients. A constant allowed to diverge with the source-coefficient ratios is not excluded by this argument.

## 3. Requiring a connected observed core does not give a size-uniform general transfer

To delimit that issue separately, take the single path in order u,a_1,...,a_m,v, with m>=2, again every coupling J, and A={a_1,...,a_m}. Now A is connected in H. Set S={a_1,a_m}, M_0=sigma_u+sigma_v, and delete only ua_1 and a_mv. Write r_m=t^(m-1). The same independent-edge calculation gives

\[
\boxed{
P_K(A)=0,\quad V_H-V_K=2t^2r_m,\quad
P_H(A)=2t^2(1+r_m),\quad
\operatorname{Cov}_H(M_0^2,\sigma_S)=2t^2(1-r_m^2).
}
\tag{DG9}
\]

Indeed conditioning on A gives E_H[M_0|sigma_A]=t(sigma_a1+sigma_am); the core marginal is unchanged by removing the two free leaves; E_H sigma_u sigma_v=t^2 r_m; and E_H sigma_u sigma_v sigma_a1 sigma_am=t^2. Dividing by V_H-V_K gives the divergent ratios 1+r_m^(-1) and r_m^(-1)-r_m. Thus no constant depending only on the fixed coupling can make DG1? or DG2? uniform in |A|, even with exactly two deletions and a path of maximum degree two.

Strictly positive coefficients may again be imposed. For an explicit family take M_epsilon=M_0+epsilon sum_(i=1)^m sigma_ai and epsilon_m=t^(2m)/m. The core marginal is unchanged, so

\[
P_K\le\varepsilon_m^2m^2=t^{4m},\qquad
V_H-V_K=2t^{m+1}
+4\varepsilon_m t\frac{1-t^m}{1-t}\longrightarrow0.
\tag{DG10}
\]

The actual prediction difference is DG10's variance difference plus 2t^2, by direct expansion of t(sigma_a1+sigma_am)+epsilon_m sum sigma_ai under the unchanged core law. Finally |M_epsilon^2-M_0^2|<=4epsilon_m m+epsilon_m^2m^2, so the change in its covariance with the bounded sigma_S is at most 8t^(2m)+2t^(4m). DG9's covariance therefore still tends to 2t^2>0. This proves the same failure with every finite source coefficient positive, without appealing to numerical tests or an unspecified perturbative limit.

## 4. Exact scope and stopping decision

The conclusion is only that the stated arbitrary-core/free-edge-deletion implications DG1? and DG2? are false at this generality. All Gibbs laws, conditional predictors, variance losses and even-source moments above refer to their own normalized H or K law with unchanged w. The deletion count is two throughout; connected A is addressed by DG9–10. The counterexamples work at any fixed finite positive coupling, including the numerical coupling value beta_c, but are finite path models and are not the critical cubic infinite-volume state.

In particular no construction above realizes the actual NS sampled core, full Gaussian source, four-mark prior, original CR/FD weighting, queried-edge history or source genealogy. Connectivity of A in a finite path is not such a realization. Neither actual NS capture nor original non-Gaussianity is refuted. This bounded general-transfer test stops here; no new replacement hypothesis menu is proposed.

Source/deduplication scope: own `boundary-prediction-and-screening.md` was freshly read at LF1–73 and187–208, including its prior one-edge guard, suppression identity and warnings about signed covariance. The DSS official arXiv2107.09243v3 finite setup, Corollary1.3/(1.4) and Remark1.4 were freshly checked at the exact primary scopes in the ledger; its full proof was not freshly audited and it is not an input to DG4–10. Earlier P42 SG/RI/FD reading supplies only context about the unchanged original route. No peer theorem, stochastic simulation, numerical enumeration or mathematical checker was used. Only this manuscript and its unique source ledger are written; all old frozen, canonical, peer and remote files remain unchanged.
