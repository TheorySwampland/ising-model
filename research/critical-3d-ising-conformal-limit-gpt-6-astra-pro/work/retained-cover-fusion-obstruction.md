# Retaining the environment does not give a termwise cover-fusion bound

Written 2026-10-07, unit **Ising 3.3.1**. Read checkpoint: [`89dfea4590614f873591fe4e6b86fdb3be9fc2f5`](https://github.com/TheorySwampland/ising-model/commit/89dfea4590614f873591fe4e6b86fdb3be9fc2f5). The original non-Gaussian conformal scaling-limit problem remains open.

**Result.** The sufficient local candidate `Lambda_U(H) <= 2 B_{4,w}(U)` in [native-fusion-obstruction.md, (12)](native-fusion-obstruction.md) is false even when all of its ambient partition ratios are retained. A three-vertex ferromagnetic path, with the only nonzero source at its center, has

\[
 \Lambda_H(H)=\frac{49}{144}
 >2B_{4,w}(H)=\frac{32}{144}.
\]

Every quantity below is calculated from the original full integer-current law. In this example the global probabilities are `A_w=delta_w=1`, so the proposed global inequality `A_w <= 2 delta_w` holds. The negative contributions from smaller cover unions exactly compensate the positive full-union contribution. Strictly positive source perturbations preserve the local failure. Independent copies also place the same failure in an arbitrarily small global-defect regime.

This note supersedes the open status of that **local sufficient candidate**. The exact identities and earlier counterexamples in the preceding note remain valid. The general source-averaged global inequality remains open here. No current simulation, multiplicity cutoff, graph enumeration, or numerical search is used. Versioned inputs are recorded in [the source record](../input/sources/retained-cover-fusion-obstruction.json); see also the [independent written review](review-retained-cover-fusion-obstruction.md).

## 1. The retained local quantity and the global target

Use a finite free zero-field ferromagnetic Ising graph `H`, finite nonnegative edge couplings, and a nonnegative nonzero source `w`. On each induced graph retain the original surviving couplings and restrict the same source. Let

\[
 V=E_HM_w^2,\qquad
 D=3V^2-E_HM_w^4,\qquad
 \delta_w=\frac{D}{2V^2},\qquad
 M_w=\sum_{x\in H}w_x\sigma_x.
 \tag{RC1}
\]

For an induced set `S`, write

\[
 Z_0(S)=\sum_{\partial n=\varnothing}\omega_S(n),\qquad
 W(S)=Z_0(S)^2,\qquad W(\varnothing)=1.
 \tag{RC2}
\]

The current weights are `omega_S(n)=product_e K_e^{n_e}/n_e!`. In particular the hyperbolic edge factors are part of `Z_0` and `W`.

Let `B_{2,w}(S)` be the intrinsic connected-spanning weight on `S` of two currents with source sets `ab` and empty, summed over **ordered** endpoint marks with weight `w_a w_b`. Let `B_{4,w}(S)` be the intrinsic connected-spanning weight of two currents with source sets `ab` and `cd`, summed over four ordered marks with weight `w_a w_b w_c w_d`. The source sets reduce by symmetric difference, while repeated marks remain vertices of the recorded component. A singleton is connected. Thus `B_2({x})=w_x^2` and `B_4({x})=w_x^4`. Both activities vanish on the empty set.

These are precisely the activities in [native-fusion-obstruction.md, (4)](native-fusion-obstruction.md); below write `B_2,B_4` for short. The full sourced-plus-vacuum marked-component law `Q_w` and the retained cover quantity are

\[
 Q_w(C=S)=\frac{B_2(S)W(H\setminus S)}{VW(H)},
 \tag{RC3}
\]

\[
 \Lambda_U(H)=
 \sum_{\substack{S,T\subseteq U\\S\cup T=U\\S\cap T\ne\varnothing}}
 B_2(S)B_2(T)
 \frac{W(H\setminus S)W(H\setminus T)}
 {W(H)W(H\setminus U)}.
 \tag{RC4}
\]

All covers are ordered. Set `A_w=P_{Q_w tensor Q_w}(C_1 cap C_2 != empty)`. The complete-component identities give

\[
 V^2A_w=\frac1{W(H)}\sum_{U\ne\varnothing}
                 W(H\setminus U)\Lambda_U(H),
 \qquad
 D=\frac2{W(H)}\sum_{U\ne\varnothing}
                 W(H\setminus U)B_4(U).
 \tag{RC5}
\]

Consequently the global assertion is exactly

\[
 A_w\le2\delta_w
 \quad\Longleftrightarrow\quad
 \sum_{U\ne\varnothing}W(H\setminus U)
       [\Lambda_U(H)-2B_4(U)]\le0.
 \tag{RC6}
\]

It would be sufficient to make every summand nonpositive. That stronger step is what the following example refutes.

## 2. A three-vertex original-current calculation

Take the path `ell--o--r` with center `o`. Both edges have coupling `K` satisfying

\[
 t=\tanh K=\frac12,\qquad
 a=\sinh^2K=\frac13,\qquad
 \cosh^2K=1+a=\frac43.
 \tag{RC7}
\]

Set `w_o=1` and `w_ell=w_r=0`, and let `H={ell,o,r}`. All nonzero endpoint terms have every formal mark at `o`. Thus both currents in either activity have empty parity boundary. The center still belongs to the marked component.

An empty-source current on a finite tree has even count on every edge. This follows by removing leaves, or by parity across each edge cut. The even counts on different edges are independent in their unnormalized product weight. For two such currents on one edge, the total weight with both counts zero is `1`, and the weight with positive union support is exactly

\[
 \left(\sum_{j\ {\rm even}}\frac{K^j}{j!}\right)^2-1
 =\cosh^2K-1=a.
 \tag{RC8}
\]

This sums every even multiplicity. Present even-even edges have not been identified with absent edges.

For a set `S` containing `o` and `j` of its leaves, connected spanning support requires every one of its `j` induced edges to be present. It follows directly that

\[
 B_2(S)=B_4(S)=a^j,
 \qquad W(S)=(1+a)^j.
 \tag{RC9}
\]

If `o` is absent then both activities are zero, since every source weight there is zero. Whenever an activity is nonzero, `H setminus S` contains only isolated leaves, so

\[
 W(H\setminus S)=1,
 \qquad W(H)=(1+a)^2=\frac{16}{9}.
 \tag{RC10}
\]

The value one in (RC10) is an exact vacuum partition on an edgeless graph. It does not follow just from saying that the exterior is sourceless.

## 3. Failure with the actual ambient ratio

Take `U=H` in (RC4). Each nonzero `S,T` contains `o`, so they always intersect there. For each leaf, the cover has three possibilities: it belongs only to `S`, only to `T`, or to both. Their contributions to `B_2(S)B_2(T)` are `a,a,a^2`, respectively. The two leaves therefore give

\[
 \sum_{\substack{S\cup T=H\\S\cap T\ne\varnothing}}
 B_2(S)B_2(T)=(2a+a^2)^2.
\]

There are nine nonzero ordered covers. Equations (RC4) and (RC10), retaining the ambient denominator `W(H)`, give

\[
 \Lambda_H(H)=\frac{(2a+a^2)^2}{(1+a)^2}
 =\frac{49}{144},\qquad
 B_4(H)=a^2=\frac19.
\]

Hence

\[
 \boxed{\Lambda_H(H)-2B_4(H)=\frac{17}{144}>0.}
 \tag{RC11}
\]

No upper estimate for the partition ratio has been inserted. The ratio for every contributing full cover is its actual value `1/W(H)=9/16`.

A direct probabilistic reading gives the same calculation. Under `Q_w`, the two currents are independent vacua, with marked root `o`. Each leaf is included independently with probability

\[
 q=\frac{a}{1+a}=t^2=\frac14.
\]

One component covers all of `H` with probability `q^2=1/16`. For two independent components, each leaf belongs to their union with probability `2q-q^2=7/16`, independently of the other leaf. Their union covers `H` with probability `49/256`. Their ratio is

\[
 \frac{\Lambda_H(H)}{B_4(H)}
 =\frac{49/256}{1/16}=\frac{49}{16}>2.
\]

Multiplication by the original `W(H)=16/9` recovers the two masses in (RC11). This is the same actual-current experiment, evaluated through its exact tree edge factorization.

## 4. Every cover union and the compensating global sum

All nonzero cover unions contain `o`. The complete table is as follows. The values in the last three columns are for each individual union in the indicated row.

| Union `U` | Number of such unions | `W(H setminus U)` | `B_4(U)` | `Lambda_U(H)` | `Lambda_U(H)-2 B_4(U)` |
| --- | ---: | ---: | ---: | ---: | ---: |
| `{o}` | 1 | 1 | `1` | `9/16` | `-23/16` |
| `{o,ell}` or `{o,r}` | 2 | 1 | `1/3` | `7/16` | `-11/48` |
| `H` | 1 | 1 | `1/9` | `49/144` | `17/144` |
| `{ell}` or `{r}` | 2 | `4/3` | `0` | `0` | `0` |
| `{ell,r}` | 1 | 1 | `0` | `0` | `0` |

For a center-plus-one-leaf union, the three nonzero covers contribute `a+a+a^2=7/9` before division by `W(H)`. For the singleton union, the only cover is the singleton twice. Thus this table follows directly from (RC4), without using the global inequality to reconstruct any entry.

In particular,

\[
 \sum_{U\ne\varnothing}W(H\setminus U)\Lambda_U(H)
 =\frac9{16}+2\frac7{16}+\frac{49}{144}
 =\frac{16}{9},
\]

\[
 \sum_{U\ne\varnothing}W(H\setminus U)B_4(U)
 =1+\frac23+\frac19=\frac{16}{9},
\]

and therefore

\[
 \boxed{
 \sum_{U\ne\varnothing}W(H\setminus U)
 [\Lambda_U(H)-2B_4(U)]
 =-\frac{16}{9}<0.}
 \tag{RC12}
\]

The same global result is immediate from the physical laws. Here `M_w=sigma_o`, so `V=1`, `E M_w^4=1`, `D=2`, and `delta_w=1`. Every `Q_w` component contains `o`, hence two independent components intersect surely and `A_w=1`. The full component law is

\[
 Q_w(\{o\})=\frac9{16},\qquad
 Q_w(\{o,\ell\})=Q_w(\{o,r\})=\frac3{16},\qquad
 Q_w(H)=\frac1{16}.
 \tag{RC13}
\]

Deleting any such component removes the only nonzero source, so the induced variance loss is also identically one. Equations (RC5)--(RC6) agree exactly with these direct calculations. In particular `A_w <= 2 delta_w` is strict in this example, and `delta_w <= A_w` is an equality.

## 5. Positive sources and the small-defect regime

The zero weights at the leaves are permitted by the original candidate. They are also unnecessary for the existence of a counterexample with all source entries positive. Keep this graph and its finite couplings fixed and put

\[
 w_o=1,\qquad w_\ell=w_r=\varepsilon.
\]

Every `B_2(S)` is a quadratic polynomial in the source weights, every `B_4(S)` is quartic, and all factors `W` are fixed positive numbers. Thus `Lambda_H(H)-2B_4(H)` is continuous in `epsilon`. Its value at zero is `17/144`, so it remains positive for all sufficiently small positive `epsilon`. This proves existence of strictly positive-source counterexamples. No numerical value for the perturbation threshold is claimed.

The one-center example has `delta_w=1`, where the global factor-two assertion is trivial. The local obstruction is not restricted to that global-defect regime. Take a disjoint union of `m` copies of the same three-vertex graph and put unit source at each center. The centers' spins are independent symmetric signs. Therefore

\[
 V=m,\qquad D=2m,\qquad\delta_w=\frac1m.
\]

The endpoint mixture chooses one center uniformly; its marked component stays in that center's graph. Two independently sampled components intersect exactly when they choose the same copy. Thus

\[
 \boxed{A_w=\delta_w=\frac1m.}
 \tag{RC14}
\]

Let `U` be the entire first copy. For every contributing cover of `U`, the other `m-1` copies give identical factors to both exterior partitions. They cancel exactly in (RC4):

\[
 \frac{W(H\setminus S)W(H\setminus T)}
 {W(H)W(H\setminus U)}
 =\frac{(16/9)^{2m-2}}{(16/9)^m(16/9)^{m-1}}
 =\frac9{16}.
\]

Consequently (RC11) is unchanged for this `U`, even as the global defect in (RC14) becomes arbitrarily small. A proposed proof cannot rescue the termwise inequality merely by first restricting to `delta_w < 1/2`.

If connectedness and strictly positive source entries are additionally desired, fix `m >= 3`, connect the copies in a chain by new edges, and start those new couplings at zero. All quantities in (RC1)--(RC6) are continuous in finite couplings and source weights; their denominators remain positive. Give the new edges sufficiently small positive couplings and the leaves sufficiently small positive weights. The strict local gap persists, as does `delta_w < 1/2`. This is only a finite-model continuity consequence. No homogeneous critical-lattice example is asserted.

## 6. Consequence for the surviving research interface

The earlier four-vertex example in [native-fusion-obstruction.md, (24)](native-fusion-obstruction.md) rejects the stronger intrinsic cover sum obtained after replacing the ambient ratios. The present three-vertex example rejects the retained-ratio **termwise** candidate itself. Its proof is compatible with the established [same-positive-source forest theorem, (18)](source-averaged-current-transfer.md): all the graphs in the direct calculation are forests, and their global comparison remains valid.

The exact weighted-sum formulation (RC6) survives. So does the alternative correction identity from [source-averaged-current-transfer.md, (8)--(10)](source-averaged-current-transfer.md):

\[
 \delta_w=A_w-\mathcal C_w,\qquad
 \mathcal C_w=
 E_{Q_w\otimes Q_w}
 \left[\mathbf1_{\{C_1\cap C_2=\varnothing\}}
 \left(
 \frac{W(H)W(H\setminus(C_1\cup C_2))}
 {W(H\setminus C_1)W(H\setminus C_2)}-1
 \right)\right]\ge0.
 \tag{RC15}
\]

The unresolved global target is `mathcal C_w <= delta_w`, or equivalently (RC6). Any proof by these activities must permit compensation between different unions, use a different regrouping, or add hypotheses that actually exclude the counterexample. Retaining the environment is necessary in several proposed bounds, but retaining it alone does not make each union contribution have the desired sign.

The inputs read at the checkpoint in the header were this unit's `work/native-fusion-obstruction.md`, Git blob `8f0bc64c468602890108eb3fdd737efedeb43df5`, and `work/source-averaged-current-transfer.md`, Git blob `edbc0fe9b40466c788cbda2c66021c358ae8aa7a`. Their definitions and exact factorizations were checked before the present calculation. The new values were then derived directly by summing the even-current edge weights, including the repeated-source marks. The two earlier files remain unchanged.

The three-vertex calculation and all its source normalizers were independently reconstructed by the research coordinator and a second reviewer. The full written table and continuity consequences are to be checked in the accompanying final-file review. This note proves a failed sufficient mechanism; it does not refute the global transfer conjecture or supply the original model's missing non-Gaussian amplitude.
