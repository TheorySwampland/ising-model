# Four-point transport, normalization loss, and an augmented-cluster obstruction

Research date: 2026-10-07. This note concerns finite, zero-field, ferromagnetic Ising models and their free-boundary limits. It proves a sharp source-displacement inequality, records a useful algebraic seed lower bound, and gives two exact counterexamples to natural normalized comparisons. None of these results supplies a scale-uniform four-point amplitude for the fixed critical model on \(\mathbb Z^3\).

## 1. Quantity and source convention

Let \(H=(V,E)\) be finite, with couplings \(K_e\ge0\), and write

\[
G_{xy}=\langle\sigma_x\sigma_y\rangle_H,\qquad
Q(a,b,c,d)=-u_4(a,b,c,d)
=G_{ab}G_{cd}+G_{ac}G_{bd}+G_{ad}G_{bc}
-\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle_H.
\tag{1.1}
\]

All labels are marked, so repeated labels cancel only in current source *sets*, not in the list of four observable insertions. For positive denominator define

\[
p_{ab|cd}=\frac{Q(a,b,c,d)}{2G_{ab}G_{cd}}.
\tag{1.2}
\]

The standard switching identity gives

\[
p_{ab|cd}=\mathbf P^{ab,cd}
\big[a\leftrightarrow c\text{ in }n_1+n_2\big]\in[0,1].
\tag{1.3}
\]

Here the currents are independent with the indicated parity sources, and \(a\triangle b\) denotes the source set even when \(a=b\). Equivalently, if

\[
Z_0=\sum_{\partial n=\varnothing}w(n),\qquad
w(n)=\prod_e K_e^{n_e}/n_e!,
\]

then the expression needed below is the *unnormalized* identity

\[
\frac{Q(a,b,c,d)}2
=\frac1{Z_0^2}
\sum_{\partial n_1=a\triangle b\atop\partial n_2=c\triangle d}
w(n_1)w(n_2)\,
\mathbf1_{\{a,b,c,d\text{ belong to one union component}\}}.
\tag{1.4}
\]

For distinct labels, (1.3) is Aizenman--Duminil-Copin [S1, (3.11)]. Repeated-label versions follow directly from (1.1): for example \(Q(a,a,c,d)=2G_{ac}G_{ad}\); switching identifies the same marked event. Formula (1.4) remains meaningful when a source partition sum vanishes, whereas (1.2) is then not defined.

## 2. Sharp source Harnack inequality

**Theorem 2.1.** For an edge \(e=\{x,y\}\), put \(t_e=\tanh K_e\). With arbitrary marked labels \(b,c,d\), including repetitions,

\[
\boxed{Q(y,b,c,d)\ge t_e Q(x,b,c,d).}
\tag{2.1}
\]

Interchanging \(x,y\) gives the reverse comparison. If both normalized expressions exist,

\[
\boxed{p_{yb|cd}\ge t_e^2p_{xb|cd}.}
\tag{2.2}
\]

Both constants are optimal among assertions valid for every finite ferromagnetic graph.

### Proof of the unnormalized statement

Fix all edge counts except those on \(e\) in (1.4). The source constraints, if compatible, prescribe parities \((s,r)\in\{0,1\}^2\) for \((n_1(e),n_2(e))\). Moving the first marked source from \(x\) to \(y\) changes \(s\) to \(1-s\), while leaving \(r\) unchanged. Every compatibility condition away from \(x,y\) is identical.

Write \(C=\cosh K_e\), \(S=\sinh K_e\), and let \(F\in\{0,1\}\) be the all-marked-points connection indicator after declaring \(e\) occupied. This indicator is the same for the old and new marked quadruples because an occupied \(e\) connects \(x\) and \(y\). If \(e\) is unoccupied, the relevant old or new indicator \(F_0\) satisfies \(0\le F_0\le F\).

The sum over the two counts on \(e\), for a fixed compatible parity pair, has the following factor:

| Parity of \((n_1(e),n_2(e))\) | Edge-summed connected weight |
| --- | --- |
| \((0,0)\) | \(F_0+(C^2-1)F=F_0+S^2F\) |
| \((1,0)\) or \((0,1)\) | \(SCF\) |
| \((1,1)\) | \(S^2F\) |

The four possible changes in the first parity give:

\[
\begin{array}{ll}
(0,0)\to(1,0):&SCF\ge t_e(F_0+S^2F),\quad F_0\le F,\\
(1,0)\to(0,0):&F'_0+S^2F\ge t_eSCF,\\
(0,1)\to(1,1):&S^2F=t_eSCF,\\
(1,1)\to(0,1):&SCF\ge t_eS^2F.
\end{array}
\tag{2.3}
\]

