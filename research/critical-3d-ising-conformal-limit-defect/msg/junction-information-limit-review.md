# Independent junction information review

Research date: 2026-10-08. Reviewed the actual saved [source theorem](junction-information-limit.md), equations (1)–(18), and reconstructed every new deduction. Result: approved without mathematical correction. The review checked the interfaces of the accepted relocation, profile, pressure, signed covariance, canonical stability, and third-row results; their earlier proofs were not rerun.

## Actual likelihood and reflection

The accepted finite-relocation identity in [junction-ward-response.md](../work/junction-ward-response.md), equation (7), gives the complete-configuration density \(dQ_h/dP=e^{-2\beta S_h}\) with normalizer exactly one. The changed block is finite for each \(h\), so both the density and inverse density are bounded. This proves the equivalence asserted in (1).

The half-density tilt changes the block seam from \(+\beta\) to zero, preserving all other couplings. Canonical uniqueness identifies its normalized law with the stated actual coupling field. The transverse compensated reflection exchanges \(\kappa_-\) with \(\kappa_+\), fixes the zero seam, and changes the sign of \(X_j\). Composing it with \(j\mapsto h+1-j\) exchanges the two complete junction fields and fixes the midpoint block field. This verifies all of (2)–(3), including the exact mean zero and \(Z_h(\alpha)=Z_h(1-\alpha)\).

Every displayed information quantity is an integral of a function of the finite likelihood ratio. Since that ratio is \(S_h\)-measurable, restricting to \(S_h\), its containing finite energy block, or the complete selected energy column preserves these quantities exactly. This assertion is not extended to an arbitrary spin observation.

## Entropy and pressure

Equation (4) follows with the displayed signs:

\[
D(P\Vert Q_h)=2\beta\sum_{n=1}^h m_n,
\qquad
D(Q_h\Vert P)=-2\beta\sum_{j=1}^h m_{j-h}
=2\beta\sum_{n=1}^h m_n.
\]

The accepted profile tail \(a-m_n=s\sum_{j\ge n}K_j\), with nonnegative \(K_j\), gives the exact weighted correction by Tonelli. Its bound is

\[
2\beta s\sum_{j\ge1}\min(j,h)K_j
\le4\beta sK_{\rm IR}^2
\left(\sum_{j=1}^h\frac1j+h\sum_{j>h}\frac1{j^2}\right)
\le4\beta sK_{\rm IR}^2(H_h^{\rm harm}+1).
\]

This checks (5) and the directed linear entropy rate.

For the stationary block source in (6), the packet increment has magnitude \(2\beta\alpha\). Its comparison kernel is at most \(8\beta^2\alpha^2K_{\rm IR}^2/r^2\), so the accepted exact packet error \(Q_h=\sum_{r\ge1}\min(h,r)A(r)\) gives the stated \(\alpha^2\) term. Its bulk pressure is \(p(1-\alpha)-p(1)=p(1-\alpha)\). Equivalently, the compensated plateau symmetry identifies the stationary \(\mu_1\) insertion with the \(\mu_0\) insertion of opposite spin-product sign, whose pressure is \(p(\alpha)=p(1-\alpha)\).

The comparison with the actual junction changes a finite left block by \(-2\beta\) and the disjoint central block by \(-2\beta\alpha\). The product of increment magnitudes is \(4\beta^2\alpha\); the signed covariance comparison contributes \(2K_{\rm IR}^2/(i-j)^2\). Thus its constant is exactly \(8\beta^2\alpha K_{\rm IR}^2\). The left-central sum is bounded by the same \(H_h^{\rm harm}+1\). For fixed \(h\), local stability and boundedness of the central insertion permit the left-block exhaustion. Every intervening coupling stays between \(-\beta\) and \(+\beta\). This proves the full coefficient \(8\beta^2K_{\rm IR}^2(\alpha+\alpha^2)\) in (6).

At \(\alpha=1/2\), \(8(\alpha+\alpha^2)=6\), verifying (7). The strict lower bound (8) matches the accepted compatible-line pressure result with \(\sqrt{1+2c_1}\) and the displayed \(c_1\).

For \(0<\alpha<1\), the two Rényi logarithmic moments are \(Z_h(\alpha)\) and \(Z_h(1-\alpha)\), respectively. Dividing their common logarithm by \(\alpha-1\) gives (9) with the correct sign and normalization. The result retains its stated fractional range. The finite log moment is convex and reflection symmetric, so its Chernoff minimum is attained at one half. No outward physical coupling is needed.

## Midpoint variance and central limit

The homogeneous midpoint mean is zero, so its diagonal covariance is one. Positive longitudinal transfer gives nonnegative nonzero-lag covariances, and the accepted signed energy bound gives the summable \(2K_{\rm IR}^2/r^2\) majorant. Thus the bounds following (10) are correct, including \(\chi_{\rm mid}\ge1\).

For (11), translating a block anchor that recedes from both endpoints gives local coupling convergence to the homogeneous midpoint field. Canonical uniqueness identifies the local law. Uniformity once both boundary distances are large follows by a contradiction sequence and the same local stability statement. This includes the diagonal covariance, whose block average tends to one. At fixed offset, boundary anchors have vanishing relative count. The absolute inverse-square covariance bound controls all remaining offsets uniformly. These steps establish the claimed variance density in the nonstationary laws \(\nu_h\).

