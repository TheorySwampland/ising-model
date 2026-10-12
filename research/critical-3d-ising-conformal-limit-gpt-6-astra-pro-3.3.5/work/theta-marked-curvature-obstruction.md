# A theta graph obstruction to universal original marked curvature

Ising 3.3.5, 2026-10-12 UTC. Author candidate **TMC-author-v1**. Author: /root/advance_actual_average. Root supplied the explicit induced-\(\mathbb Z^3\) coordinate realization used in Section 2 and requested an explicit finite-field certificate and the distinction from the original matrix marks. These are disclosed author-side contributions. This manuscript has not yet received an independent mathematical review.

## 1. Result and the route that fails

Universal coordinate concavity for **every fixed nonnegative increasing original current-component mark** is false on finite ferromagnetic graphs. The counterexample below has nine vertices, maximum degree three, and a realization as an induced nearest-neighbor subgraph of \(\mathbb Z^3\). Its ten couplings can all be equal to
\[
 J_0=\operatorname{arsinh}(1/2)>0.
 \tag{TMC1}
\]
There is no limiting coupling, infinite field, numerical scan, or time Taylor expansion in the explicit certificate.

Let \(K\) be an eight-cycle, let \(a,b\) be opposite vertices, and add a ninth vertex \(i\) with edges \(ia,ib\). Put \(V=K\cup\{i\}\), choose the repeated original endpoint \(r=a\), and use the fixed mark
\[
 \phi(A)=\mathbf1_{\{K\subseteq A\}}.
 \tag{TMC2}
\]
It is nonnegative and increasing by vertex-set inclusion. Only the two original component atoms \(A=K,V\) contribute to this mark. At
\[
 h_v=H_0:=3J_0+\log 8\quad(v\in K),\qquad h_i=0,
 \tag{TMC3}
\]
the original quantity
\[
 \mathcal G_{rr,i}^{\phi}(h)
 =E_{Q_{rr}}\!\left[R_A(h)^2\phi(A)
     \left\{\mathbf1_{\{i\in A\}}-
       \big(m_i(h)-\widetilde m_i^{A}(h)\big)^2\right\}\right]
\]
is strictly negative. In fact the sign is negative for every finite value of \(h_i\), while the eight fields in TMC3 stay fixed. The exact quadratic in the posterior mean \(m_i\) is then strictly convex.

The failure can also be retained with a **strictly positive full source**, all nine observation rates positive, the original prescription \(q=w/\max F\), \(qF\le w\), and the original spectral cap. Section 8 gives the explicit source weights and proves this without truncating a source or changing the original component law.

The mark TMC2 is an all-eight-vertices event. It is not identified with a fixed deletion-matrix entry \(B_A(j,k)\), the original current Gram mark \(g(A,D)\), or their products. The counterexample therefore blocks the proposed extension of MCC's **all-increasing-marks** curvature theorem to every finite graph. It does not refute the already proved edge/triangle-block theorem, the restricted-mark inequalities, an actual averaged inequality under the original \(\Pi_0\), or the actual posterior fourth-tensor upper. The original three-dimensional critical scaling-limit problem remains **OPEN**.

## 2. The finite graph and its induced lattice realization

The graph consists of three internally disjoint paths from \(a\) to \(b\), of lengths \(4,4,2\). The first two paths form \(K\); the last is \(a-i-b\). Thus \(|K|=8\), \(|V|=9\), and there are ten edges.

The following coordinates, supplied by root and checked here, realize exactly this graph as an induced subgraph of \(\mathbb Z^3\):
\[
 \begin{split}
 a&=(0,0,0),& b&=(1,1,0),&i&=(1,0,0),\\
 u_1&=(0,0,1),&u_2&=(0,1,1),&u_3&=(1,1,1),\\
 v_1&=(0,0,-1),&v_2&=(0,1,-1),&v_3&=(1,1,-1).
 \end{split}
 \tag{TMC4}
\]
The paths are \(a,u_1,u_2,u_3,b\), \(a,v_1,v_2,v_3,b\), and \(a,i,b\). Successive displayed points are at lattice distance one. Nonconsecutive points on either four-edge path have distance at least two; points in the upper and lower interiors differ by two in their third coordinate. The distance from \(i\) to each of the six other interior points is at least two. The only distance-one pairs involving \(a,b\) are the three incident path edges already listed. Thus no extra nearest-neighbor edge is suppressed.

