# Vacuum-cloud variance on cactus graphs

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New author contribution by occupied_proof_review. Root requested a finite original-law variance estimate beyond RC's reformulation, checked the proposed cycle-switch parameters and constants, and asked that the proof keep the true complement and all zero/isolated cases. These are author-side direction and checks, not a separate independent review. The proof below was derived analytically; no new graph enumeration, simulation or current-count truncation was run. At author freeze independent review was pending. The subsequent complete raw review was separately frozen by frontier_intake; see the [complete non-author review and final binding](review-vacuum-cloud-variance-on-cactus-graphs.md) and [batch48 source index](../input/batch48-source-index.json).

For every finite simple cactus graph, any nonnegative observer and any deterministic geometric seed set, the original double-vacuum cloud satisfies Var M <= 2 Lambda E M. The nonredundant predictable cost satisfies Var A_* <= 8 Lambda E M. On forests the constants improve to one and four, respectively. The number of seeds is unrestricted. The proof constructs an exact monotone support coupling only within the cactus class, then uses complete-component factorization. No general current-event FKG or domain monotonicity theorem is assumed or proved. Critical cubic graphs and the coarser stopping-record mean fluctuation remain outside this conclusion.

## 1. Finite law, definitions and statement

Let H=(V,E) be a finite simple loopless graph with free boundary, zero field and finite nonnegative edge couplings J_e. Write t_e=tanh J_e, so 0<=t_e<1. A cactus means that every edge belongs to at most one simple cycle; equivalently its simple cycles are edge-disjoint and any two share at most a vertex. The graph may be disconnected, with bridges and isolated vertices. All subgraphs below inherit couplings and keep isolated vertices until they are explicitly deleted.

Sample two independent original sourceless currents n_1,n_2 with weights product_e J_e^(n_e)/n_e!, normalized by Z_0(H) each. Their occupied edge set is Y={e:n_1(e)+n_2(e)>0}. A complete Y-component includes its root even if isolated. Fix a deterministic set T subset V of distinct geometric seeds and a nonnegative observer g. For any deterministic induced domain D subset V, restrict g to D and replace T by T intersect D; the source law in that domain remains two original sourceless currents. Put
\[
 \begin{gathered}
 M=M_H(T)=\sum_{C\text{ component of }Y}
             g(C){\bf1}_{\{C\cap T\ne\varnothing\}},\qquad
 \mu=E_H^{00}M,\quad g(C)=\sum_{z\in C}g_z,\\
 S=E_H^{00}\sum_C g(C)^2{\bf1}_{\{C\cap T\ne\varnothing\}},\qquad
 \Lambda=\|\operatorname{diag}(\sqrt g)G_H
                         \operatorname{diag}(\sqrt g)\| .
 \end{gathered}
 \tag{CF1}
\]
G_H is the original zero-field spin covariance, not the covariance of a graph inferred by deleting every sampled closed edge.

Explore the distinct seeds in any fixed deterministic order. Skip seeds in already exposed components. Otherwise reveal the complete component in the actual induced complement D_i and let X_i be its g-mass. Define
\[
 m_i=E[X_i\mid{\cal F}_{i-1}]
     =\sum_{z\in D_i}g_zG_{D_i}(t_i,z)^2,\qquad
 A_*=\sum_i m_i,\quad N=M-A_*,\quad
 s=E\sum_i m_i^2 .
 \tag{CF2}
\]
At a skipped step X_i=m_i=0. The seed list belongs to the initial sigma-field. The component proof and Gram bounds recalled below give E A_* = mu. This is exactly the nonredundant VC/RC cost, not the redundant sum of initial bubbles over all seeds.

The result is
\[
 \begin{array}{c|c|c|c}
 \text{graph class}&\operatorname{Var}(M)&
      \operatorname{Var}(A_*)&
      \mathfrak R:=\operatorname{Var}(M)-S\\ \hline
 \text{finite simple cactus}&\le2\Lambda\mu&\le8\Lambda\mu&\le0\\
 \text{finite forest}&\le\Lambda\mu&\le4\Lambda\mu&\le0 .
 \end{array}
 \tag{CF3}
\]
The variance bounds are uniform in the number and placement of seeds, the nonnegative observer and the finite couplings within their stated graph class. They are not bounds EM^2<=C Lambda mu: a large deterministic seed mass can have zero variance and a large square of its mean.

