# Opposite-color cutset control

Research date: 2026-10-08. Disjoint connected blocks that both source connections must cross give multiplicative strict factors for the original ferromagnetic four-point deficit. The estimate retains four independently weighted source legs and does not prescribe the site where either connection crosses a block. It gives finite-width coexistence suppression; its explicit macroscopic three-dimensional certificate tends to zero.

A separate exact path calculation rules out replacing this deficit by the collision probability of independent source-conditioned colored FK clusters, or by an unconditional sum of single-pivot allocation contributions. These conclusions delimit the new opposite-color interface without asserting a critical continuum limit or assuming that a general collar is compulsory for both source pairs.

## Connected cutset bound

Equations (C1)–(C21) give the complete finite-block proof, its physical Ising specialization, the four-source application, and the limitation of a universal block constant.

### Allocation hypothesis

Let \(\mu\) be a strictly positive probability law on \(\{0,1\}^V\) satisfying the lattice condition. Suppose every full one-site conditional probability belongs to \([\epsilon,1-\epsilon]\), where \(0<\epsilon\le1/2\). On the edges of a graph \(H\) on \(V\), suppose the conditional odds ratios satisfy

\[
\frac{\mu(\eta_u=0,\eta_v=0\mid\eta_{\{u,v\}^c})
      \mu(\eta_u=1,\eta_v=1\mid\eta_{\{u,v\}^c})}
{\mu(\eta_u=1,\eta_v=0\mid\eta_{\{u,v\}^c})
 \mu(\eta_u=0,\eta_v=1\mid\eta_{\{u,v\}^c})}
\ge R>1,\qquad uv\in E(H).
\tag{C1}
\]

Set

\[
d=(R-1)\epsilon^2,\qquad
c_m=\epsilon(1-\epsilon)d^{\,2m-2},\quad m\ge1.
\tag{C2}
\]

For a connected block with at least two vertices, the hypotheses force \(0<d<1\). For a one-vertex block only \(d^0=1\) occurs. All constants may be chosen uniformly over the blocks under consideration.

**Block theorem.** Let \(S\subset V\), \(|S|=m\), induce a connected subgraph of \(H\). If \(f\ge0\) is increasing, \(g\ge0\) is decreasing, and

\[
f(\eta)=0\quad\hbox{whenever }\eta|_S\equiv0,\qquad
g(\eta)=0\quad\hbox{whenever }\eta|_S\equiv1,
\tag{C3}
\]

then

\[
\boxed{\mathbb E_\mu(fg)\le(1-c_m)\mathbb E_\mu f\,\mathbb E_\mu g.}
\tag{C4}
\]

If pairwise disjoint connected blocks \(S_1,\ldots,S_k\) each satisfy (C3), with \(m_j=|S_j|\), then

\[
\boxed{\frac{\mathbb E_\mu(fg)}
{\mathbb E_\mu f\,\mathbb E_\mu g}
\le\prod_{j=1}^k(1-c_{m_j})}
\tag{C5}
\]

whenever the denominator is positive. This result does not require \(f\) to vanish when a particular site of \(S_j\) is empty, or \(g\) when a particular site is occupied.

### Propagation inside one block

First fix the allocation outside \(S\). Write \(p_v(\zeta)\) for the probability of \(\eta_v=1\) conditioned on every other site of \(S\), with the fixed exterior understood. The lattice condition makes \(p_v\) increasing. If \(uv\in E(H[S])\), let \(p_0,p_1\) be its values when only \(\eta_u\) changes from zero to one. Equation (C1) gives

\[
p_1(1-p_0)\ge R p_0(1-p_1),\qquad
p_1-p_0\ge(R-1)p_0(1-p_1)\ge d.
\tag{C6}
\]

Fix an anchor \(i\in S\). The conditional laws with \(\eta_i=0\) and \(\eta_i=1\) have a monotone coupling. One elementary construction uses common-uniform heat-bath updates, starts the two chains in the all-zero and all-one states, fixes their anchors, and takes a stationary subsequential coupling. Positivity gives the correct unique marginal laws, and monotonicity preserves the ordering.

