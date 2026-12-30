# Non-author review: local conditional variance and the actual OS Schur gap

2026-10-07, Ising 3.3.3. The root investigator independently read and reconstructed the complete SP candidate, including its auxiliary-space projection proof. **SP1–SP18 pass in their stated scopes.** The ordinary positive conditional covariance is real, but the same innovation is exactly null in the actual reflection Hilbert space. Neither nonzero nor zero Schur residual has been proved.

## 1. Object, sources and adoption

The native-reflection investigator's frozen candidate has 14,840 bytes and 276 lines, SHA-256 **532f7a4c64de58d45ac77a1cc4666764d36f78f115f7a33866a8bc184e8ec6e6**, Git blob **35e3a74a2f4e53b1c2992b9106f2c438627f383c**. Its scratch origin is audit-native/schur-probe/local-innovation-schur-gap.md. This review is by a different investigator. The published paper is [local-innovation-schur-gap.md](local-innovation-schur-gap.md).

Adoption changes the scratch-status opening and the dependency-location prose, adds the published GR link, and clarifies that the three seed definitions come from GR/SP, whereas ES supplies the native-space convention. It does not change SP1–SP18 or their proofs. Those integration edits belong to the root.

The directly relevant fixed sources are:

| Source | Commit | Git blob | Review boundary |
|---|---|---|---|
| Peer 3.3.4 [contact-law-control.md](https://github.com/TheorySwampland/ising-model/blob/51ea0d8c3636658305fb05c16408190c48a5e922/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-law-control.md) | 51ea0d8c3636658305fb05c16408190c48a5e922 | ec5d3a76d16888a135f585f53540df350906e17b | SP author read all 517 lines. Root directly reread CL9–CL20 and the complete CL33–CL35 section, and read the complete separate 440-line non-author source audit of AT/PB/CL. |
| Peer [review-contact-law-control.md](https://github.com/TheorySwampland/ising-model/blob/51ea0d8c3636658305fb05c16408190c48a5e922/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-contact-law-control.md) | same 51 pin | 7501820d5ef98b3403c8013460d95665e2ae3671 | SP author and the separate source auditor read all 215 lines; root does not claim another fresh full read. The local proof below is directly checked. |
| Own [actual-bond-gram-residual.md](actual-bond-gram-residual.md) | published at 034ce36d67131b45cf5e7a38ae7e2df74ee69a1e | c19dbeb9d759d1eb007aa6401fc171737e419b4a | Root fully reviewed GR1–GR26. SP used its mathematically identical frozen predecessor, blob f533bea290cec85c8cbdecc41d42562e21f34a0a. |
| Own [even-sector-spectral-certificate.md](even-sector-spectral-certificate.md) | c3f887a7934a827d2c85c051f08d11357a605a7a | ca8a8764cc94f48bd1d0d29e3d53e33605649809 | The previously reviewed actual complete-cylinder native space, positive transfer and tangential translations are retained. |

The CL main's SHA-256 is **091179e862748e08f901ba44cdd29649f6be82ba8b863106d17cf652f1304e7c**; its review's SHA-256 is **e769421e0680675d8e3498926ee25dd0a316bd7af7ca8cdee6887870dd8ac5b6**. The local source bytes and candidate were checked against these identities before adoption. The author also read the peer batch-source manifest, but that does not constitute reading every work listed in it.

CL's all-real-scale white-noise law, self-averaging coefficient, joint magnetic independence and residual uniform-integrability interface are attributed background. The SP theorem does not require them. The only new source mechanism it needs is finite-set DLR conditional centering and the ensuing exact null identity for separated native cylinders.

## 2. The one-step shift is necessary for the stated algebra

All vectors use the actual critical nearest-neighbor free state and the same reflection \(\theta(t,z)=(-t,z)\). The positive cylinder algebra has every primitive endpoint at \(t\ge1\). The seed at time one is first translated to \(o=(2,0,0)\). The normal edge then ends at time three.

The six-point set consists of the center, its four tangential nearest neighbors and its positive normal neighbor. It contains all five physical seed edges. Every nearest outside neighbor of this set still has time at least one. Therefore both the seed and its finite-set conditional mean are bounded local functions in the permitted positive algebra.

This support check is substantive. Conditioning the unshifted time-one six-point seed would generally produce a mean depending on time-zero spins. The paper instead works with \(Tv\) and retains that factor in every later spectral identity; it does not silently enlarge the algebra.

The conditional mean depends only on the finite nearest boundary of the conditioning set, by the explicit finite DLR kernel. It is not an arbitrary nonlocal conditional function of the infinite exterior. No infinite-half-space conditional-independence assertion enters.

## 3. The full ordinary covariance lower bound

For a complex linear combination \(F=aq'+bs'+cb_0'\), the five distinct edge coefficients are \((a+b)/2\) twice, \((b-a)/2\) twice, and \(c\). Their squares sum exactly to
\[
2|(a+b)/2|^2+2|(b-a)/2|^2+|c|^2
=|a|^2+|b|^2+|c|^2.
\]
The parallelogram identity verifies this also for complex coefficients. Although these edges share a spin, their five Walsh monomials are distinct and orthogonal under the uniform measure on the six spins. Centering the original bonds only adds a constant and hence does not affect the variance calculation.

There are five internal edges and 31 distinct Hamiltonian edges touching the six-point set. The conservative degree bound of 36 used in the manuscript is therefore valid. At every fixed exterior configuration, the conditional Hamiltonian has absolute value at most \(36\beta_c\). Its normalized density relative to the uniform 64-state measure is at least
\(\eta=e^{-72\beta_c}\).
Taking the infimum over the best complex constant before comparing the two measures proves
\[
E[|F-E(F\mid\mathcal F)|^2\mid\mathcal F]
\ge\eta(|a|^2+|b|^2+|c|^2).
\]
This is the claimed entire \(3\times3\) conditional matrix bound, rather than three separate diagonal lower bounds. In particular it controls signed combinations. The exterior fields may have mixed signs; the proof only uses their finite bound.

The local means and innovations are bounded and centered. Their even spin-flip parity follows by flipping the internal variables in the zero-field conditional kernel while simultaneously flipping its exterior argument. Standard conditional orthogonality gives the ordinary covariance decomposition
\[
\Gamma^{\rm ord}(v')=\Gamma^{\rm ord}(m)+E\Gamma^\xi,
\qquad E\Gamma^\xi\succeq\eta I_3.
\]
No auxiliary randomness or comparison-model law has been introduced.

## 4. The same innovation has zero actual OS vector

For each component, \(E[\xi_i\mid\mathcal F]=0\), so \(E[H\xi_i]=0\) for every integrable exterior-measurable \(H\). If \(A\) is any positive cylinder, \(\theta\overline A\) depends only on spins at times at most minus one. It is exterior-measurable for the six-point set. Consequently
\[
\langle A,\xi_i\rangle_\theta=0
\]
for every such cylinder. The innovation itself belongs to this algebra, so taking \(A=\xi_i\) gives its zero OS norm. The null quotient and continuity give
\[
[\xi_i]_\theta=0,\qquad [m_i]_\theta=[v_i']_\theta=T[v_i]_\theta.
\]
This conclusion is stronger than one selected zero two-point pairing, but only in the reflection form. It does not say that \(\xi_i\) is the zero ordinary random variable; the preceding positive covariance proves the contrary.

Every nonnegative normal translate and every tangential translate preserves the null vector. Thus all joint spectral pairings of the three innovations vanish. For the three local means, in the same joint functional calculus,
\[
M^m_{ij}(A)=\langle Tv_i,\mathsf E(A)Tv_j\rangle_\theta
=\int_A\lambda^2\,dM_{ij}.
\]
This establishes \(dM^m=\lambda^2dM\). The finite conditioning set need not commute with all translations as an operation on random variables: the resulting equality of vectors in this one Hilbert space is already sufficient.

Using a common dominating measure, the Schur density of \(\lambda^2 M\) is \(\lambda^2(d-c^*D^\dagger c)\). At positive \(\lambda\), this is the scaling rule for the Moore–Penrose inverse; at \(\lambda=0\), the entire matrix is zero. Hence
\[
d\mu_*^m=\lambda^2d\mu_*.
\]
On a window contained in \(\lambda\ge1/2\), the two residual masses are comparable within factors one and four. Neither one has acquired a positive lower bound. Adding the ordinary \(\eta I_3\) to this identity would mix two different Gram forms and is invalid: its innovation has just been shown to have zero reflection spectrum.

## 5. Spectral regression equals the auxiliary closed-space distance

The space generated by \(T^nU_zs,T^nU_zb_0\), \(n\ge0\), is invariant under \(T\) and under every \(U_z,U_z^*\). Since \(T\) is bounded self-adjoint, invariance of the closed space also implies invariance of its orthogonal complement. The space is therefore jointly reducing. Its orthogonal projection \(\Pi_{\rm aux}\) commutes with the joint spectral projections.

The singular Schur formula really equals this projection residual; it is not merely a pointwise lower bound. To check the upper approximation, take
\[
f_\varepsilon=(D+\varepsilon I)^{-1}c.
\]
The density matrix has trace one almost everywhere, so \(f_\varepsilon\) is bounded measurable at every positive \(\varepsilon\). On an eigenvalue \(t>0\) of \(D\), the regression error in excess of the Schur minimum is
\[
\frac{\varepsilon^2|c_t|^2}{t(t+\varepsilon)^2}.
\]
It tends to zero and is bounded by \(|c_t|^2/t\). The latter sums to at most \(d\), which is integrable against the finite trace measure. On the kernel, \(c_t=0\). Dominated convergence therefore makes the regularized regression attain the Schur infimum in norm, including after any Borel spectral cutoff.

The finite polynomials in the real coordinate \(\lambda\) and tangential Laurent monomials contain constants, separate points of the compact spectral domain and are closed under conjugation. Only nonnegative powers of \(\lambda\) occur. Stone–Weierstrass, followed by density of continuous functions in \(L^2\) of the finite trace measure, approximates each bounded measurable regression coefficient. Since the matrix density has operator norm at most one, this coefficient approximation implies the required actual vector-norm approximation.

Together with GR's lower bound this proves
\[
\mu_*(A)=\|\mathsf E(A)(I-\Pi_{\rm aux})q\|_\theta^2
=\inf_{P_1,P_2}
\|\mathsf E(A)(q-P_1(T,U)s-P_2(T,U)b_0)\|_\theta^2.
\]
The joint reducing property identifies the same orthogonal residual for every window. No inverse transfer \(T^{-1}\) is used. The coefficients and supports of these approximating polynomials are unrestricted, so this density result does not supply the finite physical \(\ell^1\) budget demanded in GR or ES.

## 6. The remaining quantitative input and verdict

On \(d>0\), let \(\mathfrak a=c^*D^\dagger c/d\in[0,1]\). Then exactly
\[
d\mu_*=(1-\mathfrak a)\,d\mu_q.
\]
A relative window lower bound \(\mu_*(W)\ge\delta\mu_q(W)\) is equivalent to the corresponding upper bound on \(\int_W\mathfrak a\,d\mu_q\). To obtain positive mass, one also needs \(\mu_q(W)>0\). The same identity holds with the inverse-fourth-power weight for GR's primitive windows. These are statements about the actual long-range spectral regression, not about the ordinary covariance of a fixed list of local variables.

**PASS for SP1–SP18.** The useful new statement is the explicit six-point, three-channel computation of a uniformly positive ordinary innovation with an exactly zero OS spectrum, together with the exact closed-space interpretation of the residual.

The scope exclusions are necessary:

- This does not prove that the Schur residual vanishes, that it is nonzero, or that any critical window has positive seed mass.
- The result rules out transferring this constructed local innovation term into the OS spectrum. It does not rule out all future uses of DLR or finite energy together with new long-range estimates.
- The means and innovations generally contain other local spin products. They have not been represented as pure linear nearest-neighbor bond sources, and no pure-bond nonzero null vector is asserted.
- Ordinary square covariance, finite tilts, higher response, the raw reflection norm and a continuum stress field have not been identified with one another.
- Neither the finite-source approximation premise nor F, the actual fourth amplitude, SG4b or complete SCT has been solved.

No numerical checker was run. The exact five-edge coefficient identity, conditional-density estimate, conditional orthogonality, positive functional calculus and finite-measure approximation completely verify the stated deductions; a finite numerical spectrum would not provide the missing critical long-range estimate.
