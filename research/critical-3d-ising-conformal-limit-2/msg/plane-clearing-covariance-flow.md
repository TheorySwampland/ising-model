# Covariance flow under plane-vacuum clearing

Date: 2026-10-07. The random predictable clock in [plane-clearing variation](plane-clearing-variation.md) becomes deterministic on a branch where the original bulk fourth defect vanishes. The experiment remains one pair of sourceless currents, with independent first-arrival clocks on the plane and complete-component clearing. No Gaussian conditioning rule is substituted for that experiment.

The main new estimate controls the entire plane potential profile, rather than a fixed plane average. Its martingale has expected squared-jump sum \(O(T\delta_R^{1/3})\). A quantitative trace comparison gives \(\delta_{\Pi,R}\le C\delta_R^{1/17}\). These two estimates stabilize the actual covariance flow and identify its compensator with an explicit deterministic finite-matrix expression, uniformly on each fixed strength interval. An exact finite spin-prediction sandwich then makes the true revealed-spin posterior asymptotically linear, and makes its gap from the clearing bound vanish, on the same vanishing-defect branch. A scaling limit of the original covariance kernel is not required.

The [independent review](plane-clearing-covariance-flow-review.md) records the proof audit. The source checkpoint is \(4ed9ab75e9af1c18a3b1684746be01d52e81bcf6\).

## Finite rooted coefficient

