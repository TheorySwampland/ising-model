# Independent review of the contact Hodge representative

Unit: Ising 3.3.7. Batch: 005. Reviewer: root. Author: lattice_ward. Date: 2026-10-09 UTC.

**Decision: PASS for CH1–CH27 and their stated finite-test, original-state scope.**

Reviewed mathematical manuscript: [contact-hodge.md](../work/contact-hodge.md), 15,890 bytes, SHA256 ade6e49af84d5b08cdc46f2fa6c9e066af5435cf19a6407d77735f01f2d0fa63.

## 1. Independence and read boundary

The reviewer read the complete first freeze, 15,547 bytes at SHA256 83d046feed57107c8519ba22334d1bf3b0ad32b23ef09f94832db4db2764d42c, and reconstructed the Hilbert-space and Fourier argument. The author then made two explicit precision additions: subtracting candidate-current means before using absolute summability of autocovariance, and retaining the fixed-mesh \(\ell^1\) domain for slow spin sources. Both final additions were read and the final hash verified. All numbered formulas are unchanged.

The author first proposed the Hodge continuation after completing the Ward proof. Root requested that it be developed as a separate bounded-scope manuscript, with explicit treatment of the zero mode, the minimum-norm property, and any non-Schwartz tails before claiming a scaling limit. Root did not write this proof or supply a new Hodge lemma. Root did contribute the parity exponential argument to the earlier Ward manuscript; that premise had already received a complete nonauthor review from effective_memory. This review is not represented as an independent rediscovery of that inherited premise.

The reviewer read the complete Ward manuscript and its nonauthor review before adopting LW16–LW30. The reviewed Ward mathematical SHA b7f4ce9f... is carried to the current 3056b83a... solely by the status/link replacement, independently verified in the batch transport audit.

## 2. Spectral sign and original probability space

The convention in CH3–CH5 is consistent. If
\(C_{j\ell}(z)=\langle\rho_j,U_z\rho_\ell\rangle\) and \(U_z\) has multiplier \(e^{ikz}\), then the density is the Fourier series with multiplier \(e^{-ikz}\). The cross matrix is Hermitian nonnegative. Finite covariance range makes it bounded and continuous, and the diagonal lower bound follows by Fourier localization from the finite real-source coercivity. For diagonal real stationary covariance the symbol is even, so real test coefficients are sufficient for this implication.

No samplewise Fourier transform of a spin configuration is needed. The cyclic representation is obtained by completion of trigonometric polynomials in the \(L^2\) norm given by that bounded density. The only zero of the lattice dispersion in the Brillouin torus is \(k=0\), and the score spectral measures have no atom there. Neither spatial ergodicity nor a nonexistent gap is substituted for this explicit zero-mode check.

The spatial operator
\[
D=\big(U_{e_1}-I,\ U_{e_2}-I,\ U_{e_3}-I\big)
\]
is bounded. With the conjugate-linear-first inner product,
\[
D^*F=((U_{-e_i}-I)F)_i,\qquad
DD^*=\sum_i(2-U_{e_i}-U_{-e_i})=\mathsf E\ge0.
\]
These are spatial shifts on the original Ising probability space. They are distinct from the heat-bath \(H\) and orthogonal-dynamics \(K\) in effective-memory.md.

## 3. Exact divergence and minimum norm

For \(\delta>0\), the vector multiplier is
\((e^{-ik_i}-1)/(\varepsilon(k)+\delta)\). Its limiting squared norm, summed over \(i\), is \(1/\varepsilon(k)\). Since \(\varepsilon(k)\asymp|k|^2\) on the torus and \(P_j\) is bounded,
\[
\int P_j/\varepsilon<\infty
\]
in dimension three. The difference of two regularized multipliers has an integrable bound by a fixed multiple of \(P_j/\varepsilon\), so the regularizations are Cauchy in the full vector \(L^2\) norm. This proves the limit and its exact norm in CH7–CH8.

