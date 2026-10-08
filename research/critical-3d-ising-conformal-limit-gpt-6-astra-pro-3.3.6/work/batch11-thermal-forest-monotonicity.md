# Fourth-Ursell response on forests and on bridge edges

Unit: Ising 3.3.6. Batch 11. Developer: thermal contributor. Status: complete development; independent review pending. All batch 10 and earlier files remain frozen.

This manuscript proves the missing fourth-Ursell derivative sign at every finite zero-field ferromagnetic forest, in every nonnegative pair-coupling direction. The direction may add edges absent from the forest. It also proves the sign for an existing bridge edge in an otherwise arbitrary finite ferromagnetic graph. These are exact restricted results about the normalized physical derivative. They do not adopt the disputed general monotonicity proof, and they do not establish the sign on the homogeneous critical cubic lattice.

## 1. Statement and exact meaning of an inserted edge

Let the strictly positive couplings of a finite zero-field Ising model form a forest. For any two distinct physical sites x,y, including a nonedge of that forest, define

\[
\partial_{xy}U_4(J)
=\left.\frac{d}{d\lambda}U_{4,\lambda}(J)\right|_{\lambda=0},
\qquad
d\mu_\lambda=
\frac{e^{\lambda\sigma_x\sigma_y}}
{\langle e^{\lambda\sigma_x\sigma_y}\rangle}\,d\mu.
\tag{FM1}
\]

Here J denotes an ordered four-position observation list, with the usual formal multiplicities. The baseline model, rather than the perturbed model at positive lambda, is assumed to be a forest.

**Forest theorem.** For every such model, source pair and observation list,

\[
\boxed{\partial_{xy}U_4(J)\le0.}
\tag{FM2}
\]

Consequently, for every nonnegative source \(X=\sum_xw_x\sigma_x\),

\[
\boxed{
D_XU_4(J)
=\sum_{x<y}2w_xw_y\partial_{xy}U_4(J)\le0.
}
\tag{FM3}
\]

The diagonal terms of X squared are constants and are absent from this response. For a positive-coupling tree and four distinct observations, the derivative in (FM2) is strictly negative exactly when the unique x-to-y path shares at least one edge with the subtree spanned by those observations. A shared vertex alone does not suffice.

Unlike the previous [path calculation](batch10-positive-thermal-response.md), PT25, (FM2) permits arbitrary branches, arbitrary nonnegative sources, and an inserted pair that creates a cycle. The conclusion concerns the derivative at the forest. It does not allow iteration along a rank-one source flow after new cycles have appeared.

## 2. Tree moments from independent edge spins

First assume a connected tree T with finite strictly positive couplings. Set \(t_e=\tanh J_e\in(0,1)\). After a root is chosen, the map from spins to the root spin and edge products \(\eta_e=\sigma_{e^-}\sigma_{e^+}\) is a bijection. In zero field the root spin is fair, the edge products are independent, and \(E\eta_e=t_e\).

For an even formal list A, let \(E_A\) be the set of edges whose removal puts an odd number of A's positions on either side. The edge-spin representation gives

\[
G_A:=\left\langle\prod_{a\in A}\sigma_a\right\rangle
=\prod_{e\in E_A}t_e.
\tag{FM4}
\]

In particular, \(E_{xy}=P_{xy}\), the unique x-to-y path. Symmetric difference of formal insertions corresponds to symmetric difference of their odd-cut edge sets. Therefore, writing \(P=P_{xy}\) and

\[
\rho_A(P)=\prod_{e\in P\cap E_A}t_e^{-2},
\]

ordinary normalized differentiation gives the exact identity

\[
\partial_{xy}G_A
=G_{A\mathbin\triangle\{x,y\}}-G_AG_{xy}
=G_AG_{xy}\big(\rho_A(P)-1\big).
\tag{FM5}
\]

The notation in the first expression cancels repeated physical sites modulo two. The derivative is with respect to the physical coupling lambda in (FM1), with no derivative of a separately chosen source normalization. Formula (FM5) is valid whether xy is already an edge or is absent.

## 3. The four-observation subtree

Take four distinct observation sites. They can be relabelled a,b,c,d so that the paths \(Q_1=P_{ab}\) and \(Q_2=P_{cd}\) are edge-disjoint. There are vertices u,v, a possibly empty path C from u to v, and four possibly empty arms from u to a,b and from v to c,d, whose union is their minimal spanning subtree K. The arms and C have disjoint edge sets. Then \(Q_1\) consists of the first two arms and \(Q_2\) of the other two.

