# Natural-plane deletion resolvents and actual output comparison

> 第83批采用（2026-10-08 UTC）：VPR1–VPR37 已通过[完整独立非作者审稿](review-natural-plane-deletion-resolvent-and-actual-output.md)。显式编号勘误：冻结原稿 LF438 的未定义引用 `FP16` 应读作 FP18；源账本 LF444 同时应以 FP21–22 指第一／第二访问。原始数学正文逐字保留，正确映射与同 SQ／固定有限强度／阻尼边界见[来源审计](../input/natural-plane-resolvent-source-audit.md)。

2026-10-08 UTC. Unit Ising 3.3.3. New author manuscript, VPR version 1; complete nonauthor review is pending. Authors: current_six_degree_continuation and root. The author-role and source-reading record accompanies this text. No earlier frozen manuscript is changed.

The result concerns the original natural plane calibration and the original ordered pair-source-plus-vacuum complete component. On the prescribed SQ, a small-strength comparison is proved with error \(C_\zeta t^2\delta_R^{1/68}\). On a hypothetical same-SQ branch with \(\delta_R\to0\), it extends to every fixed bounded interval of natural strengths. The two nonnegative terms paid are the advantage of the actual nonlinear predictor over the best linear Gaussian-channel predictor, and the original-current average of the true-output chi-square error multiplied by its exact component survival factor. The actual joint output laws also approach each other in total variation. No exponential moment of the natural-plane deletion square is assumed.

The original non-Gaussian conformal scaling-limit problem is not solved. No positive Binder or native lower bound, uniform infinite-strength tail, or recovery of the fully revealed hard plane follows from the result below.

## 1. Original model, rates, and precise conclusions

Retain the critical nearest-neighbor zero-field free Ising state on \(\mathbb Z^3\), and exactly the existing SQ integer radii used by [NP]. Write
\[
 \begin{gathered}
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad X_R=\sum_xw_R(x)\sigma_x,\\
 V_R=E X_R^2,\qquad
 \lambda_R=\sum_xw_R(x)G(0,x),\qquad
 \delta_R=-\kappa_4(X_R)/(2V_R^2)\in[0,1].
 \end{gathered} \tag{VPR1}
\]
The inherited same-SQ bounds are \(V_R\asymp R^3\lambda_R\), \(cR^{3/2}\le\lambda_R\le CR^2\), and \(G*w_R\le\lambda_R\). All constants below may depend on the fixed admitted plane profile and the existing SQ constants. They are independent of the radius on that SQ tail. No assertion for every critical real radius is substituted for these hypotheses.

Let \(P=\{0\}\times\mathbb Z^2\). Fix either a nonzero nonnegative smooth compact profile \(\zeta\), or \(\zeta(z)=e^{-|z|^2/2}\). Extend \(\zeta_R(i)=\zeta(i_\parallel/R)\) by zero off \(P\). The unchanged natural plane quantities are
\[
 \begin{gathered}
 W_\zeta=\sum_{i\in P}\zeta_R(i),\qquad
 \lambda_\zeta=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|,\qquad
 q_i=\zeta_R(i)/\lambda_\zeta,\\
 \mu_i=\zeta_R(i)/W_\zeta,\qquad
 a_{\rm pl}=\lambda_\zeta/W_\zeta,\qquad
 W_\zeta\asymp R^2,\quad \lambda_\zeta\asymp\lambda_R/R .
 \end{gathered} \tag{VPR2}
\]
Here \(q=0\) off the plane, \(\mu\) is a probability on its positive sites, and \(\sum_iq_i<\infty\) at each fixed \(R\). A compact profile observes its positive patch; the Gaussian profile observes the entire plane. The operator defining \(\lambda_\zeta\) is positive trace class at fixed \(R\), has positive norm, and its normalization has operator norm one.

The law \(\mathcal Q_R\) chooses ordered physical marks \(x,y\) with probability \(w_R(x)w_R(y)G(x,y)/V_R\), then one original current with boundary \(x\triangle y\) and an independent original vacuum current. Retain their complete marked positive-union component \(C\), including the integer counts if desired. For \(x=y\), the root remains a physical mark. The actual countable law and its complete-record finite-box TV approximation are the existing [ID] construction. In particular \(C\) is finite almost surely. Put \(M_R(C)=\sum_{i\in C}q_i\).

For a fresh original spin sample, independent of this geometry, observe all positive-rate coordinates
\[
 Y_i(t)=\sqrt{tq_i}\,\sigma_i+Z_i,\qquad i\in P ,
 \tag{VPR3}
\]
with independent standard Gaussian noises. At a deleted coordinate the alternative law below uses zero signal, hence pure noise. Let \(P_{0,t}\) be this original full output law. For a fixed \(C\), let \(P_{C,t}\) be the full output law from the genuine free Ising state on \(\mathbb Z^3\setminus C\), with the same channel on surviving sites and pure noise on \(C\cap P\).

Define \(H_R(t)\) as the residual variance of the best linear predictor of \(X_R/\sqrt{V_R}\) from these coordinates, and \(\mathsf A_R(t)=E\operatorname{Var}(X_R/\sqrt{V_R}\mid Y(t))\). All closed linear spaces and sigma-fields are formed in this same original experiment. Set
\[
 \begin{split}
 L_R(t)&=E_{\mathcal Q_R}e^{-tM_R},\\
 \mathfrak D_R(t)&=H_R(t)-\mathsf A_R(t)\ge0,\\
 \mathfrak E_R(t)&=E_{\mathcal Q_R}
  [e^{-tM_R}\chi^2(P_{C,t}\Vert P_{0,t})]\ge0 .
 \end{split} \tag{VPR4}
\]
Sections 5–6 construct the full likelihood and prove that all these quantities are defined at each fixed \(R,t<\infty\).

