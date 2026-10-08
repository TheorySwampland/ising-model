# Connected cutset contraction for opposite colors

Research date: 2026-10-08. A connected allocation block gives a strict negative-association factor when the plus connection must use some vertex of the block and the minus connection must also use some vertex of it. Neither connection needs a prescribed vertex. Factors from disjoint compulsory blocks multiply, and the theorem retains four independently weighted source legs.

The constants below decrease exponentially in block size. They give finite-width coexistence suppression but no positive three-dimensional critical-scale deficit for macroscopic cutsets.

## Allocation hypothesis

Let \(\mu\) be a strictly positive probability law on \(\{0,1\}^V\) satisfying the lattice condition. Suppose every full one-site conditional probability belongs to \([\epsilon,1-\epsilon]\), where \(0<\epsilon\le1/2\). On the edges of a graph \(H\) on \(V\), suppose the conditional odds ratios satisfy

\[
\frac{\mu(\eta_u=0,\eta_v=0\mid\eta_{\{u,v\}^c})
      \mu(\eta_u=1,\eta_v=1\mid\eta_{\{u,v\}^c})}
{\mu(\eta_u=1,\eta_v=0\mid\eta_{\{u,v\}^c})
 \mu(\eta_u=0,\eta_v=1\mid\eta_{\{u,v\}^c})}
\ge R>1,\qquad uv\in E(H).
\tag{1}
\]

Set

\[
d=(R-1)\epsilon^2,\qquad
c_m=\epsilon(1-\epsilon)d^{\,2m-2},\quad m\ge1.
\tag{2}
\]

For a connected block with at least two vertices, the hypotheses force \(0<d<1\). For a one-vertex block only \(d^0=1\) occurs. All constants may be chosen uniformly over the blocks under consideration.

**Block theorem.** Let \(S\subset V\), \(|S|=m\), induce a connected subgraph of \(H\). If \(f\ge0\) is increasing, \(g\ge0\) is decreasing, and

\[
f(\eta)=0\quad\hbox{whenever }\eta|_S\equiv0,\qquad
g(\eta)=0\quad\hbox{whenever }\eta|_S\equiv1,
\tag{3}
\]

then

\[
\boxed{\mathbb E_\mu(fg)\le(1-c_m)\mathbb E_\mu f\,\mathbb E_\mu g.}
\tag{4}
\]

If pairwise disjoint connected blocks \(S_1,\ldots,S_k\) each satisfy (3), with \(m_j=|S_j|\), then

\[
\boxed{\frac{\mathbb E_\mu(fg)}
{\mathbb E_\mu f\,\mathbb E_\mu g}
\le\prod_{j=1}^k(1-c_{m_j})}
\tag{5}
\]

whenever the denominator is positive. This result does not require \(f\) to vanish when a particular site of \(S_j\) is empty, or \(g\) when a particular site is occupied.

## Propagation inside one block

First fix the allocation outside \(S\). Write \(p_v(\zeta)\) for the probability of \(\eta_v=1\) conditioned on every other site of \(S\), with the fixed exterior understood. The lattice condition makes \(p_v\) increasing. If \(uv\in E(H[S])\), let \(p_0,p_1\) be its values when only \(\eta_u\) changes from zero to one. Equation (1) gives

\[
p_1(1-p_0)\ge R p_0(1-p_1),\qquad
p_1-p_0\ge(R-1)p_0(1-p_1)\ge d.
\tag{6}
\]

Fix an anchor \(i\in S\). The conditional laws with \(\eta_i=0\) and \(\eta_i=1\) have a monotone coupling. One elementary construction uses common-uniform heat-bath updates, starts the two chains in the all-zero and all-one states, fixes their anchors, and takes a stationary subsequential coupling. Positivity gives the correct unique marginal laws, and monotonicity preserves the ordering.

Choose a spanning tree of \(H[S]\), rooted at \(i\). Starting from that stationary monotone coupling, update each nonroot site exactly once, in an order with parents before children, using the same uniform variable in the two chains. Each heat-bath update preserves both conditional marginals. If the parent currently disagrees, (6) and monotonicity in the other neighbors show that the two update probabilities differ by at least \(d\). Therefore that child becomes zero in the lower chain and one in the upper chain with conditional probability at least \(d\).

