# Boundary normalization pays rung compensation

Research date: 2026-10-08. The positive rung response in the exterior duplex has a quantitative bound after multiplication by its exact boundary normalization. The bound uses ordinary Ising correlations on the deleted domain, with no small-boundary or spectral-radius assumption. Averaging with the original full-cluster probabilities gives a finite lower bound for the deletion-minus-rung difference with all four profiles and both source normalizers unchanged.

A consequence requiring no control of the remaining averaged boundary kernel is that a cluster-defined sector with a paid domain sum \(F\) has absolute signed deficit contribution at most \(F/q_{12}\). The earlier generic bound had the additional factor \(1/q_{34}\). For the accepted sparse-defect class in the actual critical source law, this improves the absolute bound from \(O(R^4\theta^{\rho R})\) to \(O(R^2\theta^{\rho R})\). It does not prove a positive macroscopic fourth-deficit lower bound.

## Exterior interpolation

First take any finite free zero-field Ising graph \(D\) with nonnegative finite couplings. Write \(G_D(z,w)\) for its two-point function. Sample two independent replicas \(\sigma,\tau\), let \(\eta_v=\mathbf1_{\{\sigma_v=\tau_v\}}\), and retain their original two FK colors. For arbitrary nonnegative numbers \(B_v\), define

\[
W_B(\eta)=\exp\!\left[-2\sum_{v\in D}B_v\eta_v\right],
\qquad
\Xi_B=\mathbb E_D W_B.
\]

Tilting the original replica law by \(W_B/\Xi_B\), then flipping the second replica, produces the free ferromagnetic duplex with original within-layer couplings and rungs \(B_v\). Put
\[
H_B(z,w)=
G_D^{\mathrm{dup},B}((z,1),(w,1))
+G_D^{\mathrm{dup},B}((z,1),(w,2)).
\]
At \(B=0\), \(H_0=G_D\). Let \(A_{zw}^-\) denote the original free-\(D\) minus-connection indicator, including \(A_{zz}^-=\mathbf1_{\{\eta_z=0\}}\). The allocation tilt leaves the conditional FK law unchanged. Conditional color-sign averaging and the replica flip give the exact unnormalized identity

\[
\boxed{
\Xi_B H_B(z,w)=2\mathbb E_D[A_{zw}^-W_B].
}
\tag{1}
\]

Consequently, for each rung coordinate,

\[
\frac{\partial}{\partial B_v}(\Xi_BH_B(z,w))
=-4\mathbb E_D[A_{zw}^-\eta_vW_B]\le0.
\tag{2}
\]

The normalized \(H_B\) increases with nonnegative rungs by the ordinary second Griffiths inequality in the duplex. Write \(\mathcal R_B=H_B-G_D\ge0\). Equation (1) at \(B\) and at zero gives

\[
\boxed{
0\le\Xi_B\mathcal R_B(z,w)
\le(1-\Xi_B)G_D(z,w).
}
\tag{3}
\]

Its nonnegative slack has the explicit representation
\[
(1-\Xi_B)G_D(z,w)-\Xi_B\mathcal R_B(z,w)
=2\mathbb E_D[A_{zw}^-(1-W_B)].
\]
Thus the compensation is paid by a loss in the same boundary normalization that enters the full-cluster probability.

## Ordinary-correlation response bound

There is also a bound resolving that cost into boundary sites. Put

\[
a_v=1-e^{-2B_v},\qquad p_v=\frac{a_v}{2},
\qquad
F_{zw}(\eta)=\mathbb E_D[A_{zw}^-\mid\eta].
\]

The free allocation law is FKG. Its density on \(A=\{v:\eta_v=1\}\) is proportional to
\(Z_{D[A],2J}Z_{D[D\setminus A],2J}\). Each induced partition function is log-supermodular by its nonnegative insertion expansion and Griffiths monotonicity; complementation preserves log-supermodularity. This is the zero-boundary-field case of the [accepted allocation argument](colored-cluster-domain-control.md), equation (5b).

