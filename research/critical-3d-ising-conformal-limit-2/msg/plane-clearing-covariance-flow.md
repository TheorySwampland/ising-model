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

## All-strength profile supplement, 2026-10-07

This supplement preserves the preceding manuscript at commit bf326c8. It extends the unweighted profile and martingale conclusions to all strengths. Within this supplement, the deterministic compensator, loss, and posterior approximations (22)--(28) retain their fixed-horizon scope; a separate quantitative extension follows below.

First consider any one finite clock experiment. The original joint covariance of \(M_w\) and the plane spins is positive semidefinite. Its Schur inequality gives
\[
f_0\in\operatorname{Ran}K_0,\qquad
f_0^{\mathsf T}K_0^+f_0\le1,\qquad
\boxed{\|\overline f_T\|_2^2\le\frac1{4T}\quad(T>0).}
\tag{30}
\]
Here \(K_0^+\) denotes the Moore--Penrose inverse. The last inequality follows eigenvalue by eigenvalue from \(s/(1+Ts)^2\le1/(4T)\). It includes a singular covariance matrix because \(f_0\) has no kernel component.

Put
\[
E_T=E\sup_{0\le t\le T}\|f_t-\overline f_t\|_2^2,\qquad
Q_T^f=\sum_{0<t\le T}\|\Delta f_t\|_2^2.
\]
The actual profile is coordinatewise nonnegative and decreasing. For \(t\ge T\), its norm is at most \(\|f_T\|_2\), while the resolvent profile has norm at most \(\|\overline f_T\|_2\). Every coordinate's remaining total decrement is at most its value at \(T\). Consequently the following estimates are exact in a finite graph:
\[
\boxed{
\begin{aligned}
E\sup_{t\ge0}\|f_t-\overline f_t\|_2^2
&\le4E_T+\frac{3}{2T},\\
\sum_{t>T}\|\Delta f_t\|_2^2&\le\|f_T\|_2^2,\\
E Q_\infty^f&\le E Q_T^f+
  \min\left\{2E_T+\frac1{2T},\frac1T\right\},\\
E\sup_{t\ge0}\|N_t\|_2^2&\le4E Q_\infty^f.
\end{aligned}}
\tag{31}
\]
For the first line, the squared tail difference is at most \(2\|f_T\|_2^2+2\|\overline f_T\|_2^2\), hence at most \(4\sup_{t\le T}\|f_t-\overline f_t\|_2^2+6\|\overline f_T\|_2^2\). For the third line's first alternative, use \(\|f_T\|_2^2\le2\|f_T-\overline f_T\|_2^2+2\|\overline f_T\|_2^2\). For its second alternative, coordinate decrease gives \(T\|f_T\|_2^2\le\int_0^T\|f_t\|_2^2\,dt=\Lambda_T\), while \(E\Lambda_T=E\ell_T\le1\). Pathwise \(Q_\infty^f\le\|f_0\|_2^2\), so the compensated profile martingale is bounded in \(L^2\) on the whole time axis. Isometry and Doob justify the last line. All plane sites have been cleared by their last first-arrival time in a finite experiment.

Use (10) and (21) in (31), first with fixed \(T\). Taking the defect limit and then \(T\to\infty\) proves the all-strength profile convergence. The bracket admits a quantitative bound: in the ordered finite-box interpretation of the main text, \(E Q_\infty^f\le CT\delta_R^{1/3}+1/T\). Choose the finite \(T=\delta_R^{-1/6}\) at each original radius, before taking its outer-box limit. This gives
\[
\boxed{
E\sup_{t\ge0}\|f_t-\overline f_t\|_2^2\longrightarrow0,\qquad
E Q_\infty^f\le C\delta_R^{1/6},\qquad
E\sup_{t\ge0}\|N_t\|_2^2\le C\delta_R^{1/6}.
}
\tag{32}
\]

The same conclusions hold for the plane observing source \(p=\mathbf1_{\Pi_R}\). Denote its normalized profile and martingale by \(f^p,N^p\), its original variance by \(V_p\), and its defect by \(\delta_p\); define \(E_T^p,Q_T^{f^p}\) by replacing \(f\) with \(f^p\) above. Indeed, with \(h=p/\sqrt{aV_p}\),
\[
f_t^p=K_th,\qquad \overline f_t^p=\overline K_th,\qquad
\|h\|_\infty\le C/R.
\]
Equation (19) supplies its fixed-horizon profile convergence, and (30)--(31) hold unchanged for this source. The plane version of (10) and (12) give
\[
\boxed{
\begin{aligned}
E Q_\infty^{f^p}&\le CT\delta_p^{1/3}+\frac1T,\\
E Q_\infty^{f^p}
+E\sup_{t\ge0}\|N_t^p\|_2^2
&\le C\delta_p^{1/6}\le C\delta_R^{1/102}.
\end{aligned}
}
\tag{33}
\]
Optimize at the finite \(T=\delta_p^{-1/6}\). The spatial estimates in this display have the same ordered finite-box meaning as (10). The plane profile converges uniformly over all strengths, and its bracket and martingale have the displayed rates.

This additionally makes the tested-matrix convergence (19) uniform over all strengths. For any deterministic \(h_R\) with \(\|h_R\|_\infty\le B/R\), entrywise positivity and \(aV_p\le CR^2\) give
\[
|K_th_R|\le(B/R)K_tp\le C B f_t^p,\qquad
\|\overline K_th_R\|_2\le\|h_R\|_2/t\le C B/t.
\]
Combine these bounds on \(t\ge T\) with the plane version of (30)--(31). The expected squared tail difference is at most \(C_B(E_T^p+T^{-1}+T^{-2})\). Equation (19) handles the fixed head. Therefore
\[
\boxed{E\sup_{t\ge0}\|(K_t-\overline K_t)h_R\|_2^2\longrightarrow0.}
\tag{34}
\]
This tests a prescribed deterministic vector sequence; it is not operator-norm convergence.

There is also an all-strength version of the matrix-noise estimate. If \(b_t\) is deterministic measurable with \(\sup_{t\ge0}\|b_t\|_\infty\le B/R\), then at every jump
\(\|\Delta\mathsf M_t b_t\|_2\le C B\|\Delta f_t^p\|_2\).
Its global martingale integral exists in \(L^2\), and
\[
\boxed{
E\sup_{t\ge0}\left\|\int_0^t d\mathsf M_s\,b_s\right\|_2^2
\le C_B E Q_\infty^{f^p}\le C_B\delta_R^{1/102}.
}
\tag{35}
\]

### Scalar compensated loss

A separate finite-graph estimate controls the scalar martingale at all strengths without spatial assumptions. Retain the original \(V>0\), set \(d_t=D_w(A_t)/(2V^2)\), and write \(Q_\infty^\ell=\sum_{t>0}(\Delta\ell_t)^2\). The mixed annealed contraction makes \(d_t\) a nonnegative supermartingale starting at \(\delta\). The fixed-pair positive form gives
\[
\bigl(U_A^{(3)}(z)\bigr)^2\le2D_w(A)F_A(z)^2.
\]
Together with the rooted squared-jump bound (3) of [plane-clearing variation](plane-clearing-variation.md), this bounds the conditional scalar squared-jump intensity by
\((4/3)\sqrt{d_{t-}}\,d\Lambda_t\).

