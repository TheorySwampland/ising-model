# B12: a source budget uniform over heterogeneous unicyclic graphs

Unit: Ising 3.3.6. Developer: linear/cycle contributor. Date: 2026-10-09 UTC. Status: complete mathematical draft; independent review pending. All B11 mathematical manuscripts and reviews remain frozen.

The original nonnegative rank-one source satisfies a uniform fourth-deficit budget on every finite graph whose connected components contain at most one cycle. The cycle lengths, their unequal couplings, all attached trees, the source locations and the observer set are arbitrary. The proved constant is 32. Consequently a fixed weak logistic observation at strength one sixth has strictly negative original source covariance whenever the source is nonzero. This extends the accepted forest result to a cyclic class, but does not cover the full critical cubic graph.

## 1. Original model and result

Let H be a finite undirected simple graph with a free, zero-field ferromagnetic Ising measure. All couplings \(J_e\) are finite and nonnegative. Remove zero-coupling edges. Assume that every resulting connected component is a tree or has exactly one simple cycle. Put \(t_e=\tanh J_e\), so every retained edge has \(0<t_e<1\).

Use the original nonnegative nonzero source, two independent original replicas and its original variance:

\[
X=\sum_{x\in V(H)}w_x\sigma_x,\qquad w_x\ge0,
\qquad C=EX^2>0,
\qquad q=\sigma\tau,
\]

\[
G_{ij}=E(\sigma_i\sigma_j),\qquad F_i=E(X\sigma_i),
\qquad K=-\frac12\kappa_4(X),\qquad
\delta=K/C^2=\frac{3C^2-EX^4}{2C^2}.
\tag{UC1}
\]

For any finite observation set \(I\subseteq V(H)\), let

\[
c_{ij}=G_{ij}^2\quad(i,j\in I),\qquad
s_i=F_i^2/C,\qquad
\mathcal O_I=\min_{z\ge s}z^Tc^{-1}z.
\tag{UC2}
\]

For an empty I, define \(\mathcal O_I=0\). Every nonempty finite c is strictly positive definite: the finite spin measure and hence the overlap marginal have full support, and a linear form vanishing on the complete sign cube has zero coefficients. The inverse in (UC2) is therefore an ordinary finite inverse.

**Theorem.** Under these hypotheses,

\[
\boxed{\qquad \mathcal O_I\le32\delta.\qquad}
\tag{UC3}
\]

Equivalently, for every \(a\ge0\), extended by zero outside I,

\[
\boxed{\quad
\left(\sum_i a_iF_i^2\right)^2
\le32K\sum_{i,j}a_i a_jG_{ij}^2.
\quad}
\tag{UC4}
\]

The equivalence uses the accepted [positive linear optimization theorem](batch11-positive-linear-optimization.md), VO1–VO10. It also identifies \(\mathcal O_I\) with the maximum original diagonal observation coefficient \(A=\sum_i u_i^2s_i^2\) under \(D_ucD_u\preceq I\).

For a connected component with one cycle, let \(P=\prod_{e\text{ on the cycle}}t_e\). The proof gives the sharper version of (UC4) with constant

\[
\frac{32}{(1+P)^4}\le32.
\tag{UC5}
\]

No optimality of these constants is asserted. Trees retain their previously proved constant 2.

## 2. The accepted forest input, in unnormalized form

For any finite free zero-field ferromagnetic tree T, the accepted [forest budget](batch11-linear-forest-budget.md), LF2 and LF18, implies

\[
\left(\sum_i a_i(F_i^T)^2\right)^2
\le2K_T\sum_{i,j}a_i a_j(G_{ij}^T)^2,
\qquad a\ge0.
\tag{UC6}
\]

Here T has the same source weights w on its vertices, \(F_i^T=E_T(X\sigma_i)\), and \(K_T=-\kappa_{4,T}(X)/2\). Equation (UC6) follows by multiplying the normalized LF inequality by \(C_T^2\). No factor comparing \(C_T\) with \(C_H\) is needed. Throughout the proof below the final model is H, and division by its original \(C_H^2\) occurs only after an unnormalized comparison is established.

For later use, the same forest input gives \(-U_4^T/2\ge0\) for every formal quartet, including repeated labels. Its proof is the finite tree four-leg formula already reviewed in LF6–LF11. That proof is not redeveloped here.

## 3. Exact cycle correlations and the cut comparison for four points

First take a graph consisting only of its cycle. For two vertices, let A and B be the products of t on the two complementary arcs, so \(AB=P\). The high-temperature expansion has exactly two contributing edge sets, giving

\[
G_{xy}=\frac{A+B}{1+P}.
\tag{UC7}
\]

This includes x=y by taking the empty arc product 1 and its complement P. After cutting any cycle edge, the tree correlation is the product along the remaining arc, either A or B. In particular

