# Squared-noise comparison with explicit cycle conditioning

Written 2026-10-03, starting from `d5b03bbf6000993511292e5578c50ac64d4a3b83`. This is a finite-model comparison, not the missing covariance/profile inequality or the critical continuum limit. It applies to arbitrary source support on every finite tree, and has a specified cycle cost on every finite connected graph. The proof does not assume the predecessor's continuum results or the sufficiency of the five-response moment cone.

## 1. Statement

Let G=(V,E) be a finite connected graph, with zero-field ferromagnetic Ising noise tau and finite couplings K_e, and put t_e=tanh(K_e) in [0,1). Let (X,H) have any joint law, with X in {+1,-1}^V and H square-integrable, independently of tau. In the research application, X=sigma is a second copy of the same Ising model and H=M^2 for a nonnegative weighted magnetization M. The comparison itself does not require that choice of prior or target.

Let S be a fixed observation set, or an independent random mask whose realization is observed. Define

\[
J_G(H;S)=\operatorname{Var}\bigl(\mathbb E[H\mid S,(X_v\tau_v)_{v\in S}]\bigr).
\tag{1}
\]

Independently of (X,H,S), retain every edge e in B with probability t_e^2. For fixed B,S, let P_{B,S} be the information consisting of all products X_u X_v for selected vertices u,v in the same connected component of (V,B). A spanning family of these products in each component suffices. Put

\[
K_G(H;S)=\mathbb E_{B,S}\operatorname{Var}\bigl(\mathbb E[H\mid P_{B,S}]\bigr),
\tag{2}
\]

where the inner conditional expectation uses the original X law with B,S fixed. Its mean is always E H. In particular, B and S are known independent flags; their randomness alone supplies no information about H.

Write

\[
r=|E|-|V|+1,\qquad
Z_{\rm HT}(t)=\sum_{A\subset E:\,\partial A=\varnothing}\prod_{e\in A}t_e.
\tag{3}
\]

Here partial A is the set of vertices of odd A-degree; the empty subgraph contributes one.

**Theorem.**

\[
\boxed{J_G(H;S)\le\frac{2^r}{Z_{\rm HT}(t)}K_G(H;S).}
\tag{4}
\]

On a tree r=0 and Z_HT=1, so the coefficient is exactly one. Sources and observations may occupy arbitrarily many branching junctions, at arbitrary depth. There is no smallness condition on the observation probabilities or couplings.

For a unicyclic graph with cycle C, the coefficient is

\[
\boxed{\frac{2}{1+\prod_{e\in C}t_e}.}
\tag{5}
\]

Adding any number of source-bearing or observed tree branches does not change this coefficient. The right side is still a random-partition parity-information functional, not the desired Lambda_D(q) R_D(q) expression. No depth-uniform bound on that latter expression is claimed.

## 2. An involutive-noise interpolation lemma

Suppose an independent sign eta of mean theta acts on an observed finite alphabet by an involution T. Conditional on eta=+1, write p_+(y) for the output probability and n_+(y)=E[H 1_{Y=y}|eta=+1] for its target mass. Assume the eta=-1 tables are p_-(y)=p_+(Ty), n_-(y)=n_+(Ty). The target and all other randomness are independent of eta before its action. Set

\[
p_0=(p_++p_-)/2,\quad p_1=(p_+-p_-)/2,
\qquad n_0=(n_++n_-)/2,\quad n_1=(n_+-n_-)/2.
\]

The explained variance is

\[
F(\theta)=\sum_y\frac{(n_0(y)+\theta n_1(y))^2}{p_0(y)+\theta p_1(y)}-(\mathbb EH)^2.
\tag{6}
\]

Pairing y and Ty proves the exact identity

\[
\boxed{F(\theta)=F(0)+\sum_y
\frac{\theta^2[p_0n_1-p_1n_0]^2}
{p_0[p_0^2-\theta^2p_1^2]}.}
\tag{7}
\]

The sum is over the whole alphabet, so no extra factor two is inserted. Fixed points of T have zero numerator. Zero p_0 terms are omitted. Endpoint degeneracies are interpreted by continuous limits; conditional-expectation contraction bounds the result by Var H.

Every summand in (7) is a nonnegative multiple of lambda/(a-b lambda), where lambda=theta^2 and a>=b>=0. Thus F is an even function of theta and is increasing and convex as a function of theta^2. In particular,

\[
\boxed{F(\theta)\le(1-\theta^2)F(0)+\theta^2F(1).}
\tag{8}
\]

This compares the original sign with an *observed* independent flag: with probability theta^2 the sign is fixed to +1, and otherwise it is fresh and fair. The flag is not a hidden mixture. The proof permits arbitrary signed target masses and arbitrary input priors. It is not an assertion of a Blackwell degradation between these experiments.

The same conclusion holds with additional independent flags already revealed, by conditioning on them and averaging. Iteration over independent signs therefore replaces every sign by its zero/one endpoint experiment, with independent opening probabilities equal to the squares of its means.

## 3. Independent edge noises and the cycle syndromes

Choose a spanning tree T of G and a root o. Generate independent edge signs eta_e of means t_e and an independent fair sign R. Define

\[
\tau_v=R\prod_{e\in P_T(o,v)}\eta_e,
\qquad L_f=\eta_f\tau_u\tau_v\quad(f=\{u,v\}\in E\setminus T).
\tag{9}
\]