The divergence of a regularization is \(\mathsf E(\mathsf E+\delta)^{-1}\rho_j\). Its residual multiplier \(\delta/(\varepsilon+\delta)\) tends to zero almost everywhere and is bounded by one. The no-atom statement therefore gives strong convergence to \(\rho_j\); boundedness of \(D\) permits passage to the limit. Every regularization is real and has mean zero. The translated identities can be made simultaneous on a full-measure set because the lattice is countable.

For every \(K^\perp\in\ker D\), the pairing with each regularization is zero by the adjoint identity. It remains zero in the limit. Thus the constructed vector lies in \(\overline{\operatorname{Ran}D^*}=(\ker D)^\perp\). Every other solution differs by an element of \(\ker D\), proving the stated exact Pythagoras identity and unique minimizer over all \(L^2(\mu)^3\) solutions, not just solutions in the score cyclic subspace.

By contrast the scalar potential would have squared norm \(\int P_j/\varepsilon^2\), which diverges because \(P_j\ge\kappa_\rho>0\). The manuscript correctly uses the gradient of the inverse through regularization, rather than introducing a nonexistent \(L^2\) scalar inverse.

The independently proved Ward affine no-go applies to \(A_j\), so the minimizing current cannot have all three components equal to fixed local spin functions. An \(L^2\) nonlocal representation does not contradict a pointwise finite-algebra obstruction.

## 4. Spectral minimum on every momentum set

Common translation spectral projections commute with \(D,D^*,\mathsf E\). They preserve the kernel and the closure of the adjoint range. Therefore the orthogonality used for minimum norm remains valid after projection onto every Borel momentum set. This proves CH11 as an equality of finite positive measures, including possible singular spectral components of a competing solution.

Since \(P_j(0)=\lambda_\rho\) and \(\varepsilon(k)=|k|^2+O(|k|^4)\), the minimal trace has asymptotic density \(\lambda_\rho/|k|^2\). Integration gives
\[
\frac{4\pi}{(2\pi)^3}\lambda_\rho\int_0^r ds
=\frac{\lambda_\rho}{2\pi^2}r.
\]
Thus the coefficient and the low-momentum order in CH12 are correct. The added instruction to center a competing current before using autocovariance summability removes a possible mean atom; centering preserves its divergence. Absolutely summable centered autocovariances would give only \(O(r^3)\) spectral mass, contradicting the lower cost. This is not used as a replacement for the sharper local Walsh obstruction.

## 5. Square-summable score sources and moments

The finite covariance range makes \(W:\ell^2(\mathbb Z^3;\mathbb R^3)\to L^2(\mu)\) a bounded linear map. Applying the approved parity bound to finite truncations and then using an almost-sure subsequence and Fatou proves CH14 for every real \(\ell^2\) coefficient vector. Applied to differences, the same bound gives all finite-\(p\) norm estimates in CH15. The coordinate \(\ell^1\)-at-a-site norm in that bound is at most \(\sqrt3\) times its Euclidean norm.

For a mesh-indexed diffuse family, each member can be truncated with \(\ell^2\) error at most \(a\); no uniform support is needed. The maximum cannot increase, the variance error tends to zero by the covariance operator bound, and the already proved finite-source CLT applies along any sequence \(a\downarrow0\). The \(L^p\) difference estimates transfer all fixed moments and the characteristic factorization. This proves the full real-mesh quantifier by the sequential criterion.

The final correction explicitly retains \(\ell^1\) slow spin sources at each fixed mesh. Only their coefficient \(\ell^2\) norms need tend to zero. Arbitrary \(\ell^2\) spin series have not been assumed defined under the critical covariance. Mixed moments with those spin sources still require their separate uniform integrability.

## 6. Fourier aliases and the scaling limit

