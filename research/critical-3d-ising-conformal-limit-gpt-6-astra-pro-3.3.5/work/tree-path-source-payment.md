# Tree path source payment and the complete actual posterior budget

2026-10-09 UTC. Unit Ising 3.3.5. Author: root. This is the path-payment companion to the frozen tree-median manuscript TM1–TM34 by posterior_budget25, with root's previously recorded author contribution there. The present argument was derived by root after reading the complete frozen TM body. It is intended for the same natural finite-tree research package; development cache number 29 is not a new unit.

The original three-dimensional non-Gaussian conformal full scaling-limit problem remains OPEN. This manuscript closes a complete actual-output posterior fourth-square budget for every finite ferromagnetic tree with a nonnegative source-adapted rate vector. It also controls every deterministic nonnegative subordinate source in the original source normalization. No replacement of the actual output law by independent random fields is made.

## 1. Exact finite model and statement

Let \(\mathsf T\) be a finite tree with physical spins \(\sigma_x\), finite couplings \(J_e\ge0\), zero initial field, and
\[
 r_e=\tanh J_e,\qquad
 G(x,y)=E_0[\sigma_x\sigma_y]=\prod_{e\in[x,y]}r_e .
 \tag{TP1}
\]
The empty path product is one. Zero couplings are permitted; every argument below avoids division by a correlation.

Fix deterministic \(w_x\ge0\), \(q_x\ge0\), all finite, and define
\[
 X_w=\sum_xw_x\sigma_x,\qquad
 F_x=E_0[X_w\sigma_x]=\sum_yw_yG(x,y).
\]
The sole rate/source hypothesis for the tensor theorem is
\[
 \boxed{\quad q_xF_x\le w_x\quad\text{at every physical vertex}. \quad}
 \tag{TP2}
\]
Take one original observation coordinate \(s_x=\sqrt{q_x}\sigma_x\) per vertex and the actual channel
\[
 Y_x(u)=\sqrt u\,s_x+Z_x,\qquad u\ge0,
 \tag{TP3}
\]
where the \(Z_x\) are independent standard Gaussian noises independent of the spins. Zero-rate coordinates are independent noise and can be omitted. At a fixed strength this has the same joint law as the endpoint of the finite Brownian observation process.

For any deterministic coefficient vector \(a\) with \(0\le a\le w\), set \(X_a=\sum_xa_x\sigma_x\) and
\[
 U^a_{ijk}(h)=\kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k),\qquad
 \mathcal T_q(h;a)=\sum_{i,j,k}q_iq_jq_k|U^a_{ijk}(h)|^2.
 \tag{TP4}
\]
The sum is over all ordered physical triples, including every repeated label. The posterior in TP3 has exactly the same couplings and fields
\[
 h_x(u)=\sqrt{u q_x}\,Y_x(u)
       =u q_x\sigma_x+\sqrt{u q_x}\,Z_x.
\]
Here \(a\) selects an observable; it does not change the spin law, the rates, or the output distribution.

**Theorem.** Under TP1–TP2, every deterministic \(0\le a\le w\) and every finite \(u\ge0\) satisfy
\[
 \boxed{\quad
 E\,\mathcal T_q(h(Y(u));a)
 \le (1+6\sqrt u)^2\,\mathcal T_q(0;w).
 \quad}
 \tag{TP5}
\]
The constant does not depend on the number of vertices, depth, degrees, couplings, weights, or rates. There is no additional spectral or small-strength hypothesis for TP5. The expectation is under the actual finite observation experiment.

When \(V_w=E_0X_w^2>0\), define
\[
 J_3(w,q)=\frac{\mathcal T_q(0;w)}{6V_w},\qquad
 \mathcal Q_4(a;u\mid w,q)
 =\frac{E\,\mathcal T_q(h(Y(u));a)}{6V_w}.
\]
Then
\[
 \boxed{\quad \mathcal Q_4(a;u\mid w,q)
 \le (1+6\sqrt u)^2J_3(w,q).\quad}
 \tag{TP6}
\]
The variance of the subordinate source is never a denominator. For \(a=w\), the left side at zero is exactly \(J_3(w,q)\).

