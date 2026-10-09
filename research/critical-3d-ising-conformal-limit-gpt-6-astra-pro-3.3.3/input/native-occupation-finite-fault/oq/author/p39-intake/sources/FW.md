# Every fixed original NS horizon has vanishing first-disagreement mass

Ising 3.3.1; complete scratch author candidate, 2026-10-09. This manuscript concerns exactly the original critical cubic nearest-neighbor NS experiment and the same H/IP-H deficit-collapse family. Root supplied the proposed two-window/component route, drawing on an earlier exploratory discussion with native; no unpublished native manuscript is assumed. The component transport, additional unmarked-component obstruction, finite-history comparison and diagonal consequence were reconstructed by fixed_window. Root also posed the source-free window interface; vacuum_window derived its full local geometry, refill and determinant estimate, reconstructed explicitly below. These are author contributions, not independent review. Canonical adoption and a complete nonauthor review remain separate.

The conclusion is conditional: on the existing family with delta_R tending to zero, the finite common-prefix first-disagreement measure places asymptotically no mass in any fixed number of original queries. A deterministic horizon tending to infinity can then be chosen by a diagonal argument. There is no rate relating this horizon to R, delta_R, the spatial diameter of the trace, or the eventual energy capture. O1–O5 remain open.

## 1. Exact experiment, hypotheses and target

Let G be the original infinite cubic lattice, at its original beta_c and zero field, with free critical current and spin limits. Put t=tanh(beta_c). Use the original weights w_R(z)=exp(-|z|_2^2/(2R^2)), covariance G_0, variance V_R, Theta_R and a_R=Theta_R/R^3 from ID. The four physical marks are U=(a,b,x,y), with the original product pair law P_U. Only source boundaries cancel repeated labels by symmetric difference.

At fixed U, the conditional original and first-shift two-current laws are

\[
 P_U^0=\mathbf P^{ab,\varnothing},\qquad
 P_U^1=\mathbf P^{abxy,\varnothing}.
 \tag{FW1}
\]

The nominal charge vectors and query rule in both experiments remain the original ones, initially (ab,empty). The actual first-color current boundary differs by xy in the second law. The proper first-shift finite measure N1 has initial measure

\[
 \Gamma_R(U)=\frac{w_aw_bw_xw_y}{V_R^2}g_0(a,b,x,y)
            =\xi(U)P_U(U),\qquad \Gamma_R(1)=c=3-2\delta_R\le3.
 \tag{FW2}
\]

The full comparison laws conditional on U have total one; the initial measure Gamma is not silently replaced by P_U or renormalized. The crossing/guard observation nu, its crossing source mass n_A=N1(C intersect A), and the all-common finite first-disagreement measure D_A are exactly FD's. In particular, with original and shifted answer kernels p_k,q_k,

\[
 \mathfrak D_A(B)=E_P\sum_{k<\nu}L_k\operatorname{TV}(p_k,q_k)\mathbf1_B,
 \quad L_0=\mathbf1_A\xi,\quad
 L_{k+1}=L_k\min(1,q_k(z)/p_k(z)).
 \tag{FW3}
\]

The retained FD inputs include L_k<=1_A min(xi,R_k), initial-mass domination D_A(U in B)<=Gamma(A intersect B), the genuine initial bound ||xi||_p<=B_p for 1<p<2, and the residual disagreement lower bound stated in section 8 below. No late-source moment estimate is added.

Fix M>=1, 0<r<1/4 and let E=E_(M,r,R) be ID's compact four-mark sector: |a|_infty,|b|_infty,|x|_infty,|y|_infty<=MR and all six distinct label pairs have separation at least rR. On the same H/IP-H family, ID3–4,7,10 give

\[
 c_{H,M}a_R\le G_0(u,v)\le C_{H,r}a_R,
 \qquad a_R\le C_H\delta_R,\qquad R\longrightarrow\infty
 \tag{FW4}
\]

for the separated marks, also after any fixed bounded displacement by enlarging the constants. Moreover,