Poisson summation in the plus-sign Fourier convention gives exactly the \(a^{-1/2}\) prefactor in CH18. Multiplication by the Hodge factor gives \(F_{a,j}\) and an \(\ell^2\) score coefficient sequence. The claimed equality of the original \(\ell^1\) sum of currents and this score source follows by two compatible approximations: uniform approximation of the current test polynomial, using \(m_i\in L^2\), and \(L^2\) trigonometric approximation, using the bounded score spectral matrix.

For \(k\) in the torus and nonzero \(n\), \(|k+2\pi n|\ge c|n|\). Schwartz Fourier decay therefore proves CH21 uniformly, including torus faces. Multiplying the alias estimate by \(a^{-1/2}|k|^{-1}\) gives \(L^1\) and \(L^2\) errors of order \(a^{M-1/2}\). For \(M>3\), these are smaller than the required bounds; no alias is silently omitted.

For the principal term,
\[
a^{-1}\int |k|^{-2}|\widehat g(k/a)|^2\,dk
\le C\int |p|^{-2}|\widehat g(p)|^2\,dp,
\]
whereas
\[
a^{-1/2}\int |k|^{-1}|\widehat g(k/a)|\,dk
\le Ca^{3/2}\int |p|^{-1}|\widehat g(p)|\,dp.
\]
Both continuum integrals are finite at zero in three dimensions and at infinity by Schwartz decay. Fourier inversion bounds the largest coefficient by its Fourier \(L^1\) norm, while Plancherel bounds its \(\ell^2\) norm. Thus the diffuse-source assumptions hold with the claimed \(O(a^{3/2})\) maximum.

After \(k=ap\), \(a\,m_i(ap)\to-ip_i/|p|^2\) and the score matrix tends to \(\lambda_\rho I\). On the expanding rescaled torus, the integrable bound
\(C|p|^{-2}\sum_{ij}|\widehat g_{ij}(p)|^2\)
permits dominated convergence. Cross terms with aliases vanish by the uniform matrix bound and Cauchy–Schwarz. This proves the displayed variance \(V(g)\).

The square-summable diffuse-source theorem then gives the scalar CLT, real linear combinations give every finite joint law, and the uniform subGaussian bound gives all mixed moments. Degenerate \(V(g)=0\) is permitted; the variance limit and uniform higher moment bounds cover that case.

## 7. Continuum sign and limitations

With the specified plus-sign Fourier transform, the test function
\(\partial_i(-\Delta)^{-1}g\) has transform \(-ip_i|p|^{-2}\widehat g\). This matches the limiting multiplier. Consequently the distributional notation
\[
\mathcal J_{ij}=-\partial_i(-\Delta)^{-1}\mathcal W_j
\]
has the correct sign. The transformed test is generally not Schwartz, but its \(L^2\) norm is finite by the same integral already checked. White noise therefore has a legitimate evaluation on it.

Direct lattice reindexing gives
\[
a^{3/2}\sum_xg(ax)\rho_j(x)
=-\sum_i a^{5/2}\sum_x
   \frac{g(ax)-g(ax-ae_i)}a\,U_xJ_{ij},
\]
which verifies both powers and the minus sign in CH27. Convergence of the varying test functions in Schwartz seminorms, together with the uniform Fourier bounds, justifies passage at this level. The continuum divergence equals the original intensity-\(\lambda_\rho\) white noise.

The accepted claim is a Gaussian limit of the specific nonlocal contact representative for all finite Schwartz test families and their mixed moments. Strong-\(\mathcal S'\) convergence is not asserted in this note. Neither the existence of this representation nor its \(|k|^{-2}\) trace pole constructs the required local Ising stress tensor or the non-Gaussian spin field. Independence from any eventual target spin limit has the same conditional existence and moment scope as the reviewed Ward source result.

No numerical test was needed or run. The source already had a full review, and no previous finite-algebra checker was repeated. No substantive mathematical gap remains in the final frozen manuscript.
