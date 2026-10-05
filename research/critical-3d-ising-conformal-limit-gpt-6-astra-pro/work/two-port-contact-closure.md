# Two-port contact closure for full source-current collision

Research date: 2026-10-05. Read baseline: `4bbe4df308113dada1aa81118e86877cae5a9390`. Original obligation investigated: O3. Only the existing pro unit is writable; the predecessor is read-only. No original CFT obligation is completed.

The preceding three-terminal note distinguishes projected double-current connectivity from the intersection of two independently sampled clusters inside a removed block. This note closes that missing Boolean collision observable for arbitrary source-free TWO-terminal blocks. Besides the effective spin correlation, one extra scalar suffices for a replacement formula valid with every finite source-bearing exterior. Exact series and parallel rules include looped constituents. They imply a sharp bound for edge-built series-parallel blocks, not for arbitrary blocks. A decorated-chain calculation gives a conditional counterexample criterion for the unresolved graph-uniform factor-two comparison; no block satisfying that criterion is constructed.

The result is a finite-interface theorem, not a scaling theorem or an equivalence for every four-current observable. There is no literature-priority claim. All five original obligations remain open.

## 1. A two-sample contact parameter

Let J be a finite zero-field pair-ferromagnetic graph with distinct terminals u,v, finite nonnegative couplings, and no interior source weights. Retain all hidden vertices and loops. Write

\[
 g_J=\langle\sigma_u\sigma_v\rangle_J,\qquad q_J=g_J^2<1. \tag{1}
\]

For the union omega of two independent sourceless currents, finite switching gives P(u connected to v)=q_J. Let P_J^sep be this pair law conditioned on u,v being disconnected. Its conditioning probability is positive. For independent omega,omega' with this conditional law, put

