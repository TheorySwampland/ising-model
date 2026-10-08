# Even-current components have logarithmic size

Research date: 2026-10-08. For the four original smooth nonnegative profiles with disjoint compact supports, every connected component of the occupied even-current edges inside the actual critical collision component has at most \(C\log R\) vertices, with probability at least \(1-C/R\). This strengthens the [previous distance estimate](residue-parity-response.md) to a cardinality and simple-path estimate. Contracting these components reduces the remaining problem to an odd-edge multigraph with logarithmically bounded vertex size and degree. The number and geometry of its odd edges remain uncontrolled.

## Statement

Retain \(w_{i,R}(x)=b_Rf_i(x/R)\), where the four fixed nonzero \(f_i\in C_c^\infty(\mathbb R^3)\) are nonnegative and have pairwise disjoint compact supports, and \(b_R>0\) is arbitrary. Use the prescribed nearest-neighbor critical free state and the actual law \(\nu_R\) of the collision component \(K\) and its internal total-current record \(k\), constructed in [four-charge-flow.md](four-charge-flow.md). Set
\[
E_{\rm ev}(k)=\{e\subset K:k_e\in\{2,4,6,\ldots\}\},
\qquad
B(k)=\{e\subset K:k_e\text{ is odd}\}.
\tag{1}
\]
The graph \((V(K),E_{\rm ev}(k))\) includes isolated vertices. Write \(C_{\rm ev}(z)\) for the component of \(z\) in this graph and
\[
\mathcal B_K=\{z\in K:z\text{ is incident to an edge of }B(k)\}.
\]
Edges of multiplicity zero are absent from both graphs.

There are constants \(C,R_0\), depending only on the fixed profiles and model, such that for all \(R\ge R_0\), all \(z\in\mathbb Z^3\), and all integers \(n\ge1\),
\[
\boxed{\quad
\nu_R\bigl(z\in K,\ |C_{\rm ev}(z)|\ge n\bigr)
\le CR^3e^{-n/500}.
\quad}
\tag{2}
\]
In particular, with the nonoptimized explicit choice
\[
L_R=\lceil10000\log R\rceil,
\qquad
\mathcal G_R=\{\max_{z\in K}|C_{\rm ev}(z)|\le L_R\},
\]
\[
\boxed{\qquad \nu_R(\mathcal G_R)\ge1-C/R. \qquad}
\tag{3}
\]
The estimate retains the original profiles, their independent endpoint weights, and the exact joining normalizer. No continuum fourth-amplitude assumption or numerical estimate of \(\beta_c\) enters.

## Critical coupling bound

