# Original two-parity stopping and a common vacuum connection kernel

2026-10-08 UTC, Ising 3.3.4, research batch 14. Author: native14. **New finite theorem and fixed-source critical passage; non-author review pending.** Peer checkpoint: `6e7c48b5a02105e248f7ca77c085e90682216006`. The complete original non-Gaussian conformal-limit problem remains open.

The new construction stops two original sourced parities together, before conditioning on physical collision. Its unexplored remainder consists of two genuine independent vacuum currents on one common edge-deleted graph. The source law keeps the denominator \(V_w^2\), rather than a fourth-deficit denominator. This differs from the credited 3.3.2 [same-source Z4 stopping theorem](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/same-source-stopping-core-cloud.md), whose exact law is collision-conditioned. Neither construction supplies a positive critical crossing average by itself.

After independent padding of the queried double-even edges, the new conditional physical connection is exactly a two-set hitting event in the common double-vacuum remainder. A finite covariance certificate for this event is proved below using the credited HP hitting/prediction identity and CK vacuum-cloud second moment. The construction preserves all four physical occurrences, including the branch where both parity sources vanish. It exposes neither the whole lattice parity field nor a successful reserve path selected after its edges were read.

## 1. The original source law and a parity normalization

Let \(\mathcal G=(V,E)\) be a finite loopless free graph, with finite nonnegative pair couplings \(J_e\). Parallel edges may be retained as distinct edges. Write
\[
t_e=\tanh J_e,\qquad
\mathcal Z_A(L)=\sum_{\substack{\zeta\subset E(L)\\\partial\zeta=A}}
                  \prod_{e\in\zeta}t_e,
\qquad \mathcal Z_0(L)=\mathcal Z_{\varnothing}(L).
\tag{NS1}
\]
All vertices are retained when edges are deleted. These are high-temperature parity partition sums, not factorial-current partition sums; the latter equal \(\mathcal Z_0(L)\prod_{e\in E(L)}\cosh J_e\) in the vacuum sector.

Fix \(w\ge0\), not identically zero, and put
\[
X_w=\sum_xw_x\sigma_x,\quad
V_w=E_{\mathcal G}X_w^2,\quad
\delta_w=-\frac{\kappa_4(X_w)}{2V_w^2}.
\tag{NS2}
\]
Draw two independent ordered pairs \((a,b),(c,d)\), each with density \(w_aw_bG_{\mathcal G}(a,b)/V_w\), then their two original independent sourced currents \(n_1,n_2\). Their source sets are \(A_1=\{a\}\triangle\{b\}\) and \(A_2=\{c\}\triangle\{d\}\). A pair with zero correlation has zero mixture mass. Its physical labels need not be deleted when the parity sources cancel.

Let \(Q_w\) be this entire original experiment and let \(E_4\) mean that its four physical occurrences lie in one positive-support component of \(n_1+n_2\). The adopted finite arbitrary-label switching identity is \(Q_w(E_4)=\delta_w\). With \(\zeta_i=\operatorname{odd}(n_i)\), cancellation of the endpoint correlation and the sourced parity normalizer gives the exact unconditioned joint law
\[
Q_w(a,b,c,d,\zeta_1,\zeta_2)
=\frac{w_aw_bw_cw_d}
       {V_w^2\mathcal Z_0(\mathcal G)^2}
 \prod_{e\in E}t_e^{\zeta_1(e)+\zeta_2(e)}
 \mathbf1_{\{\partial\zeta_1=A_1,\ \partial\zeta_2=A_2\}}.
\tag{NS3}
\]
The convention \(0^0=1\) covers zero couplings; only positive-probability records are conditioned on. Formula NS3 uses the same nonnegative source in all four physical positions. It is not the law obtained by dividing a four-source connected mass by its own total.

## 2. A common query set that balances both colors

