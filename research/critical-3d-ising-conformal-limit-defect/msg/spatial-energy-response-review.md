# Spatial energy response: independent review

Review date: 2026-10-08. The complete actual file [spatial-energy-response.md](../work/spatial-energy-response.md), equations (1)–(14), passes independent mathematical review. This includes the finite coefficient-one theorem, repeated and zero-coupling probes, the exact positive-row summation constant, and the infinite-profile covariance-operator passage. No mathematical correction is required.

## Finite identity and coefficient

The two clock characters satisfy both identities in canonical equation (3). At a nonnegative background, the derivative of each character expectation with respect to the third probe coupling is nonnegative by the established clock covariance inequality. Therefore the absolute difference of their derivatives is bounded by their sum. The derivative of the Ising covariance is exactly the third joint energy cumulant.

Differentiating the two products in the positive reference produces four terms. Applying the coefficient-one energy comparison to each differentiated propagator gives exactly two terms each, hence the eight labeled triangle matchings of canonical equation (1), with no additional factor. The remaining propagator in each term is nonnegative.

Absent probe edges may be introduced at zero coupling. A constant probe with coincident endpoints has zero cumulant and derivative, as explicitly treated in the canonical proof. Repeated endpoint slots or repeated energy probes retain their labeled multiplicities; the same replica and derivative identities continue to apply. The real-weight smearing inequality follows from cumulant multilinearity and absolute values of the weights.

## Row propagator comparison

For the row bond \(e_i=\{(0,0,i),(1,0,i)\}\), any pair of endpoints from \(e_i,e_j\) has \(\ell^\infty\) separation at least \(|i-j|\). The accepted critical infrared input is

\[
G_c(z)\le\frac{K_{\rm IR}}{1\vee\|z\|_\infty}.
\]

For \(|i-j|\ge1\),

\[
\frac{K_{\rm IR}}{|i-j|}
\le\frac{2K_{\rm IR}}{1+|i-j|}.
\]

For \(i=j\), the trivial bound \(G\le1\) covers both coincident and different endpoint choices. Thus \(B=\max\{1,2K_{\rm IR}\}\) gives precisely canonical equation (7). Ferromagnetic comparison extends it uniformly to every background \(0\le J\le\beta_c\), and to finite free subgraphs.

Each triangle matching has one propagator for each of the three row differences. Summing eight terms proves

\[
|\operatorname{cum}_J(E_i,E_j,E_k)|
\le8B^3k(i-j)k(j-k)k(k-i),
\qquad k(n)=(1+|n|)^{-1}.
\]

This estimate includes all diagonal and repeated-index cases.

## Exact double sum

Each of the six closed sectors cut out by \(j=0\), \(k=0\), and \(j=k\) has sum

\[
S_0=\sum_{a,b\ge0}
\frac1{(a+1)(b+1)(a+b+1)}.
\]

Grouping by \(a+b=m-1\) gives

\[
S_0=2\sum_{m\ge1}\frac{H_m}{m(m+1)}
=2\sum_{r\ge1}\frac1r
\sum_{m\ge r}\frac1{m(m+1)}
=2\zeta(2).
\]

All terms are nonnegative, so rearrangement requires no conditional-convergence argument. Each of the six nonzero boundary rays is counted twice instead of once and has sum \(\zeta(2)-1\). The origin is counted six times instead of once. Hence

\[
\sum_{j,k\in\mathbb Z}k(j)k(k)k(j-k)
=
6(2\zeta(2))-6(\zeta(2)-1)-5
=\pi^2+1.
\]

The canonical constant \(C_3=8B^3(\pi^2+1)\) is therefore correct, without a missing boundary or contact term. Translation invariance of the background is unnecessary; only the dominating kernel is translation invariant.

## Operator passage

The covariance matrices are bounded on \(\ell^2(\mathbb Z)\) before taking differences. Indeed, the existing coefficient-one energy bound and the row estimate give

\[
|\mathsf C_J(i,j)|\le2B^2k(i-j)^2,
\]

whose row and column sums are finite.

For a finite row perturbation \(d_k=J^{(1)}_{e_k}-J^{(0)}_{e_k}\), local normalized differentiation gives

\[
\frac{d}{dt}\mathsf C_{J^{(t)}}(i,j)
=
\sum_k d_k\,\operatorname{cum}_{J^{(t)}}(E_i,E_j,E_k).
\]

The signs of the \(d_k\) are unrestricted. Both endpoint profiles are nonnegative, so their linear interpolation remains in the positive class where the spatial third-cumulant theorem applies. Absolute row sums are at most \(C_3\|d\|_\infty\); symmetry supplies the identical column bound. Integrating the scalar entries and applying the Schur estimate proves the finite-change operator bound. No derivative of an infinite partition function is used.

For infinitely many changed row couplings, finite-interval truncations converge locally to the target state by the already established uniqueness and local stability of the critically dominated specification. Their uniformly bounded operator inequalities therefore pass to quadratic forms of finitely supported vectors. The separately established boundedness of the covariance operators and density then give the full \(\ell^2\)-operator inequality.

This is the correct passage. It does not claim operator-norm convergence of the truncated profiles' covariance operators, which is unnecessary and need not hold. It also does not differentiate an infinite-support perturbation directly.

## Sharpness and scope

The exact cycle identities in canonical equations (12)–(14) agree with the independently audited [cycle obstruction](spatial-energy-obstruction.md). The Gaussian triangle has the same decay as the third energy cumulant and forces universal coefficient at least one. The product of two energy envelopes decays faster and fails uniformly. The cubic cycle construction fixes the coupling at \(\beta_c\) but sets other edges to zero; it consequently refutes the same-background tree comparison, not a bound with the larger homogeneous \(G_c\).

The [analytic source note](spatial-energy-analytic.md) also gives a correct finite counterexample to the stronger signed derivative-comparison shortcut. At triangle magnitude \(K=\log3\), \(t=4/5\), its absolute signed third energy cumulant is

\[
\frac{(1-t^2)^3(1+t^3)}{(1-t^3)^3}
=\frac{137781}{226981}>\frac12.
\]

The positive reference has \(g=20/21\), and the derivative of its two-probe energy envelope is

\[
2g^2(1-g)+(1-g^2)
=\frac{1661}{9261}<\frac15.
\]

This confirms failure of that intermediate signed comparison at finite coupling. It does not refute the eight-term signed triangle bound.

The canonical theorem and its covariance-operator corollary are explicitly restricted to nonnegative backgrounds and nonnegative interpolation paths. They make no claim about the frustrated straight-defect path or differentiability of an infinite line pressure. The proof uses existing clock and infrared inputs, exact algebra, and local convergence; no numerical scan or new finite enumeration was performed.
