# Fixed-order seed averaging of the cavity backbone bound

Unit Ising 3.3.2. Prospective batch94. Author: batch93_boundary, with root author-side contributions recorded below. Status at author freeze: complete independent nonauthor review pending; this manuscript is not yet adopted. Its immediate CBP ancestor has passed one complete independent review, with separate author acceptance and no main-file change. The original non-Gaussian conformal-limit problem remains OPEN.

The purpose is a fixed-original-graph representation of a specified family of the preceding CBP bound. We do not claim that an average over seed orders improves CBP's infimum over all orders. A common full-H backbone order moves every deletion and order dependence into an explicit coefficient. Its exact average retains the two residual cavity ratios. A finite product integral bounds this coefficient using all contacts between the two paths and the remaining seeds. The weights all belong to actual two-source currents on the original graph H; their source pairs remain the a,v shown in the sums.

## 1. Domains, weights and the common outer set

Let H be a finite undirected loopless simple graph with finite nonnegative couplings j, zero field and free boundary. Use normalized partitions
\[
 Z_H=\sum_{\partial n=\varnothing}\prod_e j_e^{n_e}/n_e!,
 \qquad
 r_H(P,W)=\frac{Z_{H\setminus P}Z_{H\setminus W}}
                 {Z_HZ_{H\setminus(P\cup W)}}\in(0,1],
 \qquad G_H(a,v)=\langle\sigma_a\sigma_v\rangle_H.
 \tag{FSA1}
\]
All vertex deletions retain the other couplings; isolated vertices have partition one. Source labels cancel by symmetric difference, and zero source partitions contribute zero before any division. Edges of a positive-weight selected trail have positive coupling.

Fix nonempty U contained in S contained in V(H), with a target B contained in V(H) minus S. Before choosing a seed order, choose a deterministic order on the edges of H that puts the S-to-H-minus-S cut before edges internal to S. A second deterministic H edge order may depend on the fixed endpoints, but neither order may depend on the random seed permutation or the sampled currents. At an active endpoint, inspect unexplored incident edges until the first odd edge, traverse it and remove every inspected edge from subsequent exploration. Stop on the first visit to the other source. The selected trail is edge-self-avoiding and may repeat vertices.

For a full-H complete backbone gamma, let P_gamma be its vertex set including its endpoint and I_H(gamma) its complete inspection edge set. Every inspected edge touches P_gamma. The actual inspected-coordinate factorization is
\[
 \rho_H(\gamma)
 = A_H(\gamma)\frac{Z_{H\setminus I_H(\gamma)}}{Z_H},
 \qquad
 A_H(\gamma)=
 \prod_{e\ {\rm selected}}\sinh j_e
 \prod_{e\ {\rm inspected,\ not\ selected}}\cosh j_e .
 \tag{FSA2}
\]
Unselected inspected counts are even, and can be positive. Complete a-to-v backbone weights sum to G_H(a,v). These are unnormalized source-backbone weights; for positive G_H(a,v), rho_H/G_H is the backbone distribution in the actual sourced current with sources {a,v}. It is not a vacuum law.

For an order of U and its current seed a, let W be the seeds later than a, put D=H minus W and S_W=S minus W. Thus a is in S_W and B is contained in D minus S_W. Restrict each fixed H edge order to D. The first restricted order is S_W-cut-first: its cut consists precisely of the surviving original S-cut edges, since W is contained in S.

Let eta be a first-exit D prefix from a through S_W, with exit vertex v, and let zeta be a complete a-to-v D backbone under the second order. Write P=P_eta union P_zeta. The CBP family used here is
\[
 \mathcal B_H(a,W,S_W)=
 \sum_{\eta}\sum_{\zeta}
       \rho_D^{(1)}(\eta)\rho_D^{(2)}(\zeta)
       r_H(P,W)^2.
 \tag{FSA3}
\]
The first-exit prefix includes v and v has not been visited before; therefore eta is also a complete a-to-v backbone. In this family v lies outside S, and hence outside U. Empty sums have value zero.

## 2. The exact extra-inspection change of domain

