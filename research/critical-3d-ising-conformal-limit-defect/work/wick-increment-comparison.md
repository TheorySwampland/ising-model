# Ordered comparison of all even Ising moment increments

Research date: 2026-10-09. For actual zero-field ferromagnetic pair-Ising laws with ordered couplings, every even observed correlation increment is bounded by the increment of its Gaussian pairing polynomial. The coefficient is one at every order. The proof expresses the pairing remainder as a positive sum of normalized two-replica clock characters and lower-order remainders. A finite Fourier filter supplies the required coefficients uniformly in the order.

This controls higher correlations of two correlated endpoint laws. It does not replace the denominator in their observed likelihood ratio. A calculation with disjoint ferromagnetic pairs shows that the density difference in the uniform-spin reference norm can grow exponentially even while the actual endpoint relative entropies tend to zero. Thus the moment comparison and the remaining likelihood problem are distinguished by an explicit actual pair-Ising calculation.

The sole clock input is the accepted [normalized character comparison](signed-energy-product.md#normalized-clock-comparison), together with its exact [two-replica representation](signed-energy-product.md#replica-identity-and-proof-of-the-theorem). Ordinary GKS is used for nonnegative even spin moments and their coupling monotonicity. No general-order Ursell-monotonicity theorem, approximate Gaussian spin law, or conditional infinite-volume color law is assumed.

## Finite model and labeled moment

Let \(H=(V,E)\) be a finite graph, with free boundary, zero external field, and finite nonnegative pair couplings. Write
\[
\mu_J(\sigma)=Z_J^{-1}
\exp\left\{\sum_{e=uv\in E}J_e\sigma_u\sigma_v\right\},
\qquad 0\le J_e^0\le J_e^1<\infty.
\tag{1}
\]
An observed list \(x_1,\ldots,x_{2m}\in V\) may contain repeated physical vertices. Its index set is \(A=\{1,\ldots,2m\}\). For a subset \(B\subset A\), define
\[
G_J(B)=\mu_J\prod_{i\in B}\sigma_{x_i},
\qquad G_J(\varnothing)=1,
\qquad g_J(i,j)=G_J(\{i,j\}).
\]
For even \(B\), let \(\mathcal P_2(B)\) denote its perfect matchings and put
\[
W_J(B)=\sum_{\pi\in\mathcal P_2(B)}
\prod_{\{i,j\}\in\pi}g_J(i,j),
\qquad W_J(\varnothing)=1,
\qquad D_J(B)=W_J(B)-G_J(B).
\tag{2}
\]
Matchings refer to the labeled positions, even when physical vertices coincide. Thus \(g_J(i,j)=1\) if \(x_i=x_j\), whereas the moment \(G_J(B)\) reduces physical repetitions modulo two in the usual way.

**Theorem.** At every even order \(2m\ge2\),
\[
\boxed{
\begin{gathered}
0\le D_{J^0}(A)\le D_{J^1}(A),\\
0\le G_{J^1}(A)-G_{J^0}(A)
\le W_{J^1}(A)-W_{J^0}(A)\\
\le
\sum_{\{i,j\}\subset A}
\big[g_{J^1}(i,j)-g_{J^0}(i,j)\big]\,
W_{J^1}(A\setminus\{i,j\}).
\end{gathered}
}
\tag{3}
\]
The last sum is over unordered pairs of distinct index positions. The observed pairs need not be interaction edges. The assertion is about the actual normalized endpoint measures in (1), including their observed marginals.

## Normalized clock input

Take two independent replicas \(\sigma,\tau\) with law \(\mu_J\), and define the four-state variable
\[
z_v=e^{i\theta_v}
=\frac{e^{-i\pi/4}}{\sqrt2}(\sigma_v+i\tau_v),
\qquad
2\cos(\theta_u-\theta_v)
=\sigma_u\sigma_v+\tau_u\tau_v.
\tag{4}
\]
The resulting clock law has exponent \(2\sum_eJ_e\cos(\theta_u-\theta_v)\). The accepted comparison says that for every integer charge vector \(q\in\mathbb Z^V\),
\[
0\le
\left\langle\cos\left(\sum_vq_v\theta_v\right)\right\rangle^{\rm clk}_{J^0}
\le
\left\langle\cos\left(\sum_vq_v\theta_v\right)\right\rangle^{\rm clk}_{J^1}.
\tag{5}
\]
This is a comparison of normalized expectations. It applies to arbitrary integer charges, not only to a pair character. The factor two in the clock exponent agrees with the representation in (4) and preserves the coupling order.

For \(R\subset A\), assign sign \(-1\) to its positions and \(+1\) to all remaining positions, and set
\[
F_J(R)=
\left\langle
\cos\left(\sum_{i\notin R}\theta_{x_i}
-\sum_{i\in R}\theta_{x_i}\right)
\right\rangle^{\rm clk}_J.
\]
Every \(F_J(R)\) is nonnegative and increases under ordered nonnegative couplings by (5). Repeated physical labels simply add their signed charges at the same vertex, so they cause no restriction on this use of (5).

## Residue-class character sum

Fix \(m\ge2\), and retain precisely the masks
\[
\mathcal R_m=\{R\subset A:|R|\equiv m-2\pmod4\}.
\]
Expand \(\prod_{i\notin R}z_{x_i}\prod_{i\in R}\overline z_{x_i}\) using (4). Its overall phase is
\(e^{-i\pi(m-|R|)/2}=-1\) on this residue class. Choosing the \(\tau\) term at positions \(B\) contributes \(i^{|B|}(-1)^{|B\cap R|}\). The two replicas are independent, and every odd-cardinality spin product vanishes by global spin flip. Taking real parts therefore gives the exact identity
\[
F_J(R)
=-2^{-m}\sum_{\substack{B\subset A\\|B|\ {\rm even}}}
(-1)^{|B|/2+|B\cap R|}
G_J(B)G_J(A\setminus B),
\qquad R\in\mathcal R_m.
\tag{6}
\]
The expansion remains valid for repeated physical vertices: it is an expansion over labeled factors, and the replica moments perform the physical cancellations afterward.

For an even subset \(B\), put \(b=|B|\). The finite Fourier filter on residues modulo four gives
\[
\begin{aligned}
S_m(B)
&:=\sum_{R\in\mathcal R_m}(-1)^{|B\cap R|}\\
&=\frac14\sum_{\ell=0}^3
i^{-\ell(m-2)}
(1-i^\ell)^b(1+i^\ell)^{2m-b}.
\end{aligned}
\tag{7}
\]
For \(0<b<2m\), the terms \(\ell=0,2\) vanish. At \(\ell=1\),
\[
i^{-(m-2)}(1-i)^b(1+i)^{2m-b}
=2^m i^{2-b}
=-2^m(-1)^{b/2},
\]
and the \(\ell=3\) term is its identical real conjugate. At the endpoints, count the masks directly by the same filter. Consequently
\[
S_m(B)=
\begin{cases}
a_m,&B=\varnothing,\\
-2^{m-1}(-1)^{|B|/2},&0<|B|<2m,\ |B|\ {\rm even},\\
(-1)^m a_m,&B=A,
\end{cases}
\qquad
a_m=2^{2m-2}-2^{m-1}.
\tag{8}
\]
When \(B=\varnothing\), the \(\ell=1,3\) terms in (7) each contribute \(-2^m\), while \(\ell=0\) contributes \(2^{2m}\) and \(\ell=2\) contributes zero. This gives the displayed count \(a_m\). For \(B=A\), every allowed mask has parity \(m\), giving the last sign.

Summing (6) and substituting (8) proves
\[
\boxed{
\mathcal R_J(A):=\sum_{R\in\mathcal R_m}F_J(R)
=\frac12
\sum_{\substack{B\subset A\\0<|B|<2m\\|B|\ {\rm even}}}
G_J(B)G_J(A\setminus B)
-c_mG_J(A),
\qquad c_m=2^{m-1}-1.
}
\tag{9}
\]
Both complementary masks are intentionally counted. In particular, at four labels the sum contains the all-plus and all-minus characters, fixing the normalization in (9). The quantity \(\mathcal R_J(A)\) is nonnegative and coupling-monotone because it is a finite sum of the normalized characters in (5).

## Matching combinatorics and positive recursion

For each full matching of \(A\), a subset \(B\) contributing to
\(W_J(B)W_J(A\setminus B)\) must be a union of some of its \(m\) matched pairs. There are exactly \(2^m-2\) nonempty proper choices. Thus
\[
\frac12
\sum_{\substack{B\subset A\\0<|B|<2m\\|B|\ {\rm even}}}
W_J(B)W_J(A\setminus B)
=c_m W_J(A).
\tag{10}
\]
This counts matchings of the labeled positions, so coincident physical vertices do not alter the multiplicity.

Subtract (9) from the pairing identity, and use
\[
W_J(B)W_J(B^c)-G_J(B)G_J(B^c)
=D_J(B)W_J(B^c)+G_J(B)D_J(B^c),
\qquad B^c=A\setminus B.
\]
The exact recursion is
\[
\boxed{
c_mD_J(A)
=\mathcal R_J(A)
+\frac12
\sum_{\substack{B\subset A\\0<|B|<2m\\|B|\ {\rm even}}}
\left[D_J(B)W_J(B^c)+G_J(B)D_J(B^c)\right].
}
\tag{11}
\]
Every moment and character here retains its actual Gibbs normalizer.

At order zero and two, \(D_J=0\). Suppose nonnegativity and coupling monotonicity have been proved at every smaller even order. GKS makes \(G_J(B)\) nonnegative and coupling-monotone, including after reduction of repeated physical labels. The pairing polynomial \(W_J(B)\) has the same properties because all of its pair factors do. The induction hypothesis gives those properties for \(D_J(B)\) and \(D_J(B^c)\). Every product on the right of (11) is therefore nonnegative and coupling-monotone, as is \(\mathcal R_J(A)\). Since \(c_m>0\) for \(m\ge2\), division proves both properties for \(D_J(A)\). This completes the induction at every order.

The comparison of \(D_{J^0}\) and \(D_{J^1}\) is exactly
\(\Delta G(A)\le\Delta W(A)\). GKS supplies the lower bound \(\Delta G(A)\ge0\). Finally, for each matching and its nonnegative ordered factors,
\[
\prod_{e\in\pi}g_1(e)-\prod_{e\in\pi}g_0(e)
\le
\sum_{e\in\pi}[g_1(e)-g_0(e)]
\prod_{f\in\pi\setminus\{e\}}g_1(f).
\tag{12}
\]
Sum over matchings and group terms by their distinguished pair. The remaining factors run over all matchings of the remaining labels, giving the last line of (3) with coefficient one.

The remainder \(D_J(A)\) is the difference between a Gaussian pairing polynomial and the raw spin moment. At fourth order it is the negative fourth cumulant. At higher orders it is not the negative of a single higher cumulant. No higher-Ursell sign or monotonicity statement is inferred from (11).

## Observed marginal and critical passage

The theorem concerns arbitrary observed labels in a common finite graph; all other spins have already been marginalized in the moments \(G_J(B)\). Thus (3) is an actual comparison of higher observed correlations, not a comparison of independently sampled spin laws conditioned on different roots.

For a deterministic pair of finite induced color domains \(U\subset V\), extend the free Ising law on \(U\) by isolated vertices in \(V\setminus U\). The two edge-coupling fields on \(V\) are ordered. For any observed list in \(U\), (3) applies to the actual normalized free color laws, including the \(2J\) color couplings in the accepted folded construction. No bound on the magnitude of those finite couplings is needed.

If these domains themselves are random allocation domains, the conditional statement remains valid for each domain pair. Averaging it gives an expectation of products of conditional propagators and conditional pair increments. It does not replace those products by products of annealed physical correlations. In particular it does not itself remove the conditional-color or allocation-support distinctions recorded in the [root-information obstruction](majority-root-quadratic-information-obstruction.md).

There is a direct canonical passage for two ordered ferromagnetic cubic-lattice coupling fields satisfying \(0\le J^0\le J^1\le\beta_c\), with zero external field. Restrict both to the same increasing free boxes and first fix the finite observed list. The accepted [critically dominated local-limit theorem](thermodynamic-limit.md) gives, for every subset of that fixed list,
\[
G_{J^i,\Lambda}(B)\longrightarrow G_{J^i}(B),
\qquad i=0,1.
\tag{13}
\]
Each formula above contains finitely many such moments, pairings, and masks. Its identities and inequalities therefore pass term by term to the actual canonical endpoint states. More generally the same argument applies whenever the two chosen finite free laws have their stated local limits along a common exhaustion.

This passage takes no growing-observation or all-degree limit. It does not assert critical domination for the doubled \(2\beta_c\) color couplings, and it does not construct an infinite conditional color law under a complete random allocation. The full signed-twist physical endpoints are not ordered ferromagnetic coupling fields, so (3) is not applied to them directly.

## What the increment bound pays for a finite observation

Let \(D\) now be a finite set of distinct physical sites, let \(P_i\) be the corresponding marginals of the two laws in (1), and let \(P_*\) be the independent fair-spin law on \(D\). With \(\chi_B(x)=\prod_{v\in B}x_v\), the exact Walsh expansion is
\[
f_i(x):=\frac{dP_i}{dP_*}(x)
=\sum_{B\subset D}G_i(B)\chi_B(x).
\tag{14}
\]
Odd coefficients vanish and the empty coefficient is one. Parseval and (3) yield the actual finite-marginal bounds
\[
\begin{aligned}
\mathbb E_{P_*}(f_1-f_0)^2
&=\sum_{\substack{\varnothing\ne B\subset D\\|B|\ {\rm even}}}
[\Delta G(B)]^2\\
&\le
\sum_{\substack{\varnothing\ne B\subset D\\|B|\ {\rm even}}}
[\Delta W(B)]^2\\
&\le
\sum_{\substack{\varnothing\ne B\subset D\\|B|\ {\rm even}}}
\left[
\sum_{\{u,v\}\subset B}\Delta g(u,v)
W_1(B\setminus\{u,v\})
\right]^2,\\
\operatorname{TV}(P_1,P_0)
&\le\frac12
\left[\mathbb E_{P_*}(f_1-f_0)^2\right]^{1/2}.
\end{aligned}
\tag{15}
\]
Here total variation is half the \(L^1\) distance. No small-correlation assumption is needed for this finite inequality. It is a higher-moment response estimate for two correlated Ising marginals, with an explicit finite information consequence. It is not a dimension-free bound merely by the squared pair increments.

Writing \(J(P_0,P_1)=D(P_0\Vert P_1)+D(P_1\Vert P_0)\), the actual correlated-reference likelihood instead satisfies
\[
\chi^2(P_1\Vert P_0)
=\mathbb E_{P_*}\frac{(f_1-f_0)^2}{f_0},
\qquad
J(P_0,P_1)
=\mathbb E_{P_*}\left[(f_1-f_0)\log\frac{f_1}{f_0}\right].
\tag{16}
\]
Both densities are positive in this finite setting, but neither the filter identity nor (15) removes the denominator or logarithm in (16).

## A correlated-reference normalization test

The distinction in (16) is substantive even for elementary actual ferromagnetic pair-Ising laws. Observe all \(2n\) spins in \(n\) disjoint interaction edges. Choose a fixed \(0<t<\tanh\beta_c\), put \(t_0=t\), and for all sufficiently large \(n\) set \(t_1=t+1/n<\tanh\beta_c\). The actual couplings are \(J_i=\operatorname{arctanh}t_i\). They are ordered, uniformly bounded, and critically dominated; all other couplings can be zero.

Let \(y_j\) be the product of the spins on edge \(j\). Under \(P_*\), these are independent fair signs, and the normalized endpoint densities are
\[
f_i=\prod_{j=1}^n(1+t_i y_j).
\]
Their only nonzero distinct-pair correlations are \(t_i\) on those edges. Direct product calculations give
\[
\begin{aligned}
\sum_{\{u,v\}\subset D}[\Delta g(u,v)]^2
&=n(t_1-t_0)^2=\frac1n,\\
J(P_0,P_1)
&=n(t_1-t_0)
\big[\operatorname{arctanh}t_1-\operatorname{arctanh}t_0\big]
=O(n^{-1}),\\
\chi^2(P_1\Vert P_0)
&=\left[1+\frac1{n^2(1-t^2)}\right]^n-1
\sim\frac1{n(1-t^2)},\\
\mathbb E_{P_*}(f_1-f_0)^2
&=(1+t_1^2)^n+(1+t_0^2)^n
-2(1+t_0t_1)^n.
\end{aligned}
\tag{17}
\]
The entropy identity is the exact full-graph Gibbs likelihood cancellation, or the sum of the binary \(y_j\) entropy identities. For one pair, the correctly normalized chi-square divergence is \((t_1-t_0)^2/(1-t^2)\); independence multiplies the likelihood second moments, giving the third line. Both calculations retain the actual reference \(P_0\).

Writing \(a=1+t^2>1\), the last line of (17) obeys
\[
\boxed{
\mathbb E_{P_*}(f_1-f_0)^2
\sim
a^n\left(e^{t/a}-1\right)^2
\longrightarrow\infty,
\qquad
J(P_0,P_1)\longrightarrow0.
}
\tag{18}
\]
Indeed the three terms divided by \(a^n\) converge respectively to \(e^{2t/a}\), \(1\), and \(2e^{t/a}\). Thus even the exact uniform-reference norm on the left of (15), before any Wick upper bound, can fail to detect the vanishing actual relative entropy.

The one-spin conditional odds in these models are uniformly bounded, while
\[
\min_x f_0(x)=(1-t)^n.
\tag{19}
\]
Therefore finite energy also does not give a dimension-independent lower bound for the reference density in (16). These calculations are not a counterexample to a possible relative-entropy estimate for ordered pair-Ising marginals. They rule out replacing its correlated-reference normalization by the uniform-spin norm or a fixed lower-density constant.

## Scope and provenance

The all-order moment-increment step in (3) is proved for actual ordered ferromagnetic pair-Ising laws and their observed marginals, with the stated canonical critical passage. The remaining complete-plane likelihood problem requires control in the actual correlated reference law, together with the actual allocation/color passage for the signed physical endpoints. Neither a general higher-Ursell theorem nor the artificial hyperedge counterexample is used as a premise of the new comparison.

The coordinating lattice-response author and the majority-information subagent developed the sixth- and eighth-order decompositions and independently arrived at the same all-order residue-class sum and induction. The majority-information subagent and its Wick-structure helper reconstructed the filter coefficients and matching count as development checks. The coordinating author supplied the repeated-label formulation, canonical passage, finite-marginal normalization analysis, and disjoint-pair test; the majority-information subagent checked those scope calculations. These contributions are authorship and development, not independent review. The research lead directed the actual increment question and manuscript scope. The fresh nonparticipating [complete review](../msg/wick-increment-comparison-review.md) passed all nineteen equations and the full proof without correction. This canonical note preserves the [reviewed message source](../msg/wick-increment-comparison.md), including all nineteen equations and the complete proof. Canonical correspondence and the scoped predecessor pointer also passed that independent review. No shared navigation file, old proof verification, or commit is changed.
