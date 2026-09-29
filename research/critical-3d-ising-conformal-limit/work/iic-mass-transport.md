# Mass transport for the common-root original IIC union

The union of two original current IICs with a common root admits an exact support-preserving reroot identity. Its infinite component therefore satisfies mass transport, although the rooted current law is not spatially stationary. Under the two-point hypothesis below, the two-end alternative has infinitely many separating bridges toward both ends. Removing these bridges gives finite blocks with an explicitly finite mean under an endpoint-weighted law. A further estimate controls original intersection mass after division by the root block's volume. These conclusions do not select the three-dimensional end alternative or imply finiteness of the critical spin bubble.

Assume, for the prescribed critical free nearest-neighbor model on \(\mathbb Z^3\),

\[
c(1+|z|)^{-p}\le G(z)\le C(1+|z|)^{-p},
\qquad 1<p\le\frac32.
\tag{H}
\]

Write \(K=\beta_c\), \(\mu_{u,u}=P^{u\infty}\otimes P^{u\infty}\), and let \(W=\operatorname{supp}(n+m)\). These are two original currents; no sourceless current is added. The [end dichotomy](iic-end-dichotomy.md) proves that \(W\) has a unique infinite component \(C\), containing \(u\), with a deterministic number of ends equal to one or two. It also establishes IIC tail triviality and the constituent currents' unique one-ended infinite root components. Its inputs are the backbone and mixing results of [Panis, arXiv:2406.15243v2](https://arxiv.org/abs/2406.15243v2), available in the [archived source](../input/arxiv/2406.15243v2/source/SusceptibilityV1.tex).

The local count specification and all-measurable Palm identity used below are proved in the [original-IIC mass note](original-iic-mass.md). They pass from finite free volumes to the IIC through local identities; equality of the resulting finite measures extends from cylinders to all measurable events. This avoids passing a global connectivity probability through local weak convergence.

## Support-preserving reroot identity

Fix a nearest-neighbor edge \(e=\{u,w\}\). Applying the one-current Palm identity twice gives

\[
\mathbb E_{\mu_{u,u}}
 \left[n_em_e F(n-\mathbf1_e,m-\mathbf1_e)\right]
=K^2\mathbb E_{\mu_{w,w}}[F(n,m)].
\tag{1}
\]

The integrand is zero if either count vanishes. For a bounded measurable function \(f\) of the whole support, use

\[
F(n,m)=1_{\{n_e+m_e>0\}}f(\operatorname{supp}(n+m)).
\]

On the left of (1), the support is unchanged precisely on the retained event \(n_e+m_e>2\). Define

\[
D_e=n_em_e1_{\{n_e+m_e>2\}}.
\]

Conditional on all other counts, each edge count has Poisson weight \(K^j/j!\), restricted to its required parity. The two currents remain independent in this conditional specification. Conditioning additionally on whether \(e\in W\) gives

\[
\mathbb E[D_e\mid W]=K^2 1_{\{e\in W\}}.
\tag{2}
\]

Here is the complete one-edge calculation. For odd/even parities the normalizer is \(\sinh K\cosh K\), and the weighted numerator is \(K^2\cosh K\sinh K\); the restriction in \(D_e\) deletes no positive contribution. For odd/odd parities the normalizer is \(\sinh^2K\); deleting the pair \((1,1)\) changes the weighted numerator from \(K^2\cosh^2K\) to \(K^2(\cosh^2K-1)=K^2\sinh^2K\). For even/even parities, conditional on the edge being occupied, the normalizer is \(\cosh^2K-1=\sinh^2K\), and the weighted numerator is \(K^2\sinh^2K\). An unoccupied edge contributes zero. These calculations first give (2) conditional on all other counts and the support of this edge, then give the displayed statement by conditioning down to \(W\).

Equations (1)–(2) imply the identity of restricted support laws

\[
\boxed{
\mathbb E_{\mu_{u,u}}[1_{\{e\in W\}}f(W)]
=\mathbb E_{\mu_{w,w}}[1_{\{e\in W\}}f(W)].}
\tag{3}
\]

For any fixed finite path from \(u\) to \(v\), iterate (3), including the event that the entire path is open in every test function. Enumerate all finite simple paths and partition \(\{u\leftrightarrow v\}\) by the first open path in this enumeration. These disjoint events depend only on \(W\), so summing the identities proves

\[
\mathbb E_{\mu_{u,u}}[1_{\{u\leftrightarrow v\}}f(W)]
=\mathbb E_{\mu_{v,v}}[1_{\{u\leftrightarrow v\}}f(W)].
\tag{4}
\]

