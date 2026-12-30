# Cavity ratio along a stopped backbone pair

Unit Ising 3.3.2. Prospective batch93. Author: batch93_boundary. Status at author freeze: complete nonauthor review pending. This text is a finite/current-boundary result for the original model; the non-Gaussian full conformal scaling-limit problem remains OPEN. No scale-uniform bound below one is proved.

The previous [ordered-seed bound](ordered-seed-vacuum-cavity-bound.md), OCB, has an exact complete-component ratio squared and then discards that ratio in its first-exit estimate. Here the ratio survives the first-exit switching. Exposing the second switched current's backbone gives a smaller two-backbone sum. Both cavity backbone normalizers cancel exactly into two residual partition ratios on their actual inspection-deleted graphs. At the critical lattice, a fixed-path parity change and the existing P333 DV vacuum escape estimate justify the complete backbone sums in the outer free limit. All source laws and the original hard-box FK root-mass bias are retained.

## 1. Finite convention and the ratio identity

Let H be a finite undirected loopless simple graph with finite nonnegative edge couplings j. All vertex and edge deletions retain the other couplings and impose free boundary conditions, with zero field. Isolated vertices have normalized partition one. Write
\[
 Z_H=2^{-|V(H)|}\sum_\sigma e^{\sum_{uv\in E(H)}j_{uv}\sigma_u\sigma_v}
 =\sum_{\partial n=\varnothing}\prod_e\frac{j_e^{n_e}}{n_e!},
 \qquad G_H(a,b)=\langle\sigma_a\sigma_b\rangle_H.
 \tag{CBP1}
\]
Source sets are physical parity sets. Coincident labels cancel by symmetric difference; positive retained diagonal correlations are one. A normalized source-current law is used only when its source partition is positive. For disjoint vertex sets C,W, let
\[
 r_H(C,W)=\frac{Z_{H\setminus C}Z_{H\setminus W}}
 {Z_HZ_{H\setminus(C\cup W)}}\in(0,1].
 \tag{CBP2}
\]
The inequality is the finite GKS partition comparison already proved in OCB3: turn on edges incident to C in H and in H minus W. Common correlation derivatives are ordered, and extra C--W edges have nonnegative derivatives. In particular, for A disjoint from C and W,
\[
 r_H(C\cup A,W)=r_H(C,W)r_{H\setminus C}(A,W)
 \le r_H(C,W).
 \tag{CBP3}
\]
The equality is direct cancellation of the four normalized partitions. Thus enlarging the first set can only decrease the ratio. This assertion compares deterministic ratios, not current-support laws.

Put D=H minus W. For an edge set I in D and a vertex set P disjoint from W such that every edge of I has an endpoint in P, define
\[
 q_I=\frac{Z_DZ_{H\setminus I}}{Z_HZ_{D\setminus I}}.
 \qquad
 r_H(P,W)=q_I\,r_{H\setminus I}(P,W),
 \qquad 0<r_H(P,W)\le q_I\le1.
 \tag{CBP4}
\]
Here minus I deletes edges, and minus a vertex set deletes vertices. Since all edges of I touch P, deleting P after I gives precisely H minus P and D minus P, proving the equality. The last inequality follows by turning on the edges of I in H minus I and D minus I: the difference of the two log-partition derivatives is nonnegative by GKS. The middle inequality follows from CBP2 in H minus I. No derivative of a third cumulant or unproved monotonicity of the four-partition surplus is required.

## 2. Backbone and inspection order

Fix a target B contained in V(D), a retained a in D, and a set S containing a, disjoint from B, with S contained in V(D). Order the edges of D deterministically, with every S-to-D-minus-S edge before every edge internal to S. At a current's first source, inspect unexplored incident edges in that order until an odd edge is found, traverse it and remove all inspected edges from subsequent exploration. Stop on the first visit to the second source. The usual parity argument ensures termination on a finite graph. Selected edges form an edge-self-avoiding trail; vertices may repeat.