On the event that every update succeeds, previously updated vertices are never touched again, and the final lower and upper states are respectively all zero and all one on \(S\). Consequently the resulting coupling obeys

\[
\mathbb P(\eta^-|_S\equiv0,\ \eta^+|_S\equiv1)
\ge d^{m-1}.
\tag{7}
\]

For every increasing real function \(F\) of the block,

\[
\Delta_iF:=
\mathbb E(F\mid\eta_i=1)-\mathbb E(F\mid\eta_i=0)
\ge d^{m-1}\,[F(\mathbf1)-F(\mathbf0)].
\tag{8}
\]

The difference in the coupling is nonnegative everywhere, and equals the full oscillation on the event (7). This proof uses allocation conditioning only.

For increasing \(F,K\), conditional FKG after fixing the anchor and the total-covariance formula give, with \(p=\mu(\eta_i=1)\),

\[
\begin{aligned}
\operatorname{Cov}(F,K)
&\ge p(1-p)\Delta_iF\,\Delta_iK\\
&\ge c_m\,[F(\mathbf1)-F(\mathbf0)]
             [K(\mathbf1)-K(\mathbf0)].
\end{aligned}
\tag{9}
\]

Apply this to \(F=f\), \(K=-g\), retaining the fixed exterior. By (3), the two oscillations are \(f(\mathbf1)\) and \(g(\mathbf0)\). They bound the respective conditional means of \(f,g\) from above. Thus

\[
\mathbb E(fg\mid\eta_{S^c})
\le(1-c_m)\mathbb E(f\mid\eta_{S^c})
                  \mathbb E(g\mid\eta_{S^c}).
\tag{10}
\]

The first conditional mean is increasing in the exterior and the second is decreasing. The exterior marginal satisfies FKG, so averaging (10) proves (4).

## Preservation when a block is removed

The lattice condition survives marginalization. The specific lower odds bound in (1) survives as well for every edge whose two endpoints remain. To see this, divide an unnormalized weight \(w\) by

\[
R^{\eta_u\eta_v}.
\tag{11}
\]

Every elementary lattice square except the \((u,v)\) square is unchanged: the divided factor is constant or log-linear on that square. On the \((u,v)\) square, (1) says that its remaining ratio is still at least one. The divided weight is therefore log-supermodular. After summing any set of coordinates avoiding \(u,v\), its marginal is log-supermodular; restoring (11) proves (1) for the marginal. This is the same exact marginal-closure argument established for the local odds bound in [the allocation deficit note](allocation-deficit.md).

The one-site interval also survives. A one-site conditional probability in a marginal law is a conditional average of the original full one-site conditional probabilities, and hence still belongs to \([\epsilon,1-\epsilon]\).

After applying (10) to \(S_1\), set

\[
\mu_1=\mu|_{V\setminus S_1},\qquad
f_1=\mathbb E_\mu(f\mid\eta_{V\setminus S_1}),\qquad
g_1=\mathbb E_\mu(g\mid\eta_{V\setminus S_1}).
\tag{12}
\]

The functions \(f_1,g_1\) remain nonnegative and respectively increasing and decreasing. Their zero conditions on every disjoint \(S_j\) remain exact, since averaging cannot change an identically zero integrand. The marginal \(\mu_1\) retains all needed odds and finite-energy bounds on \(H[S_j]\). Repeat (10) on the remaining blocks, then apply FKG to the final marginal's increasing and decreasing conditional means. The tower property for their individual means proves (5). No FK-edge-conditioned allocation law is used.

## Ordinary Ising specialization

Consider a finite free zero-field ferromagnetic Ising graph \(G=(V,E)\), with dimensionless couplings \(J_e\ge0\). For two independent replicas, write \(\eta_v=1\) when their spins agree. The allocation weight is

\[
\mu(A)\ \propto\ Z_{G[A],\,2J}\,Z_{G[A^c],\,2J}.
\tag{13}
\]

