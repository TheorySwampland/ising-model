# Physical generator anchored split budget

Ising 3.3.4. Author-frozen successor to P56 and NPR; independent review is pending. Mathematical authors: audit_native and root. Root selected the original-history question and checked the requested scope; audit_native derived the fixed-generator substitution and wrote this proof. This note does not alter any predecessor.

The contribution is a direct specialization of P56's already proved finite-test-set partition identity. Adding the two fixed physical generating marks pays one additional part of the actual nonsplitting carrier, over all query indices, at at most twice P56's boundary cost. It is not a new partition theorem, a source reset, or a proof that the remaining occupation vanishes.

## 1. Original law and the two existing interfaces

Fix one real Gaussian scale \(R\ge1\) in the original critical nearest-neighbour cubic model. Retain
\[
 w_z=e^{-|z|_2^2/(2R^2)},\quad
 V=\sum_{a,b}w_aw_bG(a,b),\quad
 \lambda_R=\sum_z w_zG(0,z),\quad q_*=\lambda_R^2/V.
 \tag{GAS1}
\]
Also write \(X_R=\sum_z w_z\sigma_z\), \(c_R=E X_R^4/V^2=3-2\delta_R\), and retain the original ordinary budget \(0\le\ell_R\le\delta_R\). The original \(P^{\rm full}\) first draws the **ordered physical** generating pair with probability \(w_aw_bG(a,b)/V\), then the original currents with sources \((a\triangle b,\varnothing)\). Independently it draws the original ordered target pair with probability \(w_xw_yG(x,y)/V\). Equal physical labels remain in both sums. Only current source sets use symmetric difference.

Use the same original nominal NS policy, actual two-colour filtration, stops \(\nu\le T\), cap \(\Lambda\), retained/Far masks and integer-current completion as P56. Set \(B=B_L=Q_L(x)\cup Q_L(y)\), where \(L\) is a nonnegative integer. The complete original generating root \(K\) is exactly P56's root in the union of the two genuine original currents. Neither an auxiliary current nor a fresh spin is added to \(K\).

For a positive-fee query \(i\), let \(H=G\setminus F_i\), \(e=uv\), \(D=H\setminus e\), \(S=S_{1,i}\), and \(S_2=S_{2,i}\). Let \(\eta\) be the actual first-colour heavy answer, so the actual remaining first source is \(A=S\triangle\eta\{u,v\}\). Its conditional current is denoted by \(n\) on \(D\). The complementary test source used to define P56's scores is not \(S_2\); the real second source, its actual answer and all queried counts remain in \(\Pi_i^{\rm orig}\).