Let eta be a permissible prefix up to first exit from S, with exit vertex v. Its selected edges are odd; all other inspected edges are even. Write I_eta for all inspected edges and P_eta for all vertices on the selected trail, including v. The vertex v is visited for the first time. Therefore eta is also a complete backbone from a to v under the same order. For either this order or any specified second backbone order, put
\[
 A(\gamma)=\prod_{e\in\gamma}\sinh j_e
             \prod_{e\in I_\gamma\setminus\gamma}\cosh j_e,
 \qquad
 \rho_D(\gamma)=A(\gamma)\frac{Z_{D\setminus I_\gamma}}{Z_D}.
 \tag{CBP5}
\]
Complete a-to-v backbones have total weight G_D(a,v). A prefix of a backbone ending at b leaves sources v,b on D minus I_eta and has coefficient rho_D(eta). These statements are the direct inspected-coordinate factorization in OCB5--OCB10, not new backbone identities.

Extend either D order to H by placing all edges incident to W after all D edges. For a selected trail gamma lying in D, each departure has already selected a D edge before any W-incident edge could be inspected. The H inspection list is consequently the identical I_gamma, with the same even/odd restrictions and A(gamma). This is true on returns to an already visited vertex as well. The endpoint is stopped at its first visit and is not further inspected. Hence gamma is a permissible complete H backbone with
\[
 \rho_H(\gamma)=q_{I_\gamma}\rho_D(\gamma).
 \tag{CBP6}
\]
The H order just constructed need not itself put every H cut edge first. That property is needed only for the D first-exit sum used below. The two colors may use different deterministic D orders, each extended in the stated way. A zero-weight trail is omitted; every selected edge of a positive-weight trail has positive coupling.

For two complete D backbones eta,zeta with the same endpoints a,v, set P=P_eta union P_zeta. All inspected edges of either trail touch P. Applying CBP4 separately gives the exact cancellation
\[
 \boxed{
 \rho_D^{(1)}(\eta)\rho_D^{(2)}(\zeta)r_H(P,W)^2
 =\rho_H^{(1)}(\eta)\rho_H^{(2)}(\zeta)
   r_{H\setminus I_\eta}(P,W)
   r_{H\setminus I_\zeta}(P,W).}
 \tag{CBP7}
\]
The two residual graphs are the actual edge-inspection complements of the separate backbones. Neither is H minus the union of the two inspection lists. The weights are unnormalized source-backbone weights, not the law of an independently resampled double vacuum on a new graph.

## 3. The retained first-exit estimate

Under two independent vacuum currents on D, let C_D(a) be the complete component of a in their positive union. Define
\[
 \begin{split}
 F_H(a,W;B)&=E_D^{\varnothing,\varnothing}
     [1_{\{C_D(a)\cap B\ne\varnothing\}}r_H(C_D(a),W)^2],\\
 \mathcal B_H(a,W,S)&=
   \sum_{\eta:\,a\to v\ {\rm first\ exit\ of}\ S}
   \sum_{\zeta:\,a\to v\ {\rm complete\ in}\ D}
   \rho_D^{(1)}(\eta)\rho_D^{(2)}(\zeta)
   r_H(P_\eta\cup P_\zeta,W)^2,\\
 \mathcal P_H(a,W,S)&=
   \sum_{\eta:\,a\to v\ {\rm first\ exit\ of}\ S}
   \rho_D^{(1)}(\eta)r_H(P_\eta,W)^2G_D(a,v),\\
 \mathcal F_D(a,S)&=
   \sum_{\substack{u\in S,\ v\in D\setminus S\\uv\in E(D)}}
   \tanh(j_{uv})G_S(a,u)G_D(a,v).
 \end{split}
 \tag{CBP8}
\]
The first two sums run over the indicated finite sets of admissible trails, and include all exit vertices. The second order is fixed before the sampled current is observed; it can depend deterministically on the fixed graph and endpoints. The target B is any subset of V(D) disjoint from S. In particular an exit vertex may itself belong to B. Empty B makes F_H zero.