Choose a spanning tree of \(H[S]\), rooted at \(i\). Starting from that stationary monotone coupling, update each nonroot site exactly once, in an order with parents before children, using the same uniform variable in the two chains. Each heat-bath update preserves both conditional marginals. If the parent currently disagrees, (C6) and monotonicity in the other neighbors show that the two update probabilities differ by at least \(d\). Therefore that child becomes zero in the lower chain and one in the upper chain with conditional probability at least \(d\).

On the event that every update succeeds, previously updated vertices are never touched again, and the final lower and upper states are respectively all zero and all one on \(S\). Consequently the resulting coupling obeys

\[
\mathbb P(\eta^-|_S\equiv0,\ \eta^+|_S\equiv1)
\ge d^{m-1}.
\tag{C7}
\]

For every increasing real function \(F\) of the block,

\[
\Delta_iF:=
\mathbb E(F\mid\eta_i=1)-\mathbb E(F\mid\eta_i=0)
\ge d^{m-1}\,[F(\mathbf1)-F(\mathbf0)].
\tag{C8}
\]

The difference in the coupling is nonnegative everywhere, and equals the full oscillation on the event (C7). This proof uses allocation conditioning only.

For increasing \(F,K\), conditional FKG after fixing the anchor and the total-covariance formula give, with \(p=\mu(\eta_i=1)\),

\[
\begin{aligned}
\operatorname{Cov}(F,K)
&\ge p(1-p)\Delta_iF\,\Delta_iK\\
&\ge c_m\,[F(\mathbf1)-F(\mathbf0)]
             [K(\mathbf1)-K(\mathbf0)].
\end{aligned}
\tag{C9}
\]

Apply this to \(F=f\), \(K=-g\), retaining the fixed exterior. By (C3), the two oscillations are \(f(\mathbf1)\) and \(g(\mathbf0)\). They bound the respective conditional means of \(f,g\) from above. Thus

\[
\mathbb E(fg\mid\eta_{S^c})
\le(1-c_m)\mathbb E(f\mid\eta_{S^c})
                  \mathbb E(g\mid\eta_{S^c}).
\tag{C10}
\]

The first conditional mean is increasing in the exterior and the second is decreasing. The exterior marginal satisfies FKG, so averaging (C10) proves (C4).

### Preservation when a block is removed

The lattice condition survives marginalization. The specific lower odds bound in (C1) survives as well for every edge whose two endpoints remain. To see this, divide an unnormalized weight \(w\) by

\[
R^{\eta_u\eta_v}.
\tag{C11}
\]

Every elementary lattice square except the \((u,v)\) square is unchanged: the divided factor is constant or log-linear on that square. On the \((u,v)\) square, (C1) says that its remaining ratio is still at least one. The divided weight is therefore log-supermodular. After summing any set of coordinates avoiding \(u,v\), its marginal is log-supermodular; restoring (C11) proves (C1) for the marginal. This is the same exact marginal-closure argument established for the local odds bound in [the allocation deficit note](../msg/allocation-deficit.md).

The one-site interval also survives. A one-site conditional probability in a marginal law is a conditional average of the original full one-site conditional probabilities, and hence still belongs to \([\epsilon,1-\epsilon]\).

After applying (C10) to \(S_1\), set

\[
\mu_1=\mu|_{V\setminus S_1},\qquad
f_1=\mathbb E_\mu(f\mid\eta_{V\setminus S_1}),\qquad
g_1=\mathbb E_\mu(g\mid\eta_{V\setminus S_1}).
\tag{C12}
\]

The functions \(f_1,g_1\) remain nonnegative and respectively increasing and decreasing. Their zero conditions on every disjoint \(S_j\) remain exact, since averaging cannot change an identically zero integrand. The marginal \(\mu_1\) retains all needed odds and finite-energy bounds on \(H[S_j]\). Repeat (C10) on the remaining blocks, then apply FKG to the final marginal's increasing and decreasing conditional means. The tower property for their individual means proves (C5). No FK-edge-conditioned allocation law is used.

### Ordinary Ising specialization

Consider a finite free zero-field ferromagnetic Ising graph \(G=(V,E)\), with dimensionless couplings \(J_e\ge0\). For two independent replicas, write \(\eta_v=1\) when their spins agree. The allocation weight is

\[
\mu(A)\ \propto\ Z_{G[A],\,2J}\,Z_{G[A^c],\,2J}.
\tag{C13}
\]

Its lattice condition and conditional independent Ising colors are the established [allocation theorem](replica-localization.md), also used in [the ordinary opposite-color FK interface](../msg/bulk-frontier-update.md).

