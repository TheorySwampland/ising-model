# Original-current domination on a four-cycle and its block extensions

Ising 3.3.5. Author: `/root/review_sixth_curvature`. New author candidate, 2026-10-12 UTC. This manuscript has not received its own complete independent nonauthor review. The earlier four-cycle checkpoint and all TG frozen artifacts remain unchanged.

## 1. Outcome, original objects, and inherited inputs

The new finite theorem is original source-pair component domination on a four-cycle, for every finite nonnegative coupling and every finite real field. It covers distinct and repeated endpoints and every nonnegative increasing function of the complete component. Together with the separately reviewed TG one-vertex gluing theorem, it extends that original-current result to finite graphs whose nontrivial blocks are edges, triangles, or simple four-cycles. The source, observation rates, fixed deletion matrices, original current Gram, and common actual output are retained. The result is not a bound for the full moving posterior fourth tensor on arbitrary graphs.

For a finite induced graph on \(A\), use
\[
 Z_A(h)=2^{-|A|}\sum_{\sigma\in\{-1,1\}^A}
 \exp\!\left(\sum_{ij\in E(A)}J_{ij}\sigma_i\sigma_j+
                    \sum_{i\in A}h_i\sigma_i\right),\qquad
 \zeta_A(h)=\frac{Z_A(h)}{Z_A(0)},\qquad Z_\varnothing=1.
 \tag{FC1}
\]
All \(J_{ij}\ge0\) are finite. Write \(G_{xk}=\langle\sigma_x\sigma_k\rangle_0\). A current has weight \(w(n)=\prod_e J_e^{n_e}/n_e!\). Let \(W_{xk}(C)\) be the total weight of two currents on the induced graph \(C\), with first source \(\{x\}\triangle\{k\}\), second source empty, and union component of the marked root \(k\) equal to all of \(C\). In particular \(C\) contains both endpoints. For a repeated endpoint the first source is empty but the marked root remains. Retain exactly
\[
 \widehat Q_{xk}(C)=\frac{W_{xk}(C)Z_{V\setminus C}(0)^2}{Z_V(0)^2},
 \qquad R_C(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)}.
 \tag{FC2}
\]
The finite polarized covariance identity inherited from RP/TG is
\[
 \sum_C\widehat Q_{xk}(C)=G_{xk},\qquad
 \sum_C\widehat Q_{xk}(C)R_C(h)^2
      =\operatorname{Cov}_h(\sigma_x,\sigma_k).
 \tag{FC3}
\]
This identity and its RP/NL current provenance are explicit inherited premises. The arbitrary-real-field covariance upper bound from original DSS Corollary 1.3 is also inherited. Thus total-support events obey the comparison below. TG's root-escape theorem, proved by integrating original DSS Theorem 1.1, supplies one repeated-root event. No later Aizenman Appendix C statement is used.

For an increasing event \(\mathcal E\) in the inclusion order of possible complete components, the desired unnormalized comparison is
\[
 \sum_{C\in\mathcal E}\widehat Q_{xk}(C)R_C(h)^2
       \le \sum_{C\in\mathcal E}\widehat Q_{xk}(C).
 \tag{FC4}
\]
If \(G_{xk}>0\), division by this fixed zero-field number gives the original probability law \(Q_{xk}\), tilted to a subprobability. No division by the tilted mass is made. If \(G_{xk}=0\), nonnegativity in FC3 makes every raw coefficient zero, so FC4 is automatic and \(Q_{xk}\) is not defined. On a finite poset, the nonnegative layer decomposition of an increasing function into indicators of upsets shows that all event comparisons imply every nonnegative increasing-mark comparison. The full-component event always holds because zero-field spin flip and Jensen give \(\zeta_V(h)\ge1\).

## 2. Every original coefficient on the four-cycle

Use vertices \(0,1,2,3\), edges \(01,12,23,30\), and
\[
 a=\tanh J_{01},\quad b=\tanh J_{12},\quad
 c=\tanh J_{23},\quad d=\tanh J_{30},\quad
 P=abcd,\quad D=1+P.
 \tag{FC5}
\]
Here \(a,b,c,d\in[0,1)\). Direct high-temperature expansion gives
\[
 Z_V(0)=\left(\prod_e\cosh J_e\right)D,\quad
 G_{01}=\frac{a+bcd}{D},\quad
 G_{02}=\frac{ab+cd}{D},\quad
 G_{03}=\frac{d+abc}{D}.
 \tag{FC6}
\]
The remaining two-point functions follow by cyclic relabeling. A two-point function dominates the product of tanh couplings on either simple endpoint path: for the two path products \(u,v\in[0,1)\), it equals \((u+v)/(1+uv)\ge\max(u,v)\).

For the repeated root \(0\), all possible component vertex sets are
\[
 O=\{0\},\quad A=\{0,1\},\quad B=\{0,3\},\quad
 C=\{0,1,2\},\quad H=\{0,1,3\},\quad
 E=\{0,2,3\},\quad F=V.
 \tag{FC7}
\]
The letter \(H\) in this list is only a component label. Put \(p_T=Q_{00}(T)\). Then
\[
\begin{split}
 D^2p_O&=(1-a^2)(1-d^2),\\
 D^2p_A&=a^2(1-b^2)(1-d^2),\qquad
 D^2p_B=d^2(1-a^2)(1-c^2),\\
 D^2p_C&=a^2b^2(1-c^2)(1-d^2),\\
 D^2p_H&=a^2d^2(1-b^2)(1-c^2),\\
 D^2p_E&=c^2d^2(1-a^2)(1-b^2),\\
 D^2p_F&=a^2b^2c^2+a^2b^2d^2+a^2c^2d^2+b^2c^2d^2+2P-2P^2.
\end{split}
\tag{FC8}
\]
Here is an original-current derivation of all seven entries. A vacuum current on a cycle has either all-even edge parities or all-odd edge parities. For two vacuum currents, the even/even sector has total weight \(\prod_e\cosh^2J_e\); in that sector the union edge indicators are independent with probabilities \(a^2,b^2,c^2,d^2\), since an absent edge has relative weight \(\cosh^{-2}J_e\). Each mixed-parity sector and the odd/odd sector force the full component, with relative weights \(P,P,P^2\). Consequently
\[
 Q_{00}=\frac{\operatorname{Law}(\text{root cluster of independent squared-tanh bonds})
                   +(2P+P^2)\delta_F}{(1+P)^2}.
 \tag{FC9}
\]
The percolation full-cluster mass is the sum of the four triple edge products minus \(3P^2\). This proves FC8, including its full atom and normalization. It is an identity for the original zero-field double-current component, not an identification of its field tilt with a percolation law.

