# Independent review: source averaging and original-\(\delta\) payment

> 第82批采用记录（2026-10-08 UTC）：本份 AMT 完整独立非作者审稿新增一票；同一审者此前对 SPC、SC、MC 的阅读／审查不重复计票，后继结果不回填旧范围。下面冻结审稿逐字不变；[来源与范围](../input/total-current-obstruction-source-audit.md)。

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **/root/review_native_initial_cost**. Authors of AMT: **root and retained_profile_continuation**. I did not read or contribute to AMT before its author freeze. My previously completed SPC, SC and MC independent reviews do not make me an author of this addendum and do not create additional ancestral review votes.

**Decision: PASS AMT1–AMT6 and the stated finite conclusions, with no mandatory correction.** Correct averaging over the physical marks preserves the total-current conditional obstruction. The probability of this particular selected total is also paid by the displayed small multiple of the original unconditioned \(\delta\). These two statements are compatible; neither sums the excess event over other total currents.

## 1. Exact frozen objects and actual source reuse

The complete author main source-averaging-and-original-delta-payment.md was read: **10,662 B / 151 LF**, SHA-256 **37e66fcc712c35f082bf06e05864e884d12814e68f994df1c7e3c4999343fee6**, blob **20233433c0f8bfb160bb43e2b5a34c0b1197e6ff**. Its complete metadata was also read: **5,394 B / 100 LF**, SHA-256 **06b23d17cd6dfe6110686371b3fe4787bfdee5cc66dc0cc380251bba905f8cd2**, blob **7a2c60c65133ccbe79cf7e5d0fdede67cba54700**. All four identity fields match the exact returned contents. The author freeze is **16:33:00 UTC**; its historical statement that independent review was pending is preserved.

The direct frozen inputs are MC150, blob **75cfba0ecb2c26ff401a65a0776059bd0fbbf9ec**, and SPC242, blob **f757b0a7949629ea822967898bc2ccc7554be812**. I had already fully read and independently reviewed both before opening AMT. Their completed reviews are respectively **24920092c8ef6702c959789f7d0a10431fe95d68** and **4a642c6d982a94c5cf30faa54833abf392e3f85e**. Their exact retained identities and earlier reading scopes are used here without claiming a new full source-ancestry or primary-paper reading. The new pairing, event and payment steps below are independently reconstructed.

No new external primary, numerical enumeration, graph search, failed filesystem call or author-code execution was used. The reviewer used only the previously frozen own metadata helper. All author objects and earlier SPC/SC/MC objects remain unchanged; only this new review package is created as orphan blobs.

## 2. AMT1: the original source sum and exactly 24 marks

The original three-current law has source boundaries \(a\triangle b,\varnothing,c\triangle d\), current partition denominator \(V^2Z_G^3\), and endpoint coefficient \(w_aw_bw_cw_d\). Its normalization and original identities \(P(D)=\delta\), \(P(E)=\varepsilon_T\) are those checked in SPC/MC. They are not redefined after conditioning.

On \(\mathcal N=\{n_{1,e}+n_{2,e}+n_{3,e}=1\ \forall e\}\), the total parity is precisely the set of four degree-one geometric endpoints. A multiset of four physical marks has a four-point parity set only when all four marks are distinct and are those four points. Any repeat would leave at most two odd locations. Thus there are exactly \(4!=24\) possible ordered quadruples and no other source sites on this event.

Every such quadruple has the same source product
\[
 W_4=w_{\mathsf a}w_{\mathsf b}w_{\mathsf c}w_{\mathsf d}>0.
\]
Every compatible allocation also has the same current factor \(J^{n_E}\). Consequently, conditional on \(\mathcal N\), the mass of each ordered quadruple is proportional to its complete compatible allocation count, not to a separately substituted endpoint-pair law. The counts below are positive for all three pairings when \(m,L\ge1\), so all 24 directions are feasible.

There are three unordered pairings. Each gives eight ordered quadruples: choose which pair is assigned to current1, then order each of the two pairs. This is the source of the factor8 in the original probability, and the cancellation of that common factor in AMT2.

## 3. All sectors for the three pairings

Let \(A=3^m\), \(B=2^m\), \(p=B/A\). The complete local rung classification from MC is retained. A zero parity type has \(A\) assignments and leaves each rail color unchanged. A nonzero type \(\{r,s\}\) has \(B\) assignments and exchanges the incoming and outgoing rail colors within that pair. Both ports of the rung have the same parity type.

| Pairing | Representative current1/current3 boundaries | Initial and final rail states | Count per ordered quadruple |
|---|---|---|---|
| Vertical | \(\mathsf a\mathsf b;\mathsf c\mathsf d\) | \((1,3)\to(1,3)\) | \(\mathcal C_v=((A+B)^L+(A-B)^L)/2\) |
| Diagonal | \(\mathsf a\mathsf d;\mathsf c\mathsf b\) | \((1,3)\to(3,1)\) | \(\mathcal C_d=((A+B)^L-(A-B)^L)/2\) |
| Horizontal | \(\mathsf a\mathsf c;\mathsf b\mathsf d\) | \((1,1)\to(3,3)\) | \(\mathcal C_h=((A+2B)^L-(A-B)^L)/3\) |

