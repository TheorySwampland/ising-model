# Minimum-cut contact limits and a physical obstruction to a stronger source benchmark

Research date: 2026-10-06. Starting live main: `fa162440a5adfce78f26609ab32077e455b594c7`. Original obligation investigated: O3. Only the existing pro unit is writable. All five original CFT obligations remain open.

This note derives the low-temperature limit of the separation-conditioned two-port contact parameter on any fixed finite connected ferromagnetic graph. The answer is an inclusion statistic of the graph's minimum terminal cuts. It then disproves the stronger candidate `F(w) >= sum_i w_i (Gw)_i^3` using a uniform six-cycle, a nearest-neighbor cubic-lattice subgraph of maximum degree two. The ordinary factor-two comparison remains valid on the example. No counterexample to physical edge monotonicity or to the prescribed critical Ising CFT statement is obtained.

The stronger integrated candidate had remained explicitly undecided in the articulation/bridge route and in the separately pending terminal-edge/root-obstruction note. The latter only disproved a stronger pointwise source-derivative premise. Here the integrated inequality itself is disproved. This is a negative result about a proposed proof invariant, not a positive critical meeting estimate.

## 1. Fixed finite graph, physical currents, and the minimum-cut law

Let H=(V,E) be a connected finite graph without self-loops, with distinct terminals u,v and fixed strictly positive edge weights J_e. Parallel interaction edges may be retained. Set K_e=beta J_e and let beta tend to infinity on this FIXED graph. All magnetic fields are zero. Currents have the usual weights product_e K_e^(n_e)/n_e!, conditioned on their parity sources. Write G_beta for the spin correlations and let omega be the union of two independent sourceless currents. Finite switching gives

\[
 P_beta(u\leftrightarrow v)=G_beta(u,v)^2.
 \tag{1}
\]

Let S_beta=C_u(omega). Define the terminal cut family

\[
 c(S)=\sum_{e\in\partial_E S}J_e,\qquad
 \lambda=\min_{u\in S,\ v\notin S}c(S),\qquad
 \mathcal M=\{S:u\in S,\ v\notin S,\ c(S)=\lambda\},\quad M=|\mathcal M|.
 \tag{2}
\]

In particular M counts u-oriented shores, not two orientations of each cut. All these minima are positive and attained.

**Theorem 1.** Conditional on u and v being disconnected in omega,

\[
 \boxed{\mathcal L_beta(S_beta\mid u\not\leftrightarrow v)
       \longrightarrow \operatorname{Unif}(\mathcal M)}
 \tag{3}
\]

in total variation. The entire vertex partition of omega converges to the corresponding two-block partition `(S,V minus S)`. Furthermore

\[
 \boxed{1-G_beta(u,v)^2
             =4M e^{-2 beta\lambda}(1+o(1)).}
 \tag{4}
\]

This is a graph-dependent, fixed-volume low-temperature theorem. There is no uniform error in graph size, no critical-temperature substitution, and no exchange with the source-scale limit.

### Proof with the full connected-component weight

For any induced vertex set L define Z_beta^0(L)=2^(-|L|) Z_spin,beta(L) and W_beta(L)=(Z_beta^0(L))^2. If H[L] has k(L) connected components, elementary spin enumeration of the ground states gives

\[
 W_beta(L)=4^{k(L)-|L|}
       e^{2 beta\sum_{e\in E(L)}J_e}(1+o(1)).
 \tag{5}
\]

This includes isolated vertices and the empty set. A fixed disconnected induced graph has 2^k(L) ground spin configurations. Every other configuration has a strictly positive energy gap, so the finite remainder tends to zero.

Let B_beta(S) be the unnormalized weight of two sourceless currents on the induced graph H[S] whose union is connected and spans S. Decomposing the complete rooted component, with every crossing current forced to zero, gives

\[
 P_beta(S_beta=S)=\frac{B_beta(S)W_beta(V\setminus S)}{W_beta(V)}.
 \tag{6}
\]

The connected weight vanishes if H[S] is disconnected. When H[S] is connected, B_beta(S)/W_beta(S) tends to one: at low temperature each induced spin correlation tends to one, and (1) followed by a union bound on a fixed spanning tree shows that its sourceless double-current union is connected with probability tending to one. No per-edge independence of current support is assumed.

Thus for connected S containing u and not v,

\[
 P_beta(S_beta=S)
       =4^{k(V\setminus S)}e^{-2 beta c(S)}(1+o(1)).
 \tag{7}
\]

Every minimum terminal-cut shore and its complement induce connected graphs. If a shore had a component not containing u, moving that component to the other shore would strictly decrease its boundary cost; the same argument applies to a complementary component not containing v. Strict positivity of all J_e and connectivity of H justify the strict decrease. Consequently every member of M has coefficient 4 in (7). Every other connected shore has a strictly larger cost. There are only finitely many shores. Sum (7) to prove (4), and divide by that sum to prove (3). Conditional on S_beta=S, the exterior is an independent sourceless double current in H[V minus S]. For minimum shores that induced graph is connected and its union becomes connected in probability by the preceding argument. This proves the full partition assertion. QED.