Moreover,
\[
F_{zw}(\eta)=
\mathbf1_{\{z,w\notin A\}}G_{D[D\setminus A],2J}(z,w)
\]
is decreasing in the allocation. Since \(W_B=\prod_v(1-a_v\eta_v)\) is also decreasing, FKG and (1) give

\[
\Xi_B\mathcal R_B(z,w)
=2\operatorname{Cov}_D(F_{zw},W_B)\ge0.
\tag{4}
\]

The function
\[
W_B(\eta)+\sum_v a_v\eta_v
\]
is increasing. Its increment when \(\eta_v\) changes from zero to one is
\[
a_v\left[1-\prod_{u\ne v}(1-a_u\eta_u)\right]\ge0.
\]
Applying FKG to this increasing function and the decreasing \(F_{zw}\) yields
\[
\operatorname{Cov}_D(F_{zw},W_B)
\le-\sum_v a_v\operatorname{Cov}_D(F_{zw},\eta_v).
\]

The latter covariance has an exact original-temperature formula:

\[
\boxed{
\operatorname{Cov}_D(F_{zw},\eta_v)
=-\frac14G_D(z,v)G_D(w,v).
}
\tag{5}
\]

Indeed conditional FK sign averaging replaces \(A_{zw}^-\) by
\((\sigma_z-\tau_z)(\sigma_w-\tau_w)/4\), also when it is multiplied by the allocation variable \(\eta_v=(1+\sigma_v\tau_v)/2\). Replica independence and zero-field symmetry give
\[
\mathbb E_D[A_{zw}^-\eta_v]
=\frac14\left[G_D(z,w)-G_D(z,v)G_D(w,v)\right],
\qquad
\mathbb E_D A_{zw}^-=\frac12G_D(z,w),
\qquad
\mathbb E_D\eta_v=\frac12.
\]
Subtracting the product of the means proves (5). Repeated endpoints are included.

Combining this with (3)–(4) proves the finite response theorem:

\[
\boxed{
0\le\Xi_B\mathcal R_B(z,w)
\le
\min\!\left\{
(1-\Xi_B)G_D(z,w),\
\sum_{v\in D}p_vG_D(z,v)G_D(w,v)
\right\}.
}
\tag{6}
\]

The correlations in the boundary kernel are at the original coupling on \(D\), not at doubled coupling and not in the duplex. There is no inverse \(\Xi_B\) in this unnormalized bound.

The kernel coefficient is sharp. If \(B\) is supported at one site \(v\), direct expansion of the single rung gives

\[
\Xi_B=1-p_v,\qquad
\Xi_B\mathcal R_B(z,w)=p_vG_D(z,v)G_D(w,v).
\tag{7}
\]

## Positive coefficient expansion

The same normalization also yields an exact expansion into nonnegative ordinary-Ising terms. Independently activate each boundary site with probability \(p_v=(1-e^{-2B_v})/2\), and call the resulting auxiliary set \(T\). For a vertex set \(Q\), write \(g(Q)=\mathbb E_D\sigma_Q\), with \(g(\varnothing)=1\). Expanding each rung gives

\[
\begin{aligned}
\Xi_B&=\mathbb E_T g(T)^2,\\
\Xi_BH_B(z,w)
&=\mathbb E_T\!\left[
g(T)g(T\triangle\{z\}\triangle\{w\})
+g(T\triangle\{z\})g(T\triangle\{w\})
\right].
\end{aligned}
\tag{8}
\]

For verification, the usual rung expansion has prefactor
\(\prod_v e^{-B_v}\cosh B_v\) and coefficient
\(\prod_{v\in T}\tanh B_v\). Since
\(\tanh B_v/(1+\tanh B_v)=p_v\), these are exactly the displayed Bernoulli weights. The symmetric-difference notation treats repeated \(z=w\) correctly.