Fix W disjoint from the selected vertices of a complete H trail gamma, and let D=H minus W. Running the order restricted to D on those selected edges gives exactly the same trail. Conversely, a complete D trail determines a permissible complete H trail with the same selected edges: every extra inspected H edge must have even count. There is no parity obstruction to admissibility: setting the selected edges to count one and every other edge to zero already has the correct two-source parity and realizes the specified trail.

This is a correspondence of geometric selected trails and their inspection conditions. It is not a claim that deleting W from a sampled H current preserves its source set or produces the D current law. Uninspected W edges can change that restricted parity. The actual summed current weights, including all positive even inspection counts, are related by the partition identity below.

More explicitly, compare the algorithms departure by departure. They have removed the same previously inspected D edges. The next selected D edge has the same position relative to the remaining D edges in both orders. The H algorithm additionally inspects the earlier W-incident edges at that departure; each joins W to the current departure vertex outside W. Every such extra edge is declared even. Previous extra inspections remove only W-incident edges and cannot alter later relative D inspections, including on returns to a vertex. Both algorithms stop on the first visit to the endpoint and do not inspect there afterwards. Thus
\[
 I_D(\gamma)=I_H(\gamma)\cap E(D),\qquad
 J_\gamma(W)=I_H(\gamma)\setminus I_D(\gamma),\qquad
 A_H(\gamma)=A_D(\gamma)\prod_{e\in J_\gamma(W)}\cosh j_e .
 \tag{FSA4}
\]
All edges in J_gamma(W) join W to P_gamma. There are no W-to-W inspection edges. No additional odd edge is introduced.

For eta, the D first-exit condition is also exactly the H first-exit condition from S, once its selected vertices avoid W. Indeed all selected internal vertices lie in S minus W, and its exit vertex lies in D minus (S minus W), which equals H minus S. A complete H first-exit trail from S that avoids W therefore gives the required D prefix and vice versa. The same correspondence for the complete zeta uses only endpoint stopping and W avoidance. These are bijections between the selected finite-trail families, with the inspection sets specified by their respective fixed orders.

For any P containing P_gamma and disjoint from W, put
\[
 q_{\gamma,W}
  =\frac{Z_DZ_{H\setminus I_H(\gamma)}}
         {Z_HZ_{D\setminus I_D(\gamma)}}.
 \qquad
 r_H(P,W)=q_{\gamma,W}\,
          r_{H\setminus I_H(\gamma)}(P,W).
 \tag{FSA5}
\]
This is direct partition cancellation. Deleting P removes every edge of I_H(gamma), while deleting W after I_H(gamma) gives D minus I_D(gamma). Combining FSA2, FSA4 and FSA5 proves
\[
 \boxed{\rho_D(\gamma)r_H(P,W)=
   \rho_H(\gamma)\,
   r_{H\setminus I_H(\gamma)}(P,W)
   \prod_{e\in J_\gamma(W)}\operatorname{sech}j_e.}
 \tag{FSA6}
\]
When W edges are ordered last, J is empty and this reduces to the cancellation used in CBP. Here the order stays fixed in H as W varies. No comparison of current-support laws is asserted.

For a pair eta,zeta in the fixed full-H family, set
\[
 \begin{split}
 w_H(\eta,\zeta)&=\rho_H^{(1)}(\eta)\rho_H^{(2)}(\zeta),\\
 \Phi_{\eta,\zeta}(W)&=
 r_{H\setminus I_H(\eta)}(P,W)
 r_{H\setminus I_H(\zeta)}(P,W)
 \prod_{e\in J_\eta(W)}\operatorname{sech}j_e
 \prod_{e\in J_\zeta(W)}\operatorname{sech}j_e .
 \end{split}
 \tag{FSA7}
\]
Both residual graphs and both weights are independent of W. The ratio still uses the actual W; the formula does not resample a vacuum on a replacement domain. For a fixed seed a and its later set W,
\[
 \mathcal B_H(a,W,S\setminus W)=
 \sum_{\substack{\eta:\ a\to v,\ {\rm first\ exit\ of}\ S\\
                  \zeta:\ a\to v,\ {\rm complete\ in}\ H}}
 w_H(\eta,\zeta)\,1_{\{P\cap W=\varnothing\}}\,
 \Phi_{\eta,\zeta}(W).
 \tag{FSA8}
\]
The entire summand is defined as zero when P and W intersect; no disjoint-set ratio is evaluated in that sector. FSA8 is an equality of finite nonnegative sums. Its full-H source weights have not lost a G_H(a,v) normalizer.

