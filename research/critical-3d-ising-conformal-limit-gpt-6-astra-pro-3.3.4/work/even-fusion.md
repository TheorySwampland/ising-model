# Even-channel fusion on a finite Ising graph

Status: proved finite-graph inequalities and an exact obstruction to scale transfer; the critical three-dimensional mesoscopic input remains unproved. This note does not prove a non-Gaussian scaling limit. Derived independently in this unit on 2026-10-07. Global novelty is not claimed.

## 1. Setting and normalization

Let a finite graph carry the zero-field ferromagnetic Ising measure
\[
 \mu(\sigma)=Z^{-1}\exp\!\left(\sum_{e=xy}K_e\sigma_x\sigma_y\right),
 \qquad K_e\ge0.
\]
Take four **distinct** vertices \(a,b,c,d\), with the intended close pairs \((a,b)\) and \((c,d)\). Set
\[
 G_{xy}=\langle\sigma_x\sigma_y\rangle,\qquad
 F=\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle,
\]
\[
 C=F-G_{ab}G_{cd},\qquad
 W=G_{ac}G_{bd}+G_{ad}G_{bc},\qquad U_4=C-W.
\]
GKS and the Lebowitz inequality give \(0\le C\le W\), so the even-channel deficit is
\[
 D:=\frac{-U_4}{W}=1-\frac CW\in[0,1]\quad(W>0).
\]
This denominator is the **sum of the two cross-pair Wick terms**. It is neither the close-pair product \(2G_{ab}G_{cd}\) nor a chosen single cross-pair product \(2G_{ac}G_{bd}\). The last normalization is a random-current probability, whereas \(D\) need not itself be the probability for any one fixed source pairing.