\[
 \boxed{h_J=P_J^{sep}\otimes P_J^{sep}
 (C_u(\omega)\cap C_v(\omega')\ne\varnothing).} \tag{2}
\]

Neither cluster contains the opposite terminal; intersections in (2) are therefore interior. Swapping samples proves invariance under reversing u,v. Always 0<=h_J<=1. If g_J=0, the terminals lie in different positive-coupling components, so h_J=0. A single edge has h_J=0.

The one-sample two-terminal signature from [the preceding note](three-terminal-current-signature.md) is reconstructed as follows. Divide all weights by Z_empty(J)^2. In sector (empty,empty), separate and joined terminals have weights 1-g^2 and g^2. In sectors (uv,empty), (empty,uv), (uv,uv), joining is forced and the weights are g,g,g^2. These are the five normalized weights of an effective edge with tanh K_eff=g. Forced joining follows from even parity in each component; the empty/empty entry uses switching. An empty restricted source sector does not remove a marked repeated endpoint from the full experiment.

Call (g,h) a contact signature. It determines the effects proved below, not the number/positions of interior intersections, the full two-sample interior law, or a block with sources in its interior.

## 2. Exact substitution with arbitrary source-bearing exteriors

Let H be a finite coarse graph. Replace every edge e=uv by a finite two-terminal J_e with fresh mutually disjoint interiors, requiring g_(J_e)=t_e=tanh K_e. Blocks can share coarse terminals but no edges or interior vertices. Keep all source weights w>=0 on coarse vertices, zero on new vertices. Unreplaced edges are single-edge blocks. Arbitrary coarse loops and parallel edges are allowed; parallel edges remain distinct interaction factors.

For the nonzero source let

\[
 M_w=\sum_xw_x\sigma_x,\quad v=EM_w^2,\quad
 \delta=-\kappa_4(M_w)/(2v^2). \tag{3}
\]

Use the original source average: choose ordered (x,y) with probability w_xw_yG_xy/v, retaining x=y, then draw a current with parity {x} triangle {y} and an independent sourceless current. Its full marked component C has law Q_w^H. Put A_H=P(C_1 intersects C_2) for two independent samples. Delta is the corresponding physical TWO-sourced-current connection, not A_H.

The refined spin marginal on all coarse vertices equals that on H. A two-terminal zero-field conditional partition function is a positive constant times 1+g sigma_u sigma_v. Interior sums multiply these factors; the constants cancel. Thus the complete source distribution, v and delta are unchanged.

The complete marked double-current connectivity partition projected onto coarse vertices also has the law on H. Restrict currents to a block; its boundary parities are empty or uv and its five-state table equals that of the effective edge up to a common factor. Coarse parity constraints are unchanged. The raw source-averaged current measure is proportional to w_xw_y times both current weights, because the endpoint correlation cancels the sourced-current normalizer. Consequently projection remains valid after the ACTUAL source average, including repeated endpoints.

**Theorem 1.** For S,T independent with law Q_w^H, write E(S,T) for the coarse edges joining the two sets. Then

\[
 \boxed{A_{\widetilde H}=A_H+
 E\left[1_{S\cap T=\varnothing}
   \left(1-\prod_{e\in E(S,T)}(1-h_{J_e})\right)\right].} \tag{4}
\]

Proof: if S intersects T, the refined clusters meet at a retained vertex. Otherwise a hidden intersection in J_e requires opposite terminals in S and T; there is no other entrance. Its terminals must be disconnected in EACH double-current sample, or the projections would intersect. Every boundary parity in that block is then empty, and its conditional law is exactly P_(J_e)^sep. Condition on both complete coarse parity/support configurations: interiors of different blocks remain independent, as do the two samples. Their contact probabilities are h_(J_e), independent of the remaining coarse data. Multiply no-contact probabilities and then average down to S,T. This proves (4). A closed coarse edge is not an empty interior: all source-free components and root attachments are retained.

Replacing one block by another with the SAME g therefore gives

\[
 A(J)-A(J')=(h_J-h_{J'})P(S\cap T=\varnothing,e\in E(S,T)). \tag{5}
\]

For multiple matched-g replacements, the product telescoping bound gives

\[
 |A(\{J_e\})-A(\{J'_e\})|
 \le\sum_e |h_{J_e}-h_{J'_e}|
 P(S\cap T=\varnothing,e\in E(S,T)). \tag{6}
\]

The probabilities are in the same coarse source experiment. Ordered contacts give ordered full A, with no artificial source-size normalization. At fixed g, h is also necessary for this family of observables: with just two retained terminals and positive weights, the multiplier in (5) is strictly positive.

For calibration, a single edge with g=1/4 has h=0, whereas a two-edge path with both tanh parameters 1/2 has the SAME g and projected one-sample law but h=1/25. With w=(1,1), delta=7/10 in both, while A changes from 23/32 to 73/100. This is the preserved serial example, not a new claim. Formula (4) extends its mechanism to arbitrary looped blocks.

## 3. Exact composition of the contact signature

Let constituents have (g_1,h_1),(g_2,h_2), with q_i=g_i^2. Their interiors and edges are disjoint.

**Series:** identify one terminal from each into a new source-free junction. Then

\[
 \boxed{g_S=g_1g_2,\quad
 h_S=\frac{q_1q_2(1-q_1)(1-q_2)
 +q_2(1-q_1)^2h_1+q_1(1-q_2)^2h_2}{(1-q_1q_2)^2}.} \tag{7}
\]

In a globally sourceless series graph, each current is individually sourceless in each block: parity at the outer terminal and then at the junction forces this. The block laws factor. Their open probabilities are q_1,q_2. Condition each sample not to traverse both blocks. There are three mutually exclusive entrance cases allowing contact: both samples reach the junction from their respective sides; only the second reaches it, permitting contact inside J_1; only the first reaches it, permitting contact inside J_2. The corresponding unnormalized probabilities are the three numerator terms. If neither reaches the junction, no contact is possible. The two separation conditions have probability (1-q_1q_2)^2. This proves (7) without independent-edge assumptions inside the constituents.

For g>0 the coordinate

\[
 L(g,h)=1-g^2+\frac{(1-g^2)^2}{g^2}h \tag{8}
\]

is additive under series composition. This follows by substitution in (7); for a chain of single edges it recovers sum_e(1-t_e^2). Use (7), not (8), at zero g.

**Parallel:** identify both terminal pairs. Then

\[
 \boxed{g_P=\frac{g_1+g_2}{1+g_1g_2},\qquad
 h_P=1-(1-h_1)(1-h_2).} \tag{9}
\]

The first equality is the spin boundary partition identity. A globally separated sourceless double current is separated in EACH branch. Nonempty boundary parity in a branch would force terminal joining and is impossible. Given this separation, the branch laws are independent P^sep laws, so their two-sample contacts multiply. Unconditioned branch parity sectors need not be independent; the argument does not assume otherwise.

Equations (7),(9) apply even to non-series-parallel constituents once their actual signatures are supplied. They are monotone in h_1,h_2 on [0,1], so rigorous constituent intervals propagate by endpoint substitution. Arbitrarily overlapping interiors do not have this closure.

## 4. A sharp bound for edge-built series-parallel blocks

**Theorem 2.** Every finite two-terminal series-parallel Ising block built from finite nonnegative edges satisfies

\[
 \boxed{0\le h_J\le g_J<1.} \tag{10}
\]

For positive g_J the first upper comparison is strict at finite size. This theorem is not established here for an arbitrary two-terminal block. Such blocks remain valid inputs to (4),(7),(9) without (10).

Proof: start with single-edge h=0 and use monotonicity in h. Put x=g_1,y=g_2. At h_1=x,h_2=y, the parallel difference is

\[
 \frac{x+y}{1+xy}-(x+y-xy)=\frac{xy(1-x)(1-y)}{1+xy}\ge0. \tag{11}
\]

For series the difference from xy is

\[
 \frac{xy(1-x)(1-y)}{(1-x^2y^2)^2}
 \left[(1-xy)^2+xy(x-y)^2+x^2y^2(1+x)(1+y)\right]\ge0. \tag{12}
\]

Both formulas hold at zero constituent correlation. If a parallel branch is zero, the other branch retains strictness; if a series constituent is zero, the result is zero. Induction proves the assertion, including degenerate graphs.

The coefficient one is sharp over the class, not necessarily at fixed g. Put p two-edge paths in parallel, each subedge tanh parameter 1/2. Each branch has signature (1/4,1/25), giving exactly

\[
 g_p=\tanh(p\operatorname{atanh}(1/4)),\qquad
 h_p=1-(24/25)^p. \tag{13}
\]

Both tend to one, so h_p/g_p tends to one. This example does not have a uniform terminal-degree bound.

The earlier serial-only cap h<1/2 does NOT extend to the parallel class. Three parallel branches, each a three-edge path with all tanh parameters 9/10, have contact larger than 1/2 by (7),(9). The checker independently recovers this rational value from the complete induced-subset current law on the resulting eight-vertex, nine-edge theta graph. This does not violate (10), the source-averaged factor-two conjecture, or the cap for serial refinement of a single edge.

## 5. A concrete diagnostic for the unresolved factor-two comparison

Fix a finite two-terminal J of signature (t,h), 0<t<1. Replace every edge of an n-vertex path by a fresh copy. Give weight one to every retained vertex and zero to all hidden vertices. The retained spin marginal is exactly the one-dimensional chain with tanh coupling t, independently of h.

For cut i, 1<=i<n, put

\[
 a_i=\sum_{j=0}^{i-1}t^j,\quad b_i=\sum_{j=0}^{n-i-1}t^j,\quad
 v_n=n\frac{1+t}{1-t}-\frac{2t(1-t^n)}{(1-t)^2}. \tag{14}
\]

The preceding forest identities and (4) give

\[
 \boxed{A_n=\delta_n+\frac{2}{v_n^2}
 [t^2(1-t^2)+h(1-t^2)^2]\sum_{i=1}^{n-1}a_i^2b_i^2.} \tag{15}
\]

To verify the new contact term, a source cluster containing the left cut endpoint but not the right has probability (1-t^2)a_i^2/v_n, and symmetrically on the other side. This follows by factoring the closed edge and using the source-averaged one-visit identity on its component. The two orientations give 2(1-t^2)^2 a_i^2 b_i^2/v_n^2. Two disjoint connected subsets of a tree have at most ONE joining edge, so these contributions add exactly. The remaining t^2(1-t^2) term is the previously proved forest augmentation correction.

For clarity, the forest source fourth cumulant satisfies

\[
 \frac{D_n}{2}=\sum_jF_j^3+
 \sum_i t(1-t^2)(a_i^3b_i+a_ib_i^3),\qquad
 F_j=\sum_{k=1}^n t^{|j-k|}. \tag{16}
\]

This is independently obtained by differentiating the exact tree cavity recursion three times at zero source field. In the bulk F_j tends to (1+t)/(1-t), and a_i,b_i tend to 1/(1-t); all boundary errors have bounded geometric sums at fixed t. Consequently

\[
 \boxed{\delta_n=\frac{1+4t+t^2}{1-t^2}\frac1n+O_t(n^{-2}),\quad
 \frac{A_n}{\delta_n}\longrightarrow
 1+\frac{2[t^2+h(1-t^2)]}{1+4t+t^2}.} \tag{17}
\]

A block realizing

\[
 \boxed{h>h_{crit}(t):=\frac{1+4t-t^2}{2(1-t^2)}} \tag{18}
\]

would therefore produce genuine source-averaged counterexamples A_n>2delta_n for all sufficiently large n, on a fixed-block bounded-degree chain. This is a CONDITIONAL construction criterion; no such ferromagnetic block is exhibited. Since h<=1, only t<sqrt(5)-2 can satisfy it. The bound h<=t rules it out for all edge-built series-parallel blocks: (1+4t-t^2)-2t(1-t^2)=1+2t-t^2+2t^3>0. It does not rule out other counterexample constructions using these blocks.

This diagnostic keeps the original same-source average and makes delta_n tend to zero. It does not concern the prescribed critical Z3 model; even a successful block would refute an auxiliary graph-uniform conjecture, not the CFT proposition.

## 6. Evidence and limits

The checker reconstructs empty-current component laws from induced spin partitions, compares them to source-rooted recurrence, and checks them independently with five-state edge sums. It tests series/parallel rules with looped constituents, source-bearing exterior substitutions, complete retained-spin marginals, projected marked-cluster laws and the full collision product. A separate subset computation verifies the theta-graph half-cap counterexample. The finite chain formula is checked by exact source moments and full cluster laws. Asymptotics follow from (14)--(16), not data fitting. All current multiplicities are summed rather than truncated.

The two-sample Boolean boundary bookkeeping is now closed at a two-vertex separator. The graph-uniform h<=g bound, full A<=2delta comparison, positive critical meeting estimate and scale-uniform large-block control remain unproved. Three or more terminals need a multi-entry contact kernel, not just the one-sample table. Further decorative examples alone will not complete O3. No independent-agent, formal, full-checkout or literature-priority certification is asserted. CJN coupling monotonicity is not used.

Primary finite switching and component-factorization input: Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 3.1 and Appendix A.1. Internal dependencies are [source-averaged-current-transfer.md](source-averaged-current-transfer.md), [three-terminal-current-signature.md](three-terminal-current-signature.md) and the preserved calibration in [serial-refinement-current-contact.md](serial-refinement-current-contact.md). Only their stated finite conventions are used; no critical exponent or four-dimensional limit theorem enters the new identities.
