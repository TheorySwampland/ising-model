# Two independent augmentations: exact relay cost on forests and serial blocks

Ising 3.3.1. Research date: 2026-10-06. Inspected remote baseline: `12782123354e8b789268e26249238e23b39b44c0`. Original obligation investigated: O3. The fixed critical cubic-lattice CFT proposition remains unresolved.

The native path argument needs either additional native spatial spread or a justified transfer from two independent augmented clusters. This batch tests the latter route rather than asserting that branch capacities add. It gives an exact finite-forest formula, a sharp logarithmic continuity bound, and an exact series composition rule for two-terminal blocks. A square calculation extends the bound to chains containing genuine cycles and disproves compressing a block to an edge on the basis of its two-point function alone. None of these statements proves the corresponding bound on the full critical cubic lattice.

Subsequent result: [parallel source sectors](parallel-augmentation-modulus.md) refute the unit-coefficient logarithmic envelope as a general finite-graph input, using a six-cycle and a separate common-source example. The forest and serial-square theorems below remain valid. The new note proves a coefficient-six logarithmic bound on all recursively constructed two-terminal series-parallel networks, only for its stated repeated-root and pendant-source experiments; the full critical common-source comparison remains open.

[Source record](../input/sources/augmentation-relay-log-modulus.json) | [Exact checker](../checks/check_augmentation_relay.py) | [Self-review](review-augmentation-relay-log-modulus.md)

## 1. Three distinct contact experiments

Let H be a finite free zero-field pair ferromagnet, with finite couplings K_e >= 0. Zero-coupling edges may be removed. Write t_e=tanh K_e and p_e=t_e^2. An integer current n has weight product_e K_e^(n_e)/n_e!, with its indicated parity boundary. Fix a,b,c,d with G_H(a,b)G_H(c,d)>0; repeated labels remain marked even when they cancel in the boundary.

The physical experiment uses independent currents n^{ab},n^{cd}, with no additional currents. Its contact probability is

\[
 q_{ab|cd}=P(a\leftrightarrow c\text{ in }n^{ab}+n^{cd})
 =\frac{D_{4,H}(a,b,c,d)}{2G_H(a,b)G_H(c,d)}.
 \tag{1}
\]

Here D_4 is the sum of the three Wick products minus the four-spin moment. The equality is ordinary finite switching, and on forests also follows directly from the independent bond-spin representation below.

A native component is the marked odd-edge component of one sourced current. An augmented component is the full marked component of a sourced current plus an independent sourceless current. In theta_na only the second component is augmented. In theta_aa both components are independently augmented, using FOUR independent currents in total. The latter is not contact in a union of only two sourced currents.

Define the continuous, increasing, concave function

\[
 \varphi(x)=x(1-\log x)\quad(0<x\le1),\qquad \varphi(0)=0.
 \tag{2}
\]

**Theorem 1 (forests, fixed labels).** Suppose the positive-coupling graph is a forest. Let P_ab and P_cd be its unique source paths, including the singleton path when labels repeat. If they overlap, q=theta_na=theta_aa=1. If they lie in different positive components, all three are zero. Otherwise let Gamma be the unique edge corridor between the disjoint paths. Then

\[
 \boxed{q_{ab|cd}=\theta_{\rm na}=\prod_{e\in\Gamma}p_e,
 \qquad
 \theta_{\rm aa}=q_{ab|cd}\left(1+\sum_{e\in\Gamma}(1-p_e)\right).}
 \tag{3}
\]

In particular

\[
 \boxed{q_{ab|cd}\le\theta_{\rm aa}\le\varphi(q_{ab|cd}).}
 \tag{4}
\]

This includes finite trees with arbitrary branching and unequal couplings, not only a line.

### Derivation from the actual current law

On a forest the odd edges of a current with sources a triangle b are exactly P_ab. Every edge count is independent, conditioned to be odd on that path and even elsewhere. An even count is zero with probability sech K_e. Consequently an augmented source path has every path edge forced open and independent off-path edges open with probability 1-sech(K_e)^2=p_e. Summing all even and odd multiplicities, rather than truncating them, gives this representation. The same p_e governs optional edges in the original two-current physical experiment off P_ab union P_cd.