**Finite estimate.** With the displayed original domains and laws,
\[
 \boxed{0\le F_H(a,W;B)\le\mathcal B_H(a,W,S)
       \le\mathcal P_H(a,W,S)\le\mathcal F_D(a,S).}
 \tag{CBP9}
\]
By CBP7, the middle two-backbone sum has the equal full-H expression
\[
 \mathcal B_H(a,W,S)=
 \sum_{\eta,\zeta}\rho_H^{(1)}(\eta)\rho_H^{(2)}(\zeta)
 r_{H\setminus I_\eta}(P_\eta\cup P_\zeta,W)
 r_{H\setminus I_\zeta}(P_\eta\cup P_\zeta,W).
 \tag{CBP10}
\]
The cavity representation gives comparison to OCB's old flux; the full-H representation retains two residual suppression factors after removing both cavity backbone denominators.

### Proof of the first inequality

Enumerate B as b_1,...,b_m. For an edge graph L, let E_l^L(x) mean that x has no connection to any b_j with j>l in the total current restricted to L. The last target connected to a partitions the crossing event. Equal-graph switching, with its total-component-dependent factor retained, gives
\[
 F_H(a,W;B)=\sum_lG_D(a,b_l)^2
 E_D^{ab_l,ab_l}[1_{E_l^D(a)}r_H(C_D(a),W)^2].
 \tag{CBP11}
\]
This is first understood as an undivided current mass; a zero correlation contributes zero.

Expose the first-current prefix eta through its first exit v and set L=D minus I_eta. For each fixed vector of inspected integer counts, the remaining first current has sources v,b_l on L and the second retains sources a,b_l on D. The selected eta supplies a positive a-to-v path. Thus E_l^D(a) implies E_l^L(v). All inspected even counts may be positive; they are never treated as zero. They may enlarge C_D(a), but cannot remove the selected path.

Apply unequal-graph switching to the two remaining currents, changing their laws from (v b_l,a b_l) on (L,D) to (empty,a v) on (L,D). The feasibility event is that v connects to b_l in the total current restricted to L. The total remaining integer current is unchanged by the coloring bijection. In the switched second current, expose its complete a-to-v backbone zeta using the fixed second order. The original complete component contains every vertex of eta and zeta: eta is already present, and zeta lies in the same unchanged remaining total support and starts at a. CBP3 therefore gives
\[
 r_H(C_D(a),W)^2\le r_H(P_\eta\cup P_\zeta,W)^2.
 \tag{CBP12}
\]
This comparison is made before summing the inspected integer values. Its right side depends only on the two selected trails. The remaining inspected-coordinate sums give exactly A(eta).

After replacing the stronger event and the ratio as above, the contribution for each eta is bounded by
\[
 \rho_D^{(1)}(\eta)G_D(a,v)
 E_{L,D}^{\varnothing,av}\!\left[
 r_H(P_\eta\cup P_{\zeta(n_2)},W)^2
 \sum_l1_{\{v\leftrightarrow b_l\ \mathrm{in}\ L\}\cap E_l^L(v)}
 \right].
 \tag{CBP13}
\]
For fixed eta the law, the backbone zeta(n_2) and its ratio do not depend on l. The events in the sum select the last target connected to v inside L, so their sum is at most one. It need not be one. The marginal second current is exactly the sourced current on D. Summing its complete backbone weights replaces G_D(a,v) times its backbone probability by rho_D^(2)(zeta). This proves F_H at most mathcal B_H.

All divisions in CBP13 are legitimate on a positive-weight eta because its selected positive-coupling path ensures G_D(a,v)>0. If G_L(v,b_l)=0, the undivided contribution is zero and the corresponding restricted-L connection is impossible. If b_l=v, the first source set is empty and the inserted connection is the length-zero event. These cases require no change of source law.

