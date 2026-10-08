# Terminal core factorization and its exterior law

Research date: 2026-10-08. Pruning neutral pendant blocks from the four-charge residue skeleton has an exact finite factorization. Its exterior is a vacuum residue flow conditioned not to join distinct core vertices. That condition cannot be replaced by an ordinary induced-complement law or by its GKS comparison: a uniform-coupling induced cubic graph gives a strictly larger conditional exterior edge-degree mean than the full vacuum mean. The exact entropy chain rule survives, but the nonnegative deletion-mean bound from [critical-response-localization.md](../work/critical-response-localization.md) does not survive this substitution.

## The terminal block core

Work in a finite free zero-field ferromagnetic graph \(G=(V,E)\). Orient the edges, put \(t_e=\tanh J_e\), and use the residue-flow weights

\[
w_t(r)=\prod_{e\in E}t_e^{h(r_e)},\qquad
h(0)=0,\quad h(1)=h(3)=1,\quad h(2)=2.
\tag{1}
\]

Four nonnegative source weights \(w_1,\ldots,w_4\) have pairwise disjoint supports and remain fixed. For an ordered tuple \(\boldsymbol x\), put \(p_{\boldsymbol x}=\sum_i\mathbf1_{x_i}\), and sum the original product \(\prod_iw_i(x_i)\) over flows with divergence \(-p_{\boldsymbol x}\pmod4\). The [four-charge representation](../work/four-charge-flow.md) identifies this joint tuple-and-flow law with the original collision-conditioned mixture. Its unnormalized mass is denoted by \(\mathcal A_t\), its vacuum normalizer by \(\Psi_{0,t}(G)\), and its mixed deficit is \(Q_t=2\mathcal A_t/\Psi_{0,t}(G)\).

Assume \(\mathcal A_0>0\), where subscript zero denotes the original reference couplings. The finite cooling below preserves this positivity because every allowed configuration retains the same positive weight support.

Every positively weighted tuple has four distinct marks. Charge conservation forces them into one component \(K\) of the graph of nonzero residues. Form the block-cut tree of that occupied component, treating a bridge as a two-vertex block. A marked articulation vertex marks its articulation node; any other marked vertex marks its unique block node. Take the minimal subtree connecting the marked nodes. Let \((A,F)\) be the union of the edges and vertices of its block nodes, together with the marked articulation vertices. This is the terminal block core. It contains all four marks and is connected.

The core record is

\[
\mathcal C=(\boldsymbol x,A,F,r|_F).
\tag{2}
\]

The nonzero residues on \(F\) are retained, not just its vertex set. All other occupied blocks in the source component are neutral pendant branches of its block-cut tree. This pruning is defined from the sampled occupied graph; it is not a decomposition of the fixed underlying graph \(G\).

## Exact conditioned exterior

For a feasible core record, delete only its edge set and keep all vertices:

\[
G_F=(V,E\setminus F).
\]

Let \(\mathsf S_A\) be the event that every occupied component of a residue field on \(G_F\) contains at most one vertex of \(A\). Equivalently, no two distinct core vertices are connected by nonzero exterior residues. Define the constrained vacuum partition function

\[
\Theta_{\mathcal C}(t)=
\sum_{\substack{s\in(\mathbb Z/4\mathbb Z)^{E\setminus F}\\
\operatorname{div}s=0}}
\left(\prod_{e\notin F}t_e^{h(s_e)}\right)
\mathbf1_{\mathsf S_A}(s).
\tag{3}
\]

It depends on the geometric record through \(A,F\). It is positive because the zero flow is admissible. Let \(\nu_{\mathcal C,t}^{\rm sep}\) be the normalized law in (3).

**Finite factorization.** Conditional on the complete terminal core record \(\mathcal C\), the exterior residue field has law \(\nu_{\mathcal C,t}^{\rm sep}\). In particular,

\[
\boxed{
\mathbb P_t(\mathcal C)
=\frac{
\left(\prod_iw_i(x_i)\right)
\left(\prod_{e\in F}t_e^{h(r_e)}\right)
\Theta_{\mathcal C}(t)}
{\mathcal A_t}.
}
\tag{4}
\]

Here and below conditional laws are taken only at records with positive full probability, equivalently positive weight in (4).

