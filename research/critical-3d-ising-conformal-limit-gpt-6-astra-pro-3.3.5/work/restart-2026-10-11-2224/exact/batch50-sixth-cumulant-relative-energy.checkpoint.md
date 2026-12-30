# A sharp relative sixth-cumulant energy at zero field

2026-10-09 UTC. Ising 3.3.5, development 50. Authors: complex_strip_author, root, and same_component_moment_check41. The child derived and checked the complete contractions and developed the second-generator curvature calculation; root independently derived and checked both calculations, the original Gram corollary, and the fixed-scale passage. These are author contributions, not independent review votes. This manuscript is an unfrozen author checkpoint pending a separate complete nonauthor review.

For a finite zero-field ferromagnetic pair Ising model, keep the full nonnegative source \(X=\sum_xw_x\sigma_x\), fixed observation rates \(q\), and \(q_iF_i\le\alpha w_i\), where \(F_i=E_0X\sigma_i\). With \(s_i=\sqrt{q_i}\sigma_i\), the complete ordered tensors satisfy
\[
 \boxed{\quad
 \|\kappa_{6,0}(X,s^{\otimes5})\|_{\rm HS}^2
 \le(28\alpha^2+36\rho^2)
       \|\kappa_{4,0}(X,s^{\otimes3})\|_{\rm HS}^2
 \le64\alpha^2
       \|\kappa_{4,0}(X,s^{\otimes3})\|_{\rm HS}^2 .
 \quad}                                                   \tag{SE1}
\]
Here \(\rho\) is the covariance operator norm on the source-active observation block; adaptation gives \(\rho\le\alpha\). The constant \(64\) is attained by one spin. The proof uses the already adopted fourth-Ursell coupling monotonicity, including repeated pins; it does not adopt a new higher-order sign theorem.

SE1 also bounds a previously unpaid **initial** deletion-fourth Gram average in the unchanged original root law. At each fixed real \(R\ge1\), it passes to the original critical free-state Gaussian full source and complete zero-field tensor, with the original \(q=w/\lambda_R\) and \(V_R\). Finite-model consequences identify the initial actual fifth-cumulant diffusion energy and give the sharp initial fourth-energy curvature bound \(0\le\mathcal E_4''(0)\le148\alpha^2T_0\). No common positive-time interval, moving-source relative budget, or solution of the original three-dimensional non-Gaussian conformal scaling-limit problem is proved.

## 1. Model, all source sites and zero channels

Let \(\Lambda\) be finite and loopless, with finite pair couplings \(J_{uv}\ge0\) and zero external field. A missing edge means zero coupling. Fix
\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\quad w_x\ge0,\quad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F_i=E_0X\sigma_i,\quad
 V=E_0X^2,\quad q_i\ge0,\quad q_iF_i\le\alpha w_i,\quad\alpha\ge0 .
                                                               \tag{SE2}
\]
Unobserved sites have \(q_i=0\). All source sites remain in \(X\), including sites outside the observation set. The rates and source coefficients are held fixed throughout every derivative below. Values of \(F\) or \(\lambda\) used in outside weights are those of the base model; no coupling-dependent rate normalization is differentiated.

Define \(s_i=\sqrt{q_i}\sigma_i\) on all of \(\Lambda\). Restrict only \(f,A\) and weighted tensor indices to the source-active set \(I_*=\{i:q_i>0,F_i>0\}\), and put
\[
 f_i=\sqrt{q_i}F_i,\qquad
 A_{ij}=\sqrt{q_iq_j}\,G_{ij},\qquad \rho=\|A\|_{\rm op}.
                                                               \tag{SE3}
\]
This restriction deletes only zero tensor coordinates. A zero-rate slot vanishes. If \(F_i=0\), the positive-coupling connected component of \(i\) contains no positive source weight: \(G_{ix}>0\) along every positive-coupling path, while distinct such components factor. Every joint cumulant containing one full \(X\) and a spin from a source-free component is therefore zero. Its observations remain part of the original experiment; they carry no source cumulant.