Choose deterministic vertex and incident-edge orders. In increasing free boxes use restrictions of ambient-compatible orders. Initially set \(F=\varnothing\), with two empty exposed parity fields. At a current record \(\eta_i=\zeta_i|_F\), extend \(\eta_i\) by zero outside \(F\), and compute the full residual source vectors
\[
q_i=A_i\triangle\partial\eta_i,\qquad i=1,2.
\tag{NS4}
\]
If both are empty, stop. Otherwise choose the first vertex belonging to \(q_1\cup q_2\), and its first unqueried incident edge. **Query both parity values on that same edge**, append the edge to \(F\), and repeat. The choices use the past and marks only.

If a selected vertex had no unqueried incident edge, the original full parity constraint would already make each of its residual source bits zero. Thus a query is always available when needed, and the finite procedure stops after at most \(|E|\) queries. At stopping,
\[
\partial\eta_1=A_1,\qquad \partial\eta_2=A_2,
\qquad H=\mathcal G\setminus F.
\tag{NS5}
\]
Write the complete stopping record as
\(\alpha=(a,b,c,d,F,\eta_1,\eta_2)\). It contains the zero values of both colors on every queried edge. The deterministic rule reconstructs the query order from this record.

**Cylinder property.** Every full parity completion agreeing with \((\eta_1,\eta_2)\) on \(F\) follows precisely the same query history and stops at the same time. The stopping condition in NS4 reads only exposed values. Conversely, by NS5, any two vacuum parity fields on the common graph \(H\) complete that history legally. Therefore
\[
\boxed{\begin{aligned}
Q_w(\alpha)
&=\frac{w_aw_bw_cw_d
          \prod_{e\in F}t_e^{\eta_1(e)+\eta_2(e)}
          \mathcal Z_0(H)^2}
        {V_w^2\mathcal Z_0(\mathcal G)^2},\\
(\zeta_1|_{E(H)},\zeta_2|_{E(H)})\mid\alpha
&\sim\nu_H^0\otimes\nu_H^0.
\end{aligned}}
\tag{NS6}
\]
Here \(\nu_H^0(\zeta)=\mathcal Z_0(H)^{-1}\prod_e t_e^{\zeta(e)}\mathbf1_{\{\partial\zeta=\varnothing\}}\). In particular the two colors in NS6 are independent and live on the **same** graph. There is no collision conditioning and no factor \(1/\delta_w\).

The record's weight need not factor into independent single-current stopping weights: sharing the query set is essential. NS6 follows from the whole cylinder, not merely from the fact that two randomly selected exposed subgraphs have balanced source boundaries.

## 3. Geometry of the exposed cores, with every physical root retained

Let
\[
O_\alpha=\{e\in F:\eta_1(e)=1\ \hbox{or}\ \eta_2(e)=1\}.
\tag{NS7}
\]
Take its positive-edge components and retain every physical marked vertex as a singleton if it is isolated. Every nonempty edge component created during the algorithm contains a physical mark. Indeed, a query origin with no previously exposed positive incident edge can be unbalanced only because one of its initial physical source bits is nonzero. Otherwise it already belongs to a marked exposed component. Every new positive edge is attached to such an origin, so it cannot create an unmarked component.

At termination, each \(O_\alpha\)-component carries an even number of the two color-1 occurrences and an even number of the two color-2 occurrences. This follows by summing each equation \(\partial\eta_i=A_i\) over the component: no exposed \(\eta_i\)-edge leaves it. Consequently the two occurrences of each color are together. Their common vertex is retained in the repeated-pair case even if its initial parity charge was empty. The resulting marked union has either one component containing all physical occurrences, or exactly two distinct components, containing \((a,b)\) and \((c,d)\) separately. Call their vertex sets \(A_-\) and \(A_+\) on the latter branch; call their union \(A\) in both branches.

Every query origin belongs to final \(A\). The preceding induction proves this even for queried double-zero edges. Thus
\[
F\subseteq\{e:e\cap A\ne\varnothing\},\qquad
U:=A\cup V(F)\subseteq\mathcal N_1(A).
\tag{NS8}
\]
On the simple cubic lattice, \(|F|\le6|A|\) and \(|U|\le7|A|\). In a general graph use its actual incidence degrees instead. In particular, there are no queried edges whose two endpoints lie outside \(A\).