Its lattice condition and conditional independent Ising colors are the established [allocation theorem](../work/replica-localization.md), also used in [the ordinary opposite-color FK interface](bulk-frontier-update.md).

Put \(B=\max_v\sum_{e\ni v}J_e\). Adding one site to either color graph multiplies its partition function by
\(2\mathbb E\cosh(2\sum J_e\sigma)\), between \(2\) and \(2e^{2\sum J_e}\). The allocation's full conditional odds are therefore between \(e^{-2B}\) and \(e^{2B}\). A uniform choice is

\[
\epsilon=\frac1{1+e^{2B}}.
\tag{14}
\]

For an edge \(uv\), remove that edge first. The allocation weight on the graph with the edge removed satisfies the lattice condition. Restoring the edge multiplies the \(11\) and \(00\) weights by
\(\cosh(2J_{uv})[1+\tanh(2J_{uv})G]\), with the respective induced-color ferromagnetic \(G\ge0\); the \(10\) and \(01\) weights are unchanged. Consequently

\[
\text{conditional odds ratio at }(u,v)\ge\cosh^2(2J_{uv}).
\tag{15}
\]

If all selected block edges have \(J_e\ge J_*>0\), take \(R=\cosh^2(2J_*)\). For the homogeneous cubic model at \(\beta_c\), including finite free subgraphs,

\[
\epsilon_*=(1+e^{12\beta_c})^{-1},\qquad
d_*=\sinh^2(2\beta_c)\epsilon_*^2,\qquad
c_m^*=\epsilon_*(1-\epsilon_*)d_*^{\,2m-2}.
\tag{16}
\]

## Four independent source legs

Let \(w_1,\ldots,w_4\) be nonnegative finitely supported weights. Define \(M_i=\sum_xw_i(x)\sigma_x\), \(C_{ij}=\mathbb E(M_iM_j)\), and the colored connection sums \(Q_{ij}^{\pm}\) exactly as in [the original interface](bulk-frontier-update.md). Conditional on the allocation, put

\[
\begin{aligned}
f(A)&=\mathbb E(Q_{12}^+\mid A)
=\sum_{x,y\in A}w_1(x)w_2(y)G_{G[A],\,2J}(x,y),\\
g(A)&=\mathbb E(Q_{34}^-\mid A)
=\sum_{z,w\in A^c}w_3(z)w_4(w)G_{G[A^c],\,2J}(z,w).
\end{aligned}
\tag{17}
\]

Ferromagnetic domain monotonicity makes \(f\) increasing and \(g\) decreasing. The two FK colors are independent given \(A\), so

\[
\mathbb E(Q_{12}^+Q_{34}^-)=\mathbb E_\mu(fg),\qquad
\mathbb E_\mu f=C_{12}/2,\quad \mathbb E_\mu g=C_{34}/2.
\tag{18}
\]

Call \(S\) a compulsory block for these pairs if it is disjoint from the four source supports and every graph path from \(\operatorname{supp}w_1\) to \(\operatorname{supp}w_2\), and every graph path from \(\operatorname{supp}w_3\) to \(\operatorname{supp}w_4\), intersects \(S\). If \(S\) is all empty, the plus induced graph has no first-pair connection; if it is all occupied, the minus induced graph has no second-pair connection. Thus (3) holds, although neither connection is required to use any specified site of \(S\).

For pairwise disjoint compulsory blocks \(S_j\), each internally connected by edges with coupling at least \(J_*\), (5) and the exact four-point interface give

\[
\boxed{
\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
\ge 1-\prod_{j=1}^k(1-c_{|S_j|})
\ge1-\exp\!\left(-\sum_{j=1}^k c_{|S_j|}\right).
}
\tag{19}
\]

Here \(C_{12}C_{34}>0\). Every source coordinate remains independently summed. Arbitrary positive multiplicative normalizations of the four weights cancel from (19), so fixed nonnegative smooth profiles and their usual lattice field weights require no algebraic modification.