Let \(F(W,u,v)\ge0\) be measurable and covariant under simultaneous lattice translations. Under \(\mu_{0,0}\), connection to the root is membership in \(C\). Translation covariance of the root-indexed IIC laws and (4), followed by Tonelli, give

\[
\boxed{
\mathbb E_{\mu_{0,0}}\sum_{v\in C}F(W,0,v)
=\mathbb E_{\mu_{0,0}}\sum_{v\in C}F(W,v,0).}
\tag{5}
\]

Thus the embedded rooted support component obeys mass transport. The proof does not assert reroot invariance of the two colored integer currents: the Palm moves change their counts. Keeping only the support in (3) is essential.

## Separating bridge structure

Suppose the two-end alternative holds. Put

\[
\theta=P^{0\infty,e_1\infty}
 (0\not\leftrightarrow e_1\text{ in the entire union})>0.
\]

Call an edge of \(C\) a separating bridge if deleting it gives two infinite components. Write \(\mathcal B\) for their set and \(d_{\mathcal B}(v)\) for the number incident to a vertex \(v\).

For a fixed edge \(e\) incident to the root, the two constituents' infinite tails lie on opposite sides whenever \(e\in\mathcal B\). Suppose the first tail lies across the bridge from the root. The first current's component on the root side after deletion is finite: otherwise that constituent would have two ends. Its finite parity sum gives an odd \(n_e\). The second current's component at the opposite endpoint after deletion is finite and contains no source, giving an even \(m_e\), including zero. The two parity possibilities are therefore odd/even and even/odd, exchanged by color symmetry.

