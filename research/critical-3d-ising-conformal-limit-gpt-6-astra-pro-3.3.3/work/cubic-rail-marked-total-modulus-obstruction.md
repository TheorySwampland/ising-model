# Failure of a marked-total continuity modulus on finite cubic graphs

> 第82批采用（2026-10-08 UTC）：MC1–MC7 已通过完整独立非作者审稿。有限诱导 cubic rail 的完整合法 sector 排除逐 marked-total 的任意统一趋零模量；它不否定原未条件平均。后继 AMT 另行正确平均 marks 并支付该总量分支的原概率。下面作者冻结正文逐字不变；[来源与范围](../input/total-current-obstruction-source-audit.md)。

Unit: Ising 3.3.3. New author checkpoint, separate from the frozen SPC and single-chain SC notes. No independent review is claimed.

There is a family of finite free **induced subgraphs of \(\mathbb Z^3\)**, of maximum degree four and with all couplings equal to any fixed finite \(J>0\), on which the following conditional comparison fails: after fixing the four physical marks and the complete total of three currents, the physical two-color meeting probability tends to zero while the SPC excess-intersection probability stays bounded away from zero. In particular, neither a square-root bound nor any graph-independent modulus tending to zero can hold on every such conditioned branch.

This statement concerns the marked-total conditional law only. It is not a counterexample to an averaged bound on the original unconditioned \(\varepsilon_T\), nor to the infinite critical scaling problem. The conditional branches used here have not been shown to retain a uniformly positive unconditioned probability along the family.

## 1. The exact original experiment

Use the zero-field current weights \(\omega_J(n)=\prod_e J^{n_e}/n_e!\), the vacuum partition \(Z_G\), and the positive source \(X_w=\sum_xw_x\sigma_x\), with \(V=E_GX_w^2\). Start with precisely SPC10:
\[
 {\bf P}(a,b,c,d,n_1,n_2,n_3)
 =\frac{w_aw_bw_cw_d}{V^2Z_G^3}\prod_{k=1}^3\omega_J(n_k),
 \quad(\partial n_1,\partial n_2,\partial n_3)=(ab,\varnothing,cd).
 \tag{MC1}
\]
The physical marks in the full experiment are retained; the example fixes four distinct ones with positive weights. Define
\[
 T_{12}=\text{the marked component of }\operatorname{odd}(n_1)\cup\operatorname{odd}(n_2),
 \quad K_{13}=\text{the positive component of }n_1+n_3\text{ rooted at }c,d,
\]
\[
 D=\{a\in K_{13}\},\qquad
 E=\{T_{12}\cap K_{13}\ne\varnothing,\ a\notin K_{13}\}.
 \tag{MC2}
\]
The same \(n_1\) occurs in both sets. The construction never substitutes independent percolation colors for MC1.

## 2. Two source rails and \(L\) square-chain rungs

Fix integers \(m,L\ge1\). Include two full rails
\[
 \{(0,y,0):2\le y\le3L+1\},\qquad
 \{(m,y,m):2\le y\le3L+1\},
\]
with integer \(y\), and choose the source marks
\[
 a=(0,2,0),\quad b=(0,3L+1,0),\quad
 c=(m,2,m),\quad d=(m,3L+1,m).
\]
At the \(j\)-th pair of ports, \(y=3j\), attach a chain of \(m\) diagonal unit squares. Its vertices are
\[
 v_{j,k}=(k,3j,k),\quad0\le k\le m,\qquad
 x_{j,k}=(k,3j,k-1),\quad y_{j,k}=(k-1,3j,k),\quad1\le k\le m.
\]
Square \(k\) has successive vertices \(v_{j,k-1},x_{j,k},v_{j,k},y_{j,k}\). The graph consists of all these vertices with their induced nearest-neighbor edges.

Here is a direct check of the induced graph. Different rung planes are at distance at least three. Within a rung the diagonal square chain has just its four edges per square. For a left-rail vertex and an interior rung vertex, their distance is \(x+z+|y-3j|\); it can be one only for the two stated first-square neighbors at the port. The analogous right-rail distance is \((m-x)+(m-z)+|y-3j|\). The two rails have distance \(2m\ge2\), and consecutive vertices on one rail give exactly its path edges. Thus there are no additional edges.

