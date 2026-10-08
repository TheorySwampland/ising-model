# The four-replica parity site field has a contact limit

Research date: 2026-10-08. The common parity of four independent copies of the prescribed critical Ising state has a full-mesh Gaussian white-noise limit, with every mixed Schwartz moment. The proof uses the existing ferromagnetic pairing inequality and Griffiths inequalities, together with summability of the fourth power of the spin propagator. It needs no mixing-rate theorem or Gaussian-chaos limit theorem.

This is a theorem for the auxiliary parity site field under the vacuum law. The original spin field, the source-tilted parity law, and the parity bond energy are different observables. In particular this contact limit neither proves nor refutes the original non-Gaussian bulk limit.

## Statement

Let \(\sigma^{(1)},\ldots,\sigma^{(4)}\) be independent samples from the actual homogeneous critical free state \(\mu_c\) on \(\mathbb Z^3\). Put

\[
p_x=\prod_{j=1}^4\sigma_x^{(j)},\qquad
G(z)=\mu_c(\sigma_0\sigma_z),\qquad
B=\sum_{z\in\mathbb Z^3}G(z)^4.
\tag{P1}
\]

The accepted pointwise critical comparison \(0\le G(z)\le K/(1+\|z\|_\infty)\), with an enlarged constant if necessary, gives \(1\le B<\infty\). The same common parity is used in [the thermal response representation](parity-response-control.md). Define

\[
\mathsf P_a(f)=a^{3/2}\sum_{x\in\mathbb Z^3}p_xf(ax),
\qquad f\in\mathcal S(\mathbb R^3),\quad 0<a\le1.
\tag{P2}
\]

Each sample defines a tempered distribution because \(|p_x|=1\). Then