For the first two rows, the two incoming rail colors remain distinct. Only type \(\{1,3\}\) can occur as a nonzero rung, and it switches both rails. The endpoint constraints select respectively an even or an odd number of such switches. Summing all allowed subsets and orientations gives the two binomial even/odd counts, with no omitted sector.

For the horizontal row, the two rail colors are equal and stay equal. A common color can remain unchanged with multiplicity \(A\), or change to either other common color with multiplicity \(B\). The exact transfer matrix is
\[
 M=(A-B)I+B\mathbf1\mathbf1^{\mathsf T}.
\]
Writing \(P=\mathbf1\mathbf1^{\mathsf T}/3\), one has \(M^L=(A+2B)^LP+(A-B)^L(I-P)\). Its \((1,3)\) entry is exactly \(\mathcal C_h\). In particular this row allows color2 rail stretches; importing the vertical two-state restriction into it would be incorrect.

Reversing the order within a pair changes neither its parity boundary nor its allocation count. Assigning the other pair to current1 has equal count by exchanging color labels1 and3, leaving vacuum color2 fixed. These are bijections of counts under the constant fixed-total weight. They establish all eight counts in each row, but by themselves do not establish invariance of \(E\) under an exchange of the two sourced-current roles.

## 4. Why all eight vertical directions have the same events

Within either physical source pair, both marks lie in the same marked component. The first current connects its two source vertices; its odd component is contained in \(T_{12}\). The third current connects its two marks, so choosing either as the root of \(K_{13}\) gives the same component.

Also, if either first-current source lies in \(K_{13}\), its other source lies there along a positive first-current path, since all those edges belong to \(n_1+n_3\). Thus switching \(a,b\) preserves \(D\), and switching either pair's order preserves the two sets and \(E\) pointwise. This handles the four within-pair orientations.

For exchanging the vertical source pairs, the required map is spatial, not an exchange of current labels:
\[
 R(x,y,z)=(m-x,y,m-z).
\]
It swaps the two rails and the geometric endpoints \(\mathsf a\leftrightarrow\mathsf c\), \(\mathsf b\leftrightarrow\mathsf d\). Within rung \(j\), it sends \(v_{j,k}\) to \(v_{j,m-k}\), \(x_{j,k}\) to \(y_{j,m-k+1}\), and \(y_{j,k}\) to \(x_{j,m-k+1}\). Hence it is an automorphism of the exact induced graph.

Apply this reflection to each current while keeping its label1,2,3. The current1 observation role, the vacuum role, and the current3 marked component are preserved. Both component definitions and both events commute with the spatial map. Each reflected allocation has the same conditioned weight, and the endpoint product \(W_4\) is preserved.

This last observation does not require the whole source function \(w\) to be reflection invariant: on the selected total, the four endpoint factors always occur once each, and the same original \(V\) is a common denominator. Thus the other four vertical assignments have the same \(d_{m,L},e_{m,L}\), even for nonuniform positive source weights. No arbitrary color-exchange invariance of \(E\) was assumed.

## 5. AMT2–AMT3: marks averaged at the same total

The conditional pairing masses are \(\mathcal C_v,\mathcal C_d,\mathcal C_h\), divided by their sum. All eight vertical directions have the just-verified event probabilities. Applying only \(0\le P(D\mid\cdot)\le1\) and \(P(E\mid\cdot)\ge0\) on the remaining directions gives exactly
\[
 P(D\mid\mathcal N)\le
 \frac{\mathcal C_vd_{m,L}+\mathcal C_d+\mathcal C_h}
      {\mathcal C_v+\mathcal C_d+\mathcal C_h},
 \qquad
 P(E\mid\mathcal N)\ge
 \frac{\mathcal C_ve_{m,L}}
      {\mathcal C_v+\mathcal C_d+\mathcal C_h}.
\]
The common factors8, \(W_4\), \(J^{n_E}\), \(V^{-2}\) and \(Z_G^{-3}\) cancel in these conditional ratios. No source direction is dropped.

For the MC sequence \(L=\lfloor1/(mp)\rfloor\), \(Lp\to0\) and \(Lp^2\to0\). Therefore \((1+p)^L,(1-p)^L,(1+2p)^L\) all tend to one. Dividing the three counts by \(A^L\) gives
\[
 \mathcal C_v/A^L\to1,\qquad
 \mathcal C_d/A^L\to0,\qquad
 \mathcal C_h/A^L\to0.
\]
Thus the vertical conditional pairing mass tends to one. MC supplies \(d_{m,L}\to0\), \(e_{m,L}\to1-e^{-1/2}\), and AMT2 proves AMT3. In fact the total \(E\)-probability has that same limit: its deviation from the vertical contribution is at most the total mass of the other pairings, which tends to zero.