The following old source comparison and Schur estimate are included to fix their precise scope:
\[
 (Af)_i=\sqrt{q_i}\sum_{j\in I_*}G_{ij}q_jF_j
       \le\alpha\sqrt{q_i}\sum_{x\in\Lambda}G_{ix}w_x
       =\alpha f_i,\qquad \rho\le\alpha .                       \tag{SE4}
\]
For the last claim \(A\) is symmetric and entrywise nonnegative, and \(f_i>0\). Apply
\(2|v_iv_j|\le v_i^2f_j/f_i+v_j^2f_i/f_j\) in its quadratic form and use \(Af\le\alpha f\). Also \(A\) is a covariance matrix and hence positive semidefinite.

Define symmetric tensors on their observed slots by
\[
 a_{ijk}=-\kappa_{4,0}(X,s_i,s_j,s_k),\qquad
 P_{ijkl}=-\kappa_{4,0}(s_i,s_j,s_k,s_l),\qquad
 H_{abcde}=\kappa_{6,0}(X,s_a,s_b,s_c,s_d,s_e),\qquad
 T_0=\|a\|_{\rm HS}^2 .                                        \tag{SE5}
\]
All sums are over ordered occurrence labels; coincident physical sites are included. The old repeated-label fourth-cumulant sign gives \(a,P\ge0\) entrywise. If \(I_*\ne\varnothing\), the repeated-spin identity gives
\(a_{iii}=2q_i^{3/2}F_i>0\), so \(T_0>0\). If \(I_*=\varnothing\), all one-source tensors below are zero and no division by \(T_0\) is made. In particular this covers \(\alpha=0\) and the zero-source case.

For a vector \(v\), let \(P(v)_{cde}=\sum_i v_iP_{icde}\), and define
\[
 b=P(f),\qquad S=\langle a,P(Af)\rangle_{\rm HS},\qquad
 M=\langle a,A_1^2a\rangle_{\rm HS},                            \tag{SE6}
\]
where \(A_1^2\) acts on the first of the three symmetric slots of \(a\). The auxiliary source for \(b\) is
\(X_1=\sum_{i\in I_*}f_is_i=\sum_{i\in I_*}q_iF_i\sigma_i\).
Its physical coefficients, extended by zero elsewhere, satisfy \(0\le qF\le\alpha w\). Source linearity through the nonnegative fourth kernel therefore gives
\[
 0\le b\le\alpha a,\qquad
 0\le P(Af)\le\alpha b,\qquad
 S\le\alpha^2T_0,\qquad M\le\rho^2T_0 .                        \tag{SE7}
\]
This comparison includes every unobserved positive source coefficient in the upper bound by \(\alpha X\). It does not replace \(X\) or \(V\) by the auxiliary source.

## 2. The previously adopted fourth-order input also signs \(H\)

The external input is the \(k=2\) case of Camia--Jiang--Newman, [Theorem 1](https://arxiv.org/html/2207.12247v2): in a finite zero-field ferromagnetic pair model, \(-\kappa_4\) is nondecreasing in every coupling, with repeated physical pins expressly allowed. This is the same premise already adopted in [HM6--7](../../gram-component-second-moment.md). Only the defining finite model and this theorem's \(k=2\) consequence are used here.

For completeness retain the original root representation from [RP1--3](../../root-pair-posterior-budget.md). Normalize the finite partitions by
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\},
 \qquad Z_\varnothing=1 .
\]
Let \(W_{xk}(C)\) be the original two-current weight on \(C\), with sources
\((\{x\}\mathbin{\triangle}\{k\},\varnothing)\), complete union connected on \(C\), and both physical marks retained. Put \(M_{X,k}(C)=\sum_xw_xW_{xk}(C)\). For \(F_k>0\), define
\[
 \zeta_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\qquad
 Q_k(C)=\frac{M_{X,k}(C)\zeta_C^2}{F_k},\qquad
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}{\zeta_C}.
                                                               \tag{SE8}
