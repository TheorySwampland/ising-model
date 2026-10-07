# Independent review of the common Schwinger regularity bridge

Review date: 2026-10-07. Reviewer: the scale-transfer research thread. Reviewed artifact: [regularity-transfer.md](regularity-transfer.md), including its complete-test-function bound in §6 and complex generating functional in §7. The closed-graph, envelope, common-moment, and kernel steps were derived independently before reading the complete manuscript. The added Hermite argument was then checked term by term. Only this review file was added; previous batch files and the source manuscript were not modified.

## Verdict

The note passes mathematical review. In the zero-field ferromagnetic Ising field class covered by [moment-transfer.md](moment-transfer.md), an already existing law limit in real \(\mathcal S'(\mathbb R^d)\) has a single continuous Schwartz seminorm controlling every real exponential moment and every mixed moment order. The Schwinger forms are jointly continuous and define tempered kernels. The additional Hermite argument correctly converts the product-test bound into

\[
 |S_n(F)|\le D^n\sqrt{n!}\,|F|_{sn}^{(dn)},
 \qquad F\in\mathcal S(\mathbb R^{dn}),\quad n\ge1,
 \tag{0.1}
\]

with fixed \(D,s\), and hence verifies the explicitly cited OS linear-growth regularity condition. The generating functional also has the stated complex power series and quadratic exponential bound.

No correction to a displayed mathematical estimate was needed. The conclusions remain conditional on the specified field law convergence, with its original full-sequence or subsequence quantifiers. They do not prove that law convergence, identify a pure-power normalization, establish non-Gaussianity, or supply full Euclidean invariance, clustering, the remaining OS hypotheses, or smooth functions away from coincident points.

## 1. Pointwise integrability and the closed graph

The previously reviewed moment-transfer theorem provides all fixed Schwartz moments once the field law converges. In particular, \(\mathbb E\Phi(f)^2<\infty\) for every real Schwartz \(f\). This fact alone is not an instruction to assume an \(L^2\)-continuous random field map; the samplewise distribution structure must also be used.

On the canonical probability space carrying the law on \(\mathcal S'_\mathbb R\), define

\[
 T:\mathcal S_\mathbb R\longrightarrow L^2,
 \qquad Tf(\omega)=\omega(f).
\]

It is everywhere defined and linear. If \(f_j\to f\) in Schwartz space and \(Tf_j\to Y\) in \(L^2\), then the first convergence implies \(\omega(f_j)\to\omega(f)\) for every \(\omega\in\mathcal S'\). A subsequence of the second convergence holds almost surely. Their limits agree, so \(Y=Tf\) as an \(L^2\) class. Thus the graph is sequentially closed. The product \(\mathcal S\times L^2\) is metrizable, so it is closed.

The Fréchet-space closed graph theorem applies, because \(\mathcal S\) is Fréchet and \(L^2\) is Banach, hence also Fréchet. This gives finite \(N,k,C\) such that

\[
 \|\Phi(f)\|_2\le Cq_{N,k}(f),
 \qquad
 q_{N,k}(f)=\max_{|\alpha|\le k}
       \sup_x(1+|x|)^N|\partial^\alpha f(x)|.
 \tag{1.1}
\]

Any finite collection of defining Schwartz seminorms can be dominated by one such \(q_{N,k}\); equivalently one can use the increasing diagonal family \(q_{m,m}\). The linear rescaling from a neighborhood bound gives (1.1). There is no appeal to a common almost-sure distribution order or an uncountable family of unrelated versions. The same graph argument would apply to \(L^p\), \(1\le p<\infty\), once pointwise \(p\)-moments are known, but only \(p=2\) is needed here.

The exact Fréchet, rather than only Banach-to-Banach, theorem was checked in Dietmar Vogt's [Lectures on Fréchet spaces, Theorem 1.8](https://www2.math.uni-wuppertal.de/~vogt/vorlesungen/fs.pdf).

## 2. The envelope really has a zeroth-derivative bound

Fix the bump \(\chi\) used in the manuscript, equal to at least 1 on the centered unit cube, nonnegative, and supported in \([-1,1]^d\). Set

\[
 c_z(f)=\sup_{y\in z+[-1/2,1/2]^d}|f(y)|,
 \qquad
 g_f(x)=\sum_z c_z(f)\chi(x-z).
\]

The coefficients decay faster than any inverse power. The sum is locally finite, and every point belongs to a cube on which one term dominates \(|f|\). Consequently \(g_f\in\mathcal S\) and \(g_f\ge|f|\).

For a term contributing at \(x\), every \(y\) in its coefficient cube satisfies \(|x-y|\le3\sqrt d/2\). It follows, for each such \(y\), that

\[
 (1+|x|)^N|f(y)|
 \le(1+3\sqrt d/2)^N p_N(f),
 \qquad
 p_N(f)=\sup_y(1+|y|)^N|f(y)|.
\]

Taking the cube supremum preserves this bound. At most \(3^d\) terms contribute, and all derivatives fall on the fixed bump. Therefore

\[
 q_{N,k}(g_f)\le
 3^d(1+3\sqrt d/2)^N
 \max_{|\alpha|\le k}\|\partial^\alpha\chi\|_\infty\,p_N(f).
 \tag{2.1}
\]

In particular, there is no missing derivative of \(|f|\), and the finite derivative order in (1.1) does not force derivatives of \(f\) into the final control. The nonlinear nature of \(f\mapsto g_f\) causes no problem: only existence and the estimate (2.1) are used.

## 3. The shared exponential proxy and the moment constants

For any fixed real \(f\) and nonnegative Schwartz \(g\ge|f|\), the signed-coefficient comparison and positive-coefficient GHS estimate proved in the companion note give

\[
 \mathbb E e^{t\Phi_a(f)}
 \le \exp\!\left(\frac{t^2\mathbb E\Phi_a(g)^2}{2}\right).
\]

The second moments on the right converge. Applying the bounded continuous functions \(y\mapsto\min(e^{ty},R)\) on the left and then increasing \(R\) passes the bound to the limit. Thus this step does not require a new interchange of an unbounded exponential with a law limit. Equivalently, the already proved moment-generating-function convergence suffices.

Combining this bound with (1.1) and (2.1) gives one \(A<\infty\) and one integer \(M=N\), independent of \(f,t,n\), such that

\[
 \mathbb E e^{t\Phi(f)}
 \le\exp\!\left(\frac{A^2t^2p_M(f)^2}{2}\right).
 \tag{3.1}
\]

These constants depend on the particular limit law; the proof does not assert a uniform estimate over every possible limit or over the whole prelimit family. The proxy in (3.1) need not equal \(\operatorname{Var}\Phi(f)\) for signed \(f\).

Chernoff and a tail integral yield, with \(v=A^2p_M(f)^2\),

\[
 \mathbb E|\Phi(f)|^p
 \le p\int_0^\infty 2u^{p-1}e^{-u^2/(2v)}\,du
 =2^{1+p/2}\Gamma(1+p/2)v^{p/2}.
 \tag{3.2}
\]

The zero-proxy case is treated separately and gives an almost surely zero evaluation. For integer \(n\ge1\), Hölder and (3.2) imply

\[
 \mathbb E\left|\prod_{j=1}^n\Phi(f_j)\right|
 \le2^{1+n/2}\Gamma(1+n/2)A^n\prod_jp_M(f_j).
\]

The Gamma estimate is exactly

\[
 \Gamma(1+n/2)
 =\int_0^\infty(t^ne^{-t})^{1/2}(e^{-t})^{1/2}\,dt
 \le\sqrt{\Gamma(n+1)\Gamma(1)}=\sqrt{n!}.
\]

Since \(2^{1+n/2}\le(2\sqrt2)^n\), the manuscript's choice \(B=2\sqrt2 A\) is valid for every \(n\ge1\). No coefficientwise comparison of moment-generating functions is used. In particular, the factorial growth is a proved consequence of the tail estimate.

## 4. Joint continuity and the tempered kernel

The samplewise linearity and the finite absolute mixed moments make

\[
 (f_1,\ldots,f_n)\longmapsto
 S_n(f_1,\ldots,f_n)=\mathbb E\prod_j\Phi(f_j)
\]

an \(n\)-linear form. The product-seminorm bound from §3 proves joint continuity, not merely separate continuity or finiteness on pure tensors. Complexification is legitimate by expanding each input into real and imaginary parts; each part has \(p_M\) no larger than that of the complex input.

The Schwartz tensor-product/kernel theorem then gives a unique tempered distribution on \(\mathbb R^{dn}\). Richard Melrose's [18.155 Lecture 5, Theorem 1](https://math.mit.edu/~rbm/18-155-F13/Lecture5v2.pdf) was opened to check the tempered operator/kernel statement. The manuscript also gives an independent explicit extension bound through Hermite coefficients, reviewed next. This removes any need to treat mere finiteness of pure-tensor values as sufficient for a kernel.

Permutation symmetry follows from the ordinary product of real random variables; odd kernels vanish by the inherited spin-flip symmetry. These are algebraic consequences and do not imply rotational or conformal covariance.

## 5. Full-test growth: all dimension and order factors checked

This is the additional part of the manuscript that goes beyond a pure-tensor bound. All fixed choices occur in dimension \(d\), before \(n\) varies.

Let \(H=1+|x|^2-\Delta\), with real orthonormal Hermite functions \(h_\nu\) and eigenvalues \(\lambda_\nu=2|\nu|+d+1\). For fixed \(M\), choose integers \(J\ge M/2\) and \(b>d/2\). Sobolev embedding applied to \((1+|x|^2)^Jh_\nu\), followed by the Hermite ladder identities, gives

\[
 p_M(h_\nu)\le C_H\lambda_\nu^r,
 \qquad r\ge J+b/2.
\]

Derivatives of the polynomial weight only lower its degree; all resulting terms have \(x\)-degree at most \(2J\) and differentiation order at most \(b\). Thus the indicated exponent and constants are independent of \(\nu,n\). Rounding \(r\) up to an integer is harmless.

Choose the fixed integer \(q>r+d/2\). The shell count \(\#\{\nu:|\nu|=k\}=\binom{k+d-1}{d-1}\) proves

\[
 R_q=\sum_\nu\lambda_\nu^{-2(q-r)}<\infty.
\]

If \(F=\sum_{\boldsymbol\nu}c_{\boldsymbol\nu}\bigotimes_jh_{\nu_j}\), tensor Cauchy--Schwarz gives precisely

\[
 \begin{aligned}
 \sum_{\boldsymbol\nu}|c_{\boldsymbol\nu}|\prod_j\lambda_{\nu_j}^r
 &\le
 \left(\sum_{\boldsymbol\nu}|c_{\boldsymbol\nu}|^2
                 \prod_j\lambda_{\nu_j}^{2q}\right)^{1/2}
 \left(\sum_{\boldsymbol\nu}\prod_j
                 \lambda_{\nu_j}^{-2(q-r)}\right)^{1/2}\\
 &=R_q^{n/2}\left\|\prod_jH_j^qF\right\|_2.
 \end{aligned}
 \tag{5.1}
\]

Hence

\[
 |S_n(F)|\le(BC_H\sqrt{R_q})^n\sqrt{n!}
                  \left\|\prod_jH_j^qF\right\|_2.
 \tag{5.2}
\]

The proof is first valid for finite Hermite sums. For each fixed \(n\), the Hermite expansion of a Schwartz function converges in Schwartz space, by rapid coefficient decay from powers of the oscillator and polynomial bounds on all basis seminorms. Passage to general \(F\) is therefore valid; (5.1) also directly proves absolute convergence of the scalar series. Complex coefficients do not cost another factor here, because the basis tests are real and coefficient absolute values are already taken.

For the last conversion, write

\[
 H^q=\sum_{|\alpha|+|\beta|\le2q}
       a_{\alpha\beta}x^\alpha\partial^\beta,
 \qquad K_q=\sum|a_{\alpha\beta}|.
\]

Normal ordering is valid: each derivative-multiplication commutator lowers the total degree, so no term exceeds the displayed total order. The product over \(n\) blocks has coefficient absolute sum at most \(K_q^n\), total polynomial degree at most \(2qn\), and total derivative order at most \(2qn\).

Choose one integer \(\ell>d/2\), set \(s=2q+\ell\), and use exactly the manuscript's full-variable seminorm

\[
 |F|_p^{(dn)}=\max_{|\gamma|\le p}\sup_X
             \langle X\rangle^p|\partial^\gamma F(X)|.
\]

Every term is then bounded by \(|F|_{sn}^{(dn)}\langle X\rangle^{-\ell n}\), because both the polynomial and derivative orders are at most \(2qn\). Moreover

\[
 \langle X\rangle^{-2\ell n}
 =(1+\sum_j|x_j|^2)^{-\ell n}
 \le\prod_j(1+|x_j|^2)^{-\ell}.
\]

Thus, with \(J_\ell=\int_{\mathbb R^d}(1+|x|^2)^{-\ell}\,dx<\infty\),

\[
 \left\|\prod_jH_j^qF\right\|_2
 \le(K_q\sqrt{J_\ell})^n|F|_{sn}^{(dn)}.
 \tag{5.3}
\]

The squared weight, the condition \(\ell>d/2\), and the choice \(s=2q+\ell\) are consistent. There is no omitted dimension-dependent factor growing faster than exponentially in \(n\), and no additional factorial loss is needed. Equations (5.2)--(5.3) give (0.1), with exactly the manuscript's constant \(D\).

## 6. The precise OS regularity comparison

The cited original research paper of Adamo--Moriwaki--Tanimoto, [arXiv:2407.18222v2, §2.5](https://arxiv.org/html/2407.18222v2), was opened and its equations (21), (23), and Remark 2.17 were checked directly. Its full-variable radial-weight seminorm is the same displayed definition, with dimension 2 in its application. Its linear-growth condition is a fixed \(s\) and constants satisfying

\[
 |S_n(F)|\le C_1(n!)^{C_2}|F|_{sn}
\]

on the specified Schwartz subspace vanishing to all orders at coincidences. Restricting (0.1) to that subspace is allowed, and the elementary exponential-series inequality \(D^n/n!\le e^D\) gives \(C_1=e^D\), \(C_2=3/2\). The dimension change is supplied by the manuscript's independent \(d\)-dimensional proof above; no VOA or two-dimensional conformal theorem is imported.

The source explicitly relates this condition to OS 1975's \(E0'\) and distinguishes it from a Laplace-transform condition appearing under another regularity label. The manuscript preserves that distinction and does not assert all OS axioms. This review likewise checks the accessible exact definition and its application; it does not claim a fresh direct reading of the original 1975 PDF.

## 7. The complex generating functional and the scope of analyticity

For \(h=u+iv\), real \(u,v\), samplewise complexification gives

\[
 |e^{i\Phi(h)}|=e^{-\Phi(v)}.
\]

Consequently the expectation exists absolutely and

\[
 |Z(u+iv)|\le e^{A^2p_M(v)^2/2}.
\]

For the series interchange, \(|\Phi(h)|\le|\Phi(u)|+|\Phi(v)|\). By (3.1),

\[
 \mathbb E e^{2|\Phi(u)|}
 \le\mathbb E e^{2\Phi(u)}+\mathbb E e^{-2\Phi(u)}<\infty,
\]

and similarly for \(v\). Cauchy--Schwarz therefore makes \(e^{|\Phi(u)|+|\Phi(v)|}\) integrable, providing a genuine dominating variable for the exponential Taylor series. This proves the equality between the series and its expectation.

Using \(p_M(h)=\sup_x(1+|x|)^M|h(x)|\) for complex \(h\), real-imaginary expansion bounds the \(n\)-th term by

\[
 \frac{(2Bp_M(h))^n}{\sqrt{n!}}.
\]

The ratio on a \(p_M\)-bounded set is at most \(2BR/\sqrt{n+1}\), so the series converges uniformly and absolutely there. Each summand is a continuous homogeneous polynomial. In particular, every finite-dimensional complex slice is entire, with the stated common-seminorm control. Neither this analyticity nor Gaussian-order growth makes the random field Gaussian or supplies pointwise spatial regularity.

The quoted direct prelimit seminorm from [variance-field.md](variance-field.md) agrees with that note's equations (1.3)--(1.5); using it in place of the closed-graph proxy is valid. The rest of that companion construction has its own independent review and was not reopened here.

## Review boundary

All estimates are for the specified limiting ferromagnetic field class and any fixed positive dimension. There is no assumed critical exponent, continuum OPE, uniform even-channel gap, or macroscopic four-point lower bound. The zero field, signed-envelope, and finite-volume-to-infinite-volume inputs remain those explicitly proved in [moment-transfer.md](moment-transfer.md) and reviewed in [review-block-moment.md](review-block-moment.md).

No numerical checker was run: the material consists of exact functional-analytic and inequality arguments, and no concrete numerical uncertainty arose. This review is complete and frozen for the current research batch.