\[
 \begin{split}
 U_4(a,b,x,y)&=G_0(a,b)G_0(x,y)+G_0(a,x)G_0(b,y)
                    +G_0(a,y)G_0(b,x)-g_0(a,b,x,y)\ge0,\\
 \sum_U w_aw_bw_xw_yU_4(U)&=2\delta_R V_R^2,\\
 \Gamma_R(E^c)&\le C_H[e^{-c_0M^2}+(r+R^{-1})^{3/2}].
 \end{split}\tag{FW5}
\]

Every mark, including repeated ones, stays in the full sums. The sector is used only for an upper estimate, and its complement is paid by its original finite mass. The additive original-lattice gradient used in ID's first-query proof is not needed by the argument below. The original two-point upper/lower envelope, fourth-defect contraction and sector-mass estimate are the scale inputs.

For a fixed integer m>=1, set B_m(z)=z+[-m,m]^3 and let W_m(z) be all lattice edges with both endpoints in B_m(z). Write W=W_m(a) union W_m(b). On E these windows are disjoint for sufficiently large R. Let P_U^{j,W} be the joint two-color parity marginal in W under FW1. We first compare these full fixed-window laws, and only afterward apply the original adaptive history map. This does not change the actual law or the query policy.

## 2. Finite total-current allocation and the four-point defect

All arguments in sections 2–4 are first made on a finite free box containing the four distinct marks, both windows and the bounded paths used below. For a total integer current N, give every one of its N_e copies of edge e a distinct label. A choice of copies assigned to color 1 determines both integer currents. Summing assignments gives the binomial factor converting w(N) into w(n_1)w(n_2), where w(N)=product_e beta_c^{N_e}/N_e!.

If the required first boundary A is even in each support component, the number of such assignments is

\[
 h(N)=2^{|N|-|V|+k(N)}.
 \tag{FW6}
\]

This follows from the rank |V|-k(N) of the parity incidence map; isolated vertices are included in k(N). The assignment count is zero otherwise. This is the labeled-copy identity SD3, reconstructed here to retain the complete color law rather than only its total-current projection.

Take boundary B={a,b,x,y}. Every support component of N has an even number of the four distinct marked vertices. Consequently either all four lie in one component, or there are exactly two marked components, each containing a pair. In the latter case there is a unique compatible pairing pi among

\[
 \Pi=\{ab|xy,\ ax|by,\ ay|bx\}.
\]

Let H_conn be the unnormalized total-current mass sum_(partial N=B) w(N)h(N) 1_(all four connected). Each disconnected total supports one pair allocation; each connected total supports all three. Therefore

\[
 U_{4,G}(a,b,x,y)Z_\varnothing(G)^2=2H_{\rm conn}.
 \tag{FW7}
\]

The four-source-plus-vacuum unnormalized mass has one copy of w(N)h(N) at every such N. The sum of the three pair-plus-pair masses has one copy at disconnected totals and three copies at connected totals. This distinction is essential: there is no assertion that a four-source current is an independent sum of two pair currents.

## 3. Fixed-window bad totals cost at most C_m U4

For a disconnected total of pairing pi, denote its two marked support components by their marked pairs. Declare it bad if either of the following holds:

1. A marked component not containing a meets B_m(a), or a marked component not containing b meets B_m(b).
2. For a cross pairing ax|by or ay|bx only, an unmarked support component meets both B_m(a) and B_m(b).

The second condition is necessary. Otherwise a color swap on components meeting the b window could also alter the a-window parity law through an unmarked component. It is not enough to check the two marked components alone.

Here is a uniform finite-volume comparison for the entire bad-total mass. For condition 1 choose a deterministic first violating vertex v in the indicated window. Join the corresponding root a or b to v by the fixed coordinate path inside that cube, of length at most 3m. For condition 2 choose a deterministic first unmarked component meeting both windows and first vertices v_a,v_b in its intersections. Join a to v_a and b to v_b by their coordinate paths, of total length at most 6m. A fixed order on finite window vertices makes these choices deterministic; no current label is used.