\]
The current weights are \(\prod_eJ_e^{n_e}/n_e!\); if \(x=k\), the root is still marked even though its parity source cancels. In particular \(W_{kk}(\{k\})=1\). The old partition decomposition normalizes \(Q_k\), and the same law gives
\[
 \operatorname{Cov}_{h(z)}(X,s_k)=f_kE_{Q_k}R_C(h(z))^2,
 \qquad h_i(z)=\sqrt{q_i}z_i .                                 \tag{SE9}
\]
The field is zero outside the chosen weighted coordinates. No current or source normalizer in SE8 is changed as a function of the field.

Extend each complement observable by zero on \(C\), and write
\[
 B_C(i,j)=\operatorname{Cov}_0(s_i,s_j)
       -\operatorname{Cov}^{\Lambda\setminus C}_0
                    (\widetilde s_i,\widetilde s_j),
\]
\[
 D_C(i,j,l,m)=
 -\kappa_{4,0}^{\Lambda}(s_i,s_j,s_l,s_m)
 +\kappa_{4,0}^{\Lambda\setminus C}
       (\widetilde s_i,\widetilde s_j,\widetilde s_l,\widetilde s_m).
                                                               \tag{SE10}
\]
Here \(B_C\ge0\) entrywise by the old zero-field domain comparison. The sign \(D_C\ge0\) has two cases. If all pins are outside \(C\), lower all couplings touching \(C\) to zero and use the stated fourth-order monotonicity; the outside marginal then is the induced complement law. If a pin is in \(C\), one complement argument is zero, and the old full-model fourth sign suffices. Four equal deleted pins give \(D_C(i,i,i,i)=2q_i^2\); they are not independent-spin zero cumulants. The unqualified vanishing sentence in the paper's Remark 1 is not used for colliding pins.

At zero field, \(\log R_C\) is even, its second derivative is \(-B_C\), and its fourth derivative is \(D_C\). The old HM7 calculation thus gives
\[
 \partial_{ijlm}R_C^2(0)
 =2D_C(i,j,l,m)+4\{B_C(i,j)B_C(l,m)
                  +B_C(i,l)B_C(j,m)+B_C(i,m)B_C(j,l)\}.
                                                               \tag{SE11}
\]
Differentiating SE9 four times gives \(H\ge0\) entrywise. All derivative occurrences, including overlaps with the root, are included. This use of HM7 needs no adaptation assumption and no new sixth-order sign premise. We do not assert that \(B_C\) is positive semidefinite.

## 3. A coupling cut with all eight terms

Take distinct physical sites \(u\ne v\) and four labelled odd linear spin observables \(Y_1,\ldots,Y_4\) whose coefficients are fixed. Direct finite partition differentiation gives
\[
 \begin{aligned}
 \partial_{J_{uv}}\kappa_{4,0}(Y_1,Y_2,Y_3,Y_4)
 ={}&\kappa_{6,0}(Y_1,Y_2,Y_3,Y_4,\sigma_u,\sigma_v)\\
 &+\sum_{\nu=1}^4
 \{\operatorname{Cov}_0(Y_\nu,\sigma_u)
      \kappa_{4,0}(Y_1,\ldots,\widehat Y_\nu,\ldots,Y_4,\sigma_v)\\
 &\hspace{35mm}+
   \operatorname{Cov}_0(Y_\nu,\sigma_v)
      \kappa_{4,0}(Y_1,\ldots,\widehat Y_\nu,\ldots,Y_4,\sigma_u)\}.
 \end{aligned}                                                 \tag{SE12}
\]
To see every term, add separately labelled auxiliary fields for the \(Y_\nu\) and let \(K\) be the log partition. Then
\(\partial_{J_{uv}}K=\partial_u\partial_vK+
(\partial_uK)(\partial_vK)\).
Four auxiliary derivatives of the first term give \(\kappa_6\). At zero field the product retains just the four \(1+3\) and four \(3+1\) splits, since all other splits contain an odd cumulant. Distinct labels, not distinct physical positions, determine these splits.

