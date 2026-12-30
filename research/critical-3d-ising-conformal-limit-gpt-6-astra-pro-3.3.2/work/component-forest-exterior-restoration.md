# Component forests and the exact exterior variance response

**Unit: Ising 3.3.2. Batch137, independently reviewed and author-accepted finite and fixed-hole result, 2026-10-13 UTC. The original problem remains OPEN.**

This complete written manuscript was formed through the functioning GitHub route while the local execution environment is offline. It is not the missing local manuscript and does not inherit its review. The exact frozen draft subsequently received a complete independent review and actual author acceptance, preserved in the [reception record](review-component-forest-exterior-restoration.md). Root and /root/original_numerator_lower_tail_frontier are coformers. Root supplied the component-forest extension and the complete path expansion below; the writer had supplied the isolated-hole matching observation. Neither has an independent vote. The BPL136 probability corollary is deliberately left for a later document after actual receipt of its final source chain.

## 1. Actual finite graph and legal comparison

Let H be a finite loopless graph with finite ferromagnetic couplings J_e>=0, zero external field and free boundary. Parallel original edges can be regarded as their distinct actual edge indices. Let S be a vertex set and D the complete induced complement. Write its connected components as D_v, v in a finite index set V. One may instead use positive-coupling components; either convention is valid when fixed throughout the construction, though their admissible forest families need not coincide.

For a source f on H, set f_D=f1_D and
\[
X_D=\sum_{x\in D}f_x\sigma_x,\qquad
F_v(a)=E_{D_v}\!\left[\sigma_a\sum_{x\in D_v}f_x\sigma_x\right],
\qquad
d_{H,S}(f)=E_HX_D^2-E_DX_D^2.                 \tag{CFR1}
\]
The exact identities below allow real f. The lower comparisons use f>=0.

Choose a finite list of distinct centres p_e in S. For each centre choose two distinct actual cut edges p_e a_e and p_e b_e, whose exterior endpoints lie in different original components of D. Use reduced finite couplings j_e^- and j_e^+ satisfying 0<=j_e^\pm<=J_e^\pm, and put
\[
q_e^\pm=\tanh j_e^\pm,\qquad t_e=q_e^-q_e^+\in[0,1).       \tag{CFR2}
\]
There is only one chosen pair per centre. Different centres may use the same physical exterior port. Form a multigraph F on V, one edge per selected centre, joining the components containing a_e and b_e. Assume F is a forest. In particular it has no loop and no parallel-edge cycle. An empty forest is allowed; edges of transmission zero can either be retained in this forest or omitted.

Define H_F on the original vertex set by retaining all original internal couplings of D, removing every internal S edge and every unselected cut edge, and giving the selected cut edges the chosen reduced couplings. This is one simultaneous admissible weakening of H. Other S vertices are isolated. It is not a sum of independently evaluated comparison graphs.

For one centre, exact spin summation gives
\[
\frac12\sum_{\sigma_p=\pm1}
 e^{j^-\sigma_p\sigma_a+j^+\sigma_p\sigma_b}
 =\cosh j^-\cosh j^+\,(1+t\sigma_a\sigma_b).              \tag{CFR3}
\]
Since the centres are distinct and have no retained internal S edges, their integrations factor. Relative to the actual product measure
\(\mu_D=\bigotimes_{v\in V}\mu_{D_v}\),
the D marginal of H_F therefore has density
\[
\frac{1}{Z_F}\prod_{e\in F}(1+t_e\sigma_{a_e}\sigma_{b_e}),
\qquad
Z_F=E_D\prod_{e\in F}(1+t_e\sigma_{a_e}\sigma_{b_e}).       \tag{CFR4}
\]
The cosh constants cancel in this normalized density. Each factor is positive. The normalization must be evaluated rather than discarded.

## 2. Normalization and unchanged component marginals

**Claim CFR5.** For the forest construction,
\[
Z_F=1.                                                  \tag{CFR5}
\]
Moreover the marginal of every complete original component D_v is exactly its original free zero-field law.

To prove the normalization, integrate a leaf component of a nonempty forest. Only one remaining factor contains a spin from that component, and its one-point expectation is zero by spin flip. Its conditional expectation, with the neighbour spins held fixed, is one. Delete the leaf and its edge and repeat. Isolated components contribute one. The empty case starts with one.

