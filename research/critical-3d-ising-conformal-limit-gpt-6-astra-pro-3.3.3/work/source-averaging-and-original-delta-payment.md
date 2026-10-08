# Source averaging and original-weight payment for the cubic rail example

> 第82批采用（2026-10-08 UTC）：AMT1–AMT6 已通过完整独立非作者审稿。正确平均全部24个标记后，固定 total 的模量障碍仍在；同一选定全1总量在原法则中又由小倍数 δ 支付。其他 total 的合计余项仍开放。下面作者冻结正文逐字不变；[来源与范围](../input/total-current-obstruction-source-audit.md)。

Unit: Ising 3.3.3. Author addendum frozen separately from MC v1; not an independent review.

The cubic rail example has two compatible conclusions. Its failure of a conditional continuity modulus survives averaging all physical source marks **given the complete total current**. At the same time, the probability of that selected total under the original unconditioned three-current law is directly paid by a small multiple of \(\delta\). Neither conclusion alters MC v1 or proves an averaged bound after summing all other total currents.

## 1. Fixed geometric endpoints and the complete original sum

Use exactly the finite induced cubic graph of MC, with \(L\) rungs, \(m\) squares per rung, two rails, and geometric endpoints
\[
 \mathsf a=(0,2,0),\quad\mathsf b=(0,3L+1,0),\quad
 \mathsf c=(m,2,m),\quad\mathsf d=(m,3L+1,m).
\]
Let \(\mathcal N\) denote the event \(n_{1,e}+n_{2,e}+n_{3,e}=1\) on every graph edge. The variables \((a,b,c,d)\) below are the **physical ordered marks** of the original law, rather than a fixed ordering of these geometric endpoints:
\[
 {\bf P}(a,b,c,d,n_1,n_2,n_3)
 =\frac{w_aw_bw_cw_d}{V^2 Z_G^3}
   \omega_J(n_1)\omega_J(n_2)\omega_J(n_3),
 \quad(\partial n_1,\partial n_2,\partial n_3)=(ab,\varnothing,cd).
 \tag{AMT1}
\]
All source weights at the four endpoints are positive. The definitions of \(T_{12},K_{13},D,E\) remain those of MC2, using the actual roles of \(n_1\), \(n_3\), and their ordered marks. Before conditioning, \(P(D)=\delta\) and \(P(E)=\varepsilon_T\).

The total in \(\mathcal N\) has odd degree exactly at the four geometric endpoints. Since
\(\partial(n_1+n_2+n_3)=a\mathbin\triangle b\mathbin\triangle c\mathbin\triangle d\),
all four physical marks must be distinct and must be those four endpoints. There are exactly 24 allowed ordered quadruples. Each has the same source factor
\[
 W_4=w_{\mathsf a}w_{\mathsf b}w_{\mathsf c}w_{\mathsf d}.
\]
Thus there are no missing diagonal marks within the event \(\mathcal N\), and no other source locations are possible there. Diagonal marks will instead pay its probability in the original unconditioned law.

## 2. All three pairings and all 24 directions

Write \(A=3^m\), \(B=2^m\), \(p=B/A\). The exhaustive rung classification in MC3–MC4 remains valid: a zero type has \(A\) allocations and leaves the rail colors unchanged; a nonzero type \(\{r,s\}\) has \(B\) allocations and switches each compatible incoming rail color between \(r,s\).

There are three unordered pairings, each with eight ordered quadruples: two choices of which pair belongs to \(n_1\), and two orders within each pair.

| Pairing of geometric endpoints | Representative \(n_1;n_3\) sources | Compatible allocation count per ordered quadruple |
|---|---|---|
| Vertical | \(\mathsf a\mathsf b;\mathsf c\mathsf d\) | \(\mathcal C_v=[(A+B)^L+(A-B)^L]/2\) |
| Diagonal | \(\mathsf a\mathsf d;\mathsf c\mathsf b\) | \(\mathcal C_d=[(A+B)^L-(A-B)^L]/2\) |
| Horizontal | \(\mathsf a\mathsf c;\mathsf b\mathsf d\) | \(\mathcal C_h=[(A+2B)^L-(A-B)^L]/3\) |