For adjacent endpoints \(0,1\), only \(A,C,H,F\) occur. Denote their raw coefficients by \(v_T=\widehat Q_{01}(T)\). For opposite endpoints \(0,2\), only \(C,E,F\) occur; write \(z_T=\widehat Q_{02}(T)\). The complete tables are
\[
\begin{split}
 D^2v_A&=a(1-b^2)(1-d^2),\\
 D^2v_C&=ab^2(1-c^2)(1-d^2),\qquad
 D^2v_H=ad^2(1-b^2)(1-c^2),\\
 v_F&=G_{01}-v_A-v_C-v_H,\\[2pt]
 D^2z_C&=ab(1-c^2)(1-d^2),\qquad
 D^2z_E=cd(1-a^2)(1-b^2),\\
 z_F&=G_{02}-z_C-z_E,\qquad
 D^2z_F=ab(c^2+d^2)+cd(a^2+b^2).
\end{split}
\tag{FC10}
\]
For a proper component the induced graph is a tree. The first current is odd along the unique endpoint path and even elsewhere; the second is even everywhere. A path edge contributes \(\sinh J\cosh J\), an activated off-path edge contributes \(\sinh^2J\), and absent boundary edges contribute one. The exterior vacuum factors then give FC10. The full remainders are nonnegative by their original current meaning; the displayed formula for \(z_F\) also follows by direct subtraction. Thus every component and zero-coupling boundary has been retained.

## 3. Exact minimization in the marked endpoint fields

For fixed fields away from two distinct marked endpoints, summing the other spins gives an effective two-spin partition
\[
 Z(h_x,h_k)=\frac{\alpha}{4}\sum_{s,t=\pm1}
       e^{Kst+(h_x+\lambda_x)s+(h_k+\lambda_k)t},\qquad\alpha>0.
 \tag{FC11}
\]
This is just the logarithmic parametrization of four positive weights. The minimum over the two endpoint fields is at \((-\lambda_x,-\lambda_k)\) and equals \(\alpha\cosh K\): the log partition is convex, and both spin means are zero there. The sign of \(K\) is not needed for this minimization. Every component in that endpoint channel contains both endpoints, so each exterior partition in the numerator of FC4 is independent of these two fields. It therefore suffices to use the exact minimum squared in its denominator. The minimization is a deterministic proof step; it changes no physical observation or rate.

### 3.1 Adjacent endpoints

For \(0,1\), keep \(u=h_2,w=h_3\) fixed and write
\[
 X=\sinh^2u,\quad Y=\sinh^2w,\quad L=bcd,\qquad
 U=\cosh u\cosh w+c\sinh u\sinh w,
 \tag{FC12}
\]
so \(U=\zeta_{23}(u,w)\ge1\). Define
\[
 \delta=(1-b^2)(1-d^2)(U^2-1)
 +(1-c^2)\{d^2(1-b^2)X+b^2(1-d^2)Y\}\ge0.
 \tag{FC13}
\]
Put \(M_{st}=Z_{23}(u+J_{12}t,w+J_{30}s)\). Directly minimizing the four weights in FC11 gives
\[
 Z_{\min}=\frac12\left[e^{J_{01}}\sqrt{M_{++}M_{--}}
                    +e^{-J_{01}}\sqrt{M_{+-}M_{-+}}\right].
 \tag{FC14}
\]
With \(K_*=(\cosh J_{12}\cosh J_{23}\cosh J_{30})^2\), one has
\[
 M_{++}M_{--}=K_*[(1+L)^2+\delta],\qquad
 M_{+-}M_{-+}=K_*[(1-L)^2+\delta].
 \tag{FC15}
\]
For completeness, define
\(V=\sinh u\cosh w+c\cosh u\sinh w\),
\(W=\cosh u\sinh w+c\sinh u\cosh w\), and
\(T=\sinh u\sinh w+c\cosh u\cosh w\).
Then \(UT-VW=c\). The two products divided by \(K_*\) are
\(U^2-b^2V^2-d^2W^2+b^2d^2T^2\pm2bcd\); expansion of their common part gives \(1+L^2+\delta\). This verifies FC15 without a numerical calculation.

It follows that
\[
 \frac{Z_{\min}^2}{Z_V(0)^2}=\mathcal F_{a,L}(\delta),\qquad
 \mathcal F_{a,L}(z)=
 \frac{[(1+a)\sqrt{(1+L)^2+z}+(1-a)\sqrt{(1-L)^2+z}]^2}
      {4(1+aL)^2}.
 \tag{FC16}
\]
For \(z\ge0\), \(\mathcal F(0)=1\). With \(\xi=1+L^2+z\),
\[
 \mathcal F'_{a,L}(z)=
 \frac{(1+a^2)+(1-a^2)\xi/\sqrt{\xi^2-4L^2}}{2(1+aL)^2}
 \ge\frac1{D^2},\qquad
 \mathcal F_{a,L}(z)\ge1+\frac z{D^2}.
 \tag{FC17}
\]
All roots and denominators are strictly positive because \(L<1\). The elementary identities
\(U^2-V^2=1+(1-c^2)Y\) and
\(U^2-W^2=1+(1-c^2)X\) imply
\[
 U^2-1\ge(1-c^2)\max(X,Y),\quad
 \delta\ge(1-b^2)(1-c^2)X,\quad
 \delta\ge(1-d^2)(1-c^2)Y.
 \tag{FC18}
\]