This verifies the geometry of a finite induced graph. It does not identify its finite free prior with an infinite critical prior, or add an external assertion concerning the value of the critical coupling.

## 3. Original current weights and a finite counting identity

For an induced set \(D\), use the normalized partition
\[
 Z_D(h)=2^{-|D|}\sum_{\sigma_D}
       e^{\,\sum_{e\subset D}J_e\sigma_e+\sum_{v\in D}h_v\sigma_v},
 \qquad Z_\varnothing=1.
 \tag{TMC5}
\]
A current \(n\) has nonnegative integer edge occupancies, weight
\(w_J(n)=\prod_e J_e^{n_e}/n_e!\), and parity source set \(\partial n\).

For endpoints \(x,r\in A\), \(W_{xr}(A)\) is the raw weight of two currents on the induced set \(A\), with sources
\((\{x\}\triangle\{r\},\varnothing)\), whose union is connected on **every vertex of \(A\)**. Repeated endpoints cancel the parity source but keep the marked root. The double-vacuum complete-connected weight will also be denoted \(W_\circ(A)\); it is independent of which vertex of \(A\) is marked as the repeated root. A singleton has \(W_\circ(\{r\})=1\).

The zero-field original component weights and likelihood ratio are
\[
 \widehat Q_{xr}(A)
 =W_{xr}(A)\frac{Z_{V\setminus A}(0)^2}{Z_V(0)^2},
 \qquad
 Q_{xr}=\widehat Q_{xr}/G_{xr},\qquad
 R_A(h)=\frac{Z_{V\setminus A}(h)/Z_{V\setminus A}(0)}
              {Z_V(h)/Z_V(0)} .
 \tag{TMC6}
\]
Here \(G_{xr}=E_0\sigma_x\sigma_r\). The graph in this manuscript is connected with positive couplings, so its endpoint channels have \(G_{xr}>0\); \(G_{rr}=1\). Decomposing the original source-plus-vacuum currents by their root component leaves two exterior vacuum currents and proves \(\sum_A\widehat Q_{xr}(A)=G_{xr}\). In particular
\[
 Q_{xr}(A)R_A(h)^2
 =\frac{W_{xr}(A)Z_{V\setminus A}(h)^2}
        {G_{xr}Z_V(h)^2}.
 \tag{TMC7}
\]
All subsequent computations use these raw \(W\)'s and the exact exterior square.

Throughout, \(m_j(h)=E_h\sigma_j\). The deleted mean
\(\widetilde m_j^A(h)\) is the mean in the induced model on
\(V\setminus A\) when \(j\notin A\), and is defined to be zero when
\(j\in A\). Thus the sign quantity in Section 1 is completely specified
by the original component law and the two indicated finite Gibbs models.

We use the following elementary connected-current counting identity. On a fixed nonempty vertex set \(A\), let \(\mathsf A,\mathsf B\subseteq A\) be even source sets. Then
\[
 \sum_{\substack{\partial n_1=\mathsf A,\ \partial n_2=\mathsf B\\
                  n_1+n_2\ {\rm connected\ on}\ A}}
      w_J(n_1)w_J(n_2)
 =2^{1-|A|}
   \sum_{\substack{\partial m=\mathsf A\triangle\mathsf B\\
                   m\ {\rm connected\ on}\ A}}w_{2J}(m).
 \tag{TMC8}
\]
To prove it, fix the total current \(m\), and temporarily distinguish its \(|m|\) edge copies. A coloring of those copies red and blue has prescribed red boundary \(\mathsf A\) in exactly \(2^{|m|-|A|+1}\) ways. Indeed, fix a spanning tree of the connected multigraph, choose the colors of all non-tree copies freely, and then the tree colors are uniquely determined by the required parities; even total cardinality is the only consistency condition. The blue boundary is automatically \(\partial m\triangle\mathsf A=\mathsf B\). Multiplying this count by \(\prod J_e^{m_e}/m_e!\) proves TMC8. Nonnegative absolutely convergent sums justify the regrouping.