For completeness, the edges of K with a 2-versus-2 observation split form one path, possibly empty: two such cuts cannot branch, because three disjoint sides containing at least two observations would require six observations. Every edge between two such cuts has the same 2-versus-2 split. Take this path as C and its endpoints as u,v. If it is empty, the four arms meet at one vertex, so u=v. Observation sites at a branching vertex are represented by zero-length arms. This covers collinear observations and all degeneracies of the four-site tree geometry.

Put

\[
H=G_{abcd}=\prod_{e\in Q_1\cup Q_2}t_e,
\qquad
c=\prod_{e\in C}t_e,
\qquad c=1\text{ if C is empty}.
\]

The three products of pair correlations are

\[
G_{ab}G_{cd}=H,
\qquad
G_{ac}G_{bd}=G_{ad}G_{bc}=Hc^2.
\]

Thus the physical fourth cumulant is exactly

\[
\boxed{U_4(a,b,c,d)=-2Hc^2.}
\tag{FM6}
\]

Equation (FM6) alone proves monotonicity along existing tree edges. For an absent inserted edge, its derivative cannot be obtained by differentiating this tree monomial at positive lambda; the perturbed law has a cycle. The next section instead differentiates the original moments using (FM5).

## 4. Arbitrary inserted pairs: the normalized cancellation

Fix the insertion path P and define

\[
A=\rho_{ab}(P),\qquad B=\rho_{cd}(P),\qquad
r_{pq}=\rho_{pq}(P).
\]

Here A and B are temporary scalar path ratios, not the observation budget used later. Because \(Q_1,Q_2\) are edge-disjoint, \(\rho_{abcd}=AB\). Apply (FM5) separately to the four-spin moment and to each factor in each pair product. This yields

\[
\boxed{
\frac{\partial_{xy}U_4(a,b,c,d)}{G_{xy}}
=H(A-1)(B-1)
-Hc^2\big(r_{ac}+r_{ad}+r_{bc}+r_{bd}-4\big).
}
\tag{FM7}
\]

Every ratio is at least one. If A=1 or B=1, the first term vanishes, so (FM7) is nonpositive.

If A>1 and B>1, the path P meets an edge of both \(Q_1\) and \(Q_2\). It therefore traverses all of C. Its intersection with \(Q_1\) lies in just one of the two arms at u: using both arms and also proceeding toward \(Q_2\) would require three incident path branches at u. The same assertion holds for \(Q_2\). After swapping a with b and c with d if needed, these are the a and c arms. Hence

\[
\{r_{ac},r_{ad},r_{bc},r_{bd}\}
=c^{-2}\{AB,A,B,1\}.
\tag{FM8}
\]

Substitution into (FM7) gives a second exact formula for this case:

\[
\boxed{
\partial_{xy}U_4(a,b,c,d)
=-2G_{xy}H\big(A+B-2c^2\big)\le0.
}
\tag{FM9}
\]

The only potentially positive term in (FM7) is therefore paid by crossing the entire central path. This is a normalized physical-moment cancellation; no stochastic monotonicity of a current law has been assumed.

These two cases also prove the strictness assertion. If P shares no edge with K, every ratio equals one and the derivative vanishes. If P shares an edge with K and A=1 or B=1, the four cross-pair paths cover K, so at least one of the cross ratios is strictly greater than one. If both A and B exceed one, the bracket in (FM9) is strictly positive. All factors outside these brackets are positive.

## 5. Repeated observations, zero edges and disconnected forests

For a repeated physical observation the exact list is

\[
-U_4(a,a,a,a)=2,\quad
-U_4(a,a,a,b)=2G_{ab},\quad
-U_4(a,a,b,b)=2G_{ab}^2,\quad
-U_4(a,a,b,c)=2G_{ab}G_{ac}.
\tag{FM10}
\]

Every two-point function is nondecreasing along a nonnegative inserted coupling by GKS. Thus (FM10) proves (FM2) for all repeated lists, as in the already reviewed [direct derivative argument](fourth-ursell-derivative-attempt.md), MA3–MA4. Coincidences of x or y with observations cause no problem in (FM5) or this argument.

For a disconnected forest, add auxiliary edges of coupling epsilon between its connected components to make one tree, and replace any designated zero tree couplings by epsilon. At every epsilon>0, (FM2) holds for every pair x,y on the resulting tree. Finite-spin moments and their coupling derivatives are continuous functions of all finite couplings, so epsilon tending to zero proves (FM2) on the original forest. This limiting argument uses no divisions by a zero t or a zero two-point function. The finite nonnegative sum in (FM3) then proves the source-direction statement.

## 6. Existing bridges in arbitrary ferromagnetic graphs