The rail ports and internal square articulations have degree four, the other internal vertices degree two, and the four source marks degree one. All couplings may be set to the same \(J=\beta_c\); no infinite-volume assertion is made.

Condition on the displayed marks and on
\[
 N_e=n_{1,e}+n_{2,e}+n_{3,e}=1\quad\text{at every edge}.
 \tag{MC3}
\]
Every legal allocation now colors each edge 1, 2, or 3. All allocations satisfying the three source parities have the same original weight \(J^{|E(G)|}\). The conditioning has positive probability because the legal allocations below exist. Unequal positive couplings would also cancel after fixing this total.

## 3. Classifying every legal allocation

At each non-articulation square vertex, degree two and zero source force the two edges on its two-edge arc to have the same color. Write the colors of the two arcs of square \(k\) in a rung as \(r_k,s_k\). The parity at the next articulation says that the parity vector of the unordered pair \((r_k,s_k)\) is constant along the rung.

There are exactly two types.

* In **type zero**, every square is monochromatic, with an arbitrary independent color for each square. There are \(A=3^m\) rung allocations.
* In a **nonzero type \(\{r,s\}\)**, \(r\ne s\), every square has one arc of color \(r\) and one of color \(s\). There are \(B=2^m\) allocations for each fixed pair, from the two arc orientations per square.

This is exhaustive: a pair of equal colors has zero parity vector, and a pair of distinct colors has the two corresponding odd coordinates. These three nonzero parity vectors are distinct.

Every degree-two rail stretch is monochromatic. The first stretches of the left and right rails have colors 1 and 3, forced by the degree-one source marks \(a,c\). A type-zero rung leaves each rail's color unchanged at its port. A nonzero rung of type \(\{r,s\}\) requires both incoming rail colors to belong to that pair and switches each incoming color to the other one. Starting with \((1,3)\), the only possible nonzero type is therefore \(\{1,3\}\), and it changes the pair of rail colors to \((3,1)\). The same argument applies at every subsequent port.

The last source marks \(b,d\) require final rail colors \((1,3)\). Hence the number of nonzero rungs is even. Conversely, any even set of nonzero rungs of type \(\{1,3\}\), with arbitrary allowed arc orientations and arbitrary type-zero square colors on the remaining rungs, determines exactly one compatible rail coloring. This proves that the complete allocation count is
\[
 \mathcal N_{m,L}
 =\sum_{\substack{0\le k\le L\\k\ \mathrm{even}}}
   \binom Lk A^{L-k}B^k
 =\frac{(A+B)^L+(A-B)^L}{2}.
 \tag{MC4}
\]
No unconstrained allocation has been inserted into this count.

Let \(\mathcal Z\) be the event that every rung has type zero. With \(p=(2/3)^m=B/A\),
\[
 q_{m,L}:=P(\mathcal Z\mid a,b,c,d,N)
 =\frac{2}{(1+p)^L+(1-p)^L}.
 \tag{MC5}
\]
Conditional on \(\mathcal Z\), every square color is independent uniform in \(\{1,2,3\}\); this follows from the exact equal-weight factorization.

## 4. Exact component probabilities

If a nonzero rung is present, both rails use only colors 1 and 3, and every square of that rung has a retained 1-or-3 arc across it. Thus \(n_1+n_3\) connects both rails completely, and \(D\) occurs. In particular \(E\) can occur only on \(\mathcal Z\).

On \(\mathcal Z\), the left rail is entirely color 1 and the right rail entirely color 3. A rung connects the rails in colors 1 and 3 exactly when none of its squares has color 2, with probability \(p\). Therefore \(D\) is the union of these independent rung events.

For a single type-zero rung, the left odd-\(12\) component and the right positive-\(13\) component meet exactly when its last color-2 square precedes its first color-3 square. Absent 2 and absent 3 have indices 0 and \(m+1\). Adjacent 2 and 3 squares share an articulation that lies in both components, so the condition is strict inequality of indices, not an omitted-gap condition. The single-rung count, rederived from the SC author checkpoint, is
\[
 P(\text{rung hit}\mid\mathcal Z)
 =h_m=\left(1+\frac m2\right)p.
\]
Indeed the non-1 subsequence must have the form \(2^k3^{\ell-k}\), so there are
\(\sum_{\ell=0}^m\binom m\ell(\ell+1)=2^m+m2^{m-1}\) hit words.

