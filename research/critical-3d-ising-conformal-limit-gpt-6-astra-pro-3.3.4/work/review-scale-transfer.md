# Independent review of four-point transport

Reviewer: even-fusion research branch. Date: 2026-10-07.

Reviewed artifact: [scale-transfer.md](scale-transfer.md), including Sections 1--6 and the added source-cluster lower bound in Section 3. The reviewer independently checked the indicated primary sources, reconstructed the parity argument, and used the separately written integer-weight spin enumerator in `check/even_fusion.py` for targeted finite examples. The author’s own checker was not used to produce the review values below.

## Verdict

The unnormalized Harnack inequality, its normalized factor, their sharpness, the cluster-deletion seed, and both counterexamples pass review. No correction to a displayed mathematical claim is required in the reviewed version. The distinction between an absolute fourth cumulant and its chosen two-point normalization is essential and is handled correctly. The results remain finite-graph statements with explicit losses; they do not prove a nonvanishing critical three-dimensional amplitude.

## 1. The current numerator and repeated marks

The source-current expression is
\[
 \frac{Q(a,b,c,d)}2
 =Z_0^{-2}\sum_{\partial n_1=a\triangle b\atop\partial n_2=c\triangle d}
 w(n_1)w(n_2)\,
 \mathbf1\{a,b,c,d\text{ lie in one union component}\}.
\]
Here \(Z_0\) is the sourceless current partition sum of the **unchanged graph**. It is not a source partition sum. This is why a source move can be compared without an extra normalization ratio.

The indicator refers to the list of marked insertion locations. Repeated marks cancel in the parity sets but still occur in the connectivity condition. This convention passes the direct checks
\[
 Q(a,a,c,d)=2G_{ac}G_{ad},\qquad
 Q(a,b,a,d)=2G_{ab}G_{ad},\qquad Q(a,a,a,a)=2.
\]
For example, with both pair source sets empty, the two distinct marked locations remain required to lie in one double-current component. Replacing that event by a vacuous event on the canceled source set would be wrong; the draft does not make that replacement.

If a source partition sum is zero, the probability normalization is undefined, while the unnormalized sum and \(Q\) still make sense. In a disconnected positive-coupling graph, a connected four-point cumulant with marked sites in more than one component is zero. The unnormalized proof and a continuity argument therefore handle zero two-point denominators correctly.

## 2. Edge aggregation and Harnack constant

Fix both currents off \(e=xy\). At each endpoint, the remaining source constraint determines the parity of the edge count. Changing one mark from \(x\) to \(y\) flips both endpoint source parities of the first current, so its prescribed edge parity flips. Compatibility off the endpoints is unchanged, and the second-current parity stays fixed.

