# Source core pruning and neutral branch control

Research date: 2026-10-08. Neutral pendant branches of the charged residue skeleton admit a critical estimate at every fixed attachment vertex, without an inverse collision-probability factor. Their occupation is bounded by the squared critical propagator, and their radius has an inverse-linear tail. In particular, neutral branches at the four original sampled source vertices disappear at the macroscopic source scale. Pruning all neutral pendant blocks also has an exact factorization, but its exterior is a separation-conditioned vacuum flow. An explicit induced cubic graph shows that its mean degree can exceed the full vacuum mean. Thus the ordinary-domain cancellation in [critical-response-localization.md](critical-response-localization.md) does not extend pointwise to this pruned core.

## Fixed source law

First work on a finite free ferromagnetic graph \(G=(V,E)\). Orient its edges and set

\[
t_e=\tanh J_e,\qquad
h(0)=0,\quad h(1)=h(3)=1,\quad h(2)=2.
\]

Let \(\Psi_0(G)\) be the partition function of \(\mathbb Z/4\mathbb Z\)-valued flows with zero divergence and weight \(\prod_et_e^{h(r_e)}\). Retain four fixed nonnegative weights with pairwise disjoint supports and define

\[
\mathcal A_G
=\sum_{\boldsymbol x}\left(\prod_{i=1}^4w_i(x_i)\right)
\sum_{\operatorname{div}r=-\sum_i\mathbf1_{x_i}\ (4)}
\prod_et_e^{h(r_e)},\qquad
Q_G=\frac{2\mathcal A_G}{\Psi_0(G)}.
\tag{1}
\]

Assume \(\mathcal A_G>0\), and denote the resulting joint endpoint-and-flow law by \(\rho_G\). By the [four-charge representation](four-charge-flow.md), \(Q_G\) is the original mixed fourth deficit. All four distinct physical marks belong to one nonzero-residue component \(K\), the source skeleton. The vacuum residue law is denoted by \(\nu_G^0\).

At criticality the source weights remain \(w_{i,R}(x)=b_Rf_i(x/R)\), with the original four disjoint nonnegative smooth profiles. No source weights are retuned below. Deleting vertices merely restricts the original source sum to surviving coordinates.

## A fixed attachment

Fix a deterministic vertex \(a\). If \(a\notin K\), set \(\mathcal N_a=\varnothing\). Otherwise remove \(a\) from the occupied graph on \(K\), and let \(\mathcal N_a\) be the union of the resulting components that contain no physical source mark. The attachment vertex is excluded from \(\mathcal N_a\); it is allowed to be a source. A branch may intersect a profile support, provided it contains none of the four sampled source coordinates.

Consider a complete record of one such branch on \(B\subset V\setminus\{a\}\): specify its internal residues and all residues between \(a\) and \(B\), require connected occupied support on \(B\), at least one active attachment edge, zero divergence at every vertex of \(B\), and zero residue on every other edge leaving \(B\). Its net divergence at \(a\) is zero as well, by conservation. Write its tangent weight as \(b(B,r)\) and put \(D=G\setminus B\), retaining \(a\).

Without yet requiring \(a\in K\), the charged and vacuum record masses are exactly

\[
\rho_G(\text{record, all sources outside }B)
=b(B,r)\frac{\mathcal A_D}{\mathcal A_G},\qquad
\nu_G^0(\text{record})
=b(B,r)\frac{\Psi_0(D)}{\Psi_0(G)}.
\tag{2}
\]

Consequently their ratio is

\[
\boxed{\frac{Q_D}{Q_G}\le1.}
\tag{3}
\]

The inequality is the established [fourth-deficit coupling comparison](signed-energy-product.md), applied to every surviving source tuple, together with nonnegativity when the omitted source tuples are restored. The ratio is used for records with \(b(B,r)>0\); records of weight zero have both masses zero and can be omitted. The event \(a\in K\) can only decrease the charged record mass. When \(\mathcal A_D=0\), its charged mass is zero and no remaining source law is needed.

This extends to inclusion moments without a branch-counting loss. Let \(C_a^0\) be the vacuum residue component of \(a\). For any finite \(F\subset V\setminus\{a\}\),

\[
\boxed{\rho_G(F\subseteq\mathcal N_a)
\le\nu_G^0(F\subseteq C_a^0).}
\tag{4}
\]

