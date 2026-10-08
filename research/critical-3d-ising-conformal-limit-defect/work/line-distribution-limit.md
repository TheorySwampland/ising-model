# Scalar contact field as a tempered distribution

Research date: 2026-10-08. This note upgrades the already proved [one-component Schwartz CLT](line-average-limit.md) to convergence in a distribution-space topology, using the [folded moment bound](line-moment-bound.md). It also proves joint tightness and joint moment bounds for the two vector components. The scalar argument here did not identify their joint limiting law; the subsequent [joint contact theorem](vector-joint-contact.md) now proves the independent Gaussian pair through the finite energy-bundle theorem. Neither argument uses an infinite-slice Markov assumption or a conditional Kipnis–Varadhan theorem.

## Statement

For one fixed component \(i\in\{x,y\}\), define the random tempered distribution

\[
\mathsf Z_a^{\,i}
=\sqrt a\sum_{k\in\mathbb Z}V_i(k)\delta_{ak},
\qquad 0<a\le1.
\tag{1}
\]

The sum acts absolutely on every Schwartz test function at each fixed \(a\), since \(V_i\) is bounded. Let

\[
\chi=\sum_{n\in\mathbb Z}C(|n|)\in(0,\infty).
\]

Then the full family converges in law, without extracting a subsequence, to real scalar white noise \(\mathsf W_i\) of intensity \(\chi\):

\[
\boxed{\quad
\mathsf Z_a^{\,i}\Longrightarrow\mathsf W_i
\quad\text{in }\mathcal S'(\mathbb R).
\quad}
\tag{2}
\]