For nonnegative coefficients in the four \(Y_\nu\), the left side of SE12 is nonpositive by the \(k=2\) theorem and source linearity. If \(uv\) is absent or has coupling zero, add that pair and use the right coupling derivative. The finite partition is analytic in the coupling near zero, so this one-sided derivative is the derivative displayed in SE12. Neither adaptation along the perturbation nor an updated observation rate is required.

If \(u=v\), use the exact identity
\(\partial_u^2K+(\partial_uK)^2=1\), a consequence of \(\sigma_u^2=1\). Four auxiliary derivatives give
\[
 \kappa_{6,0}(Y_1,Y_2,Y_3,Y_4,\sigma_u,\sigma_u)
 =-2\sum_{\nu=1}^4\operatorname{Cov}_0(Y_\nu,\sigma_u)
     \kappa_{4,0}(Y_1,\ldots,\widehat Y_\nu,\ldots,Y_4,\sigma_u).
                                                               \tag{SE13}
\]
This is HM9 in unweighted coordinates. It is an equality from a repeated spin, not a derivative with respect to a self-loop coupling.

Apply SE12 to the physical pair \((a,b)\), with remaining observables \(X,s_c,s_d,s_e\), and multiply by \(\sqrt{q_aq_b}\). SE13 covers \(a=b\). In both cases,
\[
 \begin{aligned}
 H_{abcde}\le{}&
 f_aP_{bcde}+f_bP_{acde}\\
 &+A_{ac}a_{bde}+A_{bc}a_{ade}
  +A_{ad}a_{bce}+A_{bd}a_{ace}\\
 &+A_{ae}a_{bcd}+A_{be}a_{acd}.
 \end{aligned}                                                 \tag{SE14}
\]
For coincident \(a=b\) this bound is an equality with the corresponding duplicate terms. Other physical collisions are already permitted by SE12--13.

## 4. Contracting the edge already present in the weight

Set
\[
 T_f=\sum_{abcde}H_{abcde}f_aP_{bcde},\qquad
 T_A=\sum_{abcde}H_{abcde}A_{ab}a_{cde}.
                                                               \tag{SE15}
\]
Multiply SE14 by the nonnegative \(H_{abcde}\), sum over all five indices, and use symmetry of the five observed slots. This gives
\[
 \|H\|_{\rm HS}^2\le2T_f+6T_A.                                \tag{SE16}
\]

For \(T_A\), apply SE14 with the same coupling pair \((a,b)\) that appears in its weight \(A_{ab}\). Each \(fP\) term equals \(S\); for instance
\[
 \sum_{abcde}A_{ab}a_{cde}f_aP_{bcde}
 =\sum_{cde}a_{cde}P(Af)_{cde}=S .
\]
Each of the six covariance terms equals \(M\), up to permutation of the symmetric three slots. A representative contraction is
\[
 \sum_{abcde}A_{ab}a_{cde}A_{ac}a_{bde}
 =\sum_{bcde}(A^2)_{bc}a_{cde}a_{bde}
 =M .
\]
Consequently
\[
 T_A\le2S+6M .                                                 \tag{SE17}
\]
The two covariance factors meet on an index, producing \(A^2\) on a tensor slot. This calculation has no factor \(\operatorname{Tr}A^2\) or observation count.

For \(T_f\), expand the full source as \(\sum_{x\in\Lambda}w_x\sigma_x\) before the second coupling cut. For each physical \(x\), apply SE12 to \((x,a)\) and to the four remaining pins \(s_b,s_c,s_d,s_e\), multiply by \(w_x\sqrt{q_a}\), and sum over **all** \(x\). The \(x=a\) term uses SE13. The result is
\[
 H_{abcde}\le
 \sum_{r\in\{b,c,d,e\}}
 \left\{
 f_rP_{a,\{b,c,d,e\}\setminus r}
 +A_{ar}a_{\{b,c,d,e\}\setminus r}
 \right\}.                                                     \tag{SE18}
\]
The displayed set notation refers to labelled occurrences, so removal of \(r\) removes one occurrence even when several physical values agree. No observation rate for \(x\) is introduced; unobserved source sites contribute to the same full \(f_r\) and \(a\).