### 3.2 Opposite endpoints

For \(0,2\), keep \(h_1,h_3\) fixed and put
\[
 u_1=ab,\quad u_3=cd,\qquad
 \eta_1=(1-a^2)(1-b^2)\sinh^2h_1,\quad
 \eta_3=(1-c^2)(1-d^2)\sinh^2h_3.
\]
The two exterior spins are conditionally independent given the endpoints. Applying FC11 yields exactly
\[
 \frac{Z_{\min}^2}{Z_V(0)^2}=
 \frac{[\sqrt{(1+u_1)^2+\eta_1}\sqrt{(1+u_3)^2+\eta_3}
       +\sqrt{(1-u_1)^2+\eta_1}\sqrt{(1-u_3)^2+\eta_3}]^2}
      {4(1+u_1u_3)^2}.
 \tag{FC19}
\]
To verify the factors, use
\(\cosh(h+A+B)\cosh(h-A-B)
=\cosh^2A\cosh^2B[(1+\tanh A\tanh B)^2
 +(1-\tanh^2A)(1-\tanh^2B)\sinh^2h]\),
and the same identity with \(B\) replaced by \(-B\).
The right side of FC19 increases in each \(\eta\). Set the other one to zero and apply FC17 to obtain
\[
 \frac{Z_{\min}^2}{Z_V(0)^2}\ge1+\frac{\eta_1}{D^2},\qquad
 \frac{Z_{\min}^2}{Z_V(0)^2}\ge1+\frac{\eta_3}{D^2}.
 \tag{FC20}
\]

## 4. Every distinct-endpoint upset

For adjacent endpoints, the component support \(A<C,H<F\) is a diamond. Its five nonempty upsets are the full atom, each single branch with the full atom, both branches with the full atom, and all support. The full atom follows from Jensen; the entire support follows from FC3 and DSS. For the two branch events, direct substitution of FC6 and FC10 gives
\[
 e_C=v_C+v_F=G_{02}G_{12}\ge ab^2,
 \qquad e_H=v_H+v_F=G_{03}G_{13}\ge ad^2.
 \tag{FC21}
\]
Explicitly, \(D^2e_H=a(d^2+b^2c^2)+(1+a^2)bcd=(ad+bc)(d+abc)\), and \(D^2e_C=a(b^2+c^2d^2)+(1+a^2)bcd=(ab+cd)(b+acd)\). The branch numerators are \(e_C+v_CY\) and \(e_H+v_HX\). Equations FC17–18 give
\[
 e_C(\mathcal F-1)\ge v_CY,\qquad
 e_H(\mathcal F-1)\ge v_HX.
 \tag{FC22}
\]
For example the first follows from
\(e_C\delta/D^2\ge ab^2(1-d^2)(1-c^2)Y/D^2=v_CY\).

For the remaining branch-union event \(\{C,H,F\}\), write
\[
 e_*=G_{01}-v_A
 =\frac{a(b^2+d^2-b^2d^2)+(1+a^2)L+aL^2}{(1+aL)^2},
 \qquad k=b^2+d^2-b^2d^2.
 \tag{FC23}
\]
At fixed \(a,b,d\), the derivative in \(L\ge0\) of
\((a+L)/(1+aL)-a(1-b^2)(1-d^2)/(1+aL)^2\)
equals
\((1-a^2)/(1+aL)^2+2a^2(1-b^2)(1-d^2)/(1+aL)^3>0\).
Therefore \(e_*\ge ak\). If \(k=0\), then \(b=d=0\) and this event has zero mass. For \(k>0\), FC13 and FC18 also give
\[
 \delta\ge\frac{1-c^2}{k}
       [d^2(1-b^2)X+b^2(1-d^2)Y].
 \tag{FC24}
\]
Indeed put \(r=b^2,s=d^2\) just for this verification. If \(X\ge Y\), the supplied lower bound for \(\delta/(1-c^2)\) is \((1-r)X+r(1-s)Y\). Multiplying by \(k=r+s-rs\) and subtracting \(s(1-r)X+r(1-s)Y\) leaves
\(r(1-r)(1-s)[X-(1-s)Y]\ge0\).
The case \(Y\ge X\) is its interchange. Consequently
\[
 e_*(\mathcal F-1)\ge v_CY+v_HX.
 \tag{FC25}
\]
This proves all adjacent-endpoint comparisons. No positive event mass or coupling has been divided out.

For opposite endpoints the support is \(C,E<F\), so there are four nonempty upsets. The full atom and all support are already paid. For the other two, direct factorization gives
\[
 z_C+z_F=G_{01}G_{12}\ge ab,\qquad
 z_E+z_F=G_{03}G_{23}\ge cd.
 \tag{FC26}
\]
Their numerator increments are \(z_C\sinh^2h_3=ab\eta_3/D^2\) and \(z_E\sinh^2h_1=cd\eta_1/D^2\), respectively. FC20 and FC26 pay each. Cyclic relabeling and interchange of the two endpoints now cover every distinct ordered endpoint pair.

## 5. Repeated root: reductions and an exact centered criterion

