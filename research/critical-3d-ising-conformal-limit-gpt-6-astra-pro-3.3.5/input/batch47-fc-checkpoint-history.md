# Four-cycle original-current comparison: analytic checkpoint

Ising 3.3.5. Author: `/root/review_sixth_curvature`. New scratch checkpoint, 2026-10-12 UTC. This is not a frozen theorem package and has no independent mathematical review. Work was paused at root's request to prioritize a separate independent review of ALB. No TG byte is changed.

## 1. Scope and precise remaining task

This note retains the original source-plus-vacuum complete component, its squared exterior partition, and the unnormalized tilted mass. It treats a four-cycle with all four physical observation coordinates available; the argument is for every finite real field, so it does not alter the original rates. It does not condition on an artificial output law.

The calculations below give an analytic proof candidate for every distinct-endpoint increasing event on a four-cycle. For a repeated endpoint they pay eleven of the fourteen nonempty upsets. Exactly three upsets remain to be paid here. No claim of full four-cycle domination, actual four-tensor control, or a three-dimensional scaling-limit result is made.

The new route is to minimize the actual partition over the two marked endpoint fields. This is exact finite algebra, not a numerical search. There have been no new broad scans or new mathematical program checks for this note.

## 2. Conventions and original coefficients

Use cyclic vertices \(0,1,2,3\), with edges \(01,12,23,30\), and write
\[
 a=\tanh J_{01},\quad b=\tanh J_{12},\quad
 c=\tanh J_{23},\quad d=\tanh J_{30},\quad
 P=abcd,\quad D=1+P.
 \tag{C1}
\]
All couplings are finite and nonnegative, hence \(a,b,c,d\in[0,1)\). The original normalized partition obeys
\[
 Z_V(0)=\prod_{e\in E}\cosh J_e\,D,
 \quad G_{01}=\frac{a+bcd}{D},\quad
 G_{02}=\frac{ab+cd}{D},\quad
 G_{03}=\frac{d+abc}{D}.
 \tag{C2}
\]
The other correlations follow by cyclic relabeling. In particular every correlation dominates the product of tanh couplings along either simple path joining its endpoints; this also follows directly from \((u+v)/(1+uv)\ge\max(u,v)\) for \(u,v\in[0,1)\).

Retain TG2's raw endpoint coefficient
\[
 \widehat Q_{xk}(C)=W_{xk}(C)Z_{V\setminus C}(0)^2/Z_V(0)^2,
 \quad R_C(h)=\zeta_{V\setminus C}(h)/\zeta_V(h),
 \quad \zeta_A(h)=Z_A(h)/Z_A(0).
 \tag{C3}
\]
The comparison is
\[
 \sum_{C\in\mathcal E}\widehat Q_{xk}(C)R_C(h)^2
 \le\sum_{C\in\mathcal E}\widehat Q_{xk}(C)
 \tag{C4}
\]
for each increasing event. A zero endpoint correlation is a zero raw channel; it is never divided out. If the correlation is positive, dividing both sides by that correlation gives the original normalized endpoint law. The total tilted mass is the actual covariance, not an arbitrarily normalized probability.

For the repeated root \(0\), the possible component vertex sets are
\[
 O=\{0\},\ A=\{0,1\},\ B=\{0,3\},\
 C=\{0,1,2\},\ E=\{0,2,3\},\ H=\{0,1,3\},\ F=V.
 \tag{C5}
\]
The letter \(H\) here denotes just this particular three-vertex set, not the moving posterior defect matrix. Put \(p_T=Q_{00}(T)\). Their exact coefficients are
\[
\begin{split}
D^2p_O=(1-a^2)(1-d^2),\\
D^2p_A=a^2(1-b^2)(1-d^2),\qquad
D^2p_B=d^2(1-a^2)(1-c^2),\\
D^2p_C=a^2b^2(1-c^2)(1-d^2),\\
D^2p_H=a^2d^2(1-b^2)(1-c^2),\\
D^2p_E=c^2d^2(1-a^2)(1-b^2),\\
D^2p_F=a^2b^2c^2+a^2b^2d^2+a^2c^2d^2+b^2c^2d^2
             +2P-2P^2.
\end{split}
\tag{C6}
\]
One direct derivation avoids recursion. A vacuum current on a simple cycle has either all-even edge parities or all-odd edge parities. For two vacuum currents, the even/even sector, after division by \(\prod_e\cosh^2J_e\), is independent bond percolation with edge probabilities \(a^2,b^2,c^2,d^2\). The two mixed-parity sectors and the odd/odd sector force the full component and have total mass \(2P+P^2\). Thus the original repeated-root law is exactly
\[
 Q_{00}=\frac{\operatorname{Law}(\text{root cluster in independent squared-tanh bonds})
                    +(2P+P^2)\delta_F}{(1+P)^2}.
 \tag{C7}
\]
The full root cluster in the percolation term has weight \(\sum_e\prod_{f\ne e}t_f^2-3P^2\); this gives C6. This is an original-current parity decomposition, not a replacement of the original tilted law by a percolation tilt.