For a component marginal, fix a component D_v and a bounded function of all its spins. In its tree, integrate leaves other than v until only v remains; trees not containing v integrate to one. This operation leaves precisely the original expectation of that function under \(\mu_{D_v}\). It proves equality of the complete marginal, not just of its second moment. Different forest trees are independent after normalization, since their density factors depend on disjoint original components. Each tree law has global spin-flip symmetry.

These arguments apply even if a selected coupling is zero. The forest groups remain independent groups of variables, whether or not every edge has positive transmission.

## 3. Exact covariance along the unique component path

Take different component vertices u,v in the same tree of F. Write their unique simple path as
\[
u=v_0 \xrightarrow{e_1}v_1\xrightarrow{e_2}\cdots
 \xrightarrow{e_m}v_m=v.
\]
Orient the port labels along this path: \(a_r\in D_{v_{r-1}}\) and \(b_r\in D_{v_r}\) are the two ports of edge e_r. Let \(t_r=t_{e_r}\). For x in D_u and y in D_v,
\[
G_{H_F}(x,y)
 =G_{D_u}(x,a_1)
   \left(\prod_{r=1}^{m}t_r\right)
   \left(\prod_{r=1}^{m-1}G_{D_{v_r}}(b_r,a_{r+1})\right)
   G_{D_v}(b_m,y).                                      \tag{CFR6}
\]
An empty middle product for m=1 is one. Repeated physical ports in an intermediate component are allowed and give \(G(a,a)=1\).

Here is a direct proof covering all coincidences and branch vertices. Expand CFR4 as a finite sum over edge subsets A of F and insert \(\sigma_x\sigma_y\). Under the product of the original component laws, spin flip of a component kills its contribution unless
\[
\deg_A(z)\equiv 1_{\{z=u\}}+1_{\{z=v\}}\pmod2.
\]
The unique edge subset of a forest with this component-parity boundary is its u-v path. Indeed the symmetric difference of any other such subset with the path would have even degree everywhere; a nonempty forest has a leaf and cannot have this property. In the surviving term, the two endpoint components each have two spin occurrences, every intermediate path component has its incoming and outgoing port occurrences, and every other component has none. Component independence gives exactly CFR6; CFR5 supplies denominator one. Coincident incoming and outgoing marks are still two physical occurrences, so their product is one as claimed.

If u and v lie in different forest trees, the correlation is zero by independence and spin flip. If x,y lie in the same original component, the unchanged marginal gives \(G_{H_F}(x,y)=G_{D_u}(x,y)\), including x=y. No higher component correlation or pair-index tensor positivity is invoked.

## 4. Complete exterior variance gain and its additive subscore

For each unordered pair {u,v} of different component vertices in the same forest tree, define
\[
W_F(u,v;f)=
 F_u(a_1)F_v(b_m)
 \left(\prod_{r=1}^{m}t_r\right)
 \left(\prod_{r=1}^{m-1}G_{D_{v_r}}(b_r,a_{r+1})\right).  \tag{CFR7}
\]
This expression does not depend on which orientation of the path is used, because every original two-point function is symmetric. Summing CFR6 against the source at both ends and using the unchanged within-component moments gives the exact formula
\[
E_{H_F}X_D^2-E_DX_D^2
 = 2\sum_{\substack{\{u,v\}:u\ne v\\u,v\text{ in one }F\text{ tree}}}
       W_F(u,v;f).                                     \tag{CFR8}
\]
The factor two counts the two ordered cross-component terms of a square. This is an equality in the one shared graph H_F. For signed f its terms need not be positive, but the equality remains valid.

For f>=0, ferromagnetic two-point functions and all potentials are nonnegative. Applying finite GKS coupling monotonicity to every ordered nonnegative term of \(E_HX_D^2\), and then retaining only adjacent component pairs in CFR8, yields
\[
\boxed{
d_{H,S}(f)\ge
 2\sum_{\{u,v\}\text{ connected in }F} W_F(u,v;f)
 \ge 2\sum_{e\in F}t_eF_{v_-(e)}(a_e)F_{v_+(e)}(b_e)
 \ge0.}                                                \tag{CFR9}
\]
In the first sum of the displayed formula, "connected" means different vertices in the same tree, exactly as in CFR8; each pair is unordered and counted once.

