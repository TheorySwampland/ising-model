# A paid second-query subclass and the remaining local multi-source determinant

Ising 3.3.1, 2026-10-09 UTC. Bounded scratch author attempt by /root/p26_allocation. Root proposed testing ordinary finite-deletion fourth-defect comparison and supplied the order-safe choice of the first color answer used below. The remote-endpoint payment and the calculations are author work, not an independent review. This manuscript depends on the frozen P37 ID inputs on exactly their stated H/IP-H scope. It does not change any frozen author or review file.

There is a genuine, but limited, extension of ID's initial mismatch estimate: the actual second query has vanishing mismatch mass on the subclass where the first second-color answer is even and the next query occurs at the other original, distant generating endpoint. This subclass need not have positive occupation. An ordinary four-point defect also has a uniform comparison after finitely many edge deletions. That comparison alone does not pay every second query. A legal, positively occupied common-prefix branch of the original policy instead leaves the six-source expression SQ16 below. The expression is an exact unpaid quantity, not a counterexample to its possible smallness.

## 1. Unchanged experiment and notation

Keep the original critical nearest-neighbor cubic free state, coupling beta_c and t=tanh(beta_c), the original four physical marks U=(a,b,x,y), full Gaussian weights w_R, product mark law P_U, proper first-shift finite measure N1, nominal NS order and original CR stop nu. The first color begins with source a triangle b, the second with empty source; the shifted experiment changes the first source by X=x triangle y. All queries reveal both color parities. The edge and vertex orders are the actual fixed orders chosen before the experiment.

Use the frozen ID notation a_R=Theta_R/R^3, V=V_R, delta=delta_R and E=E_(M,r,R). On E all marks have sup-norm at most MR and all six distinct label pairs are separated by at least rR. At fixed M,r, ID gives original-lattice bounds

\[
 c_{H,M}a_R\le G(u-v)\le C_{H,r}a_R,
 \quad |G(u-v+h)-G(u-v)|\le C_{H,r}a_R/R,
 \quad |h|_1=1,
 \tag{SQ1}
\]

whenever the displayed displacements stay within the corresponding compact macro annulus. Changing a mark by at most two nearest-neighbor steps is allowed after increasing the fixed constants. Also a_R<=C delta, R tends to infinity along a deficit-collapse family, and

\[
 \sum_{a,b,x,y}w_aw_bw_xw_yU_{4,G}(a,b,x,y)=2\delta V^2,
 \quad \Gamma(E^c)\le C_H[e^{-cM^2}+(r+R^{-1})^{3/2}].
 \tag{SQ2}
\]

Here U4 is the nonnegative sum of the three Wick pairings minus the four-spin correlation, with all repeated labels retained in the complete sums. No spatial regularity on a deleted graph is presumed.

FD's all-common alive density L_k satisfies L_k<=R_k, starts from Gamma against P, and has mismatch measure

\[
 \mathfrak D_A(B)=E_P\sum_{k<\nu}L_k v_k\mathbf1_B,
 \qquad v_k=\operatorname{TV}(Q_k,P_k).
 \tag{SQ3}
\]

In particular an upper bound on the actual N1-weighted k=1 contribution bounds the actual common-prefix contribution. Initial-event mass domination gives D_all(k=1,U notin E)<=Gamma(E^c). No lifetime bound is used.

## 2. Ordinary fourth-defect comparison under finite edge deletion

This section is a self-contained current allocation consequence. It concerns ordinary spin correlations, not a source-conditioned or color-restricted law.

On a finite free graph retaining all vertices, use factorial-current partitions Z_A(G). For a total integer current N of boundary B, let k(N) count every support component, including isolated vertices, and let

\[
 h(N)=2^{|N|-|V(G)|+k(N)},\qquad
 F_C(N)=\{C\text{ has even cardinality in every support component}\}.
\]

The edge-copy allocation identity, proved in SD3, is

