# Source-averaged sector budgets and sparse-interface current decoupling

Research date: 2026-10-05. Read baseline: `d53062e4dbc409726d931ec18d2cc0e9d6697402`. Original obligation: O3. Only the existing pro unit is writable. No original CFT obligation is completed.

The central new observation is a bound on the probability of a block's boundary source sectors in the ACTUAL nonnegative-source average. It cancels small-sector denominators in the preceding three-terminal stability estimate. It also controls the full hidden intersection, rather than only projected connectivity, when a block has a sparse interface. For free subgraphs of the critical cubic lattice with m terminals separated by distance R, both the physical normalized fourth defect and augmented collision change by at most C m(m-1)/(1+R) on removing the block, uniformly over every finite source-bearing exterior. This is not a bound for the dense boundary of an ordinary growing cubic box. No general h<=g, A<=2delta, or positive critical defect is proved.

## 1. Exact boundary-sector probabilities with the correct source average

Let H=K union J be finite zero-field pair-ferromagnetic graphs whose edge sets are disjoint and whose vertex intersection is B. Couplings are finite and nonnegative. All source weights w>=0 are on V(K), including B, and are zero on V(J) minus B. Keep hidden vertices. M=sum w_x sigma_x is the SAME source in H and K. Write v_K=E_K M^2>0. For each even subset A of B put

\[
 g_A=E_J\sigma_A,\quad k_A=E_K\sigma_A,\quad
 V_A=E_K[M^2\sigma_A],\quad
 g_\varnothing=k_\varnothing=1,\quad V_\varnothing=v_K.
 \tag{1}
\]

All g_A,k_A,V_A are nonnegative by GKS (expand M^2 using nonnegative w). Also k_A<=1 and V_A<=v_K, the latter because M^2>=0 and sigma_A<=1 POINTWISE. Define

\[
 b_J=\sum_{A\ne\varnothing,\ |A|\text{ even}}g_A,\quad
 \mathcal Z=\sum_Ag_Ak_A,\quad \mathcal V=\sum_Ag_AV_A.
 \tag{2}
\]

Empty-source current partition functions use Z_L^0=2^{-|V(L)|}Z_spin(L). Decomposing a global current by its boundary parity gives Z_H^0=Z_J^0 Z_K^0 mathcal Z and sum_xy w_xw_y Z_H^{x triangle y}=Z_J^0 Z_K^0 mathcal V. Consequently

\[
 v_H=\mathcal V/\mathcal Z,\qquad
 1\le\mathcal Z\le1+b_J,\quad
 v_K\le\mathcal V\le(1+b_J)v_K,\quad
 1\le v_H/v_K\le1+b_J.                              \tag{3}
\]

The last lower bound additionally uses ordinary GKS graph inclusion for the nonnegative source. No fourth-cumulant monotonicity is used.

Consider the source-averaged augmented pair: marks (x,y) have law w_xw_y G_H(x,y)/v_H, the first current has sources x triangle y, and the second is sourceless. Its raw density is w_xw_y times the two current weights, divided by v_H (Z_H^0)^2. This cancellation includes x=y, whose mark remains when its parity cancels. If A,D are the restricted boundary sources in J, exact factorization gives

\[
 \boxed{p^{\rm aug}_{A,D}
   =\frac{g_Ag_D V_Ak_D}{\mathcal V\mathcal Z}
   \le g_Ag_D,\qquad
   p^{\rm aug}_{\varnothing,\varnothing}
      \ge(1+b_J)^{-2}.}                              \tag{4}
\]

For the PHYSICAL experiment, average each of the two sourced currents independently with the same source. The corresponding formulas are

\[
 \boxed{p^{\rm phys}_{A,D}
   =\frac{g_Ag_D V_AV_D}{\mathcal V^2}
   \le g_Ag_D,\qquad
   p^{\rm phys}_{\varnothing,\varnothing}
      \ge(1+b_J)^{-2}.}                              \tag{5}
\]

These are probabilities, not arbitrary boundary conditions imposed on J. On the empty/empty sector the exterior experiment is EXACTLY the corresponding source-averaged experiment on K, and the interior is an independent sourceless double current on J. This follows at the unnormalized edge-weight level; it does not assume stochastic ordering of odd graphs.