## 2. Exact parity and support representation

For any finite graph and one sourceless current, its odd-edge set eta is an even subgraph. Summing the independent edge counts with prescribed parity gives
\[
 P(\operatorname{odd}(n)=\eta)
 =\frac{\prod_{e\in\eta}t_e}
        {\sum_{\partial\omega=\varnothing}\prod_{e\in\omega}t_e},
 \qquad \partial\eta=\varnothing .
 \tag{CF4}
\]
The common product of cosh J_e cancels. Conditional on eta, edge counts are independent with their prescribed parity. An odd edge has a positive count with probability one. An even edge has zero count with probability 1/cosh J_e. Statements about a zero-probability odd parity on a J_e=0 edge are never conditioned on.

On a cactus every even subgraph is uniquely a union of complete simple cycles. One elementary proof first notes that every bridge has even-subgraph indicator zero, by parity summed on one side of the cut. Each remaining cactus block is a simple cycle. Peeling leaf blocks in the block forest, parity at its vertices forces that cycle either entirely present or absent; the attachment vertex receives even contribution in either case. Continuing proves the assertion. Equivalently the edge-disjoint simple cycles form a basis of the binary cycle space, so their symmetric differences are disjoint unions. Isolated vertices have no effect.

Let mathcal C(H) be the finite set of these simple cycles and put w_C=product_{e in C} t_e. The denominator in CF4 factorizes as product_C(1+w_C). Thus each original current independently selects every cycle C with probability r_C=w_C/(1+w_C), independently of the other cycles. For two colors let L_C be the indicator that at least one selects C. The L_C are independent, with
\[
 P(L_C=1)=1-(1-r_C)^2
         =1-\frac1{(1+w_C)^2}.
 \tag{CF5}
\]

Conditional on both parity subgraphs, an edge outside their union is even in both independent colors. Its union-support probability is
1-(1/cosh J_e)^2=t_e^2, independently across such edges. This probability is independent of which cycle choices occurred elsewhere. Consequently one may draw independent B_e~Bernoulli(t_e^2) for ALL edges first, independently of ALL L_C, and set
\[
 Y_e=
 \begin{cases}
  B_e\vee L_C,&e\text{ lies in the unique cycle }C,\\
  B_e,&e\text{ is a bridge}.
 \end{cases}
 \tag{CF6}
\]
This has exactly the original double-vacuum positive-support law. On a forced cycle, the auxiliary B_e variables are ignored; sampling those unused independent variables creates no extra constraint on the actual counts. On an unforced edge it gives exactly the conditional both-even support law. This proves the equality in distribution, including all dependence created by shared cycle switches.

The representation concerns occupied support. It is not a claim that these Bernoulli variables equal the original integer counts, that original colors remain independent after a support conditioning, or that the original Ising spin covariance is replaced by an independent percolation covariance. Zero J_e gives B_e=0 and w_C=0 for every cycle containing that edge, hence L_C=0 there. A cycle with a zero edge can remain in the combinatorial list but contributes no forced switch. All components, including isolated vertices, are retained.

## 3. A simultaneous true-domain coupling within the cactus class

Use one collection of the independent variables B_e,L_C from CF6. For each deterministic vertex set D, the induced graph H[D] is also a cactus. Its simple cycles are exactly the original cycles whose entire vertex sets lie in D. A partially cut cycle leaves path pieces and cannot create a new cycle. The tangent product and switch law of an intact surviving cycle are unchanged.

