# Variation of plane-vacuum clearing

Date: 2026-10-07. The original independent-mark, double-vacuum clearing experiment has expected squared-jump sum \(O(\lambda\delta_R)\) on the selected critical scales, where \(\delta_R\) is the fourth defect of the original positive bulk source. Its cumulative variance loss is close to its own predictable clock in this bound. The clock remains random. A fixed positive mean surviving-pair covariance loss persists, while no bounded collection of its additive jump contributions carries that loss on a branch with \(\delta_R\to0\).

The input is the coefficientwise annealed mixed-quartic contraction in [annealed deletion, (8a)](annealed-defect-deletion.md#exact-annealed-exchange), together with [plane-vacuum clearing](plane-vacuum-clearing.md), including its selected-scale estimate (27). The [independent review](plane-clearing-variation-review.md) records the proof audit. No transfer to the distinct fixed-source augmented deletion history is claimed.

## One rooted query

Let \(H\) be a finite free zero-field Ising ferromagnet with finite nonnegative couplings. Fix a nonzero nonnegative observing source \(w\), always restricted without retuning on an induced remainder \(A\). Write
\[
M_{w,A}=\sum_{x\in A}w_x\sigma_x,\qquad
V_w(A)=E_A M_{w,A}^2,\qquad
D_w(A)=-\kappa_{4,A}(M_{w,A}),
\]
\[
F_A(z)=E_A[M_{w,A}\sigma_z],\qquad
U_A(z)=-\kappa_{4,A}(M_{w,A},M_{w,A},M_{w,A},\sigma_z),
\tag{1}
\]
with zero values when \(z\notin A\). All four observing coefficients in \(U_A(z)\) are nonnegative; the fourth-tensor inequality gives \(U_A(z)\ge0\).

For \(z\in A\), let \(P_{z,A}=Q_{e_z,A}\) delete the component \(K\) of \(z\) in two independent full sourceless currents on \(A\). The repeated pair \((z,z)\) remains marked. This law has deletion-source variance one even when the observing source \(w|_A\) is extinct. Put \(\Delta V=V_w(A)-V_w(A\setminus K)\). The singleton clearing identity and a mixed replica coefficient give
\[
\boxed{
E_{P_{z,A}}\Delta V=F_A(z)^2,\qquad
E_{P_{z,A}}D_w(A\setminus K)
=D_w(A)+6E_{P_{z,A}}(\Delta V)^2-4F_A(z)U_A(z).
}
\tag{2}
\]

For the second identity, put \(f(t)=E_Ae^{tM_{w,A}}\) and \(b_z(t)=E_A[\sigma_z e^{tM_{w,A}}]\). The inherited replica identity with deletion source \(e_z\) and observing field \(tw\) reads
\[
E_{P_{z,A}}f_{A\setminus K}(t)^2=f(t)^2-b_z(t)^2.
\]
Its quadratic coefficient gives the first identity in (2). Its fourth-order coefficient, using
\(E_A[\sigma_zM_{w,A}^3]=3V_w(A)F_A(z)-U_A(z)\),
gives the second identity. The annealed contraction for the separate observing source \(w\) therefore implies
\[
\boxed{
E_{P_{z,A}}(\Delta V)^2\le\frac23F_A(z)U_A(z).
}
\tag{3}
\]
There is no division by the changing observing variance in (2)--(3); both sides vanish if that source is extinct.

## One current record and its clock

Fix a finite nonempty set \(\Pi\subset H\) and a rate \(a>0\). Sample one pair of independent sourceless currents on \(H\). Independently give each \(z\in\Pi\) a first-arrival clock \(T_z\sim\operatorname{Exp}(a)\). At time \(t\), clear every component of that same current pair meeting
\(B_t=\{z:T_z\le t\}\).
Equivalently, at a clock arrival clear the root's complete current component if it survives; otherwise skip that arrival. Denote the remaining graph by \(A_t\). There are at most \(|\Pi|\) arrivals and at most that many nontrivial deletions.

The filtration reveals arrivals as they occur and the complete internal current records of cleared components. It does not reveal future clock times or the currents on the remaining graph. Complete-component factorization leaves two fresh independent sourceless currents on \(A_t\), with all crossing occupations zero. Every surviving plane vertex has an unexpired clock, since an earlier arrival there would have removed it. Memorylessness therefore gives rate \(a\) for each \(z\in A_{t-}\cap\Pi\), with conditional deletion kernel \(P_{z,A_{t-}}\). Skipped arrivals do not change this kernel or the surviving clock rates.

Use the original normalizers
\[
V=V_w(H)>0,\qquad D=D_w(H),\qquad \delta=D/(2V^2).
\]
Define the loss, its predictable clock, its martingale, and its squared-jump sum by
\[
\ell_t=1-\frac{V_w(A_t)}V,\qquad
\Lambda_t=\frac aV\int_0^t\sum_{z\in A_{s-}\cap\Pi}F_{A_{s-}}(z)^2\,ds,
\qquad
\mathcal M_t=\ell_t-\Lambda_t,
\]
\[
\mathcal Q_\lambda=\sum_{0<t\le\lambda}(\Delta\ell_t)^2.
\tag{4}
\]
The first identity in (2) makes \(\Lambda_t\) the compensator of \(\ell_t\). In a finite graph it is bounded on each finite time interval, so \(\mathcal M_t\) is square integrable. Its jumps equal those of \(\ell_t\), because \(\Lambda_t\) is continuous.

For each fixed \(y\in H\), the stronger mixed annealed contraction (8a), applied with observing sources \(w,w,w,e_y\), gives
\[
\boxed{E\,U_{A_t}(y)\le U_H(y).}
\tag{5}
\]
Indeed \(U_{A_t}(y)\) is a nonnegative supermartingale along the revealed queries. A random next root is a mixture of the legal conditional rooted kernels; if \(y\) is removed, this observable becomes zero. The same argument applies after any history and at every time. This uses the positive mixed-current activity directly, rather than extracting coefficientwise inequalities from a diagonal polynomial comparison.

## Finite variation bound

**Theorem.** For every finite horizon \(\lambda\ge0\), set
\[
B_\lambda=\frac{2a\lambda}{3V^2}
                 \sum_{z\in\Pi}F_H(z)U_H(z).
\]
Then
\[
\boxed{
E\mathcal Q_\lambda=E\mathcal M_\lambda^2
\le \min\{1,B_\lambda\}.
}
\tag{6}
\]
For each \(\varepsilon>0\), the following two bounds hold separately:
\[
\boxed{
P\!\left(\sup_{t\le\lambda}|\mathcal M_t|\ge\varepsilon\right),
\quad
P\!\left(\max_{0<t\le\lambda}\Delta\ell_t\ge\varepsilon\right)
\le\min\{1,B_\lambda/\varepsilon^2\}.
}
\tag{7}
\]
An empty jump maximum is zero. Also \(E\sup_{t\le\lambda}|\mathcal M_t|^2\le4\min\{1,B_\lambda\}\).

To prove (6), the conditional rate formula and (3) give
\[
\begin{aligned}
E\mathcal Q_\lambda
&\le\frac{2a}{3V^2}\int_0^\lambda
       \sum_{z\in\Pi}E[F_{A_{t-}}(z)U_{A_{t-}}(z)]\,dt\\
&\le\frac{2a}{3V^2}\int_0^\lambda
       \sum_{z\in\Pi}F_H(z)E U_{A_{t-}}(z)\,dt
\le B_\lambda.
\end{aligned}
\tag{8}
\]
The middle step is ordinary GKS, \(0\le F_A(z)\le F_H(z)\), followed by nonnegativity of \(U_A(z)\); the final step is (5). No pathwise monotonicity of \(U_A(z)\) is used. The continuous-time martingale identity gives
\(E\mathcal M_\lambda^2=E[\mathcal M]_\lambda=E\mathcal Q_\lambda\).
Pathwise, \(\mathcal Q_\lambda\le\ell_\lambda^2\le1\), proving the cap in (6). The probability maximal inequality for the submartingale \(\mathcal M_t^2\), and Markov's inequality for \(\mathcal Q_\lambda\), give (7). The last assertion is Doob's factor-four mean-square inequality. The two events in (7) are not assigned a common union bound with the same constant.

There is a direct postselection consequence. List the nonzero jumps through time \(\lambda\) as \(J_i=\Delta\ell_{t_i}\). For any random real coefficients \(c_i\), even chosen after seeing the whole history, with \(\sum_i c_i^2\le m\) pathwise,
\[
\boxed{
E\left|\sum_i c_iJ_i\right|
\le\sqrt{m\,E\mathcal Q_\lambda}
\le\sqrt{m\min\{1,B_\lambda\}}.
}
\tag{9}
\]
This is pathwise Cauchy--Schwarz followed by Jensen. Choosing \(c_i\) to be indicators covers any postselected collection of at most \(m\) jumps. The bound concerns their additive contributions in the actual clearing history. It does not identify those contributions with the variance loss from deleting their component union afresh without the preceding holes.

## Selected critical scale

Take the original critical free state, the selected radii \(R\), and either the block source or the fixed pair of positive smooth sources in [plane clearing](plane-vacuum-clearing.md#cumulative-component-query-and-bulk-source). Use its plane \(\Pi_R\), \(a_R=(R+1)/\chi_R\), and the unnormalized bulk source \(w_R=w_R^++w_R^-\). A common source normalization leaves every ratio below unchanged.

The joint-response estimate (27) of that note is
\[
\frac1{V_R^2}\sum_{z\in\Pi_R}F_R(z)U_R(z)
\le C\delta_R\frac{\chi_R}{R+1}.
\]
It uses the compact-source spatial bound on the original mixed quartic response, including its smooth-envelope and positive-bump comparison for block indicators. Therefore (6)--(9) give the strength-dependent bound
\[
\boxed{B_{\lambda,R}\le C\lambda\delta_R.}
\tag{10}
\]
In particular, at every fixed \(\lambda<\infty\), a branch with \(\delta_R\to0\) has a vanishing squared-jump sum, a vanishing largest original-variance jump in probability, and a vanishing compensated martingale uniformly through that strength. Equation (9) is \(O(\sqrt{\lambda m\delta_R})\), so any at-most-\(m_R\) selection of additive jump contributions has vanishing mean when \(m_R\delta_R\to0\).

These statements concern the actual mark-strength time in one vacuum clearing record. The predictable process \(\Lambda_t\) remains random; (10) does not prove concentration of \(\ell_t\) around a deterministic mean, a deterministic clock speed, or a bound for the fixed bulk-source deletion chain.

For the precise limit order, first fix \(R\) and \(\lambda\), use the original deterministic \(a_R\), and perform the finite experiment in true free outer boxes \(H\). The finite theorem uses \(V_{R,H}\), \(D_{R,H}\), \(F_{R,H}\), and \(U_{R,H}\), all at the original graph of that experiment. Their finitely many source and plane moments converge as \(H\uparrow\mathbb Z^3\), with \(V_R,D_R>0\). Thus
\[
\boxed{
\limsup_{H\uparrow\mathbb Z^3}E\mathcal Q_{\lambda,H}
=\limsup_{H\uparrow\mathbb Z^3}E\mathcal M_{\lambda,H}^2
\le C\lambda\delta_R,
}
\tag{11}
\]
and the same finite-box limit-superior formulations hold for (7), (9), and the maximal mean-square bound. Only afterward let the selected radius grow. There is no uniform exhaustion rate in \(R\), and no infinite adaptive history is required. This retains the same finite-clock experiment that, at terminal time \(\lambda\), has independent mark probability \(1-e^{-\lambda a_R}\).

## Surviving-pair covariance loss

The positive mean clearing loss is mainly carried by pairs whose two source sites survive. For a realized cleared union \(S\) and \(A=H\setminus S\), decompose its normalized loss as
\[
\ell(S)=j(S)+c(S),
\]
\[
j(S)=\frac1V\left[
\sum_{x,y\in S}w_xw_yG_H(x,y)
+2\sum_{x\in S,\,y\in A}w_xw_yG_H(x,y)\right],
\quad
c(S)=\frac1V\sum_{x,y\in A}w_xw_y[G_H(x,y)-G_A(x,y)].
\tag{12}
\]
Both terms are nonnegative, and \(j(S)\le(2/V)\sum_{x\in S}w_xF_H(x)\). Let \(h_R=h_j\) at the selected radius \(R=R_j\). SQ15 bounds \(G(x,z)\le Ch_R\) uniformly over each bulk source support and \(z\in\Pi_R\). The exact double-vacuum connectivity identity gives
\[
\begin{aligned}
P(x\in S(B_\lambda))
&=E_H^{0,0}\!\left[1-e^{-\lambda a_R|C_x\cap\Pi_R|}\right]\\
&\le\lambda a_R\sum_{z\in\Pi_R}G_H(x,z)^2
\le C\lambda h_R.
\end{aligned}
\tag{13}
\]
The final bound holds in every containing free box by covariance domination and \(a_R\asymp (R^2h_R)^{-1}\). Consequently \(E j(S(B_\lambda))\le C\lambda h_R\).

The companion clearing theorem gives \(E\ell(S(B_\lambda))\ge\kappa_f\delta_\lambda\) in the original state, where
\(\delta_\lambda=c_*(1-e^{-b\lambda})\) and \(\kappa_f>0\) depends only on the fixed source shapes. In the same ordered finite-box sense this proves
\[
\boxed{
\liminf_{H\uparrow\mathbb Z^3}E\,c(S(B_\lambda))
\ge \kappa_f\delta_\lambda-C\lambda h_R.
}
\tag{14}
\]
Here \(h_R\asymp\chi_R/R^3\le C/R\), so for each fixed \(\lambda>0\) the right side has a positive lower limit along the selected radii. The direct-source error vanishes without a hypothesis on \(\delta_R\). On a hypothetical branch with \(\delta_R\to0\), this positive mean covariance loss coexists with the small jump variation in (10). The estimates do not turn that coexistence into a contradiction.

## Scope and review record

The new finite estimate combines the rooted mixed coefficient (2) with the already adopted coefficientwise annealed contraction, applied throughout one genuine marked-root clearing process. Its \(O(\lambda\delta_R)\) critical bound uses the original spatial response estimate; no quartic domain monotonicity, source retuning, additional vacuum current, or replacement posterior is introduced. The source shapes, contact geometry, and selected-radius restrictions are those of the companion note.

Equation (9) also allows signed compensation with a stated square-sum budget. It does not control arbitrary signed weights without that budget, or the loss of an arbitrary selected subunion evaluated outside the revealed history. Equation (14) concerns the original double-vacuum clearing law. Neither statement supplies a Radon--Nikodym or containment transfer to the fixed-source augmented deletion law, a positive lower bound for its quartic-component loss, or a non-Gaussianity conclusion.

The source checkpoint is \(798800a\). The mixed contraction (8a), the relevant positive activity proof, the full plane-clearing note and its review, and the complete square-root contact note were read for this derivation. No finite checker or simulation was run. Only this own-unit manuscript and its independent review belong to the new result.