For every proper state containing vertex \(1\), FC8 and FC10 give \(p_T=av_T\). In addition,
\[
 \beta_1:=p_F-av_F=G_{01}(G_{01}-a)
     =\frac{bcd(1-a^2)(a+bcd)}{D^2}\ge0.
 \tag{FC27}
\]
For an explicit check, the numerator of \(p_O+p_B+p_E\) is \((1-a^2)(1-b^2c^2d^2)\); its complement is \((a+bcd)^2\), so \(p_A+p_C+p_H+p_F=G_{01}^2\). Subtract \(a\sum_Tv_T=aG_{01}\) to obtain FC27. Multiplying any already paid adjacent-source upset by \(a\) and adding \(\beta_1\) times the full-atom comparison therefore pays the corresponding repeated-root event. Reflection \(1\leftrightarrow3\) supplies the other side.

For \(\{C,E,F\}\), put \(u_1=ab,u_3=cd\) as above. Directly from the tables,
\[
 p_C=u_1z_C,\quad p_E=u_3z_E,\quad
 p_C+p_E+p_F=G_{02}^2.
 \tag{FC28}
\]
The last equality follows because the numerator of the complementary four states is \((1-u_1^2)(1-u_3^2)\). If \(u_1\ge u_3\), the event vector on \(C,E,F\) is
\[
 u_3(z_C,z_E,z_F)+(u_1-u_3)(z_C,0,z_F)+(0,0,\beta),
 \qquad
 \beta=p_F-u_1z_F
       =G_{02}(G_{02}-u_1)+(u_1-u_3)z_E\ge0.
 \tag{FC29}
\]
Each term is paid by §4 or Jensen. If \(u_3\ge u_1\), use the reflected expression. These are positive combinations, not differences of paid inequalities.

The entire support has tilted mass \(\operatorname{Var}_h\sigma_0\le1\). The event of every state except \(O\) is the universal TG root-escape event. For precision, writing \(u=(h_1,h_2,h_3)\), \(b_0=(J_{01},0,J_{30})\), and \(L_0^{\rm part}(u)=\log Z_{123}(u)\), that argument uses
\(\Delta(u)=L_0^{\rm part}(u+b_0)+L_0^{\rm part}(u-b_0)-2L_0^{\rm part}(u)\le\Delta(0)\),
obtained by integrating DSS's nonnegative-direction magnetization increment. The exact escaping mass is
\(\operatorname{sech}^2(h_0+\lambda(u))[1-e^{-\Delta(u)}]\),
with \(\lambda(u)=\tfrac12\log[Z_{123}(u+b_0)/Z_{123}(u-b_0)]\), hence at most its zero-field value. This is an explicit inherited TG result for this one event, not general stochastic domination imported from DSS.

Only \(\{C,H,E,F\}\), \(\{A,C,H,E,F\}\), and its reflection remain. The root-field minimization now gives
\[
 Z_{\min,0}(u)^2=Z_{123}(u+b_0)Z_{123}(u-b_0).
 \tag{FC30}
\]
At its center \(h_0=-\lambda(u)\), the root mean is zero. Since all component numerators omit the root field, FC3 with the repeated root gives the exact identity
\[
 \frac{Z_{\min,0}(u)^2}{Z_V(0)^2}
   =\sum_Tp_T\zeta_{V\setminus T}(u)^2.
 \tag{FC31}
\]
The tilted repeated-root mass is one only at this auxiliary center. For any event of prior mass \(p_{\mathcal E}\), its centered comparison is equivalently
\[
 p_{\mathcal E}\sum_{T\notin\mathcal E}p_T
                  [\zeta_{V\setminus T}(u)^2-1]
 \ge (1-p_{\mathcal E})\sum_{T\in\mathcal E}p_T
                  [\zeta_{V\setminus T}(u)^2-1].
 \tag{FC32}
\]
This follows by multiplying the desired inequality by the positive denominator in FC31 and cancelling the constant products. A different original root field increases that denominator while leaving the numerator fixed, so a proof of FC32 suffices for all physical fields.

## 6. Path lower bounds with all signed fields retained

In §§6–8 use squared couplings and scaled nonnegative field sizes
\[
 x=a^2,\quad y=d^2,\quad r=b^2,\quad s=c^2,\quad
 S=(1+P)^2,\qquad
 Y_1=(1-r)\sinh^2h_1,\quad
 Y_2=(1-r)(1-s)\sinh^2h_2,\quad
 Y_3=(1-s)\sinh^2h_3.
 \tag{FC33}
\]
These \(r,s\) are squared edge parameters, not the path products used in FC28. Put
\(U=\zeta_{123}(h_1,h_2,h_3)^2-1\),
\(V_{12}=\zeta_{12}(h_1,h_2)^2-1\), and
\(V_{23}=\zeta_{23}(h_2,h_3)^2-1\).
They are nonnegative by Jensen. The edge identity in FC18, applied to the respective edges, gives
\[
 V_{12}\ge\max\{Y_1,Y_2/(1-s)\},\qquad
 V_{23}\ge\max\{Y_3,Y_2/(1-r)\}.
 \tag{FC34}
\]
All denominators here are strictly positive for finite couplings.

Let \(C_i=\cosh h_i,S_i=\sinh h_i\) in this paragraph only. The normalized path partition is
\[
 \zeta_{123}=C_1C_2C_3+bS_1S_2C_3+cC_1S_2S_3+bcS_1C_2S_3
            =C_1\zeta_{23}+bS_1W_{23},
 \qquad W_{23}=S_2C_3+cC_2S_3.
\]
The identity \(\zeta_{23}^2-W_{23}^2=1+(1-c^2)S_3^2\) implies \(\zeta_{23}>|bW_{23}|\). Minimizing \(C_1\zeta_{23}+bS_1W_{23}\) over real \(h_1\) therefore yields its Lorentz norm. Subtracting one after squaring gives
\[
 U\ge(1-r)V_{23}+rY_3,\qquad
 U\ge(1-s)V_{12}+sY_1,\qquad
 U\ge\max(Y_1,Y_2,Y_3).
 \tag{FC35}
\]
The second inequality is the reflection of the first. The third follows from the first two and FC34. No field sign has been dropped or restricted.