The native paths are deterministic. Their physical union connects if and only if every corridor edge opens, proving the first equality in (3); reaching P_ab from the independent augmented P_cd path requires exactly the same corridor. Off-corridor tree branches cannot provide another route.

Order the corridor edges e_1,...,e_m from P_ab to P_cd, with vertices v_0,...,v_m. For the first augmented cluster there are m+1 disjoint possibilities relevant to meeting: it crosses the entire corridor, or its first failed edge is e_j. In the first case contact is automatic and has probability q. In the second case its reachable prefix ends at v_{j-1}; the independent second cluster must reach that vertex from the right. Multiplication of the independent edge probabilities gives precisely q(1-p_{e_j}). Contact anywhere off the corridor would already force contact at its projection onto the corridor, by uniqueness of tree paths. Summing these disjoint cases proves the second equality in (3).

The bound 1-p <= -log p gives (4). For a disconnected corridor the zero branch is treated before taking logarithms. Equivalently, the independent edge-spin representation on each tree, sigma_y=sigma_root product_{e in path} epsilon_e with E epsilon_e=t_e, gives G(x,y)=product_path t_e. Its four-spin moments verify (1) and all the overlapping/repeated-label cases without importing an infinite-volume theorem.

## 2. Correct source averaging and sharpness

For nonzero nonnegative sources w,v, choose each ordered pair with its original weight w_a w_b G(a,b)/V_w and v_c v_d G(c,d)/V_v, where V_w=E M_w^2 and similarly for v. Let

\[
 \delta_{w,v}=\frac{V_wV_v+2(E M_wM_v)^2-E(M_w^2M_v^2)}{2V_wV_v}.
 \tag{5}
\]

The average of q in (1) is exactly delta_(w,v). Let Theta_aa denote the contact probability of the corresponding independent augmented source mixtures. Since phi''(x)=-1/x<0, Jensen's inequality gives, on every finite forest,

\[
 \boxed{\delta_{w,v}=\Theta_{\rm na}\le\Theta_{\rm aa}
                         \le\delta_{w,v}(1-\log\delta_{w,v}).}
 \tag{6}
\]

The zero value is interpreted by continuity; it also follows directly because every positively weighted channel then has q=0. The source weights are not replaced by independently sampled w/sum(w) endpoints. For w=v, delta_(w,w) is the original normalized fourth defect. Equation (6) does not require changing either source or temperature.

The envelope phi is optimal over finite forests in the fixed-label or arbitrary-two-source class. Fix 0<q_0<1, take a corridor with m edges, and choose p_e=q_0^(1/m) on every edge. Each K_e=atanh(sqrt(p_e)) is finite. The physical probability is exactly q_0 and

\[
 \theta_{\rm aa}=q_0[1+m(1-q_0^{1/m})]\longrightarrow\varphi(q_0).
 \tag{7}
\]

This also gives sharpness for (6) when w and v are single-site sources at opposite ends. It does NOT establish optimality of the envelope restricted to w=v.

There is an unbounded-ratio example even at one fixed K>0. On the free path with vertices 0,...,3m choose FOUR DISTINCT source labels (0,m)|(2m,3m). With p=tanh(K)^2,

\[
 \boxed{q=p^m,\qquad D_4=2\tanh(K)^{4m},\qquad
 \frac{\theta_{\rm aa}}q=1+m(1-p).}
 \tag{8}
\]

All pair distances are at least m. Thus no graph-uniform constant C can bound theta_aa <= C q in each fixed endpoint channel. Moreover

\[
 \theta_{\rm aa}=q\left[1+\frac{1-p}{-\log p}\log(1/q)\right],
 \tag{9}
\]

so logarithmic loss has the correct order already at a fixed coupling. The path embeds as a nearest-neighbor subgraph of Z^3 and K may be set to beta_c. Its FREE PATH law is not the marginal of the full critical lattice. This is not a critical-lattice counterexample. The fixed-label example and the two different single-site sources do not refute a constant comparison restricted to one common diffuse source.

## 3. Exact composition for serial two-terminal blocks

