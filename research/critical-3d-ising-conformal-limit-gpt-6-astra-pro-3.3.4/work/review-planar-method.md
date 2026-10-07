# Independent review of the planar comparison and lattice reduction

Date: 2026-10-07. Reviewed by the root investigator independently of the author of [planar-method.md](planar-method.md). This review verifies the finite Gibbs implications and the explicit four-point calculation; it does not certify all new claims in the referenced openai/math preprint.

## 1. Result

The exact two-domain conditional expectation identity, the two-spin smoothing construction, and the sufficient four-point inequality are valid under their written assumptions. The distinction between fixed-ratio convergence and uniform control over moving ratios is necessary. The note correctly identifies both the missing three-dimensional even-channel gain and the independent magnetization/two-point normalization hypothesis.

## 2. Conditional independence

Condition on every spin outside \(D_0\cup D_1\), where the two sets have no connecting edge. The Hamiltonian separates into an interior term for each set and a term depending only on the conditioned spins. Thus the conditional law on \(D_0,D_1\) is a product. For an observable supported in \(D_i\), its conditional mean depends only on the cutting boundary of \(D_i\), which lies outside both interiors. This proves

\[
 \mathbb E[AB]=\mathbb E[(P_{D_0}A)(P_{D_1}B)]
\]

without claiming that the two boundary conditional means are independent. Their correlation remains in the expectation. Cauchy--Schwarz gives the product of their actual \(L^2\) norms. The GKS lower sign is a separate ferromagnetic input.

The same argument on two small boxes around the spin insertions proves
\(\mathbb E[(\sigma_x\sigma_y-G_{xy})H]=\mathbb E[F_rH]\) for any outside observable \(H\). In particular it proves equality after conditional projection to a larger cutting boundary. Each single-spin conditional mean is bounded in absolute value by the corresponding plus-boundary magnetization, using FKG and spin flip. Therefore \(\|F_r\|_\infty\le2m(r/k)^2\) is correct. The state expectation remains zero and spin flip leaves \(F_r\) even.

The inequality obtained directly is \(G_{xy}\le m(r/k)^2\). Reversing it would be an error. The note explicitly treats the inverse comparison as an unproved input. A bound on the norm of the bare product by one does not give the desired scale normalization; the smoothing step is substantive.

## 3. Four-point algebra and fixed supports

With four cross correlations at least \(c g(R)\), the cross Wick sum is at least \(2c^2g(R)^2\). Pair projection norms at most \(C\omega(r/R)g(R)\) bound the even covariance by \(C^2\omega(r/R)^2g(R)^2\). Subtraction therefore gives exactly

\[
 -U_4/g(R)^2\ge2c^2-C^2\omega(r/R)^2.
\]

For one fixed sufficiently small ratio, this is positive. To obtain a nonzero test-functional cumulant, it must hold on a product of four sets carrying nonzero normalized source mass, not merely along one marked point configuration. The note says so, and [contact-normalization.md](contact-normalization.md) supplies the separate summation and fixed-test implications.

## 4. Exact two-dimensional comparison

Let \(A=r^2\), \(B=R^2\), \(C=R^2-r^2\). The neutral-charge expression in the note is

\[
 \tfrac12\bigl[\sqrt{A/(BC)}+\sqrt{B/(AC)}+\sqrt{C/(AB)}\bigr].
\]

Putting the three terms over \(2\sqrt{ABC}\) gives numerator \(A+B+C=2R^2\). Taking the positive square root yields
\(G_4=r^{-1/2}(1-t^2)^{-1/4}\), where \(t=r/R\). The two cross contractions sum to \(R^{-1/2}[1+(1-t^2)^{-1/4}]\), while the pair product is \(r^{-1/2}\). Their quotient is the expression in (2.3). Expanding

\[
 (1-t^2)^{-1/4}=1+\tfrac14t^2+\tfrac5{32}t^4+O(t^6)
\]

gives \(C_{12;34}/W=\tfrac18t^{3/2}+\tfrac1{16}t^{7/2}+O(t^{11/2})\), consistent with the stated leading term and remainder. The Ising spin normalization and the restriction \(0<t<1\) are essential. This is a check of the explicit four-point formula; it is not an application of two uncontrolled OPE remainders.

## 5. Source and scope check

The root investigator read the following sources directly:

- `openai/math` fixed commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, family 218 `build/sections/radial.tex`, using the GitHub connector. Its opening operator proposition allows the lattice-size threshold to depend on a fixed ratio. The construction around `rad:spectrum` first uses continuum spin correlations and conjugates a line reflection into a circular reflection by a conformal map. Consequently these premises cannot be used as a proof of the same missing structure in three dimensions. The radial rank-one and remainder estimates are reported as claims of that preprint, not as newly certified inputs here.
- Chelkak--Hongler--Izyurov, [arXiv:2103.10263v2](https://arxiv.org/html/2103.10263v2), Theorem 6.3, (6.12), and its scope: the fusion rule concerns continuous correlations in dimension two, with other insertions kept separated.
- Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3: the finite-graph truncated two-spin covariance with arbitrary external field is bounded by the zero-field two-point function. Its separate strong-mixing application is subcritical, so it is not a critical even-channel decay estimate.
- Duminil-Copin--Hongler--Nolin, [arXiv:0912.4253v1](https://arxiv.org/html/0912.4253v1): the RSW and separating-loop ingredients use the planar critical FK model. Closed curves in three dimensions do not supply the same separation event.

The remark comparing exponents \(p>d\) for a translated perturbation sum is only volume counting under a specified per-term decay bound. It must not be read as a universal perturbative theorem. The author has been asked to make this conditional interpretation explicit. The weaker pair-fusion requirement \(p>2\Delta_\sigma\), when a two-point exponent is separately available, has a different purpose.

## 6. Acceptance

Accepted: the finite lattice conditional implications and explicit two-dimensional ratio, with the stated source and geometry restrictions. Not established: a uniform three-dimensional projection estimate, the magnetization comparison, a radial three-dimensional conformal spectrum, or any part of the full scaling-limit construction merely from these reductions.