We retain the exact physical measure
\[
 d\mathfrak M_R\big|_i=\mathcal W_i|\mathfrak d_i|\,d\Pi_i^{\rm orig},
 \qquad
 \mathcal W_i={w_aw_bw_xw_y\over V^2}
 t^{n_i+1}\zeta_{F_i+e}^{\,2}
 {s_{2,i}\over s'_i}G(x,y)L_i m_i ,
 \quad t=\tanh\beta_c.
 \tag{GAS2}
\]
Here \(n_i\) is the original queried parity exponent, \(\zeta\) is the original vacuum parity-cylinder normalizer, \(s_{2,i}=g_H(S_2)\), \(s'_i=g_H(S\triangle\{x,y\})\), and \(m_i\) is the existing retained/Far response multiplier. This is P56 BSP4, with no factor canceled by a new law.

Write P56's three physical densities as \(d_C,d_K,d_E\), and their fees as
\[
 \mathcal X(bF)=\sum_i\mathcal W_i|\mathfrak d_i|b_i
 E_{\Pi_i^{\rm orig}}[d_XF_i],\qquad X\in\{C,K,E\}.
 \tag{GAS3}
\]
The multiplier \(b_i\in[0,1]\) is any original predictable mask. Future \(F_i\) is inserted inside the original completion, not into that filtration. All zero/infeasible-source, zero-determinant, forced-bridge and stopped-index conventions are exactly those of P56. On the positive support,
\(u\not\leftrightarrow v\) in \(n\), every \(d_X\) depends only on \(n\) and prefix scalars, and \(d_E\le d_C\). P56 also proves
\[
 \mathcal K(bF)\le\mathcal C(bF)+t^{-2}\ell_R
 \quad (0\le F_i\le1)
 \tag{GAS4}
\]
with the genuine original ordinary-loss budget. No pointwise bound \(d_C\le1\) is claimed.

## 2. New sector and its magnitude comparison

Let \(C_u(n),C_v(n)\) be the actual remaining **first-current** components in \(D\), including singleton sites. Put \(A_0=\{a,b\}\), now only as a finite set of fixed observation vertices. This use of a set does not change the ordered Gaussian mark law.

Let \(\mathsf T_{2,i}\) be P56's event that \(u,v\) are disconnected and both components meet \(B\). Define
\[
\begin{split}
 \mathsf T_{{\rm gen},i}=\{u\not\leftrightarrow v\}\cap
 \big(&\{C_u\cap B\ne\varnothing,\ C_v\cap B=\varnothing,\
                      C_v\cap A_0\ne\varnothing\}\\
 &\cup\{C_v\cap B\ne\varnothing,\ C_u\cap B=\varnothing,\
                      C_u\cap A_0\ne\varnothing\}\big),\\
 \mathsf F_i&=\mathsf T_{2,i}\cup\mathsf T_{{\rm gen},i}.
\end{split}
\tag{GAS5}
\]
The two sectors are disjoint. Both first components hitting the same target ball are already in \(\mathsf T_2\). The new sector requires a fixed original generating mark on the side not hitting either ball; a moving nominal source vertex is not a substitute for that mark.

Each indicator in GAS5 depends only on the remaining \(D\)-first current and the fixed marks. In particular it does not use the current queried magnitude \(N_e^{(1)}\). Conditional on the supported original prefix and answers, P56 BSP6 gives its independent parity-conditioned factorial law. Odd counts are positive with probability one; even counts are positive with probability
\(a_\beta=1-\operatorname{sech}\beta_c\).
Consequently, for every \(X=C,K,E\),
\[
 \mathcal X^+(b\mathsf F)
 =\mathcal X^{(\eta=1)}(b\mathsf F)
   +a_\beta\mathcal X^{(\eta=0)}(b\mathsf F)
 \ge a_\beta\mathcal X(b\mathsf F).
 \tag{GAS6}
\]
The plus superscript inserts \(N_e^{(1)}>0\). This is a new admissible event in the existing BSP9 proof. It does not assert the comparison for arbitrary future masks using the queried magnitude.

## 3. One fixed partition counts the union

Restore all disjoint original histories, true second answers, both remaining currents and all integer counts **before** fixing the following random set. For \(L\ge1\), let
\[
 Z=(\partial_{\rm in}Q_L(x)\cup\partial_{\rm in}Q_L(y))\cap K,
 \qquad W=Z\cup A_0 .
 \tag{GAS7}
\]
For \(L=0\), use \(Z=\{x,y\}\cap K\). On each completed original sample these are fixed finite sets throughout the run. They can depend on queried magnitudes; they were not held fixed during the earlier conditional integration in GAS6.

Let \(N_k(W)\) count the connectivity classes of \(W\) in the remaining first-current positive support on \(H_k\). One deletion removes every integer copy on that physical edge. P56's general finite-set identity says that \(N_k(W)\) never decreases and increases by one exactly when a positive support bridge separates two sides both meeting \(W\).

On charged positive-count support, BSP11--12 identify the queried edge as such a first-support bridge. Far puts its endpoints outside both target cubes. Every side meeting \(B\) therefore meets the relevant inner boundary, and that boundary point lies in \(K\): the positive first edge touches the original queried root, and both its remaining endpoint components are subsets of \(K\). This is precisely the containment used in BSP16.

A deletion in \(\mathsf T_2\) thus separates two sides both meeting \(Z\). A deletion in \(\mathsf T_{\rm gen}\) separates one side meeting \(Z\) from another meeting \(A_0\). Both increase \(N(W)\) by one. Other queries cannot decrease it. For every finite horizon \(n\), the number \(J_n\) of these counted Far positive-count deletions before \(\nu\wedge n\) therefore satisfies
\[
 J_n=0\quad\hbox{if }Z=\varnothing,\qquad
 J_n\le |W|-N_0(W)
       \le |Z|+|A_0|-1
       \le 2|Z|\quad\hbox{if }Z\ne\varnothing.
 \tag{GAS8}
\]
The first assertion follows because each counted deletion has a side meeting a target ball and hence \(Z\). For the other assertions, \(N_0(W)\ge1\) and \(|A_0|\le2\). Increasing \(n\) gives the full-history count without a lifetime moment. If \(a=b\), then \(|A_0|=1\) and GAS8 improves to \(J_\infty\le|Z|\). Possible overlap of \(A_0\) with \(Z\) can only improve the bound.

The fixed marks are in the genuine original \(K\). This is immediate when \(a=b\); for distinct \(a,b\), the original two-source first current connects them under the adopted finite-root-component/parity contract. The counting identity itself does not require finite ambient components: its test set is finite even if the surrounding support were infinite.

An equivalent explanation of the additional sector alone is useful. The indicators that the fixed vertices \(a,b\) are connected to \(B\) in the remaining first current can only decrease under deletion. Each positive-count \(\mathsf T_{\rm gen}\) query makes at least one of them decrease. This is a fixed-label statement. It does not apply to attachment from the changing source set \(S_{1,k}\), which P56 proves can persist throughout positive occupation.

## 4. Actual weighted all-history payment

The exact coefficient restoration used in BSP17 gives
\[
 \mathcal C^+(b\mathsf F)
 =E_{P^{\rm full}}\sum_i
  {\bf1}_{\{\text{actual heavy answer at }i\}}\,
  L_iq_{1-\eta}\widehat\rho_i\mathfrak t_i\,
  m_i b_i{\bf1}_{\{N_e^{(1)}>0\}}\mathsf F_i .
 \tag{GAS9}
\]
Here \(\widehat\rho_i,\mathfrak t_i,q_{1-\eta},b_i\le1\),
\(m_i\le{\bf1}_{\rm Far}\), and \(L_i\le\Lambda\) on the live support. All genuine source ratios in GAS2 have already been restored to their original probability measure; none was suppressed in a termwise comparison. GAS8 now gives
\[
 \mathcal C^+(b\mathsf F)\le2\Lambda E_{P^{\rm full}}|Z|.
 \tag{GAS10}
\]
Using the unchanged original one-visit identity
\(\mu(z\in K)=F_z^2/V\le q_*\) and the independence of the joint target pair from the generating sample yields
\[
 E|Z|\le h_Lq_*,\qquad
 h_L=\begin{cases}48L^2+4,&L\ge1,\\2,&L=0.\end{cases}
 \tag{GAS11}
\]
The target coordinates are not made independent of each other. The ordered four-mark sums, including overlaps and diagonal marks, are taken with their original weights.

Combining GAS6, GAS10, pointwise \(d_E\le d_C\), and GAS4 applied once to the union \(\mathsf F\), proves
\[
 \boxed{\begin{aligned}
 \mathcal C(b\mathsf F),\ \mathcal E(b\mathsf F)&\le 2\epsilon_{\rm split},\\
 \mathcal K(b\mathsf F)&\le2\epsilon_{\rm split}+t^{-2}\ell_R,
 \qquad \epsilon_{\rm split}=a_\beta^{-1}\Lambda h_Lq_* .
 \end{aligned}}
 \tag{GAS12}
\]
On a generating diagonal \(a=b\), the pathwise factor2 improves to1 before averaging that mark submeasure. We do not replace the full four-mark law by its diagonal or remove repeated physical marks.

For the actual critical full Gaussian, the existing GN/SP calibration \(q_*\le8\delta_R\) gives
\(2\epsilon_{\rm split}\le16a_\beta^{-1}\Lambda h_L\delta_R\).
That last calibration is not asserted for an arbitrary finite graph. The finite graph statements are GAS5--10 and the exact source-weighted interfaces on their stated feasible support.

## 5. Consequence for the narrower pre-entrance residual

Retain NPR's original response \(\chi_k=1-\kappa_k/\mathcal R_k\in[0,1]\), first live low-response time \(\sigma=\inf\{k<\nu:\chi_k\le\eta_0\}\), and clock \(\mathcal A_k=\sum_{j<k,\ j<T}w_R(z_j)\). Use threshold \(\eta_0\in[0,1]\), integer \(J\ge0\), \(B_{\rm clk}>0\), cap \(\Lambda>1\), and
\(b_R(L)=\min\{1,16(2L+3)^3\delta_R\}\), on the unchanged NPR/PLR domain. A never-hit entrance has value infinity. Define, in the same actual completion measure,
\[
 \mathcal X_{\rm rem}
 =\mathcal X\!\left(
 {\bf1}_{\{k\ge J,\ \mathcal A_k\le B_{\rm clk}\lambda_R,\ k<\sigma\}}
 {\bf1}_{\mathsf T_2^c}{\bf1}_{\mathsf T_{\rm gen}^c}\right).
 \tag{GAS13}
\]
Use \(\{k<J\}\cup\mathsf F\) as one event before GAS4. P55's early bound and GAS12 for \(C\) show that its \(C\)-fee is at most
\(J\Lambda b_R(L)+2\epsilon_{\rm split}\);
its \(K\)-fee is bounded by this plus just one \(t^{-2}\ell_R\).
The remaining late-clock and post-low-response pieces are bounded exactly as in PLR/NPR, by first dropping their future \(\mathsf F^c\) restriction inside the original \(P\) completion. Thus the previously proved difference estimates take the form
\[
\begin{aligned}
0\le\mathcal C-\mathcal C_{\rm rem}
 &\le J\Lambda b_R(L)+2\epsilon_{\rm split}
      +2160/B_{\rm clk}^2+c_R\eta_0+\ell_R,\\
0\le\mathcal K-\mathcal K_{\rm rem}
 &\le J\Lambda b_R(L)+2\epsilon_{\rm split}
      +2160/B_{\rm clk}^2+c_R\eta_0+(1+t^{-2})\ell_R,\\
0\le\mathcal E-\mathcal E_{\rm rem}
 &\le J\Lambda b_R(L)+2\epsilon_{\rm split}
      +2160/B_{\rm clk}^2+c_R\eta_0+\ell_R.
\end{aligned}
\tag{GAS14}
\]
This is a successor consequence of NPR's already specified interfaces, not a modification of its frozen text or a new proof of its ancestor estimates. In particular the entrance-producing answer remains on its original side of the stopping convention. Future completion is not changed to proper \(Q\). The estimates hold separately for each fee, not as a three-fee sum with the same constant.

With NPR's unchanged logarithmic \(L\) and \(\Lambda=\delta_R^{-\theta}\), \(0<\theta<1\), the extra split term still tends to zero on a prescribed positive-deficit collapse family. No such family is constructed here. Neither \(\mathcal X_{\rm rem}\to0\), an inverse-source moment, a natural \(\lambda_R\)-scale payment, nor an intersection with a scale-selection family is proved.

## 6. Local algebraic nonemptiness and its limited meaning

This example is not used in GAS12--14. Take the uniform-\(t\) finite six-cycle
\(u-v-r-b-y-s-u\), query \(e=uv\), generating marks \((a,b)=(u,b)\), and targets \((x,y)=(b,y)\). Then \(D\) is the path \(u-s-y-b-r-v\), \(S=\{u,b\}\), \(S_2=\varnothing\). The four deletion correlations are
\[
 a_0=t^3,\quad a_1=t^2,\quad b_0=t^2,\quad b_1=t^3,
 \qquad \mathfrak d=t^6-t^4<0.
 \tag{GAS15}
\]
The heavy first answer is1, \(A=\{v,b\}\), and the complementary test source is \(\{u,y\}\). Choose positive odd first counts on \(vr,rb\) and zero on the other \(D\)-edges. Its \(u\)-component is the singleton original mark \(a\); its \(v\)-component contains target \(x=b\). It is in \(\mathsf T_{\rm gen}\setminus\mathsf T_2\) at \(L=0\).

The complementary test current can have odd counts on \(us,sy\) and zero elsewhere, giving positive mass to the test disconnected source-hit event. Since \(A\) contains \(v\), the no-source-hit allocation mass \(M^0\) is zero, so \(\omega=1\); the physical attachment density is positive on the stated remaining first current. Restoring an odd actual count on \(uv\) gives the genuine first source \(\{u,b\}\); the real second current remains vacuum. Every prescribed finite integer assignment has positive probability in this finite model.

This only establishes nonemptiness in the finite conditional-current algebra. We do not claim that this is the first edge of the fixed original cubic policy, that the example meets its actual Far/retained/cap or low-response conditions, or that it has positive macroscopic probability in the full Gaussian critical experiment. No such example is needed by the all-history upper bound.

## 7. Limit order, provenance and unpaid part

The count and magnitude arguments are exact in finite free graphs. In the actual critical law, use precisely P56's adopted fixed-source current kernels, complete-root construction and gluing to the original current. All new events are evaluated on that completed critical sample. No nonlocal bridge or connectivity event is inferred from bare cylinder convergence.

At each fixed real \(R\), take the established fixed-source critical construction before restoring full Gaussian mark sums. Nonnegative sums and the actual one-visit bound control the restored count. The three physical fees are also bounded by the original common mass through their conditional averages; their individual unaveraged densities need not be bounded. Infinite histories follow by increasing finite horizons. There is no exchange of a diverging scale with an unproved uniform finite-volume connectivity estimate and no assumed \(ET\). Only after these fixed-\(R\) statements may one take a stipulated collapse sequence and the parameter limits in GAS14.

The exact predecessor is P56 main LF254--255, its general finite-test-set partition formula, together with BSP6/9/11/16--19 and the complete P56 review. The new use is the fixed set \(Z\cup\{a,b\}\), the generator-tagged nonsplitting sector, its union with \(\mathsf T_2\), and the single-budget narrower NPR remainder. The ordinary-loss and low-response/late-clock mechanisms remain credited to their existing authors. No broad priority claim or extra ancestor review vote is made.

When the detached targetless side contains no fixed original generating mark, the new finite set need not acquire another class. A nominal source can move while all fixed-marker connection indicators are unchanged. Also the source-hit witness can lie in a third first-current component inside the auxiliary root union, as P56 already explains. Those cases remain in GAS13. The source ratio \(s_2/s'\), actual second source, conditional source-hit density and positive-part allocation are not paid away by this argument. The original non-Gaussian conformal scaling-limit goal remains OPEN.
