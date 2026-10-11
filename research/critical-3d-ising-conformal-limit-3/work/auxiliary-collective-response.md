# Collective auxiliary response and the original fourth deficit

Date: 2026-10-12. The underlying spin law is the prescribed critical free nearest-neighbor Ising state throughout. Fix any one admissible Hubbard–Stratonovich representation; no auxiliary parameter is varied with scale.

The exact source-normalizer formula in [Native instability](native-instability.md) contains four correction terms in addition to the fourth cumulant of the conditional spin mean. This note bounds every correction by the repeated-site contribution of the original spin cumulant. For diffuse sources, the existing native amplification theorem then makes the entire correction negligible **relative to the original fourth deficit**, without a Gaussian premise, a power law, or a field-limit assumption. Thus the collective conditional mean retains the original fourth deficit asymptotically. This locates the part still requiring a non-Gaussian lower estimate; it does not supply that estimate.

## Fixed representation and statement

Write \(\beta=\beta_c>0\), let \(\mathsf A\) be nearest-neighbor adjacency, and fix \(\lambda>6\beta\). Use the exact lift

\[
B=\lambda I+\beta\mathsf A,\qquad
\phi=B\sigma+\xi,\qquad \xi\sim N(0,B)\text{ independently of }\sigma.
\tag{1}
\]

Conditionally on \(\phi\), the spins are independent with means \(m_x=\tanh\phi_x\). Put \(q_x=1-m_x^2\), \(\ell=\log\cosh\), and, for finitely supported \(w\ge0\), define

\[
\begin{aligned}
M&=\sum_xw_x\sigma_x,& V&=EM^2,& D&=-\kappa_4(M),\\
F_x&=E[M\sigma_x]=\sum_yw_yG(x,y),&
H&=\sum_xw_x^2F_x^2,&
L_j&=\sum_xw_x^j\ell^{(j)}(\phi_x),\quad 1\le j\le4.
\end{aligned}
\tag{2}
\]

All expectations involving both fields use this same joint lift. In particular

\[
L_1=E[M\mid\phi],\qquad
E[M^2\mid\phi]=L_1^2+L_2,
\qquad L_2=\sum_xw_x^2q_x.
\tag{3}
\]

There is a finite constant \(C_\beta\), independent of \(w\) and the observation scale, such that

\[
\boxed{
|EL_4|+|\operatorname{Cov}(L_1,L_3)|+
\operatorname{Var}L_2+|\kappa(L_1,L_1,L_2)|
\le C_\beta H,}
\tag{4}
\]

and consequently

\[
\boxed{
|\kappa_4(L_1)-\kappa_4(M)|\le C_\beta H,
\qquad 2H\le D.}
\tag{5}
\]

The bounds below use only bounded local derivatives and the radius-one dependence in (1); their constants can in fact be chosen uniformly over admissible \(\lambda\). The conclusion concerns the fixed representation already selected. No sign of the individual correction terms is asserted.

## A native local-observable bound

Let \(S_x=\{x\}\cup\{y:y\sim x\}\). If \(R_x\) is a bounded spin-odd function on this seven-site star and \(Q_x\) is a bounded spin-even function there, then

\[
\begin{aligned}
|E[\sigma_iR_x]|&\le C_\beta\|R_x\|_\infty G(i,x),\\
|\operatorname{Cov}(\sigma_i\sigma_j,Q_x)|
&\le C_\beta\|Q_x\|_\infty G(i,x)G(j,x),\\
|\operatorname{Cov}(Q_x,Q_y)|
&\le C_\beta\|Q_x\|_\infty\|Q_y\|_\infty G(x,y)^2.
\end{aligned}
\tag{6}
\]

These estimates include coincident labels and overlapping stars. Their source is the finite current covariance bound [MI19](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/microscopic-insertion-response.md), together with the ordinary spin pairing bound. A short derivation fixes their use here.

Every function on a fixed star has a uniform-counting Walsh expansion into monomials \(\sigma_A\), whose absolute coefficient sum is at most \(2^{7/2}\) times its supremum norm. Odd or even parity retains only the corresponding subsets. For odd \(A\), first-spin pairing gives

\[
0\le E[\sigma_i\sigma_A]
\le\sum_{a\in A}G(i,a)\,E\sigma_{A\setminus\{a\}}
\le\sum_{a\in A}G(i,a).
\tag{7}
\]

For even \(A\), the current covariance bound gives

\[
\begin{aligned}
0\le\operatorname{Cov}(\sigma_A,\sigma_i\sigma_j)
\le\sum_{a\in A}\bigl[
G(a,i)E(\sigma_{A\setminus\{a\}}\sigma_j)
+G(a,j)E(\sigma_{A\setminus\{a\}}\sigma_i)\bigr].
\end{aligned}
\tag{8}
\]

