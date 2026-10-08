# Review of logarithmic proximity to the odd graph

Review date: 2026-10-08. Independent actual-file audit of [the complete derivation](residue-parity-response.md), equations (RP1)–(RP20), and the subsequently saved [canonical manuscript](../work/residue-parity-response.md), equations (1)–(12). The canonical promotion followed the research lead's independently reported full-read pass of the companion. This review covers the exact residue normalization, auxiliary FK law, complete-cluster exploration, path estimate, source normalization, critical internal-record passage, global proximity statement, Hausdorff consequence, and occupation transfer.

**Verdict: passed.** The argument proves the claimed geometry for the original four-source critical law. No mathematical correction is required. The saved clarification in (RP12) was reread: it fixes the external neighbors at distance \(h\) to plus, retains the coupling on crossing edges, and writes the external boundary explicitly. This gives the stated minimum path length and constant. The research lead separately reported a complete read and pass of (RP1)–(RP20); that reported check is additional to the reconstruction recorded here.

## Conditional parity law

For \(r=b+2a\), reduction of the mod-four divergence constraint modulo two gives \(\partial b=S\). The integer numerator \(-p-\operatorname{div}b\) is then even at every vertex, and division by two gives the binary source vector \(\eta^b\). On an odd edge the two values of \(a\) exchange residues \(1\) and \(3\), both of weight \(t_e\). On its complement the weights are \(1,t_e^2\). Thus (RP4)–(RP5), including the absence of a \(t_e^2\) factor on odd edges, are exact.

Fix the bits outside \(B\). The incidence matrix of the graph \((V,B)\), including isolated vertices, has rank \(|V|-c(B)\). Its affine solution set therefore has \(2^{|B|-|V|+c(B)}\) elements whenever the componentwise source sums are even. On a \(B\)-component \(C\), the integer divergence of \(b\) sums to zero, so the remaining source parity is \(-|S\cap C|/2\) modulo two. This gives exactly \(T_B\), proving (RP6).

Each odd component contains an even number of the four marked vertices. Thus there are either no quotient sources or exactly two, according to whether the original marks form one four-source odd component or two two-source odd components. Quotient loops have zero binary incidence. Each therefore contributes \(1+t_e^2\), independently, with bit probability \(t_e^2/(1+t_e^2)\). Parallel edges retain their separate weights. The normalization in (RP7) is the residue partition normalization \(\mathfrak Z_0D_G/2\); the common factors \(\prod_e\cosh^2J_e\) have been removed from both numerator and denominator.

The quotient law is an Ising high-temperature subgraph law with \(\tanh L_e=t_e^2\). It has no inherited degree-six bound after contraction. The parallel-rail example and the distinction from the subsequent vacuum FK argument are correct.

## Auxiliary FK law and normalization

Under the auxiliary endpoint mixture, the tuple weight is \(\prod_iw_i(x_i)\langle\sigma_S\rangle/\mathcal M_{4,G}\), followed by currents with sources \((S,\varnothing)\). For a fixed tuple, switching gives

\[
Q_G(\mathbf x)=2\langle\sigma_S\rangle_G
\mathbb P_G^{S,\varnothing}(E_4).
\]

Summation therefore gives exactly \(\mathbb P_{\rm aux,G}(E_4)=D_G/(2\mathcal M_{4,G})\). On the all-four-connected event, the current-color incidence count is unchanged when the sources are redistributed to the original two pairs. Thus the conditional endpoint and total-current law is precisely the target law, including its original independent source weights. Positivity of the normalizer is automatic in the positive connected boxes used for the critical application; the stated coefficient identities also cover vanishing sums.

For total parity \(b\), the color count is \(2^{|k|-|V|+c(k)}\). Unlike the joining-conditioned law, it imposes no requirement that all four sources be in one component: every support component already has an even number of sources because its total parity is \(b\). Summing magnitudes gives the fixed odd-edge factor \(\prod_{e\in B}\sinh(2J_e)\), and even-edge factors \(1\) or \(\cosh(2J_e)-1\). This proves (RP9), a vacuum FK law with \(q=2\) and forced open \(B\)-edges.

The complement FK odds and Ising coupling are consequently

\[
v_e=\cosh(2J_e)-1=\frac{2t_e^2}{1-t_e^2},\qquad
p_e=\frac{v_e}{1+v_e}=1-\frac1{\cosh(2J_e)},
\]

\[
L_e=\tfrac12\log(1+v_e)=\tfrac12\log\cosh(2J_e),
\qquad \tanh L_e=t_e^2.
\]

The companion statement about the auxiliary odd-graph marginal also has the correct normalization. The FK partition identity on the contracted graph converts its support sum to