If both source pairs are repeated at different roots, the algorithm stops at once with \(F=O_\alpha=\varnothing\), \(A_-=\{a\}\), \(A_+=\{c\}\). If all four occurrences coincide, it also stops at once, with one marked singleton. If a physical vertex is shared across the two source pairs, the marked cores cannot be disjoint, so the first branch applies. All these branches have their original positive source weights; none is removed from NS3 or NS6.

The sets \(A_-\), \(A_+\) are called exposed cores only for this new stopping rule. They are not asserted to be the complete marked odd components of either individual current. A query can reveal a positive edge of the other color and thereby absorb part of a formerly unmarked odd loop. Nor are these cores the Z4 core in CK.

## 4. Independent queried padding and the exact common-vacuum kernel

Conditional on the two full current parities, factorial weights make magnitudes independent over edges and colors. On an edge that is even in both colors, the probability of zero union multiplicity is \(\operatorname{sech}^2J_e\), hence its union support probability is
\[
p_e=1-\operatorname{sech}^2J_e=t_e^2.
\tag{NS9}
\]
This same conditional sampling is valid after \(\alpha\), since that record has revealed only parities. Define independent Bernoulli variables \(\xi_e\) with parameters \(p_e\) on queried edges with \(\eta_1(e)=\eta_2(e)=0\), and set
\[
B=O_\alpha\cup\{e\in F:\eta_1(e)=\eta_2(e)=0,\ \xi_e=1\}.
\tag{NS10}
\]
All these variables are independent of the two vacuum currents \(m_1,m_2\) on \(H\) provided by NS6 after their ordinary conditional magnitudes have also been filled. Thus the **entire original support** has the conditional representation
\[
\operatorname{supp}(n_1+n_2)\mid(\alpha,\xi)
\ \overset{\rm law}{=}\ B\cup\operatorname{supp}(m_1+m_2),
\qquad (m_1,m_2)\sim P_H^{00}.
\tag{NS11}
\]
This is an equality of an uncolored support marginal. The restrictions \(n_1|_{E(H)},n_2|_{E(H)}\) themselves are independent vacuum currents under \(\alpha\), but the padding record \(\xi\) retains only the queried union support, not each queried current count. Filling each parity-conditioned count kernel restores the full original two-colored current law if that is desired.

On the branch where \(B\) already connects all marks, put \(h(\alpha,\xi)=1\). Otherwise let \(T_-\) and \(T_+\) be its two marked component vertex sets. By NS8 every other vertex of \(B\) is isolated: its positive edges all touch the original exposed cores. Hence
\[
\boxed{\quad
h(\alpha,\xi)
=P_H^{00}\{\text{one vacuum-union component meets both }T_-\text{ and }T_+\},
\qquad
\delta_w=E_{Q_w}E_\xi h(\alpha,\xi).
\quad}
\tag{NS12}
\]
For the event equality, if a remainder component meets both marked \(B\)-components, their union connects. Conversely take any connection between them in \(B\cup\operatorname{supp}(m_1+m_2)\), and collapse every remainder component and the two marked \(B\)-components. There are no other nontrivial \(B\)-components through which to alternate. A path from the minus to the plus marked component must therefore contain a remainder component incident to both. Equivalently one can take the first remainder component in a traversed connection that reaches the plus core after its last visit to the minus core.

Unmarked components in the vacuum remainder have all been retained. They may be part of that connecting component; no two-independent-augmented-component law has been substituted. The sampling order is \(\alpha\), queried padding, then the common vacuum remainder. A port choice measurable in \((\alpha,\xi)\) is therefore legitimate before the remainder is read.

The exact kernel NS12 also provides a lower bound without any multi-visit estimate:
\[
h(\alpha,\xi)\ge
\max_{s\in T_-,\ t\in T_+}G_H(s,t)^2
\tag{NS13}
\]
on the disjoint branch, by ordinary double-vacuum singleton switching. The correlations here are those of the actual edge-deleted graph \(H\). Replacing them by the larger full-graph correlations reverses the needed direction and is not permitted.

