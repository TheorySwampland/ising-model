# Fixed-total three-color square-chain obstruction

> 第82批采用（2026-10-08 UTC）：有限 SC1–SC5 已通过完整独立非作者审稿。统一采用最大度≤4；m=1 实际最大度为3，原冻件中的等号精度由独审明确。只否定固定 marks/total 下的统一线性常数，不是否定原平均。下面作者冻结正文逐字不变；[来源与范围](../input/total-current-obstruction-source-audit.md)。

Unit: Ising 3.3.3. Author research checkpoint; not an independent review.

This finite calculation concerns the unpaid event in SPC10–SPC12. It disproves a constant-factor comparison **conditional on the complete total current and fixed physical marks**. It does not disprove the original unconditioned averaged comparison, or a nonlinear bound that tends to zero with the fourth-defect meeting probability. No numerical enumeration is used.

## 1. The original law and the conditioning

On a finite graph \(G\), with finite positive couplings and positive endpoint weights \(w\), retain the actual three-current law
\[
 {\bf P}(a,b,c,d,n_1,n_2,n_3)
 =\frac{w_aw_bw_cw_d}{V^2Z_G^3}
   \omega(n_1)\omega(n_2)\omega(n_3),
 \qquad(\partial n_1,\partial n_2,\partial n_3)=(ab,\varnothing,cd).
 \tag{SC1}
\]
Here \(Z_G=\sum_{\partial n=\varnothing}\omega(n)\), \(V=E_GX_w^2\), and repeated physical marks in the full law mean symmetric-difference parity boundaries. The example below fixes four distinct marks, a positive-probability branch of this same law.

Let \(T_{12}\) be the component containing \(a,b\) in the union of the odd-edge graphs of \(n_1,n_2\). Let \(K_{13}\) be the positive component of \(n_1+n_3\) rooted at \(c,d\). Write
\[
 D=\{a\in K_{13}\},\qquad
 E=\{T_{12}\cap K_{13}\ne\varnothing,\ a\notin K_{13}\}.
 \tag{SC2}
\]
Under the unconditioned law SC1, \(P(D)=\delta=-\kappa_4(X_w)/(2V^2)\) and \(P(E)=\varepsilon_T\), by the credited switching identity and the exact SPC disjoint decomposition. The example does not identify their probabilities after fixing the marks and total with \(\delta,\varepsilon_T\).

## 2. A finite induced cubic graph

For \(m\ge1\), use vertices in the \(z=0\) plane:
\[
 v_j=(j,j,0),\quad 0\le j\le m,\qquad
 x_j=(j,j-1,0),\quad y_j=(j-1,j,0),\quad1\le j\le m.
\]
Square \(j\) consists of \(v_{j-1},x_j,v_j,y_j\) and its four nearest-neighbor edges. Consecutive squares share only \(v_j\). Set
\[
 a=v_0,\quad b=(-1,0,0),\qquad c=v_m,\quad d=(m+1,m,0),
\]
and include the tails \(ab\) and \(cd\).

These are exactly the edges induced by this vertex set in the cubic lattice: within each square the two diagonals have distance two; vertices in different squares can have distance one only at an endpoint of their common articulation; nonconsecutive squares have no distance-one pair. The two tail tips have only their indicated neighbor. The maximum degree is four. All couplings can be the same fixed \(J>0\), including the numerical value \(J=\beta_c\). This is a finite free induced subgraph; it is not the complete infinite critical lattice.

Condition, in addition to the four marks above, on
\[
 N_e=n_{1,e}+n_{2,e}+n_{3,e}=1\quad\text{for every graph edge}.
 \tag{SC3}
\]
The event is feasible and has strictly positive probability at every finite \(J>0\). Each edge now carries exactly one of three colors. Every compatible allocation has the same original weight: the product of edge couplings is fixed, and every factorial equals one. This remains true for unequal positive couplings.

## 3. The conditional allocation law is exact

The degree-one mark \(b\) forces its tail to have color 1; the degree-one mark \(d\) forces its tail to have color 3. At each non-articulation square vertex, the two incident edges must have the same color because all three source parities vanish there. Thus each two-edge arc of a square is monochromatic.

At \(a\), the color-1 tail already accounts for the color-1 source parity. Its two square edges must therefore have the same color. The first square is monochromatic. Inductively, at an articulation the preceding square supplies an even number of edges in every color, so the following square's two edges have equal colors as well. The last square is compatible with the color-3 source at \(c\) because its color-3 tail already supplies that odd parity.