\[
2^{c(B)}\prod_{e\notin B}(1-t_e^2)^{-1}
\mathcal H_\varnothing(H_B;t^2).
\]

Combining this with \(2^{-|V|}\prod_{e\in B}\sinh(2J_e)\) and dividing by \(\prod_e\cosh^2J_e\) leaves precisely \((\prod_{e\in B}t_e)2^{g(B)}\mathcal H_\varnothing\). The global auxiliary denominator is \(\mathfrak Z_0\mathcal M_{4,G}\). Hence the joining probability at fixed \(b\) is \(\mathcal H_{T_B}/\mathcal H_\varnothing\), as stated. This includes quotient loops and introduces no missing cluster or source factor.

## Exploration and free hole

The open cube convention is essential and correct: \(I=\mathcal B(b)\cap\Lambda_h(z)\), where \(|v-z|_\infty<h\). The event with distance at least \(h\) excludes all of \(I\) from the joined component.

At fixed endpoints and \(b\), reveal the entire FK clusters meeting \(I\). Their boundary edges are closed, and every forced odd edge touching one of those clusters is internal to it. Conditional on the revealed record, the FK weight factors into its fixed internal factor and an unrestricted FK weight on the induced complement. In particular, the boundaries of the removed clusters are free holes, not wired holes. Every odd-edge endpoint remaining inside the open cube would have belonged to \(I\), which is impossible. Thus no forced odd edge remains incident to the unrevealed portion of that cube.

On \(\mathcal A_{z,h}\), the joined component cannot intersect any explored cluster: such an intersection would put that entire cluster, and hence a vertex of \(I\), in the joined component. Also, each of the four distinct sources is incident to an odd edge. All sources must therefore be outside the open cube, and the unrevealed cluster of \(z\) must reach its exterior.

Conditioning on the remaining exterior configuration induces wiring only among external boundary neighbors of the cube. Maximal wiring of those neighbors dominates their connection event. Missing interior vertices and edges may be restored with the same positive complement coupling to obtain a further upper bound. This yields the full-cube Ising model with fixed plus spins outside the cube, all interior and crossing edges having coupling \(L_c\). It does not wire a removed interior hole to the boundary, and it does not fix the inner boundary layer at plus.

## Positive-boundary path estimate

Identify the fixed external boundary spins with one ghost. The magnetization is the zero-field correlation between \(z\) and that ghost. Every high-temperature graph with these two sources contains a simple path joining them. Erasing a chosen path removes its edges and leaves an even graph. For each fixed path, this gives an injection into even graphs with those edges absent; their positive partition sum is at most the full even partition sum. Summing over paths gives the first inequality in (RP12).

A first-exit path from the center to the external boundary of \(\Lambda_h(z)\) contains at least \(h\) ordinary nearest-neighbor edges. The first step has at most six choices and each subsequent step at most five. Parallel ghost edges caused by boundary identification are counted as their original lattice edges, so they do not change this bound. With \(u=t_c^2\) and \(\rho=5u<1\),

\[
\sum_{n\ge h}6\cdot5^{n-1}u^n
=\frac6{5(1-\rho)}\rho^h.
\]

This verifies the stated constant \(C_0\). The strict inequality \(\rho<1\) is the already checked plane comparison and square-lattice critical value. The argument uses a self-avoiding path count; replacing it by a degree-six walk estimate would not justify the same critical comparison. The estimate is uniform in every revealed set and remaining exterior wiring. Integrating the conditionings proves (RP13), before conditioning on source joining.

## Rarity factor and critical passage

Division by the joining probability gives (RP14) with the necessary factor \(2\mathcal M_{4,G}/D_G\). At criticality, the four-point pairing bound gives \(\mathcal M_{4,R}\le\sum C_{ij,R}C_{k\ell,R}\). For each pairing separately,

\[
C_{k\ell,R}\le\frac{C}{R}W_{k,R}W_{\ell,R},\qquad
D_R\ge2m_R^2W_{k,R}W_{\ell,R}C_{ij,R}.
\]

The first inequality uses the fixed positive separation of the original supports; the second is the retained-pair source star. Cancellation separately for the three pairings yields

\[
\frac{2\mathcal M_{4,R}}{D_R}\le\frac{C}{Rm_R^2}\le CR^3.
\]

No estimate for an unknown limiting fourth amplitude is substituted. The common normalization \(b_R\) cancels exactly.