For adjacent endpoints \(0,1\), only \(A,C,H,F\) occur. Write their raw masses as \(v_T=\widehat Q_{01}(T)\). Then
\[
 D^2v_A=a(1-b^2)(1-d^2),\quad
 D^2v_C=ab^2(1-c^2)(1-d^2),\quad
 D^2v_H=ad^2(1-b^2)(1-c^2),\quad
 v_F=G_{01}-v_A-v_C-v_H.
 \tag{C8}
\]
On a proper component, the first current is odd on the unique endpoint path and even elsewhere, whereas the second current is even on each tree edge. An edge on that path contributes \(\sinh J\cosh J\); an activated off-path edge contributes \(\sinh^2J\). This proves C8 and also shows nonnegativity of every full-component remainder by its original current meaning.

For opposite endpoints \(0,2\), only \(C,E,F\) occur. Put \(z_T=\widehat Q_{02}(T)\). Then
\[
 D^2z_C=ab(1-c^2)(1-d^2),\qquad
 D^2z_E=cd(1-a^2)(1-b^2),\qquad
 z_F=G_{02}-z_C-z_E.
 \tag{C9}
\]

## 3. Exact field minimization at a pair of endpoints

For fixed fields on all other vertices, integrating them out leaves an effective two-spin partition
\[
 Z(h_x,h_k)=\alpha\,e^{\text{constant already absorbed in }\alpha}
 \frac14\sum_{s,t=\pm1}
 e^{Kst+(h_x+\lambda_x)s+(h_k+\lambda_k)t}.
 \tag{C10}
\]
Equivalently absorb the displayed constant into \(\alpha\) from the start. The minimum over the two physical endpoint fields is attained at \(h_x=-\lambda_x,h_k=-\lambda_k\), and is \(\alpha\cosh K\). Indeed the finite log partition is convex in the two fields, and both spin means vanish at this point. The effective coupling is ferromagnetic, although the location and value of this minimum do not require its sign.

Every component in a fixed endpoint channel contains both endpoints. Hence the numerator of its tilted event mass,
\[
 \sum_{T\in\mathcal E}\widehat Q_{xk}(T)\zeta_{V\setminus T}(h)^2,
 \tag{C11}
\]
is independent of the two endpoint fields. Therefore C4 for every physical field is equivalent to the same comparison with the denominator replaced by this exact minimum squared. This eliminates two field variables without changing any exterior partition or rate.

### 3.1 Adjacent endpoints

For endpoints \(0,1\), keep \(u=h_2,w=h_3\) fixed, set
\[
 X=\sinh^2u,\quad Y=\sinh^2w,\quad L=bcd,
 \quad U=\cosh u\cosh w+c\sinh u\sinh w.
 \tag{C12}
\]
The two-spin exterior partition is \(Z_{23}(u,w)=\cosh J_{23}\,U\). Put
\[
 \delta=(1-b^2)(1-d^2)(U^2-1)
 +(1-c^2)\{d^2(1-b^2)X+b^2(1-d^2)Y\}.
 \tag{C13}
\]
In particular \(\delta\ge0\), since \(U=\zeta_{23}(u,w)\ge1\).

If \(M_{st}=Z_{23}(u+J_{12}t,w+J_{30}s)\), the endpoint minimum is
\[
 Z_{\min}=\tfrac12\left[e^{J_{01}}\sqrt{M_{++}M_{--}}
                  +e^{-J_{01}}\sqrt{M_{+-}M_{-+}}\right].
 \tag{C14}
\]
With \(K_*=(\cosh J_{12}\cosh J_{23}\cosh J_{30})^2\), direct expansion gives
\[
 M_{++}M_{--}=K_*[(1+L)^2+\delta],\qquad
 M_{+-}M_{-+}=K_*[(1-L)^2+\delta].
 \tag{C15}
\]
For a short derivation, supplement \(U\) with
\[
 V=\sinh u\cosh w+c\cosh u\sinh w,\quad
 W=\cosh u\sinh w+c\sinh u\cosh w,\quad
 T=\sinh u\sinh w+c\cosh u\cosh w.
\]
Then \(UT-VW=c\). The products in C15, divided by \(K_*\), are
\(U^2-b^2V^2-d^2W^2+b^2d^2T^2\pm2bcd\). Expanding the common term gives \(1+L^2+\delta\), exactly C13.