\[
G_{xy}\ge G^T_{xy},
\tag{UC8}
\]

since \((A+B)/(1+AB)-A=B(1-A^2)/(1+AB)\ge0\), and symmetrically for B. Trees attached to the cycle preserve (UC8): correlations between different cycle attachment points acquire the same two tree-path factors in both models, while correlations whose two points have the same attachment point are unchanged. The latter assertion follows by integrating the rest of the graph, whose zero-field partition function with one boundary spin fixed is independent of that sign.

Now place four formal source positions in cyclic order. Let A,B,C,D be the products on their four successive arcs. Repeated labels give empty arcs of product 1; the formal positions are not discarded. The two even-source edge sets give

\[
G_{1234}=\frac{AC+BD}{1+P},\qquad P=ABCD.
\]

Expanding the three pair products from (UC7) then gives

\[
\boxed{\quad
\mathcal K_H(1,2,3,4):=-\frac12U_4^H(1,2,3,4)
=\frac{AC(B^2+D^2)+BD(A^2+C^2)}{(1+ABCD)^2}.
\quad}
\tag{UC9}
\]

This algebra includes all repeated-position cases. For example two equal pairs give the square of their two-point correlation, and four equal labels give 1.

For a specified cut edge, cyclically relabel the four positions so that the edge lies on arc D. This arc is nonempty, even when some other arcs are empty. With A,B,C fixed, write the right side of (UC9) as k(D). Its derivative is

\[
k'(D)=\frac{
B\{A^2+C^2-2A^2B^2C^2\}
{}+ACD\{2-B^2(A^2+C^2)\}
}{(1+ABCD)^3}\ge0.
\tag{UC10}
\]

Both braces are nonnegative for A,B,C in [0,1]. For the first, \(A^2+C^2\ge2A^2C^2\ge2A^2B^2C^2\); for the second use \(B^2(A^2+C^2)\le2\). Varying the coupling of the specified edge varies D from zero to its actual value, with all other factors fixed. At D=0 the source positions lie on a tree path, and (UC9) becomes \(ACB^2\), its exact tree four-point kernel. Consequently every cycle edge cut obeys

\[
\mathcal K_H(1,2,3,4)\ge
\mathcal K_T(1,2,3,4).
\tag{UC11}
\]

This monotonicity is proved only for the displayed one-cycle comparison here. It is not inferred from an unproved general derivative statement for arbitrary graphs.

## 4. Attached trees and arbitrary formal source positions

We next prove (UC11) for a connected unicyclic graph with arbitrary attached trees. A useful exact bridge calculation is as follows. Join two free zero-field graphs L and R by a single edge uv with parameter t. Relative to the product spin law, the joined law has density

\[
1+t\sigma_u\sigma_v.
\tag{UC12}
\]

There is no denominator because both endpoint spins have mean zero. Thus, for four formal source positions, their kernel \(\mathcal K=-U_4/2\) has the following forms:

\[
\begin{array}{ll}
4\text{ positions in L}:&
\mathcal K_H(a,b,c,d)=\mathcal K_L(a,b,c,d),\\[2mm]
3\text{ in L},\ 1\text{ in R}:&
\mathcal K_H(a,b,c,d)
=tG^R_{vd}\,\mathcal K_L(a,b,c,u),\\[2mm]
2\text{ in each}:&
\mathcal K_H(a,b,c,d)
=t^2G^L_{au}G^L_{bu}G^R_{cv}G^R_{dv}.
\end{array}
\tag{UC13}
\]

For 3+1 the same endpoint response factors out of the four-spin term and all three pair products. For 2+2 the four-spin term equals the within-side pair product, so those cancel; the other two pair products are equal. These derivations retain repeated labels. The symmetric 1+3 and 0+4 formulas follow by exchanging L and R.

Fix an edge cut on the unique cycle. Orient every bridge away from the cycle, and let L denote its outward subtree. If some such L contains at least two of the four formal source positions, use the corresponding case of (UC13):

* Four positions in L: the kernel is unchanged by the cycle cut.
* Three positions in L: the tree kernel in (UC13) is nonnegative and unchanged, while the remaining two-point response cannot decrease when the cycle edge is restored, by (UC8).
* Two positions in L: the two responses in L are unchanged, and each response in R cannot decrease when that edge is restored. All factors are nonnegative.

Each case proves (UC11) for the original quartet. This argument requires no separate source normalization on L or R.

Otherwise every outward subtree contains at most one formal source position. Every source outside the cycle may then be moved along its unique tree path to its cycle attachment point: the 1+3 case of (UC13) multiplies the kernel by that path's product of t. No two source paths share an outward edge, since such an edge would have at least two outward formal positions. The product of all extracted factors is nonnegative and is identical before and after the cycle cut. The remaining quartet is on the cycle, possibly with repeated attachment points, and (UC11) follows from Section 3. Subtrees with no formal positions simply integrate out.