## 5. A computable many-port certificate from residual spin covariances

The following deterministic lemma is independent of the stopping construction. On any finite free ferromagnetic graph \(H\), take nonempty disjoint sets \(A_0,B_0\), a nonnegative observer \(g\) supported on \(B_0\), and the actual covariance matrix \(G_H\). Finite couplings give strictly positive spin atom probabilities, so the finite principal matrix \(G_{A_0}\) is positive definite. Define
\[
\begin{aligned}
q_t&=G_H(t,A_0)G_{A_0}^{-1}G_H(A_0,t),\\
Q_g&=\sum_tg_tq_t,\qquad
S_g=\sum_{s\in A_0}\sum_tg_tG_H(s,t)^2,\\
\Lambda_g&=\|\operatorname{diag}(\sqrt g)G_H\operatorname{diag}(\sqrt g)\|.
\end{aligned}
\tag{NS14}
\]
The norm is on the finite positive support of \(g\). The claimed bound is
\[
\boxed{\quad
P_H^{00}(A_0\leftrightarrow B_0)
\ge\frac{Q_g^2}{S_g(Q_g+2\Lambda_g)}.
\quad}
\tag{NS15}
\]
If \(g=0\) or \(S_g=0\), define this lower bound to be zero. One may take the maximum with NS13. Arbitrary signed coefficients are allowed inside the optimal linear predictor defining \(q_t\); the observer \(g\) used to average the nonnegative hitting probabilities remains nonnegative.

Here is a reconstruction of the inputs and the complete combination. Let \(C_{A_0}\) be the union of all double-vacuum components meeting \(A_0\), and set \(M=\sum_tg_t\mathbf1_{\{t\in C_{A_0}\}}\), \(\mu=E^{00}M\). The finite [HP identity (12)](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md) for repeated source \(t=t\) gives
\[
q_t\le E_H|E_H[\sigma_t\mid\sigma_{A_0}]|^2
       \le P_H^{00}(t\leftrightarrow A_0).
\tag{NS16}
\]
The first inequality is ordinary linear projection inside the full spin observation space. The second is HP's exact nonnegative partition-ratio variance remainder. It is not a comparison obtained by switching an arbitrary event to an unrelated source law. Consequently \(Q_g\le\mu\le S_g\), the latter inequality being the singleton union bound.

For clarity the credited CK19 second moment used here can be reconstructed on this deterministic graph. Its three-vertex bound is
\[
P_H^{00}(s,t,u\text{ all joined})
\le2G_H(s,t)G_H(s,u)G_H(t,u).
\tag{NS17}
\]
For \(t\ne u\), put \(v=G_H(s,t)\), \(w=G_H(s,u)\), \(c=G_H(t,u)<1\). Global spin flip makes the predictor of \(\sigma_s\) from \(\sigma_t,\sigma_u\) exactly linear, with energy \((v^2+w^2-2cvw)/(1-c^2)\). Applying HP to the hitting event and subtracting the two singleton probabilities shows that the three-vertex connection is at most \([2cvw-c^2(v^2+w^2)]/(1-c^2)\le2cvw\). For \(t=u\), singleton switching proves NS17 directly. Coincidences with \(s\) are also included.

Expand \(EM^2\) into pairs \((t,u)\) in the same remainder component and in different components. The same-component terms, after a union bound over a seed \(s\in A_0\), are at most
\(2\sum_{s\in A_0}v_s^T[\sqrt g G_H\sqrt g]v_s\le2\Lambda_gS_g\), where \(v_s(t)=\sqrt{g_t}G_H(s,t)\). This includes every diagonal. For the different-component terms, reveal the complete component of \(t\), including its internal records and zero crossing counts. Its exterior is a fresh double vacuum on the induced vertex complement of this fixed \(H\). Ordinary correlation monotonicity bounds the expected mass of remaining components meeting \(A_0\) by \(S_g\). Summing over the first mass gives at most \(S_g\mu\). Therefore
\[
EM^2\le S_g\mu+2\Lambda_gS_g.
\tag{NS18}
\]
This is CK19's deterministic-seed result, credited rather than claimed as new. Cauchy--Schwarz now gives
\[
P(M>0)\ge\frac{\mu^2}{S_g(\mu+2\Lambda_g)}
        \ge\frac{Q_g^2}{S_g(Q_g+2\Lambda_g)},
\tag{NS19}
\]
because \(x\mapsto x^2/(x+2\Lambda_g)\) is increasing for \(x\ge0\). The event \(M>0\) implies \(A_0\leftrightarrow B_0\), proving NS15. No claim that the seed sum \(S_g\) is comparable from above to the actual cloud mass is used.

