# Review of logarithmic even-current component size

Review date: 2026-10-08. Complete actual-file audit of [even-current-component.md](../work/even-current-component.md), equations (1)–(24), including the coupling threshold, original-edge stochastic domination, branching tail, exact joining normalization, critical internal-record passage, and every geometric consequence. The conditional comparison and flow arithmetic were independently reconstructed before the saved manuscript was read. Some deterministic corollaries were suggested during development; their saved statements and proofs are checked explicitly below.

**Verdict: passed.** No mathematical correction is required. The theorem controls the cardinality of every occupied even-edge component inside the actual critical collision component. It does not control the remaining odd multigraph's total size or diameter.

## Critical coupling normalization

The original [Fröhlich–Simon–Spencer paper](https://math.caltech.edu/SimonPapers/65.pdf) was checked directly, including visual inspection of printed pages 81 and 85. Section 2 counts each nearest-neighbor pair once in the Hamiltonian \(-J\sum\sigma_x\sigma_y\). Theorem 3.1 uses \(J=T^{-1}\) and gives \(c\ge1-\tfrac12NI(\nu)T\). For the scalar Ising model, \(N=1\), so positive long-range order for \(\beta>I(3)/2\) gives precisely equation (4). The random-walk symbol is \(1-\tfrac13\sum_j\cos p_j\), and hence \(G_{\rm SRW}(0)=3I(3)\). There is no missing factor of two or six.

The appendix's unit-flow calculation, verified separately below, gives \(G_{\rm SRW}(0)\le95/48\), so \(\beta_c\le95/288<1/3\). In the series for \(\cosh(2/3)-1\), the first positive term is \(2/9\), and the ratio from the \(j\)-th positive term to the next is

\[
\frac{4/9}{(2j+2)(2j+1)}\le\frac1{27},\qquad j\ge1.
\]

Thus \(\cosh(2\beta_c)\le16/13\), giving \(p_{\rm ev}\le3/16\) and \(5p_{\rm ev}\le15/16<1\). Equations (4)–(6) therefore provide an exact analytic threshold, without a numerical value of \(\beta_c\).

## Conditional support comparison

The definition in (1) correctly excludes zero-multiplicity edges while retaining isolated vertices in the even graph. Under the auxiliary \((S,\varnothing)\) ensemble, fixing total parity \(b\) fixes all odd occupied edges. The current-color count at a total current \(k\) is \(2^{|k|-|V|+c(k)}\). Every support component automatically has an even number of source vertices because \(\partial b=S\); no additional joining constraint occurs at this stage.

Summing the positive even multiplicities gives \(\cosh(2\beta_c)-1\), while odd multiplicities give a fixed factor \(\sinh(2\beta_c)\) on every edge of \(B\). The latter factor cancels from the conditional law. This reconstructs the exact FK weight (7), with cluster weight two and arbitrary forced odd-edge wiring.

If an unforced edge joins vertices already connected by the other open and forced edges, its opening does not change the cluster count, so its conditional probability is \(v/(1+v)\). Otherwise opening it merges two clusters, giving \(v/(2+v)\). These are respectively \(1-\operatorname{sech}(2\beta_c)\) and \(\tanh^2\beta_c\), as in (8). Both are at most \(3/16\), uniformly in the entire odd graph and endpoint tuple.

A partial edge revelation is a conditioning on a subset of the information in the full edge conditional, so the same upper bound survives by conditional expectation. Sequential sampling with independent uniforms consequently couples the even occupied edges below product Bernoulli \(3/16\) on the original edge set. Adding independent Bernoulli variables on the omitted \(B\)-edges yields a full lattice product graph if needed. The graph whose even clusters are bounded still uses only edges outside \(B\). Forced odd edges are never included in those cluster connections.

This distinction is essential: contracting \(B\) could produce unbounded degree, whereas every edge in the comparison remains an original lattice edge and every vertex still has degree at most six. No Bernoulli domination is asserted after conditioning on source joining.

## Explicit component tail

The product-percolation exploration is dominated by a branching process with root offspring \(\operatorname{Bin}(6,3/16)\) and later offspring \(\operatorname{Bin}(5,3/16)\). The five-child bound excludes the discovery edge; already exposed vertices and surplus open edges only reduce the number of newly discovered vertices.

For \(s=16/15\), the exact offspring factors are

\[
a=1-p+ps=81/80,
\qquad
r=s^{-1}a^5=52301766015/52428800000\le499/500.
\]

If \(T\ge n\ge2\), the exploration queue is nonempty after processing its first \(n-1\) individuals. Their offspring sum is therefore at least \(n-1\). Exponential Markov inequality gives

\[
\mathbb P(T\ge n)
\le s^{-(n-1)}a^6(a^5)^{n-2}
=a r^{n-1}
=\frac ar r^n
\le2e^{-n/500}.
\]

Here \(a/r<2\), and \(r\le499/500\le e^{-1/500}\). The estimate for \(n=1\) is immediate. Thus all constants and integer endpoints in (9)–(11) pass. The result is uniform in finite volume, the parity configuration, the endpoints, and the selected root.

## Joining and limiting law

Switching gives the exact auxiliary joining probability \(D_{R,G}/(2\mathcal M_{4,R,G})\). On the joining event, redistributing the current sources to the original two pairs preserves the total-current weights, including the original endpoint mixture. Therefore conditioning the auxiliary ensemble gives exactly the target law, as stated in (12).

When \(z\in K\), every even occupied edge reachable from \(z\) belongs to that same total-support component. Its full-box even component is consequently identical to the internal component in (1). Dropping the joining and membership conditions before applying (11), then dividing by the exact joining probability, gives precisely the factor \(2(2\mathcal M_{4,R,G}/D_{R,G})\) in (13).

At fixed \(R,z,n\), this is a bounded event of the component and its internal current record. The established total-variation limit therefore passes its probability to the critical law. Finite spin-moment convergence passes both normalizers, and the limiting denominator is positive at fixed scale. The retained-pair source-star estimate then gives

\[
\frac{2\mathcal M_{4,R}}{D_R}
\le\frac{C}{Rm_R^2}\le CR^3.
\]

The common profile multiplier cancels. This proves (2) and (14) without a limiting exterior parity law or an assumption about a continuum fourth amplitude.

For the global conclusion, the existing escape estimate costs \(C/R\). Within \(\Lambda_{R^5}\), the union over possible roots costs \(O(R^{15})\), and the pointwise joining cost contributes \(R^3\). Since \(L_R\ge10000\log R\),

\[
R^{18}e^{-L_R/500}\le R^{-2}.
\]

Using \(n=L_R\) bounds even the event \(\max|C_{\rm ev}|\ge L_R\), and hence also the failure of the manuscript's weaker \(\max|C_{\rm ev}|\le L_R\) formulation. Equations (3) and (15) are valid with the displayed integer convention.

## Contraction and path geometry

On the common good event, every contracted even component has at most \(L_R\) vertices and graph diameter at most \(L_R-1\); the asserted original lattice diameter follows. The total number of original lattice half-edges incident to such a component is at most \(6L_R\). Odd edges internal to the component become loops and contribute two to the quotient degree. Keeping those loops and all parallel edges therefore gives the stated degree bound.

At an original vertex, the parity of the odd-edge degree is \(\partial k=\mathbf1_S\). Summing over a contracted component cancels each internal odd edge twice. Thus the quotient degree parity is exactly the number of original marks in that block modulo two, including when several marks contract together. Connectedness follows directly from connectedness of \(K\).

Removing \(N_{\rm odd}(T)\) edges from a finite tree leaves exactly \(N_{\rm odd}(T)+1\) trees. Every remaining edge is occupied and even, so each remaining tree lies inside one full even component and has at most \(L_R\) vertices. Different remaining trees may lie in the same full component; this causes no problem for the upper bound obtained by summing their separate sizes. This proves (16). Applying it to a simple path gives (17), including its minus-one term. A maximal even run has at most \(L_R-1\) edges. Repeated traversals and current multiplicity remain outside this conclusion.

The short-bridge graph on odd components is connected. Given a total-support path between two odd components, list its successive visited odd components. Between successive distinct ones the path traverses only even edges. Any such connection has a simple representative within one even component, and hence length at most \(L_R-1\). This proves actual occupied bridges, which is stronger than Euclidean proximity. The argument supplies no bound on the number of bridges or intermediate vacuum odd components.

## Occupation transfer

Every even component meets \(\mathcal B_K\). Otherwise it has no incident odd edge and, by maximality, no incident even occupied edge leaving it. Connectedness would make it all of \(K\), but \(K\) contains the four distinct source vertices, each of which is incident to an odd edge. This is a contradiction.

Choose one incident odd-edge vertex in each even component. The choices are distinct, each receives at most \(L_R\) original vertices, and each assigned vertex is within lattice distance \(L_R-1\) of its chosen representative. For a vertex in \(V\), the representative therefore lies in \(\mathcal B_K\cap V^{+L_R}\). This proves (18) simultaneously for every finite \(V\), with one factor of \(L_R\).

Intersecting this common good event with the imported thermal contact event gives

\[
|\mathcal B_K\cap V_R^{+L_R}|
\ge\frac{|K\cap V_R|}{L_R}
\ge\frac{c}{\kappa_R},
\]

outside an event of probability \(C/R+CR^{-2}\). This verifies (19). Since \(L_R/R\to0\), the shell enlargement stays in a fixed compact physical region disjoint from the source supports. Neither the thermal parameter nor the four profiles is changed, and no quantitative growth rate for \(1/\kappa_R\) is inferred.

## Unit-flow energy

The Pólya transition rule gives uniform mass \(p_n=2/[(n+1)(n+2)]\) on the nonnegative compositions of level \(n\). At a level-\(n+1\) composition, the incoming transition numerators sum to \(n+1\), proving (20), including compositions with zero coordinates. Averaging over orthants gives a unit flow because every path leaves the origin and crosses each level exactly once.

For a coordinate-one edge based at absolute counts \((a,b,c)\), the number of distinct signed copies is \(2^{k_e}\), where \(k_e=1+\mathbf1_{b>0}+\mathbf1_{c>0}\). Each copy is shared by exactly \(2^{3-k_e}\) orthants. Its flow is therefore \(2^{-k_e}p_n(a+1)/(n+3)\), as written. Squaring and summing over signed copies gives \(2^{-k_e}p_n^2(a+1)^2/(n+3)^2\). This checks the overlap factor before any energy summation.

The resulting two-coordinate sum is \(F_0=1\) and \(F_m=(m+3)/4\) for \(m\ge1\): its two boundary terms contribute one in total and its \(m-1\) interior terms contribute \((m-1)/4\). The algebra in (21) then gives exactly

\[
\mathcal E_N
=\frac{N^3+12N^2+29N+6}{8N(N+1)^2(N+2)^2}.
\]

Independent subtraction yields

\[
\frac1{3N(N+1)}-\mathcal E_N
=\frac{(N-1)^2(5N+14)}{24N(N+1)^2(N+2)^2}.
\]

It is nonnegative, vanishes at \(N=1\), and equals \(1/288\) at \(N=2\). Summing the comparison series and retaining that one strict gap gives \(\sum_N\mathcal E_N\le95/288\), as in (22)–(23).

Stopping the monotone flow on the radius-\(m\) lattice sphere produces an admissible unit flow to its wired boundary. Finite-network Thomson's principle gives resistance at most the first \(m\) layer energies. The killed walk's expected visits to the origin are the reciprocal of its probability of reaching that sphere before returning; effective conductance is six times the same probability. Hence the killed Green function equals six times the resistance. Its monotone limit proves (24). No infinite-network identity or transience assumption is needed in advance.

## Scope

The complete saved manuscript, including all 24 numbered equations and the unnumbered geometric statements, passes. The remaining obstruction is the size and geometry of the odd-edge graph, including attached vacuum components. The theorem neither yields a source-scale tightness statement nor controls the number of odd steps, the full-component escape exponent, or a positive continuum deficit.

Only this review file was edited. No canonical manuscript, navigation file, or peer research file was changed; no numerical experiment or commit was made.