We have therefore proved for every formal quartet in a connected unicyclic graph and every cycle edge cut T that

\[
\mathcal K_H(x_1,x_2,x_3,x_4)
\ge\mathcal K_T(x_1,x_2,x_3,x_4)\ge0.
\]

Smearing with the four original nonnegative source weights gives

\[
\boxed{\qquad K_H\ge K_T.\qquad}
\tag{UC14}
\]

The source remains the original rank-one smearing \(w_{x_1}w_{x_2}w_{x_3}w_{x_4}\). The formal-quartet reduction is used to prove (UC14); it does not replace that source by four independent test functions in the final statement.

## 5. A two-cut cover of the original correlation

Put length \(\ell_e=-\log t_e>0\) on each cycle edge, and let \(L=\sum_e\ell_e=-\log P\). We select two cuts e1,e2, which are allowed to coincide, such that any cycle arc containing both selected whole edges has length at least L/2.

If some edge has length at least L/2, choose it twice. Otherwise every edge is shorter than L/2. Regard the weighted cycle as a circle of circumference L. Choose a point in an edge interior whose antipodal point also avoids all vertices. Such a choice exists because only finitely many points are excluded. The two antipodal points belong to distinct edges e1,e2. Each gap between those complete edges has length at most L/2. If an arc contains both whole edges, its complementary arc avoids both and lies in one such gap. The complementary length is therefore at most L/2, and the original arc has length at least L/2. This proves the required property without a bound on the number or relative lengths of the edges.

Let T1,T2 be the spanning trees obtained by the two cuts, retaining all attached trees and every source vertex. We claim

\[
\boxed{\quad
G^H_{xy}\le\frac{G^{T1}_{xy}+G^{T2}_{xy}}{1+P}
\quad(x,y\in V(H)).
\quad}
\tag{UC15}
\]

First take distinct vertices on the cycle, and let A,B be their complementary arc products. If the two selected edges lie in different arcs, the two tree correlations are precisely A and B, so (UC15) is equality. If the selected edges lie in the same arc, that arc has length at least L/2. Its product is therefore at most the complementary arc's product. Both tree correlations equal this larger product, and (UC7) proves (UC15). The case of a twice-selected edge is included in this second alternative. For x=y, the inequality is \(1\le2/(1+P)\).

For vertices with different cycle attachment points, multiply the cycle inequality by their two unchanged attachment-path factors. For vertices with the same attachment point, their correlation is unchanged by either cut, and the same factor \(2/(1+P)\ge1\) proves the bound. Thus (UC15) covers all vertices, including internal source-free tree vertices.

As w is nonnegative, summing (UC15) against the original source gives

\[
F_i^H\le\frac{F_i^{T1}+F_i^{T2}}{1+P}.
\tag{UC16}
\]

This is a pointwise comparison of correlations and response vectors. It does not assert a Loewner ordering between the covariance matrices of the different models.

## 6. Combining the cover with the original forest energy

For any \(a\ge0\), define the unnormalized linear source signals and probe variances

\[
L_H=\sum_i a_i(F_i^H)^2,
\qquad V_H=\sum_{i,j}a_i a_j(G_{ij}^H)^2,
\]

and analogously \(L_j,V_j\) for Tj. Nonnegativity of a is essential in the following comparisons. Squaring (UC16) and using \((x+y)^2\le2(x^2+y^2)\) gives

\[
L_H\le\frac{2}{(1+P)^2}(L_1+L_2).
\tag{UC17}
\]

The entrywise inequality (UC8), not a matrix-order assertion, gives \(V_j\le V_H\). The forest bound (UC6) and the actual quartet comparison (UC14) then imply

\[
L_j\le\sqrt{2K_{Tj}V_j}\le\sqrt{2K_HV_H}.
\]

Consequently

\[
L_H\le\frac{4\sqrt2}{(1+P)^2}\sqrt{K_HV_H},
\qquad
L_H^2\le\frac{32}{(1+P)^4}K_HV_H.
\tag{UC18}
\]

All quantities are still unnormalized. The source weights were identical on H,T1,T2, and no tree variance has been substituted for the actual C. This proves (UC5), and hence (UC4), on a connected unicyclic graph.

For a disconnected H, label its connected components b. Independence gives a block diagonal overlap covariance, \(V_H=\sum_bV_b\), and cumulant additivity gives \(K_H=\sum_bK_b\). Also \(L_H=\sum_bL_b\). Each component is a tree or unicyclic, so its constant is at most 32. Therefore

\[
L_H\le\sqrt{32}\sum_b\sqrt{K_bV_b}
\le\sqrt{32K_HV_H}.
\tag{UC19}
\]