For the three states outside \(\{C,H,E,F\}\), define their coefficients multiplied by \(S\):
\[
 L_0=(1-x)(1-y),\quad
 L_A=x(1-r)(1-y),\quad
 L_B=y(1-x)(1-s),\quad L=L_0+L_A+L_B.
\]
Define also
\[
 t_1=ys(1-x),\quad t_2=xy,\quad t_3=xr(1-y),\qquad
 T=t_1+t_2+t_3=1-L.
 \tag{FC36}
\]
All these numbers are nonnegative. The actual coefficient of the top event is \(S-L=T+2P+P^2\), not merely \(T\). Its increment in FC32, multiplied by \(S\), is exactly
\[
 t_1Y_1+t_2Y_2+t_3Y_3,
 \qquad
 \text{the complementary increment is }L_0U+L_AV_{23}+L_BV_{12}.
 \tag{FC37}
\]
These follow term by term from FC8; in particular the middle observation \(h_2\) and all three top states remain present.

## 7. Payment of the top event by a three-variable finite lemma

We first prove, for arbitrary nonnegative \(Y_1,Y_2,Y_3\),
\[
\begin{split}
 T\big[L_0\max(Y_1,Y_2,Y_3)
       +L_A\max\{Y_3,Y_2/(1-r)\}
       +L_B\max\{Y_1,Y_2/(1-s)\}\big]\\
 \ge L(t_1Y_1+t_2Y_2+t_3Y_3).
\end{split}
\tag{FC38}
\]
There is no division by \(T\) or by any \(t_i\). Reflection of vertices \(1,3\) exchanges \((x,r,Y_1)\) with \((y,s,Y_3)\), so assume \(r\ge s\). Set
\(A_*=(1-r)^{-1}\ge B_*=(1-s)^{-1}\ge1\).
First let \(Y_2>0\), scale it to one, and write \(u=Y_1/Y_2,v=Y_3/Y_2\). Define the margin
\[
 f(u,v)=L_0\max(u,1,v)+L_A\max(A_*,v)+L_B\max(u,B_*),\qquad
 m(u,v)=Tf(u,v)-L(t_1u+t_2+t_3v).
 \tag{FC39}
\]

Here is a complete reduction of its domain; no numerical optimization or unlisted field directions are used. If \(u<\min(B_*,\max(1,v))\), increase \(u\) to that minimum. The function \(f\) stays constant and the subtracted term can only increase, so \(m\) cannot increase. Next, if \(v<\min(A_*,\max(1,u))\), increase \(v\) to that minimum with the same property. The second operation preserves the first constraint: if the new \(u<B_*\), then \(u\ge\max(1,v_{\rm old})\) and the second operation raises \(v\) at most to \(u\); if \(u\ge B_*\), the first constraint is automatic.

The resulting domain is the union of the diagonal \(u=v\ge1\), the upper wedge \(v\ge u\ge B_*\), and the lower wedge \(u\ge v\ge A_*\). Indeed the two constraints imply \(u,v\ge1\); if \(u<v\), the first forces \(u\ge B_*\), and if \(v<u\), the second forces \(v\ge A_*\). Conversely every point in those three sets satisfies the constraints. Thus it suffices to check this union.

On the diagonal, break at \(B_*\) and \(A_*\). The part of the upper wedge with \(v\le A_*\) is the triangle with vertices \((B_*,B_*),(B_*,A_*),(A_*,A_*)\). The part with \(v\ge A_*\) has vertices \((B_*,A_*),(A_*,A_*)\) and recession directions \((0,1),(1,1)\). The lower wedge has vertex \((A_*,A_*)\) and directions \((1,0),(1,1)\). The margin is affine on each specified piece. Consequently exactly four vertex values and three recession slopes suffice.

The slopes are nonnegative:
\[
\begin{split}
 T(L_0+L_B)-Lt_1&=(1-x)(T-ys)
 =x(1-x)[r+y(1-r-s)]\ge0,\\
 T(L_0+L_A)-Lt_3&=(1-y)(T-xr)
 =y(1-y)[s+x(1-r-s)]\ge0,\\
 TL-L(t_1+t_3)&=Lt_2\ge0.
\end{split}
\tag{FC40}
\]
The bracketed linear functions are nonnegative on the unit interval: their endpoint values are respectively \((r,1-s)\) and \((s,1-r)\). The first three finite values satisfy
\[
\begin{split}
 m(1,1)&=T(t_1+t_3),\\
 (1-s)m(B_*,B_*)&=Tx(1-y)(r-s)+Lst_2,\\
 (1-r)m(A_*,A_*)&=Lrt_2.
\end{split}
\tag{FC41}
\]
For the fourth, direct subtraction gives
\[
 (1-r)(1-s)m(B_*,A_*)
 =Lrt_2(1-s)+(r-s)y(1-x)(s-T)=y\mathcal E,
\]
where
\[
\begin{split}
 \mathcal E
 &=rx(1-s)(1-T)+(r-s)(1-x)(s-T)\\
 &=(1-x)s(r-s)(1-y)
   +xr(1-s)(1-r)(1-y)\\
 &\qquad+x(1-x)[r+y(1-r-s)]s(1-r)\ge0.
\end{split}
\tag{FC42}
\]
To verify the second line explicitly, use \(T=ys+xH_0\), \(H_0=r+y(1-r-s)\). The first expression is quadratic in \(x\), with second-degree coefficient \(-H_0s(1-r)\), value \(s(r-s)(1-y)\) at zero, and value \(r(1-s)(1-r)(1-y)\) at one. The displayed expression has precisely those coefficients and endpoints. Every term is nonnegative under \(r\ge s\). Equations FC40–42 prove the margin on every affine piece. Degenerate equalities \(r=s\), \(s=0\), or \(A_*=B_*=1\) merely collapse some pieces and keep the same proof. Finally continuity as \(Y_2\downarrow0\) covers that boundary. This proves FC38 for all permitted parameters and field sizes.