There is a useful extension not obtained by pretending that every block is one effective edge. Let H be a chain of finite graphs B_1,...,B_m: B_j has distinct ports v_{j-1},v_j, neighboring blocks share only the intervening port, and there are no other identifications or cross-block edges. All boundaries are free. Use the fixed repeated source pairs v_0 v_0 and v_m v_m. Thus each original or auxiliary current is sourceless, but the two root marks are retained.

Within B_j define

\[
 q_j=G_{B_j}(v_{j-1},v_j)^2,
 \qquad
 \eta_j=P(\mathcal K_j^-\cap\mathcal K_j^+\ne\varnothing),
 \tag{10}
\]

where K_j^- and K_j^+ are roots at the two ports in two INDEPENDENT double-sourceless current samples on B_j. Assume q_j>0. Then

\[
 \boxed{Q=G_H(v_0,v_m)^2=\prod_jq_j,
 \qquad
 \Theta_{\rm aa}=Q\left[1+\sum_j\left(\frac{\eta_j}{q_j}-1\right)\right].}
 \tag{11}
\]

A block with q_j=0 disconnects the positive graph, giving Q=Theta_aa=0 separately. The calculation is for repeated endpoint channels; arbitrary source pairs internal to the blocks are not silently covered.

**Proof.** A sourceless current restricts to a sourceless current in every block. Start at the first block: parity at its first port and interior vertices is zero, so the handshake identity forces zero parity also at its last port. Continue down the chain. The raw weights and partitions therefore factor over blocks, for each of the four independent currents. The spin two-point function similarly factors by conditioning on the articulation spins, or by the two-source current partitions. The double-current port-connection probability is q_j by the one-visit switching identity.

Partition by the first block j which the left-rooted augmented cluster does not cross completely. The right-rooted independent cluster must cross all blocks to its right. In block j, the probability of contact while the left cluster does not reach the right port is eta_j-q_j: whenever it does reach that port, contact is automatic. This gives contribution (product_{i<j}q_i)(eta_j-q_j)(product_{i>j}q_i). Crossing all blocks contributes Q. These cases are disjoint; contact in any other block would force contact in the first failed block. Sum to obtain (11).

In particular, a verified inequality eta_j <= q_j(1-log q_j) for every block implies

\[
 \boxed{\Theta_{\rm aa}\le Q(1-\log Q).}
 \tag{12}
\]

The block datum eta_j is essential. It is not determined in general by the two-point function alone.

## 4. A square block: a proved cyclic example and an effective-edge counterexample

Consider a four-cycle with common t=tanh K in (0,1), ports at opposite vertices, and z=t^2. Direct spin expansion gives

\[
 q=\frac{4z^2}{(1+z^2)^2}.
 \tag{13}
\]

A sourceless parity configuration is empty or the complete cycle, with weights 1 and t^4. A double-current root cluster is therefore the full square unless BOTH parities are empty, an event of probability (1+z^2)^(-2). On that event the four support edges are independent Bernoulli-z. For two independent Bernoulli-z clusters at opposite vertices, direct enumeration of the two four-edge masks gives contact probability

\[
 T(z)=z^2(3-2z)(2z^3-3z^2+2).
\]

It follows that the actual four-current contact probability is eta=1-(1-T(z))/(1+z^2)^4. Equivalently,

\[
 \frac\eta q-1
 =R(z):=\frac{(1-z)^2(z+3)(z^3-z^2+2z+2)}{4(1+z^2)^2}.
 \tag{14}
\]

This square satisfies the block hypothesis in (12). In fact the following rational identity proves a stronger upper bound:

\[
 (1-q)+\frac{(1-q)^2}{2}-R(z)
 =\frac{z(1-z)^4[4+7z-2z^3-4z^4-z^5]}{4(1+z^2)^4}\ge0.
 \tag{15}
\]

On [0,1], 2z^3+4z^4+z^5<=7z, so the bracket is at least 4. The first two positive terms of -log q=sum_{k>=1}(1-q)^k/k then show eta<=q(1-log q). Edges also obey that bound, with eta_edge=2q-q^2. Hence (12) holds for ANY finite chain of bridges and uniform-coupling squares with opposite ports. Couplings may differ between blocks. This is a class of graphs with actual cycles; it is not the overlapping-cycle geometry of a cubic box.