\[
 Z_C(G)Z_{B\triangle C}(G)
 =\sum_{\partial N=B}w_G(N)h(N)\mathbf1_{F_C(N)}.
 \tag{SQ4}
\]

For four physical labels a,b,x,y put B=a triangle b triangle x triangle y. Every support component contains an even number of these four label indices, counting repetitions. Their distribution is therefore either all four in one component or a split into two pairs of label indices. In the first case all three indicators F_(a triangle b), F_(a triangle x), F_(a triangle y) equal one. In the second case exactly one equals one. This statement remains true when positions coincide: coincident label indices belong to the same support component and cannot split between components. F_empty equals one in either case. Subtracting the four-spin product Z_empty Z_B from the three paired products gives

\[
 \boxed{U_{4,G}(a,b,x,y)
 =\frac{2}{Z_\varnothing(G)^2}
 \sum_{\partial N=B}w_G(N)h(N)
 \mathbf1_{\{a,b,x,y\text{ lie in one support component of }N\}}.}
 \tag{SQ5}
\]

Now let F be any finite set of edges and H=G minus F. In the numerator SQ5 for H, the allowed currents are exactly those in the G sum having N_f=0 on F. Their weights, support components and h(N) are identical. For the factorial vacuum partition,

\[
 \frac{Z_\varnothing(H)}{Z_\varnothing(G)}
 =\left\langle e^{-\sum_{f=ij\in F}J_f\sigma_i\sigma_j}\right\rangle_G
 \ge e^{-\sum_{f\in F}J_f}.
\]

Consequently

\[
 \boxed{0\le U_{4,G\setminus F}(a,b,x,y)
 \le e^{2\sum_{f\in F}J_f}U_{4,G}(a,b,x,y).}
 \tag{SQ6}
\]

At the critical uniform coupling and |F|<=m, the constant is at most exp(2 beta_c m). The inequality passes to fixed finite deletions of the critical free lattice by fixed-source free-box exhaustion and the bounded local spin tilt. It also applies pointwise when F is selected by a record. This last observation does not identify the color-restricted cylinder numerator with the ordinary SQ5 numerator. In particular SQ6 is not a claim of factor-one monotonicity, does not use a legacy CJN label, and does not remove individual color-parity constraints from an actual prefix.

## 3. The exact first-prefix mass and next local determinant

Let c0 be the initially selected charged vertex and d the other original generating endpoint, so {c0,d}={a,b} and c0 precedes d in the prescribed vertex order. The first queried edge is f=(c0,c1). Write H=G minus f, d_f=1+t g_H(c0,c1), and let eta,zeta be its first- and second-color parity answers. Put c_eta=c0 for eta=0 and c_eta=c1 for eta=1. The residual sources are

\[
 S_1=c_\eta\triangle d,
 \qquad S_2=\begin{cases}\varnothing,&\zeta=0,\\c0\triangle c1,&\zeta=1.\end{cases}
\]

The exact original first-prefix cylinder from PC2 and its proper first-shift counterpart PC3 give

\[
 \boxed{N1(U,\eta,\zeta)
 =\frac{w_{c0}w_dw_xw_y}{V^2}
   \frac{t^{\eta+\zeta}}{d_f^2}
   g_H(S_1\triangle X)g_H(S_2).}
 \tag{SQ7}
\]

All actual initial-query and next-query reachability masks remain understood when this is used as a reached-prefix mass. They can be dropped only for a nonnegative upper bound. The second color is common to both conditional next-answer laws, but its factor g_H(S2) in SQ7 is not discarded as an equality.

At any next query e on H, restoring that query edge in its two source columns gives ID21:

\[
 \boxed{v_1=\frac{t}{1-t^2}
 \frac{|g_H(S_1)g_H(S_1\triangle\partial e\triangle X)
       -g_H(S_1\triangle\partial e)g_H(S_1\triangle X)|}
 {g_H(S_1)g_H(S_1\triangle X)}.}
 \tag{SQ8}
\]