After multiplication by \(f_aP_{bcde}\) and complete summation, the four first terms in SE18 each equal \(\|b\|_{\rm HS}^2\), while the four second terms each equal \(S\). For example,
\[
 \sum_{abcde}f_aP_{bcde}f_bP_{acde}
 =\sum_{cde}b_{cde}^2,\qquad
 \sum_{abcde}f_aP_{bcde}A_{ab}a_{cde}=S .
\]
Thus
\[
 T_f\le4\|b\|_{\rm HS}^2+4S .                                 \tag{SE19}
\]
Combining SE16--19 gives the more precise intermediate estimate
\[
 \boxed{\quad
 \|H\|_{\rm HS}^2
 \le8\|b\|_{\rm HS}^2+20S+36M
 \le(28\alpha^2+36\rho^2)T_0
 \le64\alpha^2T_0 .
 \quad}                                                        \tag{SE20}
\]
There is no division by \(T_0\) in this proof. It therefore also proves the asserted zero-channel cases.

For sharpness, take one spin, \(X=w\sigma\), \(w>0\), and \(s=\sqrt q\,\sigma\), \(q>0\). Then
\[
 a=2wq^{3/2},\quad P=2q^2,\quad H=16wq^{5/2},\quad
 \alpha=\rho=q,\quad b=q a .
\]
All intermediate inequalities in SE20 are equalities, and
\(\|H\|^2=64\alpha^2T_0\). In particular \(q=1\) gives equality in the original adapted class. This sharpness is for the finite theorem, not a claim of saturation by the original critical lattice.

## 5. The original initial deletion-fourth Gram cost

Retain the finite \(Q_k\), \(B_C\), and \(D_C\) of SE8--11. If \(T_0>0\), the old RP/GM measure is
\[
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
                                                               \tag{SE21}
\]
An active root lies in both complete components and has
\(g_k(C,D)\ge q_k^2>0\). The identity
\(a_k=2f_kE_{Q_k}B_C\) makes SE21 a probability measure. It retains the square of the original \(Q_k\) mean.

Define the complete four-index deletion part of the sixth tensor by
\[
 (H_D)_{kijlm}=2f_kE_{Q_k}D_C(i,j,l,m).
\]
SE11 and the nonnegative entries show \(H=H_D+N\) with \(H_D,N\ge0\), so \(\|H_D\|^2\le\|H\|^2\). Exact expansion of the square gives
\[
 \boxed{\quad
 E_{\Pi_0}
 \frac{\langle D_C,D_D\rangle_{\rm HS}}{g_k(C,D)}
 =\frac{4\sum_k f_k^2
       E_{Q_k\otimes Q_k}\langle D_C,D_D\rangle_{\rm HS}}{T_0}
 =\frac{\|H_D\|_{\rm HS}^2}{T_0}
 \le28\alpha^2+36\rho^2\le64\alpha^2 .
 \quad}                                                        \tag{SE22}
\]
The numerator's inner product sums all four ordered derivative slots. The two components remain independent under \(Q_k\otimes Q_k\) before the original Gram weighting; no rootwise Jensen inequality is used. If no active root exists, use only the unnormalized zero tensors, not SE21--22.

This pays an initial mean-square deletion-fourth cost. It does not replace \((E_{Q_k}D_C)^2\) by \(E_{Q_k}D_C^2\), and \(\Pi_0\) is not the actual posterior component law. No positive-time joint likelihood or signed posterior Hessian in RP5 is estimated here. This current-law corollary is finite; the ordinary-tensor passage next does not by itself construct or pass its countable \(\Pi_0\) integral.

## 6. The unchanged complete zero-field tensors at every fixed real scale

Return to the original critical free state \(\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\). For each fixed real \(R\ge1\), keep exactly
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 F_{R,i}=E_0X_R\sigma_i,\quad
 \lambda_R=(G*w_R)_0,\quad
 q_{R,i}=\frac{w_R(i)}{\lambda_R},\quad V_R=E_0X_R^2 .
                                                               \tag{SE23}