For completeness the adjacent subscore also has a telescoping proof. In any ordering of the forest edges, each newly added edge joins two different groups of previously merged components. The two groups are independent and each has zero mean. Their ports have zero cross correlation, so the normalization of the new factor is one. With \(F_{\rm prev}\) the true intermediate potentials, the variance increment is exactly
\[
2t_eF_{\rm prev}(a_e)F_{\rm prev}(b_e).                  \tag{CFR10}
\]
Finite GKS gives \(F_{\rm prev}(a_e)\ge F_{v_-(e)}(a_e)\) and likewise at b_e for f>=0. Summing proves the second inequality in CFR9. The intermediate potential includes sources in all components already joined to the port; replacing it by the initial component potential is a lower bound, not an equality in general. CFR8 identifies the additional positive longer-path terms omitted by that lower bound.

Empty S or D, an empty selected list, zero source and zero transmission terms have their literal zero interpretations. Components of F with no edges contribute no cross response. These statements do not require strict positivity of the source.

For any nonnegative source on all of H, define the ordered touch term
\[
T_{H,S}(f)=
 \sum_{\{(x,y):\,x\in S\ {\rm or}\ y\in S\}}
 f_xf_yG_H(x,y).
\]
Then the total deletion loss
\(\Delta_{H,S}(f)=E_HX_f^2-E_DX_D^2\)
satisfies the exact decomposition \(\Delta=T+d\). Thus CFR9 is an exterior response that can be added to this ordered touch term. The source on S is not silently included in the forest potentials.

## 5. A finite four-cycle shows why the forest condition cannot be erased

Let D consist of two isolated vertices a,b. Let S consist of two distinct centres p_1,p_2, each adjacent to both a and b, and no other edges. The original graph is a simple four-cycle. All its couplings can be one fixed positive finite beta; then t_1=t_2=tanh(beta)^2. More generally use arbitrary positive two-edge products t_1,t_2 in (0,1).

For this graph CFR3-4 are still exact but the component multigraph has two parallel edges. Under the product of the two independent zero-field D spins,
\[
Z=(1+t_1t_2),\qquad
G_H(a,b)=\frac{t_1+t_2}{1+t_1t_2}.                       \tag{CFR11}
\]
These follow by multiplying the two factors and using
\((\sigma_a\sigma_b)^2=1\) and \(E_D(\sigma_a\sigma_b)=0\).
They are a two-factor symbolic derivation, not a numerical or graph-enumeration check.

For f_a=f_b=1, the exterior response is therefore
\[
d_{H,S}(f)=\frac{2(t_1+t_2)}{1+t_1t_2}
          <2(t_1+t_2).                                \tag{CFR12}
\]
The proposed adjacent sum without a forest would be the strictly larger right-hand quantity. Consequently neither denominator one nor that unrestricted sum is valid. Taking a,b to be two opposite corners and p_1,p_2 the other two corners realizes the same example as an induced lattice square. Arbitrary positive source values on S do not change this exterior response.

This counterexample restricts the specific comparison formula. It says nothing against the true deletion loss, the full critical lattice problem or a correctly normalized cyclic construction.

## 6. Fixed finite holes and complete summable sources

Fix a finite S in the nearest-neighbour lattice and a fixed homogeneous beta in (0,beta_c), using zero-field free infinite-volume laws. For a chosen finite list of actual cut pairs, suppose its component multigraph in the true infinite induced D is a forest. The finite cut-endpoint component partition stabilizes in containing free boxes: for each pair of endpoints in one true D component, choose a finite connecting path in D; finitely many such paths fit in a sufficiently large box. Distinct true components never merge in a box. This is exactly the finite-path mechanism used in the accepted CS fixed-hole argument.

Keep S, the pairs and transmissions fixed. For nonnegative \(f\in\ell^1(\mathbb Z^3)\), all relevant free-box two-point functions converge to their actual free infinite-volume values. Each is bounded in absolute value by one. Dominated source expansion passes every potential in CFR7 and both complete second moments; for example the double source majorant is \(\sum_{x,y}|f_xf_y|<\infty\). It also passes the finitely many intermediate port correlations. Thus CFR8 holds in the infinite comparison graph with its finitely many added centres, and CFR9 bounds the actual infinite-hole exterior response. This passage does not invoke a joint critical/volume limit.

