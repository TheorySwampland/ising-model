# General-cycle coefficient reduction and root-difference compensation

Unit **Ising 3.3.6**. Authors/development: **/root/peer_survey_recent** and **/root**. Date: **2026-10-12 UTC**. This is a new complete author manuscript for nonauthor review. It is separate from the unchanged 227-LF first checkpoint.

**Outcome.** Three finite statements are proved here. First, for every finite inhomogeneous ferromagnetic simple cycle, the actual original-free-law/native-kernel covariance is nonnegative whenever the two even test sets differ by the marked root pair. Second, the complete coefficient property for all finite cycles is equivalent to nonnegativity of **sixteen explicit continuous functions on an eight-dimensional closed cube**. This is an exact reduction: its tight endpoint values are limits of actual finite cycle coefficients, with a quantitative finite realization for a strictly negative interior endpoint. Third, the all-upper endpoint function is nonnegative on the entire cube.

The joint nonnegativity of the remaining fifteen functions remains **unresolved**. There is no proof here of the unrestricted cycle coefficient property and no exhibited negative endpoint or actual finite-cycle counterexample. A negative coefficient would not by itself exhibit a physical exterior that violates the free-baseline comparison. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. The original pair law and the native cycle kernel

Let \(G=(V,E)\) be a finite simple cycle, with finite original strengths \(J_e\ge0\), zero field and free boundary. Its ordinary Ising law is
\(\mu(\sigma)=Z^{-1}\exp(\sum_eJ_e\sigma_e)\), and
\(\mathbb P=\mu\otimes\mu\) consists of two independent original replicas. Put \(\eta_x=\sigma_x\sigma'_x\) and \(D=\{x:\eta_x=-1\}\).

For distinct roots \(i,j\), let \(P,Q\) be the two root-to-root edge arcs; both are nonempty and partition E. On each overlap sector use only the retained induced original edges, at doubled strengths. A native correlation is zero if either root is missing or if the roots lie in distinct native components. Write
\[
 k_{ij}(D)=\mathbf1_{\{i,j\in D\}}
       \langle s_is_j\rangle^{\mathrm f}_{G[D],2J,0},
 \qquad K_{ij}(\eta)=k_{ij}(D)+k_{ij}(V\setminus D).
\]
Thus \(0\le K_{ij}\le1\); the diagonal extension is \(K_{ii}=1\).

The finite conditional law is paid directly. Given \(\eta\), one has \(\sigma'_x=\eta_x\sigma_x\), and the pair weight is
\(\exp\{\sum_{e=xy}J_e\sigma_x\sigma_y(1+\eta_x\eta_y)\}\).
This factors into the two free zero-field sector laws at the same original strengths doubled. Opposite-sector spin products have zero conditional expectation by the independent sector flips. Consequently \(E_{\mathbb P}(\sigma_i\sigma_j\mid\eta)=K_{ij}\), so averaging recovers the original correlation g defined below.

Use the matching original and native edge parameters
\[
 u_e=\tanh J_e,\qquad
 t_e=\tanh(2J_e)=\phi(u_e),\qquad
 \phi(z)=\frac{2z}{1+z^2},\qquad
 u_F=\prod_{e\in F}u_e,\quad t_F=\prod_{e\in F}t_e .
 \tag{GC1}
\]
Empty products equal one. Set
\[
 p=u_P,\quad q=u_Q,\quad a=t_P,\quad b=t_Q,\qquad
 D_0=(1+pq)^2,\quad
 g=\frac{p+q}{1+pq},\quad
 \gamma=\frac{a+b}{1+ab}.
 \tag{GC2}
\]
Here g is the original cycle correlation between i,j and \(\gamma\) is the full native cycle correlation. No magnetic field is introduced.

The original bond signs \(\tau_e=\sigma_x\sigma_y\) have the law of independent signs with means \(u_e\), conditioned on \(\tau_E=1\). The global root spin is independently fair. This follows directly from the two-to-one map from spins to bond configurations satisfying the cycle parity constraint.

Every even vertex set A has exactly two edge representatives T with boundary \(\partial T=A\), related by complementation. The character is \(\sigma_A=\tau_T\). One may construct T successively around the cycle; even parity of A makes the last choice consistent. For even A,B choose representatives T,U and put
\[
 Y=\sigma_A\sigma'_B=\tau_T\tau'_U,\qquad
 R=T\triangle U.
 \tag{GC3}
\]
Changing either representative by E changes no random variable under the corresponding parity-conditioned original law.

For either arc F define
\[
 x_F=u_{T\cap F},\quad \bar x_F=u_{F\setminus T},
 \quad y_F=u_{U\cap F},\quad \bar y_F=u_{F\setminus U},
\]
\[
 \alpha_F=x_Fy_F+\bar x_F\bar y_F,\qquad
 \beta_F=x_F\bar y_F+\bar x_Fy_F,\qquad
 c_F=\prod_{e\in F}\frac{1+u_e^2}{2}.
 \tag{GC4}
\]
Bars denote complementary subsets. In particular
\(x_F\bar x_F=y_F\bar y_F=u_F\) and \(c_Pa=p,c_Qb=q\).

All formulas in the next section use products and positive denominators and hold at zero strengths as well.

## 2. Both original parity constraints and the exact coefficient residual

Let \(I_F\), for an arc F, indicate that every overlap bond \(\tau_e\tau'_e\) on F is plus one. This is the all-equal event on the arc's vertices. Let \(I_E\) be the analogous full-cycle event.

Before imposing the two original parity constraints,
\[
 E[\mathbf1_{\{\tau=\tau'\}}\tau^m(\tau')^n]
 =\begin{cases}(1+u^2)/2,&m+n\ \mathrm{even},\\u,&m+n\ \mathrm{odd}.\end{cases}
\]
Each parity expansion has two terms. Each parity event has probability \((1+pq)/2\). The two indicators contribute a combined factor one quarter, which cancels against the factor one quarter in the product of the conditioning probabilities and leaves exactly \(D_0=(1+pq)^2\).

For equal choices of the two parity flips, the exponents on a constrained edge retain their xor parity; unequal choices interchange it. Multiplying the one-edge factors and retaining all four products gives
\[
 \begin{aligned}
 D_0 E_{\mathbb P}(I_PY)
   &=c_P\{t_{R\cap P}\alpha_Q+t_{P\setminus R}\beta_Q\},\\
 D_0 E_{\mathbb P}(I_QY)
   &=c_Q\{t_{R\cap Q}\alpha_P+t_{Q\setminus R}\beta_P\},\\
 D_0 E_{\mathbb P}(I_EY)
   &=2c_Pc_Q(t_R+t_{E\setminus R}).
 \end{aligned}
 \tag{GC5}
\]
The last factor two counts the two equal and two unequal parity-flip choices.

A proper connected induced part of a cycle is a path. The two root arcs therefore contribute a and b when their respective overlaps are all equal. When both occur, the native correlation is \(\gamma\), not \(a+b\). The exact kernel is
\[
 K_{ij}=aI_P+bI_Q-ab\gamma I_E.
 \tag{GC6}
\]
Indeed \(a+b-ab(a+b)/(1+ab)=(a+b)/(1+ab)\). This negative full-cycle correction is retained throughout.

Put
\[
 N=(x_Px_Q+\bar x_P\bar x_Q)
       (y_Py_Q+\bar y_P\bar y_Q),
 \qquad
 r=t_{R\cap P},\quad s=t_{P\setminus R},\quad
 v=t_{R\cap Q},\quad w=t_{Q\setminus R}.
\]
Then \(a=rs,b=vw\) and \(E_{\mathbb P}Y=N/D_0\). Finite duplication, or direct native averaging, gives \(E_{\mathbb P}K_{ij}=g\). Combining GC5–6 yields
\[
 \boxed{\begin{aligned}
 \mathcal F(r,s,v,w)
 &:=
 D_0\operatorname{Cov}_{\mathbb P}(K_{ij},Y)\\
 &=p(r\alpha_Q+s\beta_Q)+q(v\alpha_P+w\beta_P)
     -2pq\,H(r,s,v,w)-gN,\\
 H(r,s,v,w)&=\frac{(rs+vw)(rv+sw)}{1+rsvw}.
 \end{aligned}}
 \tag{GC7}
\]
The first equality in GC7 refers to the actual native coordinates; the displayed expression also defines \(\mathcal F\) at other coordinates with the original products fixed.

Every original moment and both original parity normalizers remain present. No different domain law, source-current weighting or independently chosen original/native correlation pair has been inserted. Complementing T or U only permutes the complementary factors and leaves the represented covariance unchanged.

For example, \(T=U=\varnothing\) gives
\(\alpha_P=1+p^2,\beta_P=2p\) and similarly for Q. The first three terms reduce to \((p+q)(1+pq)=gN\), so the constant test has zero covariance. Equal representatives recover the known diagonal-character projection identity stated in Section 8.

## 3. Product bounds and separate concavity

For any edge set F,
\[
 \phi(u_F)\le t_F\le1.
 \tag{GC8}
\]
For two numbers in [0,1],
\((1+x^2)(1+y^2)\le2(1+x^2y^2)\).
Induction gives \(c_F\le(1+u_F^2)/2\). Since \(c_F>0\) and \(t_F=u_F/c_F\), this proves the lower bound, including zeros and the empty set.

Direct differentiation gives
\[
 \partial_r^2H
 =\frac{2sv(1-s^2w^2)(1-v^2w^2)}
          {(1+rsvw)^3}\ge0.
 \tag{GC9}
\]
The permutations \((r\,s)(v\,w)\), \((r\,v)(s\,w)\) and \((r\,w)(s\,v)\) preserve H and act transitively on its coordinates. Hence H is convex in each coordinate separately, and \(\mathcal F\) is concave in each native coordinate when the original products are fixed.

The coarse intervals obtained by applying GC8 only to \(R\cap P,P\setminus R,R\cap Q,Q\setminus R\) are sufficient relaxations. A negative endpoint in such a coarse rectangle need not be physically attainable with the original character splits fixed. Section 5 replaces them by tight intervals grouped by the two character bits and proves an exact equivalence.

## 4. A complete family: the tests differ by the root pair

**Theorem GC-R.** For every finite inhomogeneous ferromagnetic simple cycle, distinct roots i,j, and even subsets A,B with \(A\triangle B=\{i,j\}\),
\[
 \operatorname{Cov}_{\mathbb P}(K_{ij},\sigma_A\sigma'_B)\ge0.
 \tag{GC10}
\]
The roots may be nonadjacent and A,B may have arbitrarily many other marks.

First take strictly positive finite strengths. Since \(\partial R=\{i,j\}\), R is one of the two root arcs. Choose the representatives so that \(R=P\). Then \(s=v=1,r=a,w=b,\alpha_P=2p,\beta_Q=2q\). Set \(L=\alpha_Q\) and \(M=\beta_P\). Because U equals T on Q and complements it on P,
\[
 2q\le L\le1+q^2,\qquad
 2p\le M\le1+p^2,\qquad N=pL+qM.
 \tag{GC11}
\]
For example \(L=x_Q^2+\bar x_Q^2\) and \(x_Q\bar x_Q=q\). The lower bound is a square and the upper bound is
\((1-x_Q^2)(1-\bar x_Q^2)\ge0\). The M bounds follow identically.

Thus GC7 becomes
\[
 D_0\operatorname{Cov}_{\mathbb P}(K_{ij},Y)
 =pL(a-g)+qM(b-g)
       +2pq\left(2-\frac{(a+b)^2}{1+ab}\right).
 \tag{GC12}
\]
The negative native correction remains in this expression.

Put \(a_*=\phi(p)\), \(b_*=\phi(q)\). By GC8,
\(a\in[a_*,1]\), \(b\in[b_*,1]\). The right side of GC12 is separately concave because
\[
 \partial_a^2\frac{(a+b)^2}{1+ab}
    =\frac{2(1-b^2)^2}{(1+ab)^3}\ge0
\]
and the same holds in b. It suffices to bound its endpoint values.

Label the arc with the larger original product as P; complement U if necessary to retain \(R=P\), which changes no character. Then \(p\ge q>0\), and
\[
 b_*\le g\le a_*<1.
 \tag{GC13}
\]
The two differences have respective nonnegative numerators
\((p-q)(1-q^2)\) and \((p-q)(1-p^2)\), over positive denominators.

At \(b=1\) and either a endpoint all three terms in GC12 are nonnegative, since \(a\ge a_*\ge g\) and the bracket is \(1-a\).

At \(b=b_*\), the first coefficient is nonnegative and the second nonpositive. Use \(L\ge2q\), \(M\le1+p^2=2p/a_*\) to obtain
\[
 \frac{\text{right side of GC12}}{2pq}
 \ge a-g+\frac{b_*-g}{a_*}
           +2-\frac{(a+b_*)^2}{1+ab_*}.
 \tag{GC14}
\]
At \(a=1\), replacing \(g\) by its upper bound \(a_*\) gives
\((1-a_*)(1+b_*/a_*)\ge0\).
At \(a=a_*\), the same replacement gives
\[
 1+\frac{b_*}{a_*}
   -\frac{(a_*+b_*)^2}{1+a_*b_*}
 =\frac{(1-a_*^2)(1+b_*/a_*)}{1+a_*b_*}\ge0.
\]
Separate concavity completes the proof at positive strengths. Every finite-spin covariance is continuous in the original strengths, so taking any zero strengths as limits proves GC10 in full. No singular division is used at that final limit.

GC-R proves only this specified test family. Its sign does not resolve GC7 for arbitrary distinct even A,B.

## 5. The eight original data and the tight sixteen endpoint functions

Partition each arc according to the two membership bits of its edge representatives:
\[
 E_{F,ab}=\{e\in F:(\mathbf1_T(e),\mathbf1_U(e))=(a,b)\},
 \qquad
 z_{F,ab}=\prod_{e\in E_{F,ab}}u_e,
 \quad F\in\{P,Q\},\quad (a,b)\in\{0,1\}^2 .
 \tag{GC15}
\]
An empty type has product one. These are eight data in [0,1]. They determine every original product in GC7:
\[
 \begin{gathered}
 p=\prod_{a,b}z_{P,ab},\qquad q=\prod_{a,b}z_{Q,ab},\\
 x_F=z_{F,10}z_{F,11},\quad
 \bar x_F=z_{F,00}z_{F,01},\quad
 y_F=z_{F,01}z_{F,11},\quad
 \bar y_F=z_{F,00}z_{F,10}.
 \end{gathered}
\]
Then \(\alpha_F,\beta_F,N,g,D_0\) retain their definitions GC2, GC4 and GC7. Let \(\mathcal F_{\boldsymbol z}\) denote the rational expression in GC7 formed from these data.

The xor group contains precisely types 01 and 10. Applying GC8 separately to each type gives the tighter intervals
\[
 \begin{aligned}
 r&\in[\ell_r,1],&\ell_r&=\phi(z_{P,01})\phi(z_{P,10}),\\
 s&\in[\ell_s,1],&\ell_s&=\phi(z_{P,00})\phi(z_{P,11}),\\
 v&\in[\ell_v,1],&\ell_v&=\phi(z_{Q,01})\phi(z_{Q,10}),\\
 w&\in[\ell_w,1],&\ell_w&=\phi(z_{Q,00})\phi(z_{Q,11}).
 \end{aligned}
 \tag{GC16}
\]
They keep both original character bits. At fixed data the four groups are disjoint.

For \(\varepsilon\in\{0,1\}^4\), let \(\boldsymbol t_\varepsilon(\boldsymbol z)\) have coordinate \(\ell_d\) when \(\varepsilon_d=0\) and coordinate one when \(\varepsilon_d=1\), for \(d=r,s,v,w\). Define the sixteen functions by the explicit formula
\[
 \boxed{\quad
 \Phi_\varepsilon(\boldsymbol z)
   =\mathcal F_{\boldsymbol z}
           (\boldsymbol t_\varepsilon(\boldsymbol z)),
 \qquad \boldsymbol z\in[0,1]^8 .
 \quad}
 \tag{GC17}
\]
This definition involves only products, \(\phi(z)=2z/(1+z^2)\), and the rational expression GC7. Every denominator is at least one, so each \(\Phi_\varepsilon\) is continuous on the entire closed cube.

Separate concavity pays the sufficiency statement
\[
 \mathcal F_{\boldsymbol z}(r,s,v,w)
       \ge\min_{\varepsilon\in\{0,1\}^4}
                     \Phi_\varepsilon(\boldsymbol z)
 \quad\text{on the rectangle GC16}.
 \tag{GC18}
\]
Apply one-coordinate concavity successively in the four intervals. A degenerate interval is a single point and needs no interpolation denominator. No claim about the signs of the sixteen endpoint functions has entered.

**Theorem GC-E.** The following two assertions are equivalent.

1. Every finite simple cycle with finite nonnegative original strengths, every distinct root pair and every two even test subsets satisfy the coefficient inequality in GC10 without its root-difference restriction.
2. All sixteen functions in GC17 are nonnegative at every point of \([0,1]^8\).

Theorem GC-E is an equivalence, not a proof that either assertion is true.

## 6. Actual finite-cycle realizations, necessity and a negative-margin bound

First fix all eight data strictly inside (0,1), and write
\(\lambda_{F,ab}=-\log z_{F,ab}\in(0,\infty)\).
Fix one endpoint choice \(\varepsilon\).

Construct each arc by concatenating four nonempty segments, in the order 00,01,10,11. Every edge in a segment receives that segment's two T/U bits. The two arcs join only at their endpoints i,j. Distinct internal vertices make a simple cycle. At least four edges lie on each arc, so the roots are nonadjacent.

If the coordinate group containing a type is at its lower endpoint, realize that type by one edge with original parameter \(u_e=z_{F,ab}\). Its native product is exactly \(\phi(z_{F,ab})\). If its group is at the upper endpoint, realize that type by n consecutive edges, each with
\[
 u_e=z_{F,ab}^{\,1/n},\qquad
 J_e=\operatorname{arctanh}(u_e)\in(0,\infty),
 \qquad
 \prod_{\text{type}} t_e
   =\operatorname{sech}(\lambda_{F,ab}/n)^n
       \longrightarrow1.
 \tag{GC19}
\]
All strengths are actual finite positive original Ising strengths at every finite n. Doubling those same strengths gives the displayed native product.

In both choices the original product of the type is exactly \(z_{F,ab}\). Thus the original eight data, \(\alpha,\beta,N,g\) and both parity normalizers remain unchanged for every n. Define T_n,U_n by the assigned edge bits and put \(A_n=\partial T_n,B_n=\partial U_n\). Both are genuine even vertex sets. The edge order is immaterial to the original product formulas; no effective-domain substitution or conditional law is introduced.

Every native coordinate is the product of its two type factors. The four coordinate groups may be compressed or subdivided independently, so this realizes all sixteen endpoint choices in the limit. A group at a lower endpoint is exact at every n.

There is an elementary quantitative convergence estimate. Since
\(\log\cosh x\le x^2/2\) for \(x\ge0\), obtained by integrating \(\tanh x\le x\), the product of the two native type factors in an upper group satisfies
\[
 0\le1-t_d(n)
 \le\frac{\lambda_{\mathrm{type}\,1}^2+
                 \lambda_{\mathrm{type}\,2}^2}{2n},
 \qquad d\ \text{an upper group}.
 \tag{GC20}
\]
Indeed the product is at least the exponential of the negative quantity on the right, and \(1-e^{-x}\le x\).

Applying GC7 on every constructed actual finite cycle gives
\[
 \lim_{n\to\infty}
 D_0(\boldsymbol z)\,
 \operatorname{Cov}_{\mathbb P_n}
   (K^{(n)}_{ij},\sigma_{A_n}\sigma'_{B_n})
   =\Phi_\varepsilon(\boldsymbol z).
 \tag{GC21}
\]
This is convergence of explicit finite numerical expressions. No common infinite graph or infinite Gibbs-state limit is required.

If assertion 1 of GC-E holds, the left side is a limit of nonnegative numbers. Hence every endpoint function is nonnegative on the open cube. Continuity extends this to the closed cube. Conversely, assertion 2 and GC18 apply to the eight data of any actual finite cycle, including empty types or zero strengths, and prove its coefficient sign because \(D_0>0\). This proves GC-E.

For an explicit negative-margin realization, differentiate H once:
\[
 \partial_rH
 =\frac{2rsv+w(s^2+v^2)+r^2s^2v^2w-s^2v^2w^3}
          {(1+rsvw)^2},
 \qquad 0\le\partial_rH\le4 .
 \tag{GC22}
\]
The numerator is nonnegative because
\(s^2+v^2-s^2v^2w^2\ge0\).
For the upper bound, write H as its nonnegative numerator divided by \(1+rsvw\): the quotient derivative is at most
\([2rsv+w(s^2+v^2)]/(1+rsvw)\le4\).
The symmetries used in GC9 give the same bounds in each coordinate.

Every linear coefficient of \(\mathcal F_{\boldsymbol z}\) is between zero and two, and \(2pq\,\partial_dH\) is between zero and eight. Consequently
\(\lvert\partial_d\mathcal F_{\boldsymbol z}\rvert\le8\).
Let
\(\Lambda_\varepsilon(\boldsymbol z)\) be the sum of
\(\lambda_{F,ab}^2\) over the types belonging to upper-endpoint groups. The finite realization above therefore obeys
\[
 \left|
 D_0\,\operatorname{Cov}_{\mathbb P_n}
    (K^{(n)}_{ij},\sigma_{A_n}\sigma'_{B_n})
       -\Phi_\varepsilon(\boldsymbol z)
 \right|
 \le\frac{4\Lambda_\varepsilon(\boldsymbol z)}{n}.
 \tag{GC23}
\]
The original-data denominator D_0 is fixed and lies in [1,4].

If an interior endpoint has value \(-m<0\), any positive integer
\(n>4\Lambda_\varepsilon/m\) gives a strictly negative coefficient on the corresponding actual finite cycle. If \(\Lambda_\varepsilon=0\), the all-lower endpoint is already attained with one edge per type. The construction uses at most \(8n\) edges. No search for such data or mathematical enumeration has been performed.

The necessity proof on the boundary must retain its order. A negative value at a point with some zero or unit data would, by continuity, give a negative point strictly inside the cube, where GC19–23 apply. One must not hold a zero product fixed and claim that its native product can approach one by subdivision: a zero original edge forces a zero native edge. Likewise a unit product is handled by interior approximation, not a finite infinite-strength edge. The equivalence uses continuous extension after the interior realizations.

These endpoint functions are limits of actual **coefficient numerators**, not independently chosen probabilities. A strictly negative endpoint would disprove the universal coefficient property on a real finite original-J/native-2J cycle. It would not automatically construct a physical exterior with a negative source-baseline difference: that further claim would need the actual multiplier's complete weighted coefficient sum.

## 7. One complete endpoint sign: all native coordinates upper

**Proposition GC-U.** For every eight-tuple of original type products in the closed cube,
\[
 \Phi_{(1,1,1,1)}(\boldsymbol z)
       =\mathcal F_{\boldsymbol z}(1,1,1,1)\ge0.
 \tag{GC24}
\]
This is one specified endpoint of GC-E, not the full coefficient property.

First take all eight type products positive. Write
\(L_{F,ab}=-\log z_{F,ab}\ge0\), and introduce the logarithmic differences
\[
 x=L_{P,00}-L_{P,11},\quad y=L_{P,01}-L_{P,10},
 \qquad x'=L_{Q,00}-L_{Q,11},\quad y'=L_{Q,01}-L_{Q,10}.
\]
Direct multiplication of GC15's original factors gives
\[
 \alpha_P=2p\cosh x,\quad\beta_P=2p\cosh y,\quad
 \alpha_Q=2q\cosh x',\quad\beta_Q=2q\cosh y',
 \qquad N=2pq\{\cosh(x+x')+\cosh(y+y')\}.
\]
For the last identity the two factors in N are
\(2\sqrt{pq}\cosh[(x+x'+y+y')/2]\) and
\(2\sqrt{pq}\cosh[(x+x'-y-y')/2]\).
Since \(H(1,1,1,1)=2\), GC7 divided by \(2pq>0\) becomes
\[
 F_\uparrow:=\frac{\Phi_{(1,1,1,1)}}{2pq}
 =\cosh x+\cosh y+\cosh x'+\cosh y'-2
       -g\{\cosh(x+x')+\cosh(y+y')\}.
 \tag{GC25}
\]

Set \(a_0=|x|+|y|\), \(b_0=|x'|+|y'|\). The sums of the four nonnegative L's on each arc dominate the respective absolute differences, so
\(p\le e^{-a_0}\), \(q\le e^{-b_0}\).
The original correlation g is separately nondecreasing in p,q: its p derivative is
\((1-q^2)/(1+pq)^2\ge0\), and likewise in q. Hence
\[
 0\le g\le
 \frac{\cosh[(a_0-b_0)/2]}{\cosh[(a_0+b_0)/2]}.
 \tag{GC26}
\]
Also \(\cosh(x+x')\le\cosh(|x|+|x'|)\), and similarly for y. Replacing both sums by these upper bounds, and g by GC26's upper bound, can only lower the right side of GC25.

Put
\(A_0=a_0/2\), \(B_0=b_0/2\),
\(d=(|x|-|y|)/2\), \(e=(|x'|-|y'|)/2\).
Then \(|d|\le A_0\), \(|e|\le B_0\), and the hyperbolic addition formulas yield
\[
 F_\uparrow\ge2Q,\qquad
 Q=\cosh A_0\cosh d+\cosh B_0\cosh e-1
       -\cosh(A_0-B_0)\cosh(d+e).
 \tag{GC27}
\]

We prove \(Q\ge0\) on this whole rectangle. Its symmetry allows \(A_0\ge B_0\). Replacing d,e by their absolute values leaves the first two terms fixed and can only decrease Q, so it suffices to take \(0\le d\le A_0\), \(0\le e\le B_0\). Let \(C_0=A_0-B_0\ge0\), and write
\[
 L=\cosh A_0-\cosh C_0\cosh e
   \ge\cosh A_0-\cosh C_0\cosh B_0
   =\sinh C_0\sinh B_0\ge0,
\]
\[
 M=\cosh C_0\sinh e\ge0,\qquad
 N_0=\cosh B_0\cosh e-1\ge0.
\]
Thus \(Q=L\cosh d-M\sinh d+N_0\).
If \(L\ge M\), its first two terms equal
\((L-M)\cosh d+Me^{-d}\ge0\).
If \(L<M\), their derivative is
\(L\sinh d-M\cosh d<0\) for all \(d\ge0\). Therefore
\[
 Q(d)\ge Q(A_0)
 =\sinh A_0\{\sinh A_0-\sinh(C_0+e)\}\ge0,
 \tag{GC28}
\]
because \(C_0+e\le C_0+B_0=A_0\). The displayed identity uses
\(\cosh B_0-\cosh C_0\cosh A_0=-\sinh C_0\sinh A_0\).
The case \(A_0=B_0=0\) is included in the first branch. This proves GC24 when all type products are positive, including products equal to one.

For zero products, pass to the limit in the original rational function \(\Phi_{(1,1,1,1)}\), which is continuous on the closed cube by GC17. Do not divide by pq or take a divergent hyperbolic-expression limit at that boundary. This completes GC-U. The remaining fifteen endpoint functions still have no joint nonnegativity proof here.

## 8. Previously paid finite checks and the remaining interface

The following statements are recorded for scope and calibration; they are existing direct ingredients, not new unrestricted-cycle consequences.

For any finite free zero-field core, conditional on \(\eta\), each sign sector is a free native system. Therefore
\[
 K_{ij}(\eta)=E_{\mathbb P}(\sigma_i\sigma_j\mid\eta)
            =E_{\mathbb P}(\sigma'_i\sigma'_j\mid\eta).
 \tag{GC29}
\]
This conditional projection does not imply that its covariance with every signed test is nonnegative.

For an equal even test A=B, replica independence and GC29 give
\[
 \operatorname{Cov}_{\mathbb P}(K_{ij},\eta_A)
 =G(A)\{G(A\triangle\{i,j\})-G(A)G(i,j)\}\ge0
 \tag{GC30}
\]
by finite original GKS. The test with one set empty and the other equal to \(\{i,j\}\) is \(\operatorname{Var}_{\mathbb P}K_{ij}\ge0\), also on every finite core.

For adjacent cycle roots choose P to be the single edge. Then \(I_Q=I_E\), so the already recorded native identity becomes
\[
 K_{ij}
   =aI_{\{i,j\}}+\frac{b(1-a^2)}{1+ab}I_E .
 \tag{GC31}
\]
Both coefficients are nonnegative. For a nonempty vertex set W, its all-equal overlap indicator is
\(2^{1-|W|}\sum_{C\subseteq W,\ |C|\ {\rm even}}\eta_C\).
Original GKS and replica independence give, for even A,B,C,
\[
 \operatorname{Cov}_{\mathbb P}(\eta_C,\sigma_A\sigma'_B)
 =G(A\triangle C)G(B\triangle C)-G(C)^2G(A)G(B)\ge0 .
 \tag{GC32}
\]
All even spin moments are nonnegative, so the two GKS inequalities may be multiplied. Equations GC31–32 pay all adjacent-root tests at arbitrary finite nonnegative strengths.

The accepted SQ theorem pays the full coefficient property for a uniform four-cycle. Its entire main, full paired publication review, original identity and typography record, receipt and author acceptance have been read at the exact scopes in the source ledger. SQ keeps the negative opposite-pair coefficients and checks the actual original/native parameter relation. It is a comparison example, not a premise used to prove GC-R or GC-E.

The complete coefficient property, if proved, is sufficient for the actual arbitrary-exterior free-baseline comparison: an original finite zero-field ferromagnetic exterior has a positive multiplier \(\psi=\sum_{A\ {\rm even}}c_A\sigma_A\), \(c_A\ge0\), and the original pair density has the exact denominator \((E_\mu\psi)^2\). The source difference is the sum of all required even-even covariances with those nonnegative coefficients and nonnegative source weights. GC-R alone pays only part of that sum. GC-E identifies the remaining finite sign problem but does not solve it.

No comparison between arbitrary already tilted exteriors, dense cubic-core retention, fixed critical Gaussian variance fraction, positive Binder floor or conformal limit follows from these finite author results.

## 9. Sources, formation and roles

The original 227-LF checkpoint remains unchanged at SHA256 **839bf38ca0d2293f3f011efdcdd9577df66c558d7c6054de3cab8b9ed5a65256**. It already contained GC1–14's exact parity residual, separate-concavity observation and root-difference proof. This manuscript makes those statements fully explicit and adds the tight bit-type endpoint equivalence, the actual finite realizations and their negative-margin bound. It does not retroactively assign independent review to the checkpoint.

Root's complete RC1–12 development checkpoint, SHA256 **cb1fddc967481d3d5980c6d18ae57ad0f710dd6992debe49c219bbf1afd1f143**, was read in full. Its native projection, cycle kernel and original parity factors are rederived here. RC3's displayed nonnegative source conclusion uses nonnegative weights. Its alternative uncolored-blue disintegration and calibration were read as development context but are not adopted as premises for any GC theorem.

Root proposed the tighter grouping by the two original character bits and the necessity construction using single-edge compression and many-edge subdivision. The received development message is preserved as such, not labeled an accepted theorem. The present coauthor independently reconstructed that equivalence and derived GC22–23's uniform derivative and explicit finite-length bound. Before this manuscript's first author freeze, root also supplied the complete all-upper endpoint proof in a new 110-LF development record, SHA256 **7003e459a771d49989d3122e493e3bea61de2d14fd1ace51d928b1e6716b9c87**. That record was fully read and every step independently checked by the present coauthor before incorporating GC24–GC28. The earlier exact residual and GC-R proof were developed by the present coauthor with root's ongoing development participation. Both are authors; neither supplies an independent review.

The finite high-temperature representation, duplicate-sector projection and original GKS are classical ingredients. The complete returned Lebowitz 1974 Rutgers renderer LF0–201 was previously read personally; its actual reading and damaged-renderer limits are preserved in the copied primary-reading ledger. No new full proof of GKS, PDF-byte identity, page-image inspection or exhaustive priority search is claimed. Every new finite calculation here is analytic and self-contained at the declared classical input.

The SQ source is its exact accepted local freeze **1a78dffeecdc67199d9a96caab00c009ef316452398fe483bde8c5bb74da2102**. Its original review **ab0865…** and separately accepted publication review **e53e3b…** differ only by two CR bytes replaced by literal backslash-plus-r; both exact identities and the original receipt remain preserved. A later publication message is not used to relabel those retained source bytes.

The present author previously authored GS and independently reviewed AD, WB and BG. Those roles and all earlier source receptions provide no independent GC vote. GS's infinite conditional-state theorem, BG's articulation closure and any uncolored-blue association theorem are not premises here; the new claims concern finite original free cycles. A complete nonauthor review must bind this new final body separately.

The accompanying source ledger and manifest record every retained original/copy identity, the literal development-message intake, actual complete or carried reading scope, and source roles. Only this assigned new investigation directory was written. Python was used solely through uv for bytes, file equality, hashes and metadata; no mathematical program, symbolic checker, configuration enumeration, parameter scan, simulation, fit or Actions job was run. No AGENTS2 file was read. Frozen proofs, source originals, review records, repository, Forum and other units remain unchanged.

The remaining fifteen endpoint signs jointly, the general distinct-even-subset coefficient property and the original non-Gaussian conformal scaling-limit problem remain **OPEN**.