There is also a restricted result that does not require the baseline graph to be a forest. Suppose e=(v,w) is a bridge separating vertex sets L and R, with v in L and w in R. Let \(\mu_L,\mu_R\) be the independent zero-field Ising measures after that bridge is removed, and let \(t=\tanh J_e\). The joint density relative to their product is exactly

\[
1+t\sigma_v\sigma_w.
\tag{FM11}
\]

Indeed its normalization is one by the separate spin-flip symmetries. If an even observation list has even counts on both sides, its moment factors into the two internal moments. If it has odd counts on both sides, its moment is t times the moments with v and w inserted on the respective sides.

For a four-position list, the complete possible splits give

\[
\begin{array}{c|c}
\text{split across L and R}&U_4\\ \hline
4+0&U_4^L\\
3+1:\ a,b,c\in L,\ d\in R
&tG_{dw}^R U_4^L(a,b,c,v)\\
2+2:\ a,b\in L,\ c,d\in R
&-2t^2G_{av}^LG_{bv}^LG_{cw}^RG_{dw}^R.
\end{array}
\tag{FM12}
\]

The other splits exchange the two sides. These formulas follow by subtracting the three pair products from the corresponding four-spin moment. They permit repeated formal positions. The classical fourth-cumulant sign and nonnegative two-point functions make every line nonincreasing in t, hence in \(J_e\). Therefore

\[
\boxed{\partial_{J_e}U_4(J)\le0
\quad\text{for every existing bridge e, on an arbitrary finite ferromagnetic graph}.}
\tag{FM13}
\]

For a source supported on the two endpoints of that bridge, (FM13) proves its rank-one M4 assertion. Because the bridge remains a bridge as its own coupling increases, this particular monotonicity may be integrated along that one-edge perturbation. This is different from adding an arbitrary nonedge to a forest.

## 7. Consequences for the actual source tensor and scope

Use the original source, allocation, covariance normalization and notation of the [thermal decomposition](source-cumulant-thermal-decomposition.md), TD1–TD20. In particular

\[
R_J=\frac{u_JG_J}{C}D_XU_4(J),\quad
M_{ij}=u_i u_jG_{ij}^2,\quad 0\preceq M\preceq I,
\quad A_{\rm obs}=\sum_i u_i^2s_i^2.
\]

The symbol \(A_{\rm obs}\) in this section is the original budget A; it is unrelated to the temporary path ratio A in (FM7). Equations (FM2)–(FM3) imply, unconditionally on a forest,

\[
R_+=0,
\qquad
\boxed{\|L\|_{\rm HS}^2\le2304A_{\rm obs},
\qquad V_m''''(0)\le2496A_{\rm obs}.}
\tag{FM14}
\]

The numerical constants are the already reviewed TD18–TD19 implications, now supplied with the proved forest M4 premise and the previously independently verified classical S6 sign. They are not claimed as improved constants or as a new proof of S6. The same deductions apply to a two-site source on an existing bridge in an otherwise cyclic graph.

This settles the actual initial positive response on every finite forest, including all paths with arbitrary nonnegative source weights. It gives a precise zero test for any proposed universal upper: if that upper grows on a forest, the growth is not evidence of actual positive thermal response. The [separate all-root upper attempt](batch11-thermal-rooted-upper-attempt.md) uses this distinction.

The homogeneous full cubic critical model has cycles. Neither a covariance comparison nor an approximation argument has been proved which transports (FM2) from forests to that model. In particular, local tree appearance, conditional spanning-tree pictures and current backbones do not justify applying this theorem to the unconditioned critical response. Formula (FM14) is only an initial-time derivative bound; it does not establish a positive-time posterior estimate even on forests. No nonvanishing critical deficit, pure-power normalization, all-mesh limit, OS package or Möbius covariance follows.

## 8. Provenance and review boundary

The tree moment identity is derived here from its independent edge-spin parametrization. The new step relative to the unit's frozen material is (FM7)–(FM9), which handles an arbitrary inserted pair without assuming that the perturbed law remains a tree. The bridge formulas are independently derived from (FM11). No external general Ursell monotonicity theorem is used, and no global novelty claim is made for these restricted statements.

A targeted primary-source search found the already known Camia–Jiang–Newman general monotonicity paper and standard tree representations, but no additional proof was adopted. The existing auxiliary-proof issue is still recorded in [the frozen source audit](../msg/cjn-ursell-source-note.md); it does not refute the paper's unrefuted main claim. The only inherited inequalities used here are GKS, the fourth-cumulant sign, and the explicitly identified S6-to-TD implication for (FM14).

No graph sweep, numerical optimization or model scan is used. The proof is a complete analytic case split of the unique insertion path relative to the four-observation subtree. An independent review of this complete manuscript remains pending at the development freeze.
