# A field normalized by the block variance

Date: 2026-10-07. This note constructs nonzero subsequential distributional limits with a normalization defined by the actual lattice block variance. It does not prove the fixed pure-power normalization, uniqueness, non-Gaussianity, or conformal covariance required by the complete problem.

Later in the same day's fourth research batch, [clustering.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/clustering.md) proves mixing of every such limit and full Schwartz Schwinger clustering; [two-point-kernel.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/two-point-kernel.md) identifies its locally Lipschitz separated two-point kernel and possible contact; [scale-orbit.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-orbit.md) identifies the exact relation between all fixed-ratio dilations along each chosen field subsequence. Each has a separate independent review. Statements below describe what follows from this original compactness argument alone.

The setting is the target zero-field free critical state on \(\mathbb Z^3\). The compactness, moment, and normalization arguments also apply to any translation-invariant, spin-flip-symmetric free-volume limit of finite ferromagnetic Ising measures. The additional lattice symmetry and reflection statements in §4 use the target's cubic nearest-neighbor structure; they are not asserted for arbitrary anisotropic or long-range couplings. The argument uses positivity of the two-point function, Lebowitz/GHS estimates as proved and sourced in [block-amplitude.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/block-amplitude.md) and [moment-transfer.md](moment-transfer.md), and elementary Hilbert-space compactness. No critical exponent is assumed.

## 1. Normalization and a uniform Schwartz bound

Let
\[
 Q_L=\{0,\ldots,L-1\}^3,\qquad
 S_L=\sum_{x\in Q_L}\sigma_x,\qquad
 \Gamma_L^2=\mathbb E S_L^2.
\]
Since \(G(x,y)\ge0\), \(G(x,x)=1\), and \(|\sigma_x|=1\),
\[
 L^3\le\Gamma_L^2\le L^6. \tag{1.1}
\]
Define the real random tempered distribution
\[
 \Psi_L(f)=\frac1{\Gamma_L}\sum_{x\in\mathbb Z^3}\sigma_x f(x/L),
 \qquad f\in\mathcal S(\mathbb R^3). \tag{1.2}
\]
For fixed \(L\), the sum is absolutely convergent, uniformly over spin configurations, because sampled Schwartz functions are summable. It defines a continuous linear functional on Schwartz space. It is not the field in the question unless the normalization is separately identified.

For a real Schwartz function put
\[
 p(f)=\sum_{z\in\mathbb Z^3}
       \sup_{u\in z+[0,1]^3}|f(u)|.
\]
This is a continuous seminorm. More precisely,
\[
 p(f)\le C\sup_u(1+|u|^2)^2|f(u)|, \tag{1.3}
\]
since the cube supremum is bounded by a constant times \((1+|z|)^{-4}\) times the supremum on the right, and that sequence is summable in three dimensions.

**Lemma 1.** Uniformly in positive integers \(L\),
\[
 \mathbb E|\Psi_L(f)|^2\le p(f)^2. \tag{1.4}
\]
The same bound holds for the positive-coefficient spin sum obtained by replacing \(f(x/L)\) by \(|f(x/L)|\).

**Proof.** Partition the lattice into the disjoint translates \(zL+Q_L\). Let \(a_z=\sup_{u\in z+[0,1]^3}|f(u)|\). Positivity of \(G\) and translation invariance give
\[
 \left\|\sum_{x\in zL+Q_L}\sigma_x f(x/L)\right\|_2^2
 \le a_z^2\sum_{x,y\in zL+Q_L}G(x,y)
 =a_z^2\Gamma_L^2.
\]
The \(L^2\) triangle inequality, first for finitely many cubes and then by summability of \(a_z\), proves (1.4). The proof with absolute coefficients is identical. No independence between cubes is used. \(\square\)

By the finite-graph GHS argument and the absolute-coefficient comparison in [moment-transfer.md](moment-transfer.md), followed by finite-volume and coefficient-truncation limits,
\[
 \boxed{\quad
 \mathbb E e^{t\Psi_L(f)}\le
       \exp\!\left(\frac{t^2p(f)^2}{2}\right),
       \qquad t\in\mathbb R.
 \quad} \tag{1.5}
\]
In particular, every fixed finite family of evaluations has all absolute moments uniformly bounded, with uniform integrability of every polynomial in those evaluations. The proof uses exponential tails, not coefficientwise comparison of two moment generating functions.

