# Annealed root information and a squared-connectivity obstruction

Research date: 2026-10-08. This development note examines the information retained by a merger of independent fair color roots. It proves an exact posterior likelihood identity, a lost-root relative-entropy bound, and a two-partition formula for the annealed chi-square divergence. A counterexample then shows that square summability of all pair-connectivity increments does not imply bounded physical-spin entropy or absolute continuity for general fair-root partition mixtures, even with a uniform single-spin odds bound of three and ferromagnetic hyperedge interactions satisfying the FKG lattice condition. A sparse plane embedding also admits one coupling with identical physical allocations and finite weighted disagreement for every weight in the accepted whole-plane theorem.

The counterexample is not the critical nearest-neighbor Ising model or its actual induced-domain FK coupling. It blocks a proposed general inference from squared pair increments and finite energy. It does not decide the complete-plane entropy or absolute-continuity question in the prescribed geometry. The accepted [physical color-transport theorem](homogeneous-physical-color-transport.md) and [weighted whole-plane theorem](weighted-whole-plane-transport.md) remain unchanged.

## Finite partition

Let \(D\) be a finite set of observed labels. A partition \(\pi\) of \(D\) has \(k(\pi)\) blocks. Its fair-root color law is

\[
q_\pi(x)=2^{-k(\pi)}\mathbf 1_{\{x\text{ is constant on every block of }\pi\}},
\qquad x\in\{-1,+1\}^D.
\tag{1}
\]

Suppose a probability law \(\Gamma\) couples partitions \(\pi\preceq\rho\), with every \(\pi\)-block contained in one \(\rho\)-block. Write

\[
m=k(\pi)-k(\rho),\qquad
C_\rho=\{x:x\text{ is constant on every }\rho\text{-block}\},
\qquad
P=\mathbb E_\Gamma q_\pi,\quad Q=\mathbb E_\Gamma q_\rho.
\tag{2}
\]

Under the lower joint law \(\mathsf P(d\gamma,dx)=\Gamma(d\gamma)q_\pi(x)\), where \(\gamma=(\pi,\rho)\), and the upper joint law \(\mathsf Q(d\gamma,dx)=\Gamma(d\gamma)q_\rho(x)\), the exact likelihood is

\[
\frac{d\mathsf Q}{d\mathsf P}(\gamma,x)
=2^m\mathbf 1_{C_\rho}(x),
\qquad
q_\pi(C_\rho)=2^{-m}.
\tag{3}
\]

In particular the quenched normalizer is exact. The upper color law has one independent fair sign for each surviving root; the factor \(2^m\) compensates precisely for the constraints imposed on the lower roots.

## Annealed likelihood

Marginalizing the joint laws in (3) gives the normalized annealed likelihood

\[
\boxed{
\frac{dQ}{dP}(x)
=\mathbb E_{\mathsf P}\!\left[2^m\mathbf 1_{C_\rho}(X)\mid X=x\right].
}
\tag{4}
\]

The conditional expectation uses the lower posterior law of the partition pair. When \(\pi\) is random, it is generally not the unconditional law \(\Gamma\). Consequently an unconditional average of a merger indicator or a replacement of its factor \(2^m\) by a mean normalizer is not the likelihood in (4).

The relative-entropy chain rule gives the exact information identity

\[
\boxed{
D(Q\Vert P)
=(\log 2)\mathbb E_\Gamma m
-\mathbb E_Q D\!\left(
\mathsf Q(\gamma\mid X)\Vert\mathsf P(\gamma\mid X)
\right)
\le(\log 2)\mathbb E_\Gamma m.
}
\tag{5}
\]

Indeed \(D(\mathsf Q\Vert\mathsf P)=(\log2)\mathbb E_\Gamma m\) by (3), and the same joint entropy decomposes into the marginal entropy and the displayed posterior entropy. This identifies exactly the information discarded by annealing. Quenched root loss can overestimate the spin entropy substantially.

Writing \(\operatorname{Aff}(P,Q)=\sum_x\sqrt{P(x)Q(x)}\), Cauchy--Schwarz at each \(x\) also gives

\[
\operatorname{Aff}(P,Q)
\ge\mathbb E_\Gamma\operatorname{Aff}(q_\pi,q_\rho)
=\mathbb E_\Gamma 2^{-m/2}.
\tag{6}
\]

