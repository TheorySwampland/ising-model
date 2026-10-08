# Finite-bundle response review

Research date: 2026-10-08. Independent actual-file audit of [the finite-bundle theorem](../work/finite-bundle-response.md), equations (1)–(24). The established finite signed energy comparison, one-row cooperative matrix comparison, finite complex differentiation argument, and canonical local convergence are accepted inputs. This review checks the new geometry, multiplicities, and passages needed to apply those inputs to a finite bundle.

## Verdict

Pass. The arbitrary fixed translation direction, differing bond directions, shared physical endpoints, copied-endpoint matrices, bundle constants, inherited third-response estimate, infinite-score construction, and diffuse Gaussian conclusion are all covered correctly. The annulus parameter was clarified to be an integer \(R_0\ge1\); the correction was checked in the actual file. No unresolved correction remains.

The theorem excludes repeated physical bonds by its orbit assumption. It permits repeated endpoint copies and repeated energy labels in cumulants. These are distinct statements: this audit does not extend the theorem to a redundant list of physical bond orbits.

## Geometry and initial covariance

Two different labels in (1) cannot describe the same physical bond: such an equality would make their prototypes translates by an integer multiple of \(v\). A single finite bond also cannot be invariant under a nonzero lattice translation. The stated hypothesis therefore establishes the distinctness used in the coupling derivatives.

For \(n=|i-k|>D\), the selected coordinate gives physical endpoint distance at least \(n-D\), and

\[
\frac{1+n}{n-D}\le D+2.
\]

For \(n\le D\), the trivial bound \(G_c\le1\) is covered by \(K_{\rm IR}(D+2)h(n)\). This proves (3) with the declared \(B\), including coincident physical endpoints. The estimate is uniform over all endpoint types and allows either sign of the selected coordinate of \(v\).

The covariance envelope between two labeled energies is at most \(2B^2h(i-k)^2\). Summing over the \(m\) types at every position gives absolute row and column sums at most \(2mB^2q^2\). Thus the stated variance bound and \(L^2\) construction for infinite coefficients are valid.

## Copied endpoints and weighted comparison

Repeating a physical spin among endpoint copies repeats its Gram-vector representative. The correlation matrix remains positive semidefinite, possibly singular; diagonal conjugation preserves that property. No inverse of this Gram matrix is used.

With \(\bar a_i=\sum_\alpha|d_{i\alpha}|\), one has
\(\|\bar a\|_2^2\le mR^2\).
The four endpoint choices then give exactly

\[
H^2\le4B^2\langle\bar a,h^2*\bar a\rangle
\le4mB^2q^2R^2.
\]

Weighted Schur with weights \(\sqrt{a_{i\alpha}}\) gives \(r\le2B\mathfrak a(d)\). The factor two counts the two source endpoints; the sum defining \(\mathfrak a\) already includes all bond types. Zero-weight rows can be discarded, and finite compression followed by exhaustion proves the infinite-operator statements without an \(\ell^1\) assumption.

In the matrix product \(P_sSP_s\), each physical perturbation bond contributes exactly its two crossed propagator terms. The swap acts on its two labeled endpoint copies. Physical endpoint coincidences only produce the corresponding factors \(G(x,x)=1\); they do not duplicate a coupling derivative because the bonds themselves are distinct. This verifies (12).

The established cooperative comparison therefore applies to these matrices. Singularity of \(P_0\) is harmless, since only \(I-sSP_0\) is inverted in its nonnegative Neumann series. The same endpoint-copy trace count gives exactly two copies of each crossed energy product, retaining the factor \(1/2\) in (14). Hilbert–Schmidt Cauchy–Schwarz and double integration give (15).

## Bundle third-response constant

For a unit coefficient direction \(w\), the aggregate \(\sum_\alpha|w_{i\alpha}|\) has \(\ell^2\) norm at most \(\sqrt m\). The scalar reference derivative therefore has coefficient \(4\sqrt m\,q\), as in (17). With

\[
\rho_{m,b}=(8\sqrt m\,qb)^{-1},
\]