## 2. An explicit Hilbert-space tightness proof

Uniform bounds for individual test functions need an actual compactness argument before they can be called tightness in \(\mathcal S'\). Here that argument can be made explicit.

Let
\[
 H=-\Delta+|x|^2+1
\]
on \(L^2(\mathbb R^3)\). Let \(h_{\mathbf n}\), \(\mathbf n\in\mathbb N^3\), be the real normalized product Hermite basis. Its eigenvalues are
\[
 \lambda_{\mathbf n}=2|\mathbf n|+4.
\]
Use the Hilbert scale with negative norm
\[
 \|u\|_{-q}^2
 =\sum_{\mathbf n}\lambda_{\mathbf n}^{-2q}
                    |u(h_{\mathbf n})|^2. \tag{2.1}
\]

We record the needed elementary growth estimate:
\[
 p(h_{\mathbf n})\le C\lambda_{\mathbf n}^{3}. \tag{2.2}
\]
Indeed, (1.3) reduces it to an \(L^\infty\) bound on \((1+|x|^2)^2h_{\mathbf n}\). The Sobolev inequality \(H^2(\mathbb R^3)\hookrightarrow L^\infty\) reduces that bound to \(L^2\) norms of terms \(x^\alpha\partial^\beta h_{\mathbf n}\), with \(|\alpha|\le4\) and \(|\beta|\le2\). The one-dimensional ladder formulas
\[
 xh_n=\sqrt{n/2}\,h_{n-1}+\sqrt{(n+1)/2}\,h_{n+1},
\]
\[
 \partial_xh_n=\sqrt{n/2}\,h_{n-1}-\sqrt{(n+1)/2}\,h_{n+1}
\]
and their tensor products bound each such norm by
\(C_{\alpha,\beta}(1+|\mathbf n|)^{(|\alpha|+|\beta|)/2}\).
The largest exponent required here is three, which proves (2.2).

Equations (1.4) and (2.2), and Tonelli's theorem, give
\[
 \mathbb E\|\Psi_L\|_{-5}^2
 \le C\sum_{\mathbf n}\lambda_{\mathbf n}^{-10+6}
 =C\sum_{\mathbf n}\lambda_{\mathbf n}^{-4}<\infty, \tag{2.3}
\]
uniformly in \(L\). The last sum converges because the number of indices with \(|\mathbf n|=k\) is \((k+1)(k+2)/2\).

For completeness, these coordinates represent the original distribution, not a different cylindrical object. Schwartz functions have rapidly decreasing Hermite coefficients and their Hermite series converge in Schwartz space: repeated application of \(H\) gives arbitrarily fast coefficient decay, while the ladder estimates control each Schwartz seminorm of the remaining series. Applying the continuous functional in (1.2) to that series identifies it with its coordinates in (2.1). Equation (2.3) puts those coordinates in the indicated Hilbert space almost surely. The coordinate maps are measurable, and finite coordinate truncations give a measurable Hilbert-valued version.

A closed radius-\(R\) ball of \(H^{-5}\) is compact as a subset of \(H^{-6}\). To check this directly, its squared \(H^{-6}\) tail over eigenvalues larger than \(N\) is at most \(N^{-2}R^2\); the finitely many remaining coordinates range over a compact finite-dimensional set. Fatou's lemma closes the ball in \(H^{-6}\). Markov's inequality and (2.3) therefore put probability at least \(1-C/R^2\) in a fixed compact set of \(H^{-6}\), uniformly in \(L\).

**Theorem 2.** The laws of \(\Psi_L\) are tight in the separable Hilbert space \(H^{-6}\), and hence in \(\mathcal S'(\mathbb R^3)\). Every sequence \(L\to\infty\) has a subsequence converging in law to a real random tempered distribution \(\Psi\).

The passage from the Hilbert space to the strong dual Schwartz topology is continuous: for a bounded set \(B\subset\mathcal S\),
\[
 \sup_{f\in B}|u(f)|\le\|u\|_{-6}\sup_{f\in B}\|H^6f\|_2.
\]
Thus the Hilbert compactness proof suffices for the stated distributional conclusion; it does not rely only on pointwise tightness of probes.

## 3. Nonzero limits and all mixed moments

Fix a nonnegative \(f_0\in C_c^\infty(\mathbb R^3)\) such that \(f_0\ge1\) on \([0,1]^3\). By positivity of \(G\),
\[
 \mathbb E\Psi_L(f_0)^2
 \ge\Gamma_L^{-2}\sum_{x,y\in Q_L}G(x,y)=1. \tag{3.1}
\]
The upper bound in (1.4) and the exponential bound (1.5) give uniform integrability of these squares. Along every subsequence from Theorem 2,
\[
 \mathbb E\Psi(f_0)^2
 =\lim\mathbb E\Psi_L(f_0)^2\ge1. \tag{3.2}
\]
Thus every resulting subsequential field is nonzero. This is not a proof of non-Gaussianity.

There is a useful stronger statement for every fixed nonzero nonnegative smooth probe. Choose an axis-aligned cube of side \(\ell\in(0,1]\) on which \(f\ge c_f>0\). For all sufficiently large \(L\), this cube contains the rescaled translate of an integer box of side \(N=\lfloor\ell L/2\rfloor\), with \(N\ge\ell L/4\). Positivity and translation invariance give
\[
 \mathbb E\Psi_L(f)^2\ge c_f^2\frac{\Gamma_N^2}{\Gamma_L^2}.
\]
Fix an integer \(m\ge4/\ell\), so that \(mN\ge L\). Nested boxes and \(G\ge0\) give \(\Gamma_L^2\le\Gamma_{mN}^2\). Tiling \(Q_{mN}\) into \(m^3\) translates of \(Q_N\), followed by the \(L^2\) triangle inequality, gives \(\Gamma_{mN}\le m^3\Gamma_N\). Therefore
\[
 \boxed{\quad
 c_f^2m^{-6}\le\mathbb E\Psi_L(f)^2\le p(f)^2,
 \qquad f\in\mathcal S,\ f\ge0,\ f\not\equiv0,
 \quad} \tag{3.2a}
\]
for all sufficiently large \(L\), with constants depending only on the fixed probe. Moment convergence passes the same positive lower bound to every subsequential field. The claim is not made for arbitrary signed probes, where cancellations can occur.

For any fixed real Schwartz family \(f_1,\ldots,f_n\), joint convergence of evaluations and the uniform higher moments from (1.5) imply
\[
 \mathbb E\prod_{i=1}^n\Psi_L(f_i)
 \longrightarrow\mathbb E\prod_{i=1}^n\Psi(f_i) \tag{3.3}
\]
along that same subsequence. Hölder's inequality supplies uniform integrability of the product by taking each marginal moment to order strictly larger than \(n\). The finite-dimensional moment generating bounds (1.5) pass to the limit by bounded truncations of the exponential, so the limit has the corresponding exponential regularity as well.

This conclusion agrees with the stronger general lemma in [moment-transfer.md](moment-transfer.md): for this class of spin fields, tightness itself controls the second moments of positive probes, and law convergence already entails mixed moment convergence. Here the direct estimate (1.4) supplies the required tightness constructively.

## 4. Symmetry and one reflection property that do pass

In the target cubic nearest-neighbor model, spin-flip symmetry and signed coordinate permutations are exact lattice symmetries, so they pass to every limit. Continuous translations also pass, despite the changing lattice mesh. This section's reflection argument uses the absence of edges crossing the layer without meeting it, as well as reflection-symmetric finite free boxes.

For a fixed \(v\in\mathbb R^3\), choose \(z_L\in\mathbb Z^3\) with \(z_L/L\to v\). Translation invariance of the lattice law makes the joint law of evaluations at \(f_i(\cdot+z_L/L)\) the same as at \(f_i\). Continuity of translation in Schwartz space and (1.4) give
\[
 \|\Psi_L(f_i(\cdot+v))-
       \Psi_L(f_i(\cdot+z_L/L))\|_2
 \le p(f_i(\cdot+v)-f_i(\cdot+z_L/L))\to0.
\]
The subsequential limit is therefore invariant under every real translation. This argument yields no rotations outside the cubic group.

There is also reflection positivity for a coordinate hyperplane. Let \(\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3)\) and use test functions supported in \(x_1>0\). In a finite reflection-symmetric free box, conditioning on the spins in the layer \(x_1=0\) makes the two halves independent with reflected conditional laws. For any finite polynomial \(F\) of field evaluations in the positive half,
\[
 \mathbb E[\overline{F(\theta\Psi_L)}F(\Psi_L)]\ge0. \tag{4.1}
\]
For compactly supported tests, the free-volume limit proves (4.1) for the infinite lattice state. For general Schwartz tests supported in that half-space, smooth symmetric cutoffs converge in Schwartz space; (1.5), Hölder, and the covariance bound justify removing the cutoffs. Mixed moment convergence then passes (4.1) to \(\Psi\). The same holds for the other two coordinate directions and, by translation invariance of the limit, their translated hyperplanes.

These are explicitly limited inherited properties. Full Euclidean invariance, clustering, all requirements of OS reconstruction, smooth separated-point functions, and special conformal covariance have not been established by this argument.

## 5. Arbitrary mesh values and the unproved normalization step

Integer inverse meshes were chosen for exact tiling. They do not constrain the compactness statement to a single geometric scale sequence. For real \(a\downarrow0\), put \(L=\lfloor1/a\rfloor\) and define
\[
 \widetilde\Psi_a(f)=\Gamma_L^{-1}\sum_x\sigma_x f(ax)
                    =\Psi_L(f_{aL}),
 \qquad f_s(u)=f(su).
\]
Since \(aL\to1\), \(p(f_{aL}-f)\to0\). The proof of (2.2) is uniform for dilations \(s\) in a fixed compact neighborhood of one, so the same Hilbert moment bound proves tightness of \(\widetilde\Psi_a\). There is also a comparison of the full distributions in the Hilbert scale, not only of finitely many evaluations. On the same spin probability space,
\[
 \mathbb E\|\widetilde\Psi_a-\Psi_L\|_{-5}^2
 \le\sum_{\mathbf n}\lambda_{\mathbf n}^{-10}
       p((h_{\mathbf n})_{aL}-h_{\mathbf n})^2\longrightarrow0.
\]
Each summand tends to zero by Schwartz continuity of dilation, and a constant multiple of \(\lambda_{\mathbf n}^{-4}\) dominates the series. Thus the real-mesh family has the same subsequential limits as the corresponding integer-mesh family. A fixed nonnegative compactly supported test equal to at least one on a neighborhood of \([0,1]^3\) keeps the nonzero bound. No uniqueness of these limits is asserted.

To compare with the field required in the problem, for integer \(L\) write exactly
\[
 \Phi_{1/L}(f)=
 \bigl[cL^{-(3-\Delta_\sigma)}\Gamma_L\bigr]\Psi_L(f). \tag{5.1}
\]
The bracket is not known to converge to a finite strictly positive constant for any fixed \(\Delta_\sigma\in(1/2,1)\). An asymptotic identification of \(\Gamma_L\) with a fixed power, at least up to a convergent positive multiplier, is a separate substantive input. Even that would not by itself show that all subsequential laws agree or that the limit is non-Gaussian or conformally covariant.

The field (1.2) is therefore a rigorous partial construction whose normalization and subsequence quantifiers remain explicit. Its usefulness for the current fusion direction is that a uniform block fourth-defect lower bound, once proved on fixed tests, would survive in these nonzero subsequential moment limits. The needed critical four-point bound is still missing. The fixed-window and actual-boundary criteria in [annulus-transfer.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/annulus-transfer.md) give a concrete sufficient route to that missing input.

More precisely, for a fixed nonzero nonnegative Schwartz \(f\), if a sequence \(L_j\to\infty\) satisfies \(-\kappa_4(\Psi_{L_j}(f))/(2\operatorname{Var}(\Psi_{L_j}(f))^2)\ge\eta>0\), every field-law subsequential limit along this sequence has
\[
 -\kappa_4(\Psi(f))\ge2\eta\bigl(c_f^2m^{-6}\bigr)^2>0.
\]
Here the required positive limiting variance is supplied by (3.2a), rather than added as a new hypothesis. This conditional non-Gaussian consequence still does not supply the missing uniform fourth-defect bound or the prescribed pure-power normalization.