Conversely, every independent choice of one color in \(\{1,2,3\}\) for each square satisfies all three boundaries. Consequently there are exactly \(3^m\) compatible allocations, equally weighted. The square colors are independent uniform letters after the conditioning SC3; this conclusion is derived from the current weights, not substituted for the original law.

## 4. Components, counting, and endpoint membership

Let \(j_2\) be the last index of a color-2 square, with \(j_2=0\) if there is none. Let \(j_3\) be the first index of a color-3 square, with \(j_3=m+1\) if there is none.

Starting from the left, \(T_{12}\) traverses squares of colors 1 or 2 and stops just before the first color 3. Its last articulation is \(v_{j_3-1}\). Starting from the right, \(K_{13}\) traverses colors 1 or 3 and stops just after the last color 2. Its first articulation is \(v_{j_2}\). In particular, when \(j_3=j_2+1\), both components contain the intervening articulation \(v_{j_2}\). Hence
\[
 D=\{\text{there is no color 2}\},\qquad
 E=\{1\le j_2<j_3\}.
 \tag{SC4}
\]
The description of \(K_{13}\) also includes the left tail when it reaches \(a\); the right tail is always present in \(K_{13}\). The right tail has color 3 and need not belong to \(T_{12}\). These tail memberships do not change SC4.

There are \(2^m\) words without color 2. A word with \(j_2<j_3\) has a subsequence of non-1 letters of the form \(2^k3^{\ell-k}\). Choose the \(\ell\) non-1 positions and then \(k\in\{0,\ldots,\ell\}\). The number of such words is
\[
 \sum_{\ell=0}^m\binom m\ell(\ell+1)
 =2^m+m2^{m-1}.
\]
Removing the \(2^m\) words with no 2 gives exactly \(m2^{m-1}\) words in \(E\). Thus
\[
 P(D\mid a,b,c,d,N)=\left(\frac23\right)^m,\qquad
 P(E\mid a,b,c,d,N)=\frac m2\left(\frac23\right)^m,
 \qquad \frac{P(E\mid a,b,c,d,N)}{P(D\mid a,b,c,d,N)}=\frac m2.
 \tag{SC5}
\]

The first two cases provide analytic checks of the count. For \(m=1\), \(D\) consists of letters \(1,3\), and \(E\) consists of \(2\). For \(m=2\), \(D=\{11,13,31,33\}\), \(E=\{12,21,22,23\}\), and the only remaining word is \(32\), whose two components do not meet. No program or enlarged graph search is needed.

## 5. Exact obstruction and the remaining question

There is no graph-independent finite \(C\) for
\[
 P(E\mid a,b,c,d,N)\le C\,P(D\mid a,b,c,d,N)
\]
on every feasible marked total-current branch. Equivalently, no weight-preserving map of these \(E\)-allocations into the \(D\)-allocations can have a number of preimages bounded uniformly in \(m\). The three original boundaries and the shared first current have been kept throughout.

Both probabilities in SC5 nevertheless tend to zero. In this example
\[
 \frac{P(E\mid a,b,c,d,N)^2}{P(D\mid a,b,c,d,N)}
 =\frac{m^2}{4}\left(\frac23\right)^m
\]
is bounded. Therefore this calculation leaves open a uniform square-root or other vanishing modulus. It also leaves open an unconditioned comparison under SC1: the conditional branch probability, the sum over all marks, and all other total currents have not been evaluated or bounded.

Any eventual application to SPC must bound the actual unconditioned \(\varepsilon_T\), or integrate a proved conditional modulus with the correct original conditional weights. A rare feasible branch is sufficient to disprove the fixed-total constant-factor shortcut, but it cannot by itself disprove the desired averaged recovery budget.

## Provenance and status

The direct mathematical source is the frozen SPC manuscript, blob \(\mathtt{f757b0a7949629ea822967898bc2ccc7554be812}\), especially SPC9–SPC12; its public metadata package is v2. Root proposed checking bounded-multiplicity three-color gluing at fixed total and subsequently the square-root alternative. The retained-profile agent constructed the square-chain example and derived all counts, component endpoints, and induced-lattice checks here. Root requested the \(m=1,2\) and articulation checks. No independent review of this new checkpoint has yet occurred. No frozen SPC object or peer file is modified.