### Proof of the comparisons

Enlarging P_eta to P_eta union P_zeta decreases r by CBP3, and the zeta weights sum to G_D(a,v); hence mathcal B_H is at most mathcal P_H. Dropping r_H(P_eta,W)^2 at most one gives the unweighted first-exit prefix sum. Write eta as gamma followed by its last edge uv. The cut-first D order ensures that u was not visited earlier: otherwise all its cut edges would already have been inspected, with any odd one causing an earlier exit. Thus gamma is a complete endpoint backbone in S after outside-S edge deletion. OCB6--OCB7 give
\[
 \sum_{\eta:\,\text{last edge }uv}\rho_D^{(1)}(\eta)
 \le\tanh(j_{uv})G_S(a,u).
 \tag{CBP14}
\]
Multiplying by G_D(a,v) and summing proves the final inequality in CBP9. The edge set always excludes deleted W vertices. This proof uses finite spin GKS and switching, and supplies no stochastic ordering of current supports.

## 4. Ordered seed and a strict finite comparison

For disjoint U,B in H, order U={a_1,...,a_k}, put W_i={a_{i+1},...,a_k} and D_i=H minus W_i, and choose a_i in S_i contained in D_i minus B. Let N_{U,B} count complete full-H double-vacuum components meeting both sets. OCB12's exact greatest-index representative identity and CBP9 give
\[
 P_H^{\varnothing,\varnothing}(U\leftrightarrow B)
 \le E_HN_{U,B}=\sum_iF_H(a_i,W_i;B)
 \le\sum_i\mathcal B_H(a_i,W_i,S_i)
 \le\sum_i\mathcal F_{D_i}(a_i,S_i).
 \tag{CBP15}
\]
The count is of complete components, not their pieces inside S_i. The two-backbone refinement does not claim that crossing components remain distinct outside an observation box.

There is strict improvement over the old analytic sum at the actual beta_c in a finite free cubic box. Let H be a cube containing a=0 and w=e_1 with at least one retained neighbor of a outside U={a,w}. Take B=H minus U, order a before w, and set S_1={a}, S_2=U. For any P containing a and disjoint from w,
\[
 r_H(P,\{w\})\le\operatorname{sech}(\beta_c)<1.
 \tag{CBP16}
\]
To verify this elementary bound, add edges incident to P in H and H minus w, as in CBP2. On the direct a--w edge the deleted-domain increment is zero, while its full correlation at variable coupling s is at least tanh(s). This contributes log cosh(beta_c); all other differences are nonnegative. Consequently the first summand obeys mathcal P_H(a,{w},{a}) at most sech²(beta_c) mathcal F_{H minus w}(a,{a}), and the old flux there is positive. The second summand is no larger than its old flux. Thus the new sum in CBP15 is strictly smaller than that old sum.

This is a comparison of uncapped finite upper bounds, not a claim of strictness after capping at one or a uniform asymptotic gain. On a forest, normalized partitions are products of cosh(j_e), so r_H(C,W)=product over C--W edges of sech(j_e). In particular the contact factor alone has no distant-pair suppression there. Neither finite strictness nor randomized seed ordering supplies the missing macroscopic estimate.

## 5. A fixed-path control of complete backbone tails

Now every retained lattice edge has coupling beta_c and H may be any fixed retained subgraph of Z3. The additional proof input for the infinite passage is P333 [DV](https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/boundary-pinning-and-deleted-domain-vacuum-finiteness.md), DV2 and its finite-volume version. If Q_G^0 is a single vacuum on a finite free retained outer graph G, then
\[
 Q_G^0(C_z\not\subset B_M)
 \le Q_G^{00}(C_z\not\subset B_M)\le m_M(z)^2,
 \qquad m_M(z)=\langle\sigma_z\rangle_{B_M}^{+}\longrightarrow0
 \tag{CBP17}
\]
for each fixed z as integer M tends to infinity, when G contains the retained geometry through B_{M+1}. The first comparison adds an independent vacuum on the same graph. The second and the qualitative critical magnetization limit are the adopted DV inputs. There is no rate and no simultaneous all-mask coupling.