The common weight of the other edges is nonnegative. Summing proves (2.1), since the sourceless denominator \(Z_0^2\) has not changed. No bound on current multiplicities and no deletion of the original graph is involved. At \(K_e=0\), the assertion is simply nonnegativity and follows by continuity. The proof tracks marks, so it also covers source coincidences. \(\square\)

The two-point GKS inequality gives

\[
t_eG_{xb}\le G_{yb}\le t_e^{-1}G_{xb}
\tag{2.4}
\]

when \(t_e>0\): use \(G_{xy}\ge t_e\), then \(G_{yb}\ge G_{yx}G_{xb}\), and interchange \(x,y\). Combining the upper estimate in (2.4) with (2.1) proves (2.2). For zero coupling the normalized assertion, if defined, again reduces to nonnegativity.

### Sharpness and path form

If a marked source is moved from a vertex to a newly attached leaf with edge parameter \(t\), its four-point cumulant is multiplied by exactly \(t\). This follows from the conditional mean of the leaf spin, \(\mathbb E[\sigma_{\mathrm{leaf}}\mid\sigma_{\mathrm{root}}]=t\sigma_{\mathrm{root}}\). Thus the constant in (2.1) cannot increase.

On a chain with ordered distinct points \(a<b<c<d\) and equal edge parameter \(t\),

\[
Q(a,b,c,d)=2t^{(b-a)+2(c-b)+(d-c)},\qquad
p_{ab|cd}=t^{2(c-b)}.
\tag{2.5}
\]

Moving \(b\) one edge toward \(a\), while keeping it distinct from \(a\), multiplies \(Q\) by \(t\), increases \(G_{ab}\) by \(t^{-1}\), and multiplies \(p\) by exactly \(t^2\). Hence (2.2) is sharp even on a nearest-neighbor chain with distinct sources.

For any sequence of source moves, let \(T\) be the product of the crossed edge parameters, with multiplicity. Iteration yields

\[
Q(\text{new marks})\ge TQ(\text{old marks}),\qquad
p(\text{new marks})\ge T^2p(\text{old marks}),
\tag{2.6}
\]

where the second statement requires all relevant denominators to be positive. In particular, starting with all marks at \(v\), where \(Q(v,v,v,v)=2\), gives

\[
Q(x_1,x_2,x_3,x_4)
\ge2\sup_{v\in V}\prod_{i=1}^4\sup_{\gamma:v\leadsto x_i}
\prod_{e\in\gamma}\tanh K_e.
\tag{2.7}
\]

The paths in (2.7) need not be disjoint: they prescribe successive source moves on the same original model. If a positive-coupling path does not exist, its contribution is zero. On a tree, optimizing the weighted median of the four marked points makes (2.7) an equality: edges separating one mark from three occur once, and edges separating two marks from two occur twice, in the exponent of \(t_e\).

### Consequence for cross-scale transfer

For equal nearest-neighbor coupling \(\beta_c\), a deterministic displacement over distance of order \(R\) costs \((\tanh\beta_c)^{cR}\). Hence a chain of such estimates from scale \(R\) to scale \(2R\) gives only

\[
p_{2R}\ge \exp(-C R)\,p_R.
\tag{2.8}
\]

Iteration over dyadic scales still yields an exponential-in-final-distance lower bound. A polynomial number of alternative source configurations does not compensate that loss. The exact tree equality shows why improving the constant without using additional geometry cannot work for all graphs. The dimension of the ambient lattice has not entered the proof.

## 3. A stronger algebraic seed from a source-cluster deletion

There is a standard-correlation improvement over the deterministic-path seed. For all marked sites,

\[
\boxed{Q(a,b,c,d)\ge2G_{ab}G_{ac}G_{ad}.}
\tag{3.1}
\]

For distinct marks, apply [S1, Lemma A.1] to the source cluster \(C\) of \(c,d\). It gives the exact complement formula

\[
1-p_{ab|cd}
=\mathbb E^{cd,\varnothing}\left[
\mathbf1_{\{a,b\notin C\}}
\frac{G_{ab}^{H\setminus C}}{G_{ab}^H}\right]
\le \mathbf P^{cd,\varnothing}[a\notin C].
\tag{3.2}
\]

GKS gives the inequality. Switching [S1, (A.10)] gives

\[
\mathbf P^{cd,\varnothing}[a\in C]
=\frac{G_{ac}G_{ad}}{G_{cd}},
\tag{3.3}
\]

which proves (3.1). Zero denominators are handled in the unnormalized form or by continuity. If the center \(a\) is repeated, (3.1) follows with equality from \(Q(a,a,c,d)=2G_{ac}G_{ad}\). If two of \(b,c,d\) coincide, it reduces to a two-point GKS inequality; if all three coincide, it reduces to \(G_{ab}\le1\). Thus repetitions do not obstruct the next sum.

