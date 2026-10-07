# Independent review of the sharp ghost-crowding asymptotic

2026-10-07 UTC, batch 11. Reviewer: observation11, independently of the GA author. **Decision: PASS.** The complete [GA manuscript](ghost-crowding-asymptotics.md), including GA24a and the final \(t_j>0\) qualification, was read and its finite deductions independently reconstructed. No further mathematical correction is requested.

The reviewed main has **15,078 bytes**, 299 lines, SHA256 **5375691a833786ce4725b421d884c5941c61dcb972a68e637043ddb161af7804**, Git blob **b3d66f3bce2723627db491bdb8a89e1e6800f975**. The finite graph has zero field before its specified ghost experiment; the source is nonzero and nonnegative with arbitrary real coefficients, always restricted unchanged to induced remainders.

## 1. Source intake and scope of the adopted results

The current GG input was separately reviewed in [review-ghost-critical-geometry.md](review-ghost-critical-geometry.md). Its final mathematical object has 23,288 bytes, SHA256 77db68338157ccaba7ca9d1c090b46b0799e76b59814fa1873ee804209ce0305, Git blob 9e5ec48820dd6140f3dfc435b22e4e8b6488d24b. That review reconstructed the full two-leg Palm and sixth-order activity proofs, and independently repeated the exact finite checker. The current GA needs only those verified finite interfaces, not a limiting ghost law.

The old GI input has 25,438 bytes, SHA256 ac691bd59961d8eb22d6727a4a6a4a607073c69eba8d2169f653e42257bd2e86, Git blob 8a5a65b50d980cc717788342717e306dc9b0dcea, at the fixed batch main 047b2744f581ba861fe41424c559588792a20d72. Its positive activity and accepted-component definitions, complete exterior factors and the full endpoint-record convention in §6 were read directly. The record in GA24a is precisely this convention: crowding becomes a cemetery symbol; otherwise the two-leg components are uniformly ordered and their original ordered endpoint pairs are retained.

The primary [Camia–Jiang–Newman, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), was independently reopened. The read scope is its zero-field pair-interaction definition, Theorem 1 including repeated indices, the nonnegative real weighted-source statement and proof opening of Theorem 2, and §4's reduction/induction for repeated labels. The theorem used is \(\partial_{k_e}(-U_4)\ge0\) at zero field. No positive-field version, signed-source version or normalized-defect monotonicity is imported. This review does not reprove the paper's full graph-combinatorial theorem.