In the odd/even sector, the probability of \((n_e,m_e)=(1,0)\), conditional on the remaining counts and the support, is \(K/(\sinh K\cosh K)\). The specified pivotal event in the [Palm bridge formula](original-iic-mass.md#avoidance-as-an-infinite-pivotal-edge) has probability \(K\theta\). Consequently

\[
\boxed{
P_{\mu_{0,0}}(e\in\mathcal B)=\sinh(2K)\theta,
\qquad
b:=\mathbb E d_{\mathcal B}(0)=6\sinh(2K)\theta.}
\tag{6}
\]

The next argument promotes positive bridge probability to a complete block decomposition. An infinite component satisfying (5) cannot have a nonempty finite equivariant selected vertex set: let every vertex send total mass one, divided equally among that set. The expected outgoing mass is finite; incoming mass is either zero or infinite, and (5) rules out positive probability of such a selection.

In a two-ended component, separating bridges are linearly ordered between the two ends. If their nonempty chain had an extreme bridge, the endpoints of the extreme bridge or bridges would be a nonempty finite equivariant selected set. Thus, on the event that any separating bridge exists, there are infinitely many toward both ends, almost surely.

To show that this event occurs almost surely, use a tail event that remains valid under arbitrary finite edits. The set of ordinary support bridges changes by only finitely many edges under a finite edge edit. Deleting a nonbridge can create bridges only on one fixed finite alternate path between its endpoints; adding an edge to a connected component can destroy bridges only on one fixed finite old path. Adding an edge between components or deleting a bridge causes no other bridge-status changes. Hence the event

\[
T=\{\text{some infinite simple ray traverses infinitely many ordinary support bridges}\}
\]

is a tail event. A finite edit also leaves a tail of any such ray intact. Positive probability in (6) and the preceding mass-transport argument give \(P(T)>0\); IIC pair tail triviality gives \(P(T)=1\). In the unique two-ended component, a ray traversing infinitely many ordinary bridges eventually traverses separating bridges. Indeed, connect its initial vertex by a finite path to a ray in the other end; beyond their last common finite region, each bridge crossed by the first ray leaves that other end on its opposite side.

It follows that \(\mathcal B\) is almost surely a chain infinite in both directions. Every component of \(C\setminus\mathcal B\) is finite: an infinite one would contain a ray reaching one of the two ends without crossing its infinitely many separating bridges. Denote the block containing \(v\) by \(S(v)\). Each block has exactly two boundary-bridge incidences, and the block quotient is a doubly infinite path.

## Exact block-volume identity

Let \(h\ge0\) be any function on positive integers. Have every vertex in a block send \(h(|S|)/2\) to the endpoint, in that block, of each of its two boundary bridges. If the endpoints coincide, retain both incidences. Equation (5) gives

\[
\boxed{
\mathbb E h(|S(0)|)
=\frac12\mathbb E\left[
 d_{\mathcal B}(0)|S(0)|h(|S(0)|)\right].}
\tag{7}
\]

In particular,

\[
\mathbb E[d_{\mathcal B}(0)|S(0)|]=2,
\qquad
\mathbb E\frac1{|S(0)|}=\frac b2.
\tag{8}
\]

Define the endpoint-weighted probability law \(\nu\) by

\[
d\nu=\frac{d_{\mathcal B}(0)}b\,d\mu_{0,0}.
\]

Then

\[
\boxed{
\mathbb E_\nu |S(0)|=\frac2b
=\frac1{3\sinh(2K)\theta}.}
\tag{9}
\]

This is a finite mean under the explicitly specified law. Under the original common-root law, (7) instead reads

\[
\mathbb E_{\mu_{0,0}}|S(0)|
=\frac b2\mathbb E_\nu |S(0)|^2,
\tag{10}
\]

as an identity of extended nonnegative quantities. Positive \(\theta\) and (9) do not control the second moment in (10).

## Original intersection after volume division

Let \(C_n,C_m\) be the original infinite root components of the two constituents, and put \(I=|C_n\cap C_m|\). For \(v,z\in C\), let \(\ell(v,z)\) be the number of separating bridges between their blocks. Set

\[
r=1-\operatorname{sech}K\in(0,1).
\]

Conditional on the support and the assignment of the two constituent tails to its ends, each separating bridge has an odd major-current count and an even minor-current count. Along a fixed direction from the root, the same constituent is the minor current at every such bridge. Varying its even count among \(0,2,\ldots\) leaves the support unchanged because the major count is odd. It also leaves the end assignment unchanged. The finite-edge resampling specification therefore makes the minor counts on any fixed finite family of these bridges independent even-Poisson counts. Each is positive with probability \(r\).

This conditional assertion can be verified without specifying an infinite conditional product measure: partition by the finite bridge family and its color assignment, apply the finite resampling identity, and then condition down to the support. To belong to both original root components, a vertex beyond \(\ell(0,z)\) separating bridges needs a positive minor count on every one of them. Thus

\[
P(z\in C_n\cap C_m\mid W)
\le 1_{\{z\in C\}}r^{\ell(0,z)}.
\tag{11}
\]

Use the support mass transport

\[
F(W,v,z)=\frac{r^{\ell(v,z)}}{|S(z)|},
\qquad v,z\in C.
\]

There is one block at each integer position in the quotient path. Summing outgoing mass over each block therefore gives

\[
\sum_{z\in C}F(W,0,z)
=\sum_{j\in\mathbb Z}r^{|j|}
=\frac{1+r}{1-r}.
\]

The incoming sum at the root is \(|S(0)|^{-1}\sum_{z\in C}r^{\ell(0,z)}\). Combining (5) and (11) proves

\[
\boxed{
\mathbb E_{\mu_{0,0}}\frac{I}{|S(0)|}
\le\frac{1+r}{1-r}=2\cosh K-1.}
\tag{12}
\]

By (8), the inverse-volume tilt

\[
d\mu^\circ=\frac{2}{b|S(0)|}\,d\mu_{0,0}
\]

is a probability law. Under this law,

\[
\mathbb E_{\mu^\circ}I
\le\frac{2(2\cosh K-1)}b
=\frac{2\cosh K-1}{3\sinh(2K)\theta}.
\tag{13}
\]

The original intersection need not be contained in the root block: a minor current can cross a separating bridge with a positive even count. Equation (11), rather than such a containment assertion, is what proves (12).

## Moment obstruction

Finite endpoint-weighted mean block volume does not imply finite ordinary rooted mean. An explicit nearest-neighbor graph countercheck is a doubly infinite chain of narrow rectangular cycles. For an integer block length \(L\ge2\), use the two rows of an \(L\)-column strip in \(\mathbb Z^2\subset\mathbb Z^3\), with horizontal edges and vertical edges only at the first and last columns. Join consecutive cycles by a single edge in the lower row. Each block has \(2L\) vertices and two boundary-bridge incidences; the maximum degree is three.

Choose independent block lengths with finite \(\mathbb E L\) and infinite \(\mathbb E L^2\), for example \(P(L=k)\) proportional to \(k^{-\gamma}\), \(2<\gamma\le3\). The stationary vertex-rooted law chooses the root block with the size-biased length distribution and chooses its root vertex uniformly, with independent ordinary lengths in both directions. This law satisfies mass transport, as one checks by summing transport over vertices in each block before taking the stationary block expectation. Its endpoint-weighted law has the ordinary length distribution. Accordingly,

\[
b=\frac1{\mathbb E L},\qquad
\mathbb E_\nu |S|=2\mathbb E L<\infty,
\qquad
\mathbb E_{\mu}|S|
=\frac{2\mathbb E L^2}{\mathbb E L}=\infty.
\tag{14}
\]

This is a counterexample only to the inference from the mass-transport and first-moment statements to an ordinary rooted moment bound. It is not a current model, does not satisfy (H) or the current count specification, and does not select either Ising end alternative.

In the actual model, independence of the two original IICs gives \(\mathbb E_{\mu_{0,0}}I=\sum_z\alpha(z)^2\), where \(\alpha\) is original occupation. Equations (12)–(13) control a different, explicitly weighted quantity. Moreover \(\alpha\le G\), so even a finite original-occupation bubble would not establish a finite spin bubble \(\sum_zG(z)^2\). The new identities therefore supply genuine renewal structure and a finite weighted intersection moment, but no implication from positive \(\theta\) to a finite critical spin bubble or a mean-field susceptibility upper bound.

## Exact susceptibility reformulation

There is an exact version of the support mass transport before the critical limit. For \(\beta<\beta_c\), write \(\chi_\beta=\sum_xG_\beta(x)\). Let \(\rho_{\beta,u}\) sample a partner \(X\) with probability \(G_\beta(u,X)/\chi_\beta\), then sample an original current with sources \(\{u,X\}\). Repeated labels mean the empty source set. The source correlation factors cancel in the Palm identity, so

\[
\mathbb E_{\rho_{\beta,u}}
 [n_e F(n-\mathbf1_e,X)]
=\beta\mathbb E_{\rho_{\beta,w}}[F(n,X)],
\qquad e=\{u,w\}.
\tag{15}
\]

This follows first by summing the fixed-partner identity; the total mass is finite since \(\chi_\beta<\infty\). Equality of finite Palm measures then permits all measurable tests. Taking two independent copies with common root gives a law \(\widehat\mu_{\beta,u}\) on \((n,m,X,Y)\). The argument for (2)–(5), with \(K\) replaced by \(\beta\), proves mass transport for the support with the partner marks \((X,Y)\) retained. The partners remain unchanged during rerooting.

The root union component \(C\) is finite almost surely and contains both marks. To see finiteness, first fix the partners. The finite-path parity comparison reduces an infinite source-current union connection to one in a double-sourceless current, up to finitely many path edges. The latter has connection probability \(G_\beta(z)^2\), whose surface sum tends to zero by subcritical exponential decay. Finally average over the finite partners.

Let \(\mathcal B_{X,Y}\) be the support bridges whose deletion separates \(X\) from \(Y\), put \(L=|\mathcal B_{X,Y}|\), and let \(b_\beta\) be their expected number incident to the root under \(\widehat\mu_{\beta,0}\). Finite-component mass transport gives

\[
\boxed{
b_\beta=2\mathbb E_{\widehat\mu_{\beta,0}}\frac{L}{|C|},
\qquad
\mathbb E_{\widehat\mu_{\beta,0}}\frac1{|C|}
=\frac1{\chi_\beta}.}
\tag{16}
\]

For the first identity, average the bridge degree over the component; each marked separating bridge contributes two. For the second, each vertex sends \(1/|C|\) to the marked vertex \(X\). Incoming mass at the root is \(1_{\{X=0\}}\), whose expectation is \(G_\beta(0)/\chi_\beta=1/\chi_\beta\).

Write

\[
q_\beta=\frac1{\chi_\beta^2}
 \sum_{x,y}G_\beta(x)G_\beta(y-e_1)
 P_\beta^{0x,e_1y}(0\not\leftrightarrow e_1).
\]

The connectivity remains that of the entire union of two original currents. The one-unit Palm deletion at a root-incident edge produces the event that this edge is a support bridge separating \(X,Y\), with the first mark across the bridge and count pair \((1,0)\). Finite-side parity and color exchange give the same odd/even count calculation as in (6). Thus, for each root-incident edge,

\[
P_{\widehat\mu_{\beta,0}}(e\in\mathcal B_{X,Y})
=\sinh(2\beta)q_\beta.
\]

The exact susceptibility derivative formula in [Panis, Section 4.1, equation (4.4)](https://arxiv.org/abs/2406.15243v2) states \(-d\chi_\beta^{-1}/d\beta=6q_\beta\). Its switching proof applies here in dimension three; the later localization lemma is the step that assumes \(d>4\). Consequently

\[
\boxed{
-\frac{d\chi_\beta^{-1}}{d\beta}
=\frac{b_\beta}{\sinh(2\beta)}
=\frac{2}{\sinh(2\beta)}
 \mathbb E_{\widehat\mu_{\beta,0}}\frac{L}{|C|}.}
\tag{17}
\]

This identifies the susceptibility response with an actual marked-bridge density, rather than with the unweighted number of bridges in a large component.

Panis's near-critical local IIC convergence, Theorem 3.1, still gives only

\[
\limsup_{\beta\uparrow\beta_c}q_\beta\le\theta.
\tag{18}
\]

Indeed, global avoidance is contained in avoidance using any fixed box. Pass to the IIC for that local event and then increase the box. In particular, \(\theta=0\) implies \((\beta_c-\beta)\chi_\beta\to\infty\), by integrating (17). To deduce the mean-field asymptotic from \(\theta>0\), one would need the additional lower control on \(b_\beta\); if \(b_\beta\to b=6\sinh(2K)\theta\), the integration would give \(\chi_\beta\sim[6\theta(\beta_c-\beta)]^{-1}\). That convergence is not proved here.

The bridge-density passage fails for local convergence and marked mass transport alone. Take large nearest-neighbor square cycles in \(\mathbb Z^2\subset\mathbb Z^3\), root each uniformly over its vertices, and choose two independent uniform partner marks. Every finite law satisfies marked mass transport and has no support bridges, hence zero marked-bridge density. After translating the root to the origin, the rooted supports converge locally to a straight doubly infinite path, with a mixture of coordinate directions: the root is far from the corners and the other sides with probability tending to one. The limit has two infinite separating bridges incident to the root. Both marks escape every fixed neighborhood in probability. This example concerns support topology and mass transport, not Ising current weights or (H). It shows exactly why a positive limiting bridge density does not itself exclude remote cycle closures in the finite approximants.

## Spin bubble as a diagonal sector

The same marked law identifies where the spin bubble enters. Write \(B_\beta=\sum_xG_\beta(x)^2\). Independence of the sampled partners gives

\[
\widehat\mu_{\beta,0}(X=Y)=\frac{B_\beta}{\chi_\beta^2}.
\tag{19}
\]

For a bounded measurable support function \(f\), switching the two source pairs \(\{0,x\},\{0,x\}\) to empty sources gives

\[
G_\beta(x)^2\mathbb E_\beta^{0x,0x}f(W)
=\mathbb E_\beta^{\emptyset,\emptyset}
 [1_{\{0\leftrightarrow x\}}f(W)].
\]

Summing over \(x\) proves

\[
\boxed{
\mathbb E_{\widehat\mu_{\beta,0}}
 [1_{\{X=Y\}}f(W)]
=\frac1{\chi_\beta^2}
 \mathbb E_\beta^{\emptyset,\emptyset}[|C_0|f(W)].}
\tag{20}
\]

Here \(C_0\) is the ordinary double-sourceless root component on the right. The identities first hold in finite volume. Subcritical finiteness and \(\mathbb E^{\emptyset,\emptyset}|C_0|=B_\beta<\infty\) give equality of finite support measures in infinite volume and its extension to bounded measurable \(f\). Applying (20) with the reciprocal root-component size gives

\[
\boxed{
\mathbb E_{\widehat\mu_{\beta,0}}
 [|C|^{-1}\mid X=Y]=\frac1{B_\beta}.}
\tag{21}
\]

Under (H), monotone convergence gives \(B_\beta\to\infty\) as \(\beta\uparrow\beta_c\). Yet this sector has probability at most \(1/\chi_\beta\to0\), because \(0\le G_\beta\le1\) gives \(B_\beta\le\chi_\beta\). It contributes no \(X\)-to-\(Y\) separating bridges, since the marks coincide. Thus the spin bubble is encoded by an exact rare diagonal-partner sector, whereas (17) measures marked-bridge density. The current identities above do not bound that sector using a positive critical bridge density. This is a specific missing estimate, not a converse to the standard finite-bubble implication.

## Verification

The local-projection helper derived the support-preserving reroot identity. The drafting agent and research coordinator independently checked all conditional count sums and the path iteration. The helper and drafting agent independently checked the separating-bridge density, the tail-event promotion, the block-volume identities, and the weighted intersection estimate. Both independently derived the near-critical marked-bridge formula and checked the diagonal-partner switching identity. The helper then completed a full written review and passed equations (1)–(21), including finite-family count resampling, both graph counterchecks, the derivative constants, and the rare diagonal sector, without mathematical corrections. The research coordinator separately completed a full written review of equations (1)–(21) and passed the support Palm identity, tail-event promotion, finite block decomposition, minor-count resampling, weighted intersection bound, marked susceptibility mass transport, and diagonal-sector switching without mathematical corrections. The susceptibility identity's source numbering was checked against the archived Panis TeX.