\[
\boxed{\mathsf P_a\Longrightarrow\mathsf W_B
\quad\hbox{in }\mathcal S'(\mathbb R^3),\quad a\downarrow0,}
\qquad
\mathbb E\mathsf W_B(f)\mathsf W_B(g)=B\int_{\mathbb R^3}fg.
\tag{P3}
\]

The convergence holds in a separable Hermite Hilbert space continuously embedded in the strong dual, as specified below. Every mixed Schwartz moment and every finite positive moment of that Hilbert norm converges. No subsequence, exponent identification, or asymptotic formula for the critical spin propagator is required.

## Correlation input

For any labels \(x_1,\ldots,x_{2n}\), including repetitions, write \(M_{2n}=\mu_c\prod_i\sigma_{x_i}\), and let \(\mathfrak P_{2n}\) denote their perfect matchings. The two inputs are

\[
0\le M_{2n}\le\sum_{\pi\in\mathfrak P_{2n}}
\prod_{\{i,j\}\in\pi}G(x_i-x_j),
\qquad
M_{2n}\ge\prod_{\{i,j\}\in\pi}G(x_i-x_j)
\quad(\pi\in\mathfrak P_{2n}).
\tag{P4}
\]

The lower inequality follows by repeated GKS correlation inequalities for the pair monomials. The upper inequality is the already used [ferromagnetic pairing bound](line-moment-bound.md). For completeness, its finite current induction is short. If \(A\) is a distinct even source set and \(a\in A\), the component of \(a\) in a pair of currents with sources \(A,\varnothing\) contains another source \(b\). Sum over possible \(b\), and switch along a deterministic \(a\)-to-\(b\) path in the edge-labelled total current. This bounds the source numerator by \(\sum_{b\ne a}Z_{A\setminus\{a,b\}}Z_{\{a,b\}}/Z_\varnothing\). Division by \(Z_\varnothing\) and induction give the pairing bound. For repeated labels, first pair off equal occurrences; the remaining distinct-label pairing sum is a sub-sum of the original nonnegative pairing sum. Fixed-label critical free exhaustion passes both inequalities to \(\mu_c\).

Independence of the four replicas and their global spin-flip symmetry imply

\[
\mathbb E\prod_{i=1}^{2n}p_{x_i}=M_{2n}^4,
\qquad
\mathbb E\prod_{i=1}^{2n+1}p_{x_i}=0,
\qquad \mathbb E p_xp_y=G(x-y)^4.
\tag{P5}
\]

All arguments below apply more generally to any stationary spin-flip-symmetric zero-field Ising state satisfying (P4) and \(G\in\ell^4\). Here those hypotheses are verified for the fixed three-dimensional critical state.

## Moment domination

Let \(w\) be any real finitely supported array. Raise the pairing upper bound to its fourth power, expand, and apply Hölder to the four matching factors. For one fixed four-tuple \((\pi_1,\ldots,\pi_4)\), the fourth power of each matching factor factorizes over its disjoint pairs. Consequently

\[
\begin{aligned}
\mathbb E\left|\sum_xw_xp_x\right|^{2n}
&\le[(2n-1)!!]^4
\left(\sum_{x,y}|w_xw_y|G(x-y)^4\right)^n\\
&\le[(2n-1)!!]^4
\left(B\sum_xw_x^2\right)^n.
\end{aligned}
\tag{P6}
\]

The last step is the \(\ell^2\) convolution bound, or \(2|w_xw_y|\le w_x^2+w_y^2\). Finite truncation gives the same inequality whenever \(w\in\ell^2\), using the resulting \(L^{2n}\) Cauchy convergence. For the Schwartz arrays in (P2), that limit agrees with the absolutely defined sum.

In particular, with \(A_a(f)=a^3\sum_x|f(ax)|^2\),

\[
\mathbb E|\mathsf P_a(f)|^{2n}
\le[(2n-1)!!]^4[B A_a(f)]^n,
\qquad
\operatorname{Var}\mathsf P_a(f)\le B A_a(f).
\tag{P7}
\]

The bound is not an exponential-moment or sub-Gaussian estimate. Only its fixed-order consequences are used.

## A matching-diagram estimate

Fix \(n\) and a four-tuple of perfect matchings \(\boldsymbol\pi\). Their union is a labelled multigraph with four incident edges at each label. If the four matchings are not all identical, this graph has at most \(n-1\) connected components: a component of two labels would force the same pair in every color, and otherwise some component has at least four labels.

For a finite lattice set \(\Lambda\) of size \(N\), let

\[
S_{\boldsymbol\pi}(\Lambda)
=\sum_{x_1,\ldots,x_{2n}\in\Lambda}
\prod_{c=1}^4\prod_{\{i,j\}\in\pi_c}G(x_i-x_j),
\qquad B_{>L}=\sum_{\|z\|_\infty>L}G(z)^4.
\tag{P8}
\]

If every diagram edge has length at most a fixed integer \(L\), choose a root position in each connected component and follow a spanning tree. Since \(0\le G\le1\), this contribution is at most \(C_{n,L}N^{n-1}\) for a nonidentical tuple. For configurations with a long edge, use the union bound over the \(4n\) labelled edges. Hölder across the four colors gives, for a specified long edge,

\[
\sum_{\boldsymbol x\in\Lambda^{2n}}
\mathbf1_{\{\text{specified edge is longer than }L\}}
\prod_{c,e\in\pi_c}G(x_{e_-}-x_{e_+})
\le N^n B^{n-1/4}B_{>L}^{1/4}.
\tag{P9}
\]

Indeed, each ordinary pair sum in the fourth-power color factor is at most \(NB\), while the one marked pair sum is at most \(NB_{>L}\). There are \(n\) disjoint pairs per color. Thus

\[
\boxed{S_{\boldsymbol\pi}(\Lambda)
\le C_{n,L}N^{n-1}+4nN^nB^{n-1/4}B_{>L}^{1/4}
\quad\hbox{for nonidentical matchings}.}
\tag{P10}
\]

No spatial mixing statement or bound on a connected Ising cumulant is hidden here. The only tail input is \(B_{>L}\to0\).

## Compact nonnegative test

Let \(f\ge0\) be continuous and compactly supported. Enclose its lattice support in a fixed physical cube, so \(N_a\le C_fa^{-3}\), and bound the product of its \(2n\) values by \(\|f\|_\infty^{2n}\). Equations (P4), (P5), and (P10) imply that every nonidentical matching tuple contributes \(o(1)\) to the scaled moment. First let \(a\downarrow0\) at fixed \(L\), then let \(L\to\infty\).

For an identical matching tuple, the contribution factorizes exactly into the \(n\)-th power of

\[
V_a(f)=a^3\sum_{x,y}f(ax)f(ay)G(x-y)^4
\longrightarrow B\int f^2.
\tag{P11}
\]

For each fixed displacement \(z\), the inner Riemann sum converges to \(\int f^2\). Its absolute value is at most \(A_a(f)\), uniformly bounded for compact continuous \(f\); summability of \(G^4\) justifies the displacement limit. There are exactly \((2n-1)!!\) identical matching tuples. Hence the upper limit of the actual moment is at most the Gaussian value.

For the matching lower bound, fix \(L\). For each matching \(\pi\), retain only configurations such that paired points are at distance at most \(L\), and points belonging to different pairs are at distance greater than \(2L\). These configuration sets are disjoint for distinct \(\pi\). On each such set, (P4) gives \(M_{2n}^4\ge\prod_{e\in\pi}G(x_{e_-}-x_{e_+})^4\).

Without the inter-pair separation restriction, the contribution is the \(n\)-th power of (P11) with the displacement restricted to \(\|z\|_\infty\le L\). Configurations violating separation join at least two close pairs into one bounded-diameter cluster. Choosing their root and the remaining pair roots bounds their number by \(C_{n,L}N_a^{n-1}\). After multiplication by \(a^{3n}\), this error vanishes. Therefore, writing \(B_{\le L}=B-B_{>L}\),

\[
\begin{aligned}
\liminf_{a\downarrow0}\mathbb E\mathsf P_a(f)^{2n}
&\ge(2n-1)!!\left(B_{\le L}\int f^2\right)^n,\\
\lim_{a\downarrow0}\mathbb E\mathsf P_a(f)^{2n}
&=(2n-1)!!\left(B\int f^2\right)^n.
\end{aligned}
\tag{P12}
\]

The second line follows by sending \(L\to\infty\) and matching the upper bound. All odd moments are zero. Uniform higher moments from (P7), scalar tightness, and moment determinacy of the normal law now prove the scalar Gaussian limit. Normal-law determinacy can be seen directly from its moments: the even Taylor remainder in the characteristic function is bounded by \((B\int f^2)^n/(2^nn!)\), which tends to zero at each fixed argument after including its corresponding power.

## Signed test and joint moment

For finitely many nonnegative compact continuous \(f_1,\ldots,f_k\), apply (P12) to \(\sum_i t_if_i\) at nonnegative fixed \(t_i\). For each moment order, a finite grid of such parameter values determines every coefficient of the moment polynomial by interpolation. Thus every mixed moment converges to the centered Gaussian Wick moment with covariance \(B\int f_if_j\). Decompose a signed compact continuous function into its positive and negative parts, both continuous and nonnegative, to obtain the same conclusion for arbitrary signed compact tests. This proves every real linear-combination limit, hence the joint Gaussian law.

For Schwartz tests, use the iterated one-dimensional sampling estimate

\[
A_a(f)\le8\sum_{\alpha\in\{0,1\}^3}
a^{2|\alpha|}\|\partial^\alpha f\|_2^2.
\tag{P13}
\]

The one-dimensional inequality is \(a\sum_j|g(aj)|^2\le2(\|g\|_2^2+a^2\|g'\|_2^2)\); applying it in each coordinate proves (P13). Smooth compact cutoffs of a Schwartz function converge in every norm on the right. Equations (P7) and (P13) therefore approximate each Schwartz evaluation uniformly in every fixed \(L^{2n}\). Hölder and a product telescoping identity pass all joint moments from compact tests to Schwartz tests. The covariance limit is still \(B\int fg\).

This proof identifies mixed limits; zero cross covariance alone is not used to assert joint Gaussianity.

## Distribution topology

Let \(e_n\) be the real normalized one-dimensional Hermite functions used in [the existing distribution-space construction](line-distribution-limit.md). For \(\boldsymbol n\in\mathbb N_0^3\), put

\[
E_{\boldsymbol n}(x)=\prod_{j=1}^3e_{n_j}(x_j),\qquad
w_{\boldsymbol n}=\prod_{j=1}^3(n_j+1),\qquad
\|T\|_{\mathscr H_{-s}}^2
=\sum_{\boldsymbol n}w_{\boldsymbol n}^{-2s}|T(E_{\boldsymbol n})|^2.
\tag{P14}
\]

These are tensor Hermite spaces; the weight convention is explicit and is not an isotropic Sobolev exponent. Tensor Schwartz coefficients decay rapidly. Cauchy–Schwarz therefore gives a continuous embedding \(\mathscr H_{-3}\to\mathcal S'(\mathbb R^3)\), including the strong dual topology. The embedding \(\mathscr H_{-2}\to\mathscr H_{-3}\) is compact: outside the coordinate cube \(0\le n_j\le M\), one has \(w_{\boldsymbol n}\ge M+2\), so an \(\mathscr H_{-2}\) ball has squared \(\mathscr H_{-3}\) tail at most \((M+2)^{-2}\) times its squared radius.

Since \(\|e_n'\|_2^2=n+1/2\), the one-dimensional sampling bound gives \(a\sum_je_n(aj)^2\le3(n+1)\) for \(a\le1\). Tensor factorization and (P7) yield

\[
A_a(E_{\boldsymbol n})\le27w_{\boldsymbol n},\qquad
\sup_{0<a\le1}\mathbb E\|\mathsf P_a\|_{\mathscr H_{-2}}^2
\le27B\zeta(3)^3.
\tag{P15}
\]

The coefficient sequence is almost surely in \(\mathscr H_{-2}\) by Tonelli. It agrees with the distribution in (P2), since Hermite partial sums of each Schwartz test converge in the Schwartz topology. Coordinate measurability gives a Borel random variable in this separable Hilbert space. Markov's inequality and the compact embedding give tightness in \(\mathscr H_{-3}\).

The already identified finite Hermite-coordinate laws converge to independent centered normals of variance \(B\). Their countable collection determines a unique Borel law on \(\mathscr H_{-3}\), namely the coefficient sequence \((\sqrt B\,\xi_{\boldsymbol n})\) with independent standard normal coordinates. It lies in \(\mathscr H_{-2}\) since its expected squared norm is \(B\zeta(4)^3\). Tightness and uniqueness identify the full mesh family, proving (P3).

Minkowski applied to the squared Hilbert norm and then (P7) gives, for every integer \(n\ge1\),

\[
\sup_{0<a\le1}\mathbb E\|\mathsf P_a\|_{\mathscr H_{-2}}^{2n}
\le[(2n-1)!!]^4[27B\zeta(3)^3]^n.
\tag{P16}
\]

Higher uniform moments supply uniform integrability. Thus every finite positive \(\mathscr H_{-3}\)-norm moment converges as well as every mixed Schwartz moment. No exponential moment of that norm is claimed.

## Contact obstruction for a raw composite

If one tries to interpret the parity site variable as a raw product of four independently normalized original spin fields, the corresponding unsubtracted lattice composite would have the form

\[
\mathsf C_a(f)=c^4a^{3-4\Delta}\sum_xp_xf(ax)
=c^4a^{3/2-4\Delta}\mathsf P_a(f).
\tag{P17}
\]

For every \(c>0\), \(\Delta>3/8\), nonzero real Schwartz \(f\), and finite \(M\), (P3) gives

\[
\boxed{\mathbb P(|\mathsf C_a(f)|\le M)\longrightarrow0.}
\tag{P18}
\]

Indeed, the corresponding interval for \(\mathsf P_a(f)\) shrinks to zero, while its limiting normal law has positive variance and no atom at zero. For a direct proof, enclose that interval in \([-\varepsilon,\varepsilon]\), take the weak-limit upper bound, and send \(\varepsilon\downarrow0\). Thus this is non-tightness, not merely a divergent second moment. It covers every exponent \(\Delta\in(1/2,1)\) in the original question.

This diagnoses the contact part of this particular pointwise four-replica composite. It does not exclude a separately defined renormalized product, an off-diagonal four-point observable, or the original single-replica field. The original four smooth legs have not been fused or replaced in any response theorem.

## Review scope

The source's new content is the matching-diagram squeeze, its full three-dimensional parity-field consequence, and the raw-composite contact obstruction. The pairing and GKS inequalities and the critical propagator bound are inherited inputs, with their use stated explicitly. The Hermite compactness argument is the tensor version of the previously accepted deterministic construction.

The [complete independent actual-file review](../msg/parity-site-contact-limit-review.md) and a second independent full-file reconstruction passed (P1)–(P18). The theorem concerns the vacuum parity law; no shrinking or fixed-strength source-law transport follows from it. Summability of parity site covariance also does not imply locality of the parity Gibbs specification, short-range energy fluctuations, or a new upper bound on the full fourth-deficit response.


The detailed derivation and independent review are retained in the [source note](../msg/parity-site-contact-limit.md) and [review](../msg/parity-site-contact-limit-review.md).