Let distinct a,v be joined by a fixed simple retained path pi, and put tau_pi=product over its edges of tanh(beta_c)>0. For every such finite G containing pi, a complete a-to-v backbone satisfies the unnormalized tail bound
\[
 \sum_{\zeta:\,P_\zeta\not\subset B_M}\rho_G(\zeta)
 \le \tau_\pi^{-1}\sum_{z\in V(\pi)}m_M(z)^2,
 \qquad V(\pi)\subset B_M.
 \tag{CBP18}
\]
The bound is uniform in the outer G under the same containing-geometry condition, for any deterministic backbone order restricted from a fixed order on H.

Here is a direct parity proof, included to keep the source normalizer visible. Conditional on its parity omega, a current's counts on distinct edges are independent Poisson-weighted counts restricted to that parity. The vacuum parity mass is proportional to product_e t_e^(omega_e), with t_e=tanh(j_e). Toggling the simple path pi sends even parity to source parity {a,v}. The target parity law is the pushforward of the tilted vacuum parity law with exact density
\[
 \frac{1}{G_G(a,v)}\prod_{e\in\pi}t_e^{\,1-2\omega_e}
 \le \frac{\tau_\pi^{-1}}{G_G(a,v)}.
 \tag{CBP19}
\]
Its expectation is one by the two parity partition sums. Retain all counts outside pi and resample the counts on pi with their new parities. This constructs exactly the sourced current; only pi edges can change. Every component of the new support meeting pi lies in the union of the old vacuum components meeting V(pi), together with pi itself. Thus an a-component escape from B_M requires one of those old vacuum components to escape. Apply the density bound, a union bound and CBP17. A backbone escape implies its sourced component escapes; multiplying by its exact normalizer G_G(a,v) gives CBP18. This is a finite-path change of measure, not domination by a source-free law without a cost.

The factor tau_pi^-1 may be exponentially large in the path length. Both pi and M are fixed before the outer free limit, and then M grows. No bound for moving macroscopic sources, no uniform quantitative magnetization rate and no IIC conclusion is drawn.

## 6. Fixed-window critical passage

For real r>=0, B_r denotes the lattice cube with infinity norm at most floor(r). Fix an integer t>=2, a finite U contained in B_{t-1}, a seed order, and sets a_i in S_i contained in B_{t-1} minus W_i. Exhaust the full lattice by H_L=B_L, with integer L>=t. Use one fixed base order on the countable lattice edges; prioritize the finite S_i cut for the first backbone, and put all W_i-incident edges last when extending either cavity order to H_L. Only relative orders at finite-degree vertices matter. Restrictions to the outer boxes are coherent.

For each finite edge deletion I, the ratio Z_{H_L minus I}/Z_{H_L} is the bounded local spin expectation of exp(-sum over I j_e sigma_{e_-}sigma_{e_+}). The analogous assertion holds in any fixed deleted domain. Vertex deletion is the deletion of its finitely many incident edges, with isolated vertices contributing one. Therefore all ratios r, residual ratios and finite-trail weights in CBP5--CBP10 have positive cofinal limits. These are limits of ratios of finite partitions; no infinite partition function is introduced. The local spin limits are the fixed-domain limits in OCB and DV.