## 2. The median identities used from TM, with their exact range

For a physical ordered triple let \(b=\operatorname{med}(i,j,k)\). If labels repeat, their repeated vertex is the median. Let
\[
 E_h[\sigma_x\mid\sigma_b]
   =\alpha_{x\mid b}+\beta_{x\mid b}\sigma_b,\qquad
 \alpha_{b\mid b}=0,\quad\beta_{b\mid b}=1.
\]
Conditional tree factorization proves
\[
 0\le\beta_{x\mid b}\le G(x,b),\qquad
 0\le\operatorname{Cov}_h(\sigma_x,\sigma_b)\le G(x,b).
 \tag{TP7}
\]
For completeness, summing the descendants across one edge gives a real cavity field \(c\) and regression slope
\[
 \frac{\tanh(c+J)-\tanh(c-J)}2
 =\frac{\sinh(2J)}{\cosh(2c)+\cosh(2J)}
 \le\tanh J.
\]
Slopes multiply along the unique path. Multiplying the resulting slope by the variance of the binary conditioning spin, at most one, gives the covariance bound. Thus TP7 is a direct tree proof at all finite real fields, including mixed fields.

Put \(m_b=E_h\sigma_b\),
\[
 B_3(b)=-2m_b(1-m_b^2),\qquad
 B_4(b)=-2(1-m_b^2)(1-3m_b^2),
\]
and, with the source direction \(D_a=\sum_xa_x\partial_{h_x}\), put
\[
 c^a_b=\sum_xa_x\beta_{x\mid b},\qquad
 v^a_{i\mid b}=D_a\beta_{i\mid b}.
\]
TM6–TM12 give the exact decomposition
\[
 \begin{split}
 U^a_{ijk}
 ={}&c^a_b\beta_{i\mid b}\beta_{j\mid b}\beta_{k\mid b}B_4(b)\\
 &+B_3(b)\bigl(
 v^a_{i\mid b}\beta_{j\mid b}\beta_{k\mid b}
 +v^a_{j\mid b}\beta_{i\mid b}\beta_{k\mid b}
 +v^a_{k\mid b}\beta_{i\mid b}\beta_{j\mid b}\bigr).
 \end{split}
 \tag{TP8}
\]
In particular
\[
 0\le c^a_b\le F_b,\qquad
 v^a_{b\mid b}=0,\qquad
 |v^a_{i\mid b}|\le2\sqrt{F_bF_iG(i,b)}.
 \tag{TP9}
\]
These bounds use \(0\le a\le w\); they do not require \(qF^a\le a\).

To specify the adopted proof, conditional independence of the components after deleting \(b\) gives the third cumulant as the product of the three regression slopes and \(B_3(b)\). Occurrences at \(b\) are deterministic under this conditioning, so this remains valid when labels repeat. Differentiation in the source direction gives TP8.

For a single source index \(x\), write \(c=\operatorname{med}(x,i,b)\). The exact slope derivative in TM11 is
\[
 D_{\sigma_x}\beta_{i\mid b}
 =-2\alpha_{c\mid b}\beta_{x\mid c}\beta_{i\mid c}\beta_{c\mid b}.
\]
It follows by expanding \(\kappa_3(\sigma_x,\sigma_i,\sigma_b)\) at \(b\) and at \(c\), using binary regression and covariance reciprocity; finite real fields make the binary variances positive. Bounding the intercept by one, the slopes by the path correlations, and then applying weighted Cauchy–Schwarz gives
\[
 |v^a_{i\mid b}|
 \le2\sum_xa_x\sqrt{G(x,b)G(x,i)G(i,b)}
 \le2\sqrt{F^a_bF^a_iG(i,b)}
 \le2\sqrt{F_bF_iG(i,b)}.
\]
The path identity inside the square root is valid without dividing by any \(r_e\). These are precisely the source-leg bounds in the frozen TM proof, not a derivative taken of the value inequality TP7.