The tilt \(e^{uS_h}\) changes zero block seam couplings to \(u\), so every \(|u|\le\beta\) remains admissible. The accepted anchored third-row sum gives

\[
\left|\frac{d^3}{du^3}\log\nu_h(e^{uS_h})\right|
\le\sum_{i=1}^h\sum_{j,k=1}^h
|\operatorname{cum}_u(X_i,X_j,X_k)|\le C_3h.
\]

Taylor's theorem at \(u=t/\sqrt h\), exact centering, and (11) prove (12). For each fixed real \(t\), this tilt is admissible for all sufficiently large \(h\). The variance majorant gives tightness, and the corresponding bounded moments at \(2t\) give uniform integrability of \(e^{tS_h/\sqrt h}\). Hence every subsequential limit has the indicated Gaussian moment generating function. This validates the central limit and characteristic-function convergence without an unproved complex-source estimate or a stationary approximation to the entire block law.

## Fourier damping and local limit

On either parity class of rows, the chosen left endpoints are pairwise nonadjacent nearest-neighbor lattice sites. Choosing the larger class supplies at least \(h/2\) sites. Conditioning on every other physical spin makes these selected spins independent by the ordinary finite-set DLR kernel. Each enters exactly one bond variable \(X_j\), whose other endpoint is conditioned. Every remaining summand in \(S_h\) is fixed.

Their conditional fields have absolute value at most \(6\beta\). Therefore each conditional characteristic factor has modulus

\[
\sqrt{1-(1-m^2)\sin^2t}
\le\exp\!\left[-\tfrac12\operatorname{sech}^2(6\beta)\sin^2t\right].
\]

Multiplication and expectation give (13) with exactly \(c_0=\operatorname{sech}^2(6\beta)/4\). The zero seam would allow a smaller field bound, but the stated bound is valid. No independence of the energy rows or infinite boundary factorization is used.

For \(m\equiv h\pmod2\), the Fourier inversion integrand is \(\pi\)-periodic. Thus inversion has coefficient \(1/\pi\) over \([-\pi/2,\pi/2]\), and after scaling its interval is \([-\pi\sqrt h/2,\pi\sqrt h/2]\). This checks the span-two normalization. On that interval the damping is bounded by the integrable function \(e^{-4c_0t^2/\pi^2}\). Pointwise characteristic convergence and dominated convergence give convergence of the extended kernels in \(L^1(\mathbb R)\). Multiplication by the Fourier phase has modulus one uniformly over every lattice point, which proves the supremum statement (14). The Gaussian Fourier integral contributes exactly \(2/\sqrt{2\pi\chi_{\rm mid}}\). In particular the uniform \(O(h^{-1/2})\) point-probability estimate is justified.

## Overlap and rate

The normalized square-root law has density \(d\nu_h=A_h^{-1}\sqrt{dP\,dQ_h}\). Dividing the common mass by this density gives \(e^{-|L_h|/2}=e^{-\beta|S_h|}\), proving (15) with the stated total-variation convention.

The two exact lattice sums in (16) are

\[
1+2\sum_{r\ge1}e^{-2\beta r}=\coth\beta,
\qquad
2\sum_{r\ge0}e^{-\beta(2r+1)}=\operatorname{csch}\beta.
\]

The uniform local-limit error times either summable weight sequence tends to zero. The Gaussian factors in the main term tend to one at each fixed lattice point and are bounded by one. Applying dominated convergence separately on the two parity subsequences proves (17), including the factor two and its relative \(1+o(1)\) form. Both parity constants are strictly positive, so combining the subsequences is legitimate.

Finally \(\log A_h=-\tau h+O(\log h)\), while (17) contributes only \(-\tfrac12\log h+O(1)+o(1)\) to the logarithm of the common mass. This gives (18), the same exponential Chernoff rate, and the equal-prior testing error factor one half.

The prefactor is correctly stated relative to the exact \(A_h\). The proof does not replace \(A_h\) by a constant multiple of \(e^{-\tau h}\), and it leaves its possible polynomial boundary correction intact.

## Scope verdict

All new equations (1)–(18) and their stated consequences pass. The theorem concerns complete-law discrimination between two finite junction relocations and a Gaussian local limit in their actual Hellinger midpoint law. Its sufficient-statistic and canonical-limit claims are supported. It makes no additional claim about the native vector tail, a complete-plane overlap, an infinite-width Perron vector, a continuum displacement field, or a non-Gaussian bulk limit. No mathematical correction or extra hypothesis is required.

## Canonical promotion review

Read the complete actual [canonical theorem](../work/junction-information-limit.md) and compared it with the reviewed source. Approved without correction. The mathematical text of all eighteen equations and proofs is unchanged; the diff consists of five destination-relative dependency links and the final provenance paragraph. The revised links target the accepted junction, pressure, periodic packet, strict contraction, and third-row inputs. The completed source-review footer and canonical provenance correctly describe the review.

Also read the appended pointer in [junction-ward-response.md](../work/junction-ward-response.md). It accurately states the two directed entropy rates, affinity pressure, actual midpoint local limit, and parity-dependent overlap factor relative to the exact affinity. Its explicit logarithmic boundary-correction and native-vector scope qualifications are retained. This was a promotion and pointer check of the saved files, not a repeated eighteen-equation proof audit. No navigation file or commit was changed.