\]
The previously proved Gaussian convolution maximum in DE20/FD22--23 gives
\(F_{R,i}\le\lambda_R\). In particular \(q_{R,i}F_{R,i}\le w_R(i)\).
Also \(W_R=\sum_xw_R(x)<\infty\), \(\lambda_R\ge1\), and
\(\sum_iq_{R,i}=W_R/\lambda_R<\infty\). No power law or new infrared estimate is used.

Let \(H_n\uparrow\mathbb Z^3\) be genuine finite free boxes. Use their free spin laws, the full box sources
\(X_n=\sum_{x\in H_n}w_R(x)\sigma_x\), and the same original rates \(q_{R,i}\) on all observed sites in \(H_n\). Zero-field GKS and source nonnegativity give
\[
 F_i^{(n)}=\sum_{x\in H_n}w_R(x)G_{H_n}(x,i)
 \le F_{R,i},\qquad q_{R,i}F_i^{(n)}\le w_R(i).
                                                               \tag{SE24}
\]
Thus SE20 applies with \(\alpha=1\) on every box, without a box-dependent \(\lambda\). Observation sets \(I_n\subseteq H_n\) increasing to the full lattice also work; \(X_n\) still includes the unobserved source sites in \(H_n\).

Here are the needed limit details. For each fixed tuple and fixed source site, the finite-spin cumulant converges by the free-state cylinder limit. The finite partition formula for an \(m\)-cumulant bounds its absolute value on spins by
\[
 C_m=\sum_{\pi\in\mathcal P_m}(|\pi|-1)!<\infty .
 \]
Extend source summands outside \(H_n\) by zero. For each fixed source site \(x\), its summand converges by the cylinder limit, and its absolute value is at most \(C_mw_R(x)\), a summable dominator independent of \(n\). Dominated convergence over all source sites proves the convergence of each fixed one-source fourth or sixth cumulant to that for the same full \(X_R\), including repeated pins.

For fourth cumulants an explicit zero-field bound is enough:
\[
 |\kappa_{4,0}(X_n,\sigma_i,\sigma_j,\sigma_k)|
 \le4W_R .
\]
Indeed the four terms of its centered moment expansion each have absolute value at most \(W_R\). Extend each finite tensor by zero outside its observation set. Its squared weighted entries are dominated by
\(16W_R^2q_{R,i}q_{R,j}q_{R,k}\), a summable array. Dominated convergence gives
\(T_0^{(n)}\to T_{4,R}\), the full original fourth-square sum. Fatou on the nonnegative complete sixth-square sum and SE20 now yield
\[
 \boxed{\quad
 T_{6,R}:=\sum_{i_1,\ldots,i_5}
       q_{R,i_1}\cdots q_{R,i_5}
       \kappa_{6,0}(X_R,\sigma_{i_1},\ldots,\sigma_{i_5})^2
 \le64\,T_{4,R},
 \qquad R\ge1 .
 \quad}                                                        \tag{SE25}
\]
The full variance is retained:
\(T_{4,R}=6V_RJ_3(R)\), hence \(T_{6,R}/(6V_R)\le64J_3(R)\).
This argument uses only ordinary zero-field tensors and fixed-\(R\) summability. It does not exchange a time derivative with an infinite observation limit, assert a uniform-in-\(R\) convergence rate, or replace the full observation record by a free model on its observed sites.

## 7. A finite actual diffusion tangent

Fix one finite model from SE2 and keep its entire actual Gaussian experiment. In Brownian form observe
\[
 O_i(u)=u s_i+\mathcal B_i(u),\qquad
 h_i(u)=\sqrt{q_i}\,O_i(u),
 \]
with independent Brownian noises independent of the same original spin sample. At fixed \(u>0\), \(O(u)/\sqrt u\) has exactly the original law
\(Y_i(u)=\sqrt{u q_i}\sigma_i+Z_i\).
The posterior is the Ising law with fields \(h(u)\). Pure-noise and source-free observation coordinates are retained, with zero contributions to the one-source tensors.