At zero field the exact initial tensor is
\[
 U^w_{ijk}(0)=-2F_bG(i,b)G(j,b)G(k,b).
\]
Consequently, with
\[
 Z=\sum_{i,j,k}q_iq_jq_k
       F_b^2G(i,b)^2G(j,b)^2G(k,b)^2,\qquad b=\operatorname{med}(i,j,k),
\]
one has
\[
 \boxed{\quad \mathcal T_q(0;w)=4Z.\quad}
 \tag{TP10}
\]
No diagonal or repeated-source contribution has been removed.

## 3. The new weighted path-payment lemma

For any physical vertex \(b\), define its observed squared-correlation sum
\[
 B_b^{\rm obs}=\sum_{\ell}q_\ell G(b,\ell)^2.
 \tag{TP11}
\]
The deterministic geometric sum needed after averaging one posterior bias is
\[
 E_B=\sum_{\substack{i,j,k\\i\ne b}}
 q_iq_jq_k B_b^{\rm obs}
 F_bF_iG(b,i)G(b,j)^2G(b,k)^2,
 \qquad b=\operatorname{med}(i,j,k).
 \tag{TP12}
\]

**Path-payment lemma.** On every finite tree satisfying TP2,
\[
 \boxed{\quad E_B\le Z.\quad}
 \tag{TP13}
\]

Here is a complete proof. Fix the two ordered labels \(j,k\). Their path \(P=[j,k]\) can consist of a single vertex if \(j=k\). For \(b\in P\), let \(D_b(P)\) be the set of vertices outside \(P\) whose unique projection onto \(P\) is \(b\). Set
\[
 W_b(P)=\sum_{i\in D_b(P)}w_iG(b,i).
\]
The sets \(D_b(P)\) are pairwise disjoint. Moreover
\[
 \{i:\operatorname{med}(i,j,k)=b,\ i\ne b\}=D_b(P).
 \tag{TP14}
\]
Indeed an index on \(P\) is itself its median with \(j,k\), and so fails \(i\ne b\); an index outside \(P\) has precisely its projection as the median. This also proves TP14 for the one-vertex path.

Use \(q_iF_i\le w_i\) on the distinguished source leg and then expand TP11. All terms are nonnegative, so changing the finite sum order gives
\[
 E_B\le\sum_{j,k,\ell}q_jq_kq_\ell
       \sum_{b\in[j,k]}
       F_b W_b([j,k])G(b,j)^2G(b,k)^2G(b,\ell)^2 .
 \tag{TP15}
\]
For this fixed \(j,k,\ell\), let \(a_0=\operatorname{med}(\ell,j,k)\), the projection of \(\ell\) onto \(P\). At every \(b\in P\),
\[
 G(b,j)G(b,k)=G(j,k),\qquad
 G(b,\ell)=G(b,a_0)G(a_0,\ell).
 \tag{TP16}
\]
Both are exact unique-path identities, including coincident labels and zero couplings.

The elementary tree inequality
\[
 G(a_0,b)G(b,x)\le G(a_0,x)
\]
holds for every \(x\): the walk from \(a_0\) to \(b\) to \(x\) is the path from \(a_0\) to \(x\) with some edges traversed twice, whose extra \(r_e^2\) factors are at most one. Nonnegative summation yields
\[
 G(a_0,b)F_b\le F_{a_0}.
 \tag{TP17}
\]
Also, for \(i\in D_b(P)\), the path from \(a_0\) to \(i\) passes through \(b\). The disjointness of the side sets therefore gives
\[
 \sum_{b\in P}G(a_0,b)W_b(P)
 =\sum_{i\notin P}w_iG(a_0,i)
 \le F_{a_0}.
 \tag{TP18}
\]
The equality includes every vertex outside \(P\) exactly once; source weights on \(P\) are simply not needed for this upper bound.