Indeed, reveal precisely the distinct occupied components after deleting \(a\) that contain vertices of \(F\). On the charged event they are all source-free. Their unordered collection is determined uniquely by the sample, even when several vertices of \(F\) lie in one component. Apply (2)–(3) to their union; every component has zero net attachment flux. The corresponding vacuum records are disjoint and partition the event that all vertices of \(F\) connect to \(a\). There is no multiplicity in this union-record sum.

For nonnegative finite vertex weights \(q\), set

\[
X_a(q)=\sum_{z\ne a}q(z)\mathbf1_{\{z\in\mathcal N_a\}},\qquad
Y_a(q)=\sum_{z\ne a}q(z)\mathbf1_{\{z\in C_a^0\}}.
\]

Expanding powers and the finite product for the exponential gives

\[
\mathbb E_{\rho_G}X_a(q)^m
\le\mathbb E_{\nu_G^0}Y_a(q)^m\quad(m\ge1),\qquad
\mathbb E_{\rho_G}e^{\lambda X_a(q)}
\le\mathbb E_{\nu_G^0}e^{\lambda Y_a(q)}\quad(\lambda\ge0).
\tag{5}
\]

All expansion coefficients are nonnegative. This is inclusion-moment domination, rather than domination of every increasing event of the branch collection.

## Critical branch estimate

The vacuum residue support couples inside the support of two sourceless integer currents. Here is a coefficient proof, including the zero-charge case. Fix total edge multiplicities with \(M\) labeled copies and \(c\) components, including isolated vertices. If some vertex degree is odd, both the admissible orientations with divergence zero modulo four and the sourceless two-colorings are absent. Otherwise, start from any orientation with divergence vector \(d_0\). Reversing a subset of copies gives the parity incidence equation \(A b=d_0/2\pmod2\). Its right side has even sum on each component, so it has \(2^{M-|V|+c}\) solutions. The red-edge subset of a sourceless two-coloring satisfies \(A b=0\) and has the same count. Both counts carry the common weight \(\prod_eJ_e^{N_e}/N_e!\). Hence their total-multiplicity laws coincide. Taking orientation residues gives the vacuum residue law, and every nonzero residue has positive total multiplicity.

Switching the two vacuum currents therefore yields

\[
\nu_G^0(a\leftrightarrow z)
\le\mathbf P_G^{00}(a\leftrightarrow z)
=G_G(a,z)^2.
\tag{6}
\]

Use the standing infrared estimate \(G_c(a,z)\le K_{\rm IR}/(1\vee\|z-a\|_\infty)\) and set \(K_*=2K_{\rm IR}\), so that \(G_c(a,z)\le K_* /(1+\|z-a\|_\infty)\). In a critical cubic free box, (4) gives

\[
\boxed{\rho_G(z\in\mathcal N_a)\le G_c(a,z)^2,}
\qquad
\mathbb E_{\rho_G}|\mathcal N_a\cap B_\infty(a,L)|
\le26K_*^2 L\quad(L\ge1),
\tag{7}
\]

The second estimate uses the shell count \(24r^2+2\).

Let \(N_a(L)\) count neutral branches at \(a\) whose radius from \(a\) is at least the positive integer \(L\). Sum the single-branch records in (2), now counting each branch separately. A source-free branch must have at least two active attachment edges: a single nonzero residue cannot have zero total attachment flux. Thus at most three such branches meet a cubic vertex, under either law. It follows that

\[
\mathbb E_{\rho_G}N_a(L)
\le\mathbb E_{\nu_G^0}N_a^0(L)
\le3\,\mathbf P_G^{00}
\bigl(C_a\not\subseteq B_\infty^\circ(a,L)\bigr).
\tag{8}
\]

The [finite free-graph current screen](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen) explicitly allows the diagonal marked pair \((a,a)\), for which \(G_G(a,a)=1\). Apply it to the open radius-\(L\) cube. Its six reflected separations have length \(2L\). Uniformly in free outer boxes containing this cube and its external boundary,

\[
\boxed{
\rho_G(N_a(L)\ge1)
\le\mathbb E_{\rho_G}N_a(L)
\le\frac{36K_*}{1+2L}
\le\frac{18K_*}{L}.
}
\tag{9}
\]

There is no source-distance, source-mass, or inverse-deficit factor.