Odd spin products vanish. For even \(T\), the coefficient of \(\Xi_B\mathcal R_B(z,w)\) in (8) is
\[
g(T)\operatorname{Cov}_D(\sigma_T,\sigma_z\sigma_w)\ge0.
\]
For odd \(T\), it is
\[
g(T\triangle\{z\})g(T\triangle\{w\})\ge0.
\]
Likewise, the coefficient of the slack in (3) is
\[
\begin{cases}
G_D(z,w)-g(T)g(T\triangle\{z\}\triangle\{w\}),& |T|\text{ even},\\
G_D(z,w)-g(T\triangle\{z\})g(T\triangle\{w\}),& |T|\text{ odd}.
\end{cases}
\]
Both are nonnegative by the second Griffiths inequality, since the product of the two indicated spin monomials is \(\sigma_z\sigma_w\). This expansion is an auxiliary exact calculation of the rung response; it does not replace the actual source-cluster distribution.

## Original source average

Return to a finite free zero-field graph \(G=(V,E)\) with positive finite couplings. For a nonempty connected full plus-cluster set \(S\), let \(D=V\setminus S\) and \(B_v=\sum_{u\in S:uv\in E}J_{uv}\). Use the [accepted full-cluster identity](colored-cluster-domain-control.md), and abbreviate

\[
c_S=\psi_G(S)\left(\frac{Z_SZ_D}{Z_G}\right)^2,
\qquad
\mathbb P_G(C_x^+=S)=c_S\Xi_S\quad(x\in S),
\tag{9}
\]

where \(\Xi_S=\Xi_{B(S)}\) and
\(\psi_G(S)=Z_{S,2J}\phi^{\mathrm f}_{S,2J}(S\text{ connected})/Z_S^2\).
All internal FK configurations remain summed.

Take the original four nonzero nonnegative weights \(w_i\). Write
\[
W_i=\sum_xw_i(x),\quad
M_i=\sum_xw_i(x)\sigma_x,\quad
C_{ij}=\mathbb E_G(M_iM_j),\quad
q_{ij}=\frac{C_{ij}}{2W_iW_j},\quad
m_i(S)=\sum_{x\in S}w_i(x).
\]
Assume \(C_{12}C_{34}>0\). Draw the four marks with their original independent prior weights \(w_i/W_i\) and condition on their own first plus connection. After summing the first two marks, the actual full-cluster law is

\[
\boxed{
\nu_{12}(S)=\frac{2c_S\Xi_Sm_1(S)m_2(S)}{C_{12}},
\qquad
\sum_S\nu_{12}(S)=1.
}
\tag{10}
\]

The last two marks retain their independent original weights under this conditioning. Extend every exterior correlation by zero outside \(D\), and define
\[
C_{34}^D=\sum_{z,w}w_3(z)w_4(w)G_D(z,w),\qquad
R_{34}^S=\sum_{z,w}w_3(z)w_4(w)\mathcal R_S(z,w).
\]
The exact deletion-minus-rung formula is therefore

\[
\boxed{
-\kappa_G(M_1,M_2,M_3,M_4)
=4\sum_Sc_S\Xi_Sm_1(S)m_2(S)
\left[C_{34}-C_{34}^D-R_{34}^S\right].
}
\tag{11}
\]

This is the original cumulant with all four source sums, not an auxiliary source tilt.

Let
\[
U_i^D(v)=\sum_z w_i(z)G_D(z,v),\qquad
K_S=\sum_{v\in D}\frac{1-e^{-2B_v}}2\,U_3^D(v)U_4^D(v),
\]
and put
\[
L_S=\min\{(1-\Xi_S)C_{34}^D,\ K_S\}.
\tag{12}
\]
Nonnegative summation of (6) gives \(\Xi_SR_{34}^S\le L_S\). Substitution into (11) proves the paid finite average bound

\[
\boxed{
-\kappa_G(M_1,M_2,M_3,M_4)
\ge
4\sum_S c_Sm_1(S)m_2(S)
\left[\Xi_S(C_{34}-C_{34}^D)-L_S\right].
}
\tag{13}
\]

Equivalently, for the original normalized deficit,