A finite S has only finitely many cut edges. The choices of centres and of at most one unordered cut pair per centre are finite. After the cut-endpoint partition stabilizes, the admissible forest choice set stabilizes as well. With f>=0, CFR8 is a sum of nonnegative products of transmissions, so replacing selected reduced transmissions by their full original values can only increase this exact comparison score. Hence the maximum over the finite family of full-transmission forest choices (including the empty one) is a well-defined score \(\Gamma_S(f)\), and
\[
0\le\Gamma_S(f)\le d_S(f),\qquad
\Delta_S(f)\ge T_S(f)+\Gamma_S(f).                      \tag{CFR13}
\]
The finite-family maximum passes through the same fixed-hole limit. This defines one jointly admissible comparison for every choice; it never adds incompatible choices using the same centre.

The Gaussian profile at a fixed R is summable and fits this statement. No original-current probability estimate, random-hole limit, inverse-tail bound or uniform-in-R field schedule is proved here. In particular no BPL136 lower-tail theorem is being used in this draft.

## 7. Isolated-hole matching and its restricted meaning

If selected ports a_e,b_e are distinct singleton D components, disjoint between selected centres, F is a matching. There are no longer paths. The exact comparison score is
\[
2\sum_e t_e f_{a_e}f_{b_e}.                            \tag{CFR14}
\]
For the nearest-neighbour symmetric pair a=p-e_1, b=p+e_1 and the full Gaussian,
\[
w_R(p-e_1)w_R(p+e_1)=e^{-1/R^2}w_R(p)^2.               \tag{CFR15}
\]
This retains a true exterior gain for such a geometry. It has the microscopic source product, not the square of a full ambient potential. A frequency estimate for this geometry and a sufficient gain after division by the critical variance C are separate requirements. In particular, a possible later application to the BPL strong patterns must receive that actual source contract and preserve its endpoint normalization and all scale costs first.

## 8. Sources, actual formation and open interface

The finite GKS comparison and the fixed-hole finite-path mechanism are used at the explicit scope of the accepted [CS129 complete manuscript](https://github.com/TheorySwampland/ising-model/blob/b79dd10d2fb27aa85c3d0ee7203e7c1dc2c58397/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/distinct-complement-components-collective-restoration.md). Its [complete report](https://github.com/TheorySwampland/ising-model/blob/b79dd10d2fb27aa85c3d0ee7203e7c1dc2c58397/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch129-report.md) describes the actual accepted scope and links the full review/acceptance evidence. Root freshly read both entire canonical bodies through GitHub during this formation: main blob b08c186bcf47d58363f34a712f0f4b09cee6aef6 and report blob 6abcb78ff76cb271214a70b2116fdae4aececc7c. These are direct new readings, not a new reading of the CS review or its ancestors. Root's earlier complete CS reception remains the historical event recorded in that batch.

The finite normalization, component-marginal, path-parity and variance proofs in CFR3-12 are explicitly given here. They are elementary zero-field component calculations, not claimed as a new general correlation inequality. CFR13 applies the stated already accepted free-box and finite-path mechanism with its own summable-source domination. No new external paper or unseen theorem is used.

Formation roles are stated at the beginning. The root's first component-forest candidate and the precise offline recovery boundary were saved in [the earlier checkpoint](https://github.com/TheorySwampland/ising-model/blob/428931bf2dbb3d17ab9381d59d786e48928c57f0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/recovery-20261013-after-batch133.md). This draft additionally supplies the complete all-component-path expansion and the four-cycle limitation. At formation no independent review or author acceptance was prefilled. The exact draft subsequently received the complete independent PASS by /root/cfr137_focused_review and root's actual acceptance, with zero required mathematical changes. The linked reception record preserves the actual chronology and source-reading scope.

The original-Q frequency of useful high-potential forests, a sufficiently strong true response lower tail, compatible magnetic amplitudes, positive Binder, fixed pure-power normalization, unique all-real-mesh non-Gaussian limit and the required OS/conformal hierarchy remain open. Previously paid conditional field-to-Schwartz-moment transfer is unchanged. Other units retain equal evidential standing and were not modified. No mathematical program, numerical probe, simulation, graph/current enumeration, CAS or formal checker was used.