Set
\[
 Z_{abcd}(z)=\kappa_{5,h(z)}(X,s_a,s_b,s_c,s_d),\qquad
 \mathcal E_5(u)=E_{\rm actual}\|Z(O(u))\|_{\rm HS}^2 .
\]
The old PM25--26 innovations calculus, equivalently the generator
\(\mathscr L=\tfrac12\Delta_z+m_s(z)\cdot\nabla_z\) for \(O\) in its own filtration, applies to these bounded finite-model cumulants. Their needed field derivatives are bounded as well, since each is a cumulant of fixed bounded observables. Thus the right derivative of the expected squared tensor at zero is justified directly by Itô and dominated convergence.

Zero-field parity gives \(Z(0)=0\), and
\(\partial_{z_l}Z_{abcd}(0)=H_{abcdl}\).
In \(\mathscr L\|Z\|^2(0)\), every term containing \(Z(0)\) vanishes, leaving exactly the squared gradient. Consequently
\[
 \boxed{\quad
 \mathcal E_5'(0)=\|H\|_{\rm HS}^2
 \le(28\alpha^2+36\rho^2)T_0,\qquad
 \lim_{T\downarrow0}\frac1{T^2}
       E_{\rm actual}\int_0^T
       \|\kappa_{5,h(u)}(X,s^{\otimes4})\|_{\rm HS}^2\,du
 =\frac{\|H\|_{\rm HS}^2}{2}
 \le32\alpha^2T_0 .
 \quad}                                                        \tag{SE26}
\]
This is a fixed finite-model derivative and integral tangent under the same actual output law. Its \(o(T^2)\) remainder is not asserted to be uniform over models, observation sets, or scales. No common \(\delta>0\) or positive-time relative upper bound follows. The argument does not assume convergence of an observation-time Taylor series.

## 8. The sharp finite initial fourth-energy curvature

In the same finite actual experiment let
\(K_{abc}(z)=\kappa_{4,h(z)}(X,s_a,s_b,s_c)\) and
\(\mathcal E_4(u)=E_{\rm actual}\|K(O(u))\|_{\rm HS}^2\).
Write \(A_j\) for \(A\) on slot \(j\in\{1,2,3\}\). The old PM26--27 generator and zero-field parity give
\[
 \mathscr LK(0)=U:=b+\sum_{j=1}^3A_ja,\qquad
 \mathscr L^2K(0)=-N,                                         \tag{SE27}
\]
where the complete second expression is
\[
 \begin{aligned}
 N={}&2P(Af)+2\sum_{j=1}^3A_jb
       +\sum_{j=1}^3A_j^2a
       +\sum_{j,l=1}^3A_jA_la+\mathcal W,\\
 \mathcal W_{abc}
   ={}&\sum_{i,l}
   \{a_{ail}P_{bcil}+a_{bil}P_{acil}+a_{cil}P_{abil}\}.
 \end{aligned}                                                \tag{SE28}
\]
Every entry of \(U,N\) is nonnegative.

Here is the full product accounting in SE28. PM27 writes \(\mathscr LK\) as the negative of one source-covariance times pure fourth cumulant, three covariance times source-fourth products, and three source-third times pure-third products. At zero, applying \(\mathscr L\) to the first product gives
\(2P(Af)+\sum_jA_jb\).
The next three products together give
\(\sum_jA_jb+\sum_jA_j^2a+\sum_{j,l}A_jA_la\).
Their gradient-product terms vanish because the gradients of second and fourth cumulants are odd cumulants at zero. In the last three products the values themselves vanish, while their gradient products are exactly the three terms of \(\mathcal W\). The diffusion product rule
\(\mathscr L(FG)=F\mathscr LG+G\mathscr LF+\nabla F\cdot\nabla G\)
gives coefficient one for those terms. Thus no eighth-order sign, unaccounted trace, or higher Taylor expansion enters SE28.