For a fixed eta, select a simple a-to-v path pi_eta from its selected edges. It lies in B_t and avoids W_i. CBP18 gives a uniform tail for the second backbone zeta, with tau_pi_eta fixed. For each fixed M, there are only finitely many complete trails contained in B_M, and their inspection sets are finite and stable in sufficiently large outer boxes. Termwise passage on that finite collection, followed by M tending to infinity using CBP18, proves
\[
 \sum_{\zeta\ \mathrm{finite}\ a\to v}\rho_{\mathbb Z^3\setminus W_i}^{(2)}(\zeta)
 =G_{\mathbb Z^3\setminus W_i}^{\mathrm f}(a,v).
 \tag{CBP20}
\]
It also passes the zeta sum weighted by r_H(P_eta union P_zeta,W_i)^2, since that factor is in [0,1]. There are only finitely many first-exit prefixes eta at fixed S_i: they use finitely many internal and cut edges and inspect only a fixed finite neighborhood. Consequently mathcal B_{H_L}(a_i,W_i,S_i) converges to the nonnegative countable sum mathcal B_infinity(a_i,W_i,S_i). Its identical full-domain expression CBP10 passes by the termwise exact equality and the same cavity-side tail bound.

The event that U reaches H_L minus B_{t-1} is exactly the first-exit event in the edge window E(B_t). OCB16's local integer-current total variation passes this event to two independent original infinite vacua. Passing the finite inequality CBP15, not its nonlocal component count, proves
\[
 P_{\infty,\infty}^{\varnothing,\varnothing}
       (U\leftrightarrow\mathbb Z^3\setminus B_{t-1})
 \le\sum_i\mathcal B_\infty(a_i,W_i,S_i)
 \le\sum_i\mathcal F_{\mathbb Z^3\setminus W_i}(a_i,S_i).
 \tag{CBP21}
\]
The last expression is the original OCB17 cavity flux. No moving complete-component event, full-current configuration total variation, current-domain stochastic ordering or exchange of the M,L,scale limits has been used.

## 7. Original root-mass application and the unpaid estimate

Keep the exact OCB20--OCB21 experiment. For real R>=1 and T>=R with t=floor(T)>=2, draw K=K_{B_T}(0) from free FK-Ising in B_T, with q=2 and p=1-exp(-2beta_c), biased by
\[
 d\nu_{R,T}^{\mathrm f}
 =\frac{|K\cap B_R|}{\chi_{R,T}^{\mathrm f}}d\phi_{B_T}^{\mathrm f},
 \qquad\chi_{R,T}^{\mathrm f}=\sum_{x\in B_R}G_{B_T}^{\mathrm f}(0,x)>0.
 \tag{CBP22}
\]
Independently sample the original infinite double vacuum. Let K^+ contain K and all its nearest neighbors. Let q_T(K) be its probability of no connection from K^+ to outside B_{t-1}, and Q_{R,T}=E_nu q_T(K), exactly as in OCB and VCB.

If K^+ meets the target, set b_T^bb(K)=1. Otherwise, with U=K^+, let
\[
 b_T^{\rm bb}(K)=
 \min\left\{1,\inf_{\pi,\mathcal S}
                  \sum_i\mathcal B_\infty(a_i,W_i,S_i)\right\}.
 \qquad
 0\le b_T^{\rm bb}(K)\le b_T(K),\quad
 Q_{R,T}\ge1-E_{\nu_{R,T}^{\mathrm f}}b_T^{\rm bb}(K).
 \tag{CBP23}
\]
Here b_T is the old OCB22 cost. The infimum ranges over the finite set of seed orders and subsets S_i in the fixed window; the base edge orders are the fixed deterministic orders above, not an additional infinite optimization. The admissible family is nonempty because singleton S_i are allowed. For an empty seed set outside this application the cost is zero. At each fixed t there are finitely many K, so all choices and averages are measurable. The boundary-overlap sector remains in the same expectation with cost one. Conditioning on K never changes the independent current law.