This rules out a uniform vanishing modulus even after all marks have been correctly averaged at the fixed total. It still makes no assertion about the original probability of that total.

## 6. AMT4–AMT5: exact original probability and physical diagonals

There are \(4mL\) rung edges. Each full rail has \(3L\) vertices and \(3L-1\) edges, giving
\[
 n_E=(4m+6)L-2.
\]
Using the original unconditioned law and summing the eight directions per pairing yields
\[
 P(\mathcal N)=
 \frac{8W_4}{V^2}\frac{J^{n_E}}{Z_G^3}
       (\mathcal C_v+\mathcal C_d+\mathcal C_h).
\]
This is AMT4 with its actual \(V^2Z_G^3\), all directions and all compatible sectors. There is no extra correlation factor: the original current normalization already cancels those factors when the complete joint mass is written in this form.

For any one geometric endpoint \(x\), consider the unconditioned event \((a,b,c,d)=(x,x,x,x)\). Both sourced parity boundaries then cancel, so all three current sums are vacuum sums. Its exact probability is
\[
 \frac{w_x^4}{V^2Z_G^3}\,Z_G^3=\frac{w_x^4}{V^2}.
\]
The physical marked root is still \(x\), including an isolated root, so \(a=x\in K_{13}\) and \(D\) holds. The four such endpoint events are disjoint. Hence
\[
 \delta=P(D)\ge
 \frac{\sum_{x\in\{\mathsf a,\mathsf b,\mathsf c,\mathsf d\}}w_x^4}{V^2}
 \ge\frac{4W_4}{V^2}.
\]
The second inequality is AM–GM on the four fourth powers. These repeated-mark events occur in the original law and are excluded by \(\mathcal N\); the proof does not misapply them as a conditional meeting lower bound.

## 7. AMT6: the uniform all-\(J\) payment and its constant

All current configurations with an even count on every edge have empty boundary. Restricting the vacuum partition to this positive subcollection gives
\[
 Z_G\ge\prod_e\sum_{r\ge0}\frac{J^{2r}}{(2r)!}
       =(\cosh J)^{n_E}.
\]
This uses the vacuum integer-current convention; there is no missing spin-partition factor \(2^{|\mathcal V|}\).

For every \(J>0\), \(\sinh J\ge J\), and hence
\[
 \cosh^2J=1+\sinh^2J\ge1+J^2\ge2J,\qquad
 \cosh J\ge1.
\]
It follows that \(J/\cosh^3J\le1/2\), without a numerical value of the critical coupling. Therefore \(J^{n_E}/Z_G^3\le2^{-n_E}\).

The complete allocation sum obeys
\[
 \mathcal C_v+\mathcal C_d+\mathcal C_h
 =(A+B)^L+\frac{(A+2B)^L-(A-B)^L}{3}
 \le\frac43(A+2B)^L,
\]
since \(A>B>0\). In AMT4, the source prefactor is at most \(2\delta\), and
\(2^{-n_E}=4\,2^{-(4m+6)L}\). Multiplying the three constants \(2\), \(4\), \(4/3\) gives exactly
\[
 P(\mathcal N)\le
 \frac{32}{3}\delta
 \left(\frac{3^m+2\cdot2^m}{2^{4m+6}}\right)^L.
\]
No factor8 or2 is lost. Since \(3^m+2\cdot2^m\le3^{m+1}\), the ratio is at most
\[
 \frac3{64}\left(\frac3{16}\right)^m<1.
\]
This checks the announced small-multiple payment for every \(m,L\ge1\), every fixed finite \(J>0\), and every declared positive source, including \(J=\beta_c\). The same upper bound applies to \(P(E\cap\mathcal N)\).

## 8. Scope and adoption decision

AMT3 and AMT6 concern the same original experiment at different conditioning levels. The unfavorable conditional event has positive limiting probability given \(\mathcal N\), while \(\mathcal N\)'s original mass is bounded by an exponentially small multiple of the unconditioned meeting defect. There is no contradiction and no replacement of either law.

The addendum pays this one all-ones total on each rail graph. It gives no estimate for the contribution of \(E\) from all other totals, and no permission to sum the displayed factor over unspecified total-current families. The general original-law bound \(\varepsilon_T^2\le C\delta\), any sufficient averaged vanishing modulus, positive native recovery, and the original non-Gaussian conformal-limit problem remain open.

All six labeled formulas, the three pairings, all 24 mark directions, the role-preserving reflection, the exact original probability, the repeated-mark lower bound and the all-\(J\) scalar estimate have been verified. I support adoption of the unchanged AMT two-object author package with this independent review. No previous frozen proof or source-reading history is rewritten.