the reference propagator stays below \(2bh\) on the required interval.

The real energy covariance bound remains the pointwise bound
\(\min\{1,8b^2h(i-k)^2\}\).
Contracting against a unit bundle direction introduces one factor \(m\), giving variance at most \(8mb^2q^2\). Its product with \(\rho_{m,b}^2\) is exactly \(1/8\), so the centered complex partition denominator still has lower bound \(15/16\).

Bounded spin products and their normalized covariances have the same complex bounds as in the accepted one-row proof. Shared endpoints do not alter their absolute bound by one in a real measure. The centered stencil and duality consequently give (18) with precisely
\(L_{m,b}=13\rho_{m,b}^{-1}(8b^2)^{4/5}\).

For integer \(R_0\ge1\), the annulus contains \(2R_0m\) choices of the distant energy label and at most \(5R_0m\) choices of the remaining label. Cumulant symmetry and Cauchy–Schwarz therefore give

\[
2(2R_0m)\sqrt{5R_0m}\,
L_{m,b}(1+R_0)^{-8/5}
\le4\sqrt5\,m^{3/2}L_{m,b}R_0^{-1/10}.
\]

The dyadic denominator and the \(9m^2\) central terms in (16)–(20) are correct. Both type indices are included in these counts. Finite local moment convergence followed by finite sums and exhaustion passes the estimates to the original canonical baseline.

## Weighted interval and infinite score

The direction-specific convolution already includes the sum over all types, so its scalar comparison has coefficient \(4\mathfrak a(d)\), without an additional factor \(m\). On the interval in (6), its positive reference has endpoint bound \(2Bh\). The inherited bundle theorem therefore supplies \(C_3(m,2B)\) throughout the real tilted interval, including outward directions.

The third derivative of the centered log moment is the triple coefficient contraction of the energy cumulant. Bounding one coefficient by \(\varepsilon\), applying the arithmetic-mean inequality to the other two, and using symmetry gives exactly \(C_3(m,2B)\varepsilon R^2\). Integration retains the factor \(1/6\) in (6).

For infinite coefficients, finite truncations preserve the interval and the common weighted norms. Since \(r\le2B\mathfrak a(d)\), the interval satisfies \(|\lambda|r\le1/4\). The exponential bound at \(2\lambda\) supplies uniform integrability even at its endpoints, while the bounded covariance operator gives variance convergence. The normalized logarithmic moment estimate therefore passes to the actual \(L^2\) score.

Each fixed square-summable score has all real exponential moments by the bounded finite-head and small-Hilbert–Schmidt-tail argument. This needs no independence between head and tail. It gives an entire moment generating function but does not assert complex zero-freedom or an infinite outward Gibbs state.

## Diffuse limit and scope

In the near/far split, the near sum has \(m\) copies at each longitudinal position, and the far squared kernel sum has \(m\) copies. This gives (23) with factors \(m\) and \(\sqrt{2m}\), respectively. With \(z=R/\varepsilon\ge1\), the chosen cutoff bounds its right side by

\[
m\varepsilon\,[1+2\log3+\sqrt2+4\log z]
\le5m\varepsilon(1+\log z).
\]

Thus \(\mathfrak a(d_N)\to0\) for the stated diffuse bounded-square-mass arrays. Every fixed real parameter interval eventually lies in the quantitative Gaussian regime. Bounded variances give tightness; exponential uniform integrability identifies the Gaussian limit and passes exponentially weighted polynomial moments. The same larger-parameter bounds yield local boundedness and equicontinuity of the entire moment generating functions, proving their locally uniform complex convergence, including \(V=0\).

The bundle is fixed throughout this limit. A growing number of types or varying prototype geometry would require tracking the displayed dependence on \(m\) and \(B\). Four distinct plaquette-side orbits sharing plaquette spins satisfy the copied-endpoint hypotheses, so this geometry is covered. Any particular vector normalization and covariance identification remain the responsibility of its separate application. No extensive three-dimensional cumulant sum, fourth pressure derivative, or displacement interpretation is supplied by this theorem.