Multiplying TP17 by the nonnegative \(G(a_0,b)W_b(P)\), summing and using TP18 proves
\[
 \sum_{b\in P}F_bW_b(P)G(a_0,b)^2\le F_{a_0}^2.
 \tag{TP19}
\]
No quantity on either side has been divided by. The inequality remains valid if \(F_{a_0}=0\), a rate vanishes, or a path correlation is zero.

Insert TP16–TP19 into TP15:
\[
 \begin{split}
 E_B
 &\le\sum_{j,k,\ell}q_jq_kq_\ell
      F_{a_0}^2G(j,k)^2G(a_0,\ell)^2\\
 &=\sum_{j,k,\ell}q_jq_kq_\ell
      F_{a_0}^2G(a_0,j)^2G(a_0,k)^2G(a_0,\ell)^2\\
 &=Z .
 \end{split}
 \tag{TP20}
\]
The last sum is the exact complete ordered initial median sum, merely with the triple labels renamed. There is no factor for choosing a median: each ordered triple has its unique median. When \(j=k\), the path is one vertex, TP18 sums all source indices other than that vertex, and the same proof holds. This completes the lemma.

## 4. Actual posterior mean squares

Use the finite Brownian representation
\[
 H_x(u)=u s_x+B_x(u),
\]
with independent Brownian motions independent of the original spins. The spin posterior at time \(u\) has normalized likelihood
\[
 \mu_0(\sigma)\exp\{H(u)\cdot s-u|s|^2/2\}
\]
divided by its true finite partition sum. The observed path has its endpoint as a sufficient statistic. The finite normalized Bayes/innovation calculation in PM2–PM5 gives
\[
 dm_b(u)=\sum_\ell\sqrt{q_\ell}\,
   \operatorname{Cov}(\sigma_b,\sigma_\ell\mid H(u))\,dW_\ell(u),
 \qquad m_b(0)=0.
 \tag{TP21}
\]
All sums are finite, spins are bounded, and the identity and isometry hold at every finite strength. The innovations \(W\) are Brownian in the observation filtration. This use of PM is the same finite identity explicitly rederived in TM29–TM31.

The direct tree covariance bound TP7 gives
\[
 \boxed{\quad E\,m_b(u)^2
 \le u\sum_\ell q_\ell G(b,\ell)^2
 =u B_b^{\rm obs}.\quad}
 \tag{TP22}
\]
In particular the right side is a local weighted sum that must be retained through the geometric calculation. Replacing it prematurely by a single uniform upper bound would lose the exact payment TP13.

This is an estimate for the actual signal-plus-noise posterior. It imposes no independence between a posterior bias and the field-dependent regression slopes. Those slopes will be bounded pointwise before TP22 is applied.

## 5. Proof of the complete budget

In the Hilbert space of random weighted ordered triple tensors, split TP8 into a central term \(R^0\) and the three source-position terms \(R^1,R^2,R^3\). Absorb \(\sqrt{q_iq_jq_k}\) into each tensor coordinate. The norm is the square root of the actual expectation of the complete coordinate square sum.

The bounds \(|B_4(b)|\le2\), \(c^a_b\le F_b\), and \(\beta_{x\mid b}\le G(x,b)\) give
\[
 \|R^0\|_{L^2(\Omega;\ell^2)}\le2\sqrt Z.
 \tag{TP23}
\]
For the first source-position term, use \(|B_3(b)|\le2|m_b|\), TP9 and \(v^a_{b\mid b}=0\). Its squared norm is at most
\[
 \begin{split}
 \|R^1\|_{L^2(\Omega;\ell^2)}^2
 &\le16\sum_{\substack{i,j,k\\i\ne b}}q_iq_jq_k
      E\,m_b(u)^2\,F_bF_iG(b,i)G(b,j)^2G(b,k)^2\\
 &\le16uE_B\le16uZ.
 \end{split}
 \tag{TP24}
\]
All field-dependent coefficients other than this one bias have been bounded deterministically. Thus taking the expectation here does not factor an expectation of correlated posterior quantities.