A source-free component has \(F_b=K_b=L_b=0\) and needs no division by its own variance. Equation (UC19) has no loss in the number of components. It proves (UC4) in the full stated scope. Dividing by the original \(C_H^2\), and optimizing over \(a\ge0\) with \(V_H\le1\), proves (UC3) by VO2.

For a nonzero source, at least one component has a nonzero source. Its forest comparison has \(K_T>0\), because LF2 compares it with a strictly positive precision energy. Equation (UC14), or LF directly for a tree component, then gives \(K_H>0\) and \(\delta>0\). Thus the strict covariance conclusion announced above follows from (UC22).

## 7. A fixed weak logistic observation with paid source covariance

Retain the original complete-allocation functions

\[
m=E(X^2/C\mid q),\qquad d=E(XX'/C\mid q),
\qquad f=m+d,\quad g=m-d,
\]

where X' uses the second original replica. For any nonnegative finite linear probe \(T=a^Tq\) with \(\operatorname{Var}T=a^Tca\le1\), put

\[
b_\theta=E[d\tanh(\theta T)],\qquad
P(Y=y\mid q)=\frac{1+y\tanh(\theta T)}2.
\]

The accepted VO11 source-tail comparison gives

\[
0\le b_\theta\le\theta E(dT),\qquad
b_\theta\ge\theta(1-3\theta^2)E(dT)
\quad(0\le\theta<1/\sqrt3).
\tag{UC20}
\]

Its hypotheses are the present finite zero-field ferromagnetic model and nonnegative coefficients, not a forest condition. Replica identities give \(E(dT)=L_H/C\), and (UC4) proves

\[
b_\theta^2\le32\theta^2\delta.
\]

For this normalized odd bit, the original parity formula gives, separately at either output,

\[
\operatorname{Cov}(f,g\mid Y=y)=b_\theta^2-\delta
\le(32\theta^2-1)\delta.
\tag{UC21}
\]

Choose the fixed strength \(\theta=1/6\). Then

\[
\boxed{\quad
\operatorname{Cov}(f,g\mid Y=y)\le-\delta/9.
\quad}
\tag{UC22}
\]

If \(\mathcal O_I>0\), choose the nonnegative linear optimizer supplied by VO3–VO5, realized by original aligned diagonal strengths. Its signal has \(E(dT)=\sqrt{\mathcal O_I}\), so

\[
\boxed{\quad
\frac{121}{5184}\mathcal O_I
\le b_{1/6}^2\le\frac1{36}\mathcal O_I
\le\frac89\delta.
\quad}
\tag{UC23}
\]

For \(\mathcal O_I=0\), use the zero statistic and the zero-signal interpretation. The lower bound in (UC23) captures a fixed fraction of the optimal linear source signal. It is not a converse bound of \(\mathcal O_I\) from below by \(\delta\), which has not been proved here for arbitrary unicyclic H. The strength one sixth is a new fixed choice; this theorem does not assert the old strength one third throughout this class.

## 8. Scope, provenance and remaining gap

The theorem allows arbitrary heterogeneous finite couplings, an arbitrary number of cycle vertices and active source or observer ports, arbitrary nonnegative original source on every vertex, arbitrary attached trees, and disconnected unions of such components. Zero couplings are dealt with before identifying components and their cycles. Infinite couplings, signed sources, signed probe coefficients and graphs with two cycles in one connected component are outside the proof. Formal repeated labels and all zero-source components have been treated explicitly.

The intrinsic lengths used to choose cuts are \(-\log\tanh J_e\); they do not refer to a spatial embedding or a correlation exponent. The selected trees are comparison models used before normalization, not a replacement for the source or observation in the final experiment. In particular an actual cubic lattice graph with many independent cycles cannot be reduced to this class without controlling a further loss. No critical infinite-volume passage or conformal-limit conclusion is claimed.

The accepted inputs are LF's finite-forest energy and nonnegative quartet kernel, and VO's exact positive linear optimization and already proved general-ferromagnetic logistic comparison. The new proof is the heterogeneous cycle quartet comparison, its bridge reduction for arbitrary attached-tree source positions, the two-cut correlation cover, and the resulting cycle-length-uniform source budget. The high-temperature expansion and bridge density are reconstructed explicitly here.

The developer derived the cycle correlation, quartet and periodic precision formulas before receiving peer routing from the coordinator. The coordinator then reported summary-only peer claims for triangle cactus graphs and uniform four-cycles; those claims were not adopted or read as proof inputs here. The present theorem does not depend on them. After receiving the provisional constant 32, the coordinator noted that changing the fixed channel strength would suffice to pay its covariance. This is disclosed development input and is not an independent review. A separate newly reported general M4 proof from the preceding Defect unit has not been used in this argument.

No numerical scan or model approximation is a premise. Full nonparticipant review of UC1–UC23, all attached-tree and zero-coupling cases, and the original normalization is pending.