**Theorem.** There are \(t_\zeta>0,C_\zeta<\infty\) such that, on the original SQ tail,
\[
 0\le \mathfrak D_R(t)+\mathfrak E_R(t)
      =H_R(t)-L_R(t)
      \le C_\zeta t^2\delta_R^{1/68}
       \qquad(0\le t\le t_\zeta).
 \tag{VPR5}
\]
On any hypothesized branch within this same SQ with \(\delta_R\to0\), for every fixed \(T<\infty\),
\[
 \begin{gathered}
 \sup_{0\le t\le T}
   [\mathfrak D_R(t)+\mathfrak E_R(t)]\longrightarrow0,\\
 \sup_{0\le t\le T}
  d_{\rm TV}\big(\mathcal Q_R(dC)P_{C,t}(dY),
                 \mathcal Q_R(dC)P_{0,t}(dY)\big)\longrightarrow0 .
 \end{gathered} \tag{VPR6}
\]
The first line is an expectation comparison, uniform over deterministic strengths in a fixed interval. It is not a pathwise supremum theorem. The second line concerns complete spatial output records and the unchanged geometry marginal, with the supremum-over-events convention for TV. It does not assert that the undamped average chi-square or relative entropy tends to zero.

The proof uses the finite deletion semigroup [DS] and its actual summable continuation [ID]; the all-physical-label fourth comparison [CLK]; the exact first/two-visit and true-output identities [NW]; and the plane calibration, layer increment and cutoff inputs proved in [NP]. The spectral continuation argument is the existing scalar mechanism of [FP], also used in the bulk-only peer [SC]. The new estimates below pay its natural-plane small-strength premise, which is outside the uniform bounded-bulk-multiplier estimates of those sources.

## 2. The three current laws and an exact squared-loss identity

First work on a finite loopless zero-field free ferromagnetic graph \(H_0\), keeping its original finite nonnegative couplings in every induced remainder \(H\). Covariances are extended by zero on removed coordinates. A fixed nonnegative source \(a\) and rate vector \(q\) are restricted unchanged; write \(V_a(H)=a^{\mathsf T}G_Ha\), \(F_i^a(H)=(G_Ha)_i\). Use the unnormalized marked-current measure of total mass \(V_a(H)\); when this mass is positive it is \(V_a(H)\mathcal Q_{a,H}\). At zero mass it is the zero measure, without an assigned probability law.

For a present root \(z\), sample two independent original vacuum currents in \(H\), expose their complete positive-union component \(C_z\), and delete it. The rooted component includes an isolated root. Denote this kernel by \(T_z\), put \(Q_z=I-T_z\), and
\[
 \mathcal L_q=\sum_zq_z(T_z-I),\qquad
 P_t^q=e^{t\mathcal L_q}.
 \tag{VPR7}
\]
An absent root invokes the identity kernel. After each deletion the currents are sampled in the genuine new free domain. This is a two-vacuum deletion process; it is not the pair-source-plus-vacuum component law. Their relation is the exact duality for specified marked observables, not an equality of these two random geometries.

The complete-current factorization and marked clearing theorem [DS3, DS7–14; ID6–13] give, including repeated query and source labels,
\[
 \begin{gathered}
 Q_zV_a=(F_z^a)^2,\qquad
 Q_zG_H(i,j)=G_H(i,z)G_H(z,j),\qquad
 Q_zF_i^a=F_z^aG_H(i,z),\\
 Q_zQ_iV_a
   =V_a(H)\mathcal Q_{a,H}(z,i\in C),\\
 P_t^qV_a(H)
   =V_a(H)E_{\mathcal Q_{a,H}}e^{-t\sum_{i\in C}q_i}.
 \end{gathered} \tag{VPR8}
\]
The matrix identity follows by positive-source polynomial polarization of the first identity, so it retains diagonal physical coordinates. The second line uses the original component law for \(a\); it inserts no extra restricted event. Idempotence handles \(z=i\).

For one vacuum-root deletion write
\(\Delta_zG=G_H-G_{H\setminus C_z}\) and
\(\Delta_zF_i^a=\sum_j a_j\Delta_zG(i,j)\).
For a component under \(\mathcal Q_{a,H}\), write
\(\Delta_CG=G_H-G_{H\setminus C}\).
All these matrix differences are entrywise nonnegative. They are not asserted positive semidefinite.

Expanding the square before taking its root expectation gives
\[
 Q_z[(F_i^a)^2]
 =2F_i^aF_z^aG_H(i,z)-E_z^{00}[(\Delta_zF_i^a)^2].
 \tag{VPR9}
\]
The exact two-visit identity [NW21] is
\[
 V_a(H)\{\mathcal Q_{a,H}(i,z\in C)
       +E_{\mathcal Q_{a,H}}[\Delta_CG(i,z)^2]\}
       =2F_i^aG_H(i,z)F_z^a .
 \tag{VPR10}
\]
Combining VPR8–10 cancels the identical visit term and proves the useful identity
\[
 \boxed{\quad
 E_z^{00}[(\Delta_zF_i^a)^2]
   =V_a(H)E_{\mathcal Q_{a,H}}[\Delta_CG(i,z)^2].
 \quad} \tag{VPR11}
\]
No new normalization or factor two remains. For \(i=z\), the root is deleted in the vacuum experiment and \(\Delta_CG(i,i)=1_{\{i\in C\}}\) in the marked experiment, so both sides are \((F_i^a)^2\). Absent coordinates make both sides zero.