Put \(B=\max_v\sum_{e\ni v}J_e\). Adding one site to either color graph multiplies its partition function by
\(2\mathbb E\cosh(2\sum J_e\sigma)\), between \(2\) and \(2e^{2\sum J_e}\). The allocation's full conditional odds are therefore between \(e^{-2B}\) and \(e^{2B}\). A uniform choice is

\[
\epsilon=\frac1{1+e^{2B}}.
\tag{C14}
\]

For an edge \(uv\), remove that edge first. The allocation weight on the graph with the edge removed satisfies the lattice condition. Restoring the edge multiplies the \(11\) and \(00\) weights by
\(\cosh(2J_{uv})[1+\tanh(2J_{uv})G]\), with the respective induced-color ferromagnetic \(G\ge0\); the \(10\) and \(01\) weights are unchanged. Consequently

\[
\text{conditional odds ratio at }(u,v)\ge\cosh^2(2J_{uv}).
\tag{C15}
\]

If all selected block edges have \(J_e\ge J_*>0\), take \(R=\cosh^2(2J_*)\). For the homogeneous cubic model at \(\beta_c\), including finite free subgraphs,

\[
\epsilon_*=(1+e^{12\beta_c})^{-1},\qquad
d_*=\sinh^2(2\beta_c)\epsilon_*^2,\qquad
c_m^*=\epsilon_*(1-\epsilon_*)d_*^{\,2m-2}.
\tag{C16}
\]

### Four independent source legs

Let \(w_1,\ldots,w_4\) be nonnegative finitely supported weights. Define \(M_i=\sum_xw_i(x)\sigma_x\), \(C_{ij}=\mathbb E(M_iM_j)\), and the colored connection sums \(Q_{ij}^{\pm}\) exactly as in [the original interface](../msg/bulk-frontier-update.md). Conditional on the allocation, put

\[
\begin{aligned}
f(A)&=\mathbb E(Q_{12}^+\mid A)
=\sum_{x,y\in A}w_1(x)w_2(y)G_{G[A],\,2J}(x,y),\\
g(A)&=\mathbb E(Q_{34}^-\mid A)
=\sum_{z,w\in A^c}w_3(z)w_4(w)G_{G[A^c],\,2J}(z,w).
\end{aligned}
\tag{C17}
\]

Ferromagnetic domain monotonicity makes \(f\) increasing and \(g\) decreasing. The two FK colors are independent given \(A\), so

\[
\mathbb E(Q_{12}^+Q_{34}^-)=\mathbb E_\mu(fg),\qquad
\mathbb E_\mu f=C_{12}/2,\quad \mathbb E_\mu g=C_{34}/2.
\tag{C18}
\]

Call \(S\) a compulsory block for these pairs if it is disjoint from the four source supports and every graph path from \(\operatorname{supp}w_1\) to \(\operatorname{supp}w_2\), and every graph path from \(\operatorname{supp}w_3\) to \(\operatorname{supp}w_4\), intersects \(S\). If \(S\) is all empty, the plus induced graph has no first-pair connection; if it is all occupied, the minus induced graph has no second-pair connection. Thus (C3) holds, although neither connection is required to use any specified site of \(S\).

For pairwise disjoint compulsory blocks \(S_j\), each internally connected by edges with coupling at least \(J_*\), (C5) and the exact four-point interface give

\[
\boxed{
\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
\ge 1-\prod_{j=1}^k(1-c_{|S_j|})
\ge1-\exp\!\left(-\sum_{j=1}^k c_{|S_j|}\right).
}
\tag{C19}
\]

Here \(C_{12}C_{34}>0\). Every source coordinate remains independently summed. Arbitrary positive multiplicative normalizations of the four weights cancel from (C19), so fixed nonnegative smooth profiles and their usual lattice field weights require no algebraic modification.

The old required-endpoint contraction in [the allocation deficit note](../msg/allocation-deficit.md) assumes individual sites whose colors are forced by \(f\) and \(g\). Equation (C19) instead uses a topological constraint on complete connections; either connection may choose its site in each block. Connectivity of the block supplies the internal propagation needed to turn those two unspecified requirements into a strict factor. Without that internal interaction, \(\eta_a\) and \(1-\eta_b\) for independent distinct allocation bits have zero deficit despite satisfying the all-empty and all-occupied zero conditions on \(\{a,b\}\).