A useful guard: if J is a single edge of correlation t and K consists of its isolated endpoints, conditioning on the PARTICULAR mark pair (u,v) forces the restricted first source to be uv with probability one. That is not bounded by t. For the actual source w_u=w_v=1 with repeated marks retained, the probability is t/(1+t)<=t. Thus (4) is a source-averaged result, not a fixed-endpoint assertion. Removing repeats or conditioning on distinct sources invalidates its proof.

## 2. An exterior-uniform signature norm without rare-sector division

For a source-free-interior block define its normalized double-current signature

\[
 \mathcal S_J(A,D;\pi)=\frac1{(Z_J^0)^2}
 \sum_{\partial n_1=A,\partial n_2=D}
 w_J(n_1)w_J(n_2)1_{\{\pi(n_1+n_2)|_B=\pi\}}.
 \tag{6}
\]

Its sum over pi is g_Ag_D. Let J,J' have the SAME all-even boundary spin moments g_A. Their boundary spin laws, and hence all outside spin laws after grafting into K, agree. The exterior currents and marks can be coupled identically: after summing the block, their weights depend only on g_Ag_D. Conditional partition TV in a sector is one-half the l1 difference of (6), divided by g_Ag_D. Multiplying by its TRUE sector probability in (4) cancels that denominator. Therefore