With
\[
 \Gamma_{q,H}(C)=\sum_{i,z}q_iq_z\Delta_CG(i,z)^2 ,
\]
VPR11 implies
\[
 \sum_{z,i}q_zq_i E_z^{00}[(\Delta_zF_i^a)^2]
       =V_a(H)E_{\mathcal Q_{a,H}}\Gamma_{q,H}.
 \tag{VPR12}
\]
The measure on the right is a third, auxiliary positive-source measure used to dominate a later signed resolvent source. The concluding transform in VPR5 still uses \(a=w_R\) and the original \(\mathcal Q_R\).

## 3. A uniform unnormalized plane budget for every genuine descendant

In this section \(R\) lies on the stated original SQ and all quantities without an \(H\) subscript refer to the original infinite state. Put \(V=V_R,\lambda=\lambda_R,\delta=\delta_R\). Every finite induced \(H\) uses its genuine free couplings, while the original \(V,\lambda,\delta,q\) are kept fixed.

The needed explicit inputs of [NP5, NP9–10, NP17–19] are
\[
 \begin{gathered}
 G(i,j)\le C_\zeta a_{\rm pl}K_R(i,j),\qquad
 K_R(i,j)=\max\{1,(R/(1+|i-j|_\infty))^{3/2}\},\\
 (\mu\otimes\mu)(K_R>L)\le C_\zeta L^{-4/3}\quad(L\ge1),\\
 T_R^m=\frac R{\sqrt V}\sum_z\zeta(z/R)\sigma_{(m,z)},\\
 \|T_R^m-T_R^0\|_2\le C_\zeta(|m|/R)^{1/4},\qquad
 \|T_R^m\|_6+\|X_R/\sqrt V\|_6\le C_\zeta .
 \end{gathered} \tag{VPR13}
\]
These are lattice estimates with the same normalization and radius. In particular the increment is exactly zero at \(m=0\). The plane pair tail includes diagonal atoms. The Gaussian-profile statements are inherited with exactly the PC/MD/QT scope recorded in [NP]; those primary ancestors are not newly reaudited whole papers here.

One further row estimate follows from the first line without a new hypothesis:
\[
 \sup_{i\in P}\sum_{j\in P}\zeta_R(j)G(i,j)
       \le C_\zeta\lambda/R,\qquad
 \sup_{i\in P}\sum_jq_jG(i,j)\le C_\zeta .
 \tag{VPR14}
\]
Indeed \(\zeta_R\le C_\zeta\), \(\sum\zeta_R\le C_\zeta R^2\). The constant part of \(K_R\) contributes \(O(R^2)\); the part with \(1+|i-j|_\infty\le R\) is bounded by
\(C R^{3/2}\sum_{r\le R}(1+r)(1+r)^{-3/2}=O(R^2)\).
Multiplying by \(a_{\rm pl}\asymp\lambda/R^3\) proves the first estimate, uniformly in the center, and division by \(\lambda_\zeta\asymp\lambda/R\) proves the second. GKS makes both estimates valid in every genuine \(H\), and for every restriction of the plane observer.

Fix a constant \(B\ge1\), to be chosen in Section 4, and let
\[
 a_R=w_R+B R\zeta_R,\qquad
 A=X_{a_R}/\sqrt V=Z+B T_R^0,\quad Z=X_R/\sqrt V .
\]
This source is nonnegative and summable at each fixed \(R\). Average exactly \(2h+1\) lattice layers for \(0\le h\le R\):
\[
 T_h=(2h+1)^{-1}\sum_{m=-h}^hT_R^m,\qquad A_h=Z+BT_h .
\]
Their sixth norms are bounded by \(C_{\zeta,B}\), and
\(\|A-A_h\|_2\le C_{\zeta,B}(h/R)^{1/4}\), with zero error for \(h=0\). The positive source coefficients of \(A_h\), relative to \(1/\sqrt V\), are at most
\(C_{\zeta,B}[R/(h+1)]w_R\). For the compact profile use boundedness of \(\zeta(z)e^{|z|^2/2}\); for the Gaussian profile this product is one; the inverse normal Gaussian factor on \(|m|\le h\le R\) is at most \(e^{1/2}\).

Entrywise nonnegativity of the negative fourth Ursell kernel therefore controls all four slots together:
\[
 0\le-\kappa_4(A_h)
     \le C_{\zeta,B}\delta [R/(h+1)]^4 .
\]
For centered variables with bounded sixth norms, expansion of the fourth power and of the covariance products gives
\[
 |\kappa_4(A)-\kappa_4(A_h)|
 \le C_{\zeta,B}\|A-A_h\|_2.
\]
For the fourth-moment difference apply Hölder with exponents \(2,6,6,6\) to each term containing \(A-A_h\); for the squared-variance difference use Cauchy–Schwarz. This does not apply a positive-source sixth-moment inequality to a signed difference with its small variance. Thus
\[
 0\le-\kappa_4(A)
 \le C_{\zeta,B}\{\delta[R/(h+1)]^4+(h/R)^{1/4}\}
 \le C_{\zeta,B}\delta^{1/17}.
 \tag{VPR15}
\]
For \(0<\delta\le1\) choose \(h=\lfloor R\delta^{4/17}\rfloor\). Both terms have the stated bound. If this floor is zero, its approximation error is exactly zero and
\(\delta R^4\le\delta^{1/17}\). At \(\delta=0\), take \(h=0\) directly. This treats all mixed terms with three or four plane slots; no two-plane-only estimate is substituted for the fourth cumulant of \(A\).