### Geometric scope

In a finite free cylinder \(W\times I\), with connected finite transverse graph \(W\), take both source pairs across \(k\) intervening transverse slices. Each slice is a compulsory connected block of size \(m=|W|\). Equation (C19) bounds the normalized deficit below by \(1-e^{-kc_m}\), and bounds the normalized joint opposite-color expectation above by \(e^{-kc_m}\). The estimate is uniform over nonnegative source profiles on the two sides.

For a three-dimensional box of macroscopic aspect ratio and lattice scale \(R\), the analogous coordinate-plane construction has \(m_R\asymp R^2\) and at most \(k_R=O(R)\) such intervening slices. Its explicit certificate obeys

\[
0\le1-(1-c_{m_R}^*)^{k_R}
\le k_Rc_{m_R}^*
=O\!\left(R e^{-cR^2}\right)\longrightarrow0
\tag{C20}
\]

for a constant \(c>0\) depending on \(\beta_c\) and the transverse aspect ratio. Nested lattice surfaces that separate fixed macroscopic source regions have the same deterioration when their areas are of order \(R^2\). Multiplying many such microscopic strict factors does not overcome this area cost. Equation (C20) concerns this certificate, not an upper bound on the actual bulk deficit.

At fixed mesh, the finite theorem passes to the critical free state whenever the chosen finite cutsets remain compulsory in the full lattice, for example separating shells with the required source placement. If a cutset depends on the outer finite-volume boundary, this argument supplies no nonvanishing exhaustion-uniform factor. No claim about a nonlocal FK scaling limit is needed: the left side of (C19) has the original finite spin-polynomial expression.

### Size obstruction

Exponential size deterioration is unavoidable for a universal contraction assuming only the two zero constraints (C3), even in the actual allocation law. For any block \(S\) of size \(m\), take

\[
f_S=1-\mathbf1_{\{\eta|_S\equiv0\}},\qquad
g_S=1-\mathbf1_{\{\eta|_S\equiv1\}},
\qquad
p_a=\mu(\eta|_S\equiv a).
\]

These are nonnegative, respectively increasing and decreasing, and satisfy (C3). Their exact normalized deficit is

\[
1-\frac{\mathbb E(f_Sg_S)}{\mathbb E f_S\,\mathbb E g_S}
=\frac{p_0p_1}{(1-p_0)(1-p_1)}
\le
\left[\frac{(1-\epsilon)^m}{1-(1-\epsilon)^m}\right]^2.
\tag{C21}
\]

The last bound follows by revealing the block sites successively: every partial one-site conditional probability remains in \([\epsilon,1-\epsilon]\), so \(p_0,p_1\le(1-\epsilon)^m\). For fixed \(\epsilon>0\), (C21) is exponentially small in \(m\). Thus finite energy, strict lattice attraction on a connected block, and the mandatory-hit zero conditions cannot by themselves yield a size-independent or polynomial universal coefficient in (C4). This does not establish sharpness of \(c_m\), or an exponential obstruction for the narrower connection functions (C17); additional connection geometry could improve their bound.

## Independent collision obstruction

Equations (O1)–(O15), including (O7a), concern the same ordinary opposite-color interface. On homogeneous free Ising paths, the normalized deficit is exponentially smaller than the collision probability of independently sampled, source-conditioned colored clusters. Four independently weighted ordered source regions retain the discrepancy. The calculation also distinguishes the exact conditional reveal certificate from repeated unconditional pivot information.

### Physical path coupling

Let \(P\) be a finite integer path with free boundary, zero field, and homogeneous coupling \(0<\beta<\infty\). Write

\[
t=\tanh\beta,\qquad
G(a,b)=t^{|a-b|}.
\tag{O1}
\]

For two independent Ising configurations \(\sigma,\widetilde\sigma\), let \(\eta_v=\mathbf1_{\{\sigma_v=\widetilde\sigma_v\}}\). Conditional on \(\eta\), the plus and minus colors are independent free Ising models on their respective induced vertex sets, at coupling \(2\beta\). Their Edwards–Sokal configurations are denoted \(\omega^+,\omega^-\), and