Normalize the Ising weight as \(\exp(\beta\sum_{\{x,y\}}\sigma_x\sigma_y)\), with each nearest-neighbor pair counted once. The original [Fröhlich–Simon–Spencer paper, §2 and Theorem 3.1](https://math.caltech.edu/SimonPapers/65.pdf) uses this normalization, with \(J=\beta\). Its \(N=1\) infrared sum rule gives
\[
\beta_c\le\frac{I(3)}2=\frac{G_{\rm SRW}(0)}6,
\qquad
I(3)=\frac1{(2\pi)^3}
\int_{[-\pi,\pi]^3}
\frac{dp}{\sum_{j=1}^3(1-\cos p_j)}.
\tag{4}
\]
Here \(G_{\rm SRW}(0)=\sum_{m\ge0}\mathbb P_0(S_m=0)=3I(3)\) for simple random walk on \(\mathbb Z^3\). The theorem gives positive long-range order whenever \(\beta>I(3)/2\), which implies the displayed upper bound on the critical inverse temperature.

The exact unit-flow calculation below proves
\[
G_{\rm SRW}(0)\le95/48,
\qquad
\beta_c\le95/288<1/3.
\tag{5}
\]
For the positive series of \(\cosh(2/3)-1\), the first term is \(2/9\), and the ratio of each subsequent term to its predecessor is at most \(1/27\). Hence
\[
\cosh(2/3)\le1+\frac{2/9}{1-1/27}=\frac{16}{13},
\qquad
\boxed{\quad p_{\rm ev}:=1-\operatorname{sech}(2\beta_c)\le\frac3{16}.\quad}
\tag{6}
\]
In particular \(5p_{\rm ev}\le15/16<1\). This stronger coupling bound is needed for cardinality domination; the earlier plane comparison by itself only controlled \(5\tanh^2\beta_c\).

## Conditional support law

Work first in a finite free box \(G\) at \(\beta_c\). Use the auxiliary law from [the parity derivation](../msg/residue-parity-response.md): choose the four endpoints \(\mathbf x=(x_1,\ldots,x_4)\) with weight
\[
\frac{\prod_iw_{i,R}(x_i)\langle\sigma_{x_1}\sigma_{x_2}
\sigma_{x_3}\sigma_{x_4}\rangle_G}{\mathcal M_{4,R,G}},
\qquad
\mathcal M_{4,R,G}=\langle M_1M_2M_3M_4\rangle_G,
\]
then take two independent currents with sources \((S,\varnothing)\), where \(S=\{x_1,x_2,x_3,x_4\}\). Let \(b=k\bmod2\) and \(B=\{e:b_e=1\}\), now on the entire box. Conditional on \(\mathbf x,b\), the occupied even support \(\omega\subseteq E(G)\setminus B\) has weight
\[
2^{c(B\cup\omega)}
\prod_{e\in\omega}v,
\qquad v=\cosh(2\beta_c)-1.
\tag{7}
\]
This is the vacuum FK law with cluster weight two and all \(B\)-edges forced open. There is no residual source condition in (7).

For an edge \(e\notin B\), condition on every other edge of \(\omega\). If its endpoints are already connected through \(B\) and those other open edges, opening \(e\) leaves the cluster count unchanged. Otherwise it lowers that count by one. Therefore
\[
\mathbb P(e\in\omega\mid\omega\setminus\{e\},b,\mathbf x)
=
\begin{cases}
v/(1+v)=p_{\rm ev},&\text{endpoints connected},\\
v/(2+v)=\tanh^2\beta_c,&\text{endpoints disconnected}.
\end{cases}
\tag{8}
\]
Both values are at most \(3/16\). The same upper bound holds under any partial edge revelation, by averaging the full conditional probabilities. Sequential uniform-variable coupling thus gives stochastic domination of \(\omega\), on the original lattice edges, by independent Bernoulli bond percolation of density \(3/16\). Fill the omitted \(B\)-edges with further independent Bernoulli variables if desired; the even graph is still a subgraph of this independent percolation graph.

The original graph has maximum degree six throughout this comparison. No degree bound is asserted for the graph obtained by contracting \(B\), and no independence is asserted for the even edges under the source-joining condition.

## Exponential component tail

An independent percolation cluster of density \(p=3/16\) on a graph of maximum degree six is dominated in size by a branching exploration with root offspring \(\operatorname{Bin}(6,p)\) and all later offspring \(\operatorname{Bin}(5,p)\). Previously exposed vertices and missing edges only reduce the actual exploration.

Here is an explicit tail estimate. Put \(s=16/15\) and
\[
a=1-p+ps=\frac{81}{80},
\qquad
r=\frac{a^5}{s}
=\frac{52301766015}{52428800000}
\le\frac{499}{500}.
\tag{9}
\]
If the total progeny \(T\) is at least \(n\ge2\), the sum of the offspring counts of the first \(n-1\) explored individuals is at least \(n-1\). Exponential Markov inequality gives
\[
\mathbb P(T\ge n)
\le\frac{a^6}{s}\left(\frac{a^5}{s}\right)^{n-2}
=a r^{n-1}
\le2e^{-n/500}.
\tag{10}
\]
The last inequality follows from \(r\le499/500\le e^{-1/500}\) and \(a/r<2\); the same bound holds for \(n=1\). Consequently, uniformly in every finite box, endpoint tuple, total parity, and vertex \(z\),
\[
\mathbb P_{\rm aux}
\bigl(|C^\omega(z)|\ge n\mid b,\mathbf x\bigr)
\le2e^{-n/500}.
\tag{11}
\]
Here \(C^\omega(z)\) is the component using only the even occupied edges, not the forced odd edges.

## Joining and critical passage

Let \(E_4\) be the event that all four sources are in one total-support component. The exact switching identity gives
\[
\mathbb P_{{\rm aux},G}(E_4)
=\frac{D_{R,G}}{2\mathcal M_{4,R,G}},
\qquad
D_{R,G}=-\kappa_G(M_1,M_2,M_3,M_4).
\tag{12}
\]
Conditioning the auxiliary endpoint-and-total-current law on \(E_4\) returns the target law. If \(z\in K\), its full-box even component equals \(C_{\rm ev}(z)\): an occupied edge cannot leave its total-support component. Therefore (11) implies the finite-volume bound
\[
\nu_{R,G}\bigl(z\in K,\ |C_{\rm ev}(z)|\ge n\bigr)
\le
2\frac{2\mathcal M_{4,R,G}}{D_{R,G}}e^{-n/500}.
\tag{13}
\]
The factor in (12) must be retained; the Bernoulli comparison is not being applied directly to the conditioned target law.

At fixed \(R\), the event in (13) depends only on \(K\) and its internal current record. The established total-variation convergence of that record passes the left side to the actual critical law. The finite spin moments pass both normalizers, and the fixed-scale limiting denominator is positive. The previously proved retained-pair source-star estimate gives
\[
\frac{2\mathcal M_{4,R}}{D_R}
\le\frac{C}{Rm_R^2}
\le CR^3,
\tag{14}
\]
where \(m_R\ge cR^{-2}\) is the minimum correlation across the fixed source diameter. Its proof and the cancellation of the common factor \(b_R\) are recorded in [residue-parity-response.md](residue-parity-response.md#vacuum-exploration-and-the-joining-cost). Combining (13)–(14) proves (2). No infinite-volume law of the external odd graph is needed.

The existing full-component escape bound is
\[
\nu_R(K\not\subseteq\Lambda_{R^5})\le C/R.
\]
The cube contains \(O(R^{15})\) vertices. On its complement, apply (2) to each possible vertex, with \(n=L_R\). This gives
\[
\nu_R(\mathcal G_R^c)
\le C/R+CR^{18}e^{-L_R/500}
\le C/R+CR^{-2}
\le C'/R.
\tag{15}
\]
The stronger event \(\max|C_{\rm ev}|<L_R\) also follows from this union bound. The theorem uses the weaker integer formulation in (3).

## Odd-edge reduction

All statements in this section hold deterministically on \(\mathcal G_R\).

Contract each component of \((V(K),E_{\rm ev})\) to one vertex and retain every odd edge, including loops and parallel edges. The resulting connected multigraph has only odd edges. Each contracted vertex represents at most \(L_R\) original vertices, has original lattice diameter at most \(L_R-1\), and has degree at most \(6L_R\), with loops counted twice.

The degree parity of a contracted vertex is the parity of the number of original marked endpoints in its component. Indeed, the odd-edge degree of an original vertex is congruent to its total-current degree, so its parity is the indicator of membership in \(S\); summing over a contracted component counts internal odd edges twice. This contraction controls vertex size and degree but leaves open the number of odd edges and the diameter of the resulting graph.

For any finite tree \(T\subseteq K\), let \(N_{\rm odd}(T)\) denote its number of odd-current edges. Removing those edges leaves exactly \(N_{\rm odd}(T)+1\) components. Each is an even-edge tree contained in one component of \(E_{\rm ev}\), and hence has at most \(L_R\) vertices. Thus
\[
\boxed{\qquad |V(T)|\le L_R\bigl(N_{\rm odd}(T)+1\bigr).\qquad}
\tag{16}
\]
In particular a simple path \(P\subseteq K\) with \(m\) odd edges satisfies
\[
|E(P)|\le L_R(m+1)-1.
\tag{17}
\]
Every maximal even run of such a path has at most \(L_R-1\) edges. This controls geometric path length; it does not bound repeated traversals or the total current multiplicity on an edge.

There is also an actual short-bridge version of the odd-component chain. Form a graph whose vertices are the connected components of \(B(k)\) inside \(K\), joining two distinct such components whenever a path of occupied even edges connects them. This graph is connected: map any total-support path to its successive odd components and intervening even runs. Whenever such an even connection exists, a simple path inside its even component has at most \(L_R-1\) edges. Thus all chain links can be chosen to be occupied even paths of logarithmic length. The number of links and the number of intermediate vacuum odd components remain unrestricted.

## Occupation transfer

Every even component inside \(K\) contains a vertex of \(\mathcal B_K\). Otherwise it would have no incident odd edge, so connectedness would force it to be all of \(K\), contradicting the four nonempty current sources. Choose one such representative for each even component. Distinct components have distinct representatives, and each representative receives at most \(L_R\) original vertices. Every assigned vertex lies within distance \(L_R-1\) of its representative.

For every finite set \(V\), simultaneously on \(\mathcal G_R\),
\[
\boxed{\qquad
|K\cap V|
\le L_R\,|\mathcal B_K\cap V^{+L_R}|,
\qquad
V^{+L}=\{z:\operatorname{dist}_\infty(z,V)\le L\}.
\qquad}
\tag{18}
\]
The same assignment shows that \(K\) is within \(L_R\) of \(\mathcal B_K\). Unlike a distance-only assignment, (18) loses one factor of \(L_R\), rather than \(L_R^3\).

For the previously constructed compact source-excluding thermal shell \(V_R\), the [critical contact theorem](../msg/fourth-monotone-contact.md) states
\[
\nu_R\bigl(|K\cap V_R|>c_0\log R/\kappa_R\bigr)
\ge1-CR^{-2}.
\]
Combining this with (3), (18), and \(L_R\le C\log R\) gives the improved odd-occupation conclusion
\[
\boxed{\qquad
\nu_R\left(
|\mathcal B_K\cap V_R^{+L_R}|
\ge\frac{c}{\kappa_R}
\right)\ge1-C/R.
\qquad}
\tag{19}
\]
The parameter \(\kappa_R\) and all four probes are unchanged. Since \(L_R/R\to0\), the enlarged shell remains in a fixed compact physical region separated from the source supports. No growth rate for \(1/\kappa_R\) is inferred.

The later [weighted occupation transfer](mixed-profile-odd-occupation.md) removes this multiplicative logarithmic loss for a chosen deterministic target family. With the same four profiles and thermal staircase, it proves total-odd occupation \(>\log R/(726\tau_R)\) in a logarithmically enlarged shell with probability \(1-O(R^{-2})\), where \(\tau_R/\kappa_R\) tends to a positive constant. This uses a credited finite exploration exponential bound and an additive joining cost; it does not replace the simultaneous all-window geometric event in (18) or control long odd chains.

## Exact unit-flow calculation

Give each nearest-neighbor lattice edge unit conductance. Choose an orthant sign vector uniformly from \(\{\pm1\}^3\). Within that orthant, run a monotone walk from the origin: at absolute coordinate counts \((a,b,c)\), with \(n=a+b+c\), increment coordinate \(i\) with probability \((n_i+1)/(n+3)\). Its distribution on the nonnegative compositions of \(n\) is uniform:
\[
P_n(a,b,c)=p_n:=\frac{2}{(n+1)(n+2)}.
\tag{20}
\]
For induction, the incoming mass at a composition \((a,b,c)\) of \(n+1\) is \(p_n(a+b+c)/(n+3)=2/[(n+2)(n+3)]\): the three incoming transitions contribute the factors \(a,b,c\), whose sum is \(n+1\).

Average these path laws over the eight orthants. Orient every lattice edge away from the origin in \(\ell^1\) distance, and let \(\theta(e)\) be its traversal probability. The paths cross each level once. Thus the flow has divergence one at the origin and zero at every other vertex.

Here is the complete energy count, with \(N=n+1\). Consider edges in coordinate direction one, starting at absolute counts \((a,b,c)\), \(a+b+c=n\). Put
\[
k_e=1+\mathbf1_{\{b>0\}}+\mathbf1_{\{c>0\}}.
\]
There are \(2^{k_e}\) distinct signed edges associated with these counts, and each has flow
\[
2^{-k_e}p_n\,\frac{a+1}{n+3}.
\]
The fixed sign of the first coordinate is determined by the outward edge even when \(a=0\); a zero coordinate among \(b,c\) permits two orthant choices with the same lattice edge. This accounts for all orthant overlaps.

Write
\[
F_m=\sum_{b+c=m}2^{-\mathbf1_{\{b>0\}}-\mathbf1_{\{c>0\}}.
\]
Then \(F_0=1\), while \(F_m=(m+3)/4\) for \(m\ge1\). Summing the squared edge flows over the three directions gives the energy between levels \(N-1\) and \(N\):
\[
\begin{aligned}
\mathcal E_N
&=\frac{3p_{N-1}^2}{2(N+2)^2}
\sum_{a=0}^{N-1}(a+1)^2F_{N-1-a},\\
\sum_{a=0}^{N-1}(a+1)^2F_{N-1-a}
&=\frac{(N+3)\sum_{j=1}^Nj^2-\sum_{j=1}^Nj^3+N^2}{4}\\
&=\frac{N(N^3+12N^2+29N+6)}{48},\\
\mathcal E_N
&=\frac{N^3+12N^2+29N+6}{8N(N+1)^2(N+2)^2}.
\end{aligned}
\tag{21}
\]
In particular \(\mathcal E_1=1/6\) and \(\mathcal E_2=5/96\). The exact identity
\[
\frac1{3N(N+1)}-\mathcal E_N
=\frac{(N-1)^2(5N+14)}
{24N(N+1)^2(N+2)^2}
\tag{22}
\]
is nonnegative, and its value at \(N=2\) is \(1/288\). Hence
\[
\sum_{N\ge1}\mathcal E_N
\le\frac13-\frac1{288}
=\frac{95}{288}.
\tag{23}
\]

To avoid an assumption about infinite networks, stop the flow on the \(\ell^1\) sphere of radius \(m\). The finite-network Thomson principle bounds the effective resistance from zero to that sphere by \(\sum_{N=1}^m\mathcal E_N\). The killed simple-random-walk Green function at zero equals six times this resistance: the effective conductance is the origin conductance six times the probability of hitting the sphere before the next return, and the number of visits to zero before exit is geometric with that success probability. Monotone convergence of these killed Green functions gives
\[
G_{\rm SRW}(0)
\le6\sum_{N\ge1}\mathcal E_N
\le95/48.
\tag{24}
\]
This proves (5) using only exact arithmetic and the stated infrared theorem.

## Verification and scope

The [independent actual-file review](../msg/even-current-component-review.md) passed all 24 equations and every geometric consequence without a mathematical correction. It reconstructed the conditional support comparison, exact unit-flow algebra, joining and critical-record transfer, tail constants, contraction, path estimate, and occupation transfer. The original infrared-bound normalization and theorem were checked directly, including visual inspection of the source pages.

The research lead separately read and reconstructed the complete manuscript, including the zero-coordinate orthant overlaps, energy polynomial and summation, rational coupling threshold, branching constant, joining normalization, global union, contraction, and occupation consequence. That review also independently checked the original paper's single-count Hamiltonian and Theorem 3.1 normalization and passed without correction.

The new estimate bounds the full cardinality of every even-support component inside \(K\), and gives logarithmic overhead for simple paths and improved odd occupation. It does not control long chains or cycles in the remaining odd graph, establish source-scale tightness, improve the full-component escape exponent, or prove a positive continuum fourth deficit. No source retuning, numerical critical-temperature input, navigation edit, or commit was used.
