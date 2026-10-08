# Independent review of the three-port ordering calibration

2026-10-08 UTC. Reviewer: root, not the author. **Verdict: PASS for MP1–MP10 as an exact finite obstruction to the stated pointwise routes.** The averaged inequality MP1 is not refuted; the manuscript explicitly computes a negative original-law variance difference.

## 1. Frozen objects and independent work

Root read the complete [main](multiport-order-calibration.md), [Fraction driver](../check/multiport_order_calibration.py) and [result](../check/multiport_order_calibration_result.json), recomputed the conditional weight tables directly from the seven edges, and reran an unchanged driver copy under uv Python in a separate scratch directory. The original result was not overwritten and the rerun result was byte-for-byte identical.

| Artifact | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| work/multiport-order-calibration.md | 8073 | 54880d77f30feea7a08d9189dba8bedbf53ea4792c9bbcd4071d1d73d9992346 | 96856e82921d0b2332ff08589916b858982b59b4 |
| check/multiport_order_calibration.py | 3825 | 6542accb3f4a1d7289293bf5615dd1ab039d0c3106a6c21b4a704e95b9c6dce3 | 743c1c50f1a54f473025e45be3c6d3511bbb5cd3 |
| check/multiport_order_calibration_result.json | 3002 | c178d0ecbf4f3e2e423e966870cbbdb7576d28363b2d2dbce982cca9ec25103b | 957c4d24feac08f872d9737d722fcc0d47ec45d7 |

The seven assertions concern one fixed graph's 32 spin states and eight boundary states. A separate root calculation from the four sign-reversal representatives checked every aggregate fraction without reusing the driver's spin-configuration loop. No exploratory floating optimization is a proof premise.

## 2. Physical law and the conditional obstruction

For each edge,
\[
e^{J_e\sigma_i\sigma_j}
=e^{-J_e}\bigl(e^{2J_e}\bigr)^{\mathbf1_{\{\sigma_i=\sigma_j\}}}.
\]
The removed product of \(e^{-J_e}\) is independent of all five spins. Thus the integer weights in MP2 retain the same original zero-field law, including its actual boundary marginal. All seven specified \(e^{2J_e}\) exceed one, so the graph is a legitimate finite two-body ferromagnet.

In the internal order \(++,+-,-+,--\), root independently obtained
\[
\begin{array}{c|c}
(U,V,W)& \text{four physical integer weights}\\ \hline
(+,+,+)&(6912,24,96,3)\\
(+,-,-)&(48,96,24,432)\\
(-,+,-)&(24,48,48,864)\\
(+,+,-)&(384,48,48,54).
\end{array}
\]
Global spin reversal supplies the other four boundary cases.

For the two configurations differing only at V, these weights give
\[
(m_X,m_Y,H,Y_B)(+,-,-)
=(-13/25,-19/25,3/5,247/625),
\]
\[
(m_X,m_Y,H,Y_B)(+,+,-)
=(55/89,55/89,57/89,3025/7921).
\]
Both magnetizations increase. The pair moment and their product have the opposite increments
\[
\Delta H=\frac{18}{445}>0,\qquad
\Delta Y_B=-\frac{65862}{4950625}<0,
\]
and
\[
|\Delta H|-|\Delta Y_B|
=\frac{134388}{4950625}>0.
\]
The common denominator conversion uses
\(4950625/445=11125\), so no sign is determined by rounding.

It follows that a universal monotone relationship between \(H\) and \(Y_B\), or a universal pointwise contraction of their single-boundary-spin differences, is false in the class of arbitrary finite pair ferromagnets. Centering by constants does not change either increment.

The conditional covariance at the two configurations is respectively
\(128/625\) and \(2048/7921\). Their ordering does not contradict BC: the covariance-minimum theorem compares each boundary to the all-positive boundary, not arbitrary pairs of mixed boundaries.

## 3. The original zero-field average has the opposite sign

The four partition weights are \(7035,600,984,534\), with one copy of each for its sign reversal. Their sum is \(18306\). Root used probabilities \(2Z_D/18306\) on the four representatives and their directly computed conditional moments. This independently gives
\[
E_\nu H=307/339,\qquad
E_\nu Y_B=12586011799/14503953975,
\]
\[
\operatorname{Var}_\nu H
=\frac{2774600672}{196673615901},
\]
\[
\operatorname{Var}_\nu Y_B
=\frac{339010654475469205131111392}
       {9000352949464637756047828125}.
\]
Subtracting produces exactly
\[
\operatorname{Var}_\nu H-\operatorname{Var}_\nu Y_B
=-\frac{70678970184160247271870464}
        {3000117649821545918682609375}<0.
\tag{RMP1}
\]
These are the actual zero-field boundary probabilities of the original graph. The pointwise reversal has positive probability, but the remaining boundary configurations compensate in the aggregate. Consequently MP1 is not disproved, and no averaged Dirichlet or variance comparison can be declared false just from the local edge.

The identity MP10 is direct:
\(H=c_0-d+Y_B\), with \(c_0\) deterministic. Expanding its variance gives
\[
\operatorname{Var}H-\operatorname{Var}Y_B
=\operatorname{Var}d-2\operatorname{Cov}(Y_B,d).
\]
A bound on the range of \(d\) does not by itself supply the displayed covariance term with the required coefficient.

## 4. Additional exact consequence: a mixed-pin induction also fails

The following consequence was separately noticed by even12 and recomputed by root. It uses no change to the frozen main and no new example.

Condition the same graph on \(U=+\) and \(W=-\), leaving V random under its true conditional boundary law. The two remaining weights are 600 and 534, so
\[
P(V=-\mid U+,W-)=100/189,\qquad
P(V=+\mid U+,W-)=89/189.
\]
For any function of this one bit, its variance is the product of these probabilities times its squared increment. Hence
\[
\begin{split}
&\operatorname{Var}(H\mid U+,W-)
-\operatorname{Var}(Y_B\mid U+,W-)\\
&\quad=\frac{100\cdot89}{189^2}
\left[\left(\frac{18}{445}\right)^2
-\left(\frac{65862}{4950625}\right)^2\right]\\
&\quad=\frac{84097024}{231317953125}>0.
\end{split}
\tag{RMP2}
\]
Thus an induction requiring the same variance comparison after every arbitrary pin pattern would have a false conditional premise. The original zero-field two-port proof uses spin-flip symmetry to make the conditional magnetizations linear with no constant term. Mixed pins need not preserve that structure. RMP2 does not contradict that proof, nor does it turn into a counterexample to the original unpinned inequality; RMP1 remains negative.

## 5. Scope and adoption

This is a self-contained finite calibration of a general-graph proof route. The specified graph contains triangular cycles, for example X–Y–U–X; it is not itself a nearest-neighbor subgraph of the bipartite cubic lattice. Its nonuniform couplings are not the original uniform critical coupling. The calculation therefore does not settle whether extra cubic-lattice structure could support a more restricted pointwise or averaged statement.

The two-port BC theorem, its arbitrary internal-graph extension and its general all-positive range bounds remain unchanged. The unrestricted original-boundary variance comparison, the nonlinear conditional-magnetization fourth-moment question and a positive critical even-channel deficit remain open.

The only conceptual input was the own BC setup, which root had already independently reviewed in full. The numerical rational values follow solely from the seven listed weights and finite sums. Source and failure boundaries are correctly stated in the main. All three frozen objects can be adopted with RMP1 and the explicitly conditional RMP2 as their limits.