Put \(d_*=\sup_{t\ge0}d_t\). The predictable compensator identity, first on a finite horizon, gives
\[
E\int_0^\infty\sqrt{d_{t-}}\,d\Lambda_t
=E\int_0^\infty\sqrt{d_{t-}}\,d\ell_t
\le E\sqrt{d_*}
\le\int_0^\infty\min\{1,\delta/u^2\}\,du
=2\sqrt\delta.
\]
The penultimate step is the maximal inequality for the nonnegative supermartingale \(d_t\). For integrability, moment Cauchy--Schwarz gives \(D_w(A)\le2V_w(A)^2\), and GKS gives \(V_w(A)\le V\), so \(0\le d_t\le1\). Thus the predictable integrand is bounded; monotone passage from finite horizons is legitimate. The loss is increasing with total increment at most one, which proves the first inequality. If \(\delta=0\), the maximal inequality gives \(d_*=0\) almost surely. Consequently
\[
\boxed{
E Q_\infty^\ell\le\min\left\{1,\frac83\sqrt\delta\right\},\qquad
E\sup_{t\ge0}|\ell_t-\Lambda_t|^2\le4E Q_\infty^\ell.
}
\tag{36}
\]
As for the profile martingale, the pathwise bound \(Q_\infty^\ell\le1\) supplies global \(L^2\) control and justifies Doob. This estimate uses no spatial or selected-scale hypothesis.

For every all-strength critical conclusion above, take true free outer boxes first at fixed \(R\), then let the selected radius grow on the branch \(\delta_R\to0\). The displayed tail inequalities are already exact in each finite experiment and uniform in the outer box. The qualitative profile proofs send their auxiliary fixed \(T\) to infinity only after those two limits. The quantitative bracket bounds instead choose a finite deterministic \(T_R\) at each fixed radius, using the head estimate's uniform linear dependence on \(T\); the outer-box limit still comes first. No infinite-volume clock history is assumed.

Equations (32)--(36) supersede the preceding fixed-horizon restriction only for the stated unweighted profiles, brackets, and martingales. They do not control the integral of the profile error over an unbounded interval. In particular, (36) keeps the actual loss close to its own random compensator; it does not identify that compensator with \(q_R\) at all strengths. Deterministic loss and posterior approximation, plane recovery, and the positive-contact lower tail remain outside this supplement.

## Quantitative strength window, 2026-10-07

A separate estimate gives an explicit growing interval for the deterministic loss and posterior approximations. It uses the selected plane envelope to replace the polynomial approximation in the proof of (19) by a finite resolvent identity. Constants below are independent of the horizon \(T\), the selected radius, and the eventual containing free box; they may depend on the fixed observing shape and a stated deterministic test bound.

Identify the plane with \(\mathbb Z^2\), and extend its vectors by zero. The selected envelope, including the onsite term, gives the entrywise convolution bound
\[
0\le K_0(y,z)\le k_R(y-z),\qquad
k_R(v)=C R^{-1/2}(1+|v|_\infty)^{-3/2}
             \mathbf1_{\{|v|_\infty\le C_0R\}}.
\]
A two-dimensional shell sum and Young's inequality yield
\[
\boxed{
\|k_R\|_{6/5}\le C R^{-1/3},\qquad
\|K_0^3\|_{2\to\infty}\le\|k_R*k_R*k_R\|_2\le C/R.
}
\tag{37}
\]
The exponent \(6/5\) in the three convolutions gives the final exponent \(2\). Restricting intermediate sums to the plane patch only decreases the positive convolution bound.

For \(\|h\|_\infty\le B/R\), put \(b_t=(I+tK_0)^{-1}h\). The exact identity
\[
b_t=h-tK_0h+t^2K_0^2h-t^3K_0^3b_t
\]
uses three terms and a remainder. The row bound (11), (37), and \(\|b_t\|_2\le\|h\|_2\le CB\) prove
\[
\boxed{\|b_t\|_\infty\le CB(1+t)^3/R.}
\tag{38}
\]
For a fixed terminal time \(t>0\), apply (17) on \(0\le s\le t\) with the deterministic test \(b_t\). Its noise integrand is
\[
(I+sK_0)b_t=(1-s/t)b_t+(s/t)h.
\]
It therefore has the same sup-norm bound as in (38). The terminal variable is \((K_t-\overline K_t)h\). Since the drift is \(-K_sX_s\) with \(K_s\succeq0\), the squared-norm energy identity bounds its second moment directly by its martingale bracket, without a Gronwall factor. The proof of (16), with its linear time factor explicit, gives
\[
\boxed{
E\|(K_t-\overline K_t)h\|_2^2
\le C_B t(1+t)^6\delta_p^{1/3}.
}
\tag{39}
\]

The same dissipative energy estimate in (20) gives
\[
E\|Y_t\|_2^2\le C\bigl(t\delta_R^{1/3}+t^3\delta_p^{1/3}\bigr).
\]
Here the \(t^3\) term comes from bounding the squared jumps of \(\int_0^t s\,d\mathsf M_s f_0\) by \(t^2\) times the plane-source bracket. Since
\(f_t-\overline f_t=Y_t-t(K_t-\overline K_t)f_0\),
equations (12) and (39) yield the terminal profile estimate
\[
\boxed{
E\|f_t-\overline f_t\|_2^2
\le C t(1+t)^8\delta_R^{1/51}.
}
\tag{40}
\]
This is a terminal-time bound, which suffices for the next integral estimate.

Both profiles have uniformly bounded Euclidean norm. Cauchy--Schwarz in time therefore gives
\[
E\sup_{s\le T}|\Lambda_s-q_R(s)|^2
\le CT\int_0^T E\|f_t-\overline f_t\|_2^2\,dt
\le CT^3(1+T)^8\delta_R^{1/51}.
\]
Combining this with the original scalar variation bound proves
\[
\boxed{
E\sup_{s\le T}|\ell_s-q_R(s)|^2
\le C\left[T\delta_R+T^3(1+T)^8\delta_R^{1/51}\right].
}
\tag{41}
\]
The term \(T\delta_R\) may also be replaced by \(\min\{T\delta_R,\sqrt{\delta_R}\}\), with a constant adjustment, using (36).

These are quantitative bounds in the same ordered finite-box sense as (10). At each fixed radius, a chosen finite \(T_R\) is deterministic, and the outer-box limit is still taken before varying that radius. In particular,
\[
T_R=o(\delta_R^{-1/561}),\qquad \delta_R\longrightarrow0
\]
makes the right side of (41) vanish. An explicit example and its resulting rate are
\[
\boxed{
T_R=\delta_R^{-1/1122},\qquad
E\sup_{s\le T_R}|\ell_s-q_R(s)|^2
\le C\delta_R^{1/102}.
}
\tag{42}
\]
The same squared-error rate holds for \(\Lambda-q_R\). The exponents follow from \(51\cdot11=561\), since the large-\(T\) term in (41) is \(T^{11}\delta_R^{1/51}\).

Finally the exact finite sandwich (26) holds throughout each such interval. At the explicit choice (42), each of its two normalized posterior errors satisfies
\[
\boxed{
\sup_{s\le T_R}\frac{H_s-P_s}{V},\qquad
\sup_{s\le T_R}\frac{E|m_s-\widehat U_s|^2}{V}
\le C\delta_R^{1/204}.
}
\tag{43}
\]
The two quantities are bounded separately. Their rate is the square root of the squared-loss error in (42), because \(E\ell_s-q_R(s)\le E|\ell_s-q_R(s)|\). The positive cross-source correction is covered by applying this estimate to the sum source and then (28).

This section extends (22)--(28) to the stated explicit strength window; it does not give their all-strength convergence. No relation established here makes \(T_R\) comparable with \(a_R^{-1}\), so the window does not establish microscopic plane recovery, saturation of the cumulative loss, or a positive-contact lower-tail estimate.

## Schur residual and inverse-metric jump, 2026-10-08