The old required-endpoint contraction in [the allocation deficit note](allocation-deficit.md) assumes individual sites whose colors are forced by \(f\) and \(g\). Equation (19) instead uses a topological constraint on complete connections; either connection may choose its site in each block. Connectivity of the block supplies the internal propagation needed to turn those two unspecified requirements into a strict factor. Without that internal interaction, \(\eta_a\) and \(1-\eta_b\) for independent distinct allocation bits have zero deficit despite satisfying the all-empty and all-occupied zero conditions on \(\{a,b\}\).

## Geometric scope

In a finite free cylinder \(W\times I\), with connected finite transverse graph \(W\), take both source pairs across \(k\) intervening transverse slices. Each slice is a compulsory connected block of size \(m=|W|\). Equation (19) bounds the normalized deficit below by \(1-e^{-kc_m}\), and bounds the normalized joint opposite-color expectation above by \(e^{-kc_m}\). The estimate is uniform over nonnegative source profiles on the two sides.

For a three-dimensional box of macroscopic aspect ratio and lattice scale \(R\), the analogous coordinate-plane construction has \(m_R\asymp R^2\) and at most \(k_R=O(R)\) such intervening slices. Its explicit certificate obeys

\[
0\le1-(1-c_{m_R}^*)^{k_R}
\le k_Rc_{m_R}^*
=O\!\left(R e^{-cR^2}\right)\longrightarrow0
\tag{20}
\]

for a constant \(c>0\) depending on \(\beta_c\) and the transverse aspect ratio. Nested lattice surfaces that separate fixed macroscopic source regions have the same deterioration when their areas are of order \(R^2\). Multiplying many such microscopic strict factors does not overcome this area cost. Equation (20) concerns this certificate, not an upper bound on the actual bulk deficit.

At fixed mesh, the finite theorem passes to the critical free state whenever the chosen finite cutsets remain compulsory in the full lattice, for example separating shells with the required source placement. If a cutset depends on the outer finite-volume boundary, this argument supplies no nonvanishing exhaustion-uniform factor. No claim about a nonlocal FK scaling limit is needed: the left side of (19) has the original finite spin-polynomial expression.

## Size obstruction

Exponential size deterioration is unavoidable for a universal contraction assuming only the two zero constraints (3), even in the actual allocation law. For any block \(S\) of size \(m\), take

\[
f_S=1-\mathbf1_{\{\eta|_S\equiv0\}},\qquad
g_S=1-\mathbf1_{\{\eta|_S\equiv1\}},
\qquad
p_a=\mu(\eta|_S\equiv a).
\]

These are nonnegative, respectively increasing and decreasing, and satisfy (3). Their exact normalized deficit is

\[
1-\frac{\mathbb E(f_Sg_S)}{\mathbb E f_S\,\mathbb E g_S}
=\frac{p_0p_1}{(1-p_0)(1-p_1)}
\le
\left[\frac{(1-\epsilon)^m}{1-(1-\epsilon)^m}\right]^2.
\tag{21}
\]

The last bound follows by revealing the block sites successively: every partial one-site conditional probability remains in \([\epsilon,1-\epsilon]\), so \(p_0,p_1\le(1-\epsilon)^m\). For fixed \(\epsilon>0\), (21) is exponentially small in \(m\). Thus finite energy, strict lattice attraction on a connected block, and the mandatory-hit zero conditions cannot by themselves yield a size-independent or polynomial universal coefficient in (4). This does not establish sharpness of \(c_m\), or an exponential obstruction for the narrower connection functions (17); additional connection geometry could improve their bound.

## Contribution and review

The coordinating contributor checked the spanning-tree coupling argument before the note was written, requested the marginalization and independently weighted source interface, and supplied the size obstruction (21). Those checks are contributor reviews. A separate [nonauthor full-file review](connected-cutset-contraction-review.md) passed equations (1)–(21), including the coupling, retained marginal odds, four-source normalization, and the exact scope of the size obstruction, without a mathematical correction.

The complete proof is consolidated as equations (C1)–(C21) in [opposite-color-cutset-control.md](../work/opposite-color-cutset-control.md), alongside the separately reviewed independent-collision obstruction.