The vector L has r entries. The map (R,eta) <-> (tau,L) is bijective. For tree edges eta_e=tau_u tau_v; for chords eta_f=L_f tau_u tau_v. Consequently

\[
\mathbb P(\tau=x,L=\ell)=2^{-(|E|+1)}
\prod_{e\in T}(1+t_ex_ux_v)
\prod_{f\notin T}(1+t_f\ell_fx_ux_v).
\tag{10}
\]

Conditioning on L=+1 gives exactly the ferromagnetic Ising noise on G. Other labels give signed chord couplings; those sectors are auxiliary and are not identified with the target model. Expanding the product and summing the vertex spins gives

\[
p_+:=\mathbb P(L=+1)=2^{-r}Z_{\rm HT}(t)>0.
\tag{11}
\]

The syndrome is independent of (X,H). If it is observed together with (X_v tau_v) on S, the explained variance is

\[
A_G=\sum_\ell\mathbb P(L=\ell)J_\ell,
\qquad p_+J_G\le A_G,
\tag{12}
\]

because every conditional explained variance J_ell is nonnegative and every conditional mean of H is E H.

**The syndromes must remain in the observation during interpolation.** Conditioning on L=+1 first destroys the independent-edge representation and the involution argument. The uncorrected cycle comparison is in fact false; see the separate sharpness and obstruction note.

## 4. Squaring each noise edge while retaining the syndrome

Flipping one tree-edge sign eta_e changes tau_v on exactly one side of its fundamental cut. In the observable alphabet it flips X_v tau_v for selected vertices on that side and changes the signs of the corresponding fundamental syndromes. This is a deterministic involution that does not change X or H. Flipping a chord sign changes just its syndrome coordinate. Therefore every independent eta_e satisfies the hypotheses of (7)-(8) for the *full* observation (S,L,(X_v tau_v)_{v in S}).

Iterating (8) gives

\[
A_G\le\mathbb E_B A_G^{(B)},
\tag{13}
\]

where eta_e=+1 on B, all remaining edge signs are independent fair signs, and B is observed. In this endpoint experiment the fundamental syndrome is still observed.

Fix B and a compatible syndrome ell. The open edges impose

\[
\tau_u\tau_v=1\quad(e\in B\cap T),\qquad
\tau_u\tau_v=\ell_e\quad(e\in B\setminus T).
\tag{14}
\]

Every tau assignment satisfying (14) has the same conditional probability: all unretained eta variables were fair. The constraints are consistent on every compatible output. Choose one known satisfying assignment tau^0(B,ell). All the assignments are

\[
\tau_v=\tau_v^0 R_{C(v)},
\tag{15}
\]

where the R_C are independent fair signs, one for each connected B-component. Multiplying the observed products by the known tau_v^0 leaves X_v R_{C(v)}. Within each observed component this supplies exactly the relative products X_u X_v, plus one independent fair reference sign. The reference signs carry no further target information. Thus, for every compatible ell,

\[
\operatorname{Var}(\mathbb E[H\mid S,B,L=\ell,(X_v\tau_v)_{v\in S}])
=\operatorname{Var}(\mathbb E[H\mid P_{B,S}]).
\tag{16}
\]

The equality uses the original first-spin law; no gauge transformation of its source weights or prior is performed. Only the observed data are gauge-corrected by known signs. Averaging (16) proves E_B A_G^{(B)}=K_G. Combining (11)-(13) proves (4).

## 5. Relation to the earlier route

For a tree, the theorem supplies an all-source, all-observation upper comparison without iterating bounds on the five normalized source responses. Each component's remaining data are relative *first-spin* products, not its absolute root spin. Giving those roots for free changes the experiment and can erase the required two-observation factor.

The result also applies to heterogeneous independent site masks. Independent BMS observation channels can first be dominated by the previously proved arbitrary-prior site-erasure comparison, using their uniform-input explained fractions. That preliminary step uses no graph restriction. Its combination with (4) still requires an estimate on K_G; it does not establish the missing weighted tree theorem.

On a tree, two selected sites belong to the same B-component with probability G(u,v)^2. This explains the emergence of the original overlap covariance. For multiple selected sites, different parity groups can jointly reveal a source path. A bound that charges each group separately is not supplied by (4).

## 6. Verification and provenance

The checker [check_cycle_syndrome_information.py](../checks/check_cycle_syndrome_information.py) uses exact rational arithmetic. It separately constructs original Ising vertex-spin tables, independent edge-noise/syndrome tables, and component-parity partitions. It passed 200 interpolation identity/chord checks; 126 fixed-mask comparisons on nine graphs and ten first-prior variants; 206 syndrome-probability atom identities; 190 erased-endpoint/parity identities; and ten heterogeneous-mask averages. One first prior is deliberately non-Ising with a signed, non-even target. Empty and singleton masks, zero couplings, a two-junction tree, a triangle, a square, a cyclic block with a bridge, and a two-cycle graph are included. See the [stored report](../output/cycle-syndrome-information-checks.json).

The proof has self-review and separate implementations, not independent-agent or proof-assistant certification. Information-percolation and chi-squared subadditivity are established methods: Abbe and Boix-Adsera, [arXiv:1902.02431v1](https://arxiv.org/html/1902.02431v1), Sections 1-2 and Appendix B, provide relevant context and explain the distinction between averaged synchronization observations and fixed Ising couplings. The particular arbitrary-target formulation and cycle-sector accounting used here are proved above rather than attributed without qualification to that paper. Literature-wide novelty has not been established.