The exploration was performed only in finite graphs under the auxiliary ensemble. After division, the resulting bad event depends only on the filled component and its internal parity record. The previously proved internal-record total-variation lift therefore passes this event to the actual critical target law at fixed \(R,z,h\). Both normalizers pass through finite spin moments, and the fixed-scale limiting denominator is positive. No limiting law of the exterior odd graph or of the exploration history is required. This proves (RP16), hence (RP2), with the stated order of limits.

Inside \(\Lambda_{R^5}\), the vertex count is \(O(R^{15})\). Multiplying it by the point bound \(CR^3\rho^{h_R}\) gives \(CR^{18}\rho^{h_R}\). For \(h_R=\lceil A\log R\rceil\) and \(A>19/|\log\rho|\), this is at most \(C/R\) for large \(R\). Adding the previously established escape probability \(C/R\) proves (RP17) and the weaker closed-neighborhood formulation (RP3). The source scale is varied only after the fixed-scale outer exhaustion.

## Chain, radius, and occupation

On the good event, every vertex of \(K\) has an odd-edge vertex within distance \(h_R\). A nearest-neighbor path in \(K\), with one such choice made at each vertex, gives successive choices at distance at most \(2h_R+1\). Starting and ending at vertices of any selected odd components proves connectivity of their proximity graph. This argument permits intervening vacuum odd components and supplies no bound on the number of components in the chain.

The same pointwise inclusion gives \(\operatorname{rad}K\le\operatorname{rad}\mathcal B_K+h_R\) on the good event. This proves (RP18) for every \(L\ge0\). It compares two radii under the same law and does not estimate the radius of the odd graph itself.

The proposed Hausdorff corollary also passes. Use the Hausdorff distance induced by \(\ell^\infty\). Both sets are nonempty, and \(\mathcal B_K\subseteq K\), so

\[
d_H(R^{-1}K,R^{-1}\mathcal B_K)
=R^{-1}\max_{z\in K}\operatorname{dist}_\infty(z,\mathcal B_K).
\]

On the good event of (RP17), the integer-valued maximum is smaller than \(h_R=\lceil A\log R\rceil\), hence it is at most \(h_R-1<A\log R\). Therefore

\[
\nu_R\left(d_H(R^{-1}K,R^{-1}\mathcal B_K)
\le\frac{A\log R}{R}\right)\ge1-C/R.
\]

Uniform Hausdorff closeness bounds the difference of the two distance functions, and hence of their truncations at one, by the same quantity on every compact set. Their local closed-set distance consequently tends to zero in probability. Any existing source-scale random-closed-set subsequential limit of one sequence is therefore shared by the other along that same subsequence. This implication asserts neither existence nor tightness of such a source-scale limit.

For any finite \(V\), assign each vertex of \(K\cap V\) to one nearby odd-edge vertex. That target belongs to \(\mathcal B_K\cap V^{+h_R}\), and each target has at most \((2h_R+1)^3\) possible preimages. The assignment proves (RP19) simultaneously for every finite set on the same good event.

The imported thermal contact theorem gives, outside an event of probability \(CR^{-2}\),

\[
|K\cap V_R|>\frac{2\log R}{A_c\kappa_R}.
\]

Combining it with (RP19) and \((2h_R+1)^3\le C(\log R)^3\) yields

\[
|\mathcal B_K\cap V_R^{+h_R}|
\ge\frac{c}{\kappa_R(\log R)^2}
\]

outside an event of probability \(C/R+CR^{-2}\le C'/R\), proving (RP20). The thermal parameter is unchanged. Because the original compact shell has a positive physical gap from all source supports and \(h_R/R\to0\), its enlargement remains in a fixed compact source-excluding physical region. No growth rate for the displayed lower bound is inferred.

Throughout, \(\mathcal B_K\) means vertices incident to odd-multiplicity edges, including all such vacuum components attached inside \(K\). It is not the set of four odd-degree source vertices. The manuscripts correctly avoid conclusions about even-path arclength, direct closeness of the two source-bearing odd components, overall component tightness on the source scale, or a positive continuum deficit.

The final canonical summary was read in full. Its pointwise constant, threshold \(A>19/|\log\rho|\), weaker closed-neighborhood formulation, Hausdorff bound with \(h_R/R\), odd-component proximity graph, radius comparison, and occupation transfer agree with the complete proof. Its compact-set Hausdorff and local closed-set subsequential-limit statements are conditional on the existence of such a limit and follow from convergence of the inter-set distance to zero in probability. No added tightness assertion appears. The finite-volume passage is understood as in the companion: first pass the normalized finite inequality at fixed source scale, then use the critical-state retained-pair estimates.

No numerical test or new research branch was used. Only this review file was edited; no canonical, navigation, or peer file was changed, and no commit was made.
