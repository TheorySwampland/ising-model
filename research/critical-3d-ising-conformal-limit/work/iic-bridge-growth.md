# Occupation and motion of the original IIC union

For the prescribed critical free nearest-neighbor Ising model on \(\mathbb Z^3\), the entire common-root union of two original current IICs has occupation probability at least the spin two-point function. If the two-end alternative holds, its oriented bridge chain is stationary and ergodic under its bridge Palm law, has finite mean block volume, and has zero asymptotic velocity. Each constituent backbone is then subballistic and its original root component has almost-sure superlinear volume growth. These deductions do not select the end alternative or prove non-Gaussianity.

Assume

\[
c(1+|z|)^{-p}\le G(z)\le C(1+|z|)^{-p},
\qquad 1<p\le\frac32.
\tag{H}
\]

Write \(K=\beta_c\), \(\mu=P^{0\infty}\otimes P^{0\infty}\), \(W=\operatorname{supp}(n+m)\), and \(C\) for its infinite component. The [end dichotomy](iic-end-dichotomy.md) proves that \(C\) is unique, contains the root, and has one or two ends. The [mass-transport theorem](iic-mass-transport.md) proves support reroot invariance and mass transport. All currents below are original currents unless an added sourceless current is explicitly displayed. No cumulant-monotonicity assumption is used.

## Union occupation lower bound

Set

\[
\gamma(z)=\mu(0\leftrightarrow z\text{ in }W),
\qquad
\mu_{\rm aug}=P^{0\infty}\otimes P^{\emptyset}.
\]

The augmented occupation identity, with its separate localization justified under (H), is \(\mu_{\rm aug}(0\leftrightarrow z)=G(z)\); see the [original-IIC mass note](original-iic-mass.md). We prove

\[
\boxed{\gamma(z)\ge G(z).}
\tag{1}
\]

First work in a finite free graph \(V\), with fixed source partners \(x,y\). Compare \(P_V^{0x,0y}\) and \(P_V^{0x,\emptyset}\). Let \(C_z(W)\) be the entire union component of \(z\). For a fixed set \(D\ni z\), \(0\notin D\), the event \(C_z=D\) forces all crossing counts to vanish. If \(x\in D\), its probability is zero under both laws; if \(y\in D\), it is zero under the first. Otherwise both currents inside \(D\) are sourceless, and their connected interior weight is the same. The first current's exterior factor also agrees. Cancelling these factors gives, whenever the denominator is positive,

\[
\frac{P_V^{0x,0y}(C_z=D)}
 {P_V^{0x,\emptyset}(C_z=D)}
=\frac{G_{V\setminus D}(0,y)}{G_V(0,y)}
\le1.
\tag{2}
\]

