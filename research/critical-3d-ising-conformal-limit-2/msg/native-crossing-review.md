# Independent review of native decoration gluing

Date: 2026-10-06. Reviewed [native-crossing.md](native-crossing.md) in full, together with its finite and infinite-current dependency in [native-pairing.md](native-pairing.md). This is a fresh review of the mathematical claims and their scope; no author file was edited. The unit entry and input specification were also read.

**Verdict:** no mathematical gap was found in the stated setting of full cubic boxes and the critical infinite-volume free state. The parity-decoration law, connector estimates, full-box conditional counterexample, and original source-weight calculation are correct. The result excludes a uniform conditional decoration-gluing claim over all exposed parity sectors. It does not exclude a positive annealed meeting bound or prove a critical fourth-defect lower bound.

## Conditional current decomposition

For a fixed parity graph \(\eta\), the current weights factor over edges. On an edge with parity \(\varepsilon\in\{0,1\}\), its conditional multiplicity has law

\[
P(n_e=k\mid\eta)=
\frac{\beta^k/k!}{h_{\varepsilon}(\beta)}
\mathbf1_{\{k\equiv\varepsilon\pmod2\}},
\qquad h_0=\cosh,\quad h_1=\sinh.
\]

The source constraint imposes no additional condition after the full parity graph has been fixed. The two currents therefore have independent multiplicities over edges and colors conditional on their two parity graphs. On an edge even in both colors, the probability of zero total multiplicity is \(\operatorname{sech}^2\beta\). On every other edge the total multiplicity is positive.

Thus the joint law of the parities and union support admits the exact representation

\[
\operatorname{supp}(n_1+n_2)
=\eta_1\cup\eta_2\cup\omega_q,
\qquad q=1-\operatorname{sech}^2\beta=\tanh^2\beta,
\]

with \(\omega_q\) independent of the entire endpoint-and-parity experiment. One concrete coupling uses the existing union-occupation indicator on edges even in both colors and fresh independent \(q\)-coins on parity-occupied edges. Conditional on the parities, all these coins have the same product law. The coins on forced edges have no effect on the displayed union.

This distinction matters: the result is an exact law for the union support, not a claim that the odd graphs themselves are independent Bernoulli percolation.

The infinite-volume extension of this representation is valid. In every finite volume, any finite set of edge variables has the same local parity-to-decoration kernel. Taking the sourced current weak limit preserves these finite-dimensional joint laws; their consistency gives the infinite product-decoration construction. Separately, the identification of nonlocal connection probabilities with the critical fourth defect uses the no-escape argument already written in native-pairing.md.