Consequently
\[
 \frac{Z_{\min}^2}{Z_V(0)^2}=F_{a,L}(\delta),\qquad
 F_{a,L}(s)=
 \frac{\big[(1+a)\sqrt{(1+L)^2+s}+(1-a)\sqrt{(1-L)^2+s}\big]^2}
      {4(1+aL)^2}.
 \tag{C16}
\]
For \(s\ge0\), \(F(0)=1\), and with \(r=1+L^2+s\),
\[
 F'_{a,L}(s)=\frac{(1+a^2)+(1-a^2)r/\sqrt{r^2-4L^2}}
                    {2(1+aL)^2}
 \ge\frac1{(1+aL)^2}.
\]
All square roots are strictly positive because \(L<1\). Thus
\[
 \boxed{F_{a,L}(s)\ge1+\frac{s}{D^2}}.
 \tag{C17}
\]
The identities \(U^2-V^2=1+(1-c^2)Y\) and \(U^2-W^2=1+(1-c^2)X\) also give
\[
 U^2-1\ge(1-c^2)\max(X,Y),\qquad
 \delta\ge(1-b^2)(1-c^2)X,\qquad
 \delta\ge(1-d^2)(1-c^2)Y.
 \tag{C18}
\]

### 3.2 Opposite endpoints

For endpoints \(0,2\), keep \(h_1,h_3\) fixed and set
\[
 r=ab,\quad s=cd,\quad
 \eta_1=(1-a^2)(1-b^2)\sinh^2h_1,\qquad
 \eta_3=(1-c^2)(1-d^2)\sinh^2h_3.
\]
The two exterior spins are independent conditional on the endpoints. Applying C10 gives exactly
\[
 \frac{Z_{\min}^2}{Z_V(0)^2}
 =\frac{\left[
 \sqrt{(1+r)^2+\eta_1}\sqrt{(1+s)^2+\eta_3}
 +\sqrt{(1-r)^2+\eta_1}\sqrt{(1-s)^2+\eta_3}
 \right]^2}{4(1+rs)^2}.
 \tag{C19}
\]
This follows, for example, from
\(\cosh(h+A+B)\cosh(h-A-B)
=\cosh^2A\cosh^2B[(1+\tanh A\tanh B)^2
 +(1-\tanh^2A)(1-\tanh^2B)\sinh^2h]\),
and the same identity with \(B\) replaced by \(-B\).
The right side increases in each \(\eta\). Setting the other one to zero and applying C17 yields
\[
 \frac{Z_{\min}^2}{Z_V(0)^2}\ge1+\frac{\eta_1}{D^2},\qquad
 \frac{Z_{\min}^2}{Z_V(0)^2}\ge1+\frac{\eta_3}{D^2}.
 \tag{C20}
\]

## 4. Candidate payment of every distinct-endpoint upset

Full-component events follow from \(\zeta_V\ge1\). Total-support events follow from the original polarized covariance identity and DSS \(\operatorname{Cov}_h\le G_0\). These inherited inputs are unchanged.

### 4.1 Adjacent pair: the two single-branch events

The event \(\{C,F\}\) has raw zero-field mass
\[
 e_C=v_C+v_F=G_{02}G_{12}\ge ab^2.
 \tag{C21}
\]
The event \(\{H,F\}\) has raw mass
\[
 e_H=v_H+v_F=G_{03}G_{13}\ge ad^2.
 \tag{C22}
\]
Both equalities can be checked by inserting C2 and C8; no extra switching theorem is needed here. For example
\(D^2e_H=a(d^2+b^2c^2)+(1+a^2)bcd
=(ad+bc)(d+abc)\).

The numerator for the first event is \(e_C+v_CY\). By C17 and C18,
\[
 e_C(F-1)\ge \frac{e_C(1-d^2)(1-c^2)Y}{D^2}
 \ge v_CY.
 \tag{C23}
\]
Likewise \(e_H(F-1)\ge v_HX\). This proves each event comparison, including zero rates and zero couplings by using multiplied inequalities without division by a possibly zero event mass.