The last inequality is GKS domain monotonicity for spin correlations. Zero denominator cases also give the probability inequality directly from the factorization. This is an instance of the source-adjunction comparison in [Duminil-Copin–Lis–Qian, *Conformal invariance of double random currents II*, Lemma 3.3, p. 17](https://www.unige.ch/~duminil/publi/2021XORII.pdf), preserved with [local archive provenance](../input/source/double-random-current-ii/metadata.json). Its finite-graph statement uses no planar assumption. No stochastic monotonicity of current support is being asserted.

For each fixed finite \(D\), the event \(C_z=D\) is a cylinder event: it checks connectivity inside \(D\) and zero counts on its finite edge boundary. Thus the inequality in (2) passes first to infinite free volume and then to the IIC source limits. Under \(\mu\), on \(0\not\leftrightarrow z\), the component of \(z\) is finite because the unique infinite component contains \(0\). Therefore

\[
\begin{aligned}
1-\gamma(z)
&=\sum_{\substack{D\text{ finite}\\z\in D,\ 0\notin D}}
 \mu(C_z=D)\\
&\le\sum_{\substack{D\text{ finite}\\z\in D,\ 0\notin D}}
 \mu_{\rm aug}(C_z=D)
\le1-G(z).
\end{aligned}
\]

This proves (1) without passing a global connection event through local weak convergence. The same component factorization, exploring the union of components meeting a finite set \(A\), proves

\[
\mu(C\cap A\ne\emptyset)
\ge\mu_{\rm aug}(C_0\cap A\ne\emptyset).
\tag{3}
\]

This is a hitting-probability comparison. Full stochastic domination of root-cluster laws is not claimed.

Consequently \(\mathbb E|C\cap\Lambda_R|\ge cR^{3-p}\). For two independent copies \(C,C'\) of this entire union component,

\[
\mathbb E|C\cap C'\cap\Lambda_R|
=\sum_{z\in\Lambda_R}\gamma(z)^2
\ge
\begin{cases}
cR^{3-2p},&p<3/2,\\
c\log R,&p=3/2.
\end{cases}
\tag{4}
\]

This is an unweighted intersection expectation for unions involving four independent original currents. It does not establish almost-sure infinite intersection, and it does not concern just the two original root components inside one union. Alternating connections can make \(C\) larger than their union.

## Stationary bridge chain

Now suppose \(\theta=P^{0\infty,e_1\infty}(0\not\leftrightarrow e_1)>0\). By the reviewed [mass-transport theorem](iic-mass-transport.md), the separating bridges \(\mathcal B\) of \(C\) extend infinitely toward both ends, and deleting them leaves finite blocks \(S(v)\). Each block has two boundary-bridge incidences. Put

\[
b=\mathbb E_\mu d_{\mathcal B}(0)
=6\sinh(2K)\theta>0.
\]

Define the uncolored oriented-bridge Palm law by

\[
\mathbb E_\zeta f
=\frac1b\mathbb E_\mu
 \sum_{w:\{0,w\}\in\mathcal B}f(W,0,w).
\tag{5}
\]

An oriented bridge \((a,b')\) selects the end on the \(b'\)-side. Its successor is the next bridge \((c,d)\) toward that end, with \(c\) in the block \(S(b')\). Let \(T\) move to this successor and translate its tail \(c\) to the origin. Successor is a bijection on the oriented separating bridges. Support mass transport, sending each oriented bridge's test value from its old tail to its successor's tail, gives

\[
\zeta\circ T^{-1}=\zeta.
\tag{6}
\]

Edge reversal followed by rerooting also preserves \(\zeta\), by the same mass transport. The bridge-tail displacement \(\Delta=c-a\) obeys

\[
|\Delta|_1\le |S(b')|,
\qquad
\mathbb E_\zeta|S(b')|
=\mathbb E_\zeta|S(0)|=\frac2b.
\tag{7}
\]

The distance bound uses the bridge step and a simple path inside the finite block. The mean follows from reversal and \(\mathbb E_\mu[d_{\mathcal B}(0)|S(0)|]=2\).

## Ergodicity from current tail triviality

The successor shift is ergodic; this conclusion uses the current law beyond support mass transport. Here are the details needed to handle the random spatial positions of successive bridges.

Fix a bounded cylinder function of the rooted support and oriented bridge. Apply Birkhoff's theorem under (6) to the shift and its inverse, and intersect the good set with its edge-reversed image; reversal preserves \(\zeta\). This also supplies the averages with the direction mark pointing toward the opposite end, rather than merely traversing the same oriented states backward. The event that both end-oriented averages exist is independent of the chosen bridge or finite index shift. It therefore transfers to \(\mu\) through the block-allocation identity

\[
\mathbb E_\mu 1_E
=\frac12\mathbb E_\mu
 [d_{\mathcal B}(0)|S(0)|1_E]
\]

for every such component-invariant event \(E\).

Use the first constituent current's unique global infinite end to select one direction; use the second constituent's end for the other. These global ends survive finite changes of the colored currents, even if an edit detaches the original root. Two good configurations differing on finitely many edges have the same directional averages. Indeed, ordinary support-bridge status changes on only finitely many edges under a finite edit. Along a ray toward the selected constituent end, the ordinary bridges agree eventually with the separating-bridge sequence of each good two-ended configuration, up to a finite index shift. The cylinder function is changed at only finitely many bridge roots, since those roots are distinct lattice vertices.

For precision, this gives a tail version of each directional average. Take the measurable full-probability good set, saturate it under the countable family of finite count edits, and define the average through any good representative. Finite-edit invariance makes this well-defined; choosing the first representative in an enumeration makes it measurable. Set it to zero off that saturated set. The extension is invariant under every finite edit and hence is tail-measurable. This use of ordinary bridges is necessary: deleting a central bridge can make infinitely many former separating bridges cease to have two infinite sides within their new component.

Tail triviality of the colored IIC pair, inherited from [Panis's current mixing theorem](../input/arxiv/2406.15243v2/source/SusceptibilityV1.tex) as proved in the end note, makes each directional average deterministic. Exchanging the two current colors preserves the law and swaps their selected ends. Thus the two constants agree. Either orientation under \(\zeta\) consequently has the same deterministic Birkhoff average, equal to the \(\zeta\)-expectation by stationarity.

Apply this to a countable generating family of bounded support-cylinder indicators. Their conditional expectations onto the \(T\)-invariant sigma-field are constant; a monotone-class argument makes that sigma-field trivial. This proves ergodicity. No color-preserving reroot identity or spatial stationarity of the original IIC has been assumed.

## Subballistic traversal and volume

Let \(a_i\) be the tail of the \(i\)-th oriented bridge in unshifted lattice coordinates, and let \(S_i=S(a_i)\). Spatial inversion preserves \(\zeta\) and sends the successor displacement to its negative. Equation (7) therefore gives \(\mathbb E_\zeta\Delta=0\). Ergodic Birkhoff now yields, in both directions,

\[
\boxed{
\frac{a_i}{|i|}\longrightarrow0,
\qquad
\frac1N\sum_{i=1}^{N}|S_i|\longrightarrow\frac2b.}
\tag{8}
\]

Stationarity and the finite first moment also give, for every \(\varepsilon>0\),

\[
\sum_{i\ge1}P_\zeta(|S_i|>\varepsilon i)
=\sum_{i\ge1}P_\zeta(|S_0|>\varepsilon i)<\infty.
\]

The first Borel–Cantelli lemma, requiring no independence, proves \(|S_i|/|i|\to0\). Thus

\[
\sup_{v\in S_i}\frac{|v|_1}{|i|}\longrightarrow0.
\tag{9}
\]

As above, these two-direction, index-shift-invariant properties transfer from \(\zeta\) to the ordinary rooted law by block allocation.

Each original current backbone is an oriented edge-self-avoiding path; see the backbone definition in [Panis, Section 4.2](../input/arxiv/2406.15243v2/source/SusceptibilityV1.tex). It cannot recross a separating bridge and therefore visits the blocks in order toward its own constituent's infinite end. Its finite initial block is harmless. At backbone step \(j\) in block \(i\), one has \(j\ge |i|-O(1)\), while (9) controls every vertex in that block. Hence, for either constituent backbone \(\Gamma\),

\[
\boxed{\frac{|\Gamma(j)|}{j}\longrightarrow0.}
\tag{10}
\]

No vertex-self-avoidance assumption is needed. An edge-self-avoiding backbone uses only finitely many edges in each finite block, at most \(3|S_i|\) internal lattice edges.

Every bridge toward a constituent's own end is crossed by its original root-current component. The distinct bridge anchors on that side therefore belong to that component. From \(|a_i|=o(i)\), for each fixed \(M\) all sufficiently large anchors satisfy \(|a_i|\le i/M\). The first \(MR\) anchors then give, for either original root component \(C_n\),

\[
\boxed{\frac{|C_n\cap\Lambda_R|}{R}\longrightarrow\infty
\quad\text{almost surely}.}
\tag{11}
\]

This is a qualitative growth statement with no power or rate. It is compatible with the existing expectation upper bound \(\mathbb E|C_n\cap\Lambda_R|\le CR^{3-p}\).

## Recurrence on the support graph

The random walk on \(C\) with unit edge conductances is recurrent. Choose successively disjoint cutsets, each consisting of one separating bridge toward each end. Each cutset has total conductance two. The series lower bound on effective resistance gives infinite resistance to infinity. Equivalently, any unit flow to infinity has nonzero flux toward at least one end and pays the same positive energy at infinitely many singleton bridges on that side.

The conclusion also holds with current-count conductances \(N_e=n_e+m_e\). Conditional on \(W\) and the assignment of constituent tails to its ends, resampling any finite family of separating bridges gives independent odd major counts and even minor counts, each with its parity-conditioned Poisson weight. Their sums are independent and have

\[
P(N_e=j\mid W)
=\frac{(2K)^j}{j!\sinh(2K)},
\qquad j\text{ positive and odd}.
\tag{12}
\]

The law does not depend on the color assignment, so conditioning down to \(W\) retains the product law. In particular, each bridge has count one with probability \(2K/\sinh(2K)>0\). There are almost surely infinitely many such bridges toward either end. Using pairs of these unit-conductance bridges gives the same infinite-resistance conclusion. Restricting to either constituent's support or count network preserves recurrence by the resistance comparison.

This is recurrence of a random walk on the random support. It is not recurrence of the bridge-anchor trajectory in ambient \(\mathbb Z^3\), and it does not make independent current components intersect. In \(d>4\), the known positive-avoidance phase has the same recurrent bridge structure, so recurrence alone cannot select the three-dimensional alternative.

## Remaining spatial estimate

The deductions above give integrable stationary increments, ergodicity, zero drift, and a deterministic mean block volume. They give neither a displacement rate nor a second block-volume moment. The [root-volume bias identity](iic-mass-transport.md) still reads

\[
\mathbb E_\mu|S(0)|
=\frac b2\mathbb E_\nu|S(0)|^2,
\]

where \(\nu\) is the endpoint-weighted law. Ergodic first-moment averages do not control its right side. Panis mixing is a spatial estimate for prescribed separated regions; it has not here been converted into a summable correlation estimate for bridge increments at random positions or a uniform estimate for near-critical remote cycle closures.

The nearest-neighbor embedding and zero speed are themselves compatible with two ends. [Georgakopoulos–Lehner, arXiv:1810.08116v1, Theorem 1](https://arxiv.org/abs/1810.08116v1) constructs a translation-invariant random spanning double ray in the ordinary nearest-neighbor \(\mathbb Z^3\) graph; the explicit three-dimensional construction is on p. 5 of the [primary PDF](https://arxiv.org/pdf/1810.08116v1), preserved with [local archive provenance](../input/arxiv/1810.08116v1/metadata.json). Its blocks are singletons and its stationary bridge increments are bounded. Birkhoff gives opposite end velocities. A nonzero velocity would leave only \(O(R)\) ray vertices in a radius-\(R\) box, contradicting that the ray spans its \(\Theta(R^3)\) vertices. Thus its velocity is zero, while its two rays escape every finite set. This countercheck tests the geometric inference only: it supplies neither independent IIC constituents, (H), nor Panis current mixing.

The lower bound (1) and the growing expectation (4) retain information specific to the current representation. A probability estimate turning that four-current intersection expectation into the required original-current coalescence, or a uniform lower bound on the near-critical marked-bridge density, remains unproved.

## Verification

The source-comparison helper derived the finite component factorization and its IIC passage; the drafting agent independently reconstructed both and checked the primary Lemma 3.3. The local-projection helper and its independent reviewer derived and checked bridge stationarity, successor ergodicity, the finite-edit extension, zero velocity, block averages, backbone traversal, and the conductance argument. The drafting agent independently checked these deductions and the primary spanning-double-ray theorem. Both helpers completed full written reviews. They independently requested the same clarification distinguishing inverse-time traversal from reversal of the direction mark; the explicit edge-reversed good set above resolves it. Both reread that clarification and passed the complete final equations (1)–(12), including the occupation and recurrence arguments, with no remaining mathematical correction. The research coordinator separately completed a full written review and passed equations (1)–(12), including the finite-component comparison, ordinary-bridge tail extension, reversal clarification, stationary block estimates, superlinear volume deduction, and conditional count recurrence, without mathematical corrections.