## 3. Exact uniform seed-order averaging

Let Pi be uniform among all permutations of U. For each a, write W_Pi(a) for the later seeds, and define
\[
 A_H(U,S)=E_\Pi\sum_{a\in U}
       \mathcal B_H(a,W_\Pi(a),S\setminus W_\Pi(a)).
 \tag{FSA9}
\]
The finite CBP crossing bound, applied to each permissible seed order, gives
\[
 P_H^{00}(U\longleftrightarrow B)\le A_H(U,S).
 \tag{FSA10}
\]
Its use retains the original independent double vacuum. An average cannot improve the infimum over all admissible seed orders and separate S_i. In particular FSA9 is not claimed pointwise smaller than that optimized CBP quantity.

Assign independent uniform marks in [0,1] to the vertices of U, ordered increasingly. Ties have probability zero and this realizes Pi exactly. For a fixed full-H pair rooted at a, set k=|P cap U|, a positive number of distinct physical vertices. Conditional on a's mark being t, avoiding W on P requires the k minus one other path seeds to have marks below t. All remaining seeds z in U minus P are later independently with probability 1 minus t. Consequently, with W_t a product Bernoulli(1-t) subset of U minus P,
\[
 \begin{split}
 \overline\Phi_U(\eta,\zeta)
 &=\int_0^1t^{k-1}E_{W_t}\Phi_{\eta,\zeta}(W_t)\,dt,\\
 A_H(U,S)
 &=\sum_{a\in U}\sum_{\eta,\zeta}
       w_H(\eta,\zeta)\overline\Phi_U(\eta,\zeta).
 \end{split}
 \tag{FSA11}
\]
Every path family and weight on the right is on the same fixed H, with its fixed orders. The Bernoulli set is a representation of the finite seed permutation, not a change of the physical FK or current law. No independence of the residual ratios is claimed. Since each residual ratio and each sech factor lies in [0,1],
\[
 0\le\overline\Phi_U(\eta,\zeta)\le\frac{1}{|P\cap U|}.
 \tag{FSA12}
\]
For a singleton U the right side is one, and W is empty throughout.

## 4. All-contact product integral

For any finite zero-field ferromagnetic graph R and disjoint P,W,
\[
 r_R(P,W)\le
       \prod_{e\in E_R(P,W)}\operatorname{sech}j_e .
 \tag{FSA13}
\]
To prove it, turn on edges incident to P in R and in R minus W, starting with P isolated. GKS makes each common-edge log-partition derivative difference nonnegative. A direct P--W edge of variable coupling s has no deleted-domain increment; its full two-point correlation is at least tanh(s), by comparison to the isolated edge. Its integrated increment is at least log cosh(j_e). Summing these increments proves FSA13 without any independence assertion. On a forest Z_R is the product of cosh(j_e), so equality holds.

For each color, the extra inspected edges J_gamma(W) and the surviving direct contacts E_H(P,W) minus I_H(gamma) partition the original direct contacts, because every inspection edge touches P and W avoids P. Apply FSA13 to each residual graph in FSA7. The explicit extra-inspection factors fill precisely the deleted contacts. Thus
\[
 \Phi_{\eta,\zeta}(W)
 \le\prod_{e\in E_H(P,W)}\operatorname{sech}^2j_e .
 \tag{FSA14}
\]
This bound counts every original P--W contact twice, once per color; it is independent of which color inspected the edge. Both sides are equal on a forest. The exact coefficient in FSA11 continues to retain the residual ratios before this bound is applied.