### 4.2 Adjacent pair: escape from the endpoint edge

The remaining nontrivial upset is \(\{C,H,F\}\). Its mass is
\[
 e_*=G_{01}-v_A
 =\frac{a(b^2+d^2-b^2d^2)+(1+a^2)L+aL^2}{(1+aL)^2}.
 \tag{C24}
\]
Put \(k=b^2+d^2-b^2d^2\). Holding \(a,b,d\) fixed, the derivative of
\((a+L)/(1+aL)-a(1-b^2)(1-d^2)/(1+aL)^2\)
in \(L\ge0\) is
\[
 \frac{1-a^2}{(1+aL)^2}
 +\frac{2a^2(1-b^2)(1-d^2)}{(1+aL)^3}>0.
\]
Therefore \(e_*\ge ak\).

If \(k=0\), both \(b=d=0\), so the escape event has zero mass. Otherwise C13 and C18 imply
\[
 \delta\ge\frac{1-c^2}{k}
       [d^2(1-b^2)X+b^2(1-d^2)Y].
 \tag{C25}
\]
To verify this finite inequality without optimization, put \(r=b^2,s=d^2\). If \(X\ge Y\), the lower bound supplied by C18 to C13, divided by \(1-c^2\), is
\((1-r)X+r(1-s)Y\). Multiplying by \(k=r+s-rs\) and subtracting \(s(1-r)X+r(1-s)Y\) leaves
\(r(1-r)(1-s)[X-(1-s)Y]\ge0\).
If \(Y\ge X\), interchange \(r,s\) and \(X,Y\). This proves C25.

The event numerator is \(e_*+v_CY+v_HX\), with
\[
 D^2(v_CY+v_HX)
 =a(1-c^2)[b^2(1-d^2)Y+d^2(1-b^2)X].
\]
Combining C17, C25 and \(e_*\ge ak\) gives
\[
 e_*(F-1)\ge v_CY+v_HX.
 \tag{C26}
\]
This pays the fifth and last nonempty upset of the adjacent-pair diamond. Cyclic relabeling treats every adjacent pair.

### 4.3 Opposite pair

For endpoints \(0,2\), the only nontrivial upsets beyond the full component and the entire support are \(\{C,F\}\) and \(\{E,F\}\). Their masses are
\[
 z_C+z_F=G_{01}G_{12}\ge ab,\qquad
 z_E+z_F=G_{03}G_{23}\ge cd.
 \tag{C27}
\]
Again these are direct factorizations of C9 and C2. The first numerator is its zero-field mass plus \(z_C\sinh^2h_3\); the second has increment \(z_E\sinh^2h_1\). Since
\(D^2z_C\sinh^2h_3=ab\,\eta_3\) and
\(D^2z_E\sinh^2h_1=cd\,\eta_1\), C20 and C27 pay both events. This completes the present candidate proof for every distinct endpoint pair.

## 5. Repeated root: eleven paid upsets and three remaining

The original root coefficients satisfy, for all proper sets containing vertex \(1\),
\[
 p_T=a v_T,\qquad
 \beta_1:=p_F-a v_F
 =G_{01}(G_{01}-a)
 =\frac{bcd(1-a^2)(a+bcd)}{D^2}\ge0.
 \tag{C28}
\]
These follow directly from C6/C8. Therefore every paid adjacent-source upset supported on \(A,C,H,F\) gives its repeated-root counterpart by multiplying by \(a\) and adding \(\beta_1 R_F^2\). Swapping vertices \(1,3\) gives the corresponding relation with source pair \(0,3\).

For the pair of three-point sets \(C,E\), let \(r=ab,s=cd\). Then
\[
 p_C=r z_C,\quad p_E=s z_E,\quad
 p_C+p_E+p_F=G_{02}^2.
 \tag{C29}
\]
If \(r\ge s\), its repeated-root event vector is
\[
 s\,(z_C,z_E,z_F)+(r-s)\,(z_C,0,z_F)
       +(0,0,\beta),
 \quad
 \beta=p_F-rz_F
 =G_{02}(G_{02}-r)+(r-s)z_E\ge0.
 \tag{C30}
\]
Both source measures in this display are paid by §4.3, and the final atom is paid by \(R_F^2\le1\). If \(s\ge r\), use the reflected expression. No negative multiple of a covariance inequality is used.