For the actual top event, FC32 becomes
\[
 (S-L)[L_0U+L_AV_{23}+L_BV_{12}]
    \ge L(t_1Y_1+t_2Y_2+t_3Y_3).
 \tag{FC43}
\]
Since \(S-L\ge T\), FC34–35 and FC38 prove FC43. The positive full-cycle current sectors have been retained in \(S-L\); replacing it by the smaller \(T\) is only a sufficient lower bound in this displayed proof. Thus \(\{C,H,E,F\}\) is paid in the original current law.

## 8. Payment of the remaining hit event and its reflection

For \(\mathcal E=\{A,C,H,E,F\}\), the complement is \(\{O,B\}\) with coefficient multiplied by \(S\)
\[
 L'=L_0+L_B=(1-x)(1-ys),\qquad E'=S-L',\qquad
 e=1-L'=x+ys(1-x)\le E'.
 \tag{FC44}
\]
The exact criterion FC32 is
\[
 E'[L_0U+L_BV_{12}]
 \ge L'[L_AV_{23}+t_1Y_1+t_2Y_2+t_3Y_3].
 \tag{FC45}
\]
The expression on the right inside brackets equals
\(x(1-y)[(1-r)V_{23}+rY_3]+ys(1-x)Y_1+xyY_2\),
which is at most \(x(1-y)U+ys(1-x)Y_1+xyY_2\) by FC35. Cancel the strictly positive factor \(1-x\) from FC45, and replace \(E'\) by its lower bound \(e\). The resulting sufficient margin is exactly \(y\) times
\[
 s(1-y)U+(1-s)eV_{12}
          -(1-ys)[xY_2+s(1-x)Y_1].
 \tag{FC46}
\]
No division by \(y\) has been made; if \(y=0\), this sufficient margin is zero and the preceding comparison remains valid.

It suffices, using FC34–35 and nonnegative coefficients, to prove the two-variable inequality
\[
 s(1-y)\max(Y_1,Y_2)+(1-s)e\max\{Y_1,Y_2/(1-s)\}
      \ge(1-ys)[xY_2+s(1-x)Y_1].
 \tag{FC47}
\]
For \(Y_2>0\), scale to one and write \(u=Y_1/Y_2\), \(B_*=(1-s)^{-1}\). Denote the left minus right side by \(n(u)\). On \([0,1]\), the left side is constant and the right side is nondecreasing, so the minimum is at one. On \([1,B_*]\), the margin is affine. On \([B_*,\infty)\), it is affine with nonnegative slope. The exact quantities needed for all three intervals are
\[
 n(1)=sx+ys^2(1-x)\ge0,\qquad
 (1-s)n(B_*)=sx(1-ys)\ge0,\qquad
 n'(u)=x(1-ys)\ge0\quad(u>B_*).
 \tag{FC48}
\]
These follow by substituting \(e=x+ys(1-x)\); each is linear in \(x\), so its endpoints also check the expansion directly. If \(s=0\), the middle interval collapses. Continuity gives \(Y_2=0\). Thus FC47, FC46, and FC45 hold in every case, including all zero couplings. Reflection \(1\leftrightarrow3\) pays \(\{B,C,H,E,F\}\).

## 9. Complete event exhaustion and the failed cone route

The complete nonempty repeated-root upset list has fourteen entries:

| Event, in component-state labels | Payment in this manuscript |
|---|---|
| \(F\) | Jensen, §1 |
| \(C,F\) | FC27 and adjacent branch |
| \(H,F\) | FC27 and adjacent branch |
| \(E,F\) | Reflected FC27 |
| \(C,H,F\) | FC27 and adjacent branch union |
| \(H,E,F\) | Reflected FC27 |
| \(C,E,F\) | FC28–29 |
| \(C,H,E,F\) | FC33–43 |
| \(A,C,H,F\) | FC27 and total adjacent-source mass |
| \(A,C,H,E,F\) | FC44–48 |
| \(B,H,E,F\) | Reflected FC27 and total source mass |
| \(B,C,H,E,F\) | Reflected FC44–48 |
| \(A,B,C,H,E,F\) | TG universal root-escape, §5 |
| \(O,A,B,C,H,E,F\) | Total root variance at most one |

To check exhaustiveness, an upset containing neither \(A\) nor \(B\) may choose any subset of the three incomparable states \(C,H,E\) above \(F\), giving eight. Inclusion of \(A\) forces \(C,H\), and inclusion of \(B\) forces \(H,E\), giving two further choices for each when only that two-point state is included. Including both forces all three top states, giving one; including \(O\) forces the whole support, giving one. Thus \(8+2+2+1+1=14\). The empty event is trivial. The five adjacent and four opposite upsets were exhausted in §4. Cyclic relabeling covers every repeated root, so FC4 holds for all ordered endpoint choices on the four-cycle.

The following failed route is recorded only to prevent reuse as a proof. Put \(u_1=ab,u_3=cd\), and let \(\beta_3=p_F-d\widehat Q_{03}(F)\ge0\) be the reflection of FC27. If \(u_1+u_3>0\), combine the source-01 branch union with coefficient \(au_1/(u_1+u_3)\), the source-03 branch union with coefficient \(du_3/(u_1+u_3)\), and the entire source-02 support with coefficient \(u_1u_3/(u_1+u_3)\). This matches the proper-state coefficients of \(C,H,E\), but the full-atom remainder is
\[
 \frac{u_1\beta_1+u_3\beta_3-u_1u_3z_F}{u_1+u_3}
       =\frac{P(1-a^2-d^2-P)}{(1+P)^2}.
 \tag{FC49}
\]
Substitution of FC10 and FC27 gives this factorization. It is negative, for example, at \(a=b=c=d=3/4\), where it equals \(-9153/113569\); as all four approach one it approaches \(-1/2\). Thus this particular positive-cone route is unavailable at general coupling. It is not a counterexample to the event inequality, which FC43 proves. No scan or numerical approximation was used for this exact boundary calculation. Root suggested this cone and its strong-coupling failure during author-side discussion; those contributions are not independent mathematical review.

## 10. Original gluing, source mixture, fixed Gram, and actual output

The new result is \(\mathsf D(C_4)\) in TG's exact notation. The independently reviewed TG19–31 gluing theorem applies to any two finite graphs already satisfying \(\mathsf D\), not only its original edge and triangle bases. Add the four-cycle base just proved and induct over the block tree. One obtains FC4, and hence the nonnegative increasing-mark comparison, on every finite graph whose nontrivial blocks are edges, triangles, or chordless four-cycles, with arbitrary finite nonnegative couplings, isolated vertices, and disjoint unions. A zero edge may be retained in this construction or removed. A graph with a positive diagonal in a four-vertex block is not included by calling it a four-cycle. Larger two-connected blocks and cycles of length at least five are not proved here.

This invocation retains all TG local/global factors. Same-side endpoints use the original local endpoint current and the auxiliary centered root-vacuum current on the attached part; the latter alone has mass one. Opposite-side endpoints use the two original local source-pair subprobabilities and the global \(\operatorname{sech}^2\) factor. The auxiliary root fields are eliminated in TG24–30 to recover the original global real field. Adding this base does not replace the original law by a latent tree or reinterpret a locally centered root-vacuum mass as a global pair mass.

For completeness restore the full finite source and observation arrays explicitly:
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 F_k=\sum_xw_xG_{xk},\quad
 Q_k=\sum_{x:G_{xk}>0}\frac{w_xG_{xk}}{F_k}Q_{xk},\quad
 s_i=\sqrt{q_i}\sigma_i,\quad f_k=\sqrt{q_k}F_k.
 \tag{FC50}
\]
The formula for \(Q_k\) is used only when \(F_k>0\); zero raw channels have no ratio. Every nonzero source coefficient, the repeated term \(x=k\), and every original nonnegative rate \(q_i\) remain. Mixing FC4 with these fixed zero-field weights gives \(E_{Q_k}R_C(h)^2\phi(C)\le E_{Q_k}\phi(C)\) for every nonnegative increasing mark. No adaptation is needed for this finite comparison.

