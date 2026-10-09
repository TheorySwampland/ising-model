# Independent review of the same-source forest overlap

Unit: Ising 3.3.9, batch 06. Date: 2026-10-09, Asia/Shanghai.
Reviewer: cluster_tensor. Author: vacuum_remainder.

## Verdict and object

**Pass for VR1--VR27 in their stated finite-graph scope.** The general cyclic-graph estimate VR28? is correctly left open. No mathematical, normalization, constant or scope correction is required.

The complete frozen [vacuum-remainder.md](../work/vacuum-remainder.md), including its source and failure boundary, was read before this verdict:

| Item | Frozen value |
|---|---|
| UTF-8 bytes | 24,710 |
| Literal LF | 627 |
| SHA-256 | b71b8459a1e2f7028923e7be186a34b8558a84ac6a5ba4eba5094de81ee64943 |
| Git blob SHA | 312368442b5a17f28a5d4bffe5090e8d60bc96e9 |

This reviewer did not coauthor or discuss the derivation with the author before the freeze. The root supplied the proposed conclusion and specific questions to examine; those were a review brief, not a proof. The author was asked to provide a frozen complete text before reading began. The derivations below were independently reconstructed from that text. The root's additional check of the forest algebra is not counted here as a second complete review.

## 1. Normalizer and component convention

The reviewed source law is exactly the previous original law:
\[
 \pi_w(a,b)=w_aw_bG_H(a,b)/V,\qquad
 (\partial n_1,\partial n_3)=(a\triangle b,\varnothing),
\]
with the physical mark retained when \(a=b\). A zero source partition contributes zero at the raw-sum level. No roots are sampled uniformly, and no magnetic or FK mass bias enters.

The definition \(D_w=-\kappa_4(M_w)/2\) gives
\(\delta_w=D_w/V^2=K_4(w)/2\). Thus the forest claim is
\[
 \delta_w\le I_w\le(1+t_*)\delta_w\le2\delta_w,
\]
not a comparison with an unnormalized fourth cumulant. The sources remain the same on both copies throughout the theorem.

For a component \(A\), fixing the full component in one source-plus-vacuum union forces every crossing count in both currents to zero. The internal connected-pair activity \(c_w(A)\) includes both source marks, their ordered weight, and the retained singleton convention. The two exterior currents are vacua, giving precisely
\[
 Q_w(K=A)=c_w(A)Z_{H\setminus A}^2/(VZ_H^2).
\]
The spin-current normalization \(Z_D=2^{-|D|}Z_D^{\rm spin}\) makes every isolated zero-field vertex contribute one. In particular \(c_w(\{a\})=w_a^2\), not zero.

The local predecessor normalization was additionally checked by reading deletion-geometry.md, Sections 1--2 through DG8 and its source paragraph, and current-overlap.md, Sections 1--3 through CO12. The old current-overlap review's verdict and frozen-object section were read for its already reviewed status. This is a targeted interface check, not a claim of rereading all three predecessor files or their entire primary ancestry.

## 2. The three general-graph measures

For ordered disjoint nonempty \(A,B\), let \(U=H\setminus(A\cup B)\). The raw source-averaged denominator for two sourced currents is \(V^2Z_H^2\): both source partitions in the mark probabilities cancel the normalizers of their respective sourced currents. Adding one or two independent vacua multiplies that denominator by \(Z_H\) or \(Z_H^2\).

The following exterior factors were checked separately:

| Experiment with disjoint components \(A,B\) | Exterior factor | Full denominator |
|---|---|---|
| Two sourced currents in their union | \(Z_U^2\) | \(V^2Z_H^2\) |
| Two sourced components sharing one vacuum | \(Z_{H\setminus A}Z_{H\setminus B}Z_U\) | \(V^2Z_H^3\) |
| Independent source-plus-vacuum pairs | \(Z_{H\setminus A}^2Z_{H\setminus B}^2\) | \(V^2Z_H^4\) |

Each row has the same internal factor \(c_w(A)c_w(B)\).

In the middle row, the sourced current rooted in \(A\) is a vacuum on \(H\setminus A\), and may pass through \(B\). Its constraint does not forbid passage through the other component because that component is defined using the second source and the shared vacuum. The analogous statement holds for the second current outside \(B\). The common vacuum has zero crossings at both components and is unrestricted only on \(U\). Treating all three exterior currents as vacua merely on \(U\) would be wrong; the frozen manuscript does not do that.

These factors give exactly
\[
 1-\delta_w=\sum\mu_w,\quad
 1-I_w^{\rm sh}=\sum\mu_wr,\quad
 1-I_w=\sum\mu_wr^2,
\]
with \(\mu_w\) and \(r\) as in VR6. The two-source connection identity is the ordinary source-averaged four-point switching identity. Retained coincident marks remain in the raw sums; a repeated pair still specifies a component rooted at that physical vertex.