Let \(M=\sum_xw_x\sigma_x\), where \(w_x\ge0\), \(W=\sum_xw_x>0\), \(F_x=\sum_yw_yG_{xy}\), and \(V=\mathbb EM^2=\sum_xw_xF_x\). Summing (3.1), then using weighted Jensen, proves

\[
\boxed{
\delta(M):=\frac{-\kappa_4(M)}{2V^2}
\ge\frac{\sum_xw_xF_x^3}{V^2}
\ge\frac{V}{W^2}.}
\tag{3.4}
\]

The assertion is exact for equally weighted independent spins and for completely aligned spins. For a box magnetization, the last term is precisely the variance of its spin average. The statement holds before choosing a critical exponent. At criticality it is not a scale-uniform positive bound: if correlations tend to zero, the variance of the box spin average also tends to zero. Under a *separately proved* comparison \(G(R)\asymp R^{-q}\) for macroscopically separated sites, (3.1) gives only a lower bound of order \(R^{-q}\) for \(p\). No value of \(q\) is assumed here.

## 4. A chain refutes a uniform reverse augmented-cluster comparison

Take the chain with vertices \(-1,0,1,\ldots,L,L+1\), constant \(t=\tanh K\in(0,1)\), and four distinct marked sites \((-1,0,L,L+1)\). Write \(p=t^2\), using the plain letter only within this section. In the physical experiment, one current has sources \(\{-1,0\}\), and the other has sources \(\{L,L+1\}\).

Every edge in the central gap from \(0\) to \(L\) has even count in each current: deleting that edge leaves an even number of each current's sources on either side. On a tree these edge counts are independent. Their union edge is open with probability

\[
1-\frac1{\cosh^2K}=t^2=p.
\tag{4.1}
\]

All \(L\) gap edges must open for the physical source components to meet. Consequently

\[
\boxed{p_{-1,0|L,L+1}=p^L.}
\tag{4.2}
\]

Now form two *independent augmented experiments*: for each sourced current add its own independent sourceless current, and let \(S,T\) be the respective source clusters. Each augmented cluster extends into the gap through independent Bernoulli edges with the same parameter \(p\). Let \(A\) be the left cluster's number of initial open gap edges and \(B\) the right cluster's number of terminal open gap edges. Then

\[
\mathbf P(A=a)=(1-p)p^a\quad(0\le a<L),\qquad
\mathbf P(A=L)=p^L,
\tag{4.3}
\]

and \(A,B\) are independent with the same law. The clusters intersect exactly when \(A+B\ge L\). Thus

\[
\boxed{
\mathbf P(S\cap T\ne\varnothing)
=[1+L(1-p)]p^L.}
\tag{4.4}
\]

The ratio of (4.4) to the physical four-point amplitude (4.2) diverges linearly in \(L\). In particular, no constant depending only on the fixed coupling \(K\) can make

\[
\mathbf P(S\cap T\ne\varnothing)\le C(K)\,p_{ab|cd}
\tag{4.5}
\]

hold on all finite nearest-neighbor ferromagnetic graphs. This is consistent with the genuine inequality in [S1, (3.13)], whose direction is the opposite.

The common-vertex count \(I=|S\cap T\cap\{0,\ldots,L\}|\) further satisfies

\[
\mathbb EI=(L+1)p^L,
\qquad
\mathbb EI^2=p^L\left[(L+1)+2\sum_{h=1}^L(L+1-h)p^h\right].
\tag{4.6}
\]

The overcounting mechanism is explicit: there are \(L+1\) possible positions at which the two independent excursions can meet, but the physical event requires a single gap-spanning union. A second moment analysis of augmented intersections does not by itself reverse (3.13).

This is a counterexample to a class-wide auxiliary estimate. The chain can be embedded in \(\mathbb Z^3\) by retaining its edges and setting all other couplings to zero; that operation changes the model. It is not a counterexample for the critical cubic Ising model with every nearest-neighbor coupling equal to \(\beta_c\).

## 5. Ursell monotonicity does not survive normalization

Camia--Jiang--Newman [S2, Theorem 1] proves that \(-u_4\) is nondecreasing in every ferromagnetic coupling, including repeated source labels. That is a statement about \(Q\), not about (1.2).

Consider a five-vertex star with four marked leaves \(0,1,2,3\), center \(4\), and every spoke having \(\tanh K=1/4\). Initially

\[
Q(0,1,2,3)=\frac1{128},\qquad p_{01|23}=1.
\tag{5.1}
\]

Add two positive edges \(\{0,1\}\) and \(\{2,3\}\), each with \(\tanh J=3/4\). Exact spin enumeration gives

\[
Q(0,1,2,3)=\frac{1229312}{20151121}>\frac1{128},
\qquad
p_{01|23}=\frac{38416}{758641}<1.
\tag{5.2}
\]