The other two terms have the same bound by relabeling the ordered triples, with their actual \(q_i,q_j,q_k\) retained. The rates need not be equal. Minkowski's inequality now gives
\[
 \begin{split}
 \sqrt{E\,\mathcal T_q(h(Y(u));a)}
 &\le \|R^0\|_2+\|R^1\|_2+\|R^2\|_2+\|R^3\|_2\\
 &\le2\sqrt Z+12\sqrt{uZ}\\
 &=(1+6\sqrt u)\sqrt{\mathcal T_q(0;w)}.
 \end{split}
 \tag{TP25}
\]
Squaring proves TP5 and TP6.

No division by \(Z\), a rate or a source coefficient occurs in this proof. If \(Z=0\), TP23–TP24 force the whole actual tensor to vanish in \(L^2\). If \(w=0\), every allowed subordinate source is zero and TP5 is immediate, whatever the rates. A single-vertex tree and zero-rate observations are included. At \(u=0\), the posterior is the original zero-field prior and TP25 has factor one.

For \(a=w\), TP5 is the desired actual-output relative budget itself; a budget-to-response criterion has not been substituted for the budget proof. The result is not a pointwise bound at every deterministic external field. The local mean-square estimate TP22 is essential to its proof.

## 6. Finite-window moving sources and response conversion

The theorem is stable under restricting the observation set: set \(q_i=0\) outside an arbitrary subset \(I\), retain the same entire tree and the same full source \(w\), and apply the preceding proof. TP2 persists. Write \(J_{3,I}\) with this restricted rate vector and the original \(V_w\).

For the PM conversion, additionally take
\[
 A_{ij}=\sqrt{q_iq_j}G(i,j),\qquad
 f_i=\sqrt{q_i}F_i,\qquad
 \rho=\|A\|_{\rm op}\le1,
 \qquad 0<T<1 .
 \tag{TP26}
\]
Here the matrix and vectors are restricted to \(I\). Since all entries are nonnegative, TP2 gives \(Af\le f\). The grouped Neumann series and the resolvent equation yield
\[
 b_{T,I}=(I+TA)^{-1}f,\qquad 0\le b_{T,I}\le f.
\]
Thus the PM effective source
\[
 X^{\rm eff}_{T,u,I}=X_w-(T-u)b_{T,I}\cdot s,\qquad 0\le u\le T,
\]
has deterministic coefficients between \((1-T+u)w\) and \(w\), with unobserved coefficients unchanged. This is the accepted finite calibration from PM, and each such source is eligible for TP5 with the original \(w\) and \(q_I\). There is no need to assert adaptation of the effective source itself.

Keeping the original denominator \(6V_w\), TP6 proves
\[
 \mathcal Q^{\rm eff}_4(T,u;I)
 \le(1+6\sqrt u)^2J_{3,I}.
 \tag{TP27}
\]
Integrating the normalized time weight gives the explicit bound
\[
 \begin{split}
 \overline{\mathcal Q}_4(T;I)
 &=\frac3{T^3}\int_0^T u^2\mathcal Q^{\rm eff}_4(T,u;I)\,du\\
 &\le\left(1+\frac{72}{7}\sqrt T+27T\right)J_{3,I}.
 \end{split}
 \tag{TP28}
\]
Indeed \(3T^{-3}\int_0^T u^2du=1\),
\(36T^{-3}\int_0^T u^{5/2}du=(72/7)\sqrt T\), and
\(108T^{-3}\int_0^T u^3du=27T\). The same fixed finite model and actual output law are used for every \(u\).

The finite PM and fixed-source PP conversions respectively give
\[
 \boxed{\quad
 \frac{N_I(T)}{T^3V_w}
 \le\frac{e^{T^2/2}}{(1-T)^2}
       \left(1+\frac{72}{7}\sqrt T+27T\right)J_{3,I},
 \qquad 0<T<1,
 \quad}
 \tag{TP29}
\]
and
\[
 \boxed{\quad
 \frac{N_I(t)}{t^3V_w}
 \le\frac{(1+6\sqrt t)^2}{(1-t)^3}J_{3,I},
 \qquad0<t<1 .
 \quad}
 \tag{TP30}
\]
The tensor theorem TP5 has no curvature restriction; these displayed response conversions retain their stated \(\rho\le1\) and small-time hypotheses. All quantities here are finite-tree and finite-record ones. No infinite-volume or observation-exhaustion interchange is invoked.