Replacing the square by a single Ising edge with the same port correlation preserves q but changes the event:

\[
 \boxed{\eta-(2q-q^2)
 =\frac{z^2(1-z)^4(z^2+4z+2)}{(1+z^2)^4}>0.}
 \tag{16}
\]

At t=3/5, q=50625/124609 and the difference is 740192256/15527402881. Thus two-point-preserving elimination of an internal cycle is not a valid current-contact elimination rule. The serial theorem retains eta_j precisely to avoid that false reduction.

## 5. Consequence for the active O3 obstruction, and what is not proved

The existing [source-cluster collision proof](source-cluster-collision.md), Sections 1--2, already gives a positive lower bound for TWO independent augmented clusters under an explicit sub-bubble power envelope. Its finite argument uses only the standard one-/two-visit identities. For the same source w, put F=Gw, V=E M_w^2, choose observation region I and set A=sum_{x in I}F_x^4 and B=|| (G(x,y)^2)_{x,y in I} ||. The second-moment argument gives

\[
 \Theta_{\rm aa}\ge\frac{A}{4BV^2}.
 \tag{17}
\]

Under the EXTRA actual-lattice two-sided power G(x) comparable to (1+|x|)^(-p), 1<p<3/2, a fixed positive smooth source at scale N and a fixed positive source plateau give A >= cN^(15-4p), B <= CN^(3-2p), and V^2 <= CN^(12-2p). Thus the right side of (17) stays positive. This inherited positive augmented-contact statement is not a lower bound on the physical defect.

What would close that conditional O3 argument is a SOURCE-PRESERVING upper comparison Theta_aa,N <= omega(delta_N) in the full critical state, for some fixed modulus omega(r) tending to zero at zero. A constant-factor bound is unnecessary. If the logarithmic modulus (6) held there, (17) would immediately rule out delta_N tending to zero. This note proves that modulus on forests, and for the specified rooted serial-block experiments, NOT on critical cubic boxes or their infinite-state source average. No such extension is assumed in any stated theorem.

The fixed-endpoint linear comparison is now refuted as an arbitrary-finite-graph input. The surviving logarithmic comparison has a complete nontrivial calibration class and an exact composition law. Its extension must control a genuinely interacting block, not merely replace a block by its port covariance or delete cycles to obtain a forest. Both operations can change the normalized current-contact law. The path example does not refute a same-source constant inequality, and the square example does not refute a general logarithmic inequality.

The attempt to prove the needed critical native branching/capacity lower bound was not completed. The crossing hypotheses of the Aizenman--Burchard curve theorem were not established for the original native current path, so no fractal dimension is imported. Small exploratory cyclic-graph computations supplied neither a proof nor a counterexample to a full-graph vanishing-modulus comparison; their nonviolations are not published as mathematical evidence. Active research still needs native spread or a justified full-graph contact transfer. Fixed pure-power normalization, a full non-Gaussian field limit, the final OS conjunction, and complete conformal covariance remain open.

## 6. Verification boundary

The immutable prior current oracle is SHA-256 pinned. Independent finite spin sums compute every tested fixed-channel fourth defect. Exact current sums, grouped into zero/positive-even/odd classes, independently compute original physical contact and each augmented cluster law. These laws are combined to test the forest relay identity, its one-native specialization, repeated labels, zero couplings, disconnected components and the original source averaging. The square and two serial cyclic examples are checked from their raw current laws, not generated by the asserted series formula. The logarithmic bounds are certified with rational LOWER bounds on -log(q), obtained by range reduction and a positive atanh series, not floating-point tolerances. Long-path formulas and the square factorization have separate algebra checks.

Review is mathematical self-review plus independent finite oracles. No independent-agent, external-referee or proof-assistant certification is claimed. Only Ising 3.3.1 files are writable; peer units and repository rules remain read-only. Ordinary Git transport failed local DNS. A complete repository checkout was not obtained, so the full consistency checker and central generated-view regeneration are not claimed. Actual branch publication and read-back hashes are recorded in the delivered manifest.