Work first in a finite free zero-field pair-ferromagnetic Ising graph \(H\), with finite couplings. Extend every covariance on an induced remainder \(A\) by zero at deleted vertices. For fixed nonnegative observing sources \(u_i\), restricted without retuning, write
\[
C_A(u,v)=E_A[M_uM_v],\qquad
\mathcal D_A(u_1,u_2,u_3,u_4)
=-\kappa_{4,A}(M_{u_1},M_{u_2},M_{u_3},M_{u_4}).
\]
For an alive root \(z\), let \(P_{z,A}=Q_{e_z,A}\) delete the component \(K\) of \(z\) in two independent sourceless currents. The repeated root remains marked. Put
\[
F_i(z)=C_A(u_i,e_z),\qquad
U_{ijk}(z)=\mathcal D_A(u_i,u_j,u_k,e_z),\qquad
\Delta C_{ij}=C_A(u_i,u_j)-C_{A\setminus K}(u_i,u_j).
\]
All these covariance decrements are nonnegative for nonnegative sources. The multivariate real-field replica identity gives
\[
\boxed{E_{z,A}\Delta C_{ij}=F_i(z)F_j(z),}
\tag{1}
\]
and
\[
\boxed{
E_{z,A}\mathcal D_{A\setminus K}(u_1,u_2,u_3,u_4)
=\mathcal D_A(u_1,u_2,u_3,u_4)
+2\!\sum_{\{ij\mid kl\}}E_{z,A}[\Delta C_{ij}\Delta C_{kl}]
-\sum_{i=1}^4F_i(z)U_{\{1,2,3,4\}\setminus\{i\}}(z).
}
\tag{2}
\]
The first sum has the three pairings \(12\mid34\), \(13\mid24\), and \(14\mid23\). To derive these coefficients, use
\[
E_{z,A}f_{A\setminus K}(\boldsymbol t)^2
=f_A(\boldsymbol t)^2-b_{z,A}(\boldsymbol t)^2,
\]
where \(f_A(\boldsymbol t)=E_Ae^{\sum_i t_iM_{u_i}}\) and \(b_{z,A}(\boldsymbol t)=E_A[\sigma_z e^{\sum_i t_iM_{u_i}}]\). The quadratic coefficient gives (1). In the fourth coefficient, replace each third moment with one spin insertion by its three covariance pairings minus \(U\). The terms containing an original covariance times \(E\Delta C\) cancel using (1), leaving (2). Repeated observing sources are allowed. The diagonal case is \(E D'=D+6E(\Delta V)^2-4FU\).

The coefficientwise annealed contraction [annealed deletion, (8a)](annealed-defect-deletion.md#exact-annealed-exchange) applies to every fixed nonnegative four-source tensor. It bounds the nonnegative second-decrement sum in (2) and makes each such tensor a supermartingale along any adapted sequence of these rooted queries.

There is a stronger identity for a potential coordinate. Fix \(w\ge0\), and abbreviate
\[
V_A=C_A(w,w),\quad F_A(y)=C_A(w,e_y),\quad
U_A(y,z)=\mathcal D_A(w,w,e_y,e_z),\quad
U_A^{(3)}(z)=\mathcal D_A(w,w,w,e_z).
\]
The spin identities
\[
\mathcal D_A(w,w,e_y,e_y)=2F_A(y)^2,\qquad
\mathcal D_A(w,e_y,e_y,e_z)=2F_A(y)G_A(y,z)
\]
hold with zero extension. Substitute \(w,w,e_y,e_y\) into (2), and use \(\Delta C(e_y,e_y)=\mathbf1_{\{y\in K\}}\) when \(y\) is alive. The terms \(F_A(y)F_A(z)G_A(y,z)\) cancel, giving
\[
\boxed{
E_{z,A}(\Delta F_A(y))^2
+E_{z,A}[\Delta V_A\,\mathbf1_{\{y\in K\}}]
=G_A(y,z)U_A(y,z).
}
\tag{3}
\]
The second term is nonnegative and must be retained in the exact identity. Deleted \(y\), or an extinct observing source, gives zero throughout.

## Positive-form estimate

The needed positive-form input is stronger than entrywise fourth-tensor positivity. The inherited [fixed-pair field-Hessian argument](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-norm-spatial-converse.md#1-four-linear-holder-inequality-from-a-fixed-pair-hessian) proves that
\(\mathcal D_A(\,\cdot\,,\,\cdot\,,r,s)\) is positive semidefinite on signed field directions whenever \(r,s\ge0\). Its input is the zero-field maximum of each two-spin covariance over all real external fields; positive summation extends that statement to the fixed pair \(r,s\). This is not inferred from positive tensor entries.

Apply its Cauchy--Schwarz inequality first with fixed pair \(w,w\), and then with fixed pair \(w,e_z\). The repeated-spin identities above give
\[
\boxed{
0\le U_A(y,z)\le2F_A(y)F_A(z),\qquad
U_A(y,z)^2\le2U_A^{(3)}(z)F_A(y)G_A(y,z).
}
\tag{4}
\]
These two bounds will be used on different distance ranges.

## Coupled clock process

Use exactly the first-arrival experiment of [plane-clearing variation](plane-clearing-variation.md#one-current-record-and-its-clock): one double-vacuum current record, independent clocks \(T_z\sim\operatorname{Exp}(a)\) for \(z\in\Pi\), and deletion of the complete component at a surviving root. Let \(A_t\) be the remaining graph.

The filtration reveals arrived clocks and complete cleared records, without revealing future clocks or remaining currents. Every surviving plane root has rate \(a\), and complete-component factorization leaves the conditional kernel \(P_{z,A_{t-}}\). A clock at an already removed root is skipped. There are finitely many arrivals.

Let \(V=C_H(w,w)>0\), and put
\[
K_t=aG_{A_t,\Pi\Pi},\qquad
f_t=\sqrt{a/V}\,(F_{A_t}(y))_{y\in\Pi},\qquad
\ell_t=1-V_{A_t}/V,\qquad
\Lambda_t=\int_0^t\|f_s\|_2^2\,ds .
\]
Equation (1) gives the exact semimartingale equations
\[
\boxed{
dK_t=-K_t^2\,dt+d\mathsf M_t,\qquad
df_t=-K_tf_t\,dt+dN_t,\qquad
d\ell_t=\|f_t\|_2^2\,dt+d\mathfrak m_t.
}
\tag{5}
\]
Here \(\mathfrak m=\ell-\Lambda\), and all three martingales start at zero. Their quadratic variations consist of their jump products; the continuous compensators introduce no continuous martingale part. Every \(K_t\) is symmetric positive semidefinite, since it is a covariance matrix times \(a\). No order between two realized domain covariance matrices is asserted.

Equation (3), followed by GKS and the mixed annealed contraction for the fixed tensor \(U_A(y,z)\), proves the finite profile estimate
\[
\boxed{
E\|N_T\|_2^2
=E\sum_{0<t\le T}\|\Delta f_t\|_2^2
\le \frac{a^2T}{V}
       \sum_{y,z\in\Pi}G_H(y,z)\mathcal D_H(w,w,e_y,e_z).
}
\tag{6}
\]
Indeed the conditional jump rate supplies \(a\), and the profile normalization supplies \(a/V\). Terms at removed roots are defined to be zero. Before discarding the nonnegative coordinate-deletion term in (3), the integrand is exactly
\[
\frac{a^2}{V}\sum_{y,z\in\Pi}
E\!\left[
G_{A_t}(y,z)U_{A_t}(y,z)
-E_{z,A_t}(\Delta V_{A_t}\mathbf1_{\{y\in K\}})
\right].
\]
Use \(G_A(y,z)\le G_H(y,z)\), and then \(E U_{A_t}(y,z)\le U_H(y,z)\), to obtain (6). Hilbert-space Doob gives
\[
E\sup_{t\le T}\|N_t\|_2^2\le4E\|N_T\|_2^2.
\tag{7}
\]

## Full profile on the selected scale

Use the selected radii and the plane \(\Pi_R\) of [square-root plane contact](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md). Write
\[
h=h_R,\quad \chi_R\asymp R^3h,\quad
a=a_R=(R+1)/\chi_R\asymp(R^2h)^{-1}.
\]
Here \(h\ge cR^{-3/2}\), and the selected past-scale envelope and plane shell bounds apply, including the onsite term. Let \(w_R=f(\cdot/R)\) for any fixed nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\). A fixed block source is also allowed by the same smooth-envelope and positive-bump comparison used in [plane clearing, (27)](plane-vacuum-clearing.md#contact-selection-and-bulk-variance-loss). No separation of this observing source from the plane is required.

The fixed-shape variance comparison, GKS, and [compact-source response bound](visited-deletion-loss.md#compact-source-plateau) give
\[
V\asymp R^6h,\qquad
\sup_{\Pi_R}F_H\le C R^3h,\qquad
\sup_{\Pi_R}U_H^{(3)}\le C D/R^3,\qquad
D=\mathcal D_H(w,w,w,w),
\tag{8}
\]
when interpreted first in the original state. Set \(\delta=D/(2V^2)\). Constants may depend on the fixed source shape.

For \(R^{-1}\le\rho\le1\), the same two-dimensional shell calculation as SQ13 yields, uniformly in \(z\in\Pi_R\),
\[
\sum_{\substack{y\in\Pi_R\\|y-z|_\infty\le\rho R}}
G(y,z)\le C hR^2\rho^{1/2},\qquad
\sum_{\substack{y\in\Pi_R\\|y-z|_\infty>\rho R}}
G(y,z)^{3/2}\le C h^{3/2}R^2\rho^{-1/4}.
\tag{9}
\]
For the second sum, the shell summand is bounded by
\(C h^{3/2}R^{9/4}(r+1)^{-5/4}\).

Use the first bound in (4) near the diagonal. Equations (8)--(9), summed over the \(O(R^2)\) choices of \(z\), bound its contribution to the right side of (6), divided by \(T\), by \(C\rho^{1/2}\). Away from the diagonal the second bound in (4) gives
\[
U_H(y,z)\le C\sqrt{D h\,G(y,z)}.
\]
The second sum in (9) then bounds the far contribution by \(C\sqrt\delta\,\rho^{-1/4}\).

The universal positive-source inequality
\[
\delta\ge V/\Bigl(\sum_xw_x\Bigr)^2
\]
is the inherited finite bound [plane clearing, (20)](plane-vacuum-clearing.md#fixed-source-query-obstruction). Here it implies \(\delta\ge ch\ge cR^{-3/2}\). Choose \(\rho=\max\{R^{-1},\delta^{2/3}\}\), enlarging constants when \(\rho\) reaches one. The lattice contribution \(R^{-1/2}\) is at most \(C\delta^{1/3}\). We obtain
\[
\boxed{
E\sum_{0<t\le T}\|\Delta f_t\|_2^2
\le CT\delta^{1/3},\qquad
E\sup_{t\le T}\|N_t\|_2^2\le CT\delta^{1/3}.
}
\tag{10}
\]
These are ordered finite-box bounds as specified below. They concern the full Euclidean profile on \(\Pi_R\).

Ordinary GKS and SQ13 also give
\[
\boxed{\|K_t\|_{\rm op}\le
\max_{y\in\Pi_R}\sum_{z\in\Pi_R}aG_H(y,z)\le L,}
\tag{11}
\]
where \(L\) is independent of \(R\), the revealed history, and the containing free box. The Schur estimate uses nonnegative entries. In addition, \(0\le f_t\le f_0\) entrywise and
\(\|f_0\|_\infty\le C/R\), \(\|f_0\|_2\le C\).

## Quantitative plane trace

Put \(p_R=\mathbf1_{\Pi_R}\), \(V_p=E M_p^2\asymp R^4h\), and
\(\delta_p=\mathcal D(p,p,p,p)/(2V_p^2)\), all in the original state. Then
\[
\boxed{\delta_p\le C\delta^{1/17}.}
\tag{12}
\]
This comparison does not assume a field limit or a correlation power law.

Here is the trace estimate with its spatial input explicit. Let \(P=M_p/\sqrt{V_p}\), and let \(\tau_kP\) translate the source by \(k\) lattice steps normal to the plane. The inherited [additive gradient bound](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-norm-spatial-converse.md#3-a-native-spatial-condition-that-supplies-strong-hilbert--schmidt-compactness), equation (13), combined with the selected envelope gives
\[
|\nabla G(x)|\le C hR^{3/2}(1+|x|_\infty)^{-5/2}
\]
on the needed range away from the finitely many nearest sites. Split lateral displacements at distance \(|k|\). The near plane mass uses SQ13; the far difference is bounded by \(|k|\) times this additive gradient. Including the onsite term by \(hR^{3/2}\ge c\), this proves
\[
\boxed{E|P-\tau_kP|^2\le C(|k|/R)^{1/2}
\quad(1\le|k|\le R).}
\tag{13}
\]
For \(k=0\), the difference is zero.

For \(0<\varepsilon\le1\), average these translates:
\[
S_\varepsilon=
\frac1{2\lfloor\varepsilon R\rfloor+1}
\sum_{|k|\le\lfloor\varepsilon R\rfloor}\tau_kP .
\]
Minkowski and (13) give
\(\|P-S_\varepsilon\|_2\le C\varepsilon^{1/4}\).
Both variables have uniformly bounded sixth moments. This follows from the positive-source Ising pairing bound and the bounded variance of \(P\); translation invariance and the triangle inequality retain the bound for their convex average. Hence
\[
|\mathcal D(P,P,P,P)-\mathcal D(S_\varepsilon,S_\varepsilon,S_\varepsilon,S_\varepsilon)|
\le C\varepsilon^{1/4}.
\tag{14}
\]
For example, the fourth-moment difference is bounded by
\(\|P-S_\varepsilon\|_2\|(|P|+|S_\varepsilon|)^3\|_2\);
the variance-square difference obeys the same bound.

The source coefficients of \(S_\varepsilon\) are bounded by
\(C/(\varepsilon R\sqrt{V_p})\) on one fixed bulk box of size \(O(R)\). Fourth-tensor positivity and the positive fourth-root translation-cover inequality compare that box's defect with \(D\). Therefore
\[
\mathcal D(S_\varepsilon,S_\varepsilon,S_\varepsilon,S_\varepsilon)
\le \frac{CD}{(\varepsilon R)^4V_p^2}
\le C\varepsilon^{-4}\delta .
\]
This coefficient bound remains valid if \(\lfloor\varepsilon R\rfloor=0\); the average is then \(P\) itself. Together with (14), it gives
\[
\delta_p\le C(\varepsilon^{-4}\delta+\varepsilon^{1/4}).
\]
Taking \(\varepsilon=\delta^{4/17}\) proves (12), with a constant adjustment for defects bounded away from zero.

The full-profile estimate (10) also holds with observing source \(p_R\), using \(\delta_p\). Its spatial response bound is
\[
\sup_{z\in\Pi_R}\mathcal D(p,p,p,e_z)\le C D_p/R^2.
\tag{15}
\]
To prove (15), use the compact-response proof in two-dimensional translations: dominate every required translate of \(p_R\) by one enlarged plane indicator, average over \(O(R^2)\) plane vertices, and cover that enlarged indicator by a fixed number of translates of \(p_R\). Fourth-tensor positivity, the fourth-root norm, and original-state translation invariance give \(D_{\rm enlarged}\le CD_p\). The other factors are \(V_p\asymp R^4h\), \(\sup_{\Pi_R}F_p\le CR^2h\), and \(\delta_p\ge V_p/(\sum p)^2\ge ch\). Thus the same near/far calculation proves (10) for \(p\), including its lattice cutoff.

## Stabilization of the covariance flow

The previous estimate controls the matrix martingale on more than one fixed test. If \(b_t\) is any deterministic measurable plane vector with
\[
\sup_{t\le T}\|b_t\|_\infty\le B/R,
\]
then
\[
\boxed{
E\left\|\int_0^T d\mathsf M_t\,b_t\right\|_2^2
\le C_{T,B}\delta_p^{1/3}
\le C_{T,B}\delta^{1/51}.
}
\tag{16}
\]
Indeed at a jump \(\Delta\mathsf M=-a\Delta G_{\Pi\Pi}\), with \(\Delta G\) entrywise nonnegative. Thus
\[
\|\Delta\mathsf M\,b_t\|_2
\le \frac{Ba}{R}\|\Delta G_{\Pi\Pi}p\|_2
\le C B\sqrt{a/V_p}\|\Delta F_p\|_2,
\]
since \(aV_p\asymp R^2\). Sum squared jumps and apply the plane-source version of (10). This also permits a bounded deterministic time-dependent integrand; no pathwise covariance order is used.

Write
\[
\overline K_t=K_0(I+tK_0)^{-1}.
\]
For a deterministic vector sequence \(h=h_R\) with \(\|h\|_\infty\le B/R\), define
\[
X_t^h=K_t(I+tK_0)h-K_0h
=(K_t-\overline K_t)(I+tK_0)h .
\]
Direct differentiation of (5) gives the exact identity
\[
\boxed{dX_t^h=-K_tX_t^h\,dt+
d\mathsf M_t[(I+tK_0)h],\qquad X_0^h=0.}
\tag{17}
\]
No commutation between \(K_t\) and \(K_0\) is needed. The deterministic integrand has sup norm at most \(B(1+TL)/R\), by the original row bound. Equations (11), (16), Doob, and the integral Gronwall inequality therefore give
\[
E\sup_{t\le T}\|X_t^h\|_2^2
\le C_{T,B}\delta_p^{1/3}.
\tag{18}
\]
Equivalently, one can use the dissipative drift \(K_t\succeq0\) for the terminal second moment.

To remove the factor \(I+tK_0\), approximate \((1+ts)^{-1}\) uniformly on \([0,T]\times[0,L]\) by polynomials \(q_n(t,s)\) in \(s\), with bounded continuous time-dependent coefficients for each fixed \(n\). One explicit expansion is the finite geometric series centered at \(s=L/2\); its uniform remainder decreases geometrically with ratio at most \(TL/(2+TL)<1\). For every fixed \(j\), the positive row bound gives
\(\|K_0^jh\|_\infty\le L^jB/R\).
Apply (18) to this finite collection of vectors and combine them using the coefficients of \(q_n\). The remaining operator approximation error is bounded using
\(\|K_t-\overline K_t\|_{\rm op}\le2L\) and \(\|h\|_2\le C B\).
First let the defect vanish for fixed \(n\), then let \(n\) increase. This proves
\[
\boxed{
E\sup_{t\le T}\|(K_t-\overline K_t)h_R\|_2^2\longrightarrow0
\quad\text{if }\delta_R\longrightarrow0,\quad
\sup_R R\|h_R\|_\infty<\infty.
}
\tag{19}
\]
All limits here and below have the ordered finite-box meaning stated below. The proof gives, for each polynomial degree, a bound by a constant times \(\delta^{1/51}\) plus its uniform squared approximation error. It does not assert operator-norm convergence of \(K_t\).

The bulk profile now follows without another approximation of a random coefficient. Put
\[
Y_t=f_t+tK_tf_0-f_0.
\]
The two equations in (5) give
\[
\boxed{dY_t=-K_tY_t\,dt+dN_t+t\,d\mathsf M_t f_0,\qquad Y_0=0.}
\tag{20}
\]
The quadratic variation of the combined martingale is bounded by twice that of \(N\) plus twice that of \(\int t\,d\mathsf M_t f_0\). Since \(\|f_0\|_\infty\le C/R\), (10), (16), and Gronwall show \(E\sup_{t\le T}\|Y_t\|_2^2\to0\). Apply (19) to \(f_0\), and use
\[
(I-t\overline K_t)f_0=(I+tK_0)^{-1}f_0.
\]
Consequently
\[
\boxed{
E\sup_{t\le T}\|f_t-\overline f_t\|_2^2\longrightarrow0,
\qquad
\overline f_t=(I+tK_0)^{-1}f_0.
}
\tag{21}
\]

Both profiles have uniformly bounded Euclidean norm. Hence (21) controls the compensator in mean square, uniformly through \(T\):
\[
\boxed{
E\sup_{t\le T}|\Lambda_t-q_R(t)|^2\longrightarrow0,\qquad
q_R(t)=t f_0^{\mathsf T}(I+tK_0)^{-1}f_0.
}
\tag{22}
\]
The formula follows by integrating
\(\|\overline f_s\|_2^2=f_0^{\mathsf T}(I+sK_0)^{-2}f_0\);
it includes zero eigenvalues. The earlier scalar variation theorem gives
\(E\sup_{t\le T}|\ell_t-\Lambda_t|^2\le C T\delta_R\).
Therefore the same conclusion holds for the actual loss:
\[
\boxed{E\sup_{t\le T}|\ell_t-q_R(t)|^2\longrightarrow0.}
\tag{23}
\]

## Actual revealed-spin posterior

The covariance-flow conclusion also controls the true spin posterior. This consequence uses the exact current-hit upper bound, without equating a realized cleared domain with a spin-conditioned covariance.

In the original finite spin law, let \(U=M_w\), \(V=E U^2\), and \(F=(E[U\sigma_z])_{z\in\Pi}\). Independently retain each plane site with probability \(p_t=1-e^{-at}\). Let \(B_t\) be this mask and define the full record vector
\[
Z_t(z)=\mathbf1_{\{z\in B_t\}}\sigma_z,\qquad
m_t=E[U\mid B_t,\sigma_{B_t}]=E[U\mid Z_t].
\]
The values \(0,+1,-1\) of \(Z_t\) encode the complete mask and its revealed spins. This spin experiment need not be coupled to a current record; its mask law is exactly the terminal mask law used for clearing. For \(p=p_t\),
\[
\boxed{
\operatorname{Cov}(Z_t)=p[(1-p)I+pG_{\Pi\Pi}],\qquad
\operatorname{Cov}(Z_t,U)=pF.
}
\tag{24}
\]
The optimal linear statistic with deterministic coefficients is therefore
\[
\widehat U_t=
\bigl([(1-p)I+pG_{\Pi\Pi}]^{-1}F\bigr)^{\mathsf T}Z_t,
\]
\[
\boxed{
Q_t=E\widehat U_t^2
=pF^{\mathsf T}[(1-p)I+pG_{\Pi\Pi}]^{-1}F.
}
\tag{25}
\]
At \(t=0\), take \(\widehat U_0=0\), \(Q_0=0\). At finite positive \(t\), \(p<1\), so the displayed inverse is positive definite. Its coefficients may have either sign.

Write \(P_t=E m_t^2\), and let \(H_t\) be the mask-averaged current-hit mass of \(U\). The inherited [prediction and clearing identity](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md), equations (14) and (15b), gives
\[
P_t\le H_t=V E\ell_t.
\]
The optimal linear statistic is the orthogonal projection of both \(U\) and \(m_t\) onto the span of \(Z_t\). Hence \(Q_t\le P_t\) and \(E|m_t-\widehat U_t|^2=P_t-Q_t\).

Set \(b_t=(e^{at}-1)/a\ge t\). Substituting \(f_0=\sqrt{a/V}F\) and \(K_0=aG_{\Pi\Pi}\) into (25) gives
\[
Q_t/V=b_t f_0^{\mathsf T}(I+b_tK_0)^{-1}f_0=q_R(b_t).
\]
The spectral calculus of \(K_0\succeq0\) makes \(q_R(s)\) nondecreasing. Thus there is an exact finite chain, including its nonlinear errors:
\[
\boxed{
\begin{gathered}
q_R(t)\le Q_t/V\le P_t/V\le H_t/V=E\ell_t,\\
0\le\frac{H_t-P_t}{V}\le E\ell_t-q_R(t),\qquad
0\le\frac{E|m_t-\widehat U_t|^2}{V}
\le E\ell_t-q_R(t).
\end{gathered}
}
\tag{26}
\]
The two errors are bounded separately. In particular, no approximation of \(b_t\) by \(t\) is needed.

Equation (23) now proves
\[
\boxed{
\sup_{t\le T}\frac{H_t-P_t}{V}\longrightarrow0,\qquad
\sup_{t\le T}\frac{E|m_t-\widehat U_t|^2}{V}\longrightarrow0
\quad\text{when }\delta_R\longrightarrow0.
}
\tag{27}
\]
This is a supremum of mean-square errors at each strength, not the expectation of a pathwise supremum of posterior errors. It concerns the complete actual microscopic mask-and-spin posterior at every fixed bounded strength. It strengthens the earlier [sparse-plane linear-observation estimate](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sparse-plane-linear-observation.md), SL7, whose error is controlled as strength tends to zero without a vanishing-defect premise. That manuscript and its complete review were read to distinguish these conclusions.

There is also a cross-source consequence. For \(u,v\ge0\), let \(S_t(u,v)=H_t(u,v)-P_t(u,v)\) be the exact mask-averaged current-hit correction. Its entries are nonnegative by the inherited partition-ratio variance identity, so
\[
\boxed{
0\le2S_t(u,v)\le S_t(u+v,u+v).
}
\tag{28}
\]
Apply (27) to the fixed positive sum source. Its defect vanishes whenever the defect of one fixed nonzero positive compact bulk shape does, by the fourth-root comparison. This makes \(S_t(u,v)\) vanish relative to the variance of the sum, uniformly on fixed strength intervals. Normalization by \(\sqrt{V_uV_v}\) is also allowed for fixed nonzero shapes, whose variances are comparable. No reflection matching of the two sources is required.

## Ordered passage and retained scope

For each fixed selected \(R\), first perform the entire clock experiment in true finite free outer boxes \(H\), keeping the original \(a_R\). Use the original finite-box \(V_H,D_H,F_H,G_H\) and the corresponding plane-source moments. All observing sources and the plane are finite at this stage. Their original moments converge to the prescribed critical free state. The bounds that used translation invariance, the compact-response estimate, or the trace comparison are applied in that state and transferred back to an eventual fixed-\(R\) tail of boxes by moment convergence. No translation invariance is assigned to a finite box or to a random punctured graph.

Equations (6)--(7), (16)--(18), and (20) are finite stochastic identities or estimates. The deterministic row bound is uniform in all containing boxes. Thus their conclusions pass as limit-superior bounds after \(H\uparrow\mathbb Z^3\). For example, (10) means
\[
\limsup_{H\uparrow\mathbb Z^3}
E\sup_{t\le T}\|N_{R,H}(t)\|_2^2
\le CT\delta_R^{1/3}.
\]
At fixed \(R\), the finite matrices \(K_{0,R,H}\) and vectors \(f_{0,R,H}\) converge, so their deterministic benchmarks converge uniformly on \([0,T]\). Equations (19), (21), (22), and (23) mean the corresponding \(\lim_{R\to\infty,\ \delta_R\to0}\limsup_{H\uparrow\mathbb Z^3}\) expectations vanish. At this fixed radius, spin posterior sums have finitely many atoms with positive limiting probabilities by finite energy; their mask probabilities are continuous polynomials in \(p_t\). This passes \(P_t,Q_t\) and the posterior error uniformly for \(t\le T\). The current-hit and mean-clearing quantities \(H_t\) pass by the inherited [fixed-radius closed-component exhaustion](plane-vacuum-clearing.md#ordered-passage-to-the-actual-state); averaging over the finitely many masks again makes this uniform on the fixed strength interval. Only afterward does the radius vary in (27)--(28). These formulations require no infinite adaptive history and no exhaustion rate uniform in \(R\).

The mean covariance has a useful exact remainder, but its basic Gaussian comparison is not claimed as the new result here. On the full finite vertex set put \(C_t=G_{A_t}\), \(B_t=E C_t\), and let \(P_\Pi\) be the diagonal plane projector. Equation (1) gives
\[
B_t'=-aB_tP_\Pi B_t-aW_t,\qquad
W_t=E[(C_t-B_t)P_\Pi(C_t-B_t)]\succeq0.
\]
The no-arrival event gives \(B_t\succeq e^{-at|\Pi|}C_0\succ0\). Consequently
\[
\boxed{
B_t^{-1}=C_0^{-1}+atP_\Pi
+a\int_0^t B_s^{-1}W_sB_s^{-1}\,ds.
}
\tag{29}
\]
This reconstructs a mean resolvent order without a pathwise domain comparison. Related Gaussian Schur-complement bounds already follow from the inherited [current-hit mean covariance order](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md), equations (15b)--(15c), followed by matrix shorting. The advance above is the control of the actual profile martingale, its quantitative trace extension, the stabilization of the random compensator, and the resulting actual-posterior approximation.

The benchmark \(q_R(t)\) is deterministic at each original scale but need not converge as \(R\) varies. Horizons are fixed. No growing-strength interchange, operator-norm concentration, full-plane recovery, field-likelihood identification, transfer to the fixed bulk-source augmented deletion chain, or non-Gaussianity conclusion follows. In particular, positive mean plane-clearing loss and explained spin variance are compatible with the deterministic reduction in (22)--(27). The result identifies the covariance evolution and the finite-strength posterior approximation on a vanishing-defect branch; it does not contradict that branch.

The proofs use the inherited replica identity, mixed annealed contraction, fixed-pair Hessian positivity, fourth-root norm, compact-source response estimate, native additive gradient bound, selected-scale contact envelope, and scalar clearing variation. No checker or simulation was run. Only this manuscript and its fresh independent review belong to the new result.