The factor 4 in (4) is not a count of four spin ground states in the full graph. It results from the ratio of TWO current partition functions on the two shores to that on the connected graph. Keeping this normalization avoids a factor-two error in the conditioned law.

## 2. Hidden contact becomes a cut-inclusion statistic

Use two independent draws omega,omega' from the preceding conditional double-current law. The two-port contact parameter is

\[
 h_beta=P(C_u(omega)\cap C_v(omega')\ne\varnothing).
 \tag{8}
\]

Both draws are conditioned separately to have u disconnected from v. Therefore any intersection counted here is an interior vertex, not either terminal. This is the same physical h as in `two-port-contact-closure.md`.

**Theorem 2.** Let S,T be independent uniform members of M. Then

\[
 \boxed{\lim_{beta\to\infty}h_beta
     =P(S\not\subseteq T)
     =1-\frac{\#\{(S,T)\in\mathcal M^2:S\subseteq T\}}{M^2}.}
 \tag{9}
\]

Indeed the full conditional partition limits in Theorem 1 turn the two selected clusters into S and V minus T. They meet exactly when S is not a subset of T. Product total-variation convergence permits evaluation of this bounded event. A component in one sample is not allowed to switch repeatedly into components of the other sample; the event is direct intersection throughout.

For interpretation, cut submodularity shows that M is closed under union and intersection. These remain u/v-separating cuts and have cost at least lambda; the sum of their costs is at most 2 lambda, hence both are minimal. No representation theorem for this finite lattice is needed. If iota is the probability that S,T are incomparable under inclusion, symmetry gives

\[
 \boxed{h_\infty=\frac12\left(1-\frac1M+\iota\right).}
 \tag{10}
\]

Thus a totally ordered family has h_infinity=(1-1/M)/2, whereas enough incomparable minimum cuts give h_infinity>1/2. The precise criterion is that the number of ordered incomparable pairs exceeds M. This distinguishes a combinatorial property of minimum cuts from an assertion that all looped graphs have larger contact.

For k internally vertex-disjoint paths in parallel, each of length m and with all J_e=1, a minimum terminal cut removes one edge from each path. Its u-shore consists of k prefixes. There are M=m^k such shores; the inclusion order is the product of k chains. Counting ordered prefix pairs gives

\[
 \boxed{h_\infty=1-\left(\frac{m+1}{2m}\right)^k.}
 \tag{11}
\]

For k=1 this is (m-1)/(2m). For a six-cycle viewed as k=2, m=3 it is 5/9. These are consequences of the general fixed-graph theorem, not numerical extrapolations.

## 3. What the stronger source benchmark actually requires on two sites

For any finite zero-field ferromagnet with source w=p e_u+q e_v, p,q>=0, not both zero, put

\[
 v=E M_w^2,\quad D=-\kappa_4(M_w),\quad
 delta=D/(2v^2),\quad F=D-v^2 A.
 \tag{12}
\]

A is the direct collision of two independent source-averaged augmented clusters. Each ordered source pair is drawn with weight w_i w_j G_ij/v, including repeated marks; one current has that pair as its parity boundary and its partner is sourceless. The full clusters retain all hidden vertices. Write g=G_uv and h for (8) at the specified couplings.

The exact two-port table gives terminal-rooted empty-current collision B=2g^2-g^4+(1-g^2)^2 h. Expanding the raw source-cluster measure p^2 Q_(e_u)+2pqg Q^(uv,empty)+q^2 Q_(e_v), and separately the binary spin moments, gives

\[
 F=p^4+q^4+4pq(p^2+q^2)g
       +p^2q^2[4g^2+2g^4-2(1-g^2)^2 h].
 \tag{13}
\]

The proposed stronger benchmark is

\[
 L(w)=\sum_i w_i(Gw)_i^3
       =p(p+qg)^3+q(q+pg)^3.
 \tag{14}
\]

Subtracting without changing the variance normalization proves

\[
 \boxed{F-L=pq(1-g^2)
 \{g(p-q)^2+2pq(1-g)[g-(1+g)h]\}.}
 \tag{15}
\]

For fixed 0<g<1 and its actual h, this benchmark holds for EVERY nonnegative two-site source if and only if

\[
 \boxed{h\le g/(1+g).}
 \tag{16}
\]

Sufficiency follows directly from (15); necessity uses p=q>0. No conjectured all-graph h<=g or edge monotonicity is used. The threshold in (16) is stricter than h<=g.

Combining (9) with g_beta tending to one proves an all-graph obstruction criterion: whenever the minimum-cut family has h_infinity>1/2, F_beta(e_u+e_v)<L_beta(e_u+e_v) for all sufficiently large finite beta. Also

\[
 \lim_{beta\to\infty}\frac{F_beta-L_beta}{(1-g_beta)^2}
                    =4(1-2h_\infty).
 \tag{17}
\]

The unscaled difference tends to zero in this limit. Neither its sign nor (17) is a claim of a scale-uniform critical effect. The smaller conjecture F>=0 is untouched: the elementary envelope h<=1 in (13) implies

\[
 F\ge(p^2-q^2)^2+4pq(p^2+q^2)g+8p^2q^2g^2\ge0.
 \tag{18}
\]

Equivalently delta>=1/2 for such a two-site source and A<=1 already give the factor-two bound. This elementary two-site fact is not promoted to a general-source theorem.

## 4. An exact six-vertex physical counterexample

Take the cycle 0-1-2-3-4-5-0. Every edge has the SAME tangent t=24/25; the finite physical coupling is K=atanh(24/25). Put w_0=w_3=1 and all other source weights zero. This is a simple bipartite graph of maximum degree two. It embeds in the cubic lattice as the boundary of a 2-by-1 rectangle, with the central edge omitted. The model uses free boundary and this coupling; it is NOT the marginal of the critical infinite lattice, and K is not asserted equal to beta_c.

Each of the two terminal paths has three edges. Exact parity/support summation gives its contact

\[
 r=t^3,\qquad
 k=\frac{t^6(t^2+2)}{(1+t^2+t^4)^2}.
 \tag{19}
\]

For two paths in parallel, the separation event forces each path to be in its empty/empty separated sector. Their two-sample contacts are conditionally independent. Consequently

\[
 g=\frac{2r}{1+r^2},\qquad h=2k-k^2.
 \tag{20}
\]

These are independently checked below against full induced-spin partition sums and a separate all-multiplicity edge-current oracle. At t=24/25 the exact positive threshold gap is

\[
 \boxed{h-\frac{g}{1+g}
 =\frac{29166437345251435741541376}
        {3295678959459647805373932001}>\frac1{120}>0.}
 \tag{21}
\]

Equations (15) and (21) give an exact negative F-L; the checker records its rational value and the independently computed D, v and A. Thus the integrated source benchmark is FALSE already on this six-vertex physical cycle. It is not merely a negative coefficient or a failure of a proposed sufficient condition. The original factor-two margin is strictly positive on the same example, as certified both by (18) and by direct calculation.

The entire family of even cycles of length 2m, m>=3, yields violations at sufficiently low temperature: (11) gives h_infinity=1-((m+1)/(2m))^2>1/2. The six-cycle is a convenient verified small example, not a claim of global minimality among every possible graph, coupling and source assignment.

## 5. Checks, reassessment and publication boundaries

The checker has three independent finite layers. It enumerates weighted terminal cuts and their inclusion order; separately enumerates the five parity/support states on edges to obtain the exact leading low-temperature coefficient of each separated rooted component; and evaluates complete finite-temperature source moments/current-cluster laws using rational spin sums and an independent all-multiplicity oracle. For integer J_e the scaled five edge-state polynomials are 4 z^J, (1-z^J)^2, 1-z^(2J), 1-z^(2J), (1-z^J)^2, where z=e^(-2 beta). Their leading terms are nonnegative, so extracting the minimal exponent and its coefficient is exact, not a floating-temperature fit or a current-multiplicity cutoff. All current source marks and repeated endpoints remain included.

The low-temperature theorems follow from (5)-(10) for any fixed finite connected weighted graph. The enumerations check their finite combinatorics, factors and boundary conventions. No independent-agent or proof-assistant verification is claimed. No claim of literature priority is made for elementary low-temperature expansions or minimum-cut combinatorics.

An exploratory floating search of 9505 small physical edge derivatives found no certified negative case. That fact is NOT a proof input and is not evidence promoted to the general monotonicity conjecture. The completed result instead excludes a previously contemplated stronger global invariant using explicit physical formulas.

The new remote two-parameter cube derivative certificate is preserved with its stated background restrictions. The source benchmark's failure on a cycle does not refute the separately conjectured version on a homogeneous isolated cube. It does prohibit treating that benchmark as an unconditional invariant for arbitrary looped ferromagnetic blocks or for general parallel composition. Do not replace the target F>=0 by this stronger false assertion. The weaker root Gram certificate, physical edge monotonicity, all-graph A<=2delta, all-graph h<=g, and all five original CFT obligations are NOT refuted or completed here.

After the recent auxiliary-only batches, the active obstacle remains off-terminal-source control when an edge closes a loop, or a direct native critical two-sourced-current meeting lower bound. More minimum-cut examples do not solve that obstacle. This batch supplies no critical-source-scale lower bound, pure-power amplitude, unique full limit, or special conformal covariance.

Primary input: Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3.1 and Appendix A.1, only finite switching and component factorization. Internal conventions: `source-averaged-current-transfer.md` and `two-port-contact-closure.md`. The two-site formulas needed here are reconstructed explicitly; the separately pending terminal-edge note is contextual, not a mathematical dependency. CJN coupling monotonicity is not used.