Apply (7) to each remaining odd local set. This supplies one factor connecting each external label to the star. For even \(A\subseteq S_x\) and even \(B\subseteq S_y\), the same covariance inequality first supplies a factor \(G(a,b)\), with \(a\in A,b\in B\). The remaining local sets have odd size. If they overlap, their cross sum contains \(G(c,c)=1\), which bounds the remaining moment. If they are disjoint, every pairing of their combined labels has another cross pair; the number of pairings is bounded solely by the two star sizes. Thus the remaining moment is bounded by a constant times \(\sum_{c\in A\setminus\{a\},d\in B\setminus\{b\}}G(c,d)\). This gives two cross factors. Empty-set monomials have zero covariance and are omitted.

Finally let \(t_\beta=\tanh\beta>0\). For adjacent vertices, GKS and comparison with the single edge give \(G(x,a)\ge t_\beta\). GKS also gives \(G(i,x)\ge G(i,a)G(a,x)\). Hence

\[
G(i,a)\le t_\beta^{-1}G(i,x)\quad(a\in S_x),\qquad
G(a,b)\le t_\beta^{-2}G(x,y)\quad(a\in S_x,b\in S_y).
\tag{9}
\]

These statements also hold when a star vertex is its center. Combining the fixed Walsh sums with (7)–(9) proves (6). The labeled current and pairing bounds retain repeated external labels. Equivalently, when a local and external label coincide, the corresponding length-zero connection has weight one. Thus no disjoint-support assumption enters (6).

All these spin inequalities are first finite-free-volume statements. Keeping the finitely many local observables fixed and exhausting free boxes proves them in the prescribed state. The short paths used in (9) lie inside every sufficiently large box.

## Integrating the actual auxiliary noise

Given the complete spin configuration, the mean of \(\phi_x\) is

\[
\lambda\sigma_x+\beta\sum_{y\sim x}\sigma_y,
\]

and its noise variance is \(\lambda\). Therefore

