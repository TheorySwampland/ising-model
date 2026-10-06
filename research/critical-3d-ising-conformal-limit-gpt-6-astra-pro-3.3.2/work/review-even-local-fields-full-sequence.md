# Independent review of centered even fields and all-local projection

Reviewed 2026-10-06 by the full-sequence research task.

Reviewed draft: [even and all-local projection](even-and-all-local-projection.md). The final clarification defining the raw reference variance \(V_O(N)\) is included in this review.

## Verdict

All mathematical claims pass. The even-window covariance estimate follows from finite switching, ordinary spin pairing, and GKS, with no IIC input. The quantitative spin-normalized variance bound is valid along all real observation scales and uniformly over a fixed Schwartz seminorm ball. The final all-local theorem combines this even-sector result with the separately proved odd-sector IIC projection. The note correctly leaves the spin-field limit and its pure-power normalizer unresolved.

## 1. Finite switching and the cross-pair union bound

For a fixed total current \(N\), distinguishing its edge copies makes a split into two currents a binary coloring. The product current weights equal the total-current weight times the corresponding binomial coloring counts. A prescribed color boundary is feasible exactly when it has even parity in every connected component. All feasible boundary classes are affine translates of the same binary cycle space and therefore have the same number of colorings.

Since \(\partial N=S=A\cup B\), the source choice S for the first current is always feasible. Comparing that color boundary with A gives precisely

\[
g(A)g(B)=g(S)\mathbf P^{S,\varnothing}(\mathcal F_A).
\]

If \(\mathcal F_A\) fails, a combined-current component contains an odd number of A sources. Its total source number is even, so it also contains an odd number of B sources. Thus at least one cross pair is connected. The union bound in (1.2) follows.

Switching the pair \(\{a,b\}\) between the currents preserves their total current and the event \(a\leftrightarrow b\). In the switched law the second current has exactly those two sources, which forces their connection in that current. Hence the event can be removed, giving exactly

\[
g(S)\mathbf P^{S,\varnothing}(a\leftrightarrow b)
=G(a-b)g(S\setminus\{a,b\}).
\]

There is no missing partition-function factor. The covariance inequality (1.4) follows with its stated constant. It is a valid, possibly nonoptimal, union bound. Both groups being nonempty even sets ensures that removing the selected cross pair leaves two nonempty odd groups.

The free infinite-volume passage is performed only after obtaining a spin-correlation inequality. Every term then is a bounded cylinder expectation. No nonlocal current-connectivity event is passed through an unproved limiting theorem.

## 2. The \(O(G^2)\) bound needs no local-IIC theorem

GKS applied to \(\sigma_0\sigma_{x+v}\) and \(\sigma_x\sigma_{x+v}\) gives the exact shifted comparison

\[
G(x+v)G(v)\le G(x).
\]

Every fixed \(G(v)\) is positive, so this bounds each fixed cross-window shift by a constant times \(G(x)\).

For two odd windows, every perfect matching in the ordinary pairing bound has a cross pair. All other correlation factors are at most one. Selecting one cross pair per matching and summing finitely many matchings gives (2.2). Applying this after the first selected cross pair in (1.4) yields the second factor of \(G(x)\), proving (2.3).

Finite linear expansion in even monomials extends the result to arbitrary real local even functions. Constants vanish from covariance. Absorbing the finitely many close displacements and using the three-dimensional infrared bound proves the global kernel bound \(C_E(1+|x|_\infty)^{-2}\). The support and observable remain fixed, exactly as stated.

## 3. Weighted Riesz sum and normalization

The overlap estimate (3.3) is valid for all displacements. At least one of \(|x|_\infty\) and \(|x+z|_\infty\) is at least \(|z|_\infty/2\). Bound that factor by the required displacement decay, and sum the other factor over the lattice. Its sum is \(O(N^3)\) for \(s>3\). This gives