Globally there is an intersection if some rung has such a hit. If no rung has a hit, the component from the left rail consists only of the separate initial \(12\)-segments and cannot reach the right rail or any right \(13\)-segment. If \(D\) occurs, an intersection occurs as well. These observations account for possible paths using either rail and give the exact conditional probabilities
\[
 \begin{aligned}
 d_{m,L}&:=P(D\mid a,b,c,d,N)
   =1-q_{m,L}(1-p)^L
   =\frac{(1+p)^L-(1-p)^L}{(1+p)^L+(1-p)^L},\\
 e_{m,L}&:=P(E\mid a,b,c,d,N)
   =q_{m,L}\bigl[(1-p)^L-(1-h_m)^L\bigr].
 \end{aligned}
 \tag{MC6}
\]
A useful check is \(L=1\): nonzero rung types are prohibited by the terminal source parities, so \(q_{m,1}=1\), \(d_{m,1}=p\), and \(e_{m,1}=mp/2\), exactly the original single-chain count. For \(L=2\), the only additional sector has both rungs nonzero, with total count \(B^2\); MC4 gives \(A^2+B^2\) and correctly assigns that entire sector to \(D\). These are analytic checks; no enumeration program is run.

## 5. A nonvanishing excess with vanishing meeting probability

Let \(m\to\infty\) and
\[
 L=L_m=\left\lfloor\frac{1}{m p_m}\right\rfloor,\qquad p_m=(2/3)^m .
\]
For all sufficiently large \(m\), \(L_m\ge1\), and
\[
 L_mp_m\longrightarrow0,\qquad
 L_mh_m\longrightarrow\frac12,\qquad
 L_mh_m^2\longrightarrow0,\qquad q_{m,L_m}\longrightarrow1.
\]
For example, \(L_mmp_m\to1\) follows because the floor error times \(mp_m\) tends to zero. The logarithmic expansion of \(1-p_m\) and \(1-h_m\) then yields
\[
 \boxed{\quad d_{m,L_m}\longrightarrow0,\qquad
 e_{m,L_m}\longrightarrow1-e^{-1/2}>0.\quad}
 \tag{MC7}
\]
More precisely \(d_{m,L_m}=\tanh(L_m\operatorname{arctanh}p_m)\sim1/m\). Thus \(e_{m,L_m}^2/d_{m,L_m}\to\infty\).

Consequently there is no function \(f:[0,1]\to[0,\infty)\) with \(f(x)\to0\) as \(x\downarrow0\) such that
\[
 P(E\mid a,b,c,d,N)\le f\bigl(P(D\mid a,b,c,d,N)\bigr)
\]
on every feasible marked-total branch of all finite induced cubic subgraphs, even at one common finite positive coupling. A bounded-multiplicity or conditional Cauchy–Schwarz route that would imply such a statement cannot prove the desired averaged SPC estimate.

The original averaged problem is different. Before conditioning, \(P(D)=\delta\) and \(P(E)=\varepsilon_T\) under MC1; the marked-total branch weights are part of that law. No lower bound for the probability of the branches MC3 has been proved here. The example therefore leaves open \(P(E)^2\le C\delta\), any other unconditioned vanishing modulus, and model-specific comparisons that use the original total-current distribution.

## Author roles, sources, and review status

Root proposed the fixed-total three-color gluing question and the square-root alternative, emphasizing that only a vanishing modulus was needed. The retained-profile agent found the independent parallel-branch mechanism, replaced the high-degree endpoints by the two source rails, and derived all allocation, embedding, component, and limit formulas here. This is author collaboration, not an independent review.

The only mathematical inputs are the exact original law and event definitions in frozen SPC10–SPC12, blob \(\mathtt{f757b0a7949629ea822967898bc2ccc7554be812}\), and the single-chain count in the frozen SC author checkpoint, blob \(\mathtt{a0661c78963ba3c1d356083fde22dcbf2847a8f1}\); the count is rederived above. No external webpage text is reproduced. The SPC public-v2 package, SC checkpoint, and all peer files remain unchanged. No independent review of this new manuscript has yet occurred.