The [Newman–Wu weighted Lee–Yang and product input](https://arxiv.org/html/1708.08820v3), §1 and Proposition 13, was also reopened during the GG review. The absence of a Gaussian factor for a bounded finite source, and the sixth-order coefficient calculation, were independently justified there.

## 2. Sixth-order interface and the unnormalized deletion bound

With \(R=H\setminus K\), the verified GG identities are
\[
\kappa_6
=12V^3E_QJ^2+2V(D-E_QD_R),
\qquad E_QD_R=D\,E_{Q_4}(V_R/V),
\]
and
\[
\kappa_6=15V^3E_QJ^2+\frac{45}{2}A_3.
\]
The first identity alone implies
\(\kappa_6\ge2VD E_{Q_4}J\).
The bounded weighted Lee–Yang product gives
\[
D=12\sum_j b_j^2,\qquad
\kappa_6=240\sum_jb_j^3\le240(D/12)^{3/2},
\]
so \(E_{Q_4}J\le(10/\sqrt6)\sqrt\delta\), exactly GA9. The four-leg normalization is legitimate because
\(D\ge2\sum_xw_x^4>0\).
The ordinary two-leg Palm law cannot be substituted for \(Q_4\).

For a deterministic deleted set \(K\), first replace \(w\) by \(w1_R\). The source polynomial
\[
-\kappa_4\!\left(\sum_xw_x\sigma_x\right)
=\sum_{x_1,\ldots,x_4}w_{x_1}\cdots w_{x_4}[-U_4(x_1,\ldots,x_4)]
\]
has nonnegative coefficients, including repeated labels, so this cannot increase its value. Next decrease to zero every coupling incident to the removed block. The zero-field edge monotonicity applies term by term to the restricted positive source and again cannot increase the value. The resulting source-zero block is independent and its normalized partition cancels. What remains is the free induced graph on \(R\). Thus
\[
0\le D_R\le D_H
\]
holds pointwise. This is the precise input needed in GA12; it is stronger than merely an average contraction along a special deletion law.

The denominator \(V_R^2\) is not fixed under this operation. Consequently the proof does not imply \(\delta_R\le\delta_H\), and the retained normalized-defect counterexamples are unaffected. No conditioning on deleted spins was used, since that would create fields and would be a different statement.

## 3. Full partition-function ratio

For the bounded even finite source,
\[
\phi_A(h)=\prod_j(1+b_{A,j}h^2),\quad
V_A=2\sum_jb_{A,j},\quad D_A=12\sum_jb_{A,j}^2.
\]
On real \(h\), the two elementary logarithmic bounds apply term by term and give
\[
h^2V_A-\frac{h^4D_A}{12}
\le\log\phi_A(h)^2\le h^2V_A.
\]
The sums converge since \(\sum b_{A,j}<\infty\). The formula does not require a Taylor remainder whose strength shrinks with the graph.

Subtract the upper bound for \(H\) from the lower bound for \(R\), then apply \(D_R\le D_H\):
\[
\log R_h(K)\ge-h^2(V-V_R)-\frac{h^4D_H}{12}
=-tJ(K)-\frac{\delta t^2}{6}.
\]
GKS gives \(R_h(K)\le1\). Averaging the lower bound under \(Q_4\), followed by Jensen and GA9, proves
\[
e^{-c_6t\sqrt\delta-\delta t^2/6}
\le\theta_h=E_{Q_4}R_h\le1.
\]
The original \(D,V\) are used throughout, including when a remainder's normalized defect is large.

## 4. Campbell marking and every factorial moment

For a fixed four-leg component, complete-component factorization leaves the full field gas in its exterior. Its marked intensity is therefore
\[
E_h\sum_{K:\,4\ {\rm legs}}f(K)
=h^4A_2\,E_{Q_4}[f(K)R_h(K)].
\]
All exterior components, with any even leg count, have been summed. Thus
\(EC_4=b\theta_h\) with \(b=h^4D/6=\delta t^2/3\).

Direct differentiation of the Lee–Yang product independently gives
\[
hm(h)-h^2\chi(h)
=4h^4\sum_j\frac{b_j^2}{(1+b_jh^2)^2}
\le\frac{h^4D}{3}=2b.
\]
Together with the exact two-leg Palm identity, the left side is
\(E\sum_{r\ge2}rC_{2r}\).
Every crowded component contributes at least two to this sum. Hence
\(EC\le b\), with no independence premise.

The factorial induction in GA20 is valid with the original \(b\), for the following reason. Mark \(k-1\) ordered distinct crowded components, and sum all their allowed leg counts and internal activities. For any fixed such marked tuple \(\boldsymbol K\), write \(\nu_{k-1}(\boldsymbol K)\) for its exact marked intensity, whose exterior contains \(\phi_R(h)^2\). Marking one more component gives exactly
\[
E_H(C)_k
=\sum_{\boldsymbol K}\nu_{k-1}(\boldsymbol K)\,E_{h,R}C,
\qquad R=H\setminus\bigcup\boldsymbol K.
\]
The same field \(h\) and restricted original weights are used on \(R\). Its one-component estimate and pointwise deletion bound give
\(E_{h,R}C\le h^4D_R/6\le b\).
Tonelli now yields
\[
E_H(C)_k\le b\,E_H(C)_{k-1}\le b^k.
\]
Ordered marking accounts for the falling factorial; there is no extra \(k!\) or independence of component types. In particular, \(E(C_4)_2\le E(C)_2\le b^2\). The stated factorial tail and generating-function bounds follow directly.

## 5. Coefficient \(1/3\), all-strength error and rare-event structure

The elementary integer bound
\(1_{\{n\ge1\}}\ge n-(n)_2/2\)
applied to \(C_4\) gives
\[
P(C\ge1)\ge b\theta_h-b^2/2,
\]
and \(P(C\ge1)\le EC\le b\). Clipping the lower bound at zero yields GA22. With
\(x=c_6t\sqrt\delta+\delta t^2/6\),
\[
b-P(C\ge1)\le b(1-e^{-x})+b^2/2
\le \frac{10}{3\sqrt6}t^3\delta^{3/2}
    +\frac19t^4\delta^2.
\]
The two quartic error contributions are each \(\delta^2t^4/18\); their sum verifies the constant \(1/9\). Even when the lower bound before clipping is negative, this additive inequality remains valid.

For \(t>0\), division by \(b>0\) gives the relative error
\[
0\le1-\frac{P(C\ge1)}b
\le c_6t\sqrt\delta+\frac13\delta t^2.
\]
This proves GA24 under its stated \(t\sqrt\delta\to0\) condition, including growing \(t\) in that range. It does not describe the critical window \(t\asymp\delta^{-1/2}\).

For the shape transfer, \(R_hQ_4\) is a common subprobability of \(Q_4\) and \(R_hQ_4/\theta_h\), of mass \(\theta_h\). This proves the full four-leg Campbell-Palm total-variation estimate. It does not identify that law with an arbitrary selection made after merely conditioning on crowding.

Moreover,
\[
P(\text{a component has at least six legs})
\le\tfrac13E\sum_{r\ge3}rC_{2r}
\le\tfrac23b(1-\theta_h),
\quad
P(C\ge2)\le b^2/2.
\]
Since \(P(C\ge1)\sim b\), both exceptional events have conditional probability tending to zero in the stated regime. Thus the rare crowded record has exactly one four-leg component, with all other components carrying zero or two legs, with conditional probability \(1-o(1)\). No spatial size or nondegeneracy follows from this statement.

## 6. Independent reconstruction of GA24a

Take \(n\) independent equal-weight spins. Then \(V=n\), \(D=2n\), \(\delta=1/n\), and \(h^2=t/n\). At one site the two-current ghost partition is \(\cosh^2h\). Its zero-leg and two-leg coefficients are \(1\) and \(h^2\), so its crowded probability is \(h^4/3+O(h^6)\). Independence gives the event coefficient \(t^2/(3n)\), as claimed.

For the stronger record comparison, let \(S\) be the set of ordered lists of distinct sites. For each fixed distinct ordered list of length \(m\), the actual uncrowded record has probability
\[
\frac{h^{2m}}{m!\,\cosh^{2n}h}.
\]
The \(m!\) is precisely its uniform ordering factor. The marked Poisson law assigns the same list mass
\(e^{-t}h^{2m}/m!\).
Their ratio is the constant \(e^t/\cosh^{2n}h\ge1\), by the Gaussian pairing bound.

The Poisson law gives \(S\) total mass
\[
q_n(t)=e^{-t}\sum_{m=0}^n\frac{(n)_m}{m!}(t/n)^m
=e^{-t}(1+t/n)^n.
\]
The actual law has no repeated-site list, and the Poisson law has no cemetery mass. The signed difference is therefore negative exactly on the repeated-site Poisson lists. Its total negative mass is \(1-q_n(t)\), proving the exact TV identity. Expansion gives
\[
1-q_n(t)=\frac{t^2}{2n}+O_t(n^{-2}).
\]
Thus the original whole-record TV coefficient \(1/2\) cannot be uniformly replaced by \(1/3\), even though the crowded-event coefficient is \(1/3\). This assertion uses precisely the GI record convention; it does not introduce an unrecorded ghost-color statistic into one side of the comparison.

This is an exact analytic finite calibration. No additional mirror checker or numerical claim was needed.

## 7. Original-source limits and remaining gap

For fixed real \(N\), the prescribed Gaussian weights are in \(\ell^1\), so the magnetic statistic is bounded by a deterministic finite total mass, uniformly in outer boxes. Local free-state convergence followed by source-tail truncation passes its moments, MGF and fixed derivatives. Hence \(V_H,D_H,\delta_H\) and \(h_H=\sqrt{t/V_H}\) have the required fixed-\(N\) limits. The repeated-site terms ensure \(D_N>0\).

The finite probability inequalities are uniform in graph size and use only these deterministic parameters. They therefore pass directly to the liminf and limsup of finite-box crowded probabilities. They do not require convergence of a global infinite-component event. For the ratios in GA28, \(t_j>0\) has been explicitly retained, so the denominator is positive; one first takes the outer limit for each fixed \(N_j,t_j\), then lets \(j\to\infty\). No uniform enclosing-box scale is asserted.

All claimed finite conclusions pass. The exact \(1/3\) law is a calibration of the same original fourth deficit, with a controlled relative error when that deficit is small. It supplies no lower bound on its own event probability and therefore no positive lower bound for the critical deficit. The four-leg Palm shape is already normalized by \(D\). Its successful transfer does not recover an absolute unnormalized amplitude, exclude spatial collapse, fix a critical exponent, or establish the original non-Gaussian conformal limit.