For z in U minus P, define
\[
 b_P(z)=\prod_{\substack{x\in P\\xz\in E(H)}}
                    \operatorname{sech}^2j_{xz},\qquad
 \mathcal K_U(P)=
 \int_0^1t^{k-1}
    \prod_{z\in U\setminus P}\bigl[t+(1-t)b_P(z)\bigr]\,dt .
 \tag{FSA15}
\]
An empty edge product is one. Independence of the auxiliary seed marks, followed by FSA14, proves
\[
 \overline\Phi_U(\eta,\zeta)\le\mathcal K_U(P)
 \le\frac1k,\qquad
 A_H(U,S)\le
 \sum_{a\in U}\sum_{\eta,\zeta}
       w_H(\eta,\zeta)\mathcal K_U(P).
 \tag{FSA16}
\]
This is a finite product integral depending only on the selected vertex union P, not on its inspection sets. It is exact for the coefficient on forests, although the preceding CBP crossing inequality can still be strict. The last bound need not improve the optimized CBP infimum.

One quantitative deterministic consequence records what the contacts pay. Put
\[
 d_U(P)=\sum_{z\in U\setminus P}(1-b_P(z)),\qquad x=k-1+d_U(P).
 \tag{FSA17}
\]
The inequalities 1-y<=exp(-y) and t^(k-1)<=exp(-(k-1)(1-t)) give
\[
 \mathcal K_U(P)\le
 \min\left\{\frac1k,\frac{1-e^{-x}}{x}\right\},
 \quad\frac{1-e^{-x}}x:=1\ {\rm at}\ x=0,
 \qquad
 \mathcal K_U(P)\le\frac{2}{k+d_U(P)}.
 \tag{FSA18}
\]
For the last inequality, if k>=2 then x>= (k+d_U(P))/2 and (1-exp(-x))/x<=1/x. If k=1, use the minimum of one and 1/d_U(P), which is at most 2/(1+d_U(P)); the case d_U(P)=0 has value one.

On a nearest-neighbor graph with every retained coupling beta_c, let P^+ be P plus its retained neighbors. Each z in (U minus P) adjacent to P has 1-b_P(z)>=tanh²(beta_c). Since k>=1 and tanh²(beta_c)<=1, FSA18 implies
\[
 \mathcal K_U(P)\le
 \min\left\{\frac1{|P\cap U|},
 \frac{2}{\tanh^2(\beta_c)\,|P^+\cap U|}\right\}.
 \tag{FSA19}
\]
This is a deterministic finite-neighborhood penalty. It neither estimates the number of FK seeds met by a macroscopic sourced path nor supplies a scale-uniform expectation.

## 5. A finite cancellation and its limitation

Consider the three-vertex tree w--a--v, with arbitrary positive couplings on both edges, U=S={a,w} and B={v}. Give the first order the required S-cut priority, and take any deterministic second order. A sourced current on a tree has the unique simple odd path between its sources, so each backbone family here contains its unique indicated path. Put x=tanh²(j_wa) and y=tanh²(j_av).

For seed a, the pair union is {a,v}, k=1 and b_P(w)=1-x; its full-H pair weight is y and its kernel is 1-x/2. For seed w, the pair union is all three vertices, k=2 with no remaining seed, its pair weight is xy and its kernel is 1/2. Their sum is
\[
 y(1-x/2)+xy/2=y.
 \tag{FSA20}
\]
The unweighted full-H seed sum is y+xy, strictly larger. The original double-vacuum probability that U reaches v is y: on a tree the two independent even-count currents make the edge a--v positive with probability 1-sech²(j_av)=y. Thus the explicit fixed-H coefficient removes the duplicate seed contribution exactly in this finite example.

There is also a concrete limitation on the next longer path. Let H be w--a--b--v, U=S={w,a,b}, B={v}, and put x=tanh²(j_wa), y=tanh²(j_ab), z=tanh²(j_bv), all positive. For the three roots b,a,w the full-H pair weights are respectively z,yz,xyz. Their kernels from FSA15 are respectively 1-y/2, 1/2-x/6, and 1/3. Since FSA14 is exact on this tree, the exact uniform seed average is
\[
 A_H(U,S)=z(1-y/2)+yz(1/2-x/6)+xyz/3
          =z(1+xy/6)>z.
\]
The true crossing probability is z. The order w,a,b gives the value z already: the later deleted seeds block the first two roots' paths to v, and only b remains with weight z. Thus the uniform seed average is strictly larger than a permissible optimized-order value, even on this elementary graph.