\[
A_{ab}^{\pm}
=\mathbf1_{\{a,b\text{ are in color }\pm,\ a\leftrightarrow b
\text{ in }\omega^\pm\}},
\qquad
\mathbb E A_{ab}^{\pm}=\tfrac12G(a,b).
\tag{O2}
\]

The allocation and conditional color structure are the free-boundary case of [Alcalde López–Heeney–Lis, Definition 2.19 and Proposition 3.1](https://arxiv.org/html/2602.05886v1). Only that finite coupling is used below; neither association of the union nor a continuum assertion is imported.

For completeness, on a path the overlap signs \(2\eta_v-1=\sigma_v\widetilde\sigma_v\) form a stationary two-state Markov chain with edge correlation \(t^2\). Indeed the edge increments of each free Ising chain are independent, and the product increments have mean \(t^2\). If \(a<b\), conditional FK independence on the induced path gives

\[
\mathbb E[A_{ab}^+\mid\eta]
=\left(\frac{2t}{1+t^2}\right)^{b-a}
\mathbf1_{\{\eta_a=\cdots=\eta_b=1\}},
\tag{O3}
\]

with the analogous all-zero formula for minus. Averaging (O3) proves (O2), including its factor \(1/2\).

### Exact intersection mismatch

Take \(x<y<z<w\), and set \(d=z-y\). The path moment formula gives

\[
\begin{aligned}
U_4(x,y,z,w)
&=-2G(x,z)G(y,w),\\
\delta_d
&:=\frac{-U_4(x,y,z,w)}{2G(x,y)G(z,w)}
=t^{2d}.
\end{aligned}
\tag{O4}
\]

The four-spin moment is \(G(x,y)G(z,w)\), while the two crossed Wick products are equal, proving the first line directly.

Now sample a plus colored configuration from its marginal law conditioned on \(A_{xy}^+=1\), and independently sample a minus colored configuration from its marginal law conditioned on \(A_{zw}^-=1\). These are independent copies of the two conditioned marginals, not the two colors in their original joint law. Let \(C_+\) and \(C_-\) be the respective source clusters.

Let \(R\) be the right extension of \(C_+\) past \(y\), and \(L\) the left extension of \(C_-\) past \(z\). For every needed \(0\le r\le d\),

\[
\mathbb P(R\ge r\mid A_{xy}^+=1)
=\frac{\mathbb P(A_{x,y+r}^+=1)}{\mathbb P(A_{xy}^+=1)}
=t^r,
\qquad
\mathbb P(L\ge r\mid A_{zw}^-=1)=t^r.
\tag{O5}
\]

Here connection from \(x\) to \(y+r\) implies connection from \(x\) to \(y\), because the graph is a path. The two extension variables are independent. Their clusters intersect exactly when \(R+L\ge d\). Thus the entire intersection probability, rather than just the probability of meeting at a fixed vertex, is

\[
\begin{aligned}
J_d
&:=\mathbb P(C_+\cap C_-\ne\varnothing)\\
&=\mathbb P(R\ge d)
+\sum_{r=0}^{d-1}\mathbb P(R=r)\mathbb P(L\ge d-r)\\
&=t^d[1+d(1-t)].
\end{aligned}
\tag{O6}
\]

Finite endpoints beyond \(x,w\) do not change this calculation: all extension thresholds in (O5) lie between the two source intervals. Consequently

\[
\boxed{\frac{\delta_d}{J_d}
=\frac{t^d}{1+d(1-t)}\longrightarrow0.}
\tag{O7}
\]

For any fixed \(v\in[y,z]\), the independent probability that both source clusters contain \(v\) is \(t^{v-y}t^{z-v}=t^d\). Even this smaller event cannot uniformly lower-bound \(\delta_d\) with a positive constant.

Squaring the full intersection probability does not give such a bound either:

\[
\boxed{\frac{\delta_d}{J_d^2}
=\frac1{[1+d(1-t)]^2}\longrightarrow0.}
\tag{O7a}
\]

For collision at one fixed middle vertex, the square of its probability is exactly \(\delta_d\). Passing to the union over possible meeting vertices introduces the gap-dependent factor in (O6), which still matters after squaring.

The original joint colors have disjoint vertex sets. Formula (O6) concerns the tempting replacement by independent conditioned marginals, for which collision becomes possible. It does not give a switching identity between this collision and the original deficit.

### Four independently weighted legs

Choose nonnegative nonzero weights \(w_1,w_2,w_3,w_4\) with ordered disjoint supports,

\[
\max\operatorname{supp}w_i<\min\operatorname{supp}w_{i+1}.
\]

Set \(M_i=\sum_aw_i(a)\sigma_a\), \(C_{ij}=\mathbb E(M_iM_j)\), and define the two independent endpoint-pair laws

\[
\nu_{12}(x,y)=\frac{w_1(x)w_2(y)G(x,y)}{C_{12}},
\qquad
\nu_{34}(z,w)=\frac{w_3(z)w_4(w)G(z,w)}{C_{34}}.
\tag{O8}
\]

These are exactly the endpoint laws obtained by weighting the marked plus and minus connection events in (O2). After selecting each pair, condition its colored configuration on the corresponding connection as above. Write \(D=z-y\), and \(d_{\min}=\min\operatorname{supp}w_3-\max\operatorname{supp}w_2>0\). Independent summation of (O4) and (O6) gives

\[
\begin{aligned}
\delta_w
&:=\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
=\mathbb E_{\nu_{12}\otimes\nu_{34}}t^{2D},\\
J_w
&:=\mathbb P(C_+\cap C_-\ne\varnothing)
=\mathbb E_{\nu_{12}\otimes\nu_{34}}
\big[t^D(1+(1-t)D)\big].
\end{aligned}
\tag{O9}
\]

Since \(t^d/[1+(1-t)d]\) decreases with \(d\),

\[
\boxed{0<\frac{\delta_w}{J_w}
\le\frac{t^{d_{\min}}}{1+(1-t)d_{\min}}.}
\tag{O10}
\]

No source coordinate is identified with another or with a pivot. Arbitrary multiplicative normalizations of the four weights cancel from this ratio. In particular, fixed nonnegative smooth profiles in four ordered disjoint intervals, discretized with any common mesh \(a\downarrow0\), have \(d_{\min}\ge c/a\) and an exponentially vanishing ratio in (O10). This is a one-dimensional finite-path family; it makes no statement about the desired three-dimensional smooth scaling limit.

### Redundant pivot information

For every vertex \(v\) between \(\operatorname{supp}w_2\) and \(\operatorname{supp}w_3\), including their nearest endpoints, put \(g_i(v)=\mathbb E(M_i\sigma_v)\). Ordered path distances imply

\[
\prod_{i=1}^4g_i(v)
=C_{12}C_{34}\delta_w
=-\tfrac12\kappa(M_1,M_2,M_3,M_4),
\tag{O11}
\]

independently of \(v\). Therefore an unrestricted sum of this star over \(N\) such pivots equals \(N/2\) times the exact negative cumulant. A positive graph-uniform coefficient multiplying that sum is impossible.

This redundancy is visible in the actual allocation law. For single source sites let

\[
f(\eta)=\mathbb E[A_{xy}^+\mid\eta],\qquad
h(\eta)=-\mathbb E[A_{zw}^-\mid\eta].
\]

Both are increasing. Direct replica expansion, or the Markov formula (O3), gives

\[
\operatorname{Cov}(f,\eta_v)=\tfrac14G(x,v)G(y,v),\qquad
\operatorname{Cov}(h,\eta_v)=\tfrac14G(z,v)G(w,v).
\tag{O12}
\]

For \(y\le v\le z\), conditioning on \(\eta_v\) separates the left and right allocation chains. Thus

\[
\operatorname{Cov}(f,h\mid\eta_v)=0,\qquad
\operatorname{Cov}(f,h)
=4\operatorname{Cov}(f,\eta_v)\operatorname{Cov}(h,\eta_v)
=-\tfrac18U_4.
\tag{O13}
\]

Every middle pivot already accounts for the same entire covariance. Revealing one such separator first leaves zero residual cross-covariance; adding the unconditional one-site contributions repeats its information. The identities extend to the weighted conditional connection functions by independently summing the source pairs.

Nor does bounded overlap susceptibility repair that addition. On every finite path,

\[
\chi_\eta:=\max_u\sum_v\operatorname{Cov}(\eta_u,\eta_v)
\le\frac14\frac{1+t^2}{1-t^2}.
\tag{O14}
\]

The ratio of \(\sum_{v\in B}\operatorname{Cov}(f,\eta_v)\operatorname{Cov}(h,\eta_v)\) to \(\operatorname{Cov}(f,h)\) is exactly \(|B|/4\) for any middle pivot set \(B\). Hence a universal lower bound by a positive constant times this influence sum divided by \(\chi_\eta\) also fails, although \(\chi_\eta\) stays bounded and all quantities come from the physical Ising allocation.

### Sparse pivot qualification

The repeated-profile theorem in [allocation-collective-lower.md](allocation-collective-lower.md) assumes

\[
s_B=\max_{u\in B}\sum_{v\in B\setminus\{u\}}G(u,v)\le\tfrac12,
\qquad
\eta_B=\sum_{\{u,v\}\subset B}G(u,v)^2\le\tfrac1{64}.
\]

These hypotheses alone do not give the formal four-distinct-profile extension
\(-\kappa(M_1,M_2,M_3,M_4)\ge\sum_{v\in B}\prod_i g_i(v)\).
Indeed choose \(N\) middle pivots spaced by an integer \(\ell\) satisfying \(t^{2\ell}\le(128N)^{-1}\), and choose the middle source gap long enough to contain them strictly. Then

\[
s_B\le\frac{2t^\ell}{1-t^\ell}<\tfrac12,\qquad
\eta_B\le\frac{Nt^{2\ell}}{1-t^{2\ell}}
\le\frac{N}{128N-1}<\tfrac1{64}.
\tag{O15}
\]

Nevertheless (O11) makes the proposed right side exactly \(N/2\) times its left side, contradicting it for \(N>2\). The same argument excludes any fixed positive coefficient in that proposed extension as \(N\to\infty\).

This does not contradict the existing theorem for one repeated nonnegative profile: its fourth cumulant also includes source tuples lying in the same or neighboring groups. A coefficientwise extraction of the four separated groups from that nonlinear inequality is unjustified. The present calculation preserves four distinct legs throughout.

### Scope

The result rejects independent marginal colored-FK collision as a graph-uniform lower certificate for the normalized opposite-color deficit, and rejects the stated additive unconditional-pivot replacements. It does not reject the exact conditional Doob certificate, a coupling retaining the original opposite-color dependence, a current switching formula, or a new estimate exploiting full three-dimensional critical geometry. The primary coupling was checked directly; the path argument itself uses only finite Ising and Markov calculations.

The [source-conditioned color obstruction](../msg/source-conditioned-color-obstruction.md) shows that conditioning on the original plus source connection can destroy allocation FKG and reverse opposite-color association for actual pair-connection events. Its examples are finite induced cubic graphs at unchanged uniform coupling, including \(\beta_c\), with exact source normalizers and an extension retaining four independent source sums. Thus the block theorem cannot automatically be applied after this source tilt; the permitted complete exploration histories remain a distinct conditional law. No failure in the full infinite critical state is asserted.

The [admissible transcript budget](admissible-transcript-budget.md) shows that a subexponential weighted family of complete certified records captures a vanishing fraction of the actual four-profile deficit. Its estimates hold in a sufficiently large free-box tail at each fixed source scale and control selected-contribution limsups before the mesh limit. Implicit aggregation over exponentially many histories remains open; this is not a general algorithm no-go.

## Source and review

The positive theorem is recorded in [connected-cutset-contraction.md](../msg/connected-cutset-contraction.md), equations (1)–(21), with a completed [independent nonauthor review](../msg/connected-cutset-contraction-review.md). The obstruction is recorded in [colored-fk-collision-obstruction.md](../msg/colored-fk-collision-obstruction.md), equations (1)–(15) and (7a), with its own completed [independent nonauthor review](../msg/colored-fk-collision-obstruction-review.md). The research lead also reconstructed both complete sources and their reviews. This combined note preserves both proofs and adds no mathematical claim.

Separate nonauthor actual-file audits passed the complete [C-part correspondence](../msg/connected-cutset-contraction-review.md#canonical-correspondence) and [O-part correspondence](../msg/colored-fk-collision-obstruction-review.md#canonical-correspondence), together with the shared presentation and the exact single pointer paragraph in [smooth-bulk-allocation.md](smooth-bulk-allocation.md). Both audits retain the compulsory-for-both-pairs hypothesis, the full four-source sums, and the distinct limits of the positive theorem and the obstructions.
