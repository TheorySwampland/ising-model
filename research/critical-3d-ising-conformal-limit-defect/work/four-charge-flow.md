# Four-charge flow and spatial response

Research date: 2026-10-08. A positive four-state flow representation identifies the entire undirected total-current law of the collision-conditioned Ising mixture. Its nonzero-residue source component is a smaller skeleton inside the current component. This distinction gives a spatial refinement of the positive bond response and an exponential bound for cycles carrying residue \(2\). All mixtures below use four nonnegative source weights with pairwise disjoint supports, so every positively weighted marked tuple has four distinct vertices. The four original critical source profiles and their normalization remain unchanged.

## Flow and component

First take a finite free graph with nonnegative Ising couplings \(J_e\), and four distinct marked vertices \(x_1,\ldots,x_4\). Orient its edges arbitrarily and put \(p=\sum_i\mathbf1_{x_i}\). Assign two nonnegative integers \(n_e^+,n_e^-\) to each edge, with weight
\[
\prod_e\frac{J_e^{n_e^++n_e^-}}{n_e^+!n_e^-!},
\qquad
\operatorname{div}(n^+-n^-)=-p\pmod4.
\tag{1}
\]
Every support component has total charge zero modulo four. Hence all four marks belong to one component, without a further connection conditioning in this flow law.

Whenever the charged normalizer is positive, there is an exact equality in distribution:
\[
\boxed{
\bigl(n_e^++n_e^-\bigr)_{e\in E}
\overset{\mathrm{law}}{=}
\bigl(n_{1,e}+n_{2,e}\bigr)_{e\in E}
\ \text{under the two pair currents conditioned on joining}.
}
\tag{2}
\]
It holds jointly with the endpoints after summing their original four independent nonnegative weights. The source tuple then has exactly the previously established collision-conditioned law proportional to \(\prod_iw_i(x_i)Q(\mathbf x)\), where \(Q=-U_4\). The proof counts labeled orientations and current colorings at each fixed total multiplicity; both counts are \(2^{M-|V|+c}\), with \(M\) the number of edge copies and \(c\) their number of components, including isolated vertices. The complete proof and normalization are in [four-charge-flow.md](../msg/four-charge-flow.md).

Put \(r_e=n_e^+-n_e^-\pmod4\), \(t_e=\tanh J_e\), and
\[
h(0)=0,\qquad h(1)=h(3)=1,\qquad h(2)=2.
\]
Summing the magnitudes gives the positive residue-flow weight \(\prod_et_e^{h(r_e)}\), subject to the same charge constraint. The four marks lie in one component \(K_{\rm sk}\) of the edges with \(r_e\ne0\). Conditional on the complete residue field,
\[
\boxed{
\operatorname{supp}(n^++n^-)
=\{e:r_e\ne0\}\cup B,
\qquad B\text{ independent Bernoulli edges with probabilities }t_e^2.
}
\tag{3}
\]
Thus \(K_{\rm sk}\subseteq K\), where \(K\) has the actual current collision-component law. Other vacuum residue components can be attached by \(B\); they cannot be discarded when describing \(K\).

At each fixed source scale, the established [critical component-set law](collision-component-escape.md) lifts to the internal charged-flow record: conditional on a finite \(K\), its intrinsic endpoint-and-flow kernel is independent of the outer box. Total-variation convergence of \(K\) therefore passes through this fixed kernel. This constructs an actual critical joint law of \(K\), its endpoints, its internal flow, and \(K_{\rm sk}\). No infinite exterior flow law is required. The independent decoration statement (3) is a finite full-graph statement; independence is not retained after conditioning on the filled component \(K\).

## Spatial bond response