The loss is consistent with retaining only P: the complete component in D can extend to a neighbor of a later deleted seed that is not adjacent to P. Replacing that complete component by P can lose a ratio factor, even though the fixed-pair contact comparison FSA14 is exact. Neither the first finite cancellation nor the contact integral removes this complete-component restriction.

## 6. Fixed-window infinite passage

In this section every retained lattice edge has coupling beta_c. Fix a finite U contained in S contained in B_(t-1), where t>=2 is an integer, and take the crossing target outside B_(t-1). Use H_L=B_L, L>=t, and coherent restrictions of fixed countable lattice edge orders, with the first S-cut priority fixed once. No seed permutation changes those full-lattice orders.

For every fixed finite path pair and W subset U, the finite-trail weights, their inspection sets and all finite deletion ratios have their cofinal limits. The ratio limits are bounded local spin expectations, as in CBP Section6; no infinite partition function is introduced. The residual graphs H minus I_H(gamma) are fixed finite edge deletions. The finite path families at a fixed window are stable once the outer box contains their inspection edges.

There are finitely many first-exit eta at this fixed S. For each eta choose a fixed simple a-to-v path pi_eta in its selected edges, contained in the finite neighborhood of S. For integer M containing that path and L>=M+1, CBP18, proved by an exact finite-path parity tilt and the adopted DV vacuum escape estimate, bounds the unnormalized full-H second-backbone tail uniformly in those outer L:
\[
 \sum_{\zeta:\ P_\zeta\not\subset B_M}\rho_{H_L}^{(2)}(\zeta)
 \le
 \left(\prod_{e\in\pi_\eta}\tanh\beta_c\right)^{-1}
 \sum_{z\in V(\pi_\eta)}
       \bigl(\langle\sigma_z\rangle_{B_M}^{+}\bigr)^2
 \longrightarrow0 .
 \tag{FSA21}
\]
First pi_eta and M are fixed, then L tends to infinity, then M tends to infinity. Its constant may grow exponentially in the fixed path length. Nothing uniform in moving sources is inferred.

All coefficients in FSA11 and FSA15 lie in [0,1]. FSA21 therefore controls their tail sums, while termwise convergence applies to the finite collection of complete trails inside a fixed B_M. This passes FSA8--FSA16 to their countable full-lattice sums, with no escaping backbone mass. The exact average can also be passed using the finite number of seed orders and CBP's fixed deleted-domain limits. Both passages agree by the finite identities.

The original double-vacuum first-exit event is decided in E(B_t), so the existing local integer-count total variation passes FSA10 to the two independent original infinite vacua. This yields
\[
 P_{\infty,\infty}^{00}(U\longleftrightarrow
          \mathbb Z^3\setminus B_{t-1})
 \le A_\infty(U,S)
 \le
 \sum_{a\in U}\sum_{\eta,\zeta}
 \rho_\infty^{(1)}(\eta)\rho_\infty^{(2)}(\zeta)
       \mathcal K_U(P_\eta\cup P_\zeta).
 \tag{FSA22}
\]
The full-lattice weights on the right retain their actual source normalization. The proof passes fixed-window events, not a moving complete component event or a simultaneous all-domain coupling.

## 7. Original FK experiment and what remains unpaid

Keep the exact original hard-box experiment from OCB and CBP: for real R>=1 and T>=R with t=floor(T)>=2, draw K as the root cluster of free FK-Ising in B_T, with q=2 and p=1-exp(-2beta_c), biased by |K cap B_R|/chi^f_(R,T), where chi^f_(R,T)=sum over x in B_R of G^f_(B_T)(0,x)>0. Independently draw the two original infinite vacuum currents. Let U=K^+ contain K and all its nearest-neighbor lattice vertices, and let q_T(K) be their probability of no connection from U to outside B_(t-1).