Apply NS15 to any \((\alpha,\xi)\)-measurable nonempty subsets \(A_0\subseteq T_-\), \(B_0\subseteq T_+\), with any such observer \(g\). On the already joined branch use one. On the other branch take the maximum of zero, NS13 and the chosen NS15 certificate, calling it \(\mathcal C(\alpha,\xi)\). Then
\[
\boxed{\qquad
0\le\mathcal C(\alpha,\xi)\le h(\alpha,\xi)\le1,
\qquad \delta_w\ge E_{Q_w}E_\xi\mathcal C(\alpha,\xi).
\qquad}
\tag{NS20}
\]
A supremum over the finite choices of port subsets and over nonzero rational nonnegative observer vectors is also measurable and remains a lower bound. Homogeneity permits normalizing \(\sum_tg_t=1\). This is an original-probability covariance input to investigate; it does not assert that its average is uniformly positive.

## 6. The actual critical full Gaussian source

The finite statements require no dimension or critical premise. Their passage to the prescribed critical free state uses only the fixed-source current localization already adopted in [NP §7](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md), and ordinary finite-spin marginal convergence. The source-scale order is kept explicit.

First fix a finite ordered source tuple. The adopted finite-local parity tilt and count resampling from a double vacuum give almost sure finiteness of every component of two original fixed-source currents. Retain the complete finite records of the positive components containing \(a\) and \(c\), including **both individual parity categories**, internal edges and zero crossing counts. Binary total support alone would not determine NS4. Local integer-current convergence and the finite-alphabet escape argument give total-variation convergence of these marked records under free outer exhaustion. This is the same fixed-source mechanism reconstructed in NP §7.2; its source-dependent constants are not used uniformly in a growing source diameter.

Every queried origin lies in one of these marked positive components, and every queried edge is incident to their finite union. The ambient-compatible algorithm therefore terminates almost surely in the infinite fixed-source experiment. Its finite record and queried padding are determined by a finite marked-component record, so their law has the same total-variation passage. No infinite exterior parity field has to be conditioned on to define \(\alpha\).

For a fixed positive-probability limiting \(\alpha\) and padding record, \(F,T_-,T_+\) are fixed finite sets. The free graph \(H_L=\Lambda_L\setminus F\) converges with this same deleted edge set. Its double-vacuum law is the ordinary full-graph double vacuum conditioned to have zero currents on \(F\); the conditioning event has positive limiting probability at every fixed finite \(F\). Its marked components are therefore finite almost surely. Local convergence followed by the same finite-set no-escape argument passes the hitting probability in NS12 to the actual double vacuum on \(\mathbb Z^3\setminus F\). Thus NS12 remains an exact conditional kernel, understood by positive atom ratios and finite-set limits, not by an unproved uniform-in-scale exterior sampling theorem.

The residual correlations \(G_{H_L}\) converge on each finite port set. Their limiting finite covariance matrices are positive definite by finite energy, so the inverse in NS14 converges as well; its entries, \(S_g\), \(Q_g\), and the finite spectral norm converge for each fixed record and observer. NS15--NS20 pass for every fixed finite choice. One can then take the stated countable supremum directly in the limiting deterministic lemma. All connection certificates are bounded by one. Total-variation record passage, followed by finite-family truncation of the countable record set, passes their expectations without any unbounded-core uniform-integrability claim.