If the edge is occupied, the old and new mark lists have the same all-connected indicator \(F\): the edge itself connects \(x\) to \(y\). If the edge is vacant, the applicable indicator \(F_0\) or \(F'_0\) is at most \(F\), without requiring the two vacant-edge indicators to agree.

With \(C=\cosh K\), \(S=\sinh K\), the doubly even connected weight is exactly
\[
 F_0+(C^2-1)F=F_0+S^2F.
\]
The other weights are \(SCF,SCF,S^2F\). Thus all four transitions in the draft are valid. The delicate transition from odd-even to even-even uses the positive even multiplicities:
\[
 F'_0+S^2F\ge S^2F=(\tanh K)SCF.
\]
It does not require retaining a particular occupied edge copy, and therefore avoids an uncontrolled factorial cost. It also remains valid when \(e\) is a graph bridge or when one of its endpoints coincides with another marked insertion. This proves the coefficient \(\tanh K\) in \(Q_{\rm new}\ge\tanh K\,Q_{\rm old}\).

The two-point comparison
\[
 \tanh K\,G_{xb}\le G_{yb}\le(\tanh K)^{-1}G_{xb}
\]
uses two-point GKS and \(G_{xy}\ge\tanh K\). Combining its upper side with the lower side for \(Q\) yields \((\tanh K)^2\) for the probability normalization. The source-pair denominator is unchanged only in its \(G_{cd}\) factor; forgetting the possible growth of \(G_{yb}\) would lose one necessary factor.

The leaf construction makes the absolute factor sharp. The ordered chain makes the normalized factor sharp with four distinct sources: for the six-vertex chain \(0,\ldots,5\) with \(t=1/3\), comparing marks \((0,2,4,5)\) and \((0,1,4,5)\) gives exactly
\[
 \frac{Q(0,1,4,5)}{Q(0,2,4,5)}=\frac13,
 \qquad
 \frac{p_{01|45}}{p_{02|45}}=\frac19.
\]

The path iteration and the tree equality are consistent. For a tree edge separating \(k\) marks from \(4-k\), the four-point exponent is \(\min(k,4-k)\). A median of the four marks attains those path multiplicities simultaneously, including repeated marks.

## 3. Source-cluster lower bound

The reviewer opened Aizenman--Duminil-Copin, arXiv:1912.07973v4, and checked Lemma A.1 and equation (A.10) directly. Taking its cluster source to be \(cd\), its second source set to be \(ab\), and its event to be avoidance of both \(a,b\), gives exactly
\[
 1-p_{ab|cd}
 =\mathbb E^{cd,\varnothing}\left[
 \mathbf1_{\{a,b\notin C\}}
 \frac{G_{ab}^{H\setminus C}}{G_{ab}^{H}}\right]
 \le\mathbb P^{cd,\varnothing}(a\notin C).
\]
The graph-deletion correlation ratio is at most one by GKS. Equation (A.10) then gives
\[
 \mathbb P^{cd,\varnothing}(a\in C)=\frac{G_{ac}G_{ad}}{G_{cd}},
\]
so \(Q\ge2G_{ab}G_{ac}G_{ad}\) is valid. No general stochastic domination between different source ensembles is needed or asserted.

The repetition reductions in the draft are correct. For instance, if \(b=c\), the claim becomes \(G_{bd}\ge G_{ba}G_{ad}\), which is two-point GKS; if all three noncentral labels coincide, the claim follows from \(G_{ab}^3\le G_{ab}\). The weighted sum uses Jensen in the probability weights \(w_x/\sum_yw_y\) and gives the stated bound
\[
 \frac{-\kappa_4(M)}{2V^2}
 \ge\frac{\sum_xw_xF_x^3}{V^2}
 \ge\frac{V}{(\sum_xw_x)^2}.
\]

### A further useful corollary

The seed also improves the dimension-free lower bound on the even-channel deficit. For
\[
 W_{ab;cd}=G_{ac}G_{bd}+G_{ad}G_{bc}>0,
 \qquad D_{ab;cd}=Q/W_{ab;cd},
\]
one has
\[
 \boxed{D_{ab;cd}\ge\max\{G_{ab}^{,2},G_{cd}^{,2}\}.} \tag{R1}
\]
Indeed, when \(G_{ab}>0\), GKS yields
\[
 G_{ab}G_{bd}\le G_{ad},\qquad
 G_{ab}G_{bc}\le G_{ac}.
\]
Consequently \(W_{ab;cd}\le2G_{ac}G_{ad}/G_{ab}\), while the seed gives \(Q\ge2G_{ab}G_{ac}G_{ad}\). Their ratio is at least \(G_{ab}^2\). If \(G_{ab}=0\), that part of the lower bound is trivial; exchanging pairs gives the other part. If \(W>0\) and \(G_{ab}>0\), the cross products divided by in this argument are positive, as follows from the same GKS comparisons.

This corollary is stronger than retaining a single Bernoulli path. If \(G(r)\) decays at large \(r\), it still supplies a vanishing lower bound at \(r=\varepsilon R\), and therefore does not close the mesoscopic step. The sharp two-edge theorem in [even-fusion.md](even-fusion.md) supplies a different complementary coefficient depending on the actual intra-pair bond couplings.

## 4. The two counterexamples

For the augmented chain, each central edge has even multiplicity in each relevant current, giving the support parameter \(p=t^2\). In the physical two-current experiment all \(L\) gap edges must open, producing \(p^L\). In two independent augmented experiments the left and right excursion lengths are independent truncated geometric variables. Summing
\[
 \mathbb P(A=L)+\sum_{a=0}^{L-1}\mathbb P(A=a)\mathbb P(B\ge L-a)
\]
gives \([1+L(1-p)]p^L\). The second-moment formula is also correct: for gap vertices \(j<k\), joint membership of both in the intersection has probability \(p^{L+k-j}\). This verifies the linear obstruction to a class-wide reverse comparison.

For the normalization counterexample, an independent exact spin enumeration reproduced:

| Model | \(Q=-u_4\) | \(p_{01|23}\) |
| --- | --- | --- |
| Four-leaf star, spoke parameter \(1/4\) | \(1/128\) | \(1\) |
| Same star plus pair edges of parameter \(3/4\) | \(1229312/20151121\) | \(38416/758641\) |

The limiting argument as both pair couplings tend to infinity is correct: each pair becomes a common spin coupled to the center by \(2K\), so its normalized physical connection probability tends to \(\tanh^4(2K)\). This agrees with increasing absolute Ursell magnitude and decreasing normalized magnitude.

The reviewer also checked Camia--Jiang--Newman, arXiv:2207.12247v2, Theorem 1: it is an absolute even-Ursell monotonicity statement allowing repeated insertions. It does not supply monotonicity of the ratio in the counterexample.

## 5. Targeted independent check record

The review computations used exact integer high-temperature weights and `fractions.Fraction`. They performed the following additional comparisons using the independently written even-fusion enumerator:

- The two star rows above, with exact agreement.
- The distinct-source chain ratio \(1/3\) for \(Q\) and \(1/9\) for \(p\).
- All 64 choices of \((b,c,d)\in\{0,1,2,3\}^3\) for a source move across the central bridge of a four-vertex chain with successive edge parameters \(2/5,1/3,3/7\); the absolute and every defined normalized comparison held exactly.
- A disconnected two-edge graph with marks \((0,2,1,3)\), for which the close-pair denominator is zero and \(Q=0\), confirming the need to leave \(p\) undefined while retaining the unnormalized identity.

These are targeted checks of delicate cases and the displayed counterexample values. The universal conclusions rest on the proofs, not on finite enumeration.

## Source checked

- M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, <https://arxiv.org/html/1912.07973v4>, Lemma A.1 and equation (A.10), accessed 2026-10-07. Only the general finite-current identities are used.
- F. Camia, J. Jiang and C. M. Newman, *Monotonicity of Ursell functions in the Ising model*, <https://arxiv.org/html/2207.12247v2>, Theorem 1, accessed 2026-10-07.

No other research unit was edited during this review.