To prove the assertion, first use the block-cut tree. Removing its terminal-spanning part leaves branches that attach to the retained core at one articulation vertex. Distinct such branches cannot connect through exterior occupied edges; otherwise their nodes would form a second route in the block-cut tree and the corresponding block would belong to the core. Thus every occupied component of the exterior edge set intersects \(A\) in at most one vertex. Vacuum components disjoint from the original source component also satisfy this condition.

Each exterior component is charge-free away from its possible attachment vertex, since all four source marks lie in \(A\). Summing its divergence over the vertices other than that attachment forces its divergence there to vanish as well. Consequently the exterior field has zero divergence everywhere. The retained core carries the entire original charge vector.

Conversely, take the fixed core field and any zero-divergence field on \(G_F\) satisfying \(\mathsf S_A\). Every exterior occupied component is disjoint from the core or meets it at one vertex. Adding such a component can only add neutral pendant blocks. It neither merges two retained blocks nor puts an additional block on a route joining the marked nodes. The terminal core is therefore still exactly \(\mathcal C\).

This proves equality of the conditional fiber with (3). Edge weights multiply across \(F\) and \(E\setminus F\), proving (4). The argument retains the original ordered tuple and its four independent source weights.

The exterior is generally not the vacuum law on \(G\setminus A\). It may contain cycles passing through one retained core vertex. It also generally does not factor into independent attachments rooted at the different core vertices: candidate attachments can share exterior vertices or edges, and \(\mathsf S_A\) forbids the connections that would join their roots.

## Cooling and entropy

Cool a fixed finite window \(W\) through \(t_e(u)=t_e(0)e^{-u}\), \(u\ge0\), leaving other tangent parameters fixed. The window couplings are initially positive. Let \(\pi_u\) be the joint terminal-core record law, and write

\[
T_{\mathcal C,W}=\sum_{e\in F\cap W}h(r_e),\qquad
\Phi_{\mathcal C}^{\rm sep}(u)=
\frac{\Theta_{\mathcal C}(t(u))}{\Theta_{\mathcal C}(t(0))},
\qquad
\Phi_0^G(u)=\frac{\Psi_{0,t(u)}(G)}{\Psi_{0,t(0)}(G)}.
\]

Summing (4) gives the exact normalized ratio

\[
\boxed{
\frac{Q_\tau}{Q_0}
=\mathbb E_{\pi_0}\left[
e^{-\tau T_{\mathcal C,W}}
\frac{\Phi_{\mathcal C}^{\rm sep}(\tau)}{\Phi_0^G(\tau)}
\right].
}
\tag{5}
\]

Let \(M_0^G(u)\) be the full vacuum mean of \(\sum_{e\in W}h(r_e)\), and let \(M_{\mathcal C}^{\rm sep}(u)\) be the mean of \(\sum_{e\in W\setminus F}h(s_e)\) under the conditioned exterior law. Then

\[
\frac{d}{du}\log
\frac{\Phi_{\mathcal C}^{\rm sep}(u)}{\Phi_0^G(u)}
=M_0^G(u)-M_{\mathcal C}^{\rm sep}(u).
\tag{6}
\]

The right side need not be nonnegative. The explicit example below makes it strictly negative.

The entropy identity nevertheless remains exact. Let \(\rho_u\) be the original full joint source-tuple and residue-flow law and \(\nu_{0,u}^G\) the full vacuum law. Put

\[
B_p(\tau)=D(\rho_0\Vert\rho_\tau),\quad
B_0^G(\tau)=D(\nu_{0,0}^G\Vert\nu_{0,\tau}^G),\quad
B_{\mathcal C}^{\rm sep}(\tau)
=D(\nu_{\mathcal C,0}^{\rm sep}\Vert\nu_{\mathcal C,\tau}^{\rm sep}),
\]
\[
L(\tau)=\log(Q_0/Q_\tau),\qquad
\delta_0=-\left.\partial_u\log Q_u\right|_{u=0}.
\]

The chain rule and the exponential-family identity yield

\[
B_p(\tau)=D(\pi_0\Vert\pi_\tau)
+\mathbb E_{\pi_0}B_{\mathcal C}^{\rm sep}(\tau),
\]
\[
\boxed{
L(\tau)=\tau\delta_0
+\mathbb E_{\pi_0}\left[B_0^G(\tau)-B_{\mathcal C}^{\rm sep}(\tau)\right]
-D(\pi_0\Vert\pi_\tau).
}
\tag{7}
\]

All relative entropies here are finite-graph relative entropies on unchanged supports. In particular, the endpoint mixture is part of \(\pi_u\), with its original weights, rather than a separately normalized choice.