\[
\sum_x w_s(x/N)w_s((x+z)/N)
\le C_sN^3(1+|z|_\infty/N)^{-s}.
\]

The lattice shell count is \(O((1+r)^2)\). It cancels the kernel's \((1+r)^{-2}\), and the remaining radial sum \(\sum_{r\ge0}(1+r/N)^{-s}\) is \(O(N)\). Hence the full weighted double sum is \(O(N^4p_s(f)^2)\), including signed tests after taking absolute values.

The reference plateau gives at least \(cN^3\) pairs at every displacement of sup norm at most \(\lfloor N/4\rfloor\). Covariance positivity therefore gives the denominator \(V_\psi(N)\ge cN^3\chi_{\lfloor N/4\rfloor}\). Combining it with the numerator yields exactly (3.2).

Integer roundings in this argument have uniform constants for all sufficiently large real N; no integer-only subsequence is used.

## 4. Strict logarithmic consequence

The separately inspected axial estimate \(n^2q(n)/\log n\to\infty\), together with MMS \(G(x)\ge q(3n)\) in the cube of radius n, gives \(\chi_n/(n\log n)\to\infty\). Applying this at \(n=\lfloor N/4\rfloor\) gives

\[
\frac{N\log N}{\chi_{\lfloor N/4\rfloor}}\longrightarrow0.
\]

Thus the variance is \(o(1/\log N)p_s(f)^2\). Its little-o coefficient is independent of the test within a bounded seminorm ball. Constants may depend on the fixed even observable, so this does not supply a growing-support rate.

The quantitative conclusion depends on that separately proved strict logarithmic input. The preceding \(CN/\chi_{\lfloor N/4\rfloor}\) estimate has already been established independently of it.

## 5. All moments and strong-distribution convergence

The centered comparison applies to the entire signed weighted even observable. Centering changes no coordinate oscillation. Its convolution majorant and stationarity give precisely

\[
\mathbb Ee^{t\mathcal E_N(f)}
\le\exp[t^2A_E^2Q_N^+(f)].
\]

The factor in the exponent is the general centered bound, with twice the odd-observable Gaussian variance proxy. No oddness is incorrectly used here. The common covariance envelope gives all uniform finite moments. Interpolating them with the vanishing L² norm proves every finite Lp limit; Hölder gives mixed residual moments. The test-uniform covariance seminorm and pointwise convergence of characteristic functionals justify the same strong-Schwartz-dual Lévy passage used in the previously audited local-odd theorem.

## 6. Every fixed centered local observable

Global spin flip splits O into a centered even part and an odd part. The even part vanishes by the result above, while the odd residual vanishes by the established IIC projection. Their sum therefore gives (5.2), with all mixed residual moments and strong-dual law convergence along the full real-mesh family.

Each even–odd cross covariance vanishes exactly by parity. Dividing the even–even covariance by G gives \(O(G)\to0\), and the odd–odd theorem gives the stated rank-one limit. This proves (5.3). The oscillation bound \(|\ell(O)|\le A_O\) follows directly from the arbitrary-function covariance comparison against a remote spin, or from \(A_{O_{\rm o}}\le A_O\).

When \(\ell(O)\ne0\), the residual L² convergence implies that the raw centered reference variance \(V_O(N)\), divided by the raw spin reference variance \(V_\psi(N)\), tends to \(\ell(O)^2>0\). The positive own normalizer is therefore \(b_N/|\ell(O)|(1+o(1))\). Its normalized family differs from \(\operatorname{sgn}\ell(O)X_N\) by a vanishing coupled residual on each test. The clarification distinguishing raw variances from already normalized variances makes this conclusion unambiguous.

For \(\ell(O)=0\), the conclusion is only vanishing at the spin scale. In particular the note does not claim that a centered energy observable vanishes under its own normalization.

## Disposition

No correction is required. This is a valid new quantitative even-sector estimate and an extension of the fixed-local projection theorem. Its supporting inputs and its remaining fixed-support restriction are accurately separated.