The direction of (5) matters. If a deterministic merger loses at least one root, the lower law charges configurations forbidden by the upper law, so \(D(q_\pi\Vert q_\rho)=\infty\). Annealing can remove these zeros, but (5) alone supplies no reverse-entropy bound.

## Two-partition overlap

There is an exact annealed second-moment identity when the lower partition is fixed. Identify its \(n=k(\pi)\) blocks with \(n\) independent fair signs, and view each random upper partition \(\rho\) as a partition of these labels. Put \(m(\rho)=n-k(\rho)\). If \(\rho'\) is an independent copy and \(\rho\vee\rho'\) is their least common coarsening, then

\[
\boxed{
\chi^2(Q\Vert P)
=\mathbb E_{\rho,\rho'}
2^{m(\rho)+m(\rho')-m(\rho\vee\rho')}-1.
}
\tag{7}
\]

To prove this, the lower signs are independent of the random upper partition, so (4) becomes \(L(x)=\mathbb E_\rho[2^{m(\rho)}\mathbf1_{C_\rho}(x)]\). Also \(C_\rho\cap C_{\rho'}=C_{\rho\vee\rho'}\), whose lower probability is \(2^{-m(\rho\vee\rho')}\). Expanding \(\mathbb E_P L^2-1\) proves (7).

The exponent measures the overlap of two sets of root-equality constraints. A bound on the individual pair-connection probabilities need not control this overlap. The following calculation makes the missing information explicit.

## Rare coherent merger

Take \(b\ge2\) independent fair signs, let \(P_b\) be their product law, and put

\[
C=\{x_1=\cdots=x_b\},\qquad
a=P_b(C)=2^{1-b}.
\]

Merge all \(b\) roots with probability \(p\in[0,1)\), and retain the singleton partition otherwise. The resulting fair-root mixture \(Q_{b,p}\) has likelihood

\[
L_{b,p}(x)=1-p+\frac p a\mathbf1_C(x),
\qquad
Q_{b,p}(C)=q=a+(1-a)p.
\tag{8}
\]

Therefore

\[
\begin{aligned}
D(Q_{b,p}\Vert P_b)
&=q\log(1-p+p/a)+(1-q)\log(1-p),\\
D(P_b\Vert Q_{b,p})
&=-a\log(1-p+p/a)-(1-a)\log(1-p),\\
J(P_b,Q_{b,p})
&=p(1-a)\log\frac{1-p+p/a}{1-p},\\
\chi^2(Q_{b,p}\Vert P_b)
&=p^2(a^{-1}-1)=p^2(2^{b-1}-1).
\end{aligned}
\tag{9}
\]

Here \(J(P,Q)=D(P\Vert Q)+D(Q\Vert P)\). For two roots, \(a=1/2\) and \(L_{2,p}=1+px_1x_2\). Each directional relative entropy is \(p^2/2+O(p^4)\) as \(p\to0\), whereas the quenched bound (5) is \(p\log2\). Thus a rare merger can have quadratic annealed information cost.

However the coefficient in the last line of (9) grows exponentially in the number of coherently merged roots. In fact

\[
2^{b-1}\mathbf1_C(x)
=\sum_{\substack{S\subset\{1,\ldots,b\}\\|S|\text{ even}}}
\prod_{i\in S}x_i.
\tag{10}
\]

One proof expands \(\prod_{i=2}^b(1+x_1x_i)\); the expansion gives every even subset exactly once, and the product equals \(2^{b-1}\mathbf1_C\). All \(2^{b-1}-1\) nonconstant even Fourier coefficients of \(L_{b,p}\) equal \(p\), while only \(\binom b2\) of them are pair coefficients. Formula (9) is also immediate from their orthogonality under \(P_b\).

## Dyadic counterexample

For every integer \(k\ge1\), take \(2^{k-1}\) disjoint blocks \(B_{k,j}\), each containing \(b_k=k+1\) labels. Let \(P\) be the independent fair-sign law on all labels. Independently in each block, merge all its singleton roots with probability

\[
p_k=2^{-k}=2^{1-b_k}=P(C_{k,j}),
\tag{11}
\]

and otherwise leave them separate. Assign independent fair signs to the resulting blocks and call the complete color law \(Q\). This is a probability law on a countable set of observed spins, constructed from an explicit random coarsening of the lower singleton partition. Its block factors are independent and, by (8), satisfy

\[
\frac{dQ_{k,j}}{dP_{k,j}}(x)
=1-p_k+\mathbf1_{C_{k,j}}(x)
=\begin{cases}
2-p_k,&x\in C_{k,j},\\
1-p_k,&x\notin C_{k,j}.
\end{cases}
\tag{12}
\]

Every spin has mean zero under both laws. For two distinct labels in the same block their correlation increment is \(p_k\); for labels in different blocks it is zero. Hence the entire squared pair-increment budget is exactly

\[
\boxed{
\sum_{\{u,v\}}
\left[Q(x_ux_v)-P(x_ux_v)\right]^2
=\sum_{k\ge1}2^{k-1}\binom{k+1}{2}2^{-2k}
=\sum_{k\ge1}\frac{k(k+1)}{2^{k+2}}
=2.
}
\tag{13}
\]

The sum is over unordered distinct pairs. In the underlying partition model it is exactly the sum of the squared connectivity increments.

The covariance matrix of one block has eigenvalues \(1-p_k\), with multiplicity \(k\), and \(1+kp_k\), with multiplicity one. They all lie in \([1/2,3/2]\). Thus the complete covariance operators are uniformly bounded and invertible, while their difference has squared Hilbert--Schmidt norm \(4\), the ordered version of (13). These quadratic properties also coexist with the singularity proved below.

Both laws have uniform finite energy. Under \(Q\), flipping one spin changes the block likelihood by a factor between \(1/3\) and \(3\), since

\[
\frac{2-p_k}{1-p_k}\le3,
\qquad 0<p_k\le\frac12.
\tag{14}
\]

All other block factors cancel. Thus the same bound holds for a one-spin conditional odds ratio given every other spin, and after any marginalization by summing the paired probabilities. Under \(P\) every such odds ratio equals one.

There is also an exact ferromagnetic hyperedge representation:

\[
\frac{dQ_{k,j}}{dP_{k,j}}(x)
=(1-p_k)\exp\{J_k\mathbf1_{C_{k,j}}(x)\},
\qquad
J_k=\log\frac{2-p_k}{1-p_k}\in[\log2,\log3].
\tag{15}
\]

The indicator of the two extremal sign configurations is supermodular on the Boolean lattice. If neither input is extremal, its supermodularity inequality has zero on the right; if either input is extremal, the inputs are comparable and equality holds. Hence every factor in (15), and their finite products, satisfies the FKG lattice condition. Expanding the positive hyperedge factor as \(1+(e^{J_k}-1)\mathbf1_C\) gives its fair-root representation, with marginal hyperedge-opening probability \(p_k\). The interaction order \(k+1\) is unbounded; this is not a nearest-neighbor pair-Ising representation.

## Entropy growth

For one block, abbreviate \(p=p_k\). Substituting \(a=p\) in (9) gives

\[
\begin{aligned}
d_+(p)&:=D(Q_{k,j}\Vert P_{k,j})
=p(2-p)\log(2-p)+(1-p)^2\log(1-p),\\
d_-(p)&:=D(P_{k,j}\Vert Q_{k,j})
=-p\log(2-p)-(1-p)\log(1-p),\\
j(p)&:=J(P_{k,j},Q_{k,j})
=p(1-p)\log\frac{2-p}{1-p},\\
a(p)&:=\operatorname{Aff}(P_{k,j},Q_{k,j})
=p\sqrt{2-p}+(1-p)^{3/2}.
\end{aligned}
\tag{16}
\]

Their expansions at zero are

\[
\begin{aligned}
d_+(p)&=(2\log2-1)p+O(p^2),\\
d_-(p)&=(1-\log2)p+O(p^2),\\
j(p)&=(\log2)p+O(p^2),\\
1-a(p)&=\left(\frac32-\sqrt2\right)p+O(p^2).
\end{aligned}
\tag{17}
\]

Let \(P^{[K]},Q^{[K]}\) observe every block of scales \(1\le k\le K\). Product entropy is additive, and \(2^{k-1}p_k=1/2\), while \(\sum_k2^{k-1}p_k^2<\infty\). Thus

\[
\begin{aligned}
D(Q^{[K]}\Vert P^{[K]})
&=\frac{2\log2-1}{2}K+O(1),\\
D(P^{[K]}\Vert Q^{[K]})
&=\frac{1-\log2}{2}K+O(1),\\
J(P^{[K]},Q^{[K]})
&=\frac{\log2}{2}K+O(1).
\end{aligned}
\tag{18}
\]

In particular no universal constant depending only on the odds bound in (14) can bound these entropies by the squared pair budget in (13), even before taking the infinite observation.

## Product singularity

The complete laws \(P,Q\) are mutually singular. This can be proved directly from their finite likelihoods, without invoking an infinite-product equivalence theorem.

Because a normalized likelihood \(L\) satisfies \(1-\mathbb E_P\sqrt L=\frac12\mathbb E_P(\sqrt L-1)^2\), equation (12) gives, for \(0<p\le1/2\),

\[
\begin{aligned}
1-a(p)
&=\frac12\left[
p(\sqrt{2-p}-1)^2
+(1-p)(\sqrt{1-p}-1)^2
\right]\\
&\ge c_*p,
\qquad c_*:=\frac12\left(\sqrt{\frac32}-1\right)^2>0.
\end{aligned}
\tag{19}
\]

Independence and (11) imply

\[
A_K:=\operatorname{Aff}(P^{[K]},Q^{[K]})
=\prod_{k=1}^K a(p_k)^{2^{k-1}}
\le\exp\left\{-c_*\sum_{k=1}^K2^{k-1}p_k\right\}
=e^{-c_*K/2}\longrightarrow0.
\tag{20}
\]

Let \(L_K=dQ^{[K]}/dP^{[K]}\) and let \(E_K=\{L_K\ge1\}\), viewed as cylinder events on the complete spin space. On \(E_K\), \(1\le\sqrt{L_K}\), and on its complement, \(L_K\le\sqrt{L_K}\). Consequently

\[
P(E_K)\le A_K,
\qquad
Q(E_K^c)\le A_K.
\tag{21}
\]

The right side is summable in \(K\) by (20). The first Borel--Cantelli lemma therefore shows that \(P\)-almost surely only finitely many \(E_K\) occur, whereas \(Q\)-almost surely every sufficiently large \(E_K\) occurs. The measurable event \(E=\bigcup_N\bigcap_{K\ge N}E_K\) has \(P(E)=0\) and \(Q(E)=1\). This proves mutual singularity despite (13)--(15).

The obstruction persists with an arbitrarily small squared pair budget. Replacing each merger probability \(p_k\) by \(\theta p_k\), for any fixed \(0<\theta\le1\), changes the likelihood in (12) to \(1-\theta p_k+\theta\mathbf1_C\). The squared pair budget becomes \(2\theta^2\), the one-spin odds bound becomes \((2+\theta)/(2-\theta)\), and the block affinity defect is

\[
\left(1+\frac\theta2-\sqrt{1+\theta}\right)p_k+O(p_k^2).
\tag{22}
\]

Its coefficient is strictly positive for \(\theta>0\), so the same product-affinity argument again proves singularity. Small fixed local odds variation does not repair the inference.

## Retained majority cost

The exact majority construction from the accepted physical transport theorem can also be evaluated here. With unit observed weights, a merged block of \(b\) old singleton roots has physical majority cost

\[
c_b=b-\mathbb E|S_b|,
\qquad S_b=\sum_{i=1}^b\varepsilon_i,
\qquad
\mathbb E|S_b|
=b\,2^{1-b}\binom{b-1}{\lfloor(b-1)/2\rfloor}.
\tag{23}
\]

The word physical refers to the convention in the accepted theorem: a mismatch of one common color sign changes two physical spins. For single-sign Hamming cost alone, the corresponding cost is \(c_b/2\). Formula (23) follows by writing \(\mathbb E|S_b|=b\mathbb E[\varepsilon_1\operatorname{sgn}(S_b)]\) and averaging first over \(\varepsilon_1\), with \(\operatorname{sgn}(0)=0\).

Since \(\mathbb E|S_b|\le\sqrt b\) and the majority-root maximum-weight bound gives \(c_b\le b-1\), the retained cost has order \(b\). Through scale \(K\), the expected lost-root count, exact retained majority cost, and merger-pair count are respectively

\[
\begin{aligned}
\mathbb E m^{[K]}
&=\sum_{k=1}^K2^{k-1}p_k k
=\frac{K(K+1)}4,\\
T_K
&=\sum_{k=1}^K2^{k-1}p_k c_{k+1}
=\frac12\sum_{k=1}^K c_{k+1}
=\frac{K^2}{4}+O(K^{3/2}),\\
R_K
&=\sum_{k=1}^K2^{k-1}p_k\binom{k+1}{2}
=\frac{K(K+1)(K+2)}{12}.
\end{aligned}
\tag{24}
\]

For the middle asymptotic, \(\frac12\sum_{k=1}^K(k+1)=K(K+3)/4\), and the subtracted expectation is at most \(\frac12\sum_{k=1}^K\sqrt{k+1}=O(K^{3/2})\). Thus keeping the exact majority cost improves the cubic pair count to a quadratic cost here, and annealing improves the actual entropy further to the linear growth in (18). None of these improvements yields a finite complete-observation entropy or equivalence in this example.

## Sparse plane embedding

The same singular pair can be placed on the complete folded physical plane \(\mathcal A=\{(r,x):r\ge0,\ x\in\mathbb Z\}\), with spins \(\sigma_{r,x},\tau_{r,x}\). At depth \(r=0\), place every block of scale \(k\) consecutively, starting at \(x_k=\lceil e^{4k^2}\rceil\); the interval used has length \(2^{k-1}(k+1)\). These intervals are disjoint because their starting points grow faster than their displayed lengths. Put the block color labels on the corresponding \(\sigma\) spins. Give every remaining \(\sigma\) spin an independent fair sign, identically coupled at the two endpoints.

Couple the block \(\sigma\) signs by the independent majority construction: sample the lower independent roots and the merger coins, retain the roots when no merger occurs, and otherwise choose the upper root by their majority with a fair tie coin. Conditional on the partition, the upper root is fair by sign reversal; different blocks are independent. Thus the two \(\sigma\) marginals are precisely the embedded \(P,Q\).

Independently sample common fair signs \(\alpha_{r,x}\), and at endpoint \(i\in\{0,1\}\) set \(\tau^i_{r,x}=\alpha_{r,x}\sigma^i_{r,x}\). In each marginal, the \(\tau\) spins are independent fair signs independent of the complete \(\sigma\) configuration. Both full physical laws therefore retain the odds bound and FKG lattice condition above. Under this one coupling their allocation variables agree everywhere:
\[
\sigma^0_{r,x}\tau^0_{r,x}
=\sigma^1_{r,x}\tau^1_{r,x}
=\alpha_{r,x}.
\]
In particular their allocations are ordered as equality. Every differing block color changes both physical spins, so its expected physical Hamming cost is exactly \(p_kc_{k+1}\). Singular events from (21) still depend only on the block \(\sigma\) spins, proving singularity of these complete physical plane laws.

Let \(d_v=\sum_{r,x}v_{r,x}[\mathbf1_{\{\sigma^0_{r,x}\ne\sigma^1_{r,x}\}}+\mathbf1_{\{\tau^0_{r,x}\ne\tau^1_{r,x}\}}]\) count both physical spins. For the accepted weight \(v_{\zeta,p}(r,x)=e^{-\zeta r}[1+\log(1+|x|)]^{-p}\), with \(\zeta>0,p>1\), every site of scale \(k\) has weight at most \((1+4k^2)^{-p}\). All differences lie at \(r=0\). Consequently this same coupling, which does not depend on \(\zeta,p\), satisfies
\[
\boxed{
\mathbb E d_{v_{\zeta,p}}
\le\sum_{k\ge1}
\frac{2^{k-1}p_kc_{k+1}}{(1+4k^2)^p}
\le\sum_{k\ge1}\frac{k+1}{2(1+4k^2)^p}
<\infty
\qquad(\zeta>0,\ p>1).
}
\tag{25}
\]
Finiteness follows by comparison with \(\sum_k k^{1-2p}\). This embedding preserves the squared pair budget (13) for the \(\sigma\) spins; every other two-spin correlation is unchanged. It exhibits explicitly why even simultaneous weighted coupling for all the accepted weights, together with equal physical allocations, does not alone imply absolute continuity. Its sparse hyperedge interaction has no claimed relation to the actual critical twist geometry or its conditional free-color law. Given the allocation \(\alpha\), these artificial \(\sigma\)-hyperedges generally connect labels of both allocation colors; the two conditional colors are therefore not independent free pair-Ising laws. In particular the embedded cross-layer correlations \(P(\sigma_a\tau_b)=Q(\sigma_a\tau_b)=0\) all vanish. The artificial laws do not satisfy the accepted model's special cross-layer response representation.

## Application boundary

For deterministic ordered color domains and a common observed subset, the normalized fair-root laws in (1)--(7) apply directly to the observed trace partitions. The bound (5) replaces a count of merged pairs by a count of lost observed roots and explicitly identifies the posterior correction discarded by the quenched bound. Formula (7) suggests that a second-moment approach needs control of overlapping merger constraints or of higher-order color information, beyond individual pair increments.

The actual physical problem also has random ordered allocations \(A\subset B\). Under a shared allocation-pair coupling, lower and upper physical configurations have different observed products \(\sigma_a\tau_a\) whenever \(a\in D\cap(B\setminus A)\). Their quenched physical supports are then disjoint. The root-only likelihood identity cannot be applied to these two full physical joint laws by ignoring the allocation mismatch. It applies to their common-domain color comparison, not automatically to their full annealed physical laws.

There is a concrete pair-Ising constraint absent from the counterexample. For four distinct labels in a block of scale \(k\ge3\), its truncated four-point function is
\[
\kappa_4
=Q(x_1x_2x_3x_4)
-\sum_{\text{three pairings}}Q(x_ix_j)Q(x_\ell x_m)
=p_k-3p_k^2>0.
\tag{26}
\]
The zero-field ferromagnetic pair-Ising Lebowitz inequality requires the opposite sign. Hence the hyperedge model cannot be silently identified with an actual free pair-Ising color law, even though it has the fair-root representation and satisfies FKG. The additional pair-Ising information is a substantive restriction.

A complementary full-graph calculation makes this distinction explicit. On a fixed finite graph, let two zero-field ferromagnetic pair-Ising laws have ordered couplings \(J_e^0\le J_e^1\), with every vertex's total incident coupling at most \(B<\infty\). Put \(\Delta J_e=J_e^1-J_e^0\) and \(\Delta G_e=G_e^1-G_e^0\). Single-site conditioning gives \(|G_e|\le\tanh B\) along the interpolation, and hence \(\operatorname{Var}(\sigma_u\sigma_v)\ge\operatorname{sech}^2B\). GKS makes every other edge covariance nonnegative. Interpolating the edge correlation and using the exact Gibbs likelihood therefore gives
\[
\Delta G_e\ge\operatorname{sech}^2(B)\Delta J_e,
\qquad
J(P_{J^0},P_{J^1})
=\sum_e\Delta J_e\Delta G_e
\le\cosh^2(B)\sum_{e:\Delta J_e>0}(\Delta G_e)^2.
\tag{27}
\]
This is a valid quadratic bound for the full graph, involving its changed interaction edges. If an induced color domain is enlarged, these include the added bonds after extending the smaller graph by isolated vertices. Marginalization does not replace the right side by squared pair responses only on the remote observed plane. The counterexample concerns that proposed compression under the weaker hypotheses, not the full-graph identity (27).

The subsequent [all-even increment comparison](wick-increment-comparison.md) bounds every even observed correlation increment by its Gaussian pairing-polynomial increment for actual ordered zero-field ferromagnetic pair-Ising laws, with coefficient one and repeated labels allowed. Its pair-increment bound retains the upper-endpoint pairing factors. It does not remove the correlated-reference likelihood denominator or establish complete-plane entropy or absolute continuity.

The counterexample establishes the precise obstruction: fair independent cluster signs, monotone partition coarsening, FKG, uniform finite energy, and a finite sum of squared pair-connectivity increments do not together imply a finite entropy or absolute continuity of the complete spin observation. The exponentially many higher even constraints in (10) can carry information invisible to that squared pair sum. This leaves open whether the specific critical cubic geometry, its actual FK law, or its homogeneous transverse telescope controls the needed overlap information. No such control is asserted here.

## Provenance

The majority-information subagent developed the posterior identity, the two-partition overlap formula, the rare-merger counterexample, and the equal-allocation form of its physical embedding. The coordinating lattice-response author requested the squared-connectivity obstruction, discussed the two-root cancellation and physical allocation-support issue, and supplied the hyperedge/FKG refinement, covariance-spectrum observation, sparse spatial placement, four-point scope marker, and full-graph pair-Ising comparison. These are development contributions, not independent review. The fresh nonparticipating [complete review](../msg/majority-root-quadratic-information-obstruction-review.md) passed all twenty-seven equations and the full proof without correction. This canonical note preserves the [reviewed message source](../msg/majority-root-quadratic-information-obstruction.md), including all twenty-seven equations and the complete proof. Canonical correspondence and the scoped predecessor pointer also passed that independent review. No shared navigation file, old proof verification, or commit is changed.
