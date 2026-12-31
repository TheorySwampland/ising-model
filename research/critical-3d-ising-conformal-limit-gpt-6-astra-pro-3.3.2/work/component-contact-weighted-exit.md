# Component contact weights in ordered first-exit bounds

2026-10-09 UTC. Unit Ising 3.3.2. Author: batch85_global_frontier. Root coordinates this separate manuscript and is not a coauthor or an independent review vote for it. The intended own-unit path is work/component-contact-weighted-exit.md. No publication batch number is asserted. This work continues the actual revised OCB result without modifying OCB or any of its raw, defect-review, correction or binding histories. The original critical free nearest-neighbor three-dimensional non-Gaussian full conformal scaling-limit problem remains OPEN. The canonical links the [complete nonauthor review](review-component-contact-weighted-exit.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The proved additions are a lower bound on the actual remainder discarded when OCB drops its complete-component partition factor, a first-exit upper bound retaining the factor visible along the explored path, and a fixed-window passage for that factor by local spin expectations. A connected seed order gives a strict finite constant improvement; a single terminal seed at the fixed origin has an arm probability tending to zero. The original cubic singleton factor stays between two positive constants, so retaining only that factor cannot supply a vanishing power of the scale. None of these facts bounds the remaining original mass-biased multisource average at one fixed outer ratio.

## 1. Finite normalization and the switching mechanism

Let H=(V,E) be a finite undirected loopless simple graph, with finite couplings j_e>=0 and zero external field. Every vertex-deleted graph is induced and inherits the same couplings. Edge-deleted graphs retain their common vertex set. Write sigma_e=sigma_{e_-}sigma_{e_+}. Our partition convention is
\[
 w_H(n)=\prod_{e\in E}\frac{j_e^{n_e}}{n_e!},\qquad
 Z_H^A=\sum_{\partial n=A}w_H(n),\qquad
 Z_H=Z_H^\varnothing=2^{-|V|}\sum_{\sigma_V}e^{\sum_e j_e\sigma_e},
 \qquad G_H(x,y)=Z_H^{x\triangle y}/Z_H .
 \tag{CCE1}
\]
Here x triangle y, and the abbreviated paired-source label xy used below, denote the symmetric difference of the two singleton sets: it is empty when x=y. At zero coupling the weight is one for count zero and zero for a positive count. Empty graphs and isolated vertices contribute normalized partition one. Correlations at a repeated retained endpoint are one, and correlations between different components are zero. Deleting a vertex is equivalent to retaining an isolated zero-field spin for partition comparisons. A probability P_H^A is used only if Z_H^A>0. Two displayed current laws are independent; all statements with a zero source normalizer are interpreted first as undivided current masses and never as a law divided by zero.

We recall the precise finite coloring identity needed here. Suppose F is an edge subgraph of D with the same couplings on their common edges. For any nonnegative function f of the total current,
\[
 \sum_{\substack{\partial n_1=A\ {\rm on}\ F\\
                 \partial n_2=B\ {\rm on}\ D}}
 w_F(n_1)w_D(n_2)f(n_1+n_2)
 =
 \sum_{\substack{\partial n_1=\varnothing\ {\rm on}\ F\\
                 \partial n_2=A\triangle B\ {\rm on}\ D}}
 w_F(n_1)w_D(n_2)f(n_1+n_2)
 {\bf1}_{\{\mathsf{Feas}_F(A,n_1+n_2)\}} .
 \tag{CCE2}
\]
The feasibility event means that the total restricted to F contains a subcurrent with source set A. Equivalently, every restricted support component contains an even number of vertices in A. For two distinct sources it is their connection in that restricted support; for empty sources it always holds. For a fixed total multiplicity vector, distinguish all its edge copies. Every copy outside F is forced into the second color. Inside F, toggling the colors along any fixed feasible A-subcurrent gives a bijection between the two source constraints; if no such subcurrent exists the left coloring count is zero. The common binomial counts recover the factorial weights. This proves CCE2 including disconnected F, isolated vertices and zero couplings.

Taking F=D=H and f=1 gives the usual zero-field GKS inequalities:
\[
 Z_H^A Z_H^B\le Z_H Z_H^{A\triangle B},\qquad
 \partial_{j_e}G_H(x,y)
   =\operatorname{Cov}_H(\sigma_x\sigma_y,\sigma_e)\ge0,
 \qquad G_H(e_-,e_+)\ge\tanh j_e .
 \tag{CCE3}
\]
For the covariance use the first inequality with the two relevant spin products, reducing repeated labels by symmetric difference. The last bound follows by deleting all edges other than e. The same argument gives monotonicity of every even spin moment under adding ferromagnetic edges. These standard switching and GKS facts are reconstructed here, not claimed as new current monotonicity.

## 2. The exact component factor and direct contacts

For disjoint vertex sets C,W in H define
\[
 r_H(C,W)=\frac{Z_{H\setminus C}Z_{H\setminus W}}
                   {Z_H Z_{H\setminus(C\cup W)}} .
 \qquad 0<r_H(C,W)\le1,\qquad r_H(\varnothing,W)=r_H(C,\varnothing)=1 .
 \tag{CCE4}
\]
To prove the upper bound, start with all edges incident to C turned off in both H and H minus W. The ratio is then one. On turning them on, a common edge contributes G_{H minus W}(e)-G_H(e)<=0 to the derivative of log r; an edge from C to W contributes -G_H(e)<=0. Integration proves CCE4. No infinite partition quotient is defined anywhere below.

For C contained in C', both disjoint from W, cancellation of the four normalized partitions gives
\[
 r_H(C',W)=r_H(C,W)\,r_{H\setminus C}(C'\setminus C,W)
             \le r_H(C,W).
 \tag{CCE5}
\]
Let E_H(C,W) denote the direct edges with one endpoint in each of C,W. Turn just those edges from zero to their actual values, leaving all other couplings fixed. On each such edge, the other three partitions in CCE4 do not depend on its coupling, so partial_j log r=-G_H(e)<=-tanh j. The initial ratio is at most one by CCE4. Integrating each edge yields
\[
 r_H(C,W)^2\le
       \prod_{e\in E_H(C,W)}\operatorname{sech}^2(j_e).
 \tag{CCE6}
\]
The product is one for an empty edge set. This is a direct-contact upper bound on the exact factor, not an equality or a replacement of the factor's full dependence on C. There is no additional FK edge exponential here: zero current count has weight one. The separate exponential in FBR's FK exact-cluster law has a different normalization and has not been imported into CCE4.

For a vacuum pair on H, let C_H(a) be the full support component of a, including the singleton component when all incident counts vanish. For nonempty C containing a, let A_C be the total weight of two vacuum currents on H[C] whose union is connected on all of C. A singleton has A_C=1. Exact equality C_H(a)=C forces both currents to have zero counts across the whole cut of C, leaving two independent exterior vacuum sums. Hence
\[
 P_H^{\varnothing,\varnothing}(C_H(a)=C)
       = A_C\,\frac{Z_{H\setminus C}^{\,2}}{Z_H^{\,2}} .
 \tag{CCE7}
\]
This complete-component exterior square is already explicit in PT8-PT11 and OCB11-OCB12. In PT's marked formulation, choosing a unit source at the retained physical vertex a leaves two coincident marks with empty parity and both source variances one. Its component-square expression then gives this vacuum building block. General component weighting and the occurrence of r squared are prior inputs, not new claims here.

## 3. A lower bound on the actual discarded remainder

Let U,B be disjoint vertex sets in H and order U as a_1,...,a_m. Put W_i={a_{i+1},...,a_m}, D_i=H minus W_i. Let N_{U,B} count the full H support components meeting both U and B. Each such component has exactly one greatest-index seed. For a component C avoiding W_i the internal coefficient A_C is identical on H and D_i, and CCE7 shows that their component-probability ratio is r_H(C,W_i)^2. Summing over representatives gives the already established OCB12 identity
\[
 E_H^{\varnothing,\varnothing}N_{U,B}
  =\sum_{i=1}^m E_{D_i}^{\varnothing,\varnothing}
       \left[{\bf1}_{\{a_i\leftrightarrow B\}}\,
                         r_H(C_{D_i}(a_i),W_i)^2\right],
 \qquad
 P_H^{\varnothing,\varnothing}(U\leftrightarrow B)\le E_HN_{U,B}.
 \tag{CCE8}
\]
Every component on the right is sampled under its displayed cavity law. It is not the restriction of an unchanged H sample. A zero A_C contributes zero without division. A component merging only outside an observation window still counts once in N; a count of its pieces inside the window would be a different random variable.

Define the actual cavity arms \(\alpha_i=P_{D_i}^{\varnothing,\varnothing}(a_i\leftrightarrow B)\) and the remainder from dropping only the factor:
\[
 \begin{split}
 \Delta_H(U,B;\pi)
   &:=\sum_i\alpha_i-E_HN_{U,B}\\
   &=\sum_i E_{D_i}^{\varnothing,\varnothing}
        \left[{\bf1}_{\{a_i\leftrightarrow B\}}
                       (1-r_H(C_{D_i}(a_i),W_i)^2)\right]\\
   &\ge\sum_i
       \left[1-\prod_{e\in E_H(\{a_i\},W_i)}
                              \operatorname{sech}^2(j_e)\right]\alpha_i .
 \end{split}
 \tag{CCE9}
\]
For the lower bound one may first apply CCE6 to the actual random contact set E_H(C_{D_i}(a_i),W_i). It contains E_H({a_i},W_i), and all product factors lie in (0,1]. This proves the displayed deterministic contact bound. Alternatively CCE5 reduces to the singleton before CCE6 is used. The remainder is nonnegative and exactly identified; it is not sum_i alpha_i minus the crossing probability. The separate inequality from indicator to N can still lose through multiple crossing components. In particular, replacing alpha_i on the right of this lower bound by a larger first-exit or bulk product majorant would be invalid.

Now specialize the graph to an induced finite subgraph of the original nearest-neighbor Z3 model at its one fixed beta_c>0. For real r>=0 write B_r={x in Z3: |x|_infinity<=floor(r)}. Suppose U is nonempty and connected in that lattice, with a specified terminal seed a_* in U. Choose a deterministic spanning tree rooted at a_* and an order placing children before parents, so a_m=a_*. When 0 belongs to U, a_*=0 is allowed. Every i<m then has a nearest neighbor in W_i. With zeta=sech^2(beta_c) in (0,1), CCE9 and CCE8 imply
\[
 \Delta_H(U,B;\pi)\ge(1-\zeta)\sum_{i<m}\alpha_i,\qquad
 P_H^{\varnothing,\varnothing}(U\leftrightarrow B)
       \le E_HN_{U,B}
       \le\zeta\sum_{i<m}\alpha_i+\alpha_m .
 \tag{CCE10}
\]
This is a paid finite constant improvement over dropping r squared. It is strict whenever some nonlast alpha_i is positive. A positive-coupling path from a_i to B in D_i guarantees that positivity: put current count two on its edges in the first current and zero elsewhere in both currents.

For an explicit original cubic family, take integers m>=1, t>=m+2 and L>=t, H=B_L, U=partial B_m=B_m minus B_{m-1}, and B=B_L minus B_{t-1}. This U is connected; any seed has an outward coordinate path that immediately leaves B_m and avoids all the other seeds. Thus every alpha_i is positive in every ordering, and a spanning-tree order gives a strict remainder lower bound with an arbitrary retained terminal seed in U. This finite example does not put the terminal seed at 0, which is outside this U; the terminal-origin choice in CCE10 is used later for U=K^+. It supplies no quantitative lower bound on the improvement as m,t increase. For singleton U the nonlast sum is empty. Empty U, if considered separately, has N, remainder and crossing probability zero.

## 4. Finite backbone weights with the required edge order

Fix disjoint W and {a} in H, write D=H minus W, let B be a target subset of V(D), and choose a vertex set S with a in S contained in V(D) minus B. Orient each cut edge uv from u in S to v in V(D) minus S. Fix a deterministic ordering putting every cut edge before every edge internal to S; restrict the order to edge-deleted graphs. This is an order of the actual D edges, so no edge to a deleted vertex in W is inspected or included in the cut.

For a current with two distinct sources x,y, start at x. Inspect incident still-uninspected edges in the fixed order until finding an odd count, traverse that edge, and remove all inspected edges from further exploration. Stop on first reaching y. At the initial source the available odd-edge degree is odd. On every later nonterminal arrival, the parity left after the incoming odd edge is removed is odd; previous entries and departures change it in pairs. Thus a next odd edge exists unless the terminal source has been reached. Each step uses a new edge, so the finite exploration terminates. Its selected trail is edge-self-avoiding, but may revisit a vertex other than its final endpoint.

For a consistent segment gamma, let I_gamma be all its inspected edges, including its selected odd edges. Define
\[
 A(\gamma)=\prod_{e\ {\rm selected\ in}\ \gamma}\sinh j_e
              \prod_{e\in I_\gamma\setminus\gamma}\cosh j_e,
 \qquad
 \rho_D(\gamma)=A(\gamma)\frac{Z_{D\setminus I_\gamma}}{Z_D}.
 \tag{CCE11}
\]
The deletion in this display is of edges. Summing the inspected odd and even counts gives the displayed sinh and cosh products. After a complete path x to y, the remaining current has empty sources. After a prefix x to v of a backbone whose eventual endpoint is y, the remaining source set is v triangle y. Let Gamma_D(x,y) be the finite set of admissible complete backbones that stop on their first visit to y. It follows that
\[
 \sum_{\gamma\in\Gamma_D(x,y)}\rho_D(\gamma)=G_D(x,y).
 \tag{CCE12}
\]
When x=y this set consists only of the empty path of weight one. The number of admissible trails is finite because edges cannot be reused, even though vertices can repeat. A chosen trail and the edge order determine all inspected-even edges uniquely.

For any edge not selected by gamma, differentiating log rho at positive selected couplings gives G_{D minus I_gamma}(e)-G_D(e)<=0 if it was uninspected, and tanh(j_e)-G_D(e)<=0 if it was inspected and even. This is CCE3 on the actual edge-deleted graphs. Deleting a nonselected edge therefore increases the weight: setting its coupling to zero forces an even count zero and agrees with skipping it in the restricted order. Consequently, for a consistent concatenation gamma followed by uv,
\[
 \rho_D(\gamma\circ uv)
       =\rho_D(\gamma)\rho_{D\setminus I_\gamma}(uv),
 \qquad
 \rho_{D\setminus I_\gamma}(uv)\le\tanh j_{uv}.
 \tag{CCE13}
\]
The factorization follows by splitting the inspected sets and telescoping the partition ratios. For the upper bound delete all edges except uv; its complete one-edge weight is sinh(j_uv)/cosh(j_uv). Selected edges at zero coupling have weight zero and may be omitted. All remaining zero-coupling statements follow by continuity.

Let eta=gamma followed by uv be the prefix up to first exit from S. The exit's inner endpoint u cannot have been visited earlier. On such an earlier visit, all its available cut edges would have been inspected before an internal departure: an odd cut edge would already have caused exit, while otherwise all those cut edges were removed as even. There would be no cut edge left for a later first exit from u. Hence gamma stops on its first visit to u; if u=a it is empty. After deleting the edges outside S, it is a genuine complete backbone in Gamma_S(a,u), using the restricted order. Off-path deletion and CCE13 therefore give
\[
 \rho_D(\gamma\circ uv)
          \le\tanh(j_{uv})\rho_S(\gamma).
 \tag{CCE14}
\]
The possible such gamma form a subset of Gamma_S(a,u). Removing only unselected edges does not identify two distinct selected trails. Cut-first ordering is needed for this argument; an arbitrary returning prefix is not silently counted as a complete endpoint backbone.

## 5. A first-exit upper bound retaining the visible factor

For gamma in Gamma_S(a,u), let P_{gamma,v}=V(gamma) union {v}, where V(gamma) is the set of its visited vertices and V(empty gamma)={a}. Repeated visits count once. Define the finite, nonnegative weighted kernel
\[
 \begin{split}
 {\cal V}_H^W(a;S)
  :=\sum_{\substack{u\in S,\ v\in V(D)\setminus S\\uv\in E(D)}}
       \tanh(j_{uv})\,G_D(a,v)
       \sum_{\gamma\in\Gamma_S(a,u)}
                 \rho_S(\gamma)\,r_H(P_{\gamma,v},W)^2 .
 \end{split}
 \tag{CCE15}
\]
Its partition factor is evaluated in the same original H as CCE8, whereas its spin factor uses D=H minus W and its backbone uses S. These three roles are not interchangeable. All path sets in this display are disjoint from W. The kernel may depend on the fixed edge order. The theorem holds for every such deterministic cut-first order:
\[
 E_D^{\varnothing,\varnothing}
       \left[{\bf1}_{\{a\leftrightarrow B\}}\,
                        r_H(C_D(a),W)^2\right]
       \le {\cal V}_H^W(a;S).
 \tag{CCE16}
\]

**Proof.** Enumerate the finite target B as b_1,...,b_k. For an edge graph F, let E_l^F(v) be the event that v is not connected to any of b_{l+1},...,b_k in the total current restricted to F. With an empty tail it imposes no condition. Decomposition by the last target connected to a and common-graph switching CCE2 give
\[
 \begin{split}
 X&:=E_D^{\varnothing,\varnothing}
          [{\bf1}_{\{a\leftrightarrow B\}}r_H(C_D(a),W)^2]\\
   &=\sum_{l=1}^k G_D(a,b_l)^2
       E_D^{ab_l,ab_l}
          [r_H(C_D(a),W)^2{\bf1}_{E_l^D(a)}] .
 \end{split}
 \tag{CCE17}
\]
The component factor and the last-target event are functions of the total current and so are preserved by switching. In a positive term, the first current has a backbone from a to b_l, whose prefix eta=gamma followed by uv first leaves S. Its vertex set P_eta=P_{gamma,v} is contained in the full component C_D(a) of the unchanged total pair. Apply CCE5 at this point to obtain r_H(C_D(a),W)^2<=r_H(P_eta,W)^2. This replacement occurs before deleting inspected edges or relaxing the total-current event.

Put F=D minus I_eta, deleting edges. The fixed prefix gives an occupied a-to-v path. Hence E_l^D(a) implies E_l^F(v) for the remaining first current and the original second current, restricted together to F. Factorization of inspected counts now bounds the contribution of this prefix and target by
\[
 r_H(P_\eta,W)^2\,\rho_D(\eta)\,
 G_F(v,b_l)G_D(a,b_l)\,
 P_{F,D}^{vb_l,ab_l}(E_l^F(v)).
 \tag{CCE18}
\]
For example, its two-point coefficient follows before division from G_D(a,b_l)^2 times the prefix mass rho_D(eta)G_F(v,b_l)/G_D(a,b_l). The remaining first current is on F with sources v triangle b_l; the second remains on D with sources a triangle b_l. The inserted factor r_H(P_eta,W)^2 is now deterministic at fixed prefix. Even inspected edges that had positive counts may extend the original component beyond P_eta, which only strengthens the inequality already used.

Apply CCE2 with these unequal graphs. The expression CCE18 equals
\[
 r_H(P_\eta,W)^2\,\rho_D(\eta)\,G_D(a,v)\,
 P_{F,D}^{\varnothing,av}
   \big(v\leftrightarrow b_l\ {\rm in}\ (n_1+n_2)|_F,\ E_l^F(v)\big).
 \tag{CCE19}
\]
This is a source-feasibility switch inside F, with all current copies outside F forced into the second current. For fixed eta, its pair law does not depend on l. The events in CCE19 are disjoint last-target events under that one law, and their probabilities sum to at most one. They need not exhaust the law.

All uses of normalized sourced laws can be read from their undivided masses. If G_D(a,b_l)=0, CCE17's term is zero. If G_F(v,b_l)=0, CCE18 is zero and the connection inserted in CCE19 is impossible in the positive-coupling support of F. If b_l=v, the first source set is empty and that connection is a length-zero event. A prefix of positive weight contains a positive-coupling a-to-v path, so G_D(a,v)>0 in CCE19; zero-weight prefixes are omitted. Thus no zero denominator or diagonal target case has been lost.

After summing l, use CCE14 with its actual path set P_eta, which stays fixed when nonselected edges are deleted. Enlarge the nonnegative internal prefix set to all of Gamma_S(a,u). This gives CCE15 and proves CCE16. The steps after CCE17 are inequalities; there is no claimed exact identity between X and the displayed path kernel. No stochastic domination or FKG inequality for the double-current support law has been used.

For a family a_i in S_i contained in V(D_i) minus B, define
\[
 \Phi_i:=\sum_{\substack{u\in S_i,\ v\in V(D_i)\setminus S_i\\uv\in E(D_i)}}
             \tanh(j_{uv})G_{S_i}(a_i,u)G_{D_i}(a_i,v).
 \qquad
 P_H^{\varnothing,\varnothing}(U\leftrightarrow B)
      \le E_HN_{U,B}\le\sum_i{\cal V}_H^{W_i}(a_i;S_i)
      \le\sum_i r_H(\{a_i\},W_i)^2\Phi_i
      \le\sum_i\Phi_i .
 \tag{CCE20}
\]
The first two inequalities are CCE8 and CCE16. For the third, every P_{gamma,v} contains a_i, so CCE5 bounds its factor by the singleton factor; CCE12 then sums the backbones. The last sum is OCB13. One may instead use the explicit direct-contact product CCE6 on each P_{gamma,v}, but no ordering between that contact-product replacement and the exact singleton replacement is asserted. The actual path kernel retains more information than either scalar removal of the factor.

## 6. What the original cubic singleton factor can supply

At the one fixed original beta_c, every finite induced cubic domain has degree at most six. Integrating one retained spin a gives
\[
 M_H(a):=\frac{Z_H}{Z_{H\setminus\{a\}}}
   =\left\langle\cosh\!\left(
                \sum_{\substack{x\sim a\\x\in H}}\beta_c\sigma_x
                          \right)\right\rangle_{H\setminus\{a\}},
 \qquad
 1\le M_H(a)\le\cosh(6\beta_c),\qquad
 r_H(\{a\},W)=\frac{M_{H\setminus W}(a)}{M_H(a)} .
 \tag{CCE21}
\]
The first equality uses the normalized partition convention; it contains no factor two. Consequently
\[
 \underline\zeta:=\operatorname{sech}^2(6\beta_c)>0,\qquad
 \underline\zeta\le r_H(\{a\},W)^2\le1,
 \quad
 r_H(\{a\},W)^2\le\zeta
       \ \hbox{if a has a nearest neighbor in W}.
 \tag{CCE22}
\]
The lower bound uses M_{H minus W}(a)>=1, the unconditional upper bound is CCE4, and the final upper bound is CCE6. These constants are independent of the finite domain and of W. They apply only to a retained a; no deleted endpoint correlation is assigned.

For every fixed original cubic choice in CCE20, let Phi_old=sum_i Phi_i and Phi_single=sum_i r_H({a_i},W_i)^2 Phi_i. Then
\[
 \underline\zeta\,\Phi_{\rm old}\le\Phi_{\rm single}\le\Phi_{\rm old}.
 \tag{CCE23}
\]
The same bounds hold after an infimum over the identical admissible choices, after the cap x maps to min(1,x), after assigning cost one to the same clearance-failure cases, and after an expectation under the same law. Indeed inf preserves pointwise inequalities and min(1,underline_zeta x)>=underline_zeta min(1,x). Thus singleton retention cannot create a scale-vanishing multiplicative factor. A constant gain could matter if a sufficiently small quantitative bound were independently established; no such estimate is established here. There is no asserted positive lower comparison for the path-weighted kernel in CCE15, whose factors can involve many vertices.

## 7. Local meaning of the factor in the infinite free state

Retain the real-radius convention B_r=B_{floor(r)} from Section 3. Fix an integer t>=2, a finite U contained in B_{t-1}, its order pi, and sets a_i in S_i contained in B_{t-1} minus W_i. Take outer free boxes H_L=B_L with integer L>=t+1. All couplings on retained edges equal beta_c. The target is H_L minus B_{t-1}. These choices remain fixed while L tends to infinity; in particular no growing seed set is placed inside this exhaustion.

For fixed finite disjoint P,W and L large enough that P union W is contained in H_L, put D_L=H_L minus W. Let I_H(P) be the edges of H with at least one endpoint in P, each edge counted once even when both endpoints lie in P. Turning just those edges off and isolating P gives the exact identity
\[
 r_{H_L}(P,W)=
 \frac{\left\langle\exp(-\beta_c\sum_{e\in I_{H_L}(P)}\sigma_e)
                               \right\rangle_{H_L}^{\rm f}}
      {\left\langle\exp(-\beta_c\sum_{e\in I_{D_L}(P)}\sigma_e)
                               \right\rangle_{D_L}^{\rm f}} .
 \tag{CCE24}
\]
The numerator is Z_{H_L minus P}/Z_{H_L}, and the denominator is Z_{D_L minus P}/Z_{D_L}; normalized isolated spins justify both equalities. At fixed P,W and sufficiently large L the edge sets in these observables stabilize and have at most 6|P| edges. The observables lie between exp(-6beta_c|P|) and exp(6beta_c|P|), so their expectations have positive bounds uniform in that outer L.

Every finite even spin moment on H_L or D_L increases under exhaustion by CCE3 and is bounded by one; every odd moment is zero. The finite Walsh expansion of any local spin observable therefore gives a limit. This proves the cofinal free spin limits on the full lattice and on each fixed punctured lattice Z3 minus W, without asserting uniqueness of every Gibbs state on the latter graph. Define mathfrak r(P,W) as the ratio of the two limiting expectations in CCE24. It belongs to (0,1], and CCE5, CCE6 and CCE22 pass for each fixed P,W. Its positivity constants may depend on |P| and do not provide a uniform growing-source estimate. No object Z_infinity is used.

For completeness, the actual local vacuum current limit on either of these graphs follows from the same finite spin laws. For a fixed finite retained edge set F and 0<=z_e<=1,
\[
 E_{D_L}^{\varnothing}\prod_{e\in F}z_e^{n_e}
   =\left\langle
      \exp\!\left(\sum_{e\in F}\beta_c(z_e-1)\sigma_e\right)
     \right\rangle_{D_L}^{\rm f},
 \qquad
 E_{D_L}^{\varnothing}\sum_{e\in F}n_e
     =\sum_{e\in F}\beta_cG_{D_L}(e_-,e_+)\le\beta_c|F|.
 \tag{CCE25}
\]
The first identity is the partition ratio obtained by multiplying each j_e by z_e; 0^0=1 in the generating function. The local spin limit gives its convergence. The second bound supplies tightness on the finite list of integer coordinates. A subsequential limit is uniquely determined by its multivariate probability generating function, so all subsequences agree. Restricting to a finite high-probability set of count vectors proves convergence in total variation. The laws for different F are consistent. Thus they define the actual free vacuum law on the full or fixed punctured lattice. Products of two independent marginals converge in total variation as well. No unread general local-kernel theorem is needed.

The event U connects to H_L minus B_{t-1} can be decided by stopping a path on first exit from B_{t-1}: it is exactly a finite-cylinder event on E(B_t). The same is true of an individual arm in D_L, using the surviving edges. All cut endpoints in CCE15 lie in B_t. The complete internal backbone lists in each S_i are finite and independent of L; use orders consistent under exhaustion. Apply CCE16 inside CCE20 at finite L, then pass only the crossing probability and the finite visible-kernel sums, using CCE24 and the cofinal free correlations. No limit is asserted for the nonlocal expectation on CCE16's left. In precise notation,
\[
 \begin{split}
 {\cal V}_\infty^{W_i}(a_i;S_i)
   &:=\tanh(\beta_c)
       \sum_{\substack{u\in S_i,\ v\notin S_i\cup W_i\\u\sim v}}
           G_{\mathbb Z^3\setminus W_i}^{\rm f}(a_i,v)
           \sum_{\gamma\in\Gamma_{S_i}(a_i,u)}
                 \rho_{S_i}(\gamma)\,
                 \mathfrak r(P_{\gamma,v},W_i)^2,\\
 \Phi_i^\infty
   &:=\tanh(\beta_c)
       \sum_{\substack{u\in S_i,\ v\notin S_i\cup W_i\\u\sim v}}
           G_{S_i}^{\rm f}(a_i,u)
           G_{\mathbb Z^3\setminus W_i}^{\rm f}(a_i,v),\\
 P_{\infty,\infty}^{\varnothing,\varnothing}
       (U\leftrightarrow\mathbb Z^3\setminus B_{t-1})
   &\le {\cal F}_{\rm vis}:=\sum_i{\cal V}_\infty^{W_i}(a_i;S_i)
    \le {\cal F}_{\rm single}:=\sum_i\mathfrak r(\{a_i\},W_i)^2\Phi_i^\infty
    \le {\cal F}_{\rm old}:=\sum_i\Phi_i^\infty .
 \end{split}
 \tag{CCE26}
\]
The original probability on the left uses two independent infinite full-domain vacua. It is not a free-current pair sampled inside B_t. CCE23 also yields underline_zeta F_old<=F_single. Only the fixed-window crossing indicator, finite visible factors and finite correlation sums have been passed to infinity. The full component C_H(a), its count N and the exact C-dependent remainder are nonlocal; no infinite identity for those variables is inferred merely from local convergence.

## 8. The unchanged original root-mass experiment

Let R>=1 and T>=R be real, with t=floor(T)>=2 and A=B_T=B_t. Sample the actual free FK-Ising law phi_A^f, with cluster weight 2 and nearest-neighbor parameter p=1-exp(-2beta_c). Let K=K_A(0) be its complete root vertex set and K^+=K union {x in Z3: x is a nearest neighbor of a vertex of K}. In particular K^+ is connected and contains 0. Set
\[
 W_R(K)=|K\cap B_R|,\qquad
 \chi_{R,T}^{\rm f}=E_{\phi_A^{\rm f}}W_R(K)
                  =\sum_{x\in B_R}G_A^{\rm f}(0,x),\qquad
 d\nu_{R,T}^{\rm f}=\frac{W_R(K)}{\chi_{R,T}^{\rm f}}\,d\phi_A^{\rm f},
 \qquad
 q_T(K)=P_{\infty,\infty}^{\varnothing,\varnothing}
     (K^+\not\leftrightarrow\mathbb Z^3\setminus B_{t-1}),\quad
 Q_{R,T}=E_{\nu_{R,T}^{\rm f}}q_T(K).
 \tag{CCE27}
\]
For the spin/FK equality, expand e^{beta_c sigma_x sigma_y}=e^{beta_c}[(1-p)+p 1_{sigma_x=sigma_y}] on every edge. Summing spins gives cluster weight two; conditional on the resulting free FK graph, independent fair signs on its clusters give the spin law. Thus the two-point function is the FK connection probability, which proves the mass normalizer in CCE27. The root diagonal is retained, so the mass and its normalizer are positive. The current pair is independent of K and keeps its original infinite full-domain law. This is precisely the Q experiment of VCB, not the conditional second current of the ABP completion experiment, an unweighted FK law, a squared mass, or a rescaled Schwartz source.

Let C_T be the sector K^+ contained in B_{t-1}. If C_T fails, K^+ meets the target and q_T(K)=0 by the length-zero convention. Give that sector cost one, retaining its original probability. On C_T, take U=K^+ in CCE26 and let pi and the S_i range over the same finite family as in Section 7. The edge-order ties are fixed deterministically for each choice, before observing the independent target currents. Define
\[
 b_T^{\,j}(K)=
 \begin{cases}
  \min\{1,\inf_{\pi,\mathcal S}{\cal F}_j(K^+,t)\},&K\in C_T,\\
  1,&K\notin C_T,
 \end{cases}
 \quad j\in\{{\rm vis},{\rm single},{\rm old}\}.
 \qquad
 q_T(K)\ge1-b_T^{\,\rm vis}(K),\quad
 Q_{R,T}\ge1-E_{\nu_{R,T}^{\rm f}}b_T^{\,\rm vis}(K).
 \tag{CCE28}
\]
If there is no admissible family the cost is defined as one; on C_T the singleton choices S_i={a_i} show the family is nonempty. The empty seed set, outside the root-cluster application, has cost zero. There are finitely many possible K at fixed T and finitely many choices for each K. Thus selection can depend on K with no measurability or limit problem, but it cannot depend on the target current sample whose probability is being bounded. CCE26 and CCE23 give, pointwise and under the unchanged nu average,
\[
 b_T^{\,\rm vis}\le b_T^{\,\rm single}\le b_T^{\,\rm old},
 \qquad
 \underline\zeta\,b_T^{\,\rm old}\le b_T^{\,\rm single}.
 \tag{CCE29}
\]
This is a comparison of explicit costs, not a paid estimate that their mean is below one. The clearance-failure branch has not been conditioned away or assigned an invented favorable source law.

## 9. A fixed-origin terminal arm disappears

The external qualitative input is the critical nearest-neighbor Z3 nonpercolation statement from ADS, Theorem 3.1 with its reflection-positive application in Corollaries 1.4-1.5. Its physical pair is free times plus, and ADS also supplies equality of the critical free and plus spin states. For a fixed finite edge set the current generating function is the local spin expectation in CCE25 with the corresponding boundary state: changing only those physical-edge couplings leaves the plus boundary or ghost couplings untouched. Their physical current marginals therefore agree at beta_c. This identifies that pair's nonpercolation conclusion with our independent infinite free-times-free pair.

Consequently, if
\[
 \theta(t):=P_{\infty,\infty}^{\varnothing,\varnothing}
                   (0\leftrightarrow\mathbb Z^3\setminus B_{t-1}),
 \qquad t\ge2\ {\rm integer},
 \quad\hbox{then}\quad
 \theta(t)\downarrow0\quad(t\to\infty).
 \tag{CCE30}
\]
Indeed the events decrease to the event that the fixed origin belongs to an infinite support component; finite lattice degree makes their intersection exactly that event. Continuity of probability from above gives the limit. This uses a qualitative theorem at a fixed origin and supplies no decay rate.

For each K in C_T, choose a deterministic spanning-tree order of its connected set U=K^+ with a_m=0, and define
\[
 \alpha_i^\infty(K,t)
   :=P_{\mathbb Z^3\setminus W_i}^{\varnothing,\varnothing}
           (a_i\leftrightarrow\mathbb Z^3\setminus B_{t-1}),
 \qquad
 {\cal A}(K,t):=\sum_{i<m}\alpha_i^\infty(K,t).
 \qquad
 1-q_T(K)\le\zeta{\cal A}(K,t)+\theta(t).
 \tag{CCE31}
\]
Each cavity law in this definition is the cofinal free law constructed in Section 7 at fixed K,t, not an unchanged full current sample after a posterior deletion. To prove the inequality, apply CCE10 in H_L at that fixed seed order and target, then pass the finitely many arm cylinder events by CCE25. The last W_m is empty, its seed is exactly 0, and its limiting arm is theta(t). This passage uses no limit for the full-component remainder itself.

Averaging the positive-part consequence under the original nu gives the actual bound
\[
 \begin{split}
 Q_{R,T}
   &\ge E_{\nu_{R,T}^{\rm f}}
       \left[{\bf1}_{C_T}
             (1-\zeta{\cal A}(K,t)-\theta(t))_+\right]\\
   &\ge E_{\nu_{R,T}^{\rm f}}
       \left[{\bf1}_{C_T}(1-\zeta{\cal A}(K,t))_+\right]-\theta(t).
 \end{split}
 \tag{CCE32}
\]
The second inequality is the one-Lipschitz property of the positive part and nu(C_T)<=1. Assign any value to A outside C_T, since the indicator removes it; that does not remove the original mass of this sector from Q or from the costs in CCE28.

For any one fixed c>=16, taking T=cR gives t=floor(cR) tending to infinity as all real R tend to infinity. Thus the final subtractive error in CCE32 is o(1) on those same real scales, without a selected sequence, a c depending on R, or a uniform arm theorem for growing seed sets. No bound is proved for the other expectation in CCE32: its number of terms, punctures, seed positions and original root-mass distribution all vary with R. The clearance probability is also unestimated. In particular a fixed-seed nonpercolation theorem does not control that multisource term.

## 10. Exact sources, read scopes and attribution

All repository objects below belong to TheorySwampland/ising-model. P332 means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/, and P333/P335 use the corresponding 3.3.3/3.3.5 suffix. The common earlier source checkpoint is 7ca8a68d738704c3f54ce4b2f7c49c2868aa5200; the later OCB objects are identified individually. During this draft the coordinator reported remote main 3b77c01f76f59d54b5ea3932f0d2ea1922fd0eaf, followed by actual publication of the unchanged OCB objects and handoff 7cd7f66e7a1cc5074b938568f4352ab5e22bbb49. These are publication-history reports, not new source reads or new premises. The full exact OCB reads below preceded that publication; earlier source-read chronology is retained.

| Source and role | Exact actual object | This author's actual reading scope |
|---|---|---|
| P332/work/ordered-seed-vacuum-cavity-bound.md (OCB): complete-component representative identity, backbone/first-exit ancestry, original fixed-window convention | Canonical 22d9c2ca86489a9ea126eb287dfcda978c2ecca3; 36,435 B /321 LF; SHA-256 85947cc56ac4e8e125f7338e28aefb16acd9ce9686c739a9d9adc13599a6ee77. Revised raw 4bc7e69916bf72fa4a1244d756966dcf7f0a7e15; 35,465 B /321 LF; SHA-256 9dc91bc051793ee9b3d74de7bfef8c47127c74a042ce4f68c46adefec9d64988. | This agent authored OCB and completely read the actual revised raw by 11:09:50 UTC. Fresh actual canonical fetch/hash at 11:38:58 and complete LF1-321 reading by 11:40:10 during CCE. The mathematical statements used here are also reconstructed explicitly. |
| P332/work/review-ordered-seed-vacuum-cavity-bound.md: the existing one continuous complete nonauthor OCB review and its binding | 407bf5f04c561630c8d18dd6d6e8e53cc3da007b; 37,093 B /183 LF; SHA-256 486f43c04da710f51b1226877cb7e66e51b830fc3b5cf8aeea46d930ad049760 | Fresh whole actual fetch/hash 11:38:58; complete LF1-183 read by 11:40:10. This is source intake by OCB's author, not another independent vote. The canonical and final review retain the earlier integer-radius defect and its explicit author repair. The separate canonical map was not freshly read for CCE. |
| P333/work/single-current-positive-component-prediction.md (PT): the existing component exterior squares and squared avoidance ratio | 5586b35a10d8bdb0cb18f779bf27400ae2d91c76; 19,428 B /241 LF; SHA-256 be5bb8983baa2acb4712899459051ad18fad4468134a089de82aede881531edf | Complete actual LF1-241 read by 10:40:54 in this continuing task; the PT8-PT11 ratio passages were revisited during the weighted exploration at 11:21:55. PT's authors are retained_profile_continuation and its source-local Ising 3.3.3 root, not this task's root. No new whole ancestral-source or PT review claim. |
| P332/work/fk-root-mass-boundary-remainder.md (FBR): the exact original hard-box root-mass normalization and susceptibility-deficit scope | b2aac4ce2837e5819dd7662f3d374d09bf049031; 28,997 B /312 LF; SHA-256 d08944e048a64f07944d00151f54e509876eb9f8b26e609b2a7a0ede1bbfef73 | Fresh whole actual fetch/hash 10:33:33 and complete LF1-312 read by 10:33:46; selected ratio/scope passages revisited at 11:21:55. No new proof of the FBR ancestors or new deficit-to-Q implication is claimed. |
| P332/work/vacuum-set-connection-completion-bound.md (VCB): the unchanged q_T and Q experiment and its distinction from the ABP conditional current pair | 765ed186afbae5e615000e8762f5c478e34c4028; 33,651 B /378 LF; SHA-256 e5d65cfb4c5c999c7fc8a3303737abd97aa60ebc468da462491f723001b625d3 | Fresh actual canonical fetch/hash 10:42:32 and complete LF1-378 read by 10:42:44. Earlier author raw dc9eb89ceb7ef6aa2db2cb7670e6cfa1819c317d had been read as exploration input while review was pending; that earlier read is not retroactively relabeled as a review. This agent is neither a VCB author nor reviewer. |
| P332/work/review-vacuum-set-connection-completion-bound.md: VCB's existing complete nonauthor review | f4aa3b6b1389c1f0c6db12361c1ac8de52d619f6; 27,631 B /179 LF; SHA-256 2a7830221c9c2fed56ec68ae5c7275225d046732dc3143fb1acef06ca6cd6748 | Fresh whole actual fetch/hash 10:42:32 and complete LF1-179 read by 10:42:44. Its reviewer is batch85_energy_bridge. This source reading adds no vote. |
| ABP exact author raw, corresponding to P332/work/actual-boundary-parity-completion.md: the normalized partition ratio and distinction from FK's edge exponential | 7dc42fbd170bbd29cb6958fd9e6102e7e1b057e1; 38,534 B /408 LF; SHA-256 1d4789ee50fbfba1b3654d8b2f26b151fc0bb3d8d0dce91495abdf523b6d5a6e | This agent coauthored and completely read the actual raw at 09:12:14; fresh whole fetch/hash at 10:33:33. ABP's source-local parity/rank-counting and partition inputs retain their original reading scopes. CCE's finite partition proof is written above. |
| P335/work/single-current-occupancy.md: bounded overlap check of the earlier partition inequality and restricted-component comparison | a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9; 21,081 B /460 LF; SHA-256 a9f495d7a02ec9c7dcdaaf86ba74a553eca7abeaa976fa39ddd4fe686d3fea34 | Whole actual fetch/hash, with earlier reads LF1-40,131-230,431-460. Additional selected reading in the weighted exploration: LF79-90,232-237,284-289,296-301,315-328,332-337. No full460-LF reading, generic-graph negative example, numerical audit or independent review is adopted. |

Primary sources actually read:

- Diederik van Engelenburg, Christophe Garban, Romain Panis and Franco Severo, [One-arm exponents of the high-dimensional Ising model, arXiv:2510.23423v2](https://arxiv.org/pdf/2510.23423v2). Read the complete current/switching/backbone passages at rendered PDF LF4049-4344, complete Lemma 6.1 at LF5360-5587, and the separate chosen-domain/high-dimensional passages at LF5093-5315 and LF5588-5659. The last-target/first-exit mechanism is credited to this source and reconstructed with the OCB cut-first convention here. Its high-dimensional quantitative estimate is not a three-dimensional premise. No whole-paper or AF86 ancestor audit is claimed.
- Michael Aizenman, Hugo Duminil-Copin and Vladas Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf), author PDF dated 20 February 2014. Read Theorem 2.3's statement at LF817-850 and the complete uniqueness and Theorem 3.1 proof at LF1039-1349. For CCE, freshly reread LF1251-1349 and the applicability discussion LF354-478. Only the fixed-origin qualitative input in Section 9 is adopted.

The current coloring argument has the standard switching ancestry explicitly credited in OCB and the primary sources. PT's complete-component exterior square, ABP's partition convention, OCB's ordered count, and the EGPS first-exit mechanism are not new claims of CCE. The added composition retains CCE4 along the actual prefix, bounds the genuinely discarded remainder from direct contacts, passes fixed visible factors through local spin observables, and isolates the single origin arm without changing the original mass bias. The overlap check is bounded to these actual bodies and stated excerpts; it is not a repository-wide or literature-wide priority claim.

## 11. Limits and author/exposure record

The whole-component identity is an exact finite identity for N, not for the crossing indicator. CCE9 pays a lower bound on one specific discarded remainder; it does not remove the component-count overestimate or the later first-exit losses. CCE16 retains a path-dependent partition factor but is an upper bound. The fixed-c original expectation of that kernel, the contact distribution along its paths, the multisource arm sum in CCE32 and the near-boundary root-mass sector are all unpaid.

The singleton comparability CCE23 and CCE29 rules out a scale-vanishing multiplicative improvement from singleton retention alone; it is not a negative theorem about the actual nonconnection probability or about the stronger path kernel. The coarse original bulk evaluation in OCB remains only an upper-budget audit. No generic graph counterexample, auxiliary endpoint, rescaled source law or high-dimensional estimate has replaced the original critical cubic problem.

This manuscript was prepared by batch85_global_frontier from the bounded author exploration recorded at 11:26:02 UTC. Root requested a separate complete manuscript, maintained the task boundary and supplied the exact current OCB source identities; root did not supply a CCE proof construction and is coordinator only. After v0 preparation, root also reported a primary ADS source audit confirming the already-used critical current-law identification; that source check is not another construction or a review vote. This agent's earlier OCB authorship and ABP coauthorship are disclosed above. Root reported a bounded nonoverlap assessment of newer peer work, but none of that work was read or adopted as a CCE premise here.

batch85_current_core was assigned a separate bounded diagnostic and may later undertake a complete nonauthor review. No substantive result of that diagnostic was received or used in this author preparation. Its earlier OCB route-check exposure is part of OCB's disclosed source history, not a CCE construction contribution or a complete CCE review. At this draft stage no complete nonauthor CCE review has occurred, and author self-checks are not independent votes. Any later proof correction must be recorded explicitly rather than hidden in canonical navigation.

No mathematical simulation, parameter scan, finite-graph enumeration program or symbolic proof program was used. Tools were confined to source retrieval, text handling, complete-body preservation and cryptographic identities. Root AGENTS.md was read; AGENTS2 was not read. No peer unit, repository path, tree, commit, ref or Forum was modified for CCE. The original pure-power normalization, limiting-field uniqueness, non-Gaussian amplitude, Ward/special-conformal and Osterwalder-Schrader/full conformal-limit gaps remain open.

Author freeze: 2026-10-09 11:49:57 UTC. The complete body and all 32 displayed statements CCE1-CCE32 have been read and checked by the author, including the source laws, repeated vertices, zero source masses, finite-window limits and original root-mass boundary branch. Complete prior drafts and all pre-freeze author corrections are retained with independent whole-body backups and reversible text maps; the explicit retained-target and nonlocal-limit clarifications are not hidden in navigation. This frozen raw requires a new complete nonauthor review. No CCE blob has been created or attempted. All source bodies and prior frozen OCB histories remain intact. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as e9489cd8a9ea81fc7b5c0c9186d58e02ac57a792 and fully read back at 2026-10-09 11:57:50 UTC. Its separately actual complete raw-review prefix is e294c81f53f1e777cf3ae9410d170be19b6d87d2, 48403 B /246 literal LF, SHA-256 a7f1d108a40a1b3a10f9915480eed3fbc1bd7a93dca944a660f98c444a929390, read back at 2026-10-09 12:35:39 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