If U meets the target, every cost below is one. Otherwise define a capped common-S contact cost h_T(K) as the infimum of the last full-H contact-kernel sum in FSA22 over all U contained in S contained in B_(t-1), capped at one. This is a finite choice of S at each fixed t.

For comparison with the already fixed CBP cost, use its identical base edge order. In full H prioritize the common S cut, with that base order within each category; use the same fixed second base order as CBP. After deleting W the surviving S cut is exactly the S minus W cut in D, and all other D relative orders are the same as CBP's. Thus these common-S terms belong to CBP's actually optimized family. This matching is a premise of the first comparison below. Arbitrary other fixed H orders still satisfy the finite identities and crossing bound, but are not silently included in CBP's infimum over seed orders and S_i. With the matching orders,
\[
 b_T^{\rm bb}(K)
 \le \min\{1,\inf_S A_\infty(U,S)\}
 \le h_T(K),\qquad
 q_T(K)\ge1-h_T(K).
 \tag{FSA23}
\]
Here b_T^bb is the already optimized CBP cost. The direction is deliberate: h_T is an explicit sufficient upper envelope in one fixed full-H law, not a smaller replacement for the optimized CBP cost. Empty U has cost zero; all these quantities are measurable because the hard box has finitely many FK configurations.

A bound E_(nu^f_(R,cR)) h_(cR)(K)<=theta<1, for one fixed c>=16 and every sufficiently large real R, would pay CBP24 and the existing same-c FBR/VCB implication with its separately stated additional c restriction when needed. It is not proved here. FSA19 leaves the coupled FK root-mass average of a fixed-original-graph sourced path-pair neighborhood functional. No source-free replacement, altered FK cluster law, averaged boundary condition, increase of c, or IIC assumption pays it. No Binder floor, pure-power normalization, scaling-limit uniqueness, full-mesh limit or full Mobius covariance follows at this stage.

## 8. Source and author scope

At this author freeze the immediate predecessor is the exact author-frozen CBP body at intake/batch93-boundary/cavity-backbone-pair-bound-v1.md, 25936 B / 277 LF / SHA256 caf3e7a3de786988bef3ae3f2e20c45df6f8274f23c4e103c6a658ba280bc842 / Git blob 55d49a839bad679dda7143491164ddcba90411d3. Its actual complete nonauthor review by batch93_magnetic has now been read in full: 28321 B / 183 LF / SHA256 597c9b2e890c0589f97680ad1c4c01b797717dc305ffa867cd03f5d67242587c / Git blob 383b92d04f0b1940d85623a27970244a9c87aa4e. It gives PASS with zero mandatory corrections; separate author acceptance preserves the exact main. This records adoption of those exact local source bodies. It does not prewrite a remote batch93 or batch94 publication; a later remote binding must verify the same original bytes separately. The underlying OCB and P333 DV source bodies and complete reviews were fully read in batch93 at immutable main bc175f5bff3d515466877fba44e8a886c1953bf3, with exact reading and byte identities in that source ledger. They are not counted as new independent votes here.

After the CBP freeze, batch93_boundary developed the extra-inspection fixed-order cancellation and suggested seed-order averaging to root. Root then supplied overlapping author-side derivation of the same cancellation, the common choice S_i=S minus W_i, path-family equivalence checks and the reciprocal seed-hit factor. This is shared author-side development, not independent review. The explicit Bernoulli-mark integral, completion of all direct contact factors, deterministic neighborhood bound and finite tree calculation were developed in this author preparation. The separate frozen source and actor ledger binds the actual readings and feedback. Independent review of this complete FSA body remains pending at author freeze. No contribution is counted as an independent vote merely because two authors found it separately.

Only analytic reasoning and text/identity operations have been used. No mathematical program, symbolic checker, simulation or numerical enumeration was run. All previous unit files, including the batch93 frozen main and ledger, remain untouched. This author has written this successor only in the separately authorized intake/batch94-boundary directory.