Define Y^D on H[D] by retaining B_e for surviving edges and retaining L_C only for intact surviving cycles. If a cycle is cut, its old switch is ignored on every surviving fragment. CF4--CF6, applied in H[D], prove that Y^D has the exact original double-vacuum support law on that induced graph, not a conditional restriction of the original H currents. The construction gives simultaneously
\[
 D\subseteq D'\quad\Longrightarrow\quad
 Y^D\subseteq Y^{D'}\big|_{E(H[D])}.
 \tag{CF7}
\]
A surviving edge in a cut cycle is at most its former B_e-or-L_C value, and all other comparisons are immediate. It covers disconnected induced domains, isolated vertices, deleted seeds and zero couplings. No rescaling or ghost field is inserted.

In this coupling, a vertex z in D connected in Y^D to T intersect D remains connected in Y^H to T. With nonnegative restricted g this proves
\[
 \mu_{H[D]}(T\cap D)\le\mu_H(T)
 \quad\text{for every deterministic }D\subseteq V.
 \tag{CF8}
\]
The support coupling is stronger than the particular mean comparison needed, but it has only been proved here on a fixed cactus and its induced domains. When a random component is subsequently deleted, CF8 is applied to each deterministic set it may equal. It is not a claim that conditioning the original support to have that component leaves the same Bernoulli variables in this monotone coupling. The actual conditional law of the complement is obtained independently by complete-current factorization.

## 4. Complete-component split and the variance estimate

For any finite graph, write C_z for its full double-vacuum component, I_z=1{C_z intersects T}, and
R_z=mu_{H[V minus C_z]}(T minus C_z). Revealing the complete two-current record on C_z includes zero crossing counts in both colors. Factorial current weights then leave two fresh independent original vacuum currents on the induced complement, with the original surviving seed set and observer. Thus the different-component part of EM^2 is exactly
\[
 \begin{split}
 EM^2&=S+D_{\mathrm{diff}},\\
 D_{\mathrm{diff}}
 &=\sum_zg_z E[I_zR_z]\\
 &=E\sum_{\substack{C\text{ component}\\C\cap T\ne\varnothing}}
       g(C)\,\mu_{H[V\setminus C]}(T\setminus C).
 \end{split}
 \tag{CF9}
\]
All observer pairs are ordered; no factor two is missing. The first term S counts both diagonal observers and distinct observers in the same component. The sum over geometric components in the last line groups exactly the roots z in each such component.

For a cactus, CF8 implies R_z<=mu pointwise as a deterministic function of the revealed vertex set. Therefore
\[
 D_{\mathrm{diff}}\le\mu\sum_zg_z E I_z=\mu^2,
 \qquad \operatorname{Var}(M)\le S,\qquad \mathfrak R\le0 .
 \tag{CF10}
\]
This needs only the mean comparison, not a sign for each Cov(I_z,R_z), independence of distinct components, or any conditional FKG assertion. It is the same exact complement as in CF9.

To bound S without seed overcount, use the fixed-order first-discovery exploration of CF2. The retained original-vacuum two-visit estimate
P_D(t,z,w in one component)<=2G_D(t,z)G_D(t,w)G_D(z,w)
includes all coincidences. Summing against g_zg_w gives E[X_i^2|past]<=2Lambda_g(D_i)m_i. Ordinary GKS and a nonnegative Rayleigh vector imply Lambda_g(D_i)<=Lambda. Each component meeting T is discovered once, so
\[
 S=E\sum_iX_i^2\le2\Lambda E\sum_i m_i=2\Lambda\mu .
 \tag{CF11}
\]
This is the credited VC single-component estimate summed over first discoveries, not CK's weaker union bound 2 Lambda S_T. CF10 and CF11 prove the first mass-variance bound in CF3.

## 5. The sharper forest constant

On a forest the cycle set is empty, so CF6 reduces to independent occupied edges with probabilities t_e^2. The original Ising covariance between vertices in one tree is the product of t_e along their unique path; it is zero between distinct tree components. This follows directly from the independent tree bond variables sigma_x sigma_y, or from the unique high-temperature subgraph with the given two-point boundary.

For t,z,w in one tree, the event that all three belong to the same occupied component requires exactly the edges of their minimal subtree to be open. Every such edge occurs in exactly two of the three pairwise paths, including the cases of repeated marks. Therefore
\[
 P_D^{00}(t,z,w\text{ in one component})
 =G_D(t,z)G_D(t,w)G_D(z,w)
 \quad\text{on every induced forest }D .
 \tag{CF12}
\]
If the marked sites belong to distinct deterministic tree components both sides vanish. If an edge has zero coupling, products vanish as appropriate. When all labels coincide both sides equal one; with two equal labels the statement is exactly the squared two-point connection identity. No distinctness hypothesis has been hidden in the improvement.

The same quadratic-form calculation now gives E[X_i^2|past]<=Lambda_g(D_i)m_i, with coefficient one. All descendant graphs remain forests, so summing first discoveries yields S<=Lambda mu. Together with CF10 this proves the forest mass-variance bound.

## 6. Predictable-cost variance and an exact general-graph interface

For either graph class, the centered increments X_i-m_i are orthogonal martingale differences under the exact complement filtration. Hence
\[
 EN=0,\quad E A_*=\mu,\quad
 q:=E N^2=S-s,\qquad
 \operatorname{Var}(A_*)\le
       \bigl(\sqrt{\operatorname{Var}(M)}+\sqrt q\bigr)^2 .
 \tag{CF13}
\]
The final inequality is the L2 triangle inequality for A_* minus mu=(M minus mu)-N. Put b=2 for cacti and b=1 for forests. CF10--CF12 give Var(M)<=S<=b Lambda mu and 0<=q=S-s<=b Lambda mu. Thus Var(A_*)<=4b Lambda mu, proving the constants eight and four in CF3. The sharper expression (sqrt(S)+sqrt(S-s))^2 may also be retained. No covariance between A_* and N is discarded. Empty T, zero g or mu=0 give zero identities.

For clarity, the missing term on a general graph has a precise activity form. Let c_H(C) be the nonnegative connected activity of two sourceless currents on H[C], and let Z_0 be the sourceless current partition function. A fixed nonempty set C is one complete component with probability
c_H(C) Z_0(H[V minus C])^2/Z_0(H)^2. This follows from zero crossing counts, and does not require C to meet a preselected root. CF9 therefore gives the exact identity
\[
 \mathfrak R
 =\sum_{\substack{\varnothing\ne C\subseteq V\\C\cap T\ne\varnothing}}
    g(C)\frac{c_H(C)Z_0(H[V\setminus C])^2}{Z_0(H)^2}
    \left[\mu_{H[V\setminus C]}(T\setminus C)-\mu_H(T)\right].
 \tag{CF14}
\]
In particular its positive part is at most the same nonnegative activity-weighted sum with the bracket replaced by its positive part. This is an explicit sufficient average budget on actual complete-component deletions. If that sum is at most K Lambda mu for a specified family, CF11 yields Var(M)<=(2+K)Lambda mu and CF13 yields Var(A_*)<=(sqrt(2+K)+sqrt(2))^2 Lambda mu. No such general K has been proved here. Formula CF14 is a regrouping of the exact HM/RC interface, not a claimed new general sign theorem.

The cactus coupling proves every bracket in CF14 is nonpositive. On a general graph the same step is not supplied by ordinary GKS: the bracket is a multiseed current-cloud mean, not a two-point spin correlation. If cycle-space basis elements overlap in edges, the parity weight of their symmetric difference need not equal the product of their individual tangent products, since shared edges cancel modulo two. Thus the independent cycle-switch construction used in CF5--CF7 is unavailable in that form. This explains exactly where this proof stops; it is not a proof that no other coupling, general variance estimate or multihit comparison can exist.

## 7. Critical and source-law boundary

The theorem is for a deterministic finite original double-vacuum graph, observer and seed set. If such a graph and seed set occur as an exact conditional residual kernel in another experiment, the inequalities may be applied conditionally. On the cactus class, constants do not depend on the seed count. This is a genuine special-case bound beyond RC's general reformulation.

It does not cover the three-dimensional nearest-neighbor cubic graph, whose cycles overlap in edges, nor arbitrary finite outer boxes with stopping-record edge deletions. No high-probability claim that their residual graphs are cacti has been made. Passing from a cubic graph to a chosen cactus or spanning forest changes both its current law and covariance; the proven cactus comparison cannot be used to dominate the desired cubic variance in either direction.

Even within a conditional family satisfying the theorem, Var(M|alpha,T) control does not control Var(E[M|alpha,T]) or its coarser alpha-only version. These conditional-mean fluctuations can contribute to a full original collision mass second moment. The original source weights, stopping-record law and normalization delta_R=D_R/(2V_R^2) would have to be retained in any such further average. This note proves no susceptibility-scale full mass budget, native first-current statement, positive Binder amplitude or conformal limit.

## 8. Exact sources, roles and preservation boundary

The nonredundant filtration and scalar second-moment/Gram input are credited to VC, actual canonical efe7657d54822b4c6b62abf35a541e13fc6df355, 21238 bytes /240 LF, SHA-256 b25e9d59f8174442aa67a749ce837d54cc6cef7ea163aa6e17e8aea8a58e75cd. I freshly read its complete canonical in the immediately preceding RC review and reconstructed its finite factorization and one-component argument. CF2, CF11 and the orthogonality in CF13 repeat those exact finite interfaces, while CF6--CF10 supply the new cactus application. See [VC](predictable-vacuum-seed-cost.md).

The original two-visit input was also freshly reconstructed there from CK81--238, including CK16--CK20, at actual canonical e9be3d9d07824de95d8215ad5f3bcfaa3e8f75c6, 35663 bytes /352 LF, SHA-256 538d3954b3cbd1b86ce9d07b15f8549acf1174bd10e3c66ae0fd10e8f0f71cd7. I had earlier completed CK's full non-author review. This note does not claim another fresh full CK or HP-primary audit. The finite parity expansion and cactus cycle-space proof are given in full here rather than adopted from a literature novelty claim. See [CK](same-source-stopping-core-cloud.md).

For comparison I reopened and read the complete HM canonical, actual 683f139532c1516043f5971380bff6611a320553, 13510 bytes /159 LF, SHA-256 d0dc44c2c0cfc4928406f53b726c2054c8c031a828a317f2927e67315895567a. HM7--HM12 retain the exact different-component interface and its general open boundary. I previously reviewed HM and supplied its disclosed K4 scope observation. Its old finite drivers were not run again. Its primary-paper scope is not promoted to a new primary read in this work. See [HM](vacuum-multihit-deletion.md).

The RC interface was fully read and independently reviewed just before this derivation: actual canonical 8406b5d4be7b8753c5e75cc3c22d8ae6aa3b0fd1, 20327 bytes /203 LF, SHA-256 717f84cb2b041477cdff6d714dcf28456f62830b98426d00cc4e3e31831a2bbb. Here I am the author of the cactus argument, not its independent reviewer. The prior RC review does not certify the new CF theorem. Root's prompt and subsequent parity-parameter/constant checks are disclosed author-side input; a separate investigator must review this complete manuscript. See [RC](residual-covariance-and-cost-fluctuations.md).

No fresh broad literature or repository search, graph experiment, source retuning, remote blob creation, path edit, tree/commit/ref action or Forum message was used in this derivation. The complete author manuscript is frozen in memory only at this stage, pending separate review and any specifically scoped preservation. There is no claim of exhaustive literature priority. The original three-dimensional critical non-Gaussian conformal-limit problem remains open. Later preservation: this exact 19,278-byte /194-LF author text was saved as actual immutable blob 34b7ce66174d56689d80ee6afd39dea3148b97eb, SHA-256 5f97650150eecf51d7286a15f806c264283fdf418c3bab13a9144b03133f32cd, and wholly read back at 2026-10-08 07:26:49 UTC. Root read the entire actual manuscript at 07:35:54 UTC as a substantive contributor. The historical freeze statement remains attributed to its original stage; later canonical binding and review are separate records.