In either case replace N_e by 2 only on path edges for which N_e=0. All originally positive multiplicities are left unchanged. Call the resulting current N'. Its boundary is still B. Its support connects the two marked components, hence all four marks. If q zero edges were changed, q<=6m and

\[
 \frac{w(N')}{w(N)}=(\beta_c^2/2)^q,
 \qquad
 \frac{h(N')}{h(N)}=2^{2q+k(N')-k(N)}\ge2^q.
 \tag{FW8}
\]

Adding q support edges decreases the component count by at most q. Thus w(N')h(N')>=b_m w(N)h(N), where b_m=min(1,beta_c^2)^{6m}>0.

For a fixed image N', any preimage agrees with it outside W. Inside W an edge is either unchanged or was changed from 0 to 2; only edges whose image multiplicity is 2 admit these two choices. If J_m=|W_m(0)|, the number of preimages is at most 2^{2J_m}. This bound includes all possible selected vertices and paths because a preimage is determined by its complete edge multiplicities. Crucially, no arbitrary positive multiplicity was reset, so an unbounded multiplicity cannot create unbounded preimage loss. Therefore

\[
 H_{\rm bad}:=\sum_{\substack{\partial N=B\\N\ {\rm disconnected,bad}}}w(N)h(N)
 \le 2^{2J_m}b_m^{-1}H_{\rm conn}.
 \tag{FW9}
\]

The constants depend only on the fixed window size and original coupling. They do not depend on the outer box, distant marks, deletion history, or an expected query count. FW9 is a weighted current comparison; it is not an assertion about typical unweighted path length.

## 4. Exact color transport on good disconnected totals

Let S_pi act on the two-color parity vector in W as follows: for pi=ab|xy it is the identity; for either cross pairing it exchanges the two colors on every edge in W_m(b) and is the identity on W_m(a). These are deterministic bijections of the finite local alphabet, with the marks retained.

For a good total of pairing ab|xy, map an assignment with boundaries (ab,xy) to one with boundaries (abxy,empty) by exchanging the two colors on the complete marked component containing x,y. That component meets neither window, so the local vector is unchanged. The map is its own inverse, preserves every labeled-assignment weight w(N), and maps all feasible assignments bijectively.

For a good total of cross pairing ax|by, exchange the colors on every entire support component that meets B_m(b). The component containing b,y is exchanged; the component containing a,x is not. Each exchanged unmarked component has empty boundary in both colors. No exchanged component meets B_m(a), by the two good-total conditions. Thus this operation maps (ax,by) to (abxy,empty), is an involution at this fixed total N, and induces exactly S_pi on the local vector. The case ay|bx is identical with x,y interchanged. On a zero total edge both color parities are zero, so the same local description holds on the entire window, including edges outside positive support.

Define the finite measures on the local alphabet

\[
 \mu_4=g_G(abxy)\,\mathbf P_G^{abxy,\varnothing}|_W,
 \qquad
 \mu_{ij|kl}=G_G(i,j)G_G(k,l)\,\mathbf P_G^{ij,kl}|_W.
\]

All are normalized by the same Z_empty(G)^2 before the displayed total masses are factored out. On each good disconnected pairing sector the preceding bijection proves exact equality between the corresponding part of mu_4 and (S_pi)_#mu_pi. Connected totals have total masses H_conn/Z_empty^2 on the first side and 3H_conn/Z_empty^2 on the second. Bad disconnected totals contribute H_bad/Z_empty^2 on each side. Using the full variation norm ||lambda||_1=sum_z|lambda(z)| on the finite alphabet therefore gives

\[
 \left\|\mu_4-\sum_{\pi\in\Pi}(S_\pi)_\#\mu_\pi\right\|_1
 \le\frac{4H_{\rm conn}+2H_{\rm bad}}{Z_\varnothing(G)^2}
 \le C_m U_{4,G}(a,b,x,y).
 \tag{FW10}
\]

There is no conditioning on the good event in the resulting comparison, and no small-probability normalization is divided out. In particular the pair-current laws on the right are the full independent pair-current laws. The cost of restoring their omitted bad/connected parts has already been included.

Now hold the marks and windows fixed and let the finite free box exhaust the lattice. Every local parity alphabet is finite. The existing fixed-source critical current limits and spin-correlation limits pass each mass and each local atom in FW10, hence its finite variation norm. We obtain the same inequality for the actual infinite critical local laws. Neither h(N) nor a component swap is defined on an infinite total current in this passage; no convergence of a nonlocal connectivity event is needed.

## 5. Source-free window comparison, with its denominator retained

The supporting vacuum_window manuscript `p39-vacuum-parity-window.md`, VW1–16, proves the following interface. Its complete 213-LF proof and 145-LF ledger were read before this manuscript's freeze. We include the derivation because the correct feasible-source and denominator control is what makes the later product-law comparison valid. Let W consist of the internal edges of one or two fixed cubes of radius m, all a macroscopic distance from distinct target vertices u,v. In the two-cube case their centers also have macroscopic separation. Assume the original full-lattice pair bounds FW4 for all relevant center/target pairs. Then

\[
 \operatorname{TV}\bigl(\mathbf P^{uv}|_{\mathrm{parity}(W)},
                         \mathbf P^\varnothing|_{\mathrm{parity}(W)}\bigr)
 \le C_{m,H,M,r}a_R.
 \tag{FW11}
\]

To see this, reveal the finite edge set W in any fixed deterministic order. At a reached parity prefix F subset W with observed boundary C, the two remaining source sets on H=G\F are C and C triangle uv. The unqueried graph has a unique component outside the two local defect neighborhoods, containing u,v. All finite components created by F are inside one of two disjoint fixed enlarged cubes. Adding uv consequently changes no component's source parity, so the two laws have exactly the same feasible prefix and branch support. A forced branch is common and has zero discrepancy.

The boundary C has even cardinality in each of the original windows because it is the boundary of edges revealed there. Feasibility makes it even in every finite component of H. Thus the part of C in the exterior component is even separately near each window. Enlarge each radius-m cube to radius m+1. Its one-vertex-thick shell is connected and contains no deleted edge. Any inner vertex belonging to the exterior component has a surviving path to that shell, stopped at its first exit from the inner cube; this path lies inside the enlarged cube. Therefore all such vertices can be joined within its shell component, while each finite component can be joined internally. Pair the even source sets in each component, take paths and reduce their union modulo two. The resulting T-join has at most K_m=2|E(B_(m+1)(0))| edges. The two enlarged cubes are disjoint for large R, and their constructions are separate; no macroscopic joining path is needed. Repeated GKS and the surviving-edge path lower bound yield

\[
 g_H(C)\ge t^{K_m}>0
 \tag{FW12}
\]

for a fixed finite K_m. Infeasible prefixes are absent under both laws and are not assigned this bound.

A second local refill argument gives G_H(u,v)>=q_m G_0(u,v) for some q_m>0, uniformly in the same F. Indeed, under the full pair-current parity law, condition on all parity bits outside the fixed enlarged cubes. There are no physical sources inside these cubes, so each induced shell boundary is even. It has a T-join in the connected intact shell avoiding F. If J'_m bounds the total number of internal edges, its conditional parity weight is at least t^{J'_m}, whereas the sum of all at most 2^{J'_m} internal weights is at most 2^{J'_m}. Hence the event D_F that all F parities are even has pair-current probability at least (t/2)^{J'_m}. The exact parity partition identity is

\[
 \frac{G_H(u,v)}{G_0(u,v)}
 =\frac{\mathbf P^{uv}(D_F)}{\mathbf P^\varnothing(D_F)}
 \ge q_m:=(t/2)^{J'_m}.
 \tag{FW13}
\]

The cosh factors on deleted edges cancel in this ratio. The claim concerns the parity marginal; it does not identify even integer multiplicity with zero multiplicity. Together with FW4 this gives G_H(u,v)>=c_{m,H,M}a_R.

At the next edge e=ij, put r_C=g_H(C triangle uv)/g_H(C). GKS gives r_C>=G_H(u,v). SD2–8, on the actual deleted graph H, gives for the two conditional odd probabilities

\[
 r_C|q-p|\le\frac{G_H(u,v)-G_{H-e}(u,v)}{g_H(C)^2}.
 \tag{FW14}
\]

The omitted SD denominator 1+t g_(H-e)(i,j) is at least one. The exact deletion tilt and the ordinary four-point inequality give

\[
 0\le G_H(u,v)-G_{H-e}(u,v)
 \le\frac{t}{1-t}[G_H(i,u)G_H(j,v)+G_H(i,v)G_H(j,u)]
 \le C_{H,M,r,t}a_R^2.
 \tag{FW15}
\]

For the last step use GKS deletion comparison with the original lattice and the fact that i,j stay in the fixed source-free windows. Combining FW12–15 gives |q-p|<=C_m a_R uniformly over all common feasible prefixes. Sequential coupling over the fixed number of window edges proves FW11. All local refill, parity, GKS and determinant formulas can first be made on sufficiently large finite free boxes, then passed at fixed sources and fixed F to the original critical law. The two-point macro bounds are invoked only after that passage.

## 6. Pair-current mixing gives the same two-root local law

The new primary input is Romain Panis, *The incipient infinite cluster of the FK-Ising model in dimensions d>=3 and the susceptibility of the high-dimensional Ising model*, [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2), Theorems 2.5 and 3.1. Theorem 2.5 applies to a finite product of independent currents, with one local-remote source pair in each nonempty color. Its inner–outer error (2.8) and endpoint replacement error (2.9) are additive. They are qualitative in d=3. No rate from the d>=4 ADC theorem, no arbitrary multisource single-color mixing statement, and no high-dimensional one-endedness assertion is used.

Let iota_m be the parity marginal in W_m(0) of Panis's one-source IIC current P^{0 infinity}; let v_m be the corresponding vacuum-current marginal. Translation identifies the same local coordinate alphabet at a or b. Theorem 3.1, or the Cauchy consequence of Theorem 2.5 (2.9), supplies uniform convergence of a pair-current marginal near its fixed root to iota_m as the other source recedes. This uniformity is over all remote endpoints outside a sufficiently large cube.

There is also uniform decoupling of parity vectors in two distant fixed windows when one contains a pair-current source. Apply (2.8) to every pair of local parity atoms, one in the root window and the other in the remote window. The number of such atoms depends only on m, so summing the additive errors gives a variation-norm error tending to zero. The second source must be far from the root window; it need not be the center of the outer window. This is exactly the situation for both ab and the cross pairs.

The theorem's statement has 1<=t<=s, so a t=0 case is not assumed. Vacuum inner–outer mixing follows by taking s=2,t=1 with an independent unused local-remote pair current and putting both events in the vacuum color. The law of these two events is exactly the vacuum law. This deduction gives the same qualitative finite-window decoupling for the vacuum current.

Consequently there is a deterministic modulus epsilon_m(L) tending to zero as L tends to infinity, such that all these fixed-window endpoint and decoupling errors are bounded by C_m epsilon_m(L) whenever the requisite center/source separations are at least L+m. The constant accounts for the finite parity alphabet, and the cutoff can always be enlarged to respect Panis's strict outer-region convention. It is independent of the directions of the distant sources. It has no claimed explicit rate.

Let T_m be the product law that, independently at each root window, has first-color marginal iota_m and second-color marginal v_m. Under P_U^0=P^{ab,empty}, the ab current's two window restrictions decouple and converge to iota_m at each end; the independent vacuum's two window restrictions decouple to v_m. Hence uniformly for U in E,

\[
 \operatorname{TV}(P_U^{0,W},T_m)
 \le C_m\epsilon_m(rR-m).
 \tag{FW16}
\]

For pi=ab|xy, the first color is already the same ab current as in P_U^0. The second color's xy sources are far from both root windows, so FW11 on their union gives

\[
 \operatorname{TV}(\mathbf P^{ab,xy}|_W,P_U^{0,W})
 \le C_{m,H,M,r}a_R.
 \tag{FW17}
\]

For pi=ax|by, apply inner–outer mixing to the ax current with inner root a and outer window b. Its inner marginal converges to iota_m; its b-window marginal differs from v_m by at most C_m a_R by the one-window version of FW11. Thus its two-window law approaches iota_m at a times v_m at b. Independently, the by current approaches v_m at a times iota_m at b, by the same argument centered at b. After S_pi exchanges the colors in the b window, the resulting law approaches T_m. Combining with FW16 gives

\[
 \operatorname{TV}((S_\pi)_\#\mathbf P^{ax,by}|_W,P_U^{0,W})
 \le C_{m,H,M,r}[a_R+\epsilon_m(rR-m)].
 \tag{FW18}
\]

The ay|bx pairing obeys the same bound. Independence is used only between the two genuinely independent pair currents. The two windows within a given pair current are decoupled by the stated primary theorem; they are not declared independent beforehand. For the source-free marginal the explicit FW11 argument supplies its normalization control.

Combining FW10 and FW17–18, and writing W_4=G_abG_xy+G_axG_by+G_ayG_bx, gives the key normalized local comparison on E:

\[
 \boxed{g_0(abxy)\operatorname{TV}(P_U^{1,W},P_U^{0,W})
 \le C_m U_4(U)
       +C_{m,H,M,r}W_4(U)[a_R+\epsilon_m(rR-m)].}
 \tag{FW19}
\]

To check the normalizations, FW10 first compares g4 P^1 with the sum of the three weighted transported pair laws. Replacing each transported law by P^0 costs its full pairing weight times its local error. The remaining total-mass difference W_4-g4=U4 costs a further U4, absorbed into C_m. No lower bound on g4 is divided out in the integrated estimate.

## 7. An online common-kernel loss is controlled by fixed-history TV

For any two probability laws P,Q on a finite sequential history of length m, include deterministic stopping symbols and pad constantly after stopping. Let P_k(h),Q_k(h) be the prefix probabilities, and p_h,q_h the next kernels. The mass c_k(h) retained by sequential minimum kernels satisfies c_k(h)<=min(P_k(h),Q_k(h)). For any nonnegative a,b and probability vectors p,q,

\[
 \min(a,b)\operatorname{TV}(p,q)
 \le\tfrac12\sum_z|ap(z)-bq(z)|+\tfrac12|a-b|.
 \tag{FW20}
\]

For instance if a<=b, subtract and add bq in a(p-q); the triangle inequality gives FW20. Summing over all prefixes and using contraction of total variation under taking a prefix proves

\[
 \begin{split}
 \sum_h c_k(h)\operatorname{TV}(p_h,q_h)
 &\le\operatorname{TV}(P_{k+1},Q_{k+1})+
            \operatorname{TV}(P_k,Q_k)\\
 &\le2\operatorname{TV}(P_m,Q_m),\\
 \sum_{k=0}^{m-1}\sum_h c_k(h)\operatorname{TV}(p_h,q_h)
 &\le2m\operatorname{TV}(P_m,Q_m).
 \end{split}\tag{FW21}
\]

This is the needed bound for the online maximal common-kernel construction. It does not identify that construction with an optimal coupling of the entire histories, and does not assert that its cumulative loss is at most whole-history TV without the factor 2m.

Now apply FW21 conditionally on the retained marks U to the actual CR-observed original and shifted histories. During their first m answered queries, every queried edge lies in W_m(a) union W_m(b). Indeed each newly charged vertex is either an initial root or the neighbor reached along an earlier queried edge; induction bounds the distance of every queried endpoint from one of a,b by the number of answered queries. Querying an even edge can introduce no more distant vertex, and alternating between the two root neighborhoods changes nothing in this bound.

The prescribed vertex/edge order may be arbitrary and need not be translation covariant. At fixed U, the first m answers, the nominal residual sources, the actual deleted set, the pre-separation/ordinary stopping decision, and all CR crossing/guard flags are deterministic functions of this fixed local parity vector and the fixed critical correlations. The graph-dependent correlations used for the flags may involve distant x,y, but with U and the reached finite prefix fixed they are deterministic constants. No unobserved current bit outside W is used. Extend the history map arbitrarily on parity vectors that cannot occur under either legal current law; this does not alter either pushforward measure.

Data processing therefore bounds the history TV by TV(P_U^{1,W},P_U^{0,W}). Multiplying FW21 by 1_A Gamma(U) reproduces exactly the density recursion FW3, so

\[
 \mathfrak D_A\{0\le k<m,\ U\in E\}
 \le2m\sum_{U\in E}\Gamma(U)
       \operatorname{TV}(P_U^{1,W},P_U^{0,W}).
 \tag{FW22}
\]

Use FW19, the complete nonnegative U4 contraction, and the fact that each of the three full Gaussian pairing sums equals V_R^2. The sector can be dropped only in these nonnegative upper bounds. Outside E use FD's total initial-mass domination, rather than multiplying its cost by the query count. We conclude

\[
 \boxed{\begin{split}
 \mathfrak D_A\{0\le k<m\}
 &\le C_{m,t}\delta_R
       +C_{m,H,M,r}[a_R+\epsilon_m(rR-m)]\\
 &\quad+C_H[e^{-c_0M^2}+(r+R^{-1})^{3/2}].
 \end{split}}\tag{FW23}
\]

This holds uniformly over every initial event A, including R-dependent initial restrictions. First fix m,M,r and take the same H/IP-H delta-collapse limit. Then a_R tends to zero, R tends to infinity and the mixing modulus vanishes. Finally increase M and decrease r. Thus

\[
 \boxed{\text{For every fixed integer }m\ge1,\qquad
 \mathfrak D_A\{k<m\}\le\mathfrak D_{\rm all}\{k<m\}=o(1).}
 \tag{FW24}
\]

All of the finitely many original query types are covered, including SQ's branch with three local odd insertions and one distant source. This follows from comparison of the exact joint parity laws followed by the unchanged history map, without replacing that branch's six-source expression by an ordinary four-source determinant.

## 8. Retained late-index mass and a qualitative growing horizon

Keep exactly FD's parameters 0<theta<1, 0<=alpha<1-theta/2, q=alpha+theta/2<1, 0<s<1/2, Lambda_R=delta_R^{-theta}, and residual predictable region

\[
 E_{R,k}^{\rm res}=
 \{G_0(x,y)<\delta_R^q,\ Z_k<\delta_R^s\},
 \quad
 Z_k=\max_{\eta\ {\rm feasible}}g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k).
\]

FD20 supplies

\[
 \mathfrak D_A(E^{\rm res})\ge n_A-
 C_t\delta_R^{1-2s}-B_pc^{1-1/p}\delta_R^{\theta(1-1/p)}
 -C_H\delta_R^{1-q}.
 \tag{FW25}
\]

Subtract FW24 to get, for every fixed m,

\[
 \boxed{\mathfrak D_A\{k\ge m,\ E_{R,k}^{\rm res}\}\ge n_A-o(1).}
 \tag{FW26}
\]

A nonquantitative diagonal statement is also legitimate. Along the same given collapse family choose increasing real thresholds R_j tending to infinity, with R_j>=j^2, so that D_all{k<j}<=1/j whenever R>=R_j in that family. Such thresholds exist by FW24, without extracting a new collapse subsequence. Taking the thresholds strictly increasing, define m_R=max{j:R>=R_j}, with a harmless initial value before R_1. Then m_R tends to infinity, may be arranged to satisfy m_R<=sqrt(R), and

\[
 \mathfrak D_{\rm all}\{k<m_R\}\longrightarrow0,\qquad
 \mathfrak D_A\{k\ge m_R,\ E_{R,k}^{\rm res}\}\ge n_A-o(1).
 \tag{FW27}
\]

This deterministic selection depends on the already fixed family and its actual laws. It provides no explicit lower growth rate, no estimate obtained by inserting an arbitrary growing m in FW23, and no new moment/lifetime hypothesis.

Let sigma_R=inf{k>=m_R:k<nu_R, E_(R,k)^res}, with infinity for an empty set. It is a predictable-region first hit of the same original record, with a deterministic lower index cutoff. FD's conditional remaining-common-mass argument applies verbatim to this test. If n_A>=n0>0 eventually, FW27 gives

\[
 \boxed{P\{U\in A,\ m_R\le\sigma_R<\nu_R\}
 \ge\left(\frac{n0}{2B_p}\right)^{p/(p-1)}>0}
 \tag{FW28}
\]

eventually. The measure D_A is still not an event probability under P; FW28 is a separate consequence of L<=1_A xi and the original initial Holder estimate. The query region itself may also occur at time zero, as ID proves. FW28 asserts a later occurrence after a slowly growing number of queries, not that its first occurrence without the cutoff is late.

No relation is established between that query index and its spatial location, the native active pool, residual spin energy, target capacity, or covariance capture. The original surviving bottleneck is to pay the disagreement mass after this horizon or to turn it into an actual original-law active-energy capture. Neither step is supplied by a finite-window factorization.

## 9. Limit order, source scope and review boundary

The finite allocation identity, bad-total map, color bijection and FW10 are proved on finite free graphs with fixed physical sources and fixed local windows. First take the critical free outer-volume limit at these fixed data, using local parity convergence and fixed-source spin convergence. This yields a local-law inequality before the infinite-lattice Panis theorem is invoked. All full Gaussian source sums are performed at fixed real R, after any temporary source cutoff is removed by nonnegative bounds and absolute summability. Only then use the stated same-family collapse limit, with m,M,r fixed, followed by M increasing and r decreasing. FW27 is a consequence of these completed fixed-m limits, not an interchange of a growing window and a remote-source limit.

Fresh primary reading for this manuscript comprised the official Panis v2 theorem statements, followed by the complete cached LaTeX-aware text of sections 2, 3.1 and 5. Section 5's cited regular-scale, concentration, backbone and critical FK nonpercolation inputs are used at the published theorem's explicit dependency boundary; their original references were not recursively re-audited here. Proposition 3.3's d>=4 connection/one-endedness statement, high-dimensional susceptibility results and the near-critical susceptibility average are not premises. The exact ADC quantitative d>=4 theorem is not transferred to d=3.

ID was read in full, including its full source ledger; FD was read in full; SD's allocation/determinant section and initial applications were read through LF 175; SP was read through LF 220 for the exact query rule; CR was read through LF 120 for the common deterministic stopping flags; IH was read through LF 130 for the original and actual first-shift law, common support and ancillary-kernel scope. SQ was read in full to verify the previously unpaid branch and its precise scope; its partial second-query estimate is not needed to prove FW24. LM was read in full with its ledger as primary-navigation and scope context; the present proof uses the stated Panis theorem directly, not an unreviewed claim of arbitrary multisource mixing. The exact source-free window manuscript and ledger are recorded with final identities in the companion author ledger after complete reading. No source's earlier author-stage wording is changed or reinterpreted as a new review vote.

Only the new scratch manuscript and its companion ledger are written by this author. Canonical unit files, other units, frozen older manuscripts/reviews and the remote are unchanged. No numerical example catalogue, simulation or mathematical checker is used. The claims are author derivations requiring a complete nonauthor review before any adoption. They do not solve the original non-Gaussian conformal-limit problem.