For a fixed record set \(A_{\mathcal C}(u)=M_0^G(u)-M_{\mathcal C}^{\rm sep}(u)\). Directly centering the two degree transforms gives

\[
B_0^G(\tau)-B_{\mathcal C}^{\rm sep}(\tau)
=\tau A_{\mathcal C}(0)-\int_0^\tau A_{\mathcal C}(u)\,du.
\tag{8}
\]

Unlike the full-skeleton complement formula, (8) cannot discard its integral using a nonnegative sign. The distinction is the separation conditioning in (3).

## An induced cubic graph

The obstruction uses a fixed graph and four fixed unit point weights. All its present edges have the same coupling \(\beta>0\) at the comparison point; thus it applies also when that coupling is \(\beta_c(\mathbb Z^3)\).

Set

\[
a=(0,0,0),\quad b=(2,0,0),\quad
v=(1,2,0),\quad w=(1,-2,0).
\]

There are three internally disjoint length-six paths from \(a\) to \(b\):

\[
\begin{aligned}
P_+:\;&a,(0,1,0),(0,2,0),v,(2,2,0),(2,1,0),b,\\
P_-:\;&a,(0,-1,0),(0,-2,0),w,(2,-2,0),(2,-1,0),b,\\
P_0:\;&a,(0,0,1),(0,0,2),(1,0,2),(2,0,2),(2,0,1),b.
\end{aligned}
\tag{9}
\]

Join \(v\) to \(w\) by the path \(C\) that descends in the column \((1,2,z)\) from \(z=0\) to \(z=-10\), follows \((1,y,-10)\) from \(y=2\) to \(y=-2\), and ascends in the column \((1,-2,z)\) to \(z=0\). Equivalently, its vertex set is
\[
\{(1,2\varepsilon,z):\varepsilon\in\{-1,1\},\ z\in\{-10,-9,\ldots,0\}\}
\ \cup\
\{(1,y,-10):y\in\{-2,-1,0,1,2\}\},
\]
with the two corner vertices counted once. Its length is \(10+4+10=24\).

Attach source leaves

\[
x_1=(1,3,0),\quad x_2=(1,2,1)
\quad\text{to }v,\qquad
x_3=(1,-3,0),\quad x_4=(1,-2,1)
\quad\text{to }w.
\tag{10}
\]

The graph is the induced nearest-neighbor graph on precisely the vertices just listed. It has 44 vertices and 46 edges. Its edges are exactly the consecutive path edges and the four leaf edges. Indeed, non-endpoint vertices of \(P_+\) and \(P_-\) have opposite nonzero \(y\)-coordinates and are at distance at least two. Their non-endpoint distances from \(P_0\), except through \(a,b\), are also at least two: the upper paths have \(z=0\), while \(P_0\) has \(y=0\) and positive \(z\). The interior of \(C\) has negative \(z\); its two columns meet the upper graph only at \(v,w\), and its bottom segment has no additional neighbor in either column away from the designated corners. Each leaf in (10) is adjacent only to its designated hub. These coordinate separations also exclude extra edges between different pieces. Thus no missing-edge convention is used in the example.

Take the core record \(\mathcal C_*\) whose retained edges are \(C\) and the four leaf edges. The leaf residues are forced by their charges, and every edge of \(C\) has residue two. This record has positive weight: the zero exterior flow is admissible. Its terminal block core is the indicated tree.

After those core edges are removed, the only nontrivial exterior graph is the theta graph \(P_+\cup P_-\cup P_0\). The other core vertices and the source leaves are isolated. The constraint \(\mathsf S_A\) is exactly that \(v\) and \(w\) are not joined in the exterior occupied graph.

## Exact mean comparison

Write \(t=\tanh\beta\) and \(x=t^6\). Each upper or lower theta path has tangent product \(x\). Allow the product on \(P_0\) to be \(c\); it equals \(x\) at the uniform comparison point. The product along \(C\) is

\[
y=t^{24}=x^4.
\tag{11}
\]

On an internally unmarked path, zero divergence forces a constant residue along its oriented edges. Let \(r_+,r_-,r_0\) be these three theta residues, oriented from \(a\) to \(b\). Vacuum conservation says \(r_++r_-+r_0=0\pmod4\). The separation constraint excludes precisely the configurations with both \(r_+\ne0\) and \(r_-\ne0\).

The allowed configurations are therefore the zero flow and the two families