The proof gives convergence in a specific separable Hilbert space continuously embedded in \(\mathcal S'\), specified below. For every finite family of real Schwartz functions, all mixed moments converge to the Gaussian Wick moments already identified in the scalar moment note.

The pair \((\mathsf Z_a^{\,x},\mathsf Z_a^{\,y})\) is tight in the corresponding product Hilbert space and has uniform moments of every finite order. Every subsequential pair limit has the above scalar white-noise marginals and zero cross covariance. These facts alone do not imply independence or joint Gaussianity; the later [joint contact theorem](vector-joint-contact.md) supplies that additional identification.

## Hilbert scale

Let \(e_n\), \(n\ge0\), be the real normalized Hermite functions. They form an orthonormal basis of \(L^2(\mathbb R)\), belong to \(\mathcal S(\mathbb R)\), and satisfy

\[
\|e_n'\|_2^2=n+\frac12.
\]

For real \(s\), define the Hermite Hilbert norm

\[
\|f\|_{\mathcal H_s}^2
=\sum_{n\ge0}(n+1)^{2s}|\langle f,e_n\rangle|^2,
\tag{3}
\]

and identify \(\mathcal H_{-s}\) with the corresponding coefficient-sequence dual. The pairing obeys

\[
|T(f)|\le\|T\|_{\mathcal H_{-s}}\|f\|_{\mathcal H_s}.
\]

Every Schwartz function has rapidly decreasing Hermite coefficients. In particular its \(\mathcal H_3\) norm is controlled by Schwartz seminorms: apply powers of the harmonic oscillator \(-d^2/dx^2+x^2\), whose Hermite eigenvalues are \(2n+1\). Thus the map \(\mathcal H_{-3}\to\mathcal S'\) is continuous, including for the strong dual topology because Schwartz-bounded sets have bounded \(\mathcal H_3\) norm.

The embedding \(\mathcal H_{-2}\to\mathcal H_{-3}\) is compact. Indeed, on an \(\mathcal H_{-2}\) ball of radius \(R\),

\[
\sum_{n>N}(n+1)^{-6}|T(e_n)|^2
\le(N+2)^{-2}R^2.
\tag{4}
\]

Finite coefficient heads are bounded in finite-dimensional spaces, while the tails are uniformly small. Hence the ball has compact closure in \(\mathcal H_{-3}\).

## Uniform tightness

The contact-note sampling estimate and covariance summability give, for real Schwartz \(f\),

\[
\begin{aligned}
\mathbb E|\mathsf Z_a^{\,i}(f)|^2
&\le\chi a\sum_k|f(ak)|^2\\
&\le2\chi\big(\|f\|_2^2+a^2\|f'\|_2^2\big).
\end{aligned}
\tag{5}
\]

For a Hermite function this is at most

\[
2\chi\left(n+\frac32\right)\le3\chi(n+1).
\]

Tonelli therefore proves

\[
\boxed{\quad
\sup_{0<a\le1}
\mathbb E\|\mathsf Z_a^{\,i}\|_{\mathcal H_{-2}}^2
\le3\chi\sum_{n\ge0}(n+1)^{-3}
=3\chi\zeta(3).
\quad}
\tag{6}
\]

In particular the coefficient sequence belongs to \(\mathcal H_{-2}\) almost surely. It agrees with (1) as a tempered distribution: Hermite partial sums of a Schwartz function converge in the Schwartz topology, so both continuous distributions act by the same coefficient pairing. Coefficient measurability gives a Borel random variable in the separable Hilbert space.

Markov's inequality applied to (6), followed by the compact embedding (4), proves tightness of the laws in \(\mathcal H_{-3}\). Summing the two component bounds proves joint tightness in \(\mathcal H_{-3}\times\mathcal H_{-3}\).

## Identification of the scalar law

The established scalar CLT applies to every finite family \(e_0,\ldots,e_N\). Hence

\[
\big(\mathsf Z_a^{\,i}(e_0),\ldots,\mathsf Z_a^{\,i}(e_N)\big)
\Longrightarrow
\mathcal N_{N+1}(0,\chi I).
\tag{7}
\]

Construct white noise directly as the coefficient sequence \((\sqrt\chi\,\xi_n)_{n\ge0}\), with independent standard real Gaussian \(\xi_n\). It lies in \(\mathcal H_{-2}\) almost surely because the expected squared norm is \(\chi\sum_n(n+1)^{-4}<\infty\). Its test covariance is \(\chi\langle f,g\rangle_{L^2}\).

Every weak subsequential limit in \(\mathcal H_{-3}\) has the finite coordinate distributions (7), since each coefficient is a continuous functional there. Countably many coordinates generate the Hilbert-space Borel sigma-field, so these laws identify the limit uniquely as white noise. Tightness and uniqueness identify the full \(a\downarrow0\) family. The continuous embedding proves (2).

This argument is carried out in a separable Hilbert space; it does not require an unproved appeal to tightness in a nonmetrizable dual space.

## All-order bound and moment passage

Let \(B_*\) be the explicit constant in [line-moment-bound.md, (1)](line-moment-bound.md). That theorem applies separately to either component and gives

\[
\mathbb E|\mathsf Z_a^{\,i}(f)|^{2m}
\le[(2m-1)!!]^2B_*^{2m}
\left(a\sum_k|f(ak)|^2\right)^m.
\tag{8}
\]

For \(f=e_n\), the parenthesis is at most \(3(n+1)\). Minkowski in \(L^m\), first on finite nonnegative coefficient sums and then by monotone convergence, yields

\[
\boxed{\quad
\sup_{0<a\le1}
\mathbb E\|\mathsf Z_a^{\,i}\|_{\mathcal H_{-2}}^{2m}
\le[(2m-1)!!]^2
\big[3B_*^2\zeta(3)\big]^m.
\quad}
\tag{9}
\]

Indeed, the \(L^m\) norm of the squared Hilbert norm is at most

\[
\sum_n(n+1)^{-4}
\big(\mathbb E|\mathsf Z_a^{\,i}(e_n)|^{2m}\big)^{1/m},
\]

and (8) evaluates this sum. For the two-component Hilbert norm, one more application of Minkowski gives the bound obtained from (9) by replacing \(3\) with \(6\).

Consequently all finite products of Schwartz evaluations, even products mixing the two components, are uniformly integrable by Hölder. Once a joint law limit is identified, this bound would pass all its mixed moments automatically. For the scalar law (2), the identification is already available, so all mixed Schwartz moments converge to the white-noise Wick formula. The same argument also gives convergence of finite moments of the scalar \(\mathcal H_{-3}\) norm.

## Joint-law boundary

This section records the limitation of the scalar proof above. The [finite-bundle argument](vector-joint-contact.md) has now closed the joint-law question by proving the Gaussian limit for every mixed linear combination; the Markov premise discussed below remains a separate unresolved question.

The exact transverse symmetry gives

\[
\mathbb E[\mathsf Z_a^{\,x}(f)\mathsf Z_a^{\,y}(g)]=0
\]

for all \(a,f,g\). Uniform integrability passes this identity to any joint subsequential limit. Its marginal laws are white noise by (2), and its law retains the lattice \(D_4\) action on component indices.

Those facts do not identify the coupling of its marginals. For example, if \(\mathsf W\) is scalar white noise and \(\varepsilon\) is an independent fair sign, the pair

\[
(\mathsf W,\varepsilon\mathsf W)
\]

has white-noise marginals, zero cross covariance, and the same component-reflection and quarter-turn symmetries, yet is not jointly Gaussian. Its two squared evaluations on the same nonzero test are equal almost surely.

The attempted infinite-slice Markov/Kipnis–Varadhan route is recorded separately in [the Markov review](../msg/slice-markov-review.md) and [the joint-limit interface](../msg/vector-joint-limit.md). A Markov kernel defined from two consecutive slices does not by itself prove the Markov property of the actual full slice process. No conditional Markov claim is used to promote the joint conclusion here.

## Research scope

This is a full distribution-space limit for an auxiliary one-dimensional contact field, at normalization \(\sqrt a\sum_kV_i(k)\delta_{ak}\). It is neither the three-dimensional bulk spin field in the original problem nor the stronger proposed displacement normalization. The [non-tightness result](vector-contact-response.md) for pure \(a^{-2}\) elementary-vector multiplication remains unchanged. No historical novelty is claimed for the Hilbert-scale tightness argument.