## 7. Relation to the coarse obstruction and the original goal

The binary-tree family in TM17–TM34 has source adaptation but an unbounded ratio \(E_{\rm geom}/\mathcal T_q(0)\). That finding remains correct. The weighted quantity paid here is
\[
 E_B=\sum_{\text{median triples}} B_b^{\rm obs}\,
       \text{the distinguished source-leg geometric summand},
\]
and TP13 retains this local factor inside the sum. A failure after replacing both the real bias and its local squared-correlation sum by constants says nothing against TP13.

TP5 now covers that family as a special case and improves its earlier nonsharp \(4+120000u\) bound. The new theorem also covers arbitrary finite depths, branching, nonnegative couplings, unequal source-adapted rates, and all observation subsets on any finite tree. These are extensions of the model scope, not an identification of a tree with the original cubic lattice.

The place where tree geometry enters is explicit: the unique path \(P\), the disjoint off-path source sets in TP14–TP18, and the exact initial median tensor TP10. On a graph with cycles these identities and partitions do not follow. A decomposition into many trees would have to preserve the source, rates, posterior cumulants and positive source payment with a uniformly bounded total cost; no such decomposition has been proved here.

In particular the original critical three-dimensional Gaussian-source PF18, original PM22, and the original-lattice CV28 upper bound remain OPEN. The complete-observation construction and explicit relative cutoff in the separately frozen CM manuscript do not supply these upper bounds either. Even a future cubic-lattice budget theorem would leave the fixed positive non-Gaussian amplitude and the complete fixed-power, unique full-real-mesh conformal scaling limit to be proved.

## 8. Sources, authorship and execution record

The directly adopted finite-tree input is the complete frozen manuscript batch28-posterior-tree-median-budget.md: 22854 UTF-8 bytes / 428 literal LF, SHA256 143c988286a642c8d454f24c75d673be57c6402640a6401040b3e29487aa7ef1, Git blob 292dd4012954e84d5bb04785d2f54eb96654ec62. Root read all 428 LF completely before deriving TP13. The new proof uses TM1–TM12 and TM29–TM31; TP7–TP10 and TP21–TP22 spell out the exact interfaces. Its special-family estimates and coarse obstruction are compared with their precise scopes; they are not premises of TP13.

The other direct input is the already published own PM/PP manuscript, work/posterior-martingale-budget.md at eeeeef26595647ea2fd6322d13f3ef4658443740, 44596 bytes / 857 LF, SHA256 bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e, Git blob ac18ce1658750fbb4e1071f61c1de743b9381451. Root had completely read and materially contributed to that proof earlier. No new full-body or primary-paper read is claimed for that historical work. Here its finite innovations, nonnegative effective-source calibration, PM time-integral conversion and PP fixed-source conversion are the adopted results.

TM's directly proved arbitrary-field tree covariance bound supplies the value inequality here. No new primary-paper or peer theorem, no fresh full DSS/Montanari/CFM/BJ reading, no PFT smoothing ancestry, and no literature-priority claim are introduced. The separate CM manuscript is mentioned only to delimit the original-lattice open problem; it is not a premise of TP1–TP30. All research units have equal standing as sources.

Root is the author of this path-payment proof and is not its independent reviewer. The existing independent review of TM cannot stand in for an independent check of the new disjoint-source payment, the all-subordinate-source theorem, the \((1+6\sqrt u)^2\) constant, or TP28–TP30. A new nonauthor mathematical review is required before adoption.

All mathematics was derived analytically. Mathematical programs, simulation, enumeration, symbolic checkers and old-helper replays: zero. Tools were used for manuscript creation, reading and exact byte/LF/hash identities. Only the named scratch author manuscript and its freeze are written at this stage; no other unit, remote branch, frozen prior author body or original mathematical review is modified.