The proof of \(0<r\le1\) was checked by independently scaling all edges incident to \(A\). At zero scale the relevant partition ratio is exactly one, including isolated vertices. For surviving edges, the derivative is a same-coupling GKS correlation difference between the full graph and the graph with \(B\) removed. Removed edges contribute a nonnegative full correlation. Hence
\[
 \log Z_H+\log Z_U-\log Z_{H\setminus A}
                         -\log Z_{H\setminus B}\ge0.
\]
This proof uses finite ferromagnetic spin GKS, not an FKG property of a sourced-current law.

Consequently VR9 follows from \(1-r\le1-r^2\le2(1-r)\). Cauchy--Schwarz under the positive measure of mass \(1-\delta_w\) gives
\[
 1-I_w\ge\frac{(1-I_w^{\rm sh})^2}{1-\delta_w},
\]
which has the stated direction after subtraction. The second formula in VR10 follows by putting \(I_w^{\rm sh}=\delta_w+R_w^{\rm sh}\). When \(\delta_w=1\), this measure has zero mass and all three hit probabilities are one; there is no division by zero.

The normalized \(\mu_w\), when defined, is the **two-sourced-current union component law conditioned on disjointness**. It is not the law of two independent \(Q_w\) components conditioned on being disjoint. This distinction and its role in the proposed cyclic-graph target are correct in the text.

## 3. Forest edge hit and Euler identity

On a forest, the independent bond-spin representation gives the unique-path product for \(G_H\) and the cavity responses \(A=a_{u\to v}\), \(B=a_{v\to u}\), \(F_u=A+tB\), \(F_v=B+tA\). This remains true with disconnected components and zero couplings, when the appropriate products vanish.

The probability in VR16 is that the **marked component contains both endpoints**, not the unrestricted probability that the union occupies an edge. The three raw contributions are:

* Both ordered marks on the \(u\)-side: the side component must first contain \(u\), whose source-averaged raw weight is \(A^2\); independently the two even edge currents occupy the edge with probability \(t^2\). Contribution \(t^2A^2\).
* Both marks on the \(v\)-side: contribution \(t^2B^2\).
* Opposite sides: the first current is odd on the cut edge and forces both endpoints into its marked component. Both mark orders have raw weight \(2tAB\).

Dividing by the same \(V\) proves VR16. Independence of edge counts after fixing their parities is valid specifically because a forest has a unique parity solution. At \(t=0\) every term vanishes. The diagonal mark sectors are part of the same-side sums and have not been dropped.

Every complete component is a connected vertex set of the underlying forest. An intersection of two such sets is connected when nonempty, since the unique path between any two of its vertices lies in both components. Therefore its **induced** edge set has one fewer edge than vertices when nonempty:
\[
 \mathbf 1_{\{K\cap K'\ne\varnothing\}}
 =|K\cap K'|-|E(H[K\cap K'])|.
\]
The singleton case gives one, the empty case zero, and components in different forest components have empty intersection. Independence of the two identical laws now squares the one-vertex and one-edge hit probabilities, proving VR17. No Euler identity for a disconnected or cyclic intersection is used.

## 4. Fourth-order response and polynomial coefficient

The cavity derivation uses the genuine source field \(hw_x\). Expanding the exact recursion gives
\[
 \operatorname{atanh}(t\tanh x)
 =tx-t(1-t^2)x^3/3+O(x^5).
\]
For \(B(h)=ha-h^3c/3+O(h^5)\), this yields precisely VR18. The full magnetization at \(x\) is
\[
 E_h\sigma_x=hF_x-\frac{h^3}{3}(F_x^3+c_x)+O(h^5).
\]
Since \(\sum_xw_xE_h\sigma_x=\partial_h\log L(h)\), its third derivative at zero is \(\kappa_4(M_w)\), giving the coefficient \(-2\sum_xw_x(F_x^3+c_x)\), as in VR19.

Each oriented edge's cubic term travels once along each unique forward path. Summing its transported coefficient against the source on the receiving side gives the opposite cavity response. Thus
\[
 \sum_xw_xc_x=
 \sum_{u\to v}t_{uv}(1-t_{uv}^2)
                        a_{u\to v}^3a_{v\to u}.
\]
Both orientations of an unoriented edge yield \(t(1-t^2)AB(A^2+B^2)\). This proves VR13, including internal positive sources and disconnected components. The derivative is evaluated exactly at zero; no finite-field lower bound is inferred from a Taylor truncation.

The edge polynomial in VR20 was expanded independently. In its first line, the coefficient of \(AB(A^2+B^2)\) before subtracting the square is \(t+3t^3\); in the square it is \(4t^3\). The difference is \(t(1-t^2)\). The coefficient of \(A^2B^2\) has difference \(6t^2-(4t^2+2t^4)=2t^2(1-t^2)\); the \(A^4,B^4\) terms cancel. Combining this with VR17 and VR13 proves VR14--VR15.