Define the original fixed matrices and full ordered initial tensor by
\[
\begin{split}
 A_{ij}&=\sqrt{q_iq_j}G_{ij},\qquad
 B_C(i,j)=\sqrt{q_iq_j}[G_{ij}-G^{V\setminus C}_{ij}],\qquad
 U_k(h)=E_{Q_k}[R_C(h)^2B_C],\\
 T_0&=\sum_{i,j,k}\kappa_{4,0}(X,s_i,s_j,s_k)^2
        =4\sum_k f_k^2\|U_k(0)\|_{\rm HS}^2,\\
 g_k(C,D)&=\langle B_C,B_D\rangle_{\rm HS},\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\end{split}
\tag{FC51}
\]
Deleted correlations are extended by zero; all matrix and tensor sums are ordered, including repeated labels. The equality for \(T_0\) is the inherited RP zero-field fourth-cumulant identity. The normalized current Gram is formed only when \(T_0>0\). At an active root \(f_k>0\), the components contain \(k\) and \(g_k(C,D)\ge q_k^2>0\); if no active root exists the tensor channel is zero without a normalized Gram. Zero-rate matrix rows are retained as zeros.

Zero-field ferromagnetic domain comparison makes every \(B_C(i,j)\) nonnegative and increasing in \(C\). Therefore, on the extended graph class,
\[
 0\le U_k(h)\le U_k(0)\quad\hbox{entrywise},\qquad
 E_{\Pi_0}[R_C(h)^2R_D(h)^2]
       =\frac4{T_0}\sum_k f_k^2\|U_k(h)\|_{\rm HS}^2\le1.
 \tag{FC52}
\]
This is the original current Gram, not the source-space Gram of other interfaces. The mean stays inside the square. It neither asserts \(B_C\succeq0\) nor applies a spectral estimate to an individual \(B_CB_D\).

If \(\Phi_k(C,D)\ge0\) and \(g_k(C,D)\Phi_k(C,D)\) is separately increasing, two successive original-component comparisons give
\[
 E_{\Pi_0}[R_C(h)^2R_D(h)^2\Phi_k(C,D)]
                   \le E_{\Pi_0}\Phi_k(C,D).
 \tag{FC53}
\]
Use the actual observation law, without changing its source or rates,
\[
 Y_i=\sqrt{tq_i}\sigma_i+Z_i,\quad h_i=\sqrt{tq_i}Y_i,\quad
 N_{CD}(t)=E_{P_t}[R_C(h)^2R_D(h)^2],\quad
 \mathcal L(t)=E_{\Pi_0}N_{CD}(t).
 \tag{FC54}
\]
There is one common original Ising sample and independent standard Gaussian noise coordinates. A coordinate with \(q_i=0\) has physical field zero, regardless of the auxiliary minimizations used in proofs. On \(I=\{i:q_i>0\}\), let \(\varphi_I\) be the standard Gaussian density, \(Q=\sum_iq_i\), \(M_C=\sum_{i\in C}q_i\). The same-space deleted and actual densities are
\(p_t(y)=\varphi_I(y)e^{-tQ/2}\zeta_V(h)\) and
\(p^0_{C,t}(y)=\varphi_I(y)e^{-t(Q-M_C)/2}\zeta_{V\setminus C}(h)\).
They keep deleted coordinates as pure noise. Hence the exact original pair normalizer is
\[
 N_{CD}(t)=e^{-t(M_C+M_D)}
          \int\frac{[p^0_{C,t}(y)]^2[p^0_{D,t}(y)]^2}{p_t(y)^3}\,dy.
 \tag{FC55}
\]
The third inverse power and the common output are retained. Integrating FC52–53 under precisely this \(P_t\) proves for every finite \(t\ge0\)
\[
 \mathcal L(t)\le1,\qquad
 E_{\Pi_0}[N_{CD}(t)\Phi_k(C,D)]\le E_{\Pi_0}\Phi_k(C,D).
 \tag{FC56}
\]
No single-pair assertion \(N_{CD}\le1\), independence of pair outputs, or time monotonicity of \(\mathcal L\) follows from this statement.