The concrete unresolved assertion is the existence of a single c>=16, theta<1 and R_0 such that
\[
 E_{\nu_{R,cR}^{\mathrm f}}b_{cR}^{\rm bb}(K)\le\theta
 \quad\hbox{for every real }R\ge R_0.
 \tag{CBP24}
\]
It is a sufficient condition through CBP23, not a result of this paper. The new cost is pointwise no larger than OCB's old cost, but finite strictness does not give the uniform gap in CBP24. OCB24's existing FBR/VCB confinement implication can be used only after this estimate is paid, at that same c and with its stated additional bound c>=2C_B when needed. No enlargement of c is assumed to preserve CBP24. The present proof supplies neither that estimate nor a Binder floor.

## 8. Source and author scope

All repository sources were fetched read-only at immutable main bc175f5bff3d515466877fba44e8a886c1953bf3. The following exact bodies were read completely for this manuscript.

| Source | Git blob | UTF-8 bytes / LF | Use |
| --- | --- | ---: | --- |
| Own OCB main | 22d9c2ca86489a9ea126eb287dfcda978c2ecca3 | 36435 / 321 | Standard finite backbone/switching implementation, complete-component ordered identity, fixed-window passage and original FK bias. |
| Own OCB complete review | 407bf5f04c561630c8d18dd6d6e8e53cc3da007b | 37093 / 183 | Exact adopted normalization, first-exit and integer-radius scope. One existing review, not another vote here. |
| P333 DV main | b73250b32e6afa037988ba5b60b5c078e8dd703a | 13161 / 155 | Uniform finite-outer vacuum escape bound by the ambient plus magnetization squared, and its fixed-domain critical limit. |
| P333 DV complete review | df8c181ca4b5596d12cc745dbd6db46607fd9900 | 18245 / 91 | Exact DV law, boundary pinning argument, finite containing-geometry condition and no-rate scope. |
| Own problem | f6353098d2c237c8bab5945f08eb0496ab962083 | 2616 / 18 | Fixed pure-power full-mesh, mixed-moment, non-Gaussian and complete OS/Mobius target. |

The separate source ledger records SHA256, exact path and reading scope, together with bounded exploratory searches. The standard parity toggle and inspected-coordinate factorization are proved explicitly above and are not claimed as newly discovered general mechanisms. P333's older source-coupling note fc96af578140a27dcb39ea2384160880bfb849fe was fetched whole but only its first 13500 characters, Sections1--5 and the start of6, were read for overlap; neither its remaining main nor its review is adopted. The immediate OCB and DV ancestor papers/UC proofs are not claimed newly read in full by this author. Their source-local reading records remain their own. OCB's existing FBR/VCB implication is cited with its explicit source chain; no new complete FBR or VCB review is claimed.

The entire own batch92 cavity diagnostic 42dd5c73926f0107d6d2fbe165f0b796bf3d249c was read as unadopted research history. Its positive pinned-field remainder blocks a naive spin-deletion telescope; the present proof does not use that diagnostic as a theorem premise. The new estimate instead retains the complete-component ratio through switching and cancels actual backbone normalizers. A bounded 2026 primary-paper check found no usable ordinary double-current FKG or full support domination; the colored, oppositely ordered FK couplings concern their stated other marginals. They are not premises of CBP1--CBP24.

The author independently found the elementary direct-contact penalty, and root independently suggested that same penalty afterwards. This overlap is recorded once and is not an independent review. The stopped-pair retention, exact two-residual cancellation and fixed-path tail derivation were constructed by batch93_boundary. Root requested careful inspection-order, last-target, exit-endpoint and fixed-window checks after receiving the initial proposal; those are author-side scope feedback, not an independent mathematical vote. No other agent supplied a proof step of this manuscript before freeze.

Only text retrieval, reading, algebraic reasoning, local text preservation and cryptographic identity bookkeeping were performed. No mathematical program, symbolic checker, simulation, enumeration or inherited helper was run. The root AGENTS.md was read in full; AGENTS2 was not read. All other units and repository paths were read-only; this author wrote only the isolated batch93-boundary intake. The manuscript's original-model uniform amplitude, pure-power normalization, scaling-limit uniqueness and full conformal conclusions remain open.