Now fix one real \(R\ge1\) and keep the original full Gaussian source
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
V_R=E X_{w_R}^2,\qquad
\delta_R=-\kappa_4(X_{w_R})/(2V_R^2).
\tag{NS21}
\]
After the free outer limit for finite source support, remove a source cutoff \(w^{(L)}=w_R\mathbf1_{\Lambda_L}\) under the same infinite current kernel. Its single ordered-pair law is exactly the full source law conditioned on both endpoints being in \(\Lambda_L\), with probability \(V_{w^{(L)}}/V_R\). For two pairs the conditioning probability is the square. Hence their joint endpoint-and-current laws have total-variation distance
\[
1-\left(\frac{V_{w^{(L)}}}{V_R}\right)^2\longrightarrow0.
\tag{NS22}
\]
The source is summable and \(|\sigma_x|=1\), so its second and fourth moments converge by deterministic source tails. The exact stopping kernel and every bounded certificate therefore pass to the original complete Gaussian source at this fixed real \(R\). Only afterward may \(R\) vary; restricting it to the established SQ sequence changes none of these source definitions. In particular,
\[
\boxed{\quad
\delta_R=E_{Q_{w_R}}E_\xi h_R(\alpha,\xi),\qquad
\delta_R\ge E_{Q_{w_R}}E_\xi\mathcal C_R(\alpha,\xi).
\quad}
\tag{NS23}
\]
No new lower envelope for \(G_{\mathbb Z^3\setminus F}\), positive original core event, or positive average on the right of NS23 is proved. The prior same-SQ \(\delta_R\ge cR^{-1/2}\) remains its separately reviewed statement; the present construction does not improve that rate.

## 7. Necessary failure boundaries and source comparison

**Stopping each color separately does not produce NS6.** Consider a triangle \(\{0,1,2\}\) with positive finite couplings. Take the first source \(0\triangle1\) and a repeated second pair at root 2. A first-current parity \(\{01\}\) has positive weight. If its separate rule queries edge \(01\) first, it stops immediately. The second rule starts with empty charge and stops without a query. Its genuine vacuum parity nevertheless has positive probability to be the complete triangle. Removing the union \(F=\{01\}\) would then leave this second current odd on \(02\) and \(12\), with residual source \(0\triangle1\), not vacuum. Under the shared rule the queried second parity on \(01\) is also one, so the second residual charge is nonzero and the algorithm must continue. This explicit positive-weight example explains why query synchronization is part of the theorem.

**The new cores are not a freely interchangeable native observation.** The triangle example already lets the joint procedure follow a source-free odd cycle of the second color after the first-color query. More generally its core can grow through alternating exposed pieces. The new [weighted native initial-magnetization theorem NI1--NI22](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/weighted-native-initial-magnetization.md) and its full review were read. Their coefficient-one covariance budget is valid for an independent pin geometry, but their \(P_w(H_{\rm nat})/V_w\le2\delta_w-\delta_w^2\) uses the complete marked odd component of **one original sourced current**. NS7's shared core is not that set. No such upper bound has been transferred to it.

**The collision-conditioned CK cloud target is not an original positive event.** CK's exact Z4 lift and its finite scalar cloud estimate were read and reconstructed. Even if its open CK25 upper core-potential square budget were obtained, its stated original lower-quantile consequence still has the factor \(\delta_R\). This is why NS6 begins from the unconditioned pair-pair parity law. The deterministic CK19 bound is valid on any fixed residual graph, and this is the part explicitly reused in NS18.

**Two-point deletion cannot be ignored.** NS13--NS20 need the exact \(G_H\). GKS only gives \(G_H\le G_{\mathcal G}\), which supplies an upper comparison, not the required lower bound. Independent padding may attach new ports, but it does not justify replacing the residual covariance by the original full-space one. The original endpoint separation event from the prior native path floor alone supplies no lower bound on this residual matrix.