For the vertical representative, the rail color pair begins and ends at \((1,3)\); nonzero rungs have type \(\{1,3\}\) and their number is even. For the diagonal representative, it begins at \((1,3)\) and ends at \((3,1)\); that number is odd. These give the first two counts.

For the horizontal representative, the rail pair begins at \((1,1)\) and ends at \((3,3)\). Equal rail colors remain equal. A zero rung keeps their common color, with weight \(A\), and a nonzero rung changes it to either other color, with weight \(B\) for each choice. The complete three-state transfer matrix has diagonal \(A\) and off-diagonal \(B\). Its eigenvalues are \(A+2B\) on constants and \(A-B\) on the two-dimensional orthogonal space. Its \(L\)-step off-diagonal entry gives \(\mathcal C_h\).

Reversing either pair's order does not change a current boundary or its allocation count. Exchanging the two pairs is a bijection of allocation counts by exchanging color labels 1 and 3 while keeping the vacuum color 2. This establishes the counts for all 24 directions. It does **not** assert that the \(E\) event is invariant under an arbitrary exchange of \(n_1,n_3\).

For the eight **vertical** directions, the event probabilities do agree, for a separate reason. Within either ordered pair, its two sources lie in the same marked component: \(T_{12}\) contains both \(n_1\) sources, and \(K_{13}\) contains both \(n_3\) sources. The event that either \(n_1\) source lies in \(K_{13}\) is the same, because \(n_1\) already connects those sources. Thus the four within-pair orientations preserve both \(D,E\).

For the remaining exchange of the vertical source pairs, use the graph reflection
\[
 R(x,y,z)=(m-x,y,m-z).
\]
It exchanges the left and right rails, maps every square-chain rung to itself in reverse square order, and maps the geometric endpoints \(\mathsf a\leftrightarrow\mathsf c\), \(\mathsf b\leftrightarrow\mathsf d\). Apply it to each current without changing its color label. The \(n_1\) and \(n_3\) roles, the definitions of \(T_{12},K_{13}\), and both events commute with this map. The conditioned allocations have equal weights; the product \(W_4\) is also preserved. This is the required bijection for the other four vertical directions. It uses neither an unproved equality of conditional experiments nor an exchange of the observation roles.

## 3. Conditioning only on the total still has no vanishing modulus

Let \(d_{m,L},e_{m,L}\) be the exact vertical probabilities MC6. The preceding count and event argument gives
\[
 \begin{aligned}
 P(D\mid\mathcal N)&\le
 \frac{\mathcal C_v d_{m,L}+\mathcal C_d+\mathcal C_h}
      {\mathcal C_v+\mathcal C_d+\mathcal C_h},\\
 P(E\mid\mathcal N)&\ge
 \frac{\mathcal C_v e_{m,L}}
      {\mathcal C_v+\mathcal C_d+\mathcal C_h}.
 \end{aligned}
 \tag{AMT2}
\]
All eight vertical directions are retained in these terms. Only the trivial upper bound one for \(D\) and lower bound zero for \(E\) are used for the other 16 directions.

Take the same \(L=\lfloor1/(mp)\rfloor\) and let \(m\to\infty\). Then \(Lp\sim1/m\), and the displayed transfer counts show
\[
 \mathcal C_v/A^L\longrightarrow1,\qquad
 \mathcal C_d/A^L\longrightarrow0,\qquad
 \mathcal C_h/A^L\longrightarrow0.
\]
Together with MC7, this proves
\[
 P(D\mid\mathcal N)\longrightarrow0,\qquad
 \liminf P(E\mid\mathcal N)\ge1-e^{-1/2}>0.
 \tag{AMT3}
\]
In fact the second limit equals \(1-e^{-1/2}\), since the total mass of the other two pairings tends to zero. Thus the conditional obstruction is not repaired just by correctly averaging the marks at the same total current.

## 4. The same selected total is paid in the original law

