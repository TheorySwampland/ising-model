# A growing real-field window and the finite-patch source-star budget

Unit: **Ising 3.3.9**. Batch 08. Author: patch_response. Date: 2026-10-09 UTC. Read-only intake commit: 3b9e1c32f0f16780ef15d6362e03fcaba241851e. The [complete original problem](../input/problem.md) remains open.

This note completes the finite source-star intake left unfinished in batch 07. It proves the precise order of that certificate in every fixed actual free patch meeting a positive plateau. That order still vanishes after standardization. The independent positive result is a larger magnetic comparison window: if the relative zero-field variance loss is at most \(\epsilon\downarrow0\), the two models' actual pressure, magnetization, susceptibility and magnetic relative entropy agree, in absolute error, uniformly up to
\[
 0\le t\le\sqrt{\tfrac12\log(2/\epsilon)}.
 \tag{PR1}
\]
Each model uses its own variance in this final statement. An intermediate comparison keeps exactly the same raw field and denominator.

The fixed-\(t\) nearly linear comparison was **already proved** in [thermal-scale.md](thermal-scale.md), TS26--TS32, using [complement-response.md](complement-response.md). It is not a new result here. The additions are the explicit fourth-moment control of the stop-loss kernel, removal of the old extra exponential in \(t^2\), direct actual-response estimates retaining the positive real-axis denominator, and the closed growing window PR1. No general first-zero coupling order is used.

## 1. Finite setting and the completed source-star input

Let \(H\) be a finite simple free zero-field ferromagnetic pair Ising graph. All couplings are finite and nonnegative. Let \(w\ge0\), \(w\not\equiv0\), and put
\[
 M=\sum_xw_x\sigma_x,\quad
 v=E M^2,\quad W=\sum_xw_x,\quad B=\sum_xw_x^2,\quad
 F_x=E(\sigma_xM),\quad D=-\kappa_4(M).
 \tag{PR2}
\]
The field coefficient is \(h w_x\) in the Gibbs exponential. Thus \(h\) is dimensionless; no further factor of \(\beta\) is inserted.

### 1.1 The finite endpoint derivative