The old fixed-matching fourth estimate, including repetitions, is
\(P_{bcil}\le2A_{bi}A_{cl}\).
It follows directly from the one-spin version of SE9, \(P=2A_{bi}E_QB_C\), and \(0\le B_C\le A\) entrywise; a zero matching covariance is interpreted through its zero unnormalized current channel. Hence the first term of \(\mathcal W\) is at most \(2(A_2A_3a)_{abc}\), and the other two terms have the corresponding slot permutations. Consequently
\[
 \|\mathcal W\|\le6\rho^2\|a\|,\qquad
 \|U\|\le(\alpha+3\rho)\|a\|,\qquad
 \|N\|\le(2\alpha^2+6\alpha\rho+18\rho^2)\|a\|.                \tag{SE29}
\]
The norms here are Hilbert--Schmidt norms. The \(18\rho^2\) in the last bound is the sum of the three \(A_j^2\) terms, nine \(A_jA_l\) terms, and the stated six from \(\mathcal W\).

Apply the same actual generator twice to \(\|K\|^2\). At zero, \(K=-a\), \(\nabla K=0\), and its Hessian over the field directions is the complete tensor \(H\). All terms containing \(\nabla K(0)\) vanish, leaving
\[
 \boxed{\quad
 \begin{aligned}
 \mathcal E_4''(0)
 &=\|H\|_{\rm HS}^2+2\|U\|_{\rm HS}^2+2\langle a,N\rangle_{\rm HS}\\
 &\ge0,\\
 \mathcal E_4''(0)
 &\le(34\alpha^2+24\alpha\rho+90\rho^2)T_0
 \le148\alpha^2T_0 .
 \end{aligned}
 \quad}                                                       \tag{SE30}
\]
Finite bounded cumulant derivatives justify both generator applications. For one spin,
\(U=4q a\), \(N=26q^2a\), and \(\|H\|^2=64q^2T_0\), so
\(\mathcal E_4''(0)=148q^2T_0\). This attains SE30 for \(\alpha=\rho=q\).

This is the second derivative in strength at zero under the original actual output law. The old PM29--30 first derivative remains its own prior result. SE30 does not sign the curvature at positive time or give a model-independent bound on a Taylor remainder. No time derivative here is exchanged with the countable observation passage of Section 6.

## 9. Contribution, dependencies and the remaining bridge

The old ingredients are the fourth-cumulant sign, the original root covariance and Gram identities, HM6--7's deletion monotonicity and positive fourth derivative, HM9's repeated-spin identity, the source/Schur comparisons, FD's original Gaussian calibration and free-box limit, and PM's actual innovations generator. Their proofs and credit remain in those earlier texts. The coupling differentiation SE12 is written out here as a direct consequence of that already adopted fourth-order premise, not claimed as a new universal Ursell identity.

The additional estimate is the full ordered sixth-energy contraction SE20, with its sharp dimension-independent constant. Its two distinct choices of the coupling pair give SE17 and SE19 while retaining the physical full source. SE22 pays the corresponding original initial deletion-fourth Gram cost, and SE25 keeps the original fixed-scale infinite source and normalization. SE26 and SE30 are direct quantitative consequences for the previously known PM diffusion and energy flow. They do not re-register PM29--30's nonpositive initial fourth-energy slope.

At positive time the complete sixth tensor is evaluated in a mixed posterior field; the zero-field signs and coupling monotonicity used here do not apply to it. PM28 additionally retains the source-leg and third-cumulant contractions. None is controlled relative to \(T_0\) at positive time by the present proof. The original mean-before-square joint kernel in RP5 and the source-family budget required by PM/CV remain unpaid. The full three-dimensional critical non-Gaussian conformal scaling-limit problem, including its fixed pure-power normalization and full continuum conclusions, remains open.

The directed overlap reading for this development covers the stated HM/RP/FD/PM inputs and the earlier DC trace-fee exploration; it is not a repository-wide or literature-wide priority claim. All calculations above are finite analytic arguments and the specified elementary limits. No mathematical program, enumeration, symbolic checker, simulation, or numerical integration was used. The accompanying source record distinguishes actual bounded reading, author handchecks, and the still-required complete nonauthor review.
