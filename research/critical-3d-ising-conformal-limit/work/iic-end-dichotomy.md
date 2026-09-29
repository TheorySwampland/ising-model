# End dichotomy for original current IICs

Under the two-point hypothesis below, exactly one of two alternatives holds for the exact critical nearest-neighbor free Ising model on \(\mathbb Z^3\): every pair of original current IICs coalesces in its union, or every pair has two total ends almost surely. In the second alternative, the common-root union has a unique two-ended infinite component, and adjacent-root avoidance has positive probability. This deduction does not select the three-dimensional alternative.

Assume

\[
c_0(1+|z|)^{-p}\le G(z)\le C_0(1+|z|)^{-p},
\qquad 1<p\le\frac32,
\tag{H}
\]

where \(G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}\). Write \(K=\beta_c\), \(q=p-1>0\), and \(\mu_u=P^{u\infty}\) for the original current IIC. Let \(\mu_{u,v}=\mu_u\otimes\mu_v\), write \(N=n+m\), and set

\[
\theta(u,v)=\mu_{u,v}(u\not\leftrightarrow v\text{ in }N).
\]

The connectivity is in the entire union of two original currents. No extra sourceless current is included in that union. Finite free-volume limits precede the source-partner limits.

The primary inputs are the backbone chain rule, IIC construction, and the three conclusions of [Panis, Theorem 2.5, arXiv:2406.15243v2](https://arxiv.org/abs/2406.15243v2), available in the [archived source](../input/arxiv/2406.15243v2/source/SusceptibilityV1.tex). The all-measurable Palm identity is proved in [the original-IIC mass note](original-iic-mass.md). No cumulant-monotonicity theorem is used, and no novelty claim is made.

## Common-domain switching

Let \(D_1,D_2\) be two edge domains in a finite graph, and let \(D=D_1\cap D_2\). Write \(C_D(z,w)\) for the event that \(z\) connects to \(w\) using edges of \(D\) in \(n+m\). Restricted-path switching gives

\[
Z_{D_1}^{\emptyset}Z_{D_2}^{\emptyset}
 P_{D_1,D_2}^{\emptyset,\emptyset}(C_D)
=
Z_{D_1}^{zw}Z_{D_2}^{zw}
 P_{D_1,D_2}^{zw,zw}(C_D).
\]

The switched connection indicator is retained. After fixing the total integer current, color its labeled edge copies and flip colors along a chosen \(z\)-to-\(w\) path using only common-domain copies. This bijection toggles both source sets and keeps both assignments legal. Therefore

\[
P_{D_1,D_2}^{\emptyset,\emptyset}(C_D(z,w))
\le G_{D_1}(z,w)G_{D_2}(z,w)
\le G(z-w)^2.
\tag{1}
\]

No such formula is asserted for unrestricted connectivity on \(D_1\cup D_2\). The last inequality is GKS for spin correlations, not stochastic monotonicity of current support.

## Backbone trace limit

For a current with sources \(\{u,x\}\), use the deterministic odd-edge backbone \(\Gamma_{u,x}\); its explored set \(\overline\Gamma_{u,x}\) also includes the explored even edges. Conditional on the entire backbone, the unexplored current on \(E\setminus\overline\Gamma_{u,x}\) is sourceless. Every explored edge has an endpoint on the backbone.

An IIC current supports the corresponding infinite greedy odd-edge backbone \(\Gamma_u\). At every finite stage, source parity supplies an unused odd edge at its endpoint. The path is edge self-avoiding, so local finiteness forces it eventually to leave every finite set. Its prefix stopped on first exit from a fixed box depends on finitely many current counts, hence converges under the local IIC limit.

Full traces inside a fixed box require control of later returns. For fixed \(r\) and \(M\gg r\), the backbone chain rule and (H) give

\[
\limsup_{|x|\to\infty}P^{ux}
\bigl(\Gamma_{u,x}\text{ exits }\Lambda_M
       \text{ and later returns to }\Lambda_r\bigr)
\le C_r M^{-2q}.
\tag{2}
\]

Indeed, sum the ordered backbone visits \(a\in\partial\Lambda_M\), \(b\in\partial\Lambda_r\). Their probability is bounded by

\[
\frac{G(u-a)G(a-b)G(b-x)}{G(u-x)}.
\]

The final ratio tends uniformly to one over the fixed inner boundary, while the outer sum has order \(M^{2-2p}\). The same bound holds for the infinite backbone by first restricting the return to a finite exploration prefix and then increasing that prefix.

Except on an event bounded by (2), exploration stopped on first exit from \(\Lambda_M\) determines the full backbone trace and explored set inside \(\Lambda_r\). If edges incident to the box are included, use the trace in \(\Lambda_{r+1}\). Sending \(M\to\infty\) proves joint local convergence of the current and its full backbone/explored trace. A union bound gives the statement for a pair of currents.

At the preceding fixed-source free-volume limit, the backbone terminates at its partner almost surely. This follows from fixed-source nonpercolation, obtained by the finite-path parity coupling in [the IIC thermal-response note](iic-thermal-response.md). Thus the order of limits does not assume unproved global backbone convergence.

## Capture by a backbone tail

First take two finite-source currents and condition on both backbones \(\Gamma_1,\Gamma_2\). Their unexplored currents are independent sourceless currents on \(D_i=E\setminus\overline\Gamma_i\). Let \(B\) be the union of the two backbone vertex sets. Every edge with both endpoints outside \(B\) lies in \(D_1\cap D_2\). Equation (1) and a boundary union bound give, for fixed \(z\),

\[
P\bigl(z\leftrightarrow\partial\Lambda_R
        \text{ in }N[V\setminus B]\bigr)
\le\sum_{w\in\partial\Lambda_R}G(z-w)^2
\le C_z R^{-2q}.
\tag{3}
\]

Paths are stopped at their first boundary hit, so this event depends only on the current and backbone traces in that box. The joint local convergence above passes (3) to the IIC pair. Sending \(R\to\infty\) and taking a countable union over \(z\) proves that the union restricted off both backbones has no infinite component.

Let \(F\) be any finite vertex set. An infinite component \(Q\) of \(N\setminus F\) cannot meet only finitely many backbone vertices: deleting those additional finitely many vertices from \(Q\) leaves an infinite component by local finiteness, contradicting (3). Hence \(Q\) contains infinitely many vertices of at least one backbone. After its last visit to \(F\), each backbone has a connected infinite tail outside \(F\). Infinitely many hits force \(Q\) to contain that tail. There are only two tails, so there are at most two infinite components outside every finite \(F\).

For a common root, both tails already belong to the same infinite component. Any other infinite component would have to contain one of those tails, which is impossible. The common-root union consequently has a unique infinite component with at most two ends. For arbitrary roots there may be one or two infinite components, but their total end count is at most two.

The one-backbone version also proves that a single original IIC has a unique infinite component and it is one-ended. Its off-backbone sourceless remainder is bounded by adjoining an independent sourceless current solely for an upper bound. One-endedness is proved by tail capture, rather than inferred from a larger graph by subgraph inclusion.

## Tail law

Panis's first mixing conclusion gives tail triviality of the IIC pair without translation invariance. Fix a cylinder event \(E\). Pass source partners to infinity in the mixing bound for an outer cylinder event, then approximate every event of the outer sigma-field in probability by such cylinders. Uniformity over outer events preserves the bound. A tail event \(T\) belongs to every outer sigma-field, so the error can be made arbitrarily small. It follows that \(T\) is independent of every cylinder event, and hence of itself: \(\mu_{u,v}(T)\in\{0,1\}\).

The third conclusion of the same theorem compares different inner roots with the same distant partners. The same approximation proves

\[
\mu_{u,v}(T)=\mu_{u',v'}(T)
\qquad\text{for every tail event }T.
\tag{4}
\]

This is a source-comparison statement; it is not stationarity of a rooted IIC law.

Let \(J_R\) count the infinite components of \(N\setminus\Lambda_R\). This count is nondecreasing, and \(J=\lim_RJ_R\) is the total number of ends. Tail capture gives \(J\in\{1,2\}\). The total end count is invariant under any finite edge modification and is a tail variable. Thus it equals a deterministic \(k\in\{1,2\}\), the same for every root pair by (4). If \(k=1\), both infinite rooted currents belong to the same union component, so \(\theta(u,v)=0\) for all roots.

## Avoidance gives two ends

For \(e=\{u,w\}\), the reviewed Palm identity is

\[
\mathbb E^{u\infty}[n_eF(n-\mathbf1_e)]
=K\mathbb E^{w\infty}[F(n)]
\tag{5}
\]

for every bounded measurable \(F\), with a zero integrand when \(n_e=0\). Its common-root specialization is

\[
K\theta(w,u)
=P^{u\infty,u\infty}
 \bigl(n_e=1,m_e=0,
       w\not\leftrightarrow u\text{ in }N-\mathbf1_e\bigr).
\tag{6}
\]

Both components separated by the edge on the right are infinite. The second current keeps \(u\) connected to infinity, and under the Palm deletion measure the first has IIC root \(w\). Therefore positive adjacent-root avoidance implies a positive-probability two-ended common-root union. Tail triviality forces \(k=2\).

## Two ends give avoidance

Suppose the common-root union has two ends with positive probability, and denote its unique infinite component by \(C\). Its two backbone tails lie in different ends; otherwise one end would contain neither tail, contrary to capture. Each constituent current has a unique one-ended infinite root component.

Choose a finite inclusion-minimal edge cut \(F\) of \(C\) separating those two tails. Then \(C\setminus F\) has exactly two connected components \(A,B\), both infinite. Any third component would make an incident cut edge dispensable. Label \(B\) as the side containing the root \(u\). Exchange the current colors if necessary so that the first current has its infinite tail in \(A\), the second in \(B\).

The total \(n\)-count across \(F\) is odd. To see this, take the \(n\)-components in \(B\) incident to \(F\), including the component of \(u\). There are finitely many such components, and each is finite because the first current is one-ended with its tail in \(A\). Their union is a finite set containing the unique finite source \(u\), so the parity identity gives an odd crossing count. The \(m\)-components in \(A\) incident to \(F\) are likewise finitely many finite components but contain no finite source. Hence the total \(m\)-count across \(F\) is even.

Fix \(e=\{a,b\}\in F\), with \(a\in A,b\in B\). Set \(n_e=1,m_e=0\) and all other cut counts to zero. For each color, the parity defect now has even cardinality separately in \(A\) and \(B\), because that color's total cut parity was preserved. Pair the defects inside each side and add one current unit along a finite path for each pair. These paths exist because the sides are connected in the original union \(C\setminus F\). Multiplicities handle overlapping paths.

The additions preserve every original union edge inside either side and create no support outside the original sides. Thus \(A,B\) remain connected and infinite, while \(e\) becomes their sole crossing edge, carrying a single unit of the first current. Every source parity has been repaired.

This finite modification has positive probability under the IIC law. The cuts, chosen edge, repair paths, and old counts on their finite union range over countably many possibilities, so they can be fixed on a positive-probability subevent. Conditional on all outside counts, the IIC finite-edge resampling specification assigns positive Gibbs weight to every finite count assignment with the required boundary parity. That specification passes from finite-source measures by local resampling identities and a monotone-class argument. The modified assignment has the same parity, so its image has positive probability. This supplies positivity, not a uniform constant as cut size varies.

To move the bridge to the root, choose a finite simple union path \(\gamma\subset B\) from \(u\) to \(b\), fixed by another countable selection on a positive subevent. Add one unit along \(\gamma\) to both currents. The union support in \(B\) is unchanged and the bridge survives. Iterating (5) gives

\[
\mathbb E^{b\infty,b\infty}
 \left[\prod_{f\in\gamma}(n_fm_f)
 F(n-\mathbf1_\gamma,m-\mathbf1_\gamma)\right]
=K^{2|\gamma|}\mathbb E^{u\infty,u\infty}[F(n,m)]
\tag{7}
\]

for nonnegative measurable \(F\), with the integrand defined as zero if a required count vanishes. Apply this to the positive bridge subevent. Its image after addition has positive probability under the common-root-\(b\) law. Equation (6) at root \(b\) then yields \(\theta(a,b)>0\). Translation and lattice rotation symmetry identify this with the nearest-neighbor avoidance probability.

Consequently,

\[
\boxed{
\begin{array}{ll}
k=1:&\theta(u,v)=0\text{ for every root pair};\\[2pt]
k=2:&\theta(0,e_1)>0,\quad J=2\text{ almost surely}.
\end{array}}
\tag{8}
\]

Both alternatives have the same deterministic total end count for every root pair. In the second, the common-root union has a unique two-ended infinite component almost surely. No argument here determines the three-dimensional choice.

## Interpretation and countercheck

In the two-end alternative, the two original infinite root components have finite intersection almost surely. After deleting a finite separator of the union ends, each one-ended original component has only finitely many vertices outside its unique infinite remaining component. An infinite intersection would join their distinct tails outside that separator. Expected intersection size may nevertheless be infinite. Finite original intersection alone does not imply two ends, because connections through other finite current components can still join the tails.

The subsequent [mass-transport argument](iic-mass-transport.md) strengthens the two-end structure: separating bridges form a doubly infinite chain of finite blocks, with finite mean volume under an endpoint-weighted law. It also proves \(\mathbb E[|C_n\cap C_m|/|S(0)|]\le2\cosh\beta_c-1\). The root-volume division is essential to the proved estimate; it supplies no unweighted expected intersection bound or choice of end alternative.

The proof also works whenever the corresponding surface sum of \(G^2\) and backbone return bound vanish and Panis mixing holds. These inputs hold in \(d>4\), where Panis's positive avoidance theorem selects the two-end alternative for this common-root sourced IIC law. Thus the argument passes the high-dimensional countercheck.

[Hansen–Klausen, arXiv:2607.07616v1, Theorem 1.1](https://arxiv.org/abs/2607.07616v1) concerns ordinary sourceless double currents. Its proof uses uniform even-subgraph flow parity; see Lemma 2.4 and the proof of the theorem in the [archived source](../input/arxiv/2607.07616v1/source/main3.tex). It does not establish one-endedness for the sourced IIC pair.

The precise obstruction is visible in finite volume. Given a total integer current \(N=n+m\), label its edge copies and color them red or blue. Conditional on \(N\), assignments are uniform subject to the red source set \(S\). For every edge with \(N_e\ge1\), the sum of \(\binom{N_e}{j}\) over either parity of \(j\) is \(2^{N_e-1}\). Hence the red parity graph is uniform on the affine set of support subgraphs with source set \(S\), rather than on the even subgraphs when \(S\ne\emptyset\).

For two sources \(S=\{u,x\}\), take a cycle consisting of two internally disjoint \(u\)-to-\(x\) paths and an inner box containing \(u\) but not \(x\). The two affine subgraphs are the two paths; their channel-flow vectors are \((1,0)\) and \((0,1)\), equally likely. The even subgraphs instead are the empty graph and the full cycle, with vectors \((0,0)\) and \((1,1)\). Thus exchanging path colors cannot create a both-even sector in the sourced setting. This is an exact finite conditional-coloring countercheck. No unique conditional uniform-subgraph law on an entire infinite IIC support is asserted.

## Verification

The local-projection helper and the drafting agent independently reconstructed the common-domain switching and backbone-capture argument. The helper derived the cut-and-repair converse; the drafting agent and the current-mixing helper independently checked it. Both then passed the complete written proof, including backbone trace convergence, root-independent tail laws, finite resampling, Palm transport, and finite original intersection. The research coordinator separately completed a full written review and passed the minimal-cut repair, finite IIC resampling, tail count, and source Palm transport. The ordinary sourceless theorem was checked directly against its primary statement and proof. Existing research notes were left unchanged.