\[
Q_x(\sigma):=E[q_x\mid\sigma],\qquad
R_x(\sigma):=E[\ell'''(\phi_x)\mid\sigma]
\tag{10}
\]

are respectively bounded even and odd functions on \(S_x\), with \(0\le Q_x\le1\) and \(|R_x|\le2\). This is integration under the actual conditional Gaussian law in (1), not a replacement of the reference spin measure.

The first two lines of (6), summed against the unchanged source, imply

\[
|E[MR_x]|\le C_\beta F_x,
\qquad
|\operatorname{Cov}(M^2,Q_x)|\le C_\beta F_x^2.
\tag{11}
\]

For the quadratic auxiliary derivative, there is also a two-point bound

\[
\boxed{|\operatorname{Cov}(q_x,q_y)|\le C_\beta G(x,y)^2.}
\tag{12}
\]

Indeed, conditional on \(\sigma\), the Gaussian variables \(\xi_x,\xi_y\) are independent whenever \(|x-y|_1>1\), because their covariance \(B(x,y)\) is zero. In that case the covariance in (12) is exactly \(\operatorname{Cov}_\mu(Q_x,Q_y)\), controlled by (6). For equal or neighboring vertices, the extra conditional covariance is bounded in absolute value by one, while \(G(x,x)=1\) and \(G(x,y)\ge t_\beta\) on an edge. This absorbs the entire conditional-noise term into the same bound. No independence of the spin backgrounds is used.

## Complete fourth-order control

Since \(F_x\ge w_x\), the bounded fourth derivative of \(\ell\) immediately gives

\[
|EL_4|\le C\sum_xw_x^4\le CH.
\tag{13}
\]

Spin-flip symmetry makes \(EL_1=EL_3=0\). Because \(L_3\) is \(\phi\)-measurable, (3), (10), and (11) give

\[
\begin{aligned}
|\operatorname{Cov}(L_1,L_3)|
&=|E[ML_3]|\\
&\le\sum_xw_x^3|E[MR_x]|
\le C_\beta\sum_xw_x^3F_x
\le C_\beta H.
\end{aligned}
\tag{14}
\]

Similarly, (12) yields

\[
\begin{aligned}
\operatorname{Var}L_2
&\le C_\beta\sum_{x,y}w_x^2w_y^2G(x,y)^2\\
&\le C_\beta\sum_xw_x^2\left(\sum_yw_yG(x,y)\right)^2
=C_\beta H.
\end{aligned}
\tag{15}
\]

Nonnegative weights justify the second inequality. The third-order cumulant in the source formula is also controlled without estimating three separate nonlinear insertions. Equation (3) gives the exact cancellation

\[
\begin{aligned}
\kappa(L_1,L_1,L_2)
&=\operatorname{Cov}(L_1^2,L_2)\\
&=\operatorname{Cov}(M^2,L_2)-\operatorname{Var}L_2,\\
\operatorname{Cov}(M^2,L_2)
&=\sum_xw_x^2\operatorname{Cov}_\mu(M^2,Q_x).
\end{aligned}
\tag{16}
\]

Equations (11), (15), and (16) prove the remaining term of (4). In particular the exact source-normalizer identity from the preceding note can be collapsed to

\[
\boxed{
\begin{aligned}
\kappa_4(M)-\kappa_4(L_1)
={}&EL_4+4E[ML_3]+6\operatorname{Cov}(M^2,L_2)
-3\operatorname{Var}L_2.
\end{aligned}}
\tag{17}
\]

Every term on the right now has the same \(H\) budget. This proves the first inequality in (5). It keeps the full collective correction in the original normalizer; it neither differentiates an inequality between covariance values nor applies a zero-field sign inequality to a random-field posterior.

For the second inequality in (5), use the original entrywise fourth-cumulant negativity. Retain only ordered source quadruples whose first two labels coincide. The repeated-spin identity gives

\[
-\kappa_4(\sigma_x,\sigma_x,\sigma_y,\sigma_z)
=2G(x,y)G(x,z),
\]

so

\[
D\ge2\sum_{x,y,z}w_x^2w_yw_zG(x,y)G(x,z)=2H.
\tag{18}
\]

Other coincidences cause no overcounting: the retained set is precisely the set of ordered quadruples satisfying equality of the first two indices. All inequalities use the original spin covariance \(G\).

## Relative preservation at every diffuse critical scale

Let \(w_N\) satisfy the diffuse-source conditions from [Current route, (4)](current-route.md): support in \(\Lambda_N\), \(0\le w_{N,x}\le a_0\), and \(W_N=\sum_xw_{N,x}\ge\kappa N^3\), for fixed positive \(a_0,\kappa\). In particular \(w_{N,x}=f(x/N)\), for a fixed nonzero nonnegative smooth compactly supported \(f\), satisfies these conditions after a fixed change of the containing scale.

The inherited native susceptibility comparison and amplification give

\[
V_N\asymp N^3\chi_N,\qquad
\sup_{x\in\operatorname{supp}w_N}F_{N,x}\le C\chi_N,
\qquad
\frac{\delta_NN^3}{\chi_N}\longrightarrow\infty,
\quad \delta_N=\frac{D_N}{2V_N^2},
\quad \chi_N\longrightarrow\infty.
\tag{19}
\]

The potential upper bound follows by summing \(G\) over a containing cube of size \(2N\) and applying the fixed-ratio susceptibility comparison. The amplification is exactly the conclusion of Current route (5), with \(W_N\asymp N^3\) and its variance comparison inserted. No new exponent assertion enters (19).

It follows that

\[
H_N\le CN^3\chi_N^2,\qquad
\frac{H_N}{V_N^2}\le CN^{-3},\qquad
\frac{H_N}{D_N}\le\frac{C}{\delta_NN^3}
=o(\chi_N^{-1}).
\tag{20}
\]

Thus the nonlinear collective conditional mean \(L_{1,N}=E[M_N\mid\phi]\) satisfies the unconditional relative conclusion

\[
\boxed{
\frac{-\kappa_4(L_{1,N})}{-\kappa_4(M_N)}
=1+o(\chi_N^{-1})\longrightarrow1.}
\tag{21}
\]

In particular its fourth cumulant is eventually strictly negative. The comparison in (20) initially retains the **original** source variance \(V_N\); no auxiliary variance was substituted in obtaining the bound.

For completeness, the auxiliary variance is also explicit. Let \(q_\lambda=Eq_0\). Total variance and (3) give

\[
\operatorname{Var}L_{1,N}=V_N-q_\lambda\sum_xw_{N,x}^2,
\qquad
\frac{\operatorname{Var}L_{1,N}}{V_N}=1-O(\chi_N^{-1}).
\tag{22}
\]

Therefore (21) also implies convergence to one of the ratio of their fourth deficits when each is normalized by its own variance squared. Multiplying the entire source by any deterministic positive normalization leaves every ratio in (20)–(22) unchanged. In particular, for the original variance-one source \(X_N=M_N/\sqrt{V_N}\), every correction in (4) is \(O(N^{-3})\), and their sum is \(o(-\kappa_4(X_N))\). This holds along all diffuse critical scales, even if the native normalized deficit tends to zero.

## Remaining estimate

The earlier negative averaged action quartic and the present bounds are compatible. The fourth derivative of the averaged microscopic potential is one term in the exact normalizer. Equations (4) and (17) show that all its conditional-variance and mixed-derivative companions occupy only the budget \(H\). At diffuse critical scales, that entire budget is negligible relative to the original fourth deficit. The unresolved collective term is precisely \(\kappa_4(E[M\mid\phi])\), which retains the original deficit by (21).

Consequently, a Gaussian-instability argument based on this lift must still prove a positive macroscopic fourth deficit for that collective conditional mean, or give a further estimate that forces such a deficit through coarse conditional integration. Bounded local derivatives, their mean quartic coefficient, and the known positive spin clock moments do not themselves supply it. No full scaling limit, exponent, non-Gaussian limiting amplitude, or conformal covariance has been obtained here.

The finite local attachment input is credited to the fully read MI17–MI23 argument cited above; the auxiliary lift and conditional independence are the inherited identities already fixed in Native instability. The complete correction bound was developed with the delegated auxiliary-collective exploration. The relative conclusion additionally uses this unit's previously proved Current route amplification, whose diffuse-source theorem and susceptibility proof were read at their actual text. No numerical evidence or independent review claim is used.