The domain step uses precisely the finite all-label statement [CLK16]:
\[
 |U_\kappa(x_1,x_2,x_3,x_4)|
      \le -U_J(x_1,x_2,x_3,x_4)\qquad (J_e\ge|\kappa_e|).
\]
To compare a finite genuine \(H\) with the original state, embed it in a finite larger box, set incident couplings outside \(H\) to zero and source coefficients there to zero, apply this finite theorem, then increase the box and the summable positive source. Consequently
\[
 0\le D_{a,H}:=-\kappa_{4,H}(X_a)
     \le D_a^{\rm original}\le C_{\zeta,B}V^2\delta^{1/17}.
 \tag{VPR16}
\]
Only fourth order and zero-field genuine descendants are used. This is not a general higher-cumulant monotonicity assertion, nor a comparison of signed-field posterior cumulants.

Let \(V_{a,H}=E_HX_a^2\) and \(c_H=V_{a,H}/V\). Entrywise covariance comparison and the bounded sixth norm of \(A\) give \(0\le c_H\le C_{\zeta,B}\), with no needed lower bound. On the plane, VPR14 gives \(F_{a,H}(i)\le C_{\zeta,B}\lambda\). Put
\(b_C^H(i,j)=\Delta_CG_H(i,j)/a_{\rm pl}\), and \(u_H=\int E_{\mathcal Q_{a,H}}b_C^H\,d\mu^{\otimes2}\) when \(V_{a,H}>0\). [NW18/NP7] gives
\[
 c_HE_{\mathcal Q_{a,H}}b_C^H(i,j)
   \le \frac{F_{a,H}(i)F_{a,H}(j)}{V a_{\rm pl}}
   \le C_{\zeta,B}.
 \tag{VPR17}
\]
Deleted physical coordinates are zero in these expressions. Every displayed product with \(c_H\) is the undivided positive integral and is zero when \(V_{a,H}=0\).

Since \(a_R\ge R\zeta_R\), fourth-kernel source positivity also gives
\(-\kappa_{4,H}(X_a,X_a,X_{\zeta,P},X_{\zeta,P})\le D_{a,H}/R^2\).
Contracting the exact [NW18] before dividing by \(V_{a,H}\) yields
\[
 \begin{split}
 c_Hu_H
 &=\frac{-\kappa_{4,H}(X_a,X_a,X_{\zeta,P},X_{\zeta,P})}
               {2V\lambda_\zeta W_\zeta}\\
 &\le\frac{D_{a,H}}{2V R^2\lambda_\zeta W_\zeta}
 \le C_{\zeta,B}\delta^{1/17}.
 \end{split} \tag{VPR18}
\]
The factor \(V/(R^2\lambda_\zeta W_\zeta)\) is of order one. The local source variance has canceled exactly; it is never bounded below by an original-scale constant.

Now repeat the elementary [NP13–14] cutoff with this unnormalized measure. Since \(0\le b_C^H\le C_\zeta K_R\) entrywise, for \(L\ge1\), VPR17–18 and the weak-\(L^{4/3}\) tail give
\[
 \begin{split}
 c_HE_{\mathcal Q_{a,H}}\Gamma_{q,H}
 &=\int c_HE[(b_C^H)^2]\,d\mu^{\otimes2}\\
 &\le C_{\zeta,B}
       \{L\delta^{1/17}+\int_{\{K_R>L\}}K_R\,d\mu^{\otimes2}\}\\
 &\le C_{\zeta,B}\{L\delta^{1/17}+L^{-1/3}\}.
 \end{split}
\]
For \(0<\delta\le1\) take \(L=\delta^{-3/68}\). At zero integrated mean, Tonelli gives zero directly. We have proved the uniform descendant bound
\[
 \boxed{\quad
 V_{a,H}E_{\mathcal Q_{a,H}}\Gamma_{q,H}
       \le C_{\zeta,B}V\delta^{1/68}.
 \quad} \tag{VPR19}
\]
A restricted plane observer only decreases the square, so the same bound applies. The statement also passes to each fixed finite-hole infinite domain by [ID]. The finite bound itself is already sufficient for the semigroup argument.

## 4. Signed resolvents and the finite semigroup remainder

The identities VPR20–22 below are finite-graph algebra. For the scale bound take a finite induced critical lattice domain as the ambient free graph, as in Section 3, and a finite observer, with all descendant covariances zero-extended to the ambient coordinates. Keep \(f=w_R\) restricted to that ambient graph. Write \(G=G_H\), \(F=Gf\), \(K=\sqrt q\,G\sqrt q\), and
\[
 \begin{split}
 \psi_t(G)
 &=f^{\mathsf T}Gf
   -tF^{\mathsf T}\sqrt q\,(I+tK)^{-1}\sqrt q\,F,\\
 r_t(G)&=f-t\sqrt q\,(I+tK)^{-1}\sqrt q\,Gf .
 \end{split} \tag{VPR20}
\]
This is the unnormalized best linear prediction residual for the true covariance \(G\). Indeed it is the minimum, over real coefficient vectors \(b\), of
\[
  \|b\|_2^2+
       (f-\sqrt t\,\sqrt q\,b)^{\mathsf T}
          G(f-\sqrt t\,\sqrt q\,b).
\]
The minimizer is \(\sqrt t(I+tK)^{-1}\sqrt q\,F\). No field law is assumed Gaussian in this calculation.