Write \(D_J=-\kappa_J(M_1,M_2,M_3,M_4)>0\) for four fixed nonnegative smearings, and let \(\pi_e^{\rm sk}\) be the probability that \(e\) carries nonzero residue in \(K_{\rm sk}\), under their exact charged-flow mixture. The independently proved [clock-flow screen](../msg/clock-flow-screening.md) gives, for \(J_e>0\),
\[
\boxed{
0\le\partial_e\log D_J
\le2\bigl(\coth J_e-G_J(e)\bigr)\pi_e^{\rm sk}.
}
\tag{4}
\]
Its sharp local coefficient is now multiplied by an active-edge probability. Conditional on \(K_{\rm sk}\), the exterior residue flow is a vacuum flow on the induced complement. Its mean edge degree is bounded by the full-graph vacuum mean by GKS. The derivative subtracts that full vacuum mean exactly. This cancellation proves (4) without source-flow association.

The flow lift passes (4) to the prescribed critical free state. Its derivative there is the derivative of a finite local coupling tilt; no infinite partition function is differentiated.

There is a concrete inverse-square spatial bound. Retain the original \(w_{i,R}(x)=b_Rf_i(x/R)\), choose \(C_0\) containing their physical supports, and set
\[
m_R=\min_{|v|_\infty\le2C_0R}G(v),\qquad
d_R(z)=\min_{x:\,\sum_iw_{i,R}(x)>0}|z-x|_\infty,
\qquad d_R(e)=\min\{d_R(u),d_R(v)\}
\]
for \(e=uv\). Enlarge the fixed infrared constant once so that \(G(x,y)\le K_{\rm IR}/(1+|x-y|_\infty)\) for every pair of vertices. Then
\[
\boxed{
0\le\partial_e\log D_R
\le2\bigl(\coth\beta_c-G(e)\bigr)
\min\left\{1,\frac{4K_{\rm IR}^2}
{m_R^2(1+d_R(e))^2}\right\}.
}
\tag{5}
\]