This formula concerns the actual H, and it is not the application of total-current switching to a color-constrained cylinder. All denominators in the cases below are positive by finite paths.

## 4. A paid actual subclass at the second query

Let J be the predictable k=1 subclass on which zeta=0 and the next actual query is e=(d,z), with z an original neighbor of d. On E and sufficiently large R this edge is distinct from f, and z differs from c0,c1,x,y. No assumption is made that J has positive probability for a particular prescribed order. If it is empty the bound remains valid. In fact eta=0 cannot choose d next since c0 precedes d; retaining both eta values in the upper sum only enlarges it.

Put c=c_eta and let c' be the other endpoint of f. Use full undeleted-lattice correlations to define

\[
 D_f=1-tG(c-c')\in[1-t,1],\qquad
 A(j)=G(c-j)-tG(c'-j),
\]
\[
 F(j,x,y)=g_G(c,j,x,y)-t g_G(c',j,x,y).
 \tag{SQ9}
\]

The exact one-edge deletion tilt gives g_H(c,j)=A(j)/D_f and g_H(c,j,x,y)=F(j,x,y)/D_f. On E, SQ1 and c,c' being neighbors imply

\[
 A(d)\ge c_{H,M,r,t}a_R,\quad
 |A(z)-A(d)|\le C_{H,M,r,t}a_R/R,
 \quad A(x),A(y)\le C_{H,r,t}a_R.
\]

Indeed A(d)=(1-t)G(c-d)+t[G(c-d)-G(c'-d)] and the last difference is O(a_R/R). Define lambda=A(z)/A(d). Then |lambda-1|<=C/R. Moreover lambda<=1/t exactly, by GKS on the present edge dz in H: g_H(c,d)>=g_H(c,z)g_H(d,z)>=t g_H(c,z).

Since S2 is empty on J, multiplying SQ8 by SQ7 yields the exact nonnegative next-step upper envelope

\[
 N1(U,\eta,0)v_1
 =\frac{w_{c0}w_dw_xw_y}{V^2}
 \frac{t^{\eta+1}}{(1-t^2)d_f^2D_f}
 \left|F(z,x,y)-\lambda F(d,x,y)\right|.
 \tag{SQ10}
\]

Expand only original-lattice four-spin correlations using U4. With

\[
 B(j,x,y)=U_{4,G}(c,j,x,y)-tU_{4,G}(c',j,x,y),
\]

one obtains

\[
 F(j,x,y)=A(j)G(x-y)+A(x)G(j-y)+A(y)G(j-x)-B(j,x,y).
 \tag{SQ11}
\]

The first Wick pairing cancels exactly in F(z)-lambda F(d). The two remaining Wick terms are

\[
 A(x)[G(z-y)-\lambda G(d-y)]
 +A(y)[G(z-x)-\lambda G(d-x)],
\]

whose absolute value is O_(H,M,r,t)(a_R^2/R) by SQ1. Their full Gaussian weighted sum divided by V^2 is O(1/R), since W_R^4/V^2<=C/a_R^2. The remaining absolute error is at most

\[
 U_4(c,z,x,y)+tU_4(c',z,x,y)
 +\lambda U_4(c,d,x,y)+\lambda t U_4(c',d,x,y).
 \tag{SQ12}
\]

There are at most 2 selected original endpoints, 6 first directions, 2 first-color answers and 6 second directions. Partition the actual J event among these at most 144 choices, and drop each resulting nonnegative selection mask. Each displayed U4 has moved at most two original marks by one site. On the original compact sector the ratio of each old Gaussian weight to its moved weight is at most e for large R, so the product ratio is at most e^2. After changing summation variables, drop the sector and use the full contraction SQ2. This bounds SQ12's contribution by C_t delta. The prefactor in SQ10 is uniformly at most t/[(1-t^2)(1-t)], d_f>=1, and lambda<=1/t. For instance the deliberately loose constant C_t=1152 e^2/[(1-t^2)(1-t)] suffices for the defect contribution.

Thus the actual original common-prefix mass obeys

\[
 \boxed{\mathfrak D_{\rm all}(k=1,J,E)
 \le C_t\delta_R+C_{H,M,r,t}/R.}
 \tag{SQ13}
\]

Using initial mass domination outside E proves the full-mark bound with the additional term C_H[e^(-cM^2)+(r+R^-1)^(3/2)]. First take the same H/IP-H deficit-collapse limit at fixed M,r, then M to infinity and r to zero. In particular

\[
 \boxed{\mathfrak D_A(k=1,J)=o(1)}
 \tag{SQ14}
\]

uniformly over initial events A. The proof used the exact first-prefix mass, including both colors, and did not condition or renormalize the four-mark source prior. SQ6 is not needed for this subclass payment; it is a separate verified boundary for the suggested finite-deletion mechanism.

## 5. An actual original-policy branch left outside the payment

The source need not remain incident to the next query. This fact must be checked against the prescribed order, not inferred from a drawing or from geometric nearness.

Let r be the earlier of c0,c1 in that order and s the later. Choose the first-color answer eta=1 if r=c0 and eta=0 if r=c1. Choose zeta=1. Then the actual residual sources are

\[
 S_1=s\triangle d,\qquad S_2=r\triangle s.
 \tag{SQ15}
\]

Since r is no later than c0 and c0 precedes d, r is the earliest charged vertex. It is not in S1. The next actual unread edge is consequently e=(r,z), where z is its prescribed first unread neighbor. It cannot equal s, because f has already been read. On E for large R it cannot equal d,x,y. Thus the odd first-color answer at this second query has four original sources s,d,r,z, and six shifted sources s,d,r,z,x,y. No modification of the policy is involved.

This branch has a positive common-prefix exposure weight, uniformly in the distant marks. In G minus f there is a three-edge plaquette path between r and s, so g_H(r,s)>=t^3. GKS, applied in both directions, gives for every feasible even source C

\[
 t^3\le g_H(C\triangle r\triangle s)/g_H(C)\le t^{-3}.
\]

Therefore both first-edge answer probabilities, under both the original and the first-shift first-color laws, are at least c_t=t^4/(1+t^4). The second-color odd answer also has probability at least c_t. Hence the chosen common first-answer subkernel has mass at least c_t^2. This is the actual min(P,Q) first-answer kernel; no future answer is selected in claiming the prefix exposure.

For completeness, on E this prefix and its second query pass the original CR tests for sufficiently large R along the same collapse family. Initially xi=g_G(abxy)/(G(ab)G(xy)) is bounded by a fixed C_(H,M,r) using Wick and SQ1. After either first answer, the original first source is a distant pair with g_H(c_eta,d)>=c a_R by SQ9, while g_H(c_eta,d,x,y)<=g_G(c_eta,d,x,y)<=C a_R^2. Thus R1<=C_(H,M,r,t), whereas the CR cap Lambda tends to infinity. Removing either of the first two local edges lowers the ordinary target covariance by at most C_t times the two cross-products of local-to-target correlations, hence by C_(H,M,r,t)a_R^2. To verify this last claim directly, for any graph K and present edge ij the deletion tilt gives

\[
 G_K(x,y)-G_{K-ij}(x,y)
 =\frac{t\,[g_K(i,j,x,y)-G_K(i,j)G_K(x,y)]}{1-tG_K(i,j)}
 \le\frac{t}{1-t}[G_K(i,x)G_K(j,y)+G_K(i,y)G_K(j,x)].
\]

GKS bounds the K correlations by the original lattice ones, and SQ1 applies because i,j are within two steps of c0. Relative to G0(x,y)>=c a_R the loss from the two deletions is O(a_R), so both prospective covariance guards pass. The distant d remains a residual source, preventing ordinary completion. Deleting these two cubic edges does not separate targets: each deleted edge has an elementary plaquette detour avoiding the other one, so the full lattice minus those edges is connected. These verifications give nu>1 on the chosen prefix. Consequently its common alive exposure, summed over E, is at least c_t^2 Gamma(E). This is not a lower bound on its mismatch loss.

Substitute SQ15 in SQ7-SQ8. The exact N1-weighted next local TV is

\[
 \boxed{\begin{split}
 N1(U,\eta,1)v_1
 ={}&\frac{w_{c0}w_dw_xw_y}{V^2}
 \frac{t^{\eta+2}}{(1-t^2)d_f^2}\,g_H(r,s)\\
 &\times\left|g_H(s,d,r,z,x,y)
 -\frac{g_H(s,d,r,z)}{g_H(s,d)}g_H(s,d,x,y)\right|.
 \end{split}}\tag{SQ16}
\]

All correlations here are on the actual single-edge-deleted graph H; its local g_H(r,s)>=t^3 factor cannot supply smallness. The actual all-common loss is bounded above by SQ16, because L1<=R1. The difference in SQ16 is a six-source response minus a four-source/pair-source ratio times a four-source response. SQ6 controls ordinary four-label defects, not this expression with three nearby odd-source insertions and its distant-source denominator. Forgetting the first-color and second-color prefix restrictions to replace SQ16 by the ordinary two-current U4 sum has not been justified. A Wick expansion with repeated local insertions would still require control of the local odd insertion response relative to g_H(s,d); the four-macroscopic-mark Gaussian contraction SQ2 does not itself state such a bound.

Equations SQ13-SQ16 delimit this attempt. No assertion is made that SQ16 is bounded away from zero, that its summed mass fails to vanish, or that every fixed finite number of queries cannot be paid. Conversely neither all of k=1 nor every k<=m has been paid. No IIC mixing theorem, local-operator expansion, parity-only substitute, alternative source law or conditional independence across colors is assumed to bridge that gap.

## 6. Limit order, source identity and conclusion of this attempt

SQ4-SQ12 and SQ16 are initially identities or inequalities on finite free graphs with all relevant edges and paths present. For each fixed finite tuple and finite deletion set, use the existing IH/KS fixed-source critical passage. The local deletion tilt is bounded and positive; every source denominator used here is strictly positive by finite paths. This gives the formulas on the actual infinite critical graph. The unchanged policy and CR masks are then evaluated on that graph, rather than passed through an unproved continuity assertion for threshold events.

At each fixed R, the complete Gaussian four-mark sums converge absolutely. Nonnegative upper bounds, the finite case split, and SQ2 justify full-source summation and removal of any temporary source cutoff. Only then take delta_R to zero along the same fixed-coupling H/IP-H family, followed by the explicitly sequential macro-sector limits. Finite-deletion SQ6 requires no H assumption; the scale-uniform payment SQ13 does. No expected stopping time, growing-prefix uniformity, or infinite difference of signed expectations is used.

The frozen P37 ID proof is a separately authored candidate under independent review; this manuscript uses its exact stated ingredients and does not invent a prior PASS for them. FD, IH, KS and SD are the exact previously read source versions identified in the ledger; SD's prior independent review is not a review of the present calculations. Fresh complete rereading for this task covered ID and the bounded PC calculation. Fresh selected rereading covered SD1-160 and SP1-200. Older selected finite-bond and Ursell files served only to locate the deletion idea; no flagged legacy theorem is adopted. No new primary-paper result is used, and a pending external-paper investigation by another author is not presumed established.

Only this scratch manuscript and its source ledger are written. All canonical files, other units, remote state, and existing frozen author/review bytes remain unchanged. The original non-Gaussian conformal-limit target, the original active-energy capture, all-query fixed-horizon mismatch payment and O1-O5 remain open.