Here is the complete finite upset list. Labels denote component states, not just vertices. Every listed event also contains \(F\).

| Nonempty repeated-root upset | Current status |
|---|---|
| \(F\) | Jensen \(R_F^2\le1\) |
| \(C,F\) | C28 and adjacent-source branch event |
| \(H,F\) | C28 and adjacent-source branch event |
| \(E,F\) | Reflected C28 |
| \(C,H,F\) | C28 and adjacent-source escape |
| \(H,E,F\) | Reflected C28 and adjacent-source escape |
| \(C,E,F\) | C29–C30 |
| \(C,H,E,F\) | **Unpaid in this checkpoint** |
| \(A,C,H,F\) | C28 and total source-pair mass |
| \(A,C,H,E,F\) | **Unpaid in this checkpoint** |
| \(B,H,E,F\) | Reflected C28 and total source-pair mass |
| \(B,C,H,E,F\) | **Unpaid in this checkpoint** |
| \(A,B,C,H,E,F\) | Universal TG root-escape inequality |
| \(O,A,B,C,H,E,F\) | \(\operatorname{Var}_h\sigma_0\le1\) |

The last two unpaid events are reflections of each other. Thus only two distinct event shapes remain after cycle symmetry, but no proof of them is supplied here. Taking differences of paid events would be invalid and is not done.

For each unpaid event, the exact necessary and sufficient all-real-field criterion can instead minimize only the repeated root field. With \(u=(h_1,h_2,h_3)\), \(B=(J_{01},0,J_{30})\), and the original path graph \(1-2-3\), the denominator minimum is
\[
 Z_{\min,0}(u)^2=Z_{123}(u+B)Z_{123}(u-B).
 \tag{C31}
\]
If its zero-field event mass is \(p_{\mathcal E}\), its criterion is exactly
\[
 p_{\mathcal E}\,\frac{Z_{123}(u+B)Z_{123}(u-B)}{Z_V(0)^2}
 \ge\sum_{T\in\mathcal E}p_T\,\zeta_{V\setminus T}(u)^2
 \qquad\text{for every }u\in\mathbb R^3.
 \tag{C32}
\]
The three right-hand sides are respectively
\[
\begin{split}
 &p_C\cosh^2h_3+p_H\cosh^2h_2+p_E\cosh^2h_1+p_F,\\
 &p_A\zeta_{23}(h_2,h_3)^2
     +p_C\cosh^2h_3+p_H\cosh^2h_2+p_E\cosh^2h_1+p_F,\\
 &p_B\zeta_{12}(h_1,h_2)^2
     +p_C\cosh^2h_3+p_H\cosh^2h_2+p_E\cosh^2h_1+p_F.
\end{split}
\tag{C33}
\]
These are concrete three-variable finite inequalities, with every coefficient given in C6. This is a reduction, not a payment. A positive-cone combination of the already paid source events may help, but naive adding of two source escape events double counts the shared three-point state and can require a negative full-atom remainder. That strategy has not been accepted as a proof.

## 6. Provenance and continuation boundary

The endpoint-current definition and finite polarized covariance identity are inherited from own RP (`work/root-pair-posterior-budget.md`, actual local SHA256 `1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522`, 15,924 B / 267 LF). It was fully read in the preceding TG research round; this local cache is canonical plus one terminal LF, as recorded in TG's frozen source ledger. The only external mathematical inequality used here is original DSS Theorem 1.1 / Corollary 1.3 at https://arxiv.org/html/2107.09243v3, already personally read in the documented TG range. No later Aizenman Appendix C premise is adopted.

The TG author-frozen body is `triangle-block-current-domination.md`, SHA256 `7cf9f21f99c166ccc5096eda6752857f90e7c076c0483ca816e8fb0877b5484f`, 30,956 B / 528 LF. Its whole final body was personally read before freezing; lines 1–250 were reread at the start of this four-cycle continuation. Its universal root-escape argument is reused only as an explicitly identified author candidate pending independent review. This checkpoint supplies no independent vote for TG. TG's eight frozen artifact identities are unchanged.

This note has not yet received a complete author readback after file creation, independent review, or a frozen source package. It should be used as an exact continuation checkpoint, not adopted as a reviewed theorem. The original source mixture, \(qF\le w\), current Gram and actual output have not been replaced; they are simply not needed for the finite all-field endpoint calculation. Paying every repeated-root event would permit a new application of the TG gluing/marked-fee interface after separate review, but that step is still pending.