This supplement preserves equations (1)--(43) and their proofs at commit \(63e6734\). It identifies the exact remaining Schur leakage and shows why the raw profile bracket cannot be made small after inverse-covariance weighting. It supplies no upper bound on the accumulated-loss tail.

Retain the original finite clock experiment, the fixed observing source \(w\ge0\), and the original normalizers \(V>0,a>0\). Put \(v_t=V_w(A_t)/V=1-\ell_t\). The covariance matrix of \(M_{w,A_t}/\sqrt V\) and the plane variables \((\sqrt a\,\sigma_z)_{z\in\Pi}\), with zero extension, is
\[
\mathcal C_t=
\begin{pmatrix}v_t&f_t^{\mathsf T}\\ f_t&K_t\end{pmatrix}\succeq0.
\]
Thus \(f_t\in\operatorname{Ran}K_t\), and the Schur residual is well defined:
\[
\boxed{
\beta_t=K_t^+f_t,\qquad
r_t=v_t-f_t^{\mathsf T}K_t^+f_t,\qquad
0\le r_t\le v_t\le1.
}
\tag{44}
\]
The Moore--Penrose inverse acts as zero on deleted coordinates. For a finite Ising graph with finite couplings, the covariance restricted to alive plane coordinates is strictly positive definite. Its range is therefore exactly that coordinate subspace. Empty plane covariance has zero inverse.