The complete Defect manuscript [collective-response-transfer.md](https://github.com/TheorySwampland/ising-model/blob/3b9e1c32f0f16780ef15d6362e03fcaba241851e/research/critical-3d-ising-conformal-limit-defect/work/collective-response-transfer.md), blob f6de60cf919603ecba5d9536c538a88cbf82f4fc, and its complete local proof and nonauthor review were read. The following finite input is adopted with that attribution.

If the edges incident to \(x\) have common coupling \(\beta>0\), their number is at most an integer \(d\ge1\), and \(x\ne y\), then
\[
 \sum_{e\ni x}\partial_{J_e}G_H(x,y)
 \ge c_d(\beta)G_H(x,y),
 \qquad c_d(\beta)=\frac{2d}{\sinh(2d\beta)}.
 \tag{PR3}
\]
Here is the independently reconstructed normalization. Condition the free \(q=2\) FK graph on every edge outside the star of \(x\). If \(m_C\) is the number of incident edges into an exterior cluster \(C\), then its exterior marginal has density proportional to
\(\prod_C\cosh(\beta m_C)\) relative to the free graph with \(x\) removed. The exterior-independent multiplier cancels. The conditional connection probability to \(y\) is \(\tanh(\beta m_{C_y})\). The logarithmic score of this marginal, up to a constant, is
\(\sum_Cm_C\tanh(\beta m_C)\).
Both the connection probability and the score increase under exterior cluster mergers. The marginal inherits FK positive association. Thus its differentiated covariance term is nonnegative, and
\[
 \frac{\partial_\beta\tanh(\beta m)}{\tanh(\beta m)}
 =\frac{2m}{\sinh(2\beta m)}
 \ge c_d(\beta)\quad(1\le m\le d).
\]
For \(m=0\) use the undivided inequality. This proves PR3, including a vertex of degree zero.

Let \(\mathcal E_w\) contain every edge incident to \(\operatorname{supp}w\), and suppose all these edges have coupling \(\beta\) and their incident source vertices have degree at most \(d\). Applying PR3 separately to each ordered pair \(x\ne y\), before summing the source weights, gives
\[
 \boxed{\quad
 \sum_{e\in\mathcal E_w}\partial_{J_e}v
 \ge c_d(\beta)(v-B).
 \quad}
 \tag{PR4}
\]
There is no edge multiplicity divisor. Each individual pair's window derivative contains its own endpoint-star derivative. The diagonal contribution \(B\) is subtracted because \(G_H(x,x)=1\) has zero derivative.

This also integrates along a genuine source-window cooling. Keep every other edge fixed, set the edges of \(\mathcal E_w\) to the common value \(\beta\in[0,\beta_c]\), and denote the resulting variance by \(v(\beta)\). For maximum degree six,
\[
 \boxed{\quad
 0\le v(\beta)-B
 \le
 \frac{\tanh(6\beta)}{\tanh(6\beta_c)}
       [v(\beta_c)-B].
 \quad}
 \tag{PR5}
\]
For positive \(\beta\), divide the differential inequality for \(v-B\), or use an integrating factor when it vanishes. The logarithmic derivative of \(\tanh(6\beta)\) is \(c_6(\beta)\). At \(\beta=0\), all source spins are isolated and \(v(0)=B\); continuity supplies the endpoint. The known lower certificate for fractional loss is linear in the amount of cooling near \(\beta_c\). PR5 is not an upper bound on the true fractional loss.

### 1.2 Source-star contraction with repeated marks

The source-root inequality in the Defect manuscript is credited there to unit 3.3.4. Its complete current derivation deletes the full component of a sourced current plus an independent vacuum. On the event that the third mark belongs to that component, the entire remaining two-point function is lost; singleton switching gives the factor \(G_{13}G_{23}\). This proves
\(-U_4(x_1,x_2,x_3,x_4)\ge2G_{13}G_{23}G_{34}\) in its distinct-mark scope, and not an unrestricted sum over arbitrary hubs.

For the same-source contraction, including all repeated labels, the already adopted pinned covariance comparison gives a short independent route. [field-screening.md](field-screening.md), F14, states at the actual nonnegative field \(h w\)
\[
 C_{hw}(x,y)\le[1-m_y(hw)^2]G_H(x,y).
\]
Its finite source and field hypotheses are unchanged here. Taylor expansion at \(h=0\) gives
\[
 -\kappa_4(\sigma_x,\sigma_y,M,M)
 \ge2G_H(x,y)F_y^2.
\]
Indeed the \(h^2\) coefficients of the two sides are respectively
\(\kappa_4(\sigma_x,\sigma_y,M,M)/2\) and \(-G_H(x,y)F_y^2\). Contracting \(w_xw_y\) proves
\[
 \boxed{\quad D\ge\mathcal S(H,w):=2\sum_y w_yF_y^3
       \ge\frac{2v^3}{W^2}.\quad}
 \tag{PR6}
\]
The final step is Jensen for the probability weights \(w_y/W\). In particular, this use does not assume distinct source supports. The pointwise pinned comparison is an already source-qualified input; no general Loewner covariance order or arbitrary positive-field fourth-cumulant order is inferred.

## 2. The exact order of this certificate in an actual fixed patch

Fix \(f\ge0\), \(f\not\equiv0\), in \(C_c^\infty(\mathbb R^3)\). Let
\[
 w_N(x)=f(x/N),\qquad
 V_N=E_{\mu_{\beta_c}^{\rm f}}\Big(\sum_xw_N(x)\sigma_x\Big)^2,
 \qquad n=\lceil N\rceil,
\]
with \(N\) real. Choose any fixed \(L>0\) for which some point of
\((-L,L)^3\) has \(f>0\). Let
\[
 H_N=\Lambda_{\lceil LN\rceil},\quad
 u_N=w_N\mathbf1_{H_N},\quad
 v_N=E_{H_N}^{\rm f}\Big(\sum_xu_N(x)\sigma_x\Big)^2,\quad
 F_{N,x}^{\rm patch}=\sum_yu_N(y)G_{H_N}^{\rm f}(x,y).
 \tag{PR7}
\]
The graph is the actual nearest-neighbor free graph at \(\beta_c\); a source cut off by its boundary is explicitly restricted as shown.

The established FT21 patch lemma and the source variance estimates imply
\[
 v_N\asymp_{f,L}V_N\asymp_f N^3\chi_n,\qquad
 W_N^{\rm patch}\le C_fN^3,\qquad
 B_N^{\rm patch}\le C_fN^3,\qquad
 \sup_{x\in H_N}F_{N,x}^{\rm patch}\le C_{f,L}\chi_n .
 \tag{PR8}
\]
For the last bound use finite-free domain monotonicity, \(u_N\le w_N\), and the already established original-covariance row sum in a fixed \(O(N)\) window. No finite-box pointwise lower bound is being imported from the infinite state.

Applying PR6 for the lower bound, and
\(\sum_xu_N(x)(F_{N,x}^{\rm patch})^3
\le(\sup F_{N,\cdot}^{\rm patch})^2v_N\)
for the upper bound, proves
\[
 \boxed{\quad
 c_{f,L}\frac{\chi_n}{N^3}
 \le\frac{\mathcal S(H_N,u_N)}{v_N^2}
 \le C_{f,L}\frac{\chi_n}{N^3},
 \qquad
 c_{f,L}\frac{\chi_n}{N^3}
 \le\frac{\mathcal S(H_N,u_N)}{V_N^2}
 \le C_{f,L}\frac{\chi_n}{N^3}.
 \quad}
 \tag{PR9}
\]
All statements hold for every sufficiently large real \(N\). Since
\(\chi_n\le Cn^2\), the **actual numerical value of this source-star certificate** is \(O_{f,L}(N^{-1})\). Its raw value is comparable to \(N^3\chi_n^3\).

Thus the new FT positive-patch transfer faithfully carries this certificate, but does not turn it into a positive limiting amplitude. PR9 bounds the certificate from both sides; its upper bound is not an upper bound on the actual \(D_N/V_N^2\).
Likewise PR4 gives the actual finite-patch response
\[
 v_N^{-1}\sum_{e\in\mathcal E_{u_N}}\partial_{J_e}v_N
 \ge c_6(\beta_c)\bigl[1-O_{f,L}(\chi_n^{-1})\bigr].
 \tag{PR10}
\]
It supplies a positive source-window thermal derivative, without the additional growing factor that would be needed by a shrinking thermal window.

The separately read Defect [packet-amplification-budget.md](https://github.com/TheorySwampland/ising-model/blob/3b9e1c32f0f16780ef15d6362e03fcaba241851e/research/critical-3d-ising-conformal-limit-defect/work/packet-amplification-budget.md) already gives the stronger arbitrary-hub and arbitrary-positive-packet obstruction for its four separated original source class. PR9 has a different, more limited purpose: it evaluates the same-source certificate on the actual finite patches now allowed by FT21. No claim of a new general packet obstruction is made.

## 3. Fourth-moment mass control for the scalar comparison

Take finite zero-field free Ising models with \(J^-\le J^+\), and finite nonnegative source weights \(w^-\le w^+\). Put
\[
 V=E_+M_+^2>0,\quad v=E_-M_-^2>0,\quad
 U=M_+/\sqrt V,\quad Z=M_-/\sqrt V,\quad
 q=v/V=1-d,\quad Y=Z/\sqrt q.
 \tag{PR11}
\]
The common field \(t\) acting on \(U,Z\) is the same raw coefficient
\(h=t/\sqrt V\) on their stated sources. The final comparison of \(U,Y\) instead uses \(t/\sqrt V\) and \(t/\sqrt v\), respectively.

The existing BS23a source-specific martingale coloring also allows the stated source inequality. Couple the FK graphs increasingly. In one large cluster, let \(a_i\) be the smaller source mass in each small cluster and \(A\) its larger source mass. Then \(\sum_i a_i\le A\). With probability \(a_i/A\) assign the large cluster the fair color of small cluster \(i\); with the remaining probability assign a new independent fair color. Do this independently in different large clusters. Conditional on both graphs the large colors are independent and fair. Conditional on the small colors the expected large magnetization is \(\sum_i a_i\tau_i\). Zero-mass clusters contribute zero. Hence
\[
 E[U\mid Z]=Z,\qquad E(U-Z)^2=d.
 \tag{PR12}
\]
This is one coupling for the chosen scalar positive source, not a simultaneous martingale coupling of all fields.

Let
\[
 c(x)=E(U-x)_+-E(Z-x)_+ .
\]
Conditional Jensen and symmetry make \(c\) nonnegative and even. The stop-loss identities already proved in BS23f--BS23h, and the newly adopted FT7, give
\[
 \boxed{\quad
 \int_{\mathbb R}c(x)\,dx=\frac d2,\qquad
 0\le\int_{\mathbb R}x^2c(x)\,dx
   =\frac{EU^4-EZ^4}{12}
   \le\frac{d(1+q)}4.
 \quad}
 \tag{PR13}
\]
The last inequality is the additional fourth-moment input:
\(EU^4-EZ^4\le3(1-q^2)\). Ordinary Gaussian exponential domination of \(U\), also already established for the positive source, gives
\[
 0\le c(x)\le |x|^{-1}e^{-x^2/2}\quad(x\ne0).
 \tag{PR14}
\]

For all complex \(z\), integration of the second derivative of
\(\cosh(zx)\), followed by symmetry, proves the exact identity
\[
 \boxed{\quad
 L_U(z)-L_Z(z)=z^2J(z),\qquad
 J(z)=\int_{\mathbb R}e^{zx}c(x)\,dx,
 \quad L_T(z)=Ee^{zT}.
 \quad}
 \tag{PR15}
\]
All variables are bounded at the fixed finite graph, so the identity and differentiation are immediate there. PR14 also gives an integrable majorant on every fixed vertical strip.

For \(t\ge0\), set
\[
 J_0(t)=\int\cosh(tx)c(x)\,dx,\quad
 J_1(t)=\int x\sinh(tx)c(x)\,dx,\quad
 J_2(t)=\int x^2\cosh(tx)c(x)\,dx .
 \tag{PR16}
\]
These are nonnegative and are the first three derivatives, in orders zero through two, of \(J(t)\).

For any \(A>t\), define \(E_A(t)=\exp(-A^2/2+tA)\) and
\[
 \begin{split}
 B_0(d,q;t,A)
 &=\frac d2+\frac{d(1+q)}{4A^2}[\cosh(tA)-1]
                    +\frac{2E_A(t)}{A(A-t)},\\
 B_1(d,q;t,A)
 &=\frac{d(1+q)}{4A}\sinh(tA)
                    +\frac{2E_A(t)}{A-t},\\
 B_2(d,q;t,A)
 &=\frac{d(1+q)}4\cosh(tA)
                    +\frac{2A E_A(t)}{A-t}.
 \end{split}
 \tag{PR17}
\]
Then
\[
 \boxed{\qquad J_j(t)\le B_j(d,q;t,A),\quad j=0,1,2.\qquad}
 \tag{PR18}
\]

To check the inner integrals, the functions
\((\cosh(tx)-1)/x^2\) and \(\sinh(tx)/x\) increase with \(x\ge0\), as follows from their nonnegative power series. Their values at \(A\), and PR13, bound the inner parts. For \(J_0\), pay the entire mass \(d/2\) first and apply this argument to \(\cosh(tx)-1\). For the tails use PR14 and
\[
 \int_A^\infty e^{-x^2/2+tx}\,dx
 \le\frac{E_A(t)}{A-t},\qquad
 \int_A^\infty x e^{-x^2/2+tx}\,dx
 \le\frac{A E_A(t)}{A-t}.
 \tag{PR19}
\]
The first bound integrates a decreasing exponential whose logarithmic derivative has magnitude at least \(A-t\). Integration by parts gives the second. Evenness accounts for the factor two in PR17. These are tail bounds, not a differentiation of a previously bounded real-axis function.

For comparison with the old entire estimate, if \(s=|\operatorname{Re}z|<A\), then
\[
 \boxed{\quad
 |L_U(z)-L_Y(z)|
 \le |z|^2\left[
 B_0(d,q;s,A)+\frac d2(1+s^2)e^{s^2/2}\right].
 \quad}
 \tag{PR20}
\]
The first term is PR15. For the normalization correction, integrate
\(\partial_a L_Y(az)=zE[Y\sinh(azY)]\) from \(a=\sqrt q\) to \(1\).
The identity for \(\sinh\) as an integral of \(\cosh\) gives
\[
 |zE[Y\sinh(azY)]|
 \le a|z|^2 E[Y^2\cosh(asY)]
 \le a|z|^2(1+s^2)e^{s^2/2}.
\]
The last bound follows term by term from \(EY^{2k}\le(2k-1)!!\).
Thus the correction also retains the real part, rather than replacing it by \(|z|\) in its exponential. On the imaginary axis one may use the exact sharper bound \(d|z|^2\) from BS23c. The closed endpoint window below concerns positive real log derivatives; PR20 alone does not assert vanishing absolute entire-function error at that endpoint.

## 4. Direct comparison of actual magnetic response

For \(T=U,Z,Y\), define
\[
 p_T(t)=\log L_T(t),\quad
 m_T(t)=p_T'(t),\quad
 s_T(t)=p_T''(t)=\operatorname{Var}_{T,t}(T),\quad
 \mathcal H_T(t)=t m_T(t)-p_T(t).
 \tag{PR21}
\]
The underlying law is actually tilted by \(e^{tT}/L_T(t)\).
In particular \(\mathcal H_T(t)\) is the relative entropy of that tilted law with respect to its own zero-field law. No zero-field FK distribution is held fixed after tilting.

Abbreviate the right sides of PR17 by \(B_j\), and set
\[
 F_0=t^2B_0,\qquad F_1=2tB_0+t^2B_1,
\]
\[
 F_2=(2+5t^2+t^4)B_0+(4t+2t^3)B_1+t^2B_2,
 \qquad H_q(t)=\cosh(\sqrt q\,t).
 \tag{PR22}
\]
For every \(t\ge0\) and \(A>t\),
\[
 \boxed{\begin{split}
 |p_U(t)-p_Y(t)|
 &\le \frac{dt^2}{2}+\frac{F_0}{H_q(t)},\\
 |m_U(t)-m_Y(t)|
 &\le dt+\frac{F_1}{H_q(t)},\\
 |s_U(t)-s_Y(t)|
 &\le d(1+t^2)+\frac{F_2}{H_q(t)}.
 \end{split}}
 \tag{PR23}
\]
Also
\[
 |\mathcal H_U(t)-\mathcal H_Y(t)|
 \le t|m_U(t)-m_Y(t)|+|p_U(t)-p_Y(t)|.
 \tag{PR24}
\]

Here is a direct proof, including the denominators. Symmetry and Jensen for the nonnegative power series of \(\cosh(t\sqrt x)\) give
\[
 L_U(t)\ge\cosh t,\qquad L_Z(t)\ge H_q(t).
 \tag{PR25}
\]
GHS gives \(0\le m_U(t)\le t\), \(0\le m_Z(t)\le qt\), and
\(0\le s_U(t)\le1\), \(0\le s_Z(t)\le q\).
Ordinary positive-field GKS, at the common raw field in PR11, gives
\(m_U(t)\ge m_Z(t)\). If source weights also increase, first compare the graphs at fixed source, then increase the nonnegative field and the observable's nonnegative coefficients.

Let \(F=L_U-L_Z\). From PR15--PR18,
\[
 0\le F\le F_0,\qquad 0\le F'\le F_1,\qquad
 0\le F''\le2B_0+4tB_1+t^2B_2 .
\]
Consequently
\[
 0\le p_U-p_Z\le F/L_Z,\qquad
 0\le m_U-m_Z=(F'-m_ZF)/L_U\le F'/L_U.
\]
Since \(L_Z''/L_Z=s_Z+m_Z^2\le1+t^2\),
\[
 |s_U-s_Z|
 \le\frac{F''+(1+t^2)F+2tF'}{L_U}
 \le\frac{F_2}{H_q(t)} .
 \tag{PR26}
\]
This comparison does not assert a sign for the covariance difference.

Finally \(p_Z(t)=p_Y(\sqrt q\,t)\). GHS implies
\[
 0\le p_Y-p_Z\le dt^2/2,\qquad
 0\le m_Y-m_Z\le dt.
 \tag{PR27}
\]
For the susceptibility correction, the existing scalar Lee--Yang product with \(2\sum_j\lambda_j=1\) gives
\[
 p_Y'''(t)
 =-4t\sum_j\lambda_j^2
               \frac{3-t^2\lambda_j}{(1+t^2\lambda_j)^3},
 \qquad |p_Y'''(t)|\le tK_Y\le2t.
 \tag{PR28}
\]
The bound uses \(|3-u|/(1+u)^3\le3\) for \(u\ge0\), and \(K_Y\le2\).
Therefore
\[
 |s_Y(t)-q s_Y(\sqrt q\,t)|\le d(1+t^2).
 \tag{PR29}
\]
Combining PR26--PR29 proves PR23. Formula PR24 is the exact entropy identity.

## 5. A closed growing window

Suppose \(0<\epsilon\le1/2\) and \(d\le\epsilon\). Define
\[
 A_\epsilon=\sqrt{2\log(2/\epsilon)},\qquad
 T_\epsilon=A_\epsilon/2 .
 \tag{PR30}
\]
These use any proved upper bound \(\epsilon\) for the variance loss, so no unknown exact variance ratio is required to choose the field window.
If \(d=0\), the scalar martingale has \(E(U-Z)^2=0\), so \(U=Z\) almost surely and \(q=1\). All comparisons are then identities for every real field; no window restriction is needed. In particular an exactly critical thermal schedule with zero infinite-volume loss needs no logarithm of a zero upper bound.

**Theorem.** There is a universal numerical constant, for example \(200\), such that
\[
 \boxed{\begin{split}
 \sup_{0\le t\le T_\epsilon}
 \bigl(&|p_U-p_Y|+|m_U-m_Y|+|s_U-s_Y|
                    +|\mathcal H_U-\mathcal H_Y|\bigr)\\
 &\le
 200\left[
 A_\epsilon^4\epsilon+
 A_\epsilon^2e^{-A_\epsilon/(2\sqrt2)}
 \right]\longrightarrow0 .
 \end{split}}
 \tag{PR31}
\]
The limit is as \(\epsilon\downarrow0\). The bound is uniform over every finite graph, nonnegative ordered source pair and coupling pair specified in Section 3.

**Proof.** In PR17 use \(A=A_\epsilon\), \(d\le\epsilon\), and \(1+q\le2\).
Since \(t\le A/2\) and \(e^{-A^2/2}=\epsilon/2\),
\[
 B_0\le\epsilon/2+\frac{5\epsilon e^{tA}}{2A^2},\qquad
 B_1\le\frac{5\epsilon e^{tA}}{2A},\qquad
 B_2\le\frac{5\epsilon e^{tA}}2.
 \tag{PR32}
\]
In addition \(q\ge1/2\), \(A>1\), and
\[
 \frac{\epsilon e^{tA}}{H_q(t)}
 \le2\epsilon e^{(A-\sqrt q)t}
 \le4e^{-\sqrt q A/2}
 \le4e^{-A/(2\sqrt2)}.
 \tag{PR33}
\]
The maximum occurs at \(t=A/2\) because \(A>\sqrt q\).
Retaining this real-axis denominator is what permits the closed endpoint.

For explicit bookkeeping, PR22--PR23 and PR32 give respectively the coarse upper bounds
\[
 \begin{split}
 |p_U-p_Y|&\le\epsilon A^2/4+(5/2)e^{-A/(2\sqrt2)},\\
 |m_U-m_Y|&\le\epsilon A+(25/2)A e^{-A/(2\sqrt2)},\\
 |s_U-s_Y|&\le4\epsilon A^4+60A^2 e^{-A/(2\sqrt2)} .
 \end{split}
 \tag{PR34}
\]
For the third line one may use
\(F_2\le2\epsilon A^4+15\epsilon e^{tA}A^2\) before adding the normalization correction. These deliberately nonoptimal constants hold for \(A>1\).
Multiplying the second line by \(t\le A/2\) and adding the first bounds the entropy difference by
\((3/4)\epsilon A^2+(35/4)A^2e^{-A/(2\sqrt2)}\).
Their sum is bounded by the displayed constant in PR31. \(\square\)

At fixed \(t\), PR17 also recovers the old \(d^{1-o(1)}\) response rate, with more explicit powers of \(A\) in the remainders. That rate and the possibility of differentiating at fixed real field were already in TS29--TS32. Direct substitution into the older bound
\[
 \mathcal E_T(d)=\tfrac52 T^2d
       \exp[T^2+T\sqrt{2\log(2/d)}]
\]
allows \(T=a\sqrt{2\log(2/d)}\) only when
\(a^2+a<1/2\), or \(a<(\sqrt3-1)/2\).
PR31 reaches \(a=1/2\) for these actual real responses. This comparison concerns the displayed sufficient estimates; no impossibility beyond PR1 is asserted.

The fourth-order input PR13 sharpens the kernel remainders in PR17 and the polynomial prefactor of the explicit field window. The removal of the extra \(e^{T^2}\), the direct denominator estimate and the growing-window conclusion are additional uses of the same martingale structure. PR31 does not create a new amplitude assumption or prove one.

## 6. Original boundary and thermal consequence

First hold each finite positive source and each smaller finite graph fixed, exhaust by genuine larger free graphs, and pass bounded source moments and entire functions to the prescribed state. A subsequence of the finite scalar joint laws preserves the martingale identity as in BS23a. PR13 and all the subsequent inequalities pass to this limit. Only afterward may the source scale, box radius, temperature and field window vary.

For the original compact probe and a containing free box of integer radius \(R\), use the proved bound
\[
 d_{N,R}=1-v_{N,R}/V_N\le C_f N/R.
\]
For any integer schedule \(R=R_N\) with \(R_N/N\to\infty\) along all real \(N\to\infty\), set
\(\epsilon_N=C_fN/R_N\) once it is at most \(1/2\).
Then PR31 applies uniformly for
\[
 \boxed{\quad
 0\le t\le
 \sqrt{\tfrac12\log\!\left(\frac{2R_N}{C_fN}\right)} .
 \quad}
 \tag{PR35}
\]
Thus the actual finite-free and specified infinite-free pressure, magnetization, susceptibility and magnetic entropy agree on a source-strength interval tending to infinity. The original source is unchanged and both final laws use their own zero-field variance. The convergence is not restricted to integer source scales or a regular-scale subsequence.

The same result applies to the already proved thermal loss budget, with
\(s_N=(\beta_c-\beta_N)\chi_{\lceil N\rceil}\):
\[
 \epsilon_{N,R}=C_f[N/R+s_NR/N],\qquad
 \epsilon_N^{\rm infinite}=C_f\sqrt{s_N},
 \tag{PR36}
\]
provided the chosen upper bound tends to zero and is eventually at most \(1/2\). Apply PR30--PR31 with that upper bound. For example, a finite schedule with \(R/N\asymp s_N^{-1/2}\), when \(s_N>0\), has \(\epsilon_{N,R}=O_f(\sqrt{s_N})\). The new allowed normalized field therefore grows at the leading scale
\(\sqrt{\tfrac14\log(1/s_N)}\); the exact allowed value is PR30 with its proved constant, not an unqualified asymptotic equality for the cutoff.

A fixed patch from Section 2 has only a positive retained variance fraction, which need not tend to one. PR31 is consequently not an additional small-error theorem for that fixed patch. Its positive nonlinear certificate continues to transfer by FT24 or FT27. The source-star input actually evaluated in PR9 remains too small, and no stronger patch magnetic suppression or bounded normalized zero is supplied here.

## 7. Intake and remaining input

The relevant new unit-3.3.8 manuscripts were read completely at the intake commit:

- [magnetic-dissipation-batch-06.md](https://github.com/TheorySwampland/ising-model/blob/3b9e1c32f0f16780ef15d6362e03fcaba241851e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/magnetic-dissipation-batch-06.md), blob edee9892bda91f632c951df483defd7dce774e36. Its scalar strict-elasticity estimate retains the actual fourth defect or sixth-to-fourth ratio. Its cumulative positive-defect implication assumes that defect throughout the scale interval. It supplies no original positive-defect floor. Its wider virial ancestor chain is not adopted in this note.
- [field-weighted-cut-batch-06.md](https://github.com/TheorySwampland/ising-model/blob/3b9e1c32f0f16780ef15d6362e03fcaba241851e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/field-weighted-cut-batch-06.md), blob 78c54e22d6933fdb96debead6b51bf054227355e. Its finite edge-pressure estimate was reconstructed: the derivative is \(m_xm_y+C_h(x,y)-G_0(x,y)\), between zero and \(m_xm_y\). Its relative joint pressure window requires \(M(u)/u=o(L)\); its own FW24--FW26 exclude that sufficient window at bounded critical normalized field. The independent-free-cell loss of pressure is a variance-based loss, not a nonlinear amplitude. None of those scale results is a premise of PR31.

The new primary literature scope check was Camia--El Dakkak--Peccati, [Power-law correction in the probability density function of the critical Ising magnetization](https://doi.org/10.1007/s11040-025-09517-z), published 6 August 2025. The model and scope in Section 2, Section 4, Section 6 and the statement of Lemma 7.1 were inspected. Its rigorous results are stated for \(d=2\); the density discussion in Section 4 uses an uncontrolled Laplace approximation, and Section 6's higher-dimensional extension assumes a scaling limit and an equation of state. No three-dimensional amplitude or screening estimate is adopted. Lemma 7.1's proof was not newly audited.

No numerical critical-coupling value, finite-size extrapolation, or old checker is used here. PR3--PR10 complete and evaluate a specific finite input; PR13--PR36 are analytic scale-control statements. The original fixed pure-power normalization, full real-mesh field and Schwartz mixed-moment limit, non-Gaussian amplitude, OS/clustering and full Möbius covariance remain open. The source-scale input still sought is a real suppression, positive fourth amplitude or bounded normalized first zero in an actual growing fixed free patch. A loss caused by cooling, or by cutting the patch into independent cells, cannot by itself replace that nonlinear input.