Here is the unchanged-source calculation. Put \(W_i=\sum_xw_i(x)\), \(F_i(z)=\langle M_i\sigma_z\rangle\), \(C_{ij}=\langle M_iM_j\rangle\), and \(q_i(z)=-\kappa(\sigma_z,(M_j)_{j\ne i})\). The [exact occupation upper bound](current-separator-clearing.md#local-covariance-loss-and-occupation), followed by switching, gives
\[
D_R\nu_R(z\in K)
\le\sum_iF_i(z)q_i(z)
\le4\bigl[F_1(z)F_2(z)C_{34}+F_3(z)F_4(z)C_{12}\bigr].
\tag{6}
\]
The second inequality uses \(q_1\le2F_2C_{34}\), its partner with labels \(1,2\) exchanged, and the two analogous bounds for \(3,4\). Infrared decay gives \(F_i(z)\le K_{\rm IR}W_i/(1+d_R(z))\). The retained-pair source stars give
\[
D_R\ge2m_R^2W_1W_2C_{34},\qquad
D_R\ge2m_R^2W_3W_4C_{12}.
\]
Cancel each retained pair separately in (6). This proves \(\nu_R(z\in K)\le4K_{\rm IR}^2/[m_R^2(1+d_R(z))^2]\). Equation (5) follows from (4) and \(K_{\rm sk}\subseteq K\).

The [credited logarithmic two-point input](critical-component-tightness.md) gives \(m_RR^2/\log R\to\infty\). Consequently the per-bond response already vanishes uniformly at the distance \(R^2/\log R\):
\[
\boxed{
\sup_{e:\,d_R(e)\ge R^2/\log R}
\partial_e\log D_R\longrightarrow0.
}
\tag{7}
\]
This improves the spatial information in the former uniform local derivative bound. It is not an escape estimate or a bound on a sum over an unrestricted three-dimensional set of response edges.

The subsequent [averaged prediction and deletion estimate](boundary-prediction-screen.md) combines the point-occupation bound in (6) with connected-core surface crossing and a nonlinear spin screen. It bounds the original-law means of the stopping-record vacuum deletion loss and optimized prediction cost by an explicit source-distance sum, with vanishing mean cost per edge at distance \(R^2/\log R\); no source-scale or unrestricted total-cost conclusion follows.

The later [original-law stopping-loss bound](stopping-loss-occupation.md) gives \(\mathbb E\mathcal M_e(F)\le2\pi_e^{\mathrm{sk}}\), hence an inverse-square remote envelope for the actual loss. The optimized prediction cost retains its separate inverse-distance bound. Substituting the occupation envelope alone into either entropy certificate gives a zero lower bound, so source-scale positivity remains open.

## Cycle suppression

For any prescribed simple cycle \(\gamma\), erase residue \(2\) on all its edges. Every cycle vertex loses two contributions equal to \(2\) modulo four, so divergence is unchanged. The map is injective on the event being erased, and its weight ratio is \(\prod_{e\in\gamma}t_e^2\). Therefore
\[
\boxed{
\mathbb P_p(r_e=2\text{ for all }e\in\gamma)
\le\prod_{e\in\gamma}t_e^2.
}
\tag{8}
\]
The estimate is uniform under the four-charge conditioning and original endpoint mixture.

At cubic criticality, plane comparison gives \(\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)\), and the [square-lattice critical value](https://www.ihes.fr/~duminil/publi/2021XORII.pdf#page=3) gives
\[
\rho:=5\tanh^2\beta_c\le5(\sqrt2-1)^2<1.
\]
Counting at most \(6\cdot5^{m-1}\) cycles of length \(m\) through a specified vertex yields
\[
\mathbb P_{R,\mathrm{crit}}
\bigl(K_{\rm sk}\text{ contains a cycle through }z
\text{ of length at least }\ell\text{ carrying only residue }2\bigr)
\le C\rho^\ell.
\tag{9}
\]
The critical passage first uses finitely many cycle events in the internal-flow lift, then monotone convergence.

There is also a global version. The existing escape estimate gives \(\nu_R(K\not\subseteq\Lambda_{R^5})\le C/R\). The cube contains \(O(R^{15})\) possible cycle vertices. Hence, for a sufficiently large fixed \(A\),
\[
\boxed{
\mathbb P_{R,\mathrm{crit}}
\bigl(K_{\rm sk}\text{ contains a cycle of length at least }A\log R
\text{ carrying only residue }2\bigr)
\le C/R.
}
\tag{10}
\]
This controls one specified type of cycle in the actual source skeleton. Odd-residue cycles remain and can support long excursions.

## Scope and verification

Two subsequent results use this exact law. The [parity theorem](residue-parity-response.md) proves that the full collision component lies within \(O(\log R)\) of its own odd-multiplicity edge vertices with probability \(1-O(R^{-1})\); their rescaled sets therefore share any existing source-scale limit. The [response-localization theorem](critical-response-localization.md) proves thermal contact directly for the source skeleton, gives an exact vacuum-residue clearing protocol, and replaces the global endpoint cost by a skeleton deletion cost. Neither result supplies source-scale tightness or a positive critically normalized fourth amplitude.

The exact full-current identity and residue thinning distinguish two genuine component laws. The quantitative gains here are the active-edge response screen, the inverse-square remote response, and the cycle bounds (8)–(10). They prove neither a better full-component radius exponent nor general compact source-excluding occupation control. A two-arm cycle calibration in [the companion note](../msg/four-charge-flow.md) shows why the absence of source-free skeleton bridges alone does not justify a stronger universal reflection screen.

The finite clock-flow response lemma has its own [independent written review](../msg/clock-flow-screening-review.md). The research lead independently read the complete canonical and companion manuscripts and reconstructed the orientation count, residue decoration, critical internal-record passage, response coefficients, cycle suppression, and reflection calibration; all passed. The [research-lead audit](../msg/four-charge-flow-review.md) records that completed review. No numerical scan, changed source profile, signed response extension, navigation edit, or commit is used.