For one legal rooted query, use unprimed quantities before deletion and primed quantities afterward, and freeze \(\beta=K^+f\) before the query. In this supplement \(\Delta f=f'-f\), \(\Delta K=K'-K\), and \(\Delta v=v'-v\) are jump increments. Define the compensated innovation
\[
\zeta=f'-K'\beta=\Delta f-\Delta K\beta.
\]
It belongs to \(\operatorname{Ran}K'\), since both terms in its first expression do. Completing the square in the new covariance gives the exact identity
\[
\boxed{
r'-r=\Delta v-2\beta^{\mathsf T}\Delta f
+\beta^{\mathsf T}\Delta K\beta
-\zeta^{\mathsf T}(K')^+\zeta.
}
\tag{45}
\]
The inverse in the final term is the covariance **after** the query.

For the conditional mean of the first three terms, use the auxiliary signed observing source
\[
b_x=\frac{w_x}{\sqrt V}
-\sqrt a\,\beta_x\mathbf1_{\{x\in\Pi\}},
\]
restricted to the current graph. This is only an algebraic variance decomposition; the actual clearing experiment and its original source \(w\) are unchanged. Since \(K\beta=f\), this source has zero covariance with every alive plane spin:
\[
F_b(z)=F_w(z)/\sqrt V-\sqrt a\,(G_{\Pi\Pi}\beta)_z=0.
\]
The quadratic rooted identity (1) extends to signed observing sources by bilinearity. Therefore
\(E_{z,A}[V_b(A')-V_b(A)]=-F_b(z)^2=0\).
The variance change is exactly the first three terms in (45). Consequently, for every alive queried root \(z\),
\[
\boxed{
E_{z,A}(r-r')
=E_{z,A}\!\left[\zeta^{\mathsf T}(K')^+\zeta\right]\ge0.
}
\tag{46}
\]
Skipped arrivals contribute zero. Thus \(r_t\) is a nonnegative supermartingale. Summing its conditional decrements yields, for each finite horizon and then for the complete finite experiment,
\[
\boxed{
\begin{aligned}
r_0-E r_T
&=E\sum_{0<t\le T}\zeta_t^{\mathsf T}K_t^+\zeta_t,\\
E\ell_\infty-q_R(\infty)
&=E\sum_{t>0}\zeta_t^{\mathsf T}K_t^+\zeta_t,\qquad
q_R(\infty)=f_0^{\mathsf T}K_0^+f_0 .
\end{aligned}
}
\tag{47}
\]
Here \(\zeta_t=\Delta f_t-\Delta K_t\beta_{t-}\), and \(K_t\) denotes the post-jump matrix. All plane sites are removed by the last first-arrival time, so \(f_\infty=K_\infty=0\), \(r_\infty=v_\infty=1-\ell_\infty\). There are finitely many queries and finitely many possible induced remainders, so these inverse-weighted terms are integrable in the fixed finite graph. Equation (47) is an exact nonnegative leakage formula, not an upper estimate for that leakage.

The raw profile increment has a different inverse-metric behavior. If an alive root \(z\) is queried at time \(t\), then
\((K_{t-})_{zz}=a\), while the query removes \(z\) and hence \((\Delta f_t)_z=-(f_{t-})_z\). The vector \(\Delta f_t\) is supported on the old alive plane, so it lies in \(\operatorname{Ran}K_{t-}\). Weighted Cauchy--Schwarz gives
\[
\boxed{
(\Delta f_t)^{\mathsf T}K_{t-}^+\Delta f_t
\ge\frac{|(\Delta f_t)_z|^2}{(K_{t-})_{zz}}
=\frac{F_{A_{t-}}(z)^2}{V}.
}
\tag{48}
\]
This inverse is the covariance **before** the query. Conditional root rates are \(a\); therefore
\[
\boxed{
E\sum_{0<t\le T}(\Delta f_t)^{\mathsf T}K_{t-}^+\Delta f_t
\ge E\int_0^T\|f_t\|_2^2\,dt
=E\Lambda_T=E\ell_T.
}
\tag{49}
\]
The identity and inequality hold in every finite graph, without a spatial hypothesis. For the two-block sources of the inherited positive clearing certificate, the right side has a positive lower bound at each fixed positive strength on the selected critical scales, after the stipulated free-box exhaustion. Thus the raw inverse-metric bracket cannot vanish in that actual experiment, even though its unweighted counterpart in (32) does vanish on a small-defect branch.

Equation (49) does not bound the compensated quantity in (47). Its numerator is \(\Delta f\), whereas (47) has \(\Delta f-\Delta K K^+f\); its inverse is \(K_{t-}^+\), whereas (47) uses \(K_t^+\). Neither substitution is justified.

The signed source \(b\) also explains why the earlier coordinate bound does not directly control (47). The algebraic rooted identity remains
\[
E_{z,A}(\Delta F_b(y))^2
+E_{z,A}\!\left[
\bigl(V_b(A)-V_b(A')\bigr)\mathbf1_{\{y\in K_{\rm del}\}}
\right]
=G_A(y,z)\mathcal D_A(b,b,e_y,e_z),
\tag{50}
\]
where \(K_{\rm del}\) is the queried component. For signed \(b\), the variance difference in the second term need not be nonnegative. The step discarding it in the nonnegative-source proof of (6) is unavailable. Moreover, (47) weights the resulting vector with the random post-query inverse covariance. The established unweighted bracket bounds supply neither of these missing controls.

All identities above concern the original zero-field cleared graph and its actual rooted-current kernel. The critical lower-bound interpretation of (49) uses only the already retained ordered finite-box passage; no convergence of a random pseudoinverse is presumed. The supplement does not extend (41)--(43), bound \(\int_T^\infty\|f_t\|_2^2\,dt\), identify full-plane recovery, or prove non-Gaussianity. It records the exact compensated leakage and the actual-law obstruction to replacing its control by a small raw inverse-metric bracket.

## Adapted ridge and mean prediction gap, 2026-10-08

This supplement preserves equations (1)--(50) and their proofs at commit \(d0b5edf\). A ridge in the plane covariance gives a small compensated innovation estimate without a microscopic inverse-covariance factor. Letting that ridge depend on the remaining observation time gives an exact nonnegative representation of the finite-horizon mean loss gap. It improves the strength window for the posterior errors and, through a separate martingale estimate, for uniform mean-square approximation of the actual loss. The earlier quantitative bounds remain valid.

For \(\eta>0\), on the full zero-extended plane coordinate space, put
\[
Q_\eta=K+\eta I,\qquad
\beta_\eta=Q_\eta^{-1}f,\qquad
r_\eta=v-f^{\mathsf T}Q_\eta^{-1}f.
\]
Use the new-minus-old jump convention of (45), and freeze \(\beta_\eta\) before each rooted query. Quadratic completion gives
\[
\boxed{
\begin{aligned}
\zeta_\eta&=\Delta f-\Delta K\beta_\eta
            =f'-(K'+\eta I)\beta_\eta,\\
J_\eta&=\zeta_\eta^{\mathsf T}(K'+\eta I)^{-1}\zeta_\eta\ge0,\\
r'_\eta-r_\eta
&=\Delta v-2\beta_\eta^{\mathsf T}\Delta f
  +\beta_\eta^{\mathsf T}\Delta K\beta_\eta-J_\eta.
\end{aligned}}
\tag{51}
\]
On a newly deleted coordinate, \(\zeta_\eta=-\eta\beta_\eta\). Its contribution \(\eta|\beta_\eta|^2\) is included in \(J_\eta\); the ridge innovation is not set to zero there.

For a deterministic differentiable ridge \(\eta(t)>0\), equation (5) and \(f-K\beta_\eta=\eta\beta_\eta\) give
\[
\boxed{
\begin{aligned}
dr_{\eta(t)}
&=\bigl(\eta'(t)-\eta(t)^2\bigr)\|\beta_{\eta(t)}\|_2^2\,dt
 +dL_t-d\mathcal J_t,\\
L_t&=-\mathfrak m_t-2\int_0^t\beta_{\eta(s),s-}^{\mathsf T}dN_s
 +\int_0^t\beta_{\eta(s),s-}^{\mathsf T}d\mathsf M_s\,
                 \beta_{\eta(s),s-}.
\end{aligned}
}
\tag{52}
\]
where \(\mathcal J_t=\sum_{0<s\le t}J_{\eta(s),s}\), and all coefficients are evaluated before the jump. The linear part of the jump has conditional rate \(-\|f-K\beta_\eta\|_2^2\); the time derivative of the ridge contributes \(\eta'\|\beta_\eta\|_2^2\). These observations also derive (52) directly from the quadratic rooted identity. The signed auxiliary regression source changes no observing source or current law. In each finite graph the displayed martingales are integrable on a bounded interval whenever these coefficients are bounded.

First sharpen the positive-source trace comparison. Retain \(P\) and \(S_\varepsilon=M_s\) from the proof of (12). Their coefficients satisfy
\[
\|s\|_\infty\le\frac C{\varepsilon R\sqrt{V_p}},\qquad
\sum_xs_x\le\frac{CR^2}{\sqrt{V_p}}.
\]
Let \(u\) be the indicator of a fixed bulk box of side \(O(R)\) containing the support of \(S_\varepsilon\). The compact-response argument also gives
\(\sup_{x\in\operatorname{supp}u}\mathcal D(u,u,u,e_x)\le CD/R^3\).
Indeed, average common lattice translations of \(u,u,u,e_x\) over \(cR^3\) vectors. All translated copies of \(u\) and all translated points lie in one enlarged indicator \(U\). Translation invariance and fourth-tensor positivity bound \(cR^3\mathcal D(u,u,u,e_x)\) by \(\mathcal D(U,U,U,U)\). The positive fourth-root translation-cover bound, using a positive bump beneath the original nonzero source shape, bounds the latter by \(CD\). This is the same original-state argument as (8) and (15).

Positivity now improves the slab coefficient estimate to
\[
\mathcal D(S_\varepsilon,S_\varepsilon,S_\varepsilon,S_\varepsilon)
\le\|s\|_\infty^3\sum_xs_x\mathcal D(u,u,u,e_x)
\le\frac{CD}{\varepsilon^3R^4V_p^2}
\le C\delta_R\varepsilon^{-3}.
\]
For small \(\varepsilon\), set \(Y_\varepsilon=S_\varepsilon/\|S_\varepsilon\|_2\). The existing bound \(\|P-S_\varepsilon\|_2\le C\varepsilon^{1/4}\) gives \(\|S_\varepsilon\|_2\ge1/2\) and
\[
1-E[P Y_\varepsilon]
=\tfrac12\|P-Y_\varepsilon\|_2^2
\le2\|P-S_\varepsilon\|_2^2\le C\varepsilon^{1/2}.
\]
Apply the positive-source angle comparison [endpoint corrector, (25)](endpoint-schur-corrector.md#positive-source-angle), with \(Y_\varepsilon\) and \(P\) as its two unit-variance variables. It yields
\[
\boxed{
\delta_p\le C\left(\delta_R\varepsilon^{-3}+\varepsilon^{1/2}\right),
\qquad
\delta_p\le C\delta_R^{1/7}
\quad\text{at }\varepsilon=\delta_R^{2/7}.
}
\tag{53}
\]
The coefficient bound includes \(\varepsilon R<1\), as in the original trace proof. Constants absorb defects bounded away from zero. All comparisons in this paragraph use the same ordered free-box passage as (12); no translation invariance of a random remainder is assumed.

There is uniform smoothing on every actual remainder. Entrywise GKS gives \(0\le K_A\le K_0\), so the convolution majorant in (37) dominates every positive integer product of \(K_A\). A shell sum and five-fold Young inequality give
\[
\boxed{
\|k_R\|_{5/4}\le CR^{-2/5},\qquad
\|K_A^{5/2}\|_{2\to\infty}^2
=\max_y(K_A^5)_{yy}
\le\|k_R*k_R*k_R*k_R*k_R\|_\infty
\le C/R^2.
}
\tag{54}
\]
The fractional matrix power is defined by positive-semidefinite spectral calculus; no entrywise positivity of that fractional power is used. The onsite term is included in the same shell estimate. Block positivity from (44) implies
\(\|K^{1/2}\beta_\eta\|_2^2\le f^{\mathsf T}K^+f\le v\le1\).
Consequently \(\|K^3\beta_\eta\|_\infty\le C/R\). The exact resolvent expansion
\[
\beta_\eta=\eta^{-1}f-\eta^{-2}Kf+\eta^{-3}K^2f
                    -\eta^{-3}K^3\beta_\eta
\]
and the uniform row and profile bounds give
\[
\boxed{
\|\beta_\eta\|_\infty
\le\frac C R(\eta^{-1}+\eta^{-2}+\eta^{-3})
\le\frac C{R\eta^3}\quad(0<\eta\le1).
}
\tag{55}
\]
This bound holds pathwise on every remainder, with the original normalizers.

The jump domination underlying (35) also permits predictable coefficients. Indeed, if \(b_t\) is chosen from the state before the query and \(\|b_t\|_\infty\le B/R\), entrywise nonpositivity of \(\Delta K_t\) gives, at each jump,
\[
\boxed{
\|\Delta K_t b_t\|_2
\le (B/R)\|(-\Delta K_t)p\|_2
\le CB\|\Delta f_t^p\|_2,
\qquad p=\mathbf1_{\Pi_R}.
}
\tag{56}
\]
Here \(\Delta f_t^p=\Delta K_t p/\sqrt{aV_p}\) and \(aV_p\le CR^2\). Thus the statement is a pathwise inequality, independent of whether \(b_t\) is deterministic. For a fixed \(0<\eta\le1\), use (55), \((K_t+\eta I)^{-1}\preceq\eta^{-1}I\), (32)--(33), and the sharper trace comparison (53) to obtain
\[
\boxed{
E\sum_{t>0}J_{\eta,t}
\le C\left[
\eta^{-1}\delta_R^{1/6}
+\eta^{-7}\delta_R^{1/42}
\right].
}
\tag{57}
\]
For example, \(\eta=\delta_R^{1/588}\) makes this expected all-strength ridge energy \(O(\delta_R^{1/84})\). This controls the regularized innovation; it is not yet the unregularized quantity in (47).

For an exact finite-horizon identity, fix a deterministic \(T>0\) and choose
\(\eta(t)=(T-t)^{-1}\) on \(0\le t<T\). Then \(\eta'=\eta^2\), so the drift in (52) vanishes. At time zero,
\(r_{1/T,0}=1-f_0^{\mathsf T}(K_0+T^{-1}I)^{-1}f_0=1-q_R(T)\).
As \(t\uparrow T\), the subtracted quadratic form tends to zero, so \(r_{\eta(t),t}\to v_T\). There is almost surely no arrival exactly at deterministic \(T\). The finite graph has finitely many jumps, and the regression coefficients remain bounded, tending to zero at the endpoint. Taking expectations in (52) therefore gives
\[
\boxed{
E\ell_T-q_R(T)
=E\sum_{0<t<T}
\bigl(\Delta f_t-\Delta K_t\beta_{\eta(t),t-}\bigr)^{\mathsf T}
(K_t+(T-t)^{-1}I)^{-1}
\bigl(\Delta f_t-\Delta K_t\beta_{\eta(t),t-}\bigr)
\ge0.
}
\tag{58}
\]
The inverse is again evaluated after the query. This identity concerns the actual complete-component clearing process.

Write \(\tau=T-t\). Equation (55) bounds the predictable regression coefficient by \(C\tau(1+\tau)^2/R\), while the new ridge inverse has operator norm at most \(\tau\). Equations (56) and (58), followed by the finite-horizon brackets (10) and its plane version, yield
\[
\begin{aligned}
E\ell_T-q_R(T)
&\le 2T E Q_T^f+CT^3(1+T)^4E Q_T^{f^p}\\
&\le C\left[T^2\delta_R^{1/3}
             +T^4(1+T)^4\delta_p^{1/3}\right].
\end{aligned}
\]
Using the sharper trace comparison (53) and applying the same estimate at every \(s\le T\) proves
\[
\boxed{
0\le\sup_{0\le s\le T}\bigl(E\ell_s-q_R(s)\bigr)
\le C\left[T^2\delta_R^{1/3}
             +T^4(1+T)^4\delta_R^{1/21}\right].
}
\tag{59}
\]
The supremum is outside the expectation. Constants do not depend on \(T\). As elsewhere, the spatial estimates have the ordered finite-box interpretation: choose each finite deterministic \(T_R\) at fixed radius, take true free outer boxes first, and then let the selected radius grow along \(\delta_R\to0\). The finite identity (58) itself needs no critical or spatial hypothesis.

For \(T\ge1\), the large-horizon term in (59) is \(T^8\delta_R^{1/21}\). Hence the mean gap vanishes for \(T_R=o(\delta_R^{-1/168})\). An explicit rate is
\[
\boxed{
T_R=\delta_R^{-1/336},\qquad
\sup_{0\le s\le T_R}\bigl(E\ell_s-q_R(s)\bigr)
\le C\delta_R^{1/42}.
}
\tag{60}
\]
The exact prediction sandwich (26) now gives, separately,
\[
\boxed{
\sup_{0\le s\le T_R}\frac{H_s-P_s}{V}
\le C\delta_R^{1/42},\qquad
\sup_{0\le s\le T_R}\frac{E|m_s-\widehat U_s|^2}{V}
\le C\delta_R^{1/42}.
}
\tag{61}
\]
The corresponding positive cross-source correction follows by applying (59) to the sum source and using (28). These are direct mean-gap and posterior bounds. The following additional argument controls the actual random loss.

For each terminal horizon \(T\), let \(L_T^{[T]}\) denote the terminal value of the martingale (52) with the backward ridge \(\eta(t)=(T-t)^{-1}\), and let \(\mathcal J_T^{[T]}\) denote its accumulated nonnegative jump cost. Block positivity gives
\[
\|\beta_{1/\tau}\|_2^2\le\tau/4,
\]
by \(s/(s+\tau^{-1})^2\le\tau/4\). At a jump, the profile part of \(L^{[T]}\) is bounded using this Euclidean norm, and the matrix part satisfies
\[
|\beta^{\mathsf T}\Delta K\beta|^2
\le\|\beta\|_2^2\|\Delta K\beta\|_2^2
\le CT^3(1+T)^4\|\Delta f^p\|_2^2.
\]
Martingale isometry, with the square of the sum bounded by three times the sum of squares, therefore gives
\[
E|L_T^{[T]}|^2
\le C\left[E Q_T^\ell+T E Q_T^f
                  +T^3(1+T)^4E Q_T^{f^p}\right].
\]
Use the scalar head bound employed in (41), its all-strength improvement (36), and the profile brackets. Define
\[
\boxed{
\begin{aligned}
\varepsilon_T&=T^2\delta_R^{1/3}
                  +T^4(1+T)^4\delta_R^{1/21},\\
\Xi_T&=\min\{T\delta_R,\sqrt{\delta_R}\}+\varepsilon_T,\\
E|L_T^{[T]}|^2&\le C\Xi_T.
\end{aligned}}
\tag{62}
\]
No orthogonality between the three martingales in (52) is required.

The integrated identity (52) holds pathwise as
\(g_T:=\ell_T-q_R(T)=\mathcal J_T^{[T]}-L_T^{[T]}\).
Both \(\ell_T\) and \(q_R(T)\) lie in \([0,1]\), so \(g_T\le1\). Since \(\mathcal J_T^{[T]}\ge0\),
\[
g_T^2=g_T\mathcal J_T^{[T]}-g_TL_T^{[T]}
\le\mathcal J_T^{[T]}+\tfrac12g_T^2+\tfrac12|L_T^{[T]}|^2.
\]
Equations (59) and (62) imply the terminal estimate
\[
\boxed{
E|\ell_T-q_R(T)|^2
\le2E\mathcal J_T^{[T]}+E|L_T^{[T]}|^2
\le C\Xi_T.
}
\tag{63}
\]
The martingale is allowed to depend on the terminal horizon; no maximal inequality for that family is asserted.

For a uniform bound, use only monotonicity of \(\ell_t\) and the deterministic continuous function \(q_R(t)\). Since \(0\le q_R(T)\le1\), a grid in its values with mesh \(0<\gamma\le1\), including times zero and \(T\), has at most \(2+\gamma^{-1}\) deterministic times and changes \(q_R\) by at most \(\gamma\) between consecutive times. Flat portions cause no difficulty. On each interval, monotonicity bounds the absolute error by the larger endpoint absolute error plus \(\gamma\). Apply (63) at those deterministic times and use that \(\Xi_t\) increases with \(t\) to obtain
\[
E\sup_{0\le t\le T}|\ell_t-q_R(t)|^2
\le C\bigl(\Xi_T/\gamma+\gamma^2\bigr).
\]
Choose \(\gamma=\Xi_T^{1/3}\) when \(0<\Xi_T\le1\); when \(\Xi_T>1\), the loss error is bounded by one. Equation (36) then also controls its compensator:
\[
\boxed{
\begin{aligned}
E\sup_{0\le t\le T}|\ell_t-q_R(t)|^2
&\le C\Xi_T^{2/3},\\
E\sup_{0\le t\le T}|\Lambda_t-q_R(t)|^2
&\le C\left(\Xi_T^{2/3}+\sqrt{\delta_R}\right).
\end{aligned}}
\tag{64}
\]
These estimates use the same ordered finite-box passage as (59). Thus the actual loss and its compensator converge uniformly in mean square on every interval \(T_R=o(\delta_R^{-1/168})\). At the explicit choice in (60),
\[
\boxed{
E\sup_{0\le t\le\delta_R^{-1/336}}|\ell_t-q_R(t)|^2
+E\sup_{0\le t\le\delta_R^{-1/336}}|\Lambda_t-q_R(t)|^2
\le C\delta_R^{1/63}.
}
\tag{65}
\]
The posterior bounds retain the sharper rate \(\delta_R^{1/42}\) in (61), since they follow directly from the mean gap.

The unbounded-strength gap remains open. For fixed \(\eta\), (52) instead gives exactly
\[
E\ell_\infty-q_R(\infty)
=E\int_0^\infty\eta^2\|\beta_{\eta,t}\|_2^2\,dt
 +E\sum_{t>0}J_{\eta,t}
 -\left[q_R(\infty)-f_0^{\mathsf T}(K_0+\eta I)^{-1}f_0\right].
\]
Equation (57) controls the middle term. It does not control the difference between the integrated random ridge drift and the final deterministic bracketed term, uniformly in the selected radius. In particular, the backward ridge estimate grows with \(T\), and no estimate here permits \(T\to\infty\) uniformly. The supplement does not bound the full leakage (47), prove cumulative-loss saturation or full-plane recovery, or establish non-Gaussianity.

## Plane-source tail and vanishing ridge, 2026-10-08

This supplement preserves equations (1)--(65) at commit \(220b5e1\). It proves decay for a fixed plane-linear statistic under the actual clearing law, a stronger plane-profile and tested-noise tail, and a contact lower-tail bound under the original plane-source current law. These estimates also permit a ridge tending to zero over the entire time axis with small total innovation. They do not control the remaining bulk Schur leakage.

First work in any finite clock experiment. For a fixed deterministic real plane vector \(b\), write
\(y_b(t)=E[b^{\mathsf T}K_tb]\) and \(c_b=\|b\|_2^2\). Equation (5), matrix positivity, and Cauchy--Schwarz give
\[
y_b'(t)=-E\|K_tb\|_2^2\le-y_b(t)^2/c_b.
\]
For \(b=0\) everything is zero. Otherwise integration, followed by the eventual removal of every plane vertex, gives the exact finite-graph bounds
\[
\boxed{
y_b(T)\le\frac{c_b y_b(0)}{c_b+T y_b(0)}\le\frac{c_b}{T},
\qquad
E\int_T^\infty\|K_tb\|_2^2\,dt=y_b(T)\le\frac{c_b}{T}
\quad(T>0).
}
\tag{66}
\]
No pathwise covariance order or sign condition on \(b\) is needed. The complete-plane reconstruction cost in [plane erasure, (33)--(37)](plane-erasure-prediction.md#complete-plane-linear-recovery-2026-10-08) supplies finite regression approximants whose normalized coefficients have \(c_b\le C\). Thus (66) applies uniformly to each such fixed approximant in a finite experiment whose queried plane patch contains its support. It does not assert a complete-plane clock limit, uniform localization of those supports, or a coefficient bound for regression on a random remainder.

For the observing source \(p=\mathbf1_{\Pi_R}\), put
\[
h_p=p/\sqrt{aV_p},\qquad
c_p=\|h_p\|_2^2=|\Pi_R|/(aV_p),\qquad
y_p(t)=E[V_p(A_t)]/V_p=E[h_p^{\mathsf T}K_th_p].
\]
Here \(y_p(0)=1\), \(c_p\asymp1\) on the selected scales, and \(K_th_p=f_t^p\). The profile \(f_t^p\) decreases coordinatewise. Its expected squared norm \(d_p(t)\) is therefore decreasing, and
\[
d_p(t)\le\frac2t\int_{t/2}^t d_p(s)\,ds
=\frac2t\bigl(y_p(t/2)-y_p(t)\bigr)
\le\frac{4c_p}{t^2}.
\]
Combine this with its bounded initial norm. The coordinatewise squared-jump tail inequality from (31) then proves
\[
\boxed{
y_p(t)\le\frac{c_p}{c_p+t}\le\frac C{1+t},\qquad
E\|f_t^p\|_2^2
+E\sum_{s>t}\|\Delta f_s^p\|_2^2
\le\frac C{(1+t)^2}.
}
\tag{67}
\]
The same pathwise domination (56) applies to every predictable vector process \(b_t\) satisfying \(\|b_t\|_\infty\le B/R\). Isometry and Doob consequently give the tested matrix-noise tail
\[
\boxed{
E\sup_{t\ge T}\left\|\int_T^t d\mathsf M_s\,b_s\right\|_2^2
\le\frac{CB^2}{(1+T)^2}.
}
\tag{68}
\]
This is a bound for the stated tested stochastic integral, not the full matrix bracket.

The variance bound has an exact current-contact interpretation. More generally, let \(g\ge0\) be any nonzero source supported on the finite queried set \(\Pi\), and let \(V_g=C_H(g,g)>0\). Define its original current law by
\[
Q_g=\sum_{x,y\in\Pi}\frac{g_xg_yG_H(x,y)}{V_g}\,P_H^{xy,0},
\qquad
M_\Pi=|C_x\cap\Pi|,
\qquad
c_g=\frac{\sum_xg_x^2}{aV_g}.
\]
Zero-weight pairs are omitted. When \(x=y\), the parity source set is empty, both currents are sourceless, and \(x\) remains the marked root whose component is counted. Thus \(M_\Pi\ge1\) under this law. The [clearing identity, (1)--(3)](plane-vacuum-clearing.md#finite-clearing-identity), including the diagonal component-avoidance identity, and (66) yield
\[
\boxed{
\begin{aligned}
E_{Q_g}e^{-taM_\Pi}
&=\frac{E[V_g(A_t)]}{V_g}
\le\frac{c_g}{c_g+t},\\
Q_g(aM_\Pi\le\varepsilon)
&\le\frac{e c_g\varepsilon}{1+c_g\varepsilon},\\
E_{Q_g}(aM_\Pi)^{-r}
&\le\Gamma(1-r)c_g^r\qquad(0<r<1).
\end{aligned}}
\tag{69}
\]
The second line uses \(t=\varepsilon^{-1}\). For the third, integrate the first against \(t^{r-1}/\Gamma(r)\) on \((0,\infty)\); Tonelli and the beta integral apply to these nonnegative integrands. For \(g=p\) on the selected plane patch, \(c_g\asymp1\), so the lower-tail bound is \(C\varepsilon\), uniformly in the selected radius, and every displayed fractional reciprocal moment is uniformly bounded. No small-defect assumption is needed. The endpoint \(r=1\) is not included. This is the plane-source ordered-pair law, not a single-root vacuum law, a bulk-source law, or a law biased by bulk contacts.

For the moving ridge, a time-weighted bracket observation is useful. Let \(Q\) be a nonnegative jump sum with total expectation \(A\), no jump at zero, and
\(E Q_{(t,\infty)}\le\min\{A,B(1+t)^{-\nu}\}\), where \(B\ge A\). For \(0<\rho<\nu\), Tonelli and splitting at \(1+t=(B/A)^{1/\nu}\) give
\[
\boxed{
E\sum_{t>0}(1+t)^\rho\Delta Q_t
=A+\rho\int_0^\infty(1+s)^{\rho-1}E Q_{(s,\infty)}\,ds
\le\frac{\nu}{\nu-\rho}B^{\rho/\nu}A^{1-\rho/\nu}.
}
\tag{70}
\]
The zero-total case is immediate. For the bulk profile, (31) supplies \(\nu=1\); its bounded initial norm covers small times. Equation (67) supplies \(\nu=2\) for the plane profile. Their total expectations satisfy
\(A_f=E Q_\infty^f\le C\delta_R^{1/6}\) and
\(A_p=E Q_\infty^{f^p}\le C\delta_R^{1/42}\), by (32), (33), and (53).

Choose \(0<\eta_0\le1\), \(0<\alpha<2/7\), and
\(\eta(t)=\eta_0(1+t)^{-\alpha}\). The ridge innovation \(J_{\eta(t),t}\) is exactly (51), with its coefficient chosen before the query. Equations (55)--(56) give at each jump
\[
J_{\eta(t),t}
\le C\left[\eta(t)^{-1}\|\Delta f_t\|_2^2
             +\eta(t)^{-7}\|\Delta f_t^p\|_2^2\right].
\]
Apply (70) with \((\rho,\nu)=(\alpha,1)\) and \((7\alpha,2)\) to obtain
\[
\boxed{
E\sum_{t>0}J_{\eta(t),t}
\le C_\alpha\left[
\eta_0^{-1}A_f^{1-\alpha}
+\eta_0^{-7}A_p^{1-7\alpha/2}
\right].
}
\tag{71}
\]
In particular, on the vanishing-defect branch,
\[
\boxed{
\eta(t)=\delta_R^{1/1176}(1+t)^{-1/7},\qquad
\eta(t)\longrightarrow0\quad(t\to\infty),\qquad
E\sum_{t>0}J_{\eta(t),t}\le C\delta_R^{1/168}.
}
\tag{72}
\]
The bulk contribution has exponent \(1/7-1/1176=167/1176\); the plane contribution has exponent \(1/84-7/1176=1/168\).

The ridge can therefore vanish over the whole finite experiment without a large total innovation. Its drift still matters. Taking expectations in (52), and then using eventual removal of the finite plane, gives
\[
\boxed{
E\ell_\infty-f_0^{\mathsf T}(K_0+\eta_0I)^{-1}f_0
=E\int_0^\infty
 \bigl(\eta(t)^2-\eta'(t)\bigr)\|\beta_{\eta(t),t}\|_2^2\,dt
 +E\sum_{t>0}J_{\eta(t),t}.
}
\tag{73}
\]
Both terms on the right are nonnegative for this decreasing ridge. Finite-time identities and monotone convergence justify the expectation identity; no claim of a global \(L^2\) bound for its scalar martingale is needed. Equation (72) controls only the second term. Subtracting the original regularization bias \(q_R(\infty)-f_0^{\mathsf T}(K_0+\eta_0I)^{-1}f_0\) leaves the unregularized leakage (47), and no bound here controls the resulting drift difference.

The clearing process throughout uses the same original double-vacuum record and clocks; (69) relates it to the explicitly stated sourced current law. The selected-scale bounds retain the ordered free-box passage at fixed radius, with \(a=a_R\) fixed.

For clarity, that passage in (69) covers plane endpoints and diagonal roots. The [free-graph current screen, (7)--(10)](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen) explicitly permits arbitrary marked \(x,y\) in the localization cube, including \(x=y\). For its six external-face reflections \(\theta_j\), it gives
\[
G_H(x,y)P_H^{xy,0}(C_x\not\subset\Lambda_L)
\le2\sum_{j=1}^6G(x-\theta_jy).
\]
At fixed \(R,x,y\), the denominator converges to \(G(x-y)>0\), or equals one for the diagonal pair. The image correlations tend to zero as \(L\to\infty\), by the retained infrared bound. The finite current-count convergence in [plane clearing, (33)](plane-vacuum-clearing.md#whole-plane-contact-localization) applies also to the empty source set. Local current convergence and this uniform escape bound therefore pass complete closed records, and hence the finite contact law, for every pair used in \(Q_g\). This argument needs no opposite-block endpoint estimate or escape rate uniform in \(R\). At fixed radius, \(1\le M_\Pi\le|\Pi|\), so its negative moments also pass without an additional uniform-integrability assumption.

No infinite-plane clock process or uniform localization of complete-plane regression coefficients is asserted. In particular, (67)--(69) concern a plane observing source. Their transfer to the original bulk source would require an additional argument. They do not supply a bulk positive-contact lower tail, an integrable bulk-profile tail, full boundary recovery, or non-Gaussianity.

## Mixed bulk-plane source contact, 2026-10-08

The plane-source estimate also controls the original current law with one source drawn from the bulk and the other from the queried plane. This corollary preserves (1)--(73) at commit \(713d2ff\). It requires no small fourth defect. Its source averaging is essential for the uniform selected-scale statement below.

First keep the finite graph and clock of (66). Let \(u,g\ge0\) be deterministic nonzero sources, with \(g\) supported on the finite queried set \(\Pi\), and suppose \(C_{ug}:=C_H(u,g)>0\). Write \(V_u=C_H(u,u)\), \(V_g=C_H(g,g)\), and
\[
Q_{u,g}=\sum_{x,y}\frac{u_xg_yG_H(x,y)}{C_{ug}}P_H^{xy,0},
\qquad
A_{ug}=\frac{\sqrt{V_uV_g}}{C_{ug}}\ge1,
\qquad c_g=\frac{\sum_yg_y^2}{aV_g}.
\]
Only pairs of positive weight are included. Diagonal pairs retain the sourceless marked-root convention from (69). Let \(X=a|C_x\cap\Pi|\). Since the second marked endpoint belongs to \(\Pi\), \(X\ge a>0\), including for diagonal pairs.

The same clearing identity gives \(E_{Q_{u,g}}e^{-tX}=E C_{A_t}(u,g)/C_{ug}\). In every remaining graph, covariance Cauchy--Schwarz and GKS yield
\[
0\le C_{A_t}(u,g)\le\sqrt{V_u(A_t)V_g(A_t)}
\le\sqrt{V_uV_g(A_t)}.
\]
The last inequality uses \(u\ge0\) and restriction of its unchanged coefficients. Jensen and the plane variance bound in (69) therefore prove
\[
\boxed{
\begin{aligned}
E_{Q_{u,g}}e^{-tX}
&\le\min\!\left\{1,A_{ug}\sqrt{\frac{c_g}{c_g+t}}\right\},\\
Q_{u,g}(X\le\varepsilon)
&\le\min\!\left\{1,e A_{ug}\sqrt{\frac{c_g\varepsilon}{1+c_g\varepsilon}}\right\},\\
E_{Q_{u,g}}X^{-r}
&\le A_{ug}c_g^r\frac{\Gamma(1/2-r)}{\sqrt\pi},
\qquad 0<r<\tfrac12.
\end{aligned}}
\tag{74}
\]
The second line takes \(t=\varepsilon^{-1}\). For the third, integrate the first bound without its minimum against \(t^{r-1}/\Gamma(r)\); after \(t=c_gs\), the integral is the beta integral \(B(r,1/2-r)\). Neither the endpoint \(r=1/2\) nor any reciprocal moment of a bulk-bulk component is asserted.

For a uniform actual-critical example, use the selected radii, \(h=h_R\), \(a=a_R=(R+1)/\chi_R\), the plane \(\Pi_R\), and the positive block \(A_R^+\) in [plane clearing, (5)--(7)](plane-vacuum-clearing.md#actual-critical-contact-input). Take \(g=\mathbf1_{\Pi_R}\), and either \(u=\mathbf1_{A_R^+}\), or \(u_x=f(x/R)\) for one fixed nonzero nonnegative smooth function compactly supported in the interior of \(3e_1+[-1,1]^3\). Then
\[
\boxed{
V_u\asymp R^6h,\qquad V_g\asymp R^4h,
\qquad C_{ug}\asymp R^5h,
\qquad A_{ug}\le C_f,\qquad c_g\asymp1.
}
\tag{75}
\]
Here are the spatial details needed for the mixed normalizer. The selected construction has \(n\ge16R\), \(h=G(ne_1)\), and its past-scale envelope on distances at most \(n\). For \(x\in A_R^+\), \(y\in\Pi_R\), one has \(|x-y|_1\le8R\). MMS and axial monotonicity give \(G(x-y)\ge G(|x-y|_1e_1)\ge h\). Summing over the positive mass of \(u\) and the plane gives \(C_{ug}\ge c_f R^5h\). The three-dimensional shell sum of the selected envelope gives \(\sup_{y\in\Pi_R}\sum_xu_xG(x-y)\le C_fR^3h\), and hence the reverse bound. The same three-dimensional sum and the corresponding lower bound for pairs in the source block prove the stated \(V_u\) comparison; the two-dimensional shell sum, including the onsite term, proves the \(V_g\) comparison already used in (67). Finally \(a_R\asymp(R^2h)^{-1}\) proves the claim about \(c_g\). A fixed smooth source has a positive lower bound on a fixed subbox, so its total coefficient mass is comparable to \(R^3\), giving the lower comparisons for all sufficiently large selected radii.

At each fixed \(R\), all source sums are finite. Their free-box covariances converge to the quantities in (75), so the comparisons hold uniformly on a sufficiently late tail of containing free boxes. The arbitrary-endpoint screen and complete-record passage proved after (73) apply to these mixed endpoint pairs as well. They pass (74), with the original infinite-state value \(a_R\) kept fixed. In particular, under the original infinite-volume mixed law,
\[
\boxed{
Q_{u,g}(a_RM_{\Pi_R}\le\varepsilon)\le C_f\sqrt\varepsilon,
\qquad
\sup_R E_{Q_{u,g}}(a_RM_{\Pi_R})^{-r}\le C_{f,r}
\quad(0<r<\tfrac12).
}
\tag{76}
\]
The supremum is over the sufficiently large selected radii. This excludes a zero atom in any weak limit of these mixed contact laws. It does not give a uniform estimate for a prescribed individual bulk endpoint: replacing \(u\) by a point source can make \(A_{ug}\) diverge.

The law in (76) retains one actual plane endpoint. It is distinct from the opposite-bulk-source law, its first-crossing law, and its contact-size-biased law. For the latter law \(dQ^*/dQ=X/E_QX\), the existing \(E_QX\asymp1\) already gives \(Q^*(X\le\varepsilon)\le C\varepsilon\). More precisely,
\[
E_{Q^*}X^{-1}=\frac{Q(X>0)}{E_QX}\le C,
\qquad
E_{Q^*}[X^{-1}\mathbf1_{\{X\le\varepsilon\}}]
=\frac{Q(0<X\le\varepsilon)}{E_QX}.
\]
Bounded first reciprocal moments are therefore automatic. Uniform integrability of \(X^{-1}\) under \(Q^*\) is the missing estimate for the small-positive bulk contact tail; the separate mass \(Q(X=0)\) must also be controlled before excluding a limiting zero atom. The mixed-source theorem extends the class of original source laws with a proved contact lower tail, while leaving the component-likelihood and unregularized bulk-leakage gaps open.

## Plane-source contact at every radius, 2026-10-08

The plane-source part of (69) does not in fact require selected radii. In the original infinite-volume critical free state, fix any integer \(R\ge1\), retain
\[
\Pi_R=\{0\}\times[-R,R]^2,\qquad
p_R=\mathbf1_{\Pi_R},\qquad
\chi_R=\sum_{|z|_\infty\le R}G(z),\qquad
a_R=\frac{R+1}{\chi_R},
\]
and let \(V_{p_R}=E M_{p_R}^2\). Lattice intersections are understood in these sets. Let \(W_R=\sum_{x\in[-R,R]^3}\sigma_x\) and \(P_{R,n}=\sum_{z\in\Pi_R}\sigma_{z+ne_1}\). Exact counting of overlapping cubes, followed by positivity of \(G\), gives
\[
E W_R^2
=\sum_z\prod_{j=1}^3(2R+1-|z_j|)_+\,G(z)
\ge(R+1)^3\chi_R.
\]
On the other hand, \(W_R=\sum_{n=-R}^RP_{R,n}\). Translation invariance and the ordinary \(L^2\) triangle inequality give \(E W_R^2\le(2R+1)^2V_{p_R}\). Consequently
\[
\boxed{
V_{p_R}\ge\frac{(R+1)^3}{(2R+1)^2}\chi_R,
\qquad
c_{p_R}:=\frac{|\Pi_R|}{a_RV_{p_R}}
\le\left(\frac{2R+1}{R+1}\right)^4\le16.
}
\tag{77}
\]
No correlation power, field limit, fourth defect, or selected-scale envelope enters this estimate.

Apply (69) with the original plane-source ordered-pair law \(Q_{p_R}\), including its marked diagonal sector, and write \(X_R=a_RM_{\Pi_R}\). For every integer \(R\ge1\), \(t\ge0\), and \(\varepsilon>0\),
\[
\boxed{
E_{Q_{p_R}}e^{-tX_R}\le\frac{16}{16+t},\qquad
Q_{p_R}(X_R\le\varepsilon)\le\frac{16e\varepsilon}{1+16\varepsilon},
\qquad
E_{Q_{p_R}}X_R^{-r}\le16^r\Gamma(1-r)
\quad(0<r<1).
}
\tag{78}
\]
For the finite-to-infinite passage, fix \(R\) and \(a_R\) first. The finite-box constant \(|\Pi_R|/(a_RV_{p_R,H})\) converges to \(c_{p_R}\); translation invariance is used only for the original infinite-state proof of (77). The arbitrary-endpoint screen and closed-component convergence after (73) pass the finite bounds and the contact law, including diagonal roots. Thus the constant in (78) is 16, with no need for a finite-box translation-invariance assertion. The uniform lower tail excludes a zero atom in any weak probability limit of these plane-source contact laws along arbitrary radii. No tightness or upper-moment assertion is needed for that implication.

There is also a sharper patch dependence for the bulk-transfer criterion. For integers \(S\ge R\ge1\), use the larger plane source \(p_S\) and queried patch \(\Pi_S\), but retain the original clock normalization \(a_R\). The same comparison gives
\[
\boxed{
c_{R,S}:=\frac{|\Pi_S|}{a_RV_{p_S}}
\le16\frac{a_S}{a_R}
=16\frac{S+1}{R+1}\frac{\chi_R}{\chi_S}
\le16\frac{S+1}{R+1}.
}
\tag{79}
\]
Here \(\chi_S\ge\chi_R\) follows from positivity. In particular, if \(S=\lceil LR\rceil\) with \(L\ge1\), then \(c_{R,S}\le16L+16\le32L\). In [component likelihood, (57)--(59)](plane-vacuum-clearing.md#plane-source-likelihood-and-bulk-contact-transfer), the plane lower-tail contribution at this larger patch can therefore be bounded by \(C L B\varepsilon\) after the likelihood cutoff \(B\), improving the earlier \(C L^2B\varepsilon\). The bulk localization error and the unproved likelihood uniform-integrability condition retain their existing selected-scale scope.

Equations (77)--(79) strengthen only the plane-source contact estimate and its patch constant. They do not remove the selected-scale covariance comparison in the mixed theorem (75), bound the plane profile at time zero, give reciprocal moment order one, or transfer the tail to an opposite-bulk-source law.