If \(G'=G-\Delta\) is the zero-extended covariance after one genuine deletion, both \(G,G'\) are positive semidefinite but \(\Delta\) need not be. Reoptimize this quadratic at its old minimizer. Its half-gradient for the new quadratic is
\(\sqrt t\,\sqrt q\,\Delta r_t\), and its Hessian is \(2(I+tK')\), where \(K'=\sqrt qG'\sqrt q\). Thus exactly
\[
 \boxed{\quad
 \psi_t(G')-\psi_t(G)
  =-r_t^{\mathsf T}\Delta r_t
   -t(\sqrt q\,\Delta r_t)^{\mathsf T}
       (I+tK')^{-1}(\sqrt q\,\Delta r_t).
 \quad} \tag{VPR21}
\]
No pair of matrices in this formula is commuted.

Also
\[
 \sqrt q\,Gr_t=(I+tK)^{-1}\sqrt q\,F,\qquad
 \partial_t\psi_t(G)=-r_t^{\mathsf T}GqGr_t .
\]
Using VPR8 in VPR21 gives
\[
 \mathcal L_q\psi_t=\partial_t\psi_t-t\mathcal R_t,\qquad
 \mathcal R_t(H)=\sum_zq_zE_z^{00}
  [(\sqrt q\,\Delta_zG\,r_t)^{\mathsf T}
    (I+tK')^{-1}(\sqrt q\,\Delta_zG\,r_t)]\ge0 .
 \tag{VPR22}
\]
Here \(q\) between matrices denotes its diagonal operator. The remainder is nonnegative because \(G'\) is a covariance, so \(0\preceq(I+tK')^{-1}\preceq I\). No order comparison \(G'\preceq G\) has been made.

It remains to bound the signed vector \(r_t\) in every descendant. The row estimate VPR14 gives, uniformly in \(H\) and the observer,
\(\|G_{H,P}q\|_{\infty\to\infty}\le C_\zeta\).
Choose \(t_\zeta>0\) with \(t_\zeta C_\zeta\le1/2\). For \(0\le t\le t_\zeta\), the absolutely convergent Neumann series therefore gives
\[
 \|(I+tG_{H,P}q)^{-1}F_{H,P}\|_\infty
      \le2\|F_{H,P}\|_\infty\le2\lambda .
\]
The exact identity
\[
 r_t(i)=f_i-tq_i[(I+tG_{H,P}q)^{-1}F_{H,P}]_i,\qquad i\in P,
\]
uses no division by \(q_i\); off the plane \(r_t=f\). Choose the fixed constant \(B\ge1\) in Section 3 large enough that
\(2t_\zeta\lambda/\lambda_\zeta\le BR\) on the SQ tail. Then, on every genuine descendant,
\[
 |r_t(i)|\le a_R(i)=w_R(i)+BR\zeta_R(i)
             \qquad(0\le t\le t_\zeta).
 \tag{VPR23}
\]
Absent coordinates have zero covariance rows and contribute no loss. The source coefficient restriction on remaining vertices is unchanged.

Entrywise nonnegativity of each \(\Delta_zG\), the inverse norm bound in VPR22, VPR11–12 and VPR19 now imply
\[
 \begin{split}
 0\le\mathcal R_t(H)
 &\le\sum_{z,i}q_zq_iE_z^{00}
         [(\Delta_zG\,|r_t|)_i^2]\\
 &\le\sum_{z,i}q_zq_iE_z^{00}[(\Delta_zF_i^{a_R})^2]
   =V_{a,H}E_{\mathcal Q_{a,H}}\Gamma_{q,H}\\
 &\le C_\zeta V_R\delta_R^{1/68}.
 \end{split} \tag{VPR24}
\]
There is no application of the nonpositive operator \(I-T_z\) to a pointwise inequality. The only order propagation used next is positivity of the Markov semigroup.

For a finite ambient graph differentiate \(P_s^q\psi_{t-s}\) for \(0\le s\le t\). VPR22 gives its derivative
\(-(t-s)P_s^q\mathcal R_{t-s}\). Hence
\[
 \begin{split}
 0\le\psi_t(G_{H_0})-P_t^qV_f(H_0)
   &=\int_0^t(t-s)(P_s^q\mathcal R_{t-s})(H_0)\,ds\\
   &\le C_\zeta V_R t^2\delta_R^{1/68}
                    \qquad(0\le t\le t_\zeta).
 \end{split} \tag{VPR25}
\]
The \(V_R\) on the right is the original infinite normalization. All finite descendants, including complete deletion, have already been covered by VPR24. By VPR8 the second term is exactly
\(V_f(H_0)E_{\mathcal Q_{f,H_0}}e^{-tM_R(C)}\), with rates restricted to the finite observer. It is not a newly weighted or collision-conditioned geometry.

## 5. Fixed-radius passage and complete actual likelihoods

Keep \(R\), its original rates, source, and strength fixed throughout this section. First fix a finite observer \(I\subset P\), and increase free outer boxes with source \(w_R\) restricted unchanged. [ID] passes the entire ordered marked pair/current record in TV, including all internal integer counts, and \(V_f(H_0)\to V_R\). For each fixed finite \(C\), [ID4–5] passes the genuine complement spin marginals. The component mass is bounded by \(\sum_Iq_i\), so the marked Laplace expectations converge. The finite linear covariance matrix and target-covariance vector converge; the full source is recovered by its deterministic summable tail. Thus VPR25 passes with the original denominator \(V_R\).

Increase \(I\) only after this fixed-\(R\) outer passage. The missing mass is uniformly bounded, for every \(C\), by \(\sum_{P\setminus I}q_i\to0\). The best linear predictors are orthogonal projections onto increasing closed linear spans, so their residual variances converge. Equivalently one can use the positive trace-class weighted covariance operator. This proves
\[
 0\le H_R(t)-L_R(t)\le C_\zeta t^2\delta_R^{1/68}
                         \quad(0\le t\le t_\zeta)
 \tag{VPR26}
\]
for the actual complete original component law. Every outer limit here is at fixed \(R\). The original parameters are never recalibrated in a descendant. The same passage could be expressed by [ID8–9]'s complete-history coupling: pointwise convergence for each finite deleted set plus TV on the countable record space, rather than a uniform outer threshold over random holes.

For clarity, the true-output identity is separately constructed. On a finite graph, use the normalized partition
\[
 Z_H(h)=2^{-|H|}\sum_{\sigma_H}
       e^{\sum_{e\subset H}J_e\sigma_e+\sum_{i\in H}h_i\sigma_i}.
\]
Let \(W_f(C)\) be the sum of the two-current weights inside the complete marked component, contracted with the ordered positive source pair, and let \(a_C=Z_{H\setminus C}(0)/Z_H(0)\). [NW2–7] proves
\[
 \begin{gathered}
 V_f(H)\mathcal Q_{f,H}(C)=W_f(C)a_C^2,\qquad
 r_C(h)=Z_{H\setminus C}(h)/Z_H(h),\\
 \operatorname{Var}_h X_f=\sum_CW_f(C)r_C(h)^2,\\
 D_{C,I}(t)=\frac{dP_{C,t,I}}{dP_{0,t,I}}
          =e^{tM_I(C)/2}\frac{r_C(h(t))}{a_C},\\
 \frac{E\operatorname{Var}(X_f\mid Y_I(t))}{V_f(H)}
   =E_{\mathcal Q_{f,H}}
       [e^{-tM_I(C)}E_{P_{0,t,I}}D_{C,I}(t)^2].
 \end{gathered} \tag{VPR27}
\]
The signed-field covariance identity is an absolutely convergent finite-current identity; it does not put a probability law on signed currents. It includes diagonal marks. The exponential factor is precisely that of pure noise on deleted observed sites. Assigning independent spin signals there would change the identity.

For a fixed finite \(I,R,t\), VPR27 passes the outer limit without any scale-uniform likelihood estimate. With \(\varphi_I\) the standard Gaussian density and \(S=t\sum_Iq_i\), zero mean and Jensen give
\(p_{0,I}(y)\ge e^{-S/2}\varphi_I(y)\).
Every genuine deleted output satisfies
\(p_{C,I}(y)\le \varphi_I(y)\exp(\sum_{i\in I}\sqrt{tq_i}|y_i|)\).
Consequently
\[
 \frac{p_{C,I}(y)^2}{p_{0,I}(y)}
 \le\varphi_I(y)
       \exp\!\left(S/2+2\sum_{i\in I}\sqrt{tq_i}|y_i|\right).
 \tag{VPR28}
\]
This is an integrable bound independent of the finite domain and component at those fixed parameters. For each fixed \(C\), finite spin mixtures and genuine complement convergence identify the limiting densities. Complete-current TV, followed by dominated convergence on the countable component space, passes the right side of VPR27. The left side passes by the same finite observation mixtures and \(L^2\) contraction for the summable target tail. Infinite partition functions are not introduced.

Now use the actual infinite \(\mathcal Q_R\). For increasing finite observers \(I\), the likelihoods \(D_{C,I}(t)\) form a mean-one martingale on the joint reference probability
\(\mathcal Q_R(dC)P_{0,t}(dY)\), for the increasing sigma-fields generated by \(C\) and \(Y_I\). The finite identity just proved and \(M_I\le Q_R^{\rm tot}:=\sum_Pq_i\) imply
\[
 E_{\mathcal Q_R}E_{P_{0,t}}D_{C,I}(t)^2
   \le e^{tQ_R^{\rm tot}}\,
       E_{\mathcal Q_R}[e^{-tM_I}E_{P_{0,t}}D_{C,I}(t)^2]
   \le e^{tQ_R^{\rm tot}}<\infty .
 \tag{VPR29}
\]
This bound is only a fixed-\(R\) construction bound. It is not uniform in scale, and it is not used as a small error.

The joint likelihood martingale therefore converges in \(L^2\) to a mean-one density \(D_C(t)\). Its cylinder marginals identify exactly the joint law
\(\mathcal Q_R(dC)P_{C,t}(dY)\). In particular the complete countable alternative is absolutely continuous with respect to the original joint output law; disintegration gives the stated \(P_{C,t}/P_{0,t}\) density for \(\mathcal Q_R\)-almost every component. Squared martingales converge in \(L^1\), and the factors \(e^{-tM_I}\) converge uniformly in \(C\) because the rate tail is summable. Conditional expectations and linear projections converge separately in \(L^2\). Passing VPR27 and subtracting its constant-one density moment proves, for every fixed \(R,t<\infty\),
\[
 \boxed{\qquad
 \mathsf A_R(t)=L_R(t)+\mathfrak E_R(t),\qquad
 H_R(t)-L_R(t)=\mathfrak D_R(t)+\mathfrak E_R(t).
 \qquad} \tag{VPR30}
\]
Their difference was not presumed monotone during record exhaustion. VPR26 and VPR30 prove VPR5.

## 6. Fixed compact natural strengths and actual output TV

A zero plane rate must not be divided out of a bulk target. Use instead the already available full-bulk positive rates
\[
 q_{b,i}=w_R(i)/\lambda_R,\quad
 K_b=\sqrt{q_b}\,G\sqrt{q_b},\quad
 u_i=\sqrt{\lambda_Rw_R(i)},\quad v=K_b^{1/2}u .
\]
At every fixed \(R\), these are bounded-operator or square-summable objects and \(\|v\|_2^2=V_R\). Define
\[
 \mathsf D_R=\operatorname{diag}(q_i/q_{b,i}),\qquad
 B_R=K_b^{1/2}\mathsf D_RK_b^{1/2}.
\]
The multiplier \(\mathsf D_R\) is bounded at each fixed \(R\): it is zero off the plane and \(O_\zeta(R)\) on it, since \(\zeta(z)e^{|z|^2/2}\) is bounded. Its norm is not uniformly bounded in scale. Nevertheless
\[
 \|B_R\|
  =\|\sqrt{\mathsf D_R}K_b\sqrt{\mathsf D_R}\|
  =\|\sqrt q\,G_P\sqrt q\|=1 .
\]
The nonzero operator-norm equality is the elementary \(A^*A/AA^*\) identity with \(A=\sqrt{\mathsf D_R}K_b^{1/2}\); it does not assume commutation. The exact finite-\(R\) linear formula of [FP16], or the quadratic minimization in Section 4, gives
\[
 H_R(t)=\frac{\langle v,(I+tB_R)^{-1}v\rangle}{V_R}
       =\int_{[0,1]}(1+t\ell)^{-1}\nu_R(d\ell),
 \tag{VPR31}
\]
where \(\nu_R\) is the spectral probability at \(v/\sqrt{V_R}\). A zero atom is allowed. Only this exact algebraic formula from [FP] is used with the growing multiplier; its uniform bounded-multiplier error estimate is not applied to \(\mathsf D_R\).

The first/two-visit identities [NW21, NW20], passed at fixed \(R\) as in Section 5, give
\[
 \begin{split}
 E_{\mathcal Q_R}M_R
   &=\frac{F_w^{\mathsf T}qF_w}{V_R}
     =\frac{\langle v,B_Rv\rangle}{V_R}\le1,\\
 E_{\mathcal Q_R}(M_R^2+\Gamma_R^{\rm pl})
   &=\frac{2F_w^{\mathsf T}qGqF_w}{V_R}
     =\frac{2\langle v,B_R^2v\rangle}{V_R}\le2 .
 \end{split} \tag{VPR32}
\]
All sums contain repeated physical coordinates. Their fixed-radius passage uses the bounds \(M_R\le\sum q\) and \(\Gamma_R^{\rm pl}\le(\sum q)^2\), with deterministic tails; those bounds are not treated as scale-uniform moment estimates.

Here is the scalar continuation argument with its quantifiers. On any chosen same-SQ branch with \(\delta_R\to0\), the laws of \(M_R\) are tight by VPR32, and the \(\nu_R\) are probabilities on compact \([0,1]\). From any sequence select a jointly weakly convergent subsequence
\(\operatorname{Law}(M_R)\Rightarrow\eta\), \(\nu_R\Rightarrow\nu\).
Let \(\rho\) be the law of \(\Lambda E_0\), where \(\Lambda\sim\nu\) and \(E_0\sim\operatorname{Exp}(1)\) are independent. VPR26 and VPR31 show that \(\eta,\rho\) have equal Laplace transforms on \(0<t<t_\zeta\).

This identifies the laws by the same elementary argument as [FP23–25; SC]. A probability Laplace transform is real analytic in a neighborhood of each \(t>0\); expansion at \(t\) is dominated by \(e^{-(t-|h|)x}\le1\) for \(|h|<t\). Equality on an open interval extends to all positive \(t\). Equality at positive integers and equality of total mass identify the moments of the pushforwards by \(x\mapsto e^{-x}\) on \([0,1]\); polynomial approximation identifies these probabilities and hence their original laws. Thus \(\eta=\rho\). The moving spectral law, not a fixed limiting covariance, is sufficient.

Both transforms \(H_R,L_R\) are one-Lipschitz on \(t\ge0\), by their means in VPR31–32. The subsequence argument and a compactness argument in the time variable therefore prove
\[
 \sup_{0\le t\le T}[H_R(t)-L_R(t)]\to0
                         \quad\text{for each fixed }T<\infty .
 \tag{VPR33}
\]
For example, any contrary sequence of bad \(t_R\in[0,T]\) has a convergent subsequence; the common weak limits and the Lipschitz estimates contradict its positive discrepancy. No rate for this extension beyond the small interval is claimed. VPR30 proves the first line of VPR6.

The actual TV assertion uses only the paid damped moment and a mass cutoff. For every \(K>0\) and \(0\le t\le T\), conditional Cauchy–Schwarz and VPR32 give
\[
 \begin{split}
 E_{\mathcal Q_R}d_{\rm TV}(P_{C,t},P_{0,t})
 &\le \tfrac12e^{TK/2}\sqrt{\mathfrak E_R(t)}
          +\mathcal Q_R(M_R>K)\\
 &\le \tfrac12e^{TK/2}\sqrt{\mathfrak E_R(t)}+2/K^2 .
 \end{split} \tag{VPR34}
\]
On \(M_R\le K\) the survival factor is at least \(e^{-TK}\); on its complement TV is at most one. The joint TV equals this average because both joint laws have the same countable geometry marginal. First let \(R\) tend along the specified branch with \(T,K\) fixed, then let \(K\to\infty\). This proves the second line of VPR6, without an undamped chi-square or exponential-mass estimate.

## 7. One scalar mass corollary and its limits

Write \(\rho_R=\operatorname{Law}(\Lambda_RE_0)\), \(\Lambda_R\sim\nu_R\). The preceding argument gives
\(d_{\rm BL}(\operatorname{Law}_{\mathcal Q_R}M_R,\rho_R)\to0\).
The already proved original-law [NP1] mean, \(E\Gamma_R^{\rm pl}\le C_\zeta\delta_R^{1/36}\), and VPR32 give additionally
\[
 E M_R^2-2\int\ell^2\nu_R(d\ell)=-E\Gamma_R^{\rm pl}\longrightarrow0 .
\]
On each convergent subsequence from Section 6, this is convergence of the second moment to that of the same weak limiting law \(\rho\). Truncation of \(x^2\) then gives the usual \(W_2\) convergence criterion. The comparison laws \(\rho_R\) have uniformly bounded moments of every fixed order because \(0\le\Lambda_R\le1\). Applying the triangle inequality along such subsequences proves
\[
 W_2\big(\operatorname{Law}_{\mathcal Q_R}M_R,\rho_R\big)\longrightarrow0 .
 \tag{VPR35}
\]
This is one naturally calibrated plane ray. It is not a joint spectral representation for noncommuting observer profiles, a whole-record process law, or a \(W_3\) assertion. The scalar rigidity mechanism is credited to the prior sources; the new input is its natural-plane actual-error control. In particular no zero-atom exclusion, inverse spectral moment, or exponential tail is borrowed from a full-bulk spectral law.

## 8. What is bypassed in the matched-density route

A legal finite genuine-domain diagnostic explains why separately Gaussianizing every descendant would require an additional estimate. Take a finite induced domain consisting only of isolated sites in an even sublattice of the plane, inside a fixed positive patch of \(\zeta\). Its spins are independent fair signs at the same original coupling value on the ambient lattice; all its induced interactions are absent. For one retained site put \(s_i=tq_i\). Its true output is \(\sqrt{s_i}\sigma_i+Z_i\), with covariance-matched Gaussian variance \(1+s_i\).

The fourth probabilists' Hermite coefficient after whitening is
\(-2s_i^2/(1+s_i)^2\). Orthogonality of the coordinate fourth Hermite polynomials, whose squared Gaussian norm is \(4!=24\), yields
\[
 \chi^2(p_H\Vert g_H)
       \ge \frac16\sum_{i\in H}\frac{s_i^4}{(1+s_i)^4}.
 \tag{VPR36}
\]
This exact necessary term uses only the original independent-spin induced model. On a positive patch with order \(R^2\) such sites and fixed positive \(t\), it is at least
\(c_{\zeta,t}R^6/\lambda_R^4\) on the SQ tail. The inherited bounds alone do not make this expression vanish: they do not assert \(\lambda_R/R^{3/2}\to\infty\). This is not a claim that such domains occur typically under \(\mathcal Q_R\), nor a counterexample on a critical defect-zero branch. It isolates a missing premise in a proposed uniform-domain matched approximation.

In contrast, the purely deleted-coordinate diagonal fourth contribution is cheap under the original geometry. The unchanged occupation identity gives
\[
 E_{\mathcal Q_R}\sum_{i\in C}q_i^4
  =\sum_iq_i^4F_w(i)^2/V_R
  \le(\sup_iq_i)^3E_{\mathcal Q_R}M_R
  \le C_\zeta(R/\lambda_R)^3\longrightarrow0 .
 \tag{VPR37}
\]
Root supplied this cancellation observation. It alone says nothing about all exterior cumulant changes or a true-output denominator. The proof of VPR5–6 uses the semigroup remainder and the exact two nonnegative residuals, and does not require completing that separate matched-density program.

## 9. Source, authorship, and remaining boundary

The finite kernels, complete-component Markov factorization, commuting query algebra and marked Laplace theorem are prior [DS] results; [ID] supplies the actual critical finite-hole laws, summable rates, full-history/marked-record TV and source-tail passage. The new work does not relabel either construction as new. [NW] supplies the exact current covariance response, all-label two-visit identity and true-output covariance decomposition. [CLK] supplies exactly its finite fourth comparison. [NP] supplies the genuine plane normalization and lattice estimates, the weak-\(L^{4/3}\) cutoff method and its original mean bound. Its own complete review is read with its final binding and limits.

Current_six_degree_continuation developed the natural-plane semigroup route, the squared-loss/current identification, the signed-source envelope and unnormalized descendant fourth/cutoff budget, the fixed-radius output construction and the present manuscript. Root independently reconstructed and supplied the useful exact quadratic-deletion/Duhamel formulation, requested the descendant and repeat-label gates, supplied the old bulk-operator representation with the growing fixed-radius multiplier for compact-strength continuation, and supplied the deleted-coordinate diagnostic VPR37. These are author-side mathematical contributions. Root cannot serve as this new manuscript's independent reviewer.

Current_six_degree_continuation earlier authored [ID], IHR and CT, and completed disclosed independent reviews of DO, SHF, DX and FP. Those historical roles are retained; this is a new author manuscript and gives no new independent-review vote to any ancestor. [FP]'s scalar method and exact fixed-radius linear formula are credited, while its bounded-bulk uniform estimate is not extended by assertion. The complete newly read [SC] and its review concern full bulk rates; their scalar spectral argument is overlapping background, and their bulk high-moment conclusions are not natural-plane inputs. SC credits an earlier peer MS spectral publication; this text does not claim a new priority audit of that unrefetched source.

All direct source identities, the exact pinned versions, complete versus selected rereading ranges, and the earlier retained audit scopes are in the companion source ledger. No numerical search, new mathematical checker, posterior-field reset, general high-cumulant sign theorem or unproved exponential tail is used. Hash computations establish artifact identity only. The actual nonlocal law comes from the credited complete-current construction, not from convergence of spin cylinders alone.

Every full-source, outer-domain, complete-current and complete-observer limit is completed at fixed \(R\). The subsequent limit stays on the specified SQ and is conditional on \(\delta_R\to0\). Each \(T\) is fixed before that limit. The proof supplies neither control uniform as \(T\to\infty\) nor a comparison with the completely revealed hard plane. It does not identify a one-color native odd component with the pair-plus-vacuum component \(C\), and it does not provide an original native positive gain. These remain possible later interfaces, not consequences silently appended to VPR5.

[NP]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md
[NPR]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-natural-plane-deletion-moments-batch17.md
[DS]: https://github.com/TheorySwampland/ising-model/blob/dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/deletion-semigroup-marked-laplace.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[CLK]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
[FP]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-profile-output-and-occupation-resolvents.md
[SC]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/spectral-component-mass-law.md