\[
 \boxed{\|\mathcal L_H(\text{projected marked partition})
       -\mathcal L_{H'}(\text{projected marked partition})\|_{TV}
 \le\frac12\sum_{A,D,\pi}|\mathcal S_J(A,D;\pi)-\mathcal S_{J'}(A,D;\pi)|.}
 \tag{7}
\]

Clip the bound at one. Zero sectors are omitted with no division. The same conclusion applies to the physical two-sourced, same-source experiment using (5). No source support or exterior volume factor is hidden in (7).

For three terminals put a=g12,b=g13,c=g23 and tau=P_J^{0,0}(123 connected). The complete table in [three-terminal-current-signature.md](three-terminal-current-signature.md), Sections 2--4, shows that changing tau at fixed a,b,c changes the empty/empty table by (2,-1,-1,-1,1)Delta tau and each of the three pair/pair tables by (-1,1)Delta tau. All other entries are unchanged. Thus (7) becomes

\[
 \boxed{TV\le\min\{1,6|\tau-\tau'|\}.}              \tag{8}
\]

The previous max(3,a^-2,b^-2,c^-2) bound remains valid; one may take the smaller bound. The new estimate removes its small-correlation singularity for the ACTUAL source mixture. It does not assert that the conditional TV in a rare pair/pair sector is small.

The finite two-visit inequality of ADC Proposition A.3 with repeated root (x=0 in its notation) yields tau<=2abc. The separately reconstructed deletion identity in the three-terminal note gives tau>=abc. Hence replacement by the spin-equivalent star has

\[
 0\le\tau-abc\le abc,\qquad TV\le6abc.              \tag{9}
\]

The star parameters sqrt(ab/c),sqrt(ac/b),sqrt(bc/a) require positive correlations; locked or disconnected cases are handled as the stated limits, not as finite couplings. Only the projected observable is covered by (8)--(9) alone.

## 3. Full hidden intersection and physical defect decoupling

Let Q_w^H be the full marked augmented-component law and

\[
 A_H=P(C_1\cap C_2\ne\varnothing),\quad
 \delta_H=\frac{-\kappa_{4,H}(M)}{2v_H^2}.
\]

Delta is the meeting probability in the physical experiment of (5), by ordinary switching. Define two quantities depending ONLY on J and B:

\[
 q_J=\sum_{\{u,v\}\subset B}g_{uv}^2,\qquad
 I_J=\sum_{u\ne v\in B}\sum_{x\in V(J)\setminus B}
               G_J(u,x)^2G_J(v,x)^2.                  \tag{10}
\]

Both may exceed one; use the positive part below. Under a sourceless double current, P(u connected v)=g_uv^2, so q_J bounds the probability that any two terminals join.

For TWO independent sourceless double-current samples, independence and switching give

\[
 P(\exists u\ne v\in B,x\in V(J)\setminus B:
       u\leftrightarrow x\text{ in sample 1},
       v\leftrightarrow x\text{ in sample 2})\le I_J. \tag{11}
\]

This includes every interior vertex, regardless of loops or how far the currents wander within J. If two full marked clusters meet only inside J while their exterior projections are disjoint, follow a path back to its last entrance from B in each sample. These two terminals must be different, or the projections would already meet. Thus (11) covers every hidden meeting on the empty-sector event; no rooted component is artificially truncated at a chosen exploration radius.

**Theorem 1 (finite decoupling).** For every source-bearing exterior K described in Section 1,

\[
 \boxed{|\delta_H-\delta_K|
 \le e_\delta:=1-\frac{(1-q_J)_+}{(1+b_J)^2},}       \tag{12}
\]
\[
 \boxed{|A_H-A_K|
 \le e_A:=1-\frac{(1-2q_J-I_J)_+}{(1+b_J)^4}.}       \tag{13}
\]

Proof of (12): the event that both restricted currents are empty-source has probability at least (1+b_J)^-2 by (5). Conditional on it, couple the outside two-sourced experiment identically with that of K. Except when two block terminals join (probability at most q_J), block components cannot change outside meeting. On the remaining probability mass couple K independently. The comparison experiment has its correct marginal on both branches of the coupling. The failure bound is (12).

For (13) apply (4) to both independently sampled augmented pairs. All four restricted source sectors are empty with probability at least (1+b_J)^-4. Conditional on this event the two outside augmented experiments have exactly the independent laws on K. A failure can only occur through boundary joining in either interior sample, with combined probability at most 2q_J, or a hidden meeting in (11). This gives (13). The comparison is of full A, not only its projection. The powers two and four come from different experiments and are not interchanged.

All source weights are unchanged, but delta_H and delta_K use their own true variances. To retain the ORIGINAL H denominator, (3), 0<=delta_K<=1 and (12) imply explicitly

\[
 \boxed{\frac{|D_H-D_K|}{2v_H^2}
       \le e_\delta+1-(1+b_J)^{-2},\qquad
       D_L=-\kappa_{4,L}(M).}                        \tag{14}
\]

This is an absolute continuity estimate, NOT raw cumulant monotonicity under deletion. It remains valid with arbitrary source size and arbitrary nonnegative couplings in K.

Also, within H alone, full collision minus collision on V(K) is between zero and

\[
 \min\{1,\ 1-(1+b_J)^{-4}+I_J\}.                     \tag{15}
\]

No q_J is needed here: same-sample boundary joins are already included in the actual projected observable. Equations (12)--(15) are exact finite bounds, not statements that their right sides must be small in a general graph.

## 4. A native critical-lattice interface estimate

Suppose J is ANY finite free nearest-neighbour subgraph of Z^3 with edge couplings no greater than the exact beta_c. Let its m>=2 distinct terminals be pairwise at maximum-norm distance at least R>=1. The exterior K may still be any finite ferromagnet sharing exactly these terminals and no edges.

The established critical pointwise infrared bound, ADC (5.36) in d=3, and GKS domination of J by the critical free lattice give a model constant C0 with

\[
 0\le G_J(x,y)\le C_0/(1+|x-y|_\infty).             \tag{16}
\]

No numerical beta_c, critical exponent, covariance tangent or high-dimensional Gaussian theorem is used. Standard recursive Wick domination bounds every even g_A by its pairing sum. With M=m(m-1)/2 and epsilon=C0/(1+R), counting matchings as subsets of the M possible terminal pairs gives

\[
 1+b_J\le\sum_{k\ge0}\frac{(M\epsilon)^k}{k!}
          =e^{M\epsilon},\qquad q_J\le M\epsilon^2. \tag{17}
\]

No extra factorial in m is hidden in the exponential. This remains useful when m grows and m^2/R is small.

The elementary lattice convolution satisfies

\[
 \sum_{x\in\mathbb Z^3}\frac1{(1+|x-u|)^2(1+|x-v|)^2}
                  \le\frac{C_1}{1+|u-v|}.           \tag{18}
\]

For completeness, put r=|u-v|>=1. In each ball of radius r/2 about u or v, the distant factor is O(r^-2) and the sum of the nearer factor is O(r), giving O(r^-1). In the region within distance 2r of u but outside those balls, there are O(r^3) points and each product is O(r^-4). In the remaining dyadic shells of radius L>=2r, both distances are comparable to L, giving O(L^-1) per shell and a convergent sum O(r^-1). Maximum-norm shell counts (2n+1)^3-(2n-1)^3=24n^2+2 retain x=u,v and the small-distance regularizers. Consequently

\[
 I_J\le\frac{C_2m(m-1)}{1+R}.                       \tag{19}
\]

Combining (12)--(19), using 1-e^-x<=x and clipping at one, proves

\[
 \boxed{|\delta_H-\delta_K|+|A_H-A_K|
       \le\min\{2,\ C\,m(m-1)/(1+R)\}.}            \tag{20}
\]

The same O(m(m-1)/(1+R)) estimate holds for (14) and (15), with their own fixed constants. Thus a source-free critical block with finitely many widely separated ports, or with m=o(sqrt R), cannot produce an order-one source-normalized change in these observables, regardless of the size or source distribution of its exterior. This is an actual finite critical-lattice-subgraph theorem. It says nothing small for the ordinary dense boundary of a growing cubic box, where nearest boundary vertices have R=1.

For the preceding TWO-terminal parameter h_J, its defining two separation events have probability (1-g_J^2)^2. Dropping those events in the numerator and applying the oriented version of (11) gives

\[
 h_J\le\min\left\{1,
 \frac{\sum_{x\notin\{u,v\}}G_J(u,x)^2G_J(v,x)^2}{(1-g_J^2)^2}\right\}.
 \tag{21}
\]

Hence h_J<=C/(1+R) for all sufficiently separated native ports, uniformly in the rest of J. This does NOT compare h_J with g_J, which may decay faster. In particular the previous decorated-chain criterion h>hcrit(g)>=1/2 cannot be met by this class once R is sufficiently large. It could still be met by other blocks; none is constructed here.

For THREE native separated terminals, (9) improves the projected spin-equivalent replacement error to TV<=C/(1+R)^3 with NO lower bound or comparability requirement on a,b,c. It follows from their individual upper bounds in (16); the prior inverse-square sector estimate could not give this conclusion when one correlation was very small.

## 5. Infinite exteriors, limitations, and research decision

The bounds (12),(14),(20) for the PHYSICAL defect pass to an increasing infinite free exterior with each finite source and block held fixed, using convergence of finite spin moments. Uniform constants permit applying the resulting statement to each separately chosen finite source/block. For full A one additionally needs convergence of complete rooted current components; this note does not infer it from spin convergence alone. In the exact critical lattice, the separately proved fixed-source current exhaustion result supplies that premise where the glued graph is the actual lattice. No unproved infinite-volume contact construction is used in the native finite theorem (20).

Removing a large ordinary cubic region has a dense, many-terminal boundary, and generally removes some of a distributed source as well. Both facts are outside the small-error regime just proved. No iteration over ordinary critical boxes, no fixed-power normalization, and no positive scale-uniform original fourth defect follow. Three-terminal projected accuracy alone still does not identify the full internal contact kernel; (13) is a quantitative bypass in the sparse-interface regime, not its exact reconstruction.

The bounded general h<=g investigation found no certified counterexample and no proof. Exploratory floating-point checks are not dependencies or theorem evidence. The established source-averaged budgets above replace that unsuccessful general-bound attempt with a native geometric estimate. After the recent interface-only batches, the active route should return to dense-interface parity/contact control or direct two-sourced-current meeting. Further sparse decorations or improved constants alone do not satisfy O3.

## 6. Verification and sources

The checker independently sums finite spin configurations for g_A,k_A,V_A and enumerates joint five-state edge assignments to check the boundary-sector probabilities of BOTH source experiments. It checks full induced-subgraph current laws, actual projected/full collisions, physical defects, original-denominator errors and the sharp difference between fixed endpoints and the source average. Three-port tests compare actual normalized signature contraction against (8), including zero sectors. Finite arithmetic uses rational numbers; general all-size conclusions rest on the proof, not on parameter samples.

Primary inputs: Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3.1 (switching), Appendix A.1 (component factorization), Proposition A.3 (one/two visits), and (5.36) plus the critical extension in Theorem 5.6. Ordinary GKS and recursive Wick domination are used only in their zero-field ferromagnetic finite scopes. The three-terminal table and its deletion lower bound are rechecked dependencies from the existing note. No CJN coupling-monotonicity, independent-agent, formal or literature-priority certification is asserted.