Fix \(R\) before exhausting free boxes. The [critical internal-flow lift](four-charge-flow.md#flow-and-component) gives total-variation convergence of the endpoint and finite source-skeleton record. The count in (9) is a bounded function of that record. Fixed-window occupations and their fixed powers are bounded as well. Thus (7)–(9) pass to the actual critical law. Equations (4)–(5) also pass with a lower limit of their finite-box vacuum right sides; no global infinite vacuum residue law is needed.

The finite proof applies equally to every deterministic tuple of four distinct sources. Condition first on the tuple, take \(a=x_i\), use the uniform estimate, and then average with its original collision-conditioned probability. A union bound gives

\[
\boxed{
\rho_{R,\mathrm{crit}}
\left(\exists i:\mathcal N_{x_i}\not\subseteq
B_\infty^\circ(x_i,\varepsilon R)\right)
\le\frac{C}{\varepsilon R},\qquad \varepsilon R\ge1,
}
\tag{10}
\]

with integer rounding understood. This proves macroscopic negligibility of the neutral decorations at the four original source vertices. It does not condition on a random internal attachment vertex. For a deterministic attachment set \(A\), the available union bound costs \(|A|\); neither (3) nor (9) replaces this by the expected size of an adaptively selected core.

## Exact terminal core

For a sampled source skeleton \(K\), take its block-cut tree, with a bridge counted as a two-vertex block. A marked articulation vertex marks its articulation node; every other source marks its block node. Retain the minimal subtree connecting these marked nodes, and retain all edges and vertices of its block nodes. Call the resulting terminal core \((A,F)\), and keep the complete record

\[
\mathcal C=(\boldsymbol x,A,F,r|_F).
\]

Every omitted occupied branch attaches to the core at a single vertex and contains no source. Its net divergence at the attachment vanishes, so the retained field carries the original four charges.

The residual graph is \(G_F=(V,E\setminus F)\): core vertices must remain. Let \(\mathsf S_A\) require each residual occupied component to contain at most one vertex of \(A\), and define

\[
\Theta_{\mathcal C}(t)
=\sum_{\substack{s\in(\mathbb Z/4\mathbb Z)^{E\setminus F}\\
\operatorname{div}s=0}}
\prod_{e\notin F}t_e^{h(s_e)}\,\mathbf1_{\mathsf S_A}(s).
\tag{11}
\]

Its normalized law is denoted by \(\nu_{\mathcal C,t}^{\rm sep}\). The zero flow is allowed, so the normalizer is positive. Exact factorization gives

\[
\boxed{
\rho_G(\mathcal C)
=\frac{\left(\prod_iw_i(x_i)\right)
\left(\prod_{e\in F}t_e^{h(r_e)}\right)
\Theta_{\mathcal C}(t)}{\mathcal A_G}.
}
\tag{12}
\]

To identify its conditional fiber, first delete the terminal-spanning part of the block-cut tree. Every remaining occupied branch meets it at one articulation vertex. A residual component joining two distinct core vertices would create another route between retained blocks, or an additional portion of a retained block, contradicting the specified core. Every residual component is source-free and has zero divergence also at its possible attachment, by summing its divergence elsewhere. Conversely, adding any vacuum field satisfying \(\mathsf S_A\) adds only components disjoint from the core or neutral pendant blocks attached at one vertex. It leaves the terminal core unchanged. These two implications identify the fiber exactly with (11); multiplication of edge weights proves (12).

The exterior can contain cycles through a core vertex, so it is not a vacuum law on \(G\setminus A\). Nor are the different rooted attachments independent: the separation event forbids their connections through shared exterior vertices.

## Cooling and entropy

Cool tangents in a finite edge window \(W\) by \(t_e(u)=t_e(0)e^{-u}\). Let \(\pi_u\) denote the core-record law, and set

\[
T_{\mathcal C,W}=\sum_{e\in F\cap W}h(r_e),\qquad
\Phi_{\mathcal C}^{\rm sep}(u)=\frac{\Theta_{\mathcal C}(t(u))}{\Theta_{\mathcal C}(t(0))},\qquad
\Phi_0^G(u)=\frac{\Psi_{0,t(u)}(G)}{\Psi_{0,t(0)}(G)}.
\]

Then (12) gives the exact transform

\[
\boxed{\frac{Q_\tau}{Q_0}
=\mathbb E_{\pi_0}\left[
e^{-\tau T_{\mathcal C,W}}
\frac{\Phi_{\mathcal C}^{\rm sep}(\tau)}{\Phi_0^G(\tau)}
\right].}
\tag{13}
\]

Let \(M_0^G(u)\) be the full vacuum mean window degree and \(M_{\mathcal C}^{\rm sep}(u)\) the exterior mean on \(W\setminus F\). Their difference satisfies

\[
A_{\mathcal C}(u):=M_0^G(u)-M_{\mathcal C}^{\rm sep}(u)
=\partial_u\log\frac{\Phi_{\mathcal C}^{\rm sep}(u)}{\Phi_0^G(u)}.
\tag{14}
\]

The entropy chain rule survives exactly. Define \(B_0^G(\tau)\) as the relative entropy of the full vacuum law at zero against its law at \(\tau\), and define \(B_{\mathcal C}^{\rm sep}(\tau)\) similarly for the conditioned exterior. Put \(L=\log(Q_0/Q_\tau)\) and \(\delta_0=-\partial_u\log Q_u|_{u=0}\). Applying the chain rule to the full joint charged flow gives

\[
\boxed{
L=\tau\delta_0+
\mathbb E_{\pi_0}\left[B_0^G(\tau)-B_{\mathcal C}^{\rm sep}(\tau)\right]
-D(\pi_0\Vert\pi_\tau).
}
\tag{15}
\]

For each fixed core,

\[
B_0^G(\tau)-B_{\mathcal C}^{\rm sep}(\tau)
=\tau A_{\mathcal C}(0)-\int_0^\tau A_{\mathcal C}(u)\,du.
\tag{16}
\]

These are finite-graph identities on unchanged supports. Unlike the induced complement of the complete source skeleton, the conditioned exterior does not ensure \(A_{\mathcal C}\ge0\).

## An induced cubic obstruction

The failure already occurs in an induced nearest-neighbor graph with all present couplings equal to any \(\beta>0\), including \(\beta_c(\mathbb Z^3)\). Set \(a=(0,0,0)\), \(b=(2,0,0)\), \(v=(1,2,0)\), and \(w=(1,-2,0)\). Join \(a\) to \(b\) by the three length-six paths

\[
\begin{aligned}
P_+:&\ a,(0,1,0),(0,2,0),v,(2,2,0),(2,1,0),b,\\
P_-:&\ a,(0,-1,0),(0,-2,0),w,(2,-2,0),(2,-1,0),b,\\
P_0:&\ a,(0,0,1),(0,0,2),(1,0,2),(2,0,2),(2,0,1),b.
\end{aligned}
\tag{17}
\]

Join \(v\) to \(w\) by a length-24 path \(C\) down the column \((1,2,z)\), \(0\ge z\ge-10\), across \((1,y,-10)\), \(2\ge y\ge-2\), and up the column \((1,-2,z)\). Attach four source leaves

\[
x_1=(1,3,0),\quad x_2=(1,2,1),\qquad
x_3=(1,-3,0),\quad x_4=(1,-2,1),
\tag{18}
\]

the first two at \(v\), the last two at \(w\), with fixed unit source weights. The induced graph on these 44 vertices has exactly the 46 indicated edges. There are no extra nearest-neighbor edges: the three path interiors are separated by their \(y,z\) coordinates; the interior of \(C\) lies at negative \(z\) and meets the upper graph only at \(v,w\); each source leaf has only its designated hub as a neighbor. The explicit vertex-set check is also recorded in the [factorization companion](../msg/source-core-factorization.md).

Take the feasible core record \(\mathcal C_*\) consisting of \(C\) and the four leaf edges. Its leaf residues are forced by the charges, and its path residues are two. Zero exterior flow proves that this record has positive mass. The residual graph is the theta graph on \(P_+,P_-,P_0\), and separation means that \(v\) and \(w\) are not joined in it.

Write \(t=\tanh\beta\), \(x=t^6\), and \(y=t^{24}=x^4\). Temporarily let the tangent product on \(P_0\) be \(c\), equal to \(x\) at the uniform point. A vacuum residue is constant along each path, so its three residues satisfy \(r_++r_-+r_0=0\pmod4\). Separation excludes exactly the cases with both \(r_+\) and \(r_-\) nonzero. Its remaining configurations are zero and
\((k,0,-k),(0,k,-k)\), \(k=1,2,3\). Consequently

\[
\Theta_{\mathcal C_*}(c)=1+4xc+2x^2c^2.
\tag{19}
\]

For the full vacuum, the source-leaf edges carry zero residue. Collapsing the degree-two paths gives a four-vertex graph with tangent weights \(\sqrt x\) on \(av,vb,aw,wb\), \(c\) on \(ab\), and \(y\) on \(vw\). Its Ising parity polynomial and residue partition function are

\[
H(c)=1+x^2+2xc+2xy+2xyc,\qquad
\Psi_0(G)=H(c)^2.
\tag{20}
\]

The polynomial enumerates the empty even subgraph, four triangles and three four-cycles. The path contractions introduce no omitted factors in these tangent polynomials.

Choose the single-edge window \(e=\{(0,0,2),(1,0,2)\}\subset P_0\). This edge misses both the sources and the core. Its degree mean is the logarithmic \(c\)-derivative of the relevant partition function. At \(c=x\),

\[
M_{\mathcal C_*}^{\rm sep}(0)
=\frac{4x^2(1+x^2)}{1+4x^2+2x^4},\qquad
M_0^G(0)
=\frac{4x^2(1+y)}{1+3x^2+2xy(1+x)}.
\tag{21}
\]

At the actual uniform-coupling value \(y=x^4\), their difference is

\[
\boxed{
M_{\mathcal C_*}^{\rm sep}(0)-M_0^G(0)
=\frac{8x^7(1-x+x^2)}
{(1+4x^2+2x^4)[1+3x^2+2x^5(1+x)]}>0,
\qquad0<x<1.
}
\tag{22}
\]

Thus \(A_{\mathcal C_*}(0)<0\). Cooling only \(e\) makes the quotient in (14) smaller than one for every sufficiently small positive cooling parameter, even though \(T_{\mathcal C_*,W}=0\). The centered entropy difference in (16) is \(O(\tau^2)\), so for sufficiently small positive \(\tau\) it is strictly greater than \(\tau A_{\mathcal C_*}(0)\). Both the pointwise exterior-quotient comparison and the pointwise mean-deletion upper bound used for the complete skeleton fail after this core substitution.

## A root-conditioning obstruction

The complete-record comparison underlying the fixed-root theorem cannot in general gain a factor equal to the probability that the root belongs to the source skeleton or to its terminal core. That refinement fails on induced cubic graphs with uniform coupling \(\beta_c\). This is a different obstruction from the exterior mean comparison above.

For a deterministic root \(a\), define the two unnormalized occupation masses

\[
\mathcal H_a^{\rm sk}(G)=Q_G\rho_G(a\in K),\qquad
\mathcal H_a^{\rm core}(G)=Q_G\rho_G(a\in A).
\]

Start with the square whose opposite hubs are \(x=(0,0,0)\), \(y=(1,1,0)\), and whose other vertices are \(a=(1,0,0)\), \(b=(0,1,0)\). Put one fixed source leaf at \((0,0,1)\), adjacent to \(x\), and three at \((2,1,0),(1,2,0),(1,1,1)\), adjacent to \(y\). All four source weights are one. These eight vertices induce exactly the square and its four leaves. Put \(t=\tanh\beta_c\), \(w=t^2\), and \(c=t^4\), the leaf-weight product.

Orient the two length-two hub paths from \(x\) to \(y\). Their residues satisfy \(r_a+r_b=3\pmod4\). The four possibilities are \((0,3),(1,2),(2,1),(3,0)\), with weights \(w,w^3,w^3,w\). The vacuum normalizer is \((1+w^2)^2\). In this square, \(a\) belongs to the skeleton exactly when it belongs to the terminal core, namely when \(r_a\ne0\). Hence

\[
\mathcal H_a^{\rm sk}(G_\square)
=\mathcal H_a^{\rm core}(G_\square)
=\frac{2cw(1+2w^2)}{(1+w^2)^2}
<2cw.
\tag{23}
\]

Deleting \(b\) leaves the single charged path through \(a\), for which both masses and the deficit equal \(2cw=2t^6\). The strict difference is \(2t^{14}/(1+t^4)^2\).

To make this deletion an admissible neutral-branch deletion at \(a\), fix an integer \(n\ge3\) and add two internally disjoint paths from \(a\) to \(b\). The first, in the plane \(z=0\), follows the straight coordinate segments through

\[
a\longrightarrow(1,-n,0)\longrightarrow(-n,-n,0)
\longrightarrow(-n,1,0)\longrightarrow b,
\]

and has length \(4n+2\). The second follows

\[
a\longrightarrow(1,0,-n)\longrightarrow(1,1,-n)
\longrightarrow(0,1,-n)\longrightarrow b,
\]

with the first and last segments vertical, and has length \(2n+2\). Take the induced graph \(G_n\) on these paths and the eight fixed square-and-source vertices. There are no additional edges. The first path stays outside the square except at its endpoints; the second has negative \(z\), with only its endpoint columns adjacent to the upper plane. The columns have horizontal distance two, and its bottom corner is separated from the upper graph because \(n\ge3\). The four leaves have positive or outward coordinates and meet no new path. These separations also exclude edges between the two added path interiors.

All present edges retain coupling \(\beta_c\). Contracting unmarked degree-two path interiors replaces their tangent weights by
\(s_n=t^{4n+2}\) and \(u_n=t^{2n+2}\). The two occupation masses are continuous functions of these two parameters at \((0,0)\): their numerators are finite sums over the fixed contracted residue graph, with the appropriate skeleton or core-membership indicator, and their common vacuum denominator is positive there. Contracting such interiors preserves membership of \(a\) in the terminal core. Although the two indicators may differ in \(G_n\), they agree in its zero-parameter square limit. Therefore, for both \(j\in\{{\rm sk},{\rm core}\}\),

\[
\mathcal H_a^j(G_n)
\longrightarrow\frac{2cw(1+2w^2)}{(1+w^2)^2}
<Q_D=2cw,
\tag{24}
\]

where \(D=G_n\setminus B_n\) and \(B_n\) is the union of both added paths with \(a\) removed, including \(b\). The graph \(D\) is the same single-path source tree for every \(n\).

Let \(\mathcal B_n\) be the complete branch record with residue one on the first added path and residue three on the second, both oriented from \(a\) to \(b\), and zero residues on \(bx,by\). The set \(B_n\) is connected after deleting \(a\), contains no source, and has no other active crossing edge. Its divergence vanishes everywhere, including at \(a\), and its positive record weight is \(t^{6n+4}\). Thus it is an admissible neutral branch at \(a\). Under the charged law this record forces the remaining charged path to pass through \(a\), so \(a\) belongs to both the skeleton and terminal core.

Applying the exact masses (2) to this record gives

\[
\boxed{
\frac{\rho_{G_n}(\mathcal B_n\mid a\in K)}
{\nu_{G_n}^0(\mathcal B_n)}
=\frac{Q_D}{\mathcal H_a^{\rm sk}(G_n)}>1,
\qquad
\frac{\rho_{G_n}(\mathcal B_n\mid a\in A)}
{\nu_{G_n}^0(\mathcal B_n)}
=\frac{Q_D}{\mathcal H_a^{\rm core}(G_n)}>1
}
\tag{25}
\]

for every sufficiently large finite \(n\). The four source locations and weights remain fixed throughout. This refutes coefficient-one comparisons of complete branch records after factoring out root occupation. Such a record includes zero-edge constraints, so (25) does not refute every conditional increasing-event, occupation-moment, radius-tail, or constant-factor estimate. It does exclude the direct record comparison that would replace a deterministic attachment count by the expected size of the terminal core.

## Scope and verification

The positive critical result controls neutral branches at fixed attachment vertices and the four sampled source endpoints. It does not control all neutral blocks attached to an adaptive terminal core, nor excursions lying within a retained source-bearing block. The core factorization and entropy identity are exact finite-graph statements for arbitrary fixed four source weights, including the original smooth lattice profiles. The point-source calibration isolates a failure of the proposed universal conditional comparison; it neither disproves an averaged core response screen nor gives a counterexample specific to the full homogeneous infinite critical state.

The actual critical terminal core is nevertheless defined by pruning the already constructed finite critical source skeleton and inherits its total-variation convergence. No global separation-conditioned exterior flow is constructed or needed for the fixed-attachment theorem. No positive critically normalized fourth amplitude follows from these results.

The full source derivations are retained in [neutral-branch-domination.md](../msg/neutral-branch-domination.md), [source-core-factorization.md](../msg/source-core-factorization.md), and [neutral-root-conditioning-obstruction.md](../msg/neutral-root-conditioning-obstruction.md). The coordinating author reconstructed the record comparison, inclusion moments, zero-charge coefficient count, critical passage, block-cut fiber, theta polynomials, strict mean sign, and the square limit and admissible branch record in (23)–(25). An independent exact nearest-neighbor edge-set check confirmed the displayed 44-vertex induced cubic graph. No numerical scan, retuning of the original smooth source profiles, navigation edit, or commit is used.

The [independent written audit](../msg/source-core-pruning-review.md) passed the complete canonical proof and all three source manuscripts, including the final setup, normalization, and scope clarifications. The research lead separately read all four proof files and reconstructed both induced cubic examples, the record comparisons, and the entropy identities. The lead also read the credited finite free-graph screen and its reflected-current proof, confirming the diagonal marked case, the factor two, and the exterior GKS passage. No unresolved correction remains.
