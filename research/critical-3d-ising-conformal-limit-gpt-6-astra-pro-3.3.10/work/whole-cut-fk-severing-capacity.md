# Whole-cut FK severing identity and an exact fresh-RI pivotal-capacity lower bound

Candidate scope: new author-side finite-graph formation, offered as B53; no independent review yet. Writer: /root/critical_profile_quantitative. Root reconstructed the whole-cut identity after receiving the writer's derivation and requested the complete finite proof and limit boundaries, so root is coformation with zero independent votes. All B51 and earlier frozen objects remain unchanged.

## C0. Result and limitations

For any finite zero-field ferromagnetic Ising graph with finite nonnegative couplings, any deterministic vertex cut, and any nonnegative source vanishing on that cut, the retained-source variance loss equals the expected source mass severed in the original FK configuration plus a nonnegative conditioning term. This is an exact whole-cut statement on the supplied actual graph, not a monotonicity assertion for local thermal responses.

For an independent ordinary RI cut, an internal vertex-pivotal set gives an explicit lower bound through a difference of two avoidance probabilities. The endpoint-vacancy restriction is retained exactly. Pivotal hitting is only a sufficient severing event; simultaneous cuts can sever a cycle with no single pivotal vertex. No positive original-variance-scale lower bound for the needed FK pivotal or separator geometry is proved here.

## C1. Finite graph, fixed cut, and source

Let H=(V,E) be finite with Ising weight proportional to exp(sum_e kappa_e sigma_e), 0<=kappa_e<infinity, zero external field. All vertices may be embedded in Z^3; that embedding is needed only when RI is introduced below. Let C be a fixed subset of V, H'=H-C, and z_v>=0 with z_v=0 for v in C.

Write U=sum_v z_v sigma_v and

d_C^H(z)=G_H(z,z)-G_H'(z,z)>=0.

The source is held fixed in this identity. The last inequality follows from entrywise GKS. Isolated vertices and disconnected graphs are allowed. In the applications below the source is allowed to depend on the cut only after this identity has been established separately for each fixed cut.

Let phi_H be free FK with q=2 and p_e=1-exp(-2kappa_e). For omega drawn from phi_H, let omega' be its restriction to edges whose endpoints both lie in V\C. Put

A(omega)=sum over original omega-clusters K of (sum_{x in K} z_x)^2,
T_C(omega)=sum over omega'-clusters L of (sum_{x in L} z_x)^2.

Including removed vertices as isolated zero-mass clusters in the second sum has no effect. Let B_C be the event that every edge incident to C is closed.

## C2. Conditioning on closed cut edges gives the exact free deleted graph

The event B_C has positive probability: every p_e<1, and the all-closed configuration has positive FK weight. On B_C, the vertices in C are isolated. In the FK weight, their factor 2^|C| and the closed-edge factors for incident edges are constants independent of the remaining configuration. What remains, after normalization, is exactly free FK on H'.

Consequently, using finite independent cluster signs,

G_H(z,z)=phi_H(A),
G_H'(z,z)=phi_H(T_C | B_C).

This conditional law is derived from its finite weights; no assertion about an infinite zero-probability conditioning event is made. Edges of zero coupling are harmless deterministic closed edges.

## C3. Exact whole-cut decomposition and both nonnegative terms

Subtract the two formulas in C2 and insert phi_H(T_C):

d_C^H(z)
 = phi_H(A-T_C)
   - Cov_phi_H(T_C,1_B_C)/phi_H(B_C).              (C3)

The first term is nonnegative pointwise. Deleting vertices and their incident edges only splits each original cluster, and z vanishes on the deleted vertices. If its retained component masses are a_1,...,a_k, its contribution to A-T_C is

(sum_i a_i)^2-sum_i a_i^2=2 sum_{i<j} a_i a_j>=0.

The observable T_C is increasing in the original edge configuration: adding an edge inside H' either changes nothing or merges two retained clusters and adds twice their nonnegative source-mass product; adding an edge incident to C does not change T_C. The event B_C is decreasing. Finite FK positive association therefore gives Cov(T_C,1_B_C)<=0. This proves that the second term of C3 is nonnegative as well.

Equivalently, defining x<->y in omega and x<->'y using omega' only,