The unchanged TG/DC fee consequences now also hold on this enlarged class. Under the original additional hypotheses \(q_iF_i\le w_i\) and \(\rho=\|A\|_{\rm op}\le1\), set
\(\tau_C=\|B_C\|_{\rm HS}^2\),
\(K_j(C,D)=\langle B_C^j,B_D\rangle_{\rm HS}/g_k(C,D)\) for \(j=2,3\).
With the existing constants \(c(\rho)=2+4\rho+8\rho^2\), \(d(\rho)=6+12\rho+18\rho^2\),
\[
\begin{split}
 E_{\Pi_0}N_{CD}[M_C^2+\tau_C+3M_CK_2+4K_3]&\le c(\rho)\le14,\\
 E_{\Pi_0}N_{CD}(\tau_C+\tau_D)&\le2c(\rho)\le28,\\
 E_{\Pi_0}N_{CD}[(M_C+M_D)^2+\tau_C+\tau_D]&\le d(\rho)\le36.
\end{split}
\tag{FC57}
\]
Every line is one expectation of the entire displayed product. The first also holds with \(C,D\) exchanged. Multiplication by \(g_k\) turns each fee into a nonnegative separately increasing polynomial in entries of \(B_C,B_D\) and \(M_C,M_D\), so FC53 applies; the initial constants themselves remain explicitly inherited from DC. These statements do not assume the displayed ratios alone are increasing.

The two fixed-mark AC17/AC19 contraction corollaries in TG §11 likewise inherit their paid right sides \(t\rho^2/(1-4t\rho)\) and \(4t\rho^2/(1-4t\rho)\), respectively, for arbitrary finite rates and \(0<t\rho<1/4\), as justified at proof level in the complete TG review §14. This is an invocation of those same complete score/divergence statements with the unchanged original sums, not a new full-gradient estimate. Their value at zero is zero. No new vote for AC, DC, RP, or TG is supplied by these consequences.

## 11. Scope, provenance, and candidate status

The eleven previously paid repeated-root cases and the distinct-endpoint proof were recorded in the earlier checkpoint; this manuscript supplies the two missing event shapes and their reflected case, includes all fourteen cases, and makes the exact current/actual consequences reviewable together. The checkpoint retains its historical incomplete status and bytes. The new proof consists entirely of the displayed finite identities, positive comparisons, and the fully enumerated affine pieces. There has been no new mathematical computation, broad scan, symbolic program, or numerical certification in this four-cycle continuation. Hashing and file-identity checks are provenance operations only. The earlier TG diagnostic scans are not premises or evidence of this theorem.

The companion [source ledger](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/four-cycle-current-domination-source.json) records the exact new body, the personally read RP/TG and other source scopes, canonical versus extra-terminal-LF caches, the full TG independent review and author reception, and the unchanged original problem definition. The original DSS model, Theorem 1.1, and Corollary 1.3 were personally read in the previously recorded official range at https://arxiv.org/html/2107.09243v3; their full proof is inherited, not newly re-proved here. The complete final TG body was personally read as its author, and its actual independent review was then read in all 369 LF and separately accepted. That TG ticket is an inherited prerequisite, not the missing new four-cycle ticket. Root's route suggestions and the failed cone in FC49 are author-side contributions; root reception is not independent review of this candidate.

The target moving matrix remains
\(H_C(h)=\operatorname{Cov}_h(s,s)-\operatorname{Cov}_{V\setminus C,h}(s,s)-2d_C(h)d_C(h)^{\mathsf T}\),
where \(d_C=E_hs-E_{V\setminus C,h}s\). Its full tensor involves \(E_{Q_k}[R_C^2H_C]\); FC52 concerns the fixed \(B_C\). Moving covariance/score costs, the full-gradient trace fee, and the actual complete fourth-cumulant budget on general graphs remain unpaid. In particular this finite block theorem does not prove the original positive-time budget uniformly over critical three-dimensional boxes.

In the original lattice setup the source stays \(w_i=e^{-|i|^2/(2R^2)}\), the rate stays \(q_i=w_i/\lambda_R\) with the original \(\lambda_R\), and all original source and observed coordinates remain. A general cubic box has larger two-connected blocks even though its elementary plaquettes are four-cycles; those plaquettes overlap along edges, not only at articulation vertices. Therefore this theorem does not apply to such a box by decomposing it into plaquettes. No infinite-volume current-component passage, positive-time complete-record passage, scale-window exchange, or scale-uniform moving remainder is established here.

The full original problem still asks for the critical \(\mathbb Z^3\) free-state scaling limit without subsequences, all real-Schwartz mixed moments, a non-Gaussian limiting law, the scalar Osterwalder–Schrader axioms, the normalized two-point power law with an exponent in \((1/2,1)\), and Möbius covariance including its special-conformal domains. None is claimed solved by this finite comparison. The original problem remains **OPEN**. Adoption of this new manuscript requires a separate complete independent nonauthor mathematical review of its actual frozen bytes; all prior frozen objects and repository paths remain unchanged.