The graph has exactly \(4mL\) rung edges. Each rail has \(3L\) vertices and \(3L-1\) edges. Therefore
\[
 n_E=|E(G)|=4mL+2(3L-1)=(4m+6)L-2.
\]
Each allocation in \(\mathcal N\) has weight \(J^{n_E}\). Summing the 24 ordered quadruples under AMT1 gives the exact original probability
\[
 P(\mathcal N)
 =\frac{8W_4}{V^2}\,
   \frac{J^{n_E}}{Z_G^3}
   (\mathcal C_v+\mathcal C_d+\mathcal C_h).
 \tag{AMT4}
\]

The original meeting probability \(\delta=P(D)\) contains the four disjoint events with all physical marks equal to one geometric endpoint \(x\). On that event both sourced boundaries are empty; the three independent current sums give \(Z_G^3\), and the marked \(K_{13}\) contains the retained root \(x=a\). Its probability is exactly \(w_x^4/V^2\), and \(D\) holds. Consequently
\[
 \delta\ge\frac{w_{\mathsf a}^4+w_{\mathsf b}^4+
                    w_{\mathsf c}^4+w_{\mathsf d}^4}{V^2}
 \ge\frac{4W_4}{V^2}.
 \tag{AMT5}
\]
The last step is the arithmetic-geometric mean inequality. The physical repeated marks used here belong to the original law; they are not legal marks under \(\mathcal N\), and no conditional lower bound is being asserted.

Restricting the vacuum partition to configurations with an even count on every individual edge gives \(Z_G\ge(\cosh J)^{n_E}\). For every real \(J>0\),
\[
 \cosh^2 J=1+\sinh^2 J\ge1+J^2\ge2J,\qquad \cosh J\ge1,
 \quad\text{so}\quad \frac{J}{\cosh^3J}\le\frac12.
\]
This uses the elementary \(\sinh J\ge J\), and involves no numerical estimate of \(\beta_c\). Furthermore
\[
 \mathcal C_v+\mathcal C_d+\mathcal C_h
 =(A+B)^L+\frac{(A+2B)^L-(A-B)^L}{3}
 \le\frac43(A+2B)^L.
\]
Substituting these bounds and AMT5 into AMT4 proves
\[
 \boxed{\quad
 P(\mathcal N)
 \le\frac{32}{3}\,\delta
 \left(\frac{3^m+2\cdot2^m}{2^{\,4m+6}}\right)^L.
 \quad}
 \tag{AMT6}
\]
Indeed the factor \(2\delta\) bounds \(8W_4/V^2\); the factor \(2^{-n_E}\) is \(4\cdot2^{-(4m+6)L}\); and the allocation count supplies \(4/3\).

The ratio in parentheses is at most
\[
 \frac{3^{m+1}}{2^{4m+6}}
 =\frac3{64}\left(\frac3{16}\right)^m<1.
\]
It follows in particular that
\(P(E\cap\mathcal N)\le P(\mathcal N)\)
is bounded by the same exponentially small multiple of the **unconditioned** \(\delta\). This estimate holds for every \(m,L\ge1\), every common \(J>0\), and every positive source \(w\); hence it applies when \(J\) is the critical lattice coupling.

## 5. Consequence and limits of the calculation

AMT3 and AMT6 are simultaneous exact conclusions from the same law. They rule out a uniform vanishing bound on each total-current conditional experiment, while exhibiting an original-weight payment for this particular family of unfavorable totals. In particular, this family cannot refute the desired averaged estimate merely by its conditional probabilities.

No estimate has been obtained here for the sum of \(E\) over all other total currents. The general unconditioned bound \(\varepsilon_T^2\le C\delta\), or any sufficient unconditioned vanishing modulus, remains open. No statement about the finiteness of an infinite three-current union, a positive native floor, or the original conformal-limit solution follows from this addendum.

## Provenance

The retained-profile agent derived this extension after MC v1 was frozen. Root required explicit treatment of all 24 source directions, the observation roles under rail reflection, the exact edge count, and the all-\(J\) partition bound. The only mathematical source is MC v1, blob \(\mathtt{75cfba0ecb2c26ff401a65a0776059bd0fbbf9ec}\), together with the original law and retained-root convention from frozen SPC, blob \(\mathtt{f757b0a7949629ea822967898bc2ccc7554be812}\). No new external source is invoked. All formulas above have been reconstructed and the complete text self-read by the author; no independent review of this addendum is yet claimed. Earlier frozen artifacts remain unchanged.
