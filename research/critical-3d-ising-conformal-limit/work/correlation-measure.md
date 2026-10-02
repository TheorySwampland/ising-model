# Correlation measure and collision control

**Later extension, 2026-10-02.** For arbitrary normalized tangents with covariance \(c\delta_0+C_0\,dx\), [the full contact decomposition](contact-moment-decomposition.md) identifies every moment collision as a Gaussian pair contraction and proves absence of contacts in connected cumulants of order at least four. The Riesz-specific quantitative collision estimates below retain their original hypotheses.

Written 2026-09-29. This is a conditional deduction for the exact lattice field in [the problem](../input/problem.md). It shows that an identified, locally integrable covariance controls the singularities of every limiting moment. It does not prove convergence, smoothness, or a symmetry that is absent from the hypotheses.

## Statement

Let \(a_k\downarrow0\), let \(b_k>0\), and suppose the Ising fields

\[
X_k(f)=b_k\sum_{x\in\mathbb Z^3}\sigma_x f(a_kx)
\]

converge in law in \(\mathcal S'(\mathbb R^3)\). By the [compactness and moment argument](compactness-route.md#moment-convergence-and-determinacy), their mixed Schwartz moments converge along the same subsequence. Suppose the **entire covariance distribution**, including coincident points, has kernel

\[
K(x,y)=A|x-y|^{-p},\qquad A>0,\quad 0<p<3.
\tag{1}
\]

For the target, \(p=2\Delta_\sigma\), and the entire-covariance qualification follows from the [homogeneity argument](symmetry-reduction.md#two-point-contact-term) once its full pure-power limit and separated two-point formula have been established.

Every limiting even moment distribution is then an absolutely continuous positive measure, with a representative satisfying

\[
0\le S_{2m}(x_1,\ldots,x_{2m})
\le W_{2m}(x_1,\ldots,x_{2m})
:=\sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{i,j\}\in\pi}A|x_i-x_j|^{-p}
\quad\text{almost everywhere}.
\tag{2}
\]

Odd moment distributions vanish. In particular, no moment has an additional measure or distribution supported on a collision diagonal. For every finite \(m\),

\[
S_{2m}\in L^q_{\mathrm{loc}}(\mathbb R^{6m})
\quad\text{for }1\le q<3/p.
\tag{3}
\]

For the target's remaining exponent interval, this includes every \(1\le q<2\). On each compact subset of the distinct-point configuration space, (2) also gives an essential uniform bound. These are measure and integrability conclusions; bounded measurable densities need not have continuous representatives.

## Atomic measure proof

For each \(n\), define the locally finite atomic measure

\[
\nu_{n,k}
=b_k^n\sum_{x_1,\ldots,x_n\in\mathbb Z^3}
\left\langle\prod_{j=1}^n\sigma_{x_j}\right\rangle
\delta_{(a_kx_1,\ldots,a_kx_n)}.
\tag{4}
\]

Spin-flip symmetry makes it zero for odd \(n\). For even \(n\), Griffiths positivity makes it a positive measure. The [Ising pairing inequality](compactness-route.md#lattice-moment-inequality), including repeated sites, is precisely the measure inequality

\[
0\le\nu_{2m,k}\le
\sum_{\pi\in\mathcal P_2(2m)}\nu_{2,k}^{\otimes\pi}.
\tag{5}
\]

Here \(\nu_{2,k}^{\otimes\pi}\) is the tensor product of \(m\) copies of the two-point measure, placed in the coordinate pairs of \(\pi\). This equality of coordinate assignments matters: the product is a product of measures on disjoint variable pairs, never a product of singular distributions on the same variables.

The measures \(\nu_{n,k}\) converge vaguely to the limiting moment distributions. To see this without assuming positivity of a distribution merely from tensor tests, fix a compact cube and choose a nonnegative compact smooth envelope \(\zeta\ge1\) on its coordinate projections. For even \(n\),

\[
\nu_{n,k}(\operatorname{supp}_{\mathrm{cube}})
\le\mathbb E X_k(\zeta)^n,
\]

which is uniformly bounded by moment convergence. Thus the positive measures are vaguely precompact on every compact set. Every vague subsequential limit agrees on products of compact smooth tests with the limiting mixed moments. Such products determine a locally finite measure: their finite linear combinations uniformly approximate compact continuous tests on a containing cube, using a fixed compact cutoff and the Stone–Weierstrass theorem. Consequently all vague subsequential limits coincide, and they represent the limiting tempered moment distribution.

In particular, (1) gives \(\nu_{2,k}\to K(x,y)\,dx\,dy\) vaguely. Vague convergence of locally finite positive measures with locally bounded mass implies vague convergence of their finite tensor products. One can prove this using the same uniform approximation by product tests on compact sets. Passing (5) against any nonnegative compact continuous test proves

\[
0\le\nu_{2m}\le W_{2m}\,dx_1\cdots dx_{2m}.
\tag{6}
\]

Each Wick term is locally integrable because its pairs have disjoint variables and \(p<3\). The Radon–Nikodym theorem gives (2). Raising a finite sum of nonnegative terms to the power \(q\ge1\) costs only a constant depending on \(m,q\). Each resulting paired product is locally integrable when \(pq<3\), proving (3).

This also proves that the density describes the entire tempered distribution, rather than only its restriction away from collisions. There is no cancellation hiding a signed contact term: the limiting distribution itself was obtained as a positive measure dominated by an absolutely continuous measure.

## Quantitative collision estimate

Let \(B_R\) be a fixed ball, let \(n=2m\), and put

\[
D_\delta=\{(x_1,\ldots,x_n)\in B_R^n:
\min_{i<j}|x_i-x_j|\le\delta\},\qquad0<\delta\le1.
\]

Then

\[
\int_{D_\delta}S_n(x)\,dx
\le C_{n,R,A,p}\,\delta^{3-p}.
\tag{7}
\]

It suffices to bound one Wick term on one event \(|x_i-x_j|\le\delta\). If \(i,j\) are paired together, integration of their difference gives
\(\int_{|z|\le\delta}|z|^{-p}\,dz=C_p\delta^{3-p}\), while all other paired integrals are finite. If they belong to different pairs, first integrate their respective partners. Each integral is uniformly bounded for the remaining position in \(B_R\), since \(p<3\). The volume constraint between \(x_i\) and \(x_j\) then costs \(O(\delta^3)\), which is at most \(O(\delta^{3-p})\). The finite union over pairs and sum over Wick pairings prove (7).

There is a corresponding prelimit statement with the limits taken in this order:

\[
\lim_{\delta\downarrow0}\limsup_{k\to\infty}
\nu_{n,k}(D_\delta)=0.
\tag{8}
\]

For fixed \(\delta\), dominate by (5), use the upper bound for compact closed sets under vague convergence of its tensor-product terms, and apply the same integral estimate. Enlarge \(R\) slightly if an open-ball convention is used. Equation (8) is not a rate for the moving choice \(\delta=a_k\); it is the two-limit statement needed to rule out mass concentrating on the diagonals.

## Consequence for symmetry arguments

Once its residual passage is justified by the separate [lattice Ward criterion](lattice-ward-route.md#vanishing-product-error), a Ward identity may be interpreted distributionally for these moment measures. This note does not prove convergence or vanishing of that residual. Equation (2) supplies an ordinary locally integrable kernel without postulating a local continuum action or a new composite field. It does not justify evaluating that kernel at every point, differentiating it pointwise, or integrating a classical conformal differential equation without a regularity or weak-transport argument.

The input is also deliberately stronger than an off-diagonal covariance formula by itself. Such a formula would permit an additional covariance contact measure until homogeneity or some other estimate excludes it. The proof avoids assuming that missing exclusion.

## Separated non-Gaussian witness

The fourth Wick defect

\[
D_4(x_1,x_2,x_3,x_4)=W_4(x_1,x_2,x_3,x_4)-S_4(x_1,x_2,x_3,x_4)
\]

is a nonnegative locally integrable density. Its negative is the fourth cumulant kernel. The [Ising Wick-defect comparison](non-gaussian-route.md) shows that vanishing of every fourth cumulant makes an Ising moment limit Gaussian. Consequently, under (1), non-Gaussianity is equivalent to the existence of four nonnegative smooth tests \(f_1,\ldots,f_4\) with pairwise disjoint compact supports such that

\[
\operatorname{cum}(X(f_1),X(f_2),X(f_3),X(f_4))
=-\int D_4(x)\prod_{j=1}^4f_j(x_j)\,dx<0.
\tag{9}
\]

For the nontrivial direction, a nonzero nonnegative density has positive mass on the distinct-point configuration space, because its collision set has Lebesgue measure zero. Countably many products of pairwise disjoint rational balls cover that space. At least one such product has positive defect mass. Exhaust its factors by smooth nonnegative compact cutoffs and use monotone convergence, or dominated approximation, to obtain (9). The converse follows directly because a Gaussian field has zero mixed fourth cumulants.

Thus the required non-Gaussian witness cannot hide entirely at coincident points. It can be detected by four separated macroscopic probes. The exact sourced-current identity then converts (9) into a positive limiting connection probability averaged with those four tests. This does not require a pointwise lower bound uniform over every separated four-point configuration; establishing even one suitable averaged lower bound remains open here.

This result removes higher-order contact terms as a separate possible ambiguity once the full covariance is identified. The outstanding questions remain the actual normalized law, its constant amplitude, its rotations and special conformal symmetry, and a non-Gaussian witness.

The later [finite-mirror theorem](higher-point-analyticity.md) supplies analytic representatives on the distinct-point configuration space without first proving full rotations. Both sides of (2) are then continuous there, so their almost-everywhere inequality holds at every separated tuple. The distinct [lattice hierarchy theorem](lattice-higher-point-convergence.md) additionally proves locally uniform convergence of the underlying lattice correlations along every field-convergent sequence. That note extends the contact-free moment domination to a general locally integrable tangent covariance and identifies the analytic limiting connection probability; neither argument selects its Gaussian or non-Gaussian alternative.

## Review

An independent agent checked the atomic domination, vague and tensor-product convergence, entire-distribution identification, integrability threshold, and quantitative collision bound. The Ward consequence was explicitly restricted to cases where the separate residual passage is justified.