There is also an analytic family. Give the four spokes a fixed coupling \(K>0\), add the two pair edges with coupling \(J\), and let \(J\to\infty\). The pairs become identical spins, each coupled to the center by \(2K\). Then

\[
p_{01|23}\longrightarrow\tanh^4(2K),
\tag{5.3}
\]

whereas its value before adding the pair edges is one. The limiting ratio can be arbitrarily small as \(K\downarrow0\), although the absolute cumulant increases. The growing two-point denominator is responsible.

The known monotonicity theorem does permit a retained-core construction: delete all edges except a core and four vertex-disjoint paths attached to it, then the endpoint cumulant equals the core cumulant times the four path transmission factors. Monotonicity transfers that lower bound back to the original graph. Theorem 2.1 is more flexible because it does not require deleting the core environment or disjoint paths. Both deterministic-path arguments still incur a distance-dependent loss.

## 6. What a nonvanishing recursion must actually control

For a family of quadruples at scale \(R\), write \(B_R=G_{a_Rb_R}G_{c_Rd_R}\). If an independently established unnormalized estimate has the form

\[
Q_{bR}\ge m_RQ_R,
\]

then its exact normalized consequence is

\[
p_{bR}\ge\left(m_R\frac{B_R}{B_{bR}}\right)p_R.
\tag{6.1}
\]

Therefore the relevant accumulated loss is the product of the factors in parentheses. A fixed factor below one at every geometric scale gives a power-law decay; a positive infinite product requires summable logarithmic losses, or a separately demonstrated source of amplification. Under a separately proved power law \(B_{bR}/B_R\asymp b^{-2q}\), a four-point transport factor must compensate this ratio with adequate uniform constants. Taking fixed constants from an \(\asymp\) comparison at every scale can itself create a decaying product.

Simple block replication supplies no such compensation. If a box is partitioned into \(N\) translated equal blocks and the source is their total magnetization, the nonpositivity of every mixed four-point cumulant gives

\[
-\kappa_4(M_{\rm big})\ge N[-\kappa_4(M_{\rm small})].
\]

Cauchy--Schwarz gives \(V_{\rm big}\le N^2V_{\rm small}\), and hence

\[
\delta(M_{\rm big})\ge N^{-3}\delta(M_{\rm small}).
\tag{6.2}
\]

This is correct but decays on iteration. The mixed terms omitted in this estimate are precisely where an additional macroscopic effect would have to enter.

The critical \(d<4\) geometric heuristic involves a growing number of potential four-leg intersections. Neither fixed-path transport nor the absolute monotonicity theorem counts such intersections with a controlled physical multiplicity. The chain in Section 4 makes one version of this missing control concrete. Reflection positivity alone is not an input to any claimed improvement in this note, and no numerical critical exponent has been used.

## 7. Verification and continuation

[The exact checker](../check/scale_transfer.py) uses rational high-temperature spin weights \(\prod_e(1+t_e\sigma_x\sigma_y)\), independently of the current proof. Its saved [result](../check/scale-transfer-result.json) checks 24,010 unnormalized source comparisons and 22,834 defined normalized comparisons on 21 graphs with 3--5 vertices and repeated labels. It separately enumerates independent Bernoulli gap supports for (4.4)--(4.6), and checks the exact star fractions in (5.1)--(5.2). These finite checks support the algebra; the proof in Section 2 is the graph-uniform argument.

An exploratory strengthening \(Q(y,b,c,d)\ge G_{xy}Q(x,b,c,d)\) did not fail in the recorded small exact check, or in a separate floating-point exploration of larger finite graphs. It is **not proved or used** here. The local edge proof does not justify replacing \(\tanh K_e\) by a full two-point function: that would require an additional multi-edge argument. Even if established, a lower bound proportional to a correlation that decays with distance would still require a further amplification mechanism to prove the original non-Gaussian conclusion.

The next concrete target is a critical-lattice estimate that either controls the multiplicity in a physical current connection construction or gives a direct separation estimate for the centered even pair conditional expectation. The companion fusion analysis addresses the latter formulation. These are lattice inputs, not consequences of finite-energy transport or of an assumed continuum OPE.

## Source

- **[S1]** M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), especially (3.11), (3.13), Lemma A.1 and (A.10). Only the finite-graph switching and partial monotonicity statements are used. No four-dimensional scaling theorem or dimension-restricted mixing theorem is imported into dimension three.
- **[S2]** F. Camia, J. Jiang and C. M. Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), Theorem 1. The theorem concerns zero-field ferromagnetic pair interactions and absolute even Ursell functions; it does not assert normalized monotonicity.

Both sources were inspected on 2026-10-07. The note makes no literature-wide novelty or formal verification claim.