The cited external input for that last step was checked directly: Aizenman–Duminil-Copin, [arXiv:1912.07973v4, Section 3.2, footnote 3 and equations (3.10)–(3.11)](https://arxiv.org/html/1912.07973v4), states the finite-source current weak-limit framework, the relevant absence of infinite positive-current paths for \(\beta\le\beta_c\), and the infinite-volume four-Ursell identity. The review does not use the paper's four-dimensional scaling-limit theorem.

## Connector estimate

After exposure of the endpoint labels and both parity graphs, let \(F_j\) be the edges missing from the parity union along a selected connector. Since connector selection uses only exposed information, it does not bias the independent decoration coins. Pairwise disjointness of the \(F_j\) makes the events that all their edges open independent, even when the paths share already occupied odd edges or vertices. Their conditional union probability is exactly

\[
1-\prod_j(1-q^{|F_j|}).
\]

That union event implies physical meeting, giving the first inequality in (3). The second follows in the correct direction from the previously established **annealed** comparison \(\theta\ge(2/3)\delta\). It is not a pairing estimate conditioned on the exposed parities. Empty missing-edge sets and an empty path family have the stated conventions.

For a shortest connector of length \(D\), at most \(D\) edges are missing. Since \(0<q<1\), its conditional opening probability is at least \(q^D\). This proves both inequalities in (4). Also,

\[
\prod_j(1-q^{m_j})\le\exp\left(-\sum_jq^{m_j}\right),
\]

so condition (5) has exactly the claimed consequence.

There is one scope clarification, already conveyed to the author: on an arbitrary finite subgraph with deleted edges, \(D\) should mean intrinsic distance in that graph. Ambient lattice distance supplies an admissible shortest connector in full cubic boxes and in \(\mathbb Z^3\), which are the settings actually used in this note. This does not require a correction of its stated application.

## Critical path count

The square-lattice critical value was verified in the original source: Beffara–Duminil-Copin, [arXiv:1010.0526v3, Theorem 1](https://arxiv.org/html/1010.0526v3), gives

\[
\beta_c(\mathbb Z^2)=\tfrac12\log(1+\sqrt2).
\]

Ferromagnetic comparison with an embedded plane has the required direction \(\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)\). Hence \(q\le3-2\sqrt2\) and \(\rho=5q\le15-10\sqrt2<1\). The decoration parameter is \(\tanh^2\beta_c\), not the larger single-FK edge parameter.

At most \(6\cdot5^{\ell-1}\) self-avoiding paths of length \(\ell\ge1\) start at a fixed cubic-lattice vertex. An open connection between sets at distance at least \(r\) contains one such open path of length at least \(r\). Summing the union bound gives

\[
P_q(A\leftrightarrow B)
\le |A|\sum_{\ell\ge r}6\cdot5^{\ell-1}q^\ell
=\frac65|A|\frac{\rho^r}{1-\rho},
\]

as in (7). The bound is deliberately loose but valid. Applying it to possible starting vertices in a region of order \(N^3\) proves the stated logarithmic reach assertion for the decorations. It gives no bound on connections that repeatedly use odd components between short decoration segments.

## Native full-box sector

The four source locations and the two vertical paths have all the claimed distances. Every source pair is separated by at least \(N\); each vertical path has \(N\) edges; their mutual distance is \(N\); and they stay at distance at least \(N\) from the boundary of \([-N,2N]^3\). Their prescribed parity graphs have the correct sources and strictly positive finite-volume weight at \(\beta_c>0\). All ambient nearest-neighbor edges remain present with the original critical coupling.

In the sector where these paths are the entire odd graphs, take any union connection from the first path to the second. Stop at its first visit to the second path and start at its last preceding visit to the first. Its intermediate vertices belong to neither prescribed path, so every intervening edge must come from \(\omega_q\). Loop erasure yields a Bernoulli path of length at least \(N\) starting at one of the first path's \(N+1\) vertices. This proves (9) by the preceding path count.

The \(N+1\) straight horizontal connectors at heights \(0,\ldots,N\) lie in the full box, each consist of \(N\) missing edges, and have pairwise disjoint edge sets. Their opening events have probability \(q^N\) independently. This proves (10). The two bounds put this conditional meeting probability between quantities that decay exponentially in \(N\), with polynomial prefactors; no matching exponential rate is claimed.

The sector therefore disproves a size-uniform positive conditional gluing bound based solely on the listed coarse geometry. The odd source components have already been exposed and are disjoint on this sector, so their direct odd intersection is deterministically absent. The annealed two-thirds comparison cannot be applied after this conditioning, and the author does not do so.

## Source weight and boundary condition

For a fixed ordered pair, its probability under the prescribed source experiment is \(w_aw_bG_H(a,b)/V_{N,H}\), while the conditional parity probability is \(t^{|\eta|}/\mathcal Z_{a\triangle b}(H_N)\). Substituting

\[
G_H(a,b)=\frac{\mathcal Z_{a\triangle b}(H_N)}{\mathcal Z_\varnothing(H_N)}
\]

cancels exactly the pair partition function. Applying this independently to both currents proves (11), including its denominator \(V_{N,H}^2\mathcal Z_\varnothing(H_N)^2\), with no missing ordered-pair factor.

The fixed smooth function is positive on the compact cube, so \(\sum_xw_x^2\ge cN^3\). Ferromagnetic nonnegativity gives \(V_{N,H}\ge\sum_xw_x^2\), and the empty high-temperature graph gives \(\mathcal Z_\varnothing\ge1\). The numerator's four endpoint weights are fixed positive constants. Thus the displayed **joint event**, including the specified ordered endpoint labels, has mass at most \(CN^{-6}t^{2N}\), exactly as claimed. This upper bound is not a lower bound on the mass of a collection of typical sectors and cannot negate an annealed intersection lower bound.

The final block-bookkeeping statement is also correct when interior and exterior mean a partition of the edge set, with exterior including edges crossing out of the block. For an exposed configuration of positive probability, the interior boundary is \(A\triangle\partial\eta_{\rm out}\), supported on the interior edge endpoints; its restriction to the block gives the author's \(S\). The high-temperature weight factors, leaving precisely \(t^{|\eta_{\rm in}|}\mathbf1_{\{\partial\eta_{\rm in}=S\}}\). Exterior connectivity influences the marked connectivity observable but does not insert an extra cluster-count weight into this conditional parity law. There can be many boundary sources, so replacing it by the original two-endpoint source experiment would need additional reasoning.

## Review limit

This review checked the finite conditional law, its local-limit extension, every displayed inequality and the precise event in the source-probability calculation. It used no simulation or finite scan. The underlying two-thirds pairing theorem was a previously reviewed dependency; the present review checked how it is used, including the annealed conditioning restriction, rather than repeating its proof. No new critical intersection estimate, full scaling limit, non-Gaussian field theorem, or conformal conclusion follows from this review.