\[
\boxed{
\delta_G=\frac{-\kappa_G(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
\ge
\frac{2}{C_{12}C_{34}}
\sum_Sc_Sm_1(S)m_2(S)
\left[\Xi_S(C_{34}-C_{34}^D)-L_S\right].
}
\tag{14}
\]

The finite sum retains the actual cluster normalization \(c_S\Xi_S\); the response bound has paid precisely the factor multiplying the positive compensation. The right side is not claimed to be positive for every graph or source geometry. Controlling its remaining averaged boundary kernel or normalization loss is a further problem. Nor is separate convergence of these unrestricted sums asserted in infinite volume.

## Paid cluster sector

There is a useful consequence without such further control. Let \(\mathcal A\) select full first-cluster sets \(S\). In this section the selection does not depend on the last two marks. Define its actual source probability, its unnormalized comparison mass, and its actual signed deficit contribution by

\[
\begin{aligned}
P_{\mathcal A}
&=\frac{2}{C_{12}}\sum_{S\in\mathcal A}
c_S\Xi_Sm_1(S)m_2(S),\\
J_{\mathcal A}
&=\frac{2}{C_{12}}\sum_{S\in\mathcal A}
c_Sm_1(S)m_2(S),\\
D_{\mathcal A}
&=\frac{2}{C_{12}C_{34}}\sum_{S\in\mathcal A}
c_Sm_1(S)m_2(S)
\left[\Xi_SC_{34}-\Xi_S(C_{34}^D+R_{34}^S)\right].
\end{aligned}
\tag{15}
\]

Equation (1) gives
\(\Xi_S(C_{34}^D+R_{34}^S)\le C_{34}^D\).
Ordinary domain monotonicity, with the untouched nonnegative partner weights, gives \(C_{34}^D\le C_{34}\). Thus

\[
\boxed{
P_{\mathcal A}-J_{\mathcal A}
\le D_{\mathcal A}\le P_{\mathcal A},
\qquad
|D_{\mathcal A}|\le J_{\mathcal A}.
}
\tag{16}
\]

The last assertion uses \(0\le P_{\mathcal A}\le J_{\mathcal A}\). In particular, any negative sector contribution is bounded in magnitude by the normalization loss \(J_{\mathcal A}-P_{\mathcal A}\). No positivity of an individual cluster score is assumed.

Suppose the existing domain estimate pays this class uniformly at each root:
\[
c_S\le b_G(S):=
\psi_G(S)\prod_{e\in\partial_E S}\operatorname{sech}^2J_e,
\qquad
\sup_x\sum_{\substack{S\in\mathcal A\\x\in S}}b_G(S)\le F.
\tag{17}
\]
The first inequality is the retained cut-partition comparison in the accepted cluster-domain proof. Averaging independently over the original first two marks gives
\[
\begin{aligned}
J_{\mathcal A}
&=\frac1{q_{12}}
\sum_{x_1,x_2}\frac{w_1(x_1)w_2(x_2)}{W_1W_2}
\sum_{\substack{S\in\mathcal A\\x_1,x_2\in S}}c_S\\
&\le\frac F{q_{12}}.
\end{aligned}
\]
Together with (16),

\[
\boxed{
|D_{\mathcal A}|\le\frac F{q_{12}}.
}
\tag{18}
\]

There is no source-tuple count and no additional inverse partner normalizer. The original \(q_{34}\) was retained throughout (15); it cancels in the comparison because the last two marks were averaged with their original weights. Formula (18) is not asserted for an arbitrary selection depending on those partner marks.

## Actual critical sparse sector

Apply (18) in finite cubic free boxes at \(\beta_c\) to the [accepted sparse-defect class](sparse-defect-cluster-sum.md):
\[
n=|S|-1\ge L,\qquad
b(S)+c(S)\le\gamma n,\qquad
\gamma=\frac1{4096}.
\]
Here \(b(S)\) counts vertices of ambient induced degree at least three, and \(c(S)=|E(S)|-n\) is the ambient induced cycle excess. To avoid confusion, this \(c(S)\) is not the partition factor \(c_S\). The finite-box estimate requires the full ambient boundary of \(S\) to lie in the box and supplies
\[
F_\gamma(L)=\frac{2^{15}}{1-\theta}\theta^L,\qquad
\theta=\frac{99}{100}.
\]

The imported bound pays the envelope \(b_G(S)\) in (17), not only the exact cluster probability: equations (4)–(6) of the sparse-defect proof bound that envelope by the same spanning-tree expression, and its subsequent counting and scalar estimates sum this expression. Thus dropping \(\Xi_S\) here does not require a stronger version of the accepted counting theorem.

Keep the original source scale and finite weights fixed. The [accepted nonpercolation and source-law result](colored-cluster-nonpercolation.md) identifies the actual whole-cluster source law, gives total-variation convergence of its signed deficit measure, and removes the boundary-touching sector. Hence the finite paid-sector inequality passes to the whole actual critical cluster. No unrestricted infinite sum of \(c_S\) or \(K_S\) is used in this passage.

If the first-pair separation is at least \(L\), successful clusters automatically have \(n\ge L\). With \(\mathcal A_\gamma\) denoting the full sparse-defect sector, this proves

\[
\boxed{
|D_{\gamma,c}|\le\frac{F_\gamma(L)}{q_{12,c}},
\qquad
\frac{|D_{\gamma,c}|}{\delta_c}
\le\frac{4q_{34,c}F_\gamma(L)}{\bar c_c}
\quad\text{when }\bar c_c>0,
}
\tag{19}
\]
where
\[
\bar c_c=
\frac{-\kappa_c(M_1,M_2,M_3,M_4)}{2\prod_iW_i},
\qquad
\delta_c=\frac{\bar c_c}{4q_{12,c}q_{34,c}}.
\]

For the original scale geometry with union-of-supports diameter at most \(C_0R\) and first-pair \(\ell^1\) separation at least \(\rho R\), take \(L=\lceil\rho R\rceil\). The accepted two-point lower bound gives \(q_{12,c}\ge cR^{-2}\). Therefore

\[
\boxed{
|D_{\gamma,c}|\le CR^2\theta^{\rho R}.
}
\tag{20}
\]

This improves the previous \(CR^4\theta^{\rho R}\) absolute signed-sector estimate. The relative bound in (19) retains the actual \(q_{34,c}\); no second-pair separation is silently imposed. If that original pair also has \(\ell^1\) separation at least \(\rho_{34}R>0\), the accepted critical infrared bound gives \(q_{34,c}\le C/R\), and the accepted source-star floor \(\bar c_c\ge cR^{-6}\) then yields the additional relative estimate \(CR^5\theta^{\rho R}\). Without that extra geometry, (19) is the stated improvement.

Exhaustion is taken at fixed original sources before \(R\) grows. The result does not provide a uniform growing-scale exhaustion rate, FKG after source-only conditioning, a positive lower bound for the finite comparison in (13), or a positive macroscopic fourth-deficit limit.

## Source and review

This complete proof was transferred from [the research source](../msg/cluster-rung-compensation.md), preserving every equation and proof step.

The research lead requested an original-source average estimate through exterior rung interpolation. The author developed and checked the normalization-paid finite average and the improved cluster-sector bound. One contributing calculation identified the monotone unnormalized response and its positive Bernoulli expansion. Another derived the ordinary-temperature response kernel; the author supplied its direct FKG proof without a coupling theorem. Both contributors checked the original four-source factors and the partner-independent sector restriction. The coordinating contributor independently checked the main covariance identity, paid kernel, and weighted factors before the result was written.

These are contributor checks. The completed [nonparticipant source review](../msg/cluster-rung-compensation-review.md) accepts equations (1)–(20) within the stated scope, with no mathematical correction. Earlier accepted results are used only through the linked finite cluster identity, domain envelope, sparse-defect sum, and critical source-law passage. The completed [canonical correspondence and exact two-pointer audit](../msg/cluster-rung-compensation-review.md#canonical-correspondence-and-exact-two-pointer-audit) also accepts the transfer and both companion pointers.