Finally
\[
 2t^2(1-t^2)A^2B^2
 \le t\,\{t(1-t^2)AB(A^2+B^2)\}
\]
is exactly \(2AB\le A^2+B^2\) after removing nonnegative factors. The nonnegative direct term \(\sum_xw_xF_x^3/V^2\) is the same \(J_w\) as the predecessor. This proves the stronger VR21 and hence the whole forest bound VR1. An edgeless forest has \(t_*=0\) and equality \(I_w=\delta_w\).

## 5. Direct adjacency factorization

The forest identity \(Z_D=\prod_{e\in E(H[D])}\cosh J_e\) was substituted into the general partition ratio. Internal edges of \(A,B,U\) and edges from \(A\) or \(B\) to \(U\) cancel. Only direct \(A\)-to-\(B\) edges remain in the denominator. Two disjoint connected sets in a forest have at most one such edge, proving VR22.

For a particular separating edge, the source pairs are on opposite sides, in either order. The raw side-root occupation weights are \(A^2\) and \(B^2\). Both even counts on the unused separating edge are zero with probability \(\operatorname{sech}^2J=1-t^2\). Thus the \(\mu_w\)-mass of this adjacency event is
\[
 2(1-t^2)A^2B^2/V^2.
\]
The factor \(1-r^2=t^2\) recovers VR15, and \(1-r=1-\operatorname{sech}J\) gives VR23. There is no double counting across adjacency edges because of the forest property. This is a valid second derivation within the author's proof, not an additional independent review vote.

## 6. Analytic calibration and subdivision

The dimer fourth moment was independently expanded:
\[
 EM^4=\alpha^4+\beta^4+6\alpha^2\beta^2+
                    4t\alpha\beta(\alpha^2+\beta^2).
\]
Together with the displayed variance it gives the exact \(D_w\) in Section 5. The three-vertex all-positive-source path also checks: with \(S=2t+t^2\), expansion gives \(EM^4=21+20S\), so \(D_w=3+8S+6S^2\). The raw edge-hit polynomial is \(2t+4t^2+2t^3+t^4\), obtained directly from VR16 with \(A=1\), \(B=1+t\). These computations agree with the forest formula. No numerical test was necessary.

Integrating a degree-two source-free path preserves the coarse source-spin law at effective parameter \(q=\prod_jt_j\). On each segment, the two cavity responses contain complementary products of the other path parameters. Thus
\[
 t_j^2 a_{u\to v}^2a_{v\to u}^2=q^2A_e^2B_e^2,
\]
which proves VR24 by summing the already proved forest remainder.

The lower bound in VR25 is \(1-\prod p_j\le\sum(1-p_j)\), and the upper bound is \(1-p_j\le-\log p_j\), with \(p_j=t_j^2\). Equal segments approach the upper endpoint. Hence subdivision can increase this geometric overlap while the complete source-spin marginal stays fixed, but by a bounded amount. The graph and its fine couplings do change; there is no assertion that this is an allowed operation on a fixed critical cubic box.

For the final dimer ratio, AM--GM gives
\[
 D_w\ge2\alpha^2\beta^2(1+4q+3q^2)
\]
when both terminal weights are positive. Dividing the exact raw remainder proves VR27. If one terminal weight is zero the remainder vanishes, as the text states.

## 7. Edge case and scope

The following cases were checked in the derivations, rather than excluded by a positive-denominator convention:

* Isolated vertices have \(Z=1\), retained diagonal source activity \(w_x^2\), and contribute \(w_x^4\) to the raw \(D_w\) and overlap numerator.
* Distinct connected components have zero cross correlation. The raw cumulant and independent-overlap numerators add, with the same overall \(V^2\) denominator.
* A cut edge with \(t=0\) has no occupation or cross-source contribution; the formulas remain literal.
* A side with zero source has zero cavity response and zero raw contribution, so no zero side variance is divided out.
* Coincident marks remain physical roots even when their parity source is empty.
* When \(\delta_w=1\), VR10 is replaced by the already stated zero-mass case.

The extension to a genuine cubic graph is explicitly not proved. Its intersections can be disconnected or cyclic; its current edge parities are not independently determined; and its cavity recursion is no longer the forest recursion. Deleting cycle edges would change both source-spin law and \(Q_w\), so neither ordinary GKS nor source-moment continuity supplies the missing comparison. The finite general identities VR8--VR10 remain available there, but VR28? is still an unpaid bound under its precise \(\mu_w\).

## 8. Source and verification boundary

This review independently reconstructed all new finite identities and inequalities in the frozen manuscript. It used the predecessor's already adopted finite switching identities with their exact source normalization. It did not reread the author's peer vacuum-seed manuscript or its ancestry, and did not adopt anything from the author's public search results. Those source records are background and are not proof premises of the forest theorem.

No mathematical program, current enumeration, old checker or simulation was run. All coefficient checks above are finite algebraic derivations. The frozen-object metadata was checked separately with uv-managed Python; metadata is not mathematical evidence.

The result gives a complete same-source reverse comparison on forests and an exact three-measure reduction on general finite graphs. It gives no original critical positive amplitude, pure-power normalization, complete field limit or conformal covariance. The root can adopt VR1--VR27 with these boundaries.