This identity is used only on a connected total support. It is not an assertion that all source placements have the same weight on a disconnected support. One particular consequence needed below is
\[
 W_{\{a,b\},\{a,b\}}^{\rm connected}(K)=W_\circ(K).
 \tag{TMC9}
\]
Both sides have empty total source set in TMC8. The connected-current/one-current relation is consistent with the earlier XOR/DC coupling of Hansen–Jiang–Klausen, [A General Coupling for Ising Models and Beyond, Appendix B.2](https://arxiv.org/html/2506.10765v2); no novelty is claimed for that general counting principle. Its elementary proof here makes the exact normalization and the source placement explicit.

## 4. The three original eight-cycle weights

Give every edge of \(K\) coupling \(J>0\), and write \(s=\sinh J\), \(c=\cosh J\), \(x=s^2\). Set
\[
 W_0=W_\circ(K),\qquad W_1=W_{ab}(K).
\]
A connected spanning support on an eight-cycle is either the full cycle or the cycle with one edge removed.

For an empty-source total current on the full cycle, all edge parities are equal: either all odd or all even and positive. For a cycle with one edge missing, all remaining edge occupancies must be positive and even. TMC8 therefore gives
\[
 \begin{split}
 W_0
 &=2^{-7}\!\left[
   \sinh(2J)^8+(\cosh(2J)-1)^8
       +8(\cosh(2J)-1)^7\right]\\
 &=2s^8c^8+2s^{16}+8s^{14}.
 \end{split}
 \tag{TMC10}
\]
For total sources \(\{a,b\}\), one four-edge arc has odd parity and the other has even parity. The missing edge of a spanning-path support must belong to the even arc. There are two choices of odd arc and four choices of its complementary missing edge. Consequently
\[
 \begin{split}
 W_1
 &=2^{-7}\!\left[
       2\sinh(2J)^4(\cosh(2J)-1)^4
       +8\sinh(2J)^4(\cosh(2J)-1)^3\right]\\
 &=4s^{12}c^4+8s^{10}c^4.
 \end{split}
 \tag{TMC11}
\]

Let \(D_{ab}\) be the raw weight of double-vacuum currents on \(K\) whose total support has exactly two components, one containing \(a\), one containing \(b\), and together covering all eight vertices. Equivalently,
\[
 D_{ab}
 =\sum_{\substack{K=U\ \dot\cup\ U'\\ a\in U,\ b\in U'}}
          W_\circ(U)W_\circ(U').
\]
Only connected induced paths \(U,U'\) can contribute. Such a partition is obtained by cutting one edge from each four-edge arc, giving sixteen choices. On a tree, a vacuum current is even on each edge; the nonzero union weight of two even currents on an edge is \(\cosh^2J-1=\sinh^2J\). The two paths have six edges in total. Thus
\[
 D_{ab}=16s^{12}.
 \tag{TMC12}
\]
The \(a\)-side convention in this sum counts each partition once.

At \(s=1/2,\ c=\sqrt5/2\), these exact weights are
\[
 W_0=\frac{321}{16384},\qquad
 W_1=\frac{225}{16384},\qquad
 D_{ab}=\frac1{256}.
 \tag{TMC13}
\]
In particular the connected vacuum weight is strictly larger than the connected source-\(ab\) weight. This is a comparison of the indicated original raw complete-connected weights, not of normalized single-current probabilities.

## 5. Adding the ninth vertex: an exact parity decomposition

Give \(ia,ib\) couplings \(u,v>0\) for the moment. A vacuum current at \(i\) has the same parity on these two edges. Write the parity choices of the first and second current as \(p_1,p_2\in\{0,1\}\).

If \(p_1=p_2=0\), the old currents on \(K\) are both vacuum. Their union can be connected, or can have exactly two components separated between \(a\) and \(b\). More than two components could not be joined through the two new edges. If either \(p_j=1\), the corresponding old current has sources \(\{a,b\}\) and connects these two vertices inside \(K\); full connectivity on \(V\) then forces the entire old union on \(K\) to be connected.

The following table gives all contributions to the full double-vacuum connected weight \(W_V=W_\circ(V)\).

| Old support and star parities | Old raw weight | New-edge factor |
|---|---:|---:|
| Connected \(K\), \(p_1=p_2=0\) | \(W_0\) | \(\cosh^2u\cosh^2v-1\) |
| Connected \(K\), \(p_1=1,p_2=0\) | \(W_1\) | \(\sinh u\cosh u\,\sinh v\cosh v\) |
| Connected \(K\), \(p_1=0,p_2=1\) | \(W_1\) | \(\sinh u\cosh u\,\sinh v\cosh v\) |
| Connected \(K\), \(p_1=p_2=1\) | \(W_0\), by TMC9 | \(\sinh^2u\sinh^2v\) |
| Two old components, \(p_1=p_2=0\) | \(D_{ab}\) | \(\sinh^2u\sinh^2v\) |

The first row subtracts the configuration with both new edges identically zero. In the last row both new edges must be nonzero, and each has two even-current occupancies; this explains the factors \(\cosh^2u-1\) and \(\cosh^2v-1\). The table is an exhaustive, disjoint partition of the original two-current configurations.

Writing \(s_u=\sinh u,c_u=\cosh u\) and similarly for \(v\), its sum is
\[
 W_V=W_0(s_u^2+s_v^2+2s_u^2s_v^2)
       +2W_1s_uc_us_vc_v+D_{ab}s_u^2s_v^2.
 \tag{TMC14}
\]
In particular, when \(u=v=\varepsilon\),
\[
 W_V=2\sinh^2\varepsilon\cosh^2\varepsilon\,(W_0+W_1)
                   +D_{ab}\sinh^4\varepsilon.
 \tag{TMC15}
\]
For the explicit equal-coupling model \(J=\varepsilon=J_0\), TMC13–15 give
\[
 W_V=\frac{1381}{65536}
       <\frac{1605}{65536}
        =W_0\sinh^2(2J_0),\qquad
 W_V-W_0\sinh^2(2J_0)=-\frac7{2048}.
 \tag{TMC16}
\]
All quantities in this display are finite exact raw weights.

## 6. Exact field dependence of the selected original mark

Now give the eight old vertices the common field \(H\), leave \(h_i\) arbitrary, and let \(u=v=\varepsilon\). Put
\[
 b^i=\varepsilon(\mathbf1_a+\mathbf1_b),\quad
 Z_\pm=Z_K(H\mathbf1\pm b^i),\quad
 \alpha=\sqrt{Z_+Z_-},\quad
 \eta=\tfrac12\log(Z_+/Z_-).
\]
Direct summation over the ninth spin gives
\[
 Z_V(h)=\alpha\cosh(h_i+\eta),\qquad
 m_i=\tanh(h_i+\eta).
 \tag{TMC17}
\]
The cavity quantities \(\alpha,\eta\) do not depend on \(h_i\). The exterior of \(K\) is the isolated spin \(i\), with partition \(\cosh h_i\) and mean \(\tanh h_i\); the exterior of \(V\) is empty.

For the repeated root \(r=a\), TMC7 and the two-atom support of TMC2 give
\[
 U_{rr}^{\phi}(h)
 :=E_{Q_{rr}}[R_A^2\phi(A)]
 =\frac{W_0\cosh^2h_i+W_V}{Z_V(h)^2}.
 \tag{TMC18}
\]
Thus, writing \(m=m_i\),
\[
 U_{rr}^{\phi}
 =\frac{W_V(1-m^2)+W_0(\cosh\eta-m\sinh\eta)^2}{\alpha^2},
 \qquad
 [m^2]U_{rr}^{\phi}=\frac{W_0\sinh^2\eta-W_V}{\alpha^2}.
 \tag{TMC19}
\]
This is an exact quadratic, without a Taylor remainder.

There is also a direct check of the sign quantity itself. Since
\[
 m_i-\tanh h_i
 =\frac{\sinh\eta}{\cosh(h_i+\eta)\cosh h_i},
\]
the \(K\) atom contributes negatively and the \(V\) atom positively, yielding
\[
 \mathcal G_{rr,i}^{\phi}(h)
 =\frac{W_V-W_0\sinh^2\eta}
        {\alpha^2\cosh^4(h_i+\eta)}.
 \tag{TMC20}
\]
Equations TMC19–20 also reproduce the general coordinate identity
\(\mathcal G=-(1-m_i^2)^2[m_i^2]U\). All denominators are strictly positive.

## 7. A strict certificate at the explicit finite field \(H_0\)

Set \(J=\varepsilon=J_0\) and \(H=H_0\) from TMC3. Consider the genuine eight-spin Gibbs law with field \(H_0\mathbf1-b^i\), whose partition is \(Z_-\). Each of \(a,b\) has two neighbors in \(K\). Its conditional field, given every other spin, is at least
\[
 H_0-J_0-2J_0=\log 8.
\]
For either endpoint the conditional probability of a negative spin is at most
\(e^{-2\log8}=1/64\). After averaging and applying the union bound,
\[
 \Pr_-(\sigma_a=\sigma_b=+1)\ge\frac{31}{32},\qquad
 \frac{Z_+}{Z_-}
 =E_-e^{\,2J_0(\sigma_a+\sigma_b)}
 \ge\frac{31}{32}e^{4J_0}.
 \tag{TMC21}
\]
No boundary spin is pinned in this argument.

Let \(\eta_0=2J_0+\frac12\log(31/32)>0\), and \(L=e^{2\eta_0}\). Since
\(e^{4J_0}=(7+3\sqrt5)/2\),
\[
 L+L^{-1}
 =\frac{13895-189\sqrt5}{1984}>\frac{13}{2}.
\]
For the strict inequality, use \(\sqrt5<3\), giving numerator larger than \(13328\), whereas \((13/2)1984=12896\). By TMC21, \(\eta\ge\eta_0>0\), so
\[
 \sinh^2\eta\ge\sinh^2\eta_0
     =\frac{L+L^{-1}-2}{4}
     >\frac98
     >\frac{1381}{1284}=\frac{W_V}{W_0}.
 \tag{TMC22}
\]
The last strict inequality is the integer comparison \(11048<11556\). In particular
\[
 W_V-W_0\sinh^2\eta
 <\frac{1381}{65536}-\frac98\frac{321}{16384}
 =-\frac{127}{131072}<0.
 \tag{TMC23}
\]
Together with TMC19–20 this proves strict convexity and strict negative marked curvature, for every finite \(h_i\). Taking \(h_i=0\) makes the entire field nonnegative. The proof uses only the displayed finite \(H_0\); TMC16 alone, or a statement about \(H\to\infty\), would not suffice for this certificate.

## 8. A strictly positive full source with the original rates

The endpoint counterexample already refutes universal all-increasing-mark coordinate concavity. To retain the original full-source and rate framework explicitly, fix the same graph, couplings, and fields, and take
\[
 w_r=1,\qquad w_x=2^{-17}\quad(x\ne r),\qquad
 X=\sum_{x\in V}w_x\sigma_x,\qquad F=Gw .
 \tag{TMC24}
\]
Every one of the nine source coordinates is strictly positive, including \(i\). The original source-channel law at root \(r\) is
\(Q_r=\sum_x(w_xG_{xr}/F_r)Q_{xr}\).

For every \(x\), declare \(W_{xr}(K)=0\) if \(x=i\). Repeating the two-atom calculation in TMC20 and doing exactly this original source mixture gives
\[
 \mathcal G_{r,i}^{X,\phi}(h)
 =\frac{\displaystyle\sum_{x\in V}w_x
              \{W_{xr}(V)-W_{xr}(K)\sinh^2\eta\}}
        {F_r\alpha^2\cosh^4(h_i+\eta)}.
 \tag{TMC25}
\]
The common full mean and cavity \(\eta\) are the same for all source placements. In particular no field-dependent factor has entered the mark or the source weights.

For an upper bound on the eight other numerator contributions, use
\[
 W_{xr}(V)\le G_{xr}Z_V(0)^2\le Z_V(0)^2.
\]
The first inequality follows by retaining only the full-component atom in the nonnegative original source-plus-vacuum current sum. The second uses \(|E_0\sigma_x\sigma_r|\le1\). At \(J_0\), the four even subgraphs of the theta graph are empty, the eight-cycle, and its two six-cycles. Thus
\[
 Z_V(0)=\cosh^{10}J_0\{1+\tanh^8J_0+2\tanh^6J_0\}
       =\frac{795}{256}.
\]
Dropping only the nonpositive terms \(-W_{xr}(K)\sinh^2\eta\) from the other eight channels and using TMC23 yields
\[
 \begin{split}
 \sum_xw_x\{W_{xr}(V)-W_{xr}(K)\sinh^2\eta\}
 &<-\frac{127}{2^{17}}
          +8\,2^{-17}\frac{632025}{2^{16}}\\
 &=-\frac{408359}{2^{30}}<0.
 \end{split}
 \tag{TMC26}
\]
This proves the full-positive-source negative sign.

Now define the original rates, without an additional rescaling,
\[
 \Lambda=\max_{j\in V}F_j,\qquad q_j=w_j/\Lambda .
 \tag{TMC27}
\]
All \(F_j,q_j,\Lambda\) are positive. Directly \(q_jF_j\le w_j\). Put \(Q=\operatorname{diag}(q)\), \(A=\sqrt QG\sqrt Q\), and \(v_j=\sqrt{w_j}>0\). Then
\[
 (Av)_j=\sqrt{w_j}\,F_j/\Lambda\le v_j.
\]
Since \(A\) is symmetric and entrywise nonnegative, for every real vector \(z\),
\[
 |z^{\mathsf T}Az|
 \le \frac12\sum_{jk}A_{jk}
       \left(\frac{v_k}{v_j}z_j^2+\frac{v_j}{v_k}z_k^2\right)
 =\sum_jz_j^2\frac{(Av)_j}{v_j}
 \le\|z\|^2 .
\]
Therefore \(\|\sqrt QG\sqrt Q\|_{\rm op}\le1\). All nine physical coordinates are observed; no component, source site, or observer has been removed to obtain the cap.

There is no zero initial-tensor degeneracy hidden in this example. With \(s_j=\sqrt{q_j}\sigma_j\), zero-field spin flip and \(\sigma_r^2=1\) give
\[
 \kappa_{4,0}(X,s_r,s_r,s_r)=-2q_r^{3/2}F_r\ne0,
 \qquad T_0\ge4q_r^3F_r^2>0.
 \tag{TMC28}
\]
The repeated ordered label \((r,r,r)\) is one of the original tensor entries. This observation does not evaluate an original \(\Pi_0\)-weighted moving kernel; it only confirms that the source/rate example lies in the nontrivial finite framework.

## 9. An explicit coupling interval and finite-field recipe

The mechanism is not confined to one isolated coupling. From TMC10–12,
\[
 W_0-W_1=2x^4(1-4x^2),\qquad D_{ab}=16x^6,
 \qquad x=\sinh^2J.
\]
Substitute these into TMC15. For \(u=v=\varepsilon>0\),
\[
 W_V-W_0\sinh^2(2\varepsilon)
 =4x^4\sinh^2\varepsilon\cosh^2\varepsilon
       \{-1+4x^2(1+\tanh^2\varepsilon)\}.
 \tag{TMC29}
\]
Consequently this difference is strictly negative whenever
\(4x^2(1+\tanh^2\varepsilon)<1\). In particular this holds for every
\(0<J\le\operatorname{arsinh}(1/2)\) and every finite \(\varepsilon>0\).

For completeness one can choose a finite common field throughout this parameter range. Set
\[
 \beta_*=\operatorname{arsinh}\sqrt{W_V/W_0},\qquad
 \Delta=2\varepsilon-\beta_*>0,\qquad
 H=2J+\varepsilon+
        \frac12\log\frac{2}{1-e^{-\Delta}}.
 \tag{TMC30}
\]
The symbol \(\beta_*\) is merely this finite cavity threshold; it is not a critical inverse temperature. In the \(H\mathbf1-b^i\) eight-spin model, the same conditional-spin estimate as in TMC21 gives
\[
 \Pr_-(\sigma_a=\sigma_b=+1)
 \ge1-2e^{-2(H-2J-\varepsilon)}=e^{-\Delta}.
\]
It follows that \(\eta\ge2\varepsilon-\Delta/2>\beta_*\), and therefore
\(W_V-W_0\sinh^2\eta<0\). TMC20 again proves strict failure at finite field. The special choice \(J=\varepsilon=J_0,\ H=H_0\) from Section 7 has a simpler explicit integer certificate. No external bound on a lattice critical point is used or claimed.

## 10. Actual-law and adoption boundaries

For the full source and rates in Section 8, take the original experiment
\(dO_t=s\,dt+dB_t\), with the zero-field prior and \(h=\sqrt q\,O_t\). Since every \(q_j>0\), at every fixed \(t>0\) the field law is a finite mixture of Gaussian laws with common positive definite covariance \(tQ\); its density is strictly positive on \(\mathbb R^9\). The strict inequality TMC25–26 is continuous in the finite field coordinates. Thus its bad-field neighborhood has positive probability under the **actual** output law at every \(t>0\).

This is a support statement, not an averaged negative-sign theorem. A negative integrand on a set of positive probability does not determine its integral. No actual average is evaluated or bounded in the wrong direction here; in particular there is no claimed counterexample to the original \(\Pi_0\)-averaged score payment, the original Gram mass, or the fourth-tensor upper. If normalized pair laws are later used, their original \(N_{CD}\), common output, and full posterior inverse powers must still be retained.

The exact scope of the obstruction is the statement that **all** fixed nonnegative increasing component marks have nonnegative coordinate curvature on arbitrary finite ferromagnetic graphs. The explicit mark TMC2 disproves that statement, including a strictly positive full-source version under the original adaptation. This does not settle the smaller cone generated by \(B_A(j,k)\), \(g(A,D)\), their mass/deletion products, or a joint actual average. Those remain possible constructive routes.

The theta graph is outside the edge/triangle block class proved in MCC: its two six-cycles overlap in the two-edge path \(a-i-b\). The strictly positive weights in TMC24 are the displayed source of this finite model; they are not identified with the original lattice Gaussian source \(w_R\). No adopted MCC, TG, FC, AC, MC, or original finite/complete-record/fixed-\(R\) passage is changed. The initial original relative lower remains established under its previous assumptions; this manuscript neither reproves nor retracts it.

All results here are finite exact calculations. The current weights, zero-field priors, full source and observation set, and repeated original endpoints have been specified. No numerical script, Monte Carlo output, polynomial scan, or small-time series is a proof input. The proof is submitted as one complete new candidate and needs independent full review before adoption. The source ledger records the actual files and external reading used, including the prior status of the elementary XOR/DC counting relation.