phi_H(A-T_C)
 = sum_{x,y in V\C} z_x z_y
   phi_H(x<->y, x not<->'y).                      (C4)

The sum is ordered. Its diagonal terms vanish. Thus C3 gives a rigorous severing lower bound C4 for the full retained-source variance loss, with no negative four-point correction and no replacement of the supplied graph by a pristine response.

The identity holds for signed z algebraically, but neither of these positivity arguments is asserted for signed sources. If C is empty or z is zero, it reduces to zero on both sides. If C=V, the imposed vanishing source is zero.

## C4. Independent RI cut: first fix each cut, then average

Now let V be a finite subset of Z^3 and let w_x>=0 be deterministic observable weights. Conditional on the entire past, H and w may instead be fixed values of past-measurable objects. Introduce a fresh ordinary RI increment I of level u>0 independent of that entire past. Its normalization is the original one: rate-one-per-directed-nearest-neighbor Laplacian, g=(-Delta)^(-1), and

P(I avoids K)=exp[-u cap_g(K)]

for every finite K in Z^3. This is RI in the ambient full lattice, not RI on H.

For each realized cut C=I intersect V, apply C3 with z=z_C=w 1_(V\C), and only then average over I. Draw the fresh finite FK law phi_H independently of this increment, conditional on the past. C4 then gives

E_I d_(I intersect V)^H(w 1_(V\I))
 >= sum_{x,y in V} w_x w_y
    E_phi_H P_I(x,y notin I;
                 x<->y in omega;
                 x not<->y in omega after I is removed).             (C5)

In this notation the middle connectivity event depends only on omega; the conditional RI probability is understood to be zero if it fails. Formula C5 keeps the actual post-cut source. No source derivative or conditional-law identification inside an already explored RI increment is used.

## C5. Internal pivotal vertices and the exact capacity difference

For fixed omega with x<->y and x!=y, define the finite internal vertex-pivotal set

P_xy(omega)={v in V\{x,y}: deleting v from omega disconnects x from y}.

If x and y are not connected, set P_xy empty. Conditional on omega, the set P_xy is independent of the fresh increment. If I avoids {x,y} and hits at least one vertex of P_xy, then deleting all of I necessarily disconnects x from y. This is a sufficient event only.

Let E_xy={x,y}. The exact probability of that event is

P_I(I avoids E_xy, I hits P_xy)
 = exp[-u cap_g(E_xy)]
   -exp[-u cap_g(E_xy union P_xy)].                (C6)

Indeed the event is the difference of avoiding E_xy and avoiding E_xy union P_xy. It does not factor an avoidance probability and a hit probability, and it uses no independence between occupations at different sites. It is nonnegative by capacity monotonicity and zero when P_xy is empty.

Combining C5 and C6 yields the finite lower bound

E_I d_(I intersect V)^H(w 1_(V\I))
 >= sum_{x!=y} w_x w_y phi_H[
      1_(x<->y) {
        exp[-u cap_g({x,y})]
        -exp[-u cap_g({x,y} union P_xy)]
      } ].                                        (C7)

Every capacity in C7 is the ambient-lattice capacity of the displayed finite vertex set. The set P_xy depends on the FK sample; its dependence is frozen before applying the RI law. C7 is valid in each actual finite graph determined by the past, with no averaging substitution for that graph.

## C6. Why pivotal hitting is not the severing event

Consider the induced unit square in Z^2, take opposite corners x,y, and let a,b be the other two corners. In the FK configuration with all four cycle edges open, neither a nor b is individually pivotal for x,y: removing either leaves the other path. Thus P_xy is empty.

Nevertheless, the deterministic cut {a,b} disconnects x and y while keeping both endpoints. The all-open configuration has positive probability at any strictly positive finite coupling. This exhibits a contribution to C4 that the pivotal lower bound omits. It prohibits interpreting C7 as an exact representation of C5 or of the response, and does not rely on any statement about RI probabilities for that particular cut.

Likewise, merely hitting an FK cluster need not disconnect any prescribed source pair. No replacement of P_xy by the whole connected cluster, or of its capacity by a high-potential-site capacity, is justified here.

## C7. Free-box passage to a genuine infinite domain, without inventing an infinite pivotal law

Fix a real R>0 and the original full Gaussian w_R on Z^3. Let D be any fixed or past-measurable surviving induced domain, with G_D defined as its free induced-box two-point limit. Put H_N=D intersect J_N with its induced edges, and use the same full ambient RI increment I at every N. Define

z_N=w_R 1_(H_N\I),
d_N=G_(H_N)(z_N,z_N)-G_(H_N\I)(z_N,z_N),

z_infinity=w_R 1_(D\I),
d_infinity=G_D(z_infinity,z_infinity)
           -G_(D\I)(z_infinity,z_infinity).

For each fixed D and I, GKS and the definition of the free limits give convergence of both quadratic forms separately: correlations at fixed retained x,y increase to the respective free-domain values; the nonnegative Gaussian sums then converge by monotone convergence. Each form is bounded by (sum_x w_R(x))^2. Therefore d_N tends to d_infinity. No assertion that the difference d_N itself is monotone is needed.

For the original critical ambient model the stronger bound 0<=d_N<=V_R holds by domain comparison. Thus conditional dominated convergence, or ordinary dominated convergence when D is random, gives E_I d_N -> E_I d_infinity, and the same after averaging the past. These statements use the already defined free-domain correlations, finite GKS, and summability of the complete Gaussian. They require no uniform convergence rate in N or R.

Let B_N(D) denote the right side of C7 for H_N and weights w_R on H_N. Applying the finite bound at every N and then the preceding scalar convergence gives

E_I d_infinity >= limsup_(N->infinity) B_N(D).      (C8)

After averaging a random past one may safely state
E_(past,I) d_infinity >= limsup_N E_past B_N(D).
This follows from the inequalities between finite expectations and their convergent left sides; no expectation/limsup exchange is claimed.

C8 keeps its FK law and pivotal sets finite at every N. It does not assert that the B_N are monotone, that they have a limit, or that a global infinite-volume pivotal event is the limit of finite events. No infinite-cut conditioning on B_C is attempted. If another convention for an infinite-domain state were used, its identification with these free induced-box limits would be an additional required interface; in the present route these are the adopted domain correlations.

If D is the domain after an earlier RI increment and I is the independent next increment, the original total-cut retained response dominates d_infinity pointwise: its final source is the same z_infinity, and G_E(z_infinity,z_infinity)>=G_D(z_infinity,z_infinity). Thus a future positive lower bound on the finite right sides can be transferred to the original total response without replacing an updated response by a pristine one.

## C8. What is new and what remains unpaid

C3 is a whole-cut finite identity with two nonnegative pieces; C7 is its explicit sufficient RI pivotal-capacity lower bound; C8 is a controlled limit using only finite FK objects. These are additional valid lower-bound mechanisms, not a proof that the required lower bound is positive at scale V_R.

In particular the B51 paid pre-increment pair-leading event has not been converted into a lower bound on the source-pair-weighted capacity difference in C7. A large potential, a large hit set, or a visited-vertex count does not imply a sufficiently large internal pivotal set or simultaneous separator event. The original critical geometry needed for this step remains open. No exponent, local response monotonicity, RI-level concavity, or general inverse-covariance property is assumed.

## C9. Actual sources and formation boundary

For the finite coloring/FKG interface the writer personally read Grimmett, arXiv:0901.1625v2, https://arxiv.org/pdf/0901.1625, actual displayed lines 0-498 at 2026-10-13 04:10:54 UTC while reviewing the separate ladder object. The operative finite definitions, coloring and FKG references were at lines 44-128; this is reused bounded source intake, not a new whole-paper claim. The finite conditioning and all calculations C1-C8 are derived above. Ordinary RI avoidance is the original model's stipulated law, with its existing normalization preserved.

For novelty checking, the writer subsequently fetched and actually read the entire 235-LF finite-FK object b2c622d1e79aea99d9bba0de6cdd5711541802cc, completing that reading at 2026-10-13 04:24:15 UTC. That object contains pair thermal identities, an edge tilt, bridge and source-separation bounds; it does not contain C3 or C7. Its source scopes are its author's reports and are not inherited as fresh writer readings. No KS claim is imported here.

Root's current formation message, received after the initial whole-cut derivation, checked d=phi(A-T)-Cov(T,1_B)/phi(B), required applying each fixed-cut identity before RI averaging, and requested explicit endpoint vacancy, sufficient-only pivotal scope, and free-box limits. Those checks and requests are coformation, with zero independent votes. No old review vote covers this new candidate. No B51 or earlier frozen artifact, main branch, other unit, shared index, or Forum is modified.