The external standard input is GKS/Lebowitz, the switching identity in Section 5, and the two-point covariance comparison used in the final response corollary of Section 6. A convenient primary-source treatment of the current formula is [ADTW, equation (1.5)](#source). The graph calculations and proofs below are included in full.

## 2. Sharp two-edge fusion theorem

**Theorem 1.** Suppose the graph has an edge \(ab\) of coupling \(K\ge0\) and an edge \(cd\) of coupling \(L\ge0\). Zero coupling is allowed. Then
\[
 \boxed{\quad
 0\le C\le \operatorname{sech}\bigl(2(K+L)\bigr)W,
 \qquad
 -U_4\ge\bigl[1-\operatorname{sech}\bigl(2(K+L)\bigr)\bigr]W.
 \quad} \tag{2.1}
\]
The coefficient is optimal uniformly over finite zero-field ferromagnetic graphs with those two specified couplings.

This statement controls the covariance of two bond observables by a strict fraction of its Lebowitz upper bound. It is uniform in the distance between the two bonds and in every other coupling, graph size, and ambient dimension.

### Proof

Delete the two edges \(ab,cd\), leaving an otherwise arbitrary zero-field ferromagnetic measure \(\langle\cdot\rangle_0\). Write
\[
 g=G^0_{ab},\quad h=G^0_{cd},\quad f=F^0,
\]
\[
 p=G^0_{ac},\quad q=G^0_{bd},\quad v=G^0_{ad},\quad w=G^0_{bc},
 \qquad W_0=pq+vw,\quad C_0=f-gh.
\]
All four cross correlations \(p,q,v,w\) are nonnegative. Set \(t=\tanh K\), \(u=\tanh L\) and
\[
 Z_*=1+tg+uh+tuf>0.
\]
The reweighting factor is \((1+t\sigma_a\sigma_b)(1+u\sigma_c\sigma_d)\), with normalization \(Z_*\). Because the pair variables square to one, the new pair covariance is exactly
\[
 C=\frac{(1-t^2)(1-u^2)C_0}{Z_*^2}. \tag{2.2}
\]
For completeness, the three numerators involved are
\[
 G_{ab}=\frac{g+t+uf+tuh}{Z_*},\quad
 G_{cd}=\frac{h+tf+u+tug}{Z_*},\quad
 F=\frac{f+th+ug+tu}{Z_*}.
\]
The four cross-correlation numerators are
\[
 \begin{aligned}
 Z_*G_{ac}&=p+tw+uv+tuq,\\
 Z_*G_{bd}&=q+tv+uw+tup,\\
 Z_*G_{ad}&=v+tq+up+tuw,\\
 Z_*G_{bc}&=w+tp+uq+tuv.
 \end{aligned} \tag{2.3}
\]
Multiplying gives the exact identity
\[
 \begin{aligned}
 Z_*^2W={}&(1+t^2)(1+u^2)W_0\\
 &+2t(1+u^2)(pv+qw)\\
 &+2u(1+t^2)(pw+qv)\\
 &+2tu(p^2+q^2+v^2+w^2).
 \end{aligned} \tag{2.4}
\]
The middle two lines are nonnegative. In the last line,
\[
 p^2+q^2+v^2+w^2\ge2(pq+vw)=2W_0.
\]
Consequently
\[
 Z_*^2W\ge\bigl[(1+t^2)(1+u^2)+4tu\bigr]W_0. \tag{2.5}
\]
Lebowitz for the deleted-edge graph gives \(C_0\le W_0\). Combining (2.2) and (2.5), including \(W_0=0\), proves
\[
 C\le\frac{(1-t^2)(1-u^2)}{(1+t^2)(1+u^2)+4tu}\,W
 =\operatorname{sech}\bigl(2(K+L)\bigr)W.
\]
The final identity follows from \(\cosh(2K)=(1+t^2)/(1-t^2)\), \(\sinh(2K)=2t/(1-t^2)\), and addition of hyperbolic angles. This proves (2.1). \(\square\)

### One-edge identity and a weaker iteration

For \(L=0\), inserting only \(ab\) gives
\[
 C=\frac{(1-t^2)C_0}{(1+tg)^2},\qquad
 W=\frac{(1+t^2)W_0+2t(pv+qw)}{(1+tg)^2}.
\]
Thus \(C/W\) contracts by at least \(\operatorname{sech}(2K)\). Applying this separately to two edges would give \(\operatorname{sech}(2K)\operatorname{sech}(2L)\). The simultaneous calculation is strictly stronger when both couplings are positive, because it retains the positive \(4tuW_0\) term.

## 3. Exact equality example

Take a four-cycle with edges \(ab,cd,ac,bd\). Give the first two couplings \(K,L\), and give \(ac,bd\) the same coupling \(J>0\). After deleting \(ab,cd\), there are two independent two-spin components. With \(s=\tanh J\),
\[
 g=h=v=w=0,\qquad p=q=s,\qquad f=s^2,
 \qquad C_0=W_0=s^2.
\]
Every inequality used in (2.5) is then an equality. In the restored graph,
\[
 C=\frac{s^2(1-t^2)(1-u^2)}{(1+tus^2)^2},
\]
\[
 W=\frac{s^2\bigl[(1+tu)^2+(t+u)^2\bigr]}{(1+tus^2)^2},
\]
and hence
\[
 \boxed{\quad D=1-\operatorname{sech}\bigl(2(K+L)\bigr).\quad} \tag{3.1}
\]
There is no infinite-coupling limit in this equality example. All four nonzero couplings can be finite and positive.

## 4. A uniform-coupling lattice obstruction to scale transfer

For positive integers \(r,R\), take only the perimeter edges of the lattice rectangle with corners
\[
 a=(0,0,0),\quad b=(0,r,0),\quad
 c=(R,0,0),\quad d=(R,r,0).
\]
This is a finite nearest-neighbor graph contained in \(\mathbb Z^2\subset\mathbb Z^3\), not a full box of the cubic lattice. Give **every perimeter edge the same fixed coupling** \(\beta>0\), and write \(\tau=\tanh\beta\in(0,1)\). The graph includes no other edges, even if two perimeter vertices happen to be nearest neighbors in the ambient lattice.

Tracing out the degree-two interior vertices of a path of length \(\ell\) produces a two-spin interaction with
\[
 \tanh K_{\rm eff}=\tau^\ell. \tag{4.1}
\]
This follows either by summing the independent bond variables on a chain or directly from
\[
 \sum_{\sigma_1,\ldots,\sigma_{\ell-1}}
 \prod_{i=0}^{\ell-1}(1+\tau\sigma_i\sigma_{i+1})
 =2^{\ell-1}(1+\tau^\ell\sigma_0\sigma_\ell).
\]
The four corner spins therefore have exactly the equality-example law of Section 3, with
\[
 K=L=\operatorname{arctanh}(\tau^r),\qquad
 J=\operatorname{arctanh}(\tau^R).
\]
Consequently
\[
 \boxed{\quad
 D(r,R)=1-\operatorname{sech}\!\left(4\operatorname{arctanh}(\tau^r)\right)
 =\frac{8\tau^{2r}}{1+6\tau^{2r}+\tau^{4r}}.
 \quad} \tag{4.2}
\]
The ratio is **independent of \(R\)**. In particular:

- For any fixed microscopic pair separation \(r\), \(\inf_R D(r,R)>0\).
- For \(r_R=\lfloor\varepsilon R\rfloor\) with any fixed \(\varepsilon>0\), \(D(r_R,R)\sim8\tau^{2r_R}\to0\) exponentially in \(R\).

Thus a uniform finite-energy constant, a uniformly positive microscopic deficit, zero field, ferromagnetism, bounded degree, and embedding in the cubic lattice do not by themselves imply a nonvanishing deficit at a fixed geometric ratio. This example does **not** refute such a theorem for the full critical cubic-lattice state. It identifies where that theorem would need an additional input concerning the critical medium, rather than merely a local Ising identity.

The normalization distinction is especially visible here. Let \(x=\tau^r\), \(y=\tau^R\). The close-pair correlation is
\[
 G_{ab}=G_{cd}=\frac{x(1+y^2)}{1+x^2y^2},
\]
while
\[
 -U_4=\frac{8x^2y^2}{(1+x^2y^2)^2}.
\]
Therefore
\[
 \frac{-U_4}{2G_{ab}G_{cd}}=\frac{4y^2}{(1+y^2)^2}\longrightarrow0\quad(R\to\infty)
\]
even when \(r\) is fixed and \(D(r,R)\) stays positive. The two statements have different denominators and are fully compatible.

## 5. General path bound from double-current parity

This section gives a second route, weaker for bonds but valid at arbitrary pair separations and on arbitrary finite graphs. It avoids claiming stochastic domination between currents with different source sets.

For each edge set \(q_e=\tanh^2K_e\). Under **any** product of two random-current measures with admissible fixed source sets, the union support has the exact representation
\[
 \operatorname{supp}(n_1+n_2)\ \overset{\rm law}{=}\
 \eta_1\cup\eta_2\cup B_q, \tag{5.1}
\]
where \(\eta_i\) is the parity subgraph of current \(i\), and \(B_q\) is independent Bernoulli bond percolation with edge probabilities \(q_e\), independent of \((\eta_1,\eta_2)\).

**Proof of (5.1).** Conditional on the parity of each current on every edge, current multiplicities on distinct edges are independent. If a parity is odd, that edge is already open. If both parities are even, the probability that both multiplicities vanish is
\[
 \frac1{\cosh K_e}\frac1{\cosh K_e}
 =1-\tanh^2K_e=1-q_e.
\]
Thus the independent Bernoulli variables supply exactly the missing support on doubly even edges. The construction is valid after arbitrary source constraints, because those constraints concern only the parity subgraphs. \(\square\)

Let
\[
 p_*:=\mathbb P_{q}\{a\leftrightarrow b\ \text{or}\ c\leftrightarrow d\}.
\]
With \(A=G_{ac}G_{bd}\) and \(B=G_{ad}G_{bc}\), the switching identity [ADTW, equation (1.5)] gives
\[
 -U_4=2A\,\mathbb P^{ac,bd}(a\leftrightarrow b)
      =2B\,\mathbb P^{ad,bc}(a\leftrightarrow b). \tag{5.2}
\]
Within either indicated source pairing, the event \(c\leftrightarrow d\) also forces \(a\leftrightarrow b\), since each source current already connects its own two sources. By (5.1), both probabilities in (5.2) are at least \(p_*\). Therefore
\[
 \boxed{\quad
 -U_4\ge2\max(A,B)p_*,\qquad
 D\ge\frac{2\max(A,B)}{A+B}p_*\ge p_*.
 \quad} \tag{5.3}
\]
The assertions are understood only when the corresponding products are nonzero; if one vanishes, (5.2) and continuity give the unnormalized form directly.

For a chosen path \(\gamma_{ab}\) from \(a\) to \(b\),
\[
 D\ge\prod_{e\in\gamma_{ab}}\tanh^2K_e. \tag{5.4}
\]
If \(\gamma_{ab},\gamma_{cd}\) are edge-disjoint, their Bernoulli all-open events are independent, yielding
\[
 D\ge1-
 \left(1-\prod_{e\in\gamma_{ab}}q_e\right)
 \left(1-\prod_{e\in\gamma_{cd}}q_e\right). \tag{5.5}
\]
At uniform coupling and path length of order \(r\), this only gives an exponentially small lower bound in \(r\). Section 4 shows why some such deterioration cannot be ruled out by dimension-free local arguments alone.

### A correlation-based improvement

The independent source-cluster argument in [scale-transfer.md, Section 3](scale-transfer.md) proves
\[
 -U_4(a,b,c,d)\ge2G_{ab}G_{ac}G_{ad}
\]
using Aizenman--Duminil-Copin, Lemma A.1 and equation (A.10). Its proof and source application were independently checked in [review-scale-transfer.md](review-scale-transfer.md). Combining this seed with two-point GKS improves the path bound to
\[
 \boxed{\quad D\ge\max\{G_{ab}^{\,2},G_{cd}^{\,2}\}.\quad} \tag{5.6}
\]
For example, when \(G_{ab}>0\), GKS gives \(G_{ab}G_{bd}\le G_{ad}\) and \(G_{ab}G_{bc}\le G_{ac}\). Thus
\[
 W\le\frac{2G_{ac}G_{ad}}{G_{ab}},\qquad
 \frac{-U_4}{W}\ge G_{ab}^2.
\]
The zero case is trivial, and exchanging the two pairs proves (5.6). This bound uses a full two-point function, so it can be much stronger than one retained path. It still tends to zero when both intra-pair correlations tend to zero, and does not give a constant at \(r=\varepsilon R\). The explicit rectangle has \(G_{ab}\) of order \(\tau^r\), consistent with (4.2).

## 6. Consequence and remaining three-dimensional input

Passing finite-volume inequalities to the free infinite-volume state requires only convergence of its finitely many spin correlations. In the actual model of the problem, if \(ab\) and \(cd\) are distinct nearest-neighbor bonds, (2.1) gives rigorously
\[
 \operatorname{Cov}_{\beta_c}^{\mathrm f}(\sigma_a\sigma_b,\sigma_c\sigma_d)
 \le\operatorname{sech}(4\beta_c)
 \bigl(G_{ac}G_{bd}+G_{ad}G_{bc}\bigr). \tag{6.1}
\]
Hence the microscopic deficit has a uniform positive lower bound \(1-\operatorname{sech}(4\beta_c)\). Positivity uses only \(\beta_c>0\), with no assumed exponent or numerical value of \(\beta_c\).

The missing step is a bound for pair separations of order \(\varepsilon R\) in the **full critical cubic lattice**, with its constant independent of \(R\). The insertion proof cannot simply be repeated at successively larger scales: integrating out spins generally changes the effective interaction, and (4.1) exhibits a concrete case where the effective pair coupling tends to zero. Ferromagnetism of the original pair interactions does not justify replacing the resulting effective law by a fresh nearest-neighbor Ising law with a scale-independent coupling.

The random-current formulation pinpoints an equivalent necessary input for this particular route. For fixed well-separated four-box geometry, one needs a positive probability that the two cross-source current clusters connect, uniformly in the common dilation scale. A useful route must derive this from independently checkable geometric or response estimates; assuming the desired connection probability is only a restatement of the normalized fourth-cumulant goal. For example, a boundary-response contraction for the centered pair observable, with a strictly improving factor in \(r/R\), would add information that the present local theorem does not supply. No such three-dimensional estimate is established here.

### A one-bond response improvement

There is a related strict microscopic improvement for nonnegative fields. It was motivated by the boundary-response route in `planar-method.md`, after the zero-field argument above had been completed.

**Theorem 2.** On the same finite ferromagnetic graph, let an edge \(ab\) have coupling \(K\ge0\), and impose any nonnegative external fields \(H_x\ge0\), including limits that pin a collection of spins to \(+1\). Denote expectations at these fields by \(\langle\cdot\rangle_H\), and write \(m_x=\langle\sigma_x\rangle_H\). Then
\[
 \boxed{\quad
 0\le \langle\sigma_a\sigma_b\rangle_H-G_{ab}
 \le(1-\tanh K)m_am_b.
 \quad} \tag{6.2}
\]
The coefficient \(1-\tanh K\) is optimal as a bound depending only on the specified bond coupling.

**Proof.** Delete \(ab\). Let \(g\) be its two-point function at zero field, and \(q,u,v\) the deleted-edge expectations of \(\sigma_a\sigma_b,\sigma_a,\sigma_b\), respectively, at fields \(H\). These obey \(u,v\ge0\), \(q\ge g\ge0\), and
\[
 q-uv\le g. \tag{6.3}
\]
The last inequality is Ding--Song--Sun, Corollary 1.3, on the deleted-edge graph. In the present nonnegative-field case it also follows by integrating the GHS inequality. The two inequalities preceding it follow from GKS.

Put \(t=\tanh K\). Inserting the edge gives exactly
\[
 \delta:=\langle\sigma_a\sigma_b\rangle_H-G_{ab}
 =\frac{(1-t^2)(q-g)}{(1+tq)(1+tg)},
\]
\[
 m_am_b=\frac{(u+tv)(v+tu)}{(1+tq)^2}
 =\frac{(1+t^2)uv+t(u^2+v^2)}{(1+tq)^2}
 \ge\frac{(1+t)^2uv}{(1+tq)^2}.
\]
If \(uv=0\), (6.3) and \(q\ge g\) give \(\delta=0\), so the claim follows. Otherwise,
\[
 \frac{\delta}{m_am_b}
 \le\frac{1-t}{1+t}\frac{1+tq}{1+tg}
 \le\frac{1-t}{1+tg}
 \le1-t,
\]
where \(q\le1\) and \(g\ge0\) were used. Taking increasing finite fields proves the pinned-spin version by continuity. On a two-spin graph with only the edge \(ab\), take both fields to \(+\infty\): then \(m_am_b\to1\) and \(\delta\to1-\tanh K\), proving sharpness. \(\square\)

For a critical free box and two adjacent interior sites, (6.2) improves the usual plus-boundary energy-response bound by a fixed factor \(1-\tanh\beta_c<1\). It still gives no factor tending to zero with the ratio of the pair diameter to the box size. Moreover, an arbitrary boundary configuration induces fields of mixed signs; (6.2) is not an estimate for the absolute response over such configurations, and it does not alone bound the conditional-projection norm proposed in `planar-method.md`.

## 7. Check and failed extension

`check/even_fusion.py` checks (2.2)--(2.4) exactly in a multivariate polynomial ring, exhaustively evaluates spin correlations on random finite ferromagnetic graphs, verifies the sharp four-cycle equality, and compares the perimeter formula against independent enumeration on small subdivided rectangles. It also directly enumerates graph laws with nonnegative fields to check (6.2). The long-rectangle values are generated by exact rational expressions in \(\tau\); their limit is proved by (4.2), not inferred from numerical fitting.

Failed extension recorded: replacing the microscopic coupling by a presumed positive coupling of a block spin or pair at every larger scale is unjustified. The subdivided four-cycle disproves the corresponding general finite-graph assertion. The elementary Bernoulli minorization also cannot establish a scale-independent intersection probability; its connection length is microscopic.

<a id="source"></a>
## Source

- M. Aizenman, H. Duminil-Copin, V. Tassion, S. Warzel, *Emergent Planarity in two-dimensional Ising Models with finite-range Interactions*, primary author PDF, equation (1.5) and Lemma 2.1: <https://www.ihes.fr/~duminil/publi/2018universality_pfaffian.pdf>. Accessed 2026-10-07. The switching identity used here is valid on general graphs; the planar consequences in that paper are not imported into three dimensions.
- H. Duminil-Copin, *Random currents expansion of the Ising model*, primary author PDF, Section 3 and equation (24): <https://www.unige.ch/~duminil/publi/2016EMS_proceedings.pdf>. Accessed 2026-10-07. Used to check source conventions and the zero-field GKS/current setup.
- J. Ding, J. Song, R. Sun, *A New Correlation Inequality for Ising Models with External Fields*, arXiv:2107.09243v3, Corollary 1.3, equation (1.4), and Remark 1.4: <https://arxiv.org/html/2107.09243v3>. Accessed 2026-10-07. Only the two-point covariance comparison is used in (6.3); the local coefficient in (6.2) is derived explicitly here.
- M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, arXiv:1912.07973v4, Lemma A.1 and equation (A.10): <https://arxiv.org/html/1912.07973v4>. Accessed 2026-10-07. The general finite-current source-cluster argument, not a dimension-four theorem, enters (5.6).

The calculations in Sections 2--4 and the proof of the Bernoulli representation in Section 5 are included to make this note independently reviewable. They are not attributed as new results of the cited papers.