**The optional-reserve and direct-native comparisons remain distinct.** The 3.3.5 [NR manuscript](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-recovery-response.md) was read for its exact original accepted-law capture identity and depth budget. It conditions on the full two parity fields, retains all their components, and captures a boundary through unread reserve. NS6 instead leaves unqueried parity variables in a genuine vacuum remainder. NR's \(O(D+1)\) contact budget has not been declared a bound on the new port energy or on a deleted-graph covariance loss. Its separate review and accepted-cost ancestry were not freshly audited here.

The older 2/3 source-pairing theorems for complete odd-union meeting and direct intersection of the two individually marked odd components were also read. Their raw-channel normalization, formal labels and source symmetry are preserved. They do not assert that the *partially queried* NS7 cores already carry the same fraction, so no 2/3 claim is made for those cores. The full-parity corridor obstruction remains a warning about conditioning on rare exposed fibers, not a counterexample to an original critical average. These overlap sources do not provide NS23 with a positive amplitude.

## 8. Contribution and verification record

The joint Z2 stopping law NS4--NS12, its shared-graph requirement, the explicit source normalization, the retained repeated-root branches, and their fixed-source/full-Gaussian passage are proved here. The many-port certificate NS14--NS20 is a new combination of the credited deterministic HP and CK inputs, whose relevant proofs have been reconstructed above. It supplies a finite covariance quantity to estimate under the original stopped law. There is no claim of historical priority for parity factorization, single-current path exploration, current switching, or a general hitting/prediction method.

The exact source ledger records fetched immutable strings, current tree membership, bytes, SHA-256 and Git-blob hashes, the actual read ranges, and author/reviewer roles. The main CK and NI manuscripts and both companion reviews were read in full; their historical parent chains retain the explicitly bounded source depth described in those texts. HP was freshly read through line 225, including its full finite signed-field component proof and HP12--HP15. NP §7 was freshly read for the actual-law passage. The older path-capacity anchor was reread through its finite theorem and source-distance passage for comparison; its unrelated later radial-growth results are not premises. No new full primary-paper audit is claimed.

No positive original crossing average, independent positive Gaussian gain, full-scale transfer, fixed pure-power field limit, or complete Möbius covariance is asserted. The next substantive input for this construction is quantitative control of its **same-record residual covariance and available ports**, averaged before any collision conditioning. The exact kernel allows that question to be asked without silently changing the original law.

### Exact finite calibration, added after the mathematical draft freeze

The [checker](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/native_two_parity_stopping_batch14.py) and its [captured result](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/native_two_parity_stopping_batch14_result.json) enumerate exact high-temperature parity and Bernoulli support laws at \(\tanh J=1/3\). Across all 64 four-vertex simple graphs they check 11,752 feasible physical tuples, 63,640 full parity pairs and 56,632 stopping atoms, including 1,024 empty-query atoms. Every atom satisfies the NS6 completion count and exact parity weight, as well as the core and query-incidence assertions. These are complete finite parity sums, not a truncation of factorial-current counts.

For the triangle, four-vertex path and four-cycle, each with a positive source on every vertex, the independently summed spin fourth defect agrees exactly with both the original support average and NS12's stopping/padding/vacuum kernel, atom by atom before final summation. On 112 disjoint port examples the code also checks NS16--NS19 with a rational weighted-Schur upper bound in place of \(\Lambda_g\); this is a deliberately weaker certificate, not a numerical computation of the optimal spectral norm. The separate-stopping failure is additionally checked on an induced cubic plaquette: the first parity is edge \(01\), the second is the whole four-cycle with repeated root 2, and deleting only \(01\) leaves the second residual source \(0\triangle1\). Its positive-weight reason is the same as the triangle argument. The program checks the plaquette's Manhattan adjacency explicitly. These finite examples give no lower bound for an actual critical average.

This addition changes only this verification record. The 27,278-byte, 258-LF mathematical v1 is preserved separately with SHA-256 `7fd27d1bd1dac3b4625a741e66e1cff93cad331de5bfbd07eee6d8a4cc4448c0` and Git-blob identity `346dc16ba49c2c8a154d7bed9c3c35ac383d192b`. Its entire prefix, all NS1--NS23 displays and all proof/limit/scope paragraphs are unchanged.