\[
(k,0,-k),\qquad(0,k,-k),\qquad k\in\{1,2,3\}.
\]

Each family contributes \(2xc+x^2c^2\). The constrained exterior partition function, with its isolated vertices suppressed, is exactly

\[
\boxed{\Theta_{\mathcal C_*}(c)=1+4xc+2x^2c^2.}
\tag{12}
\]

For the full vacuum, all four source-leaf edges are bridges and have residue zero. Collapse the internal degree-two vertices of the other paths. The resulting four-vertex graph on \(a,b,v,w\) has weights \(\sqrt x\) on \(av,vb,aw,wb\), weight \(c\) on \(ab\), and weight \(y\) on \(vw\). Its Ising parity polynomial is

\[
Z_{\rm par}(c)=1+x^2+2xc+2xy+2xyc.
\tag{13}
\]

This follows by listing its eight even edge subsets: the empty subset, its four triangles, and its three four-cycles. The vacuum residue normalizer is \(Z_{\rm par}(c)^2\). There are no omitted path prefactors in these residue or parity polynomials: summing a degree-two path replaces its tangent variables by their product.

Choose the window to consist of the middle edge

\[
e=\{(0,0,2),(1,0,2)\}\subset P_0.
\]

It misses all sources and all edges of \(\mathcal C_*\). Its residue degree equals the degree of \(r_0\). Differentiating with respect to the logarithm of its tangent is the same as applying \(c\partial_c\). Equations (12)–(13) give, at \(c=x\),

\[
\boxed{
M_{\mathcal C_*}^{\rm sep}(0)
=\frac{4x^2(1+x^2)}{1+4x^2+2x^4},
\qquad
M_0^G(0)
=\frac{4x^2(1+y)}{1+3x^2+2xy(1+x)}.
}
\tag{14}
\]

For general \(y>0\), the difference has the sign of
\[
x^4-y(1-2x+2x^2-2x^3).
\]
At the actual induced-graph value \(y=x^4\), its exact value is

\[
\boxed{
M_{\mathcal C_*}^{\rm sep}(0)-M_0^G(0)
=\frac{8x^7(1-x+x^2)}
{(1+4x^2+2x^4)\,[1+3x^2+2x^5(1+x)]}>0,
\qquad 0<x<1.
}
\tag{15}
\]

Thus the constrained exterior mean is strictly larger than the full vacuum mean, not merely larger than a vacuum mean after deleting the core vertices. The source leaf factors are fixed and cancel in the conditioning. The same four source locations and weights are used throughout.

Cool only the chosen edge through \(t_e(u)=te^{-u}\), so \(c(u)=xe^{-u}\), leaving the other edges at \(\beta\). The internal core count \(T_{\mathcal C_*,W}\) is zero. By (6) and (15),

\[
\left.\frac{d}{du}\log
\frac{\Phi_{\mathcal C_*}^{\rm sep}(u)}{\Phi_0^G(u)}
\right|_{u=0}<0.
\]

The quotient therefore lies below one for all sufficiently small positive \(u\). This is a strict failure of the pointwise exterior-quotient comparison used for the full residue skeleton.

There is also a direct entropy consequence. Both centered entropies in (8) are \(O(\tau^2)\) at zero, whereas \(A_{\mathcal C_*}(0)<0\). Hence, for sufficiently small \(\tau>0\),

\[
B_0^G(\tau)-B_{\mathcal C_*}^{\rm sep}(\tau)
>\tau A_{\mathcal C_*}(0).
\tag{16}
\]

The previous pointwise mean-deletion upper bound fails when its induced complement is replaced by this terminal-core exterior. The exact identity (7) remains valid.

## Scope

Equations (3)–(7) give the correct finite factorization and entropy chain rule after pruning sampled neutral pendant blocks. The induced cubic example proves that the new separation-conditioned exterior cannot inherit the old ordinary-domain GKS cancellation. It does not disprove every averaged response screen for a terminal core, and it is not a counterexample to a statement specific to the full homogeneous infinite critical lattice.

All exact identities retain four fixed independent nonnegative source weights; hence their finite applications include the original smooth disjoint lattice profiles. The calibration uses four fixed unit point weights solely to exhibit the conditional-law obstruction. The critical terminal-core record itself can be defined by pruning the already constructed finite critical internal skeleton and inherits its total-variation convergence. No global infinite exterior separation-conditioned flow law is asserted here.

The proof and the counterexample are analytic. No numerical scan, source-profile retuning, or repository navigation change is used.
