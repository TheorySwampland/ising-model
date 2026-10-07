# Planar area review

Date: 2026-10-08. Reviewed the complete [written planar-area proof](../work/planar-area-bound.md), including its interpolation, gauge cancellation, geometric collar, van Hove extension, and separation from the missing perimeter upper bound. The [common-mixture and stability theorem](../work/thermodynamic-limit.md), already independently reviewed in this unit, is the mathematical input. This audit checks its use here rather than repeating its proof or the earlier numerical enumeration. A second read-only skeptic check reached the same verdict.

## Verdict

The bound is valid with the constants stated in the working note:

\[
0\le F(S)
\le2\beta_c\sum_{p\in S}
\min\{1,2m_c(d_S(p)-1)\}.
\]

In particular,

\[
F(S_N)\le4\beta_cN^2m_c(r)+8\beta_cNr
\qquad(0\le r<N/2,\ r\in\mathbb Z),
\]

and \(F(S_N)/N^2\to0\). No hidden sign inequality, surface-tension limit, or interchange of a growing-patch limit with a derivative is needed.

## Interpolation check

For each fixed finite patch, let \(Q_S=\sum_{e\in E_S}\sigma_e\). The density \(\exp(-2s\beta_cQ_S)\) is strictly positive and bounded, uniformly for \(s\in[0,1]\) at that fixed patch. Tilting the critical free state changes exactly the couplings in \(E_S\), including their contribution to the conditional kernel whenever an altered edge crosses the boundary of a test region. The resulting law is therefore Gibbs for \(\kappa^S(s)\). Uniqueness for \(|\kappa|\le\beta_c\) identifies it with the state used in the proof.

The bounded local tilt is differentiable directly, so

\[
\frac{d}{ds}\log R_s(S)=-2\beta_c\mu_s(Q_S).
\]

Integrating first at fixed \(S\) gives the response identity and its paired form. There is no need to differentiate an infinite-volume pressure. Equivalently, local convergence at each \(s\) and the bound \(|u_p(s)|\le1\) justify passage of the finite-box response identity by bounded convergence. Its finite-volume partition ratio converges to the local insertion expectation, which remains at least \(\exp(-2\beta_c|S|)>0\) for every fixed patch.

## Gauge check

The halfspace gauge is a coordinatewise bijection of spin configurations. Applying it to each finite DLR kernel changes \(\kappa_{xy}\) to \(g_xg_y\kappa_{xy}\); infinite support of \(g\) causes no problem. No infinite product of densities or normalization constant is introduced.

On a patch bond, the coupling of \(\mu_{1-s}\) is \(-\beta_c(1-2s)\), and the gauge changes it to \(+\beta_c(1-2s)\). On a cut-plane bond outside the patch, the gauge changes \(+\beta_c\) to \(-\beta_c\). All other bonds are unchanged. Thus the two compared models disagree exactly on the claimed exterior cut-plane bonds.

The bond observable itself changes sign under this gauge. Consequently

\[
u_p(s)+u_p(1-s)
=\mu_s(\sigma_{e_p})-\widetilde\mu_s(\sigma_{e_p}).
\]

This is the required cancellation; neither summand is assumed nonnegative.

## Distance and constant check

Use the lattice \(\ell^1\) ball, as in the thermodynamic-limit note. If \(q\notin S\), either endpoint of the exterior cut bond \(e_q\) is at distance at least

\[
d_S(p)=\operatorname{dist}_{\ell^1}(p,\mathbb Z^2\setminus S)
\]

from the endpoint set \(A_p\). Therefore \(r\le d_S(p)-1\) ensures that no changed bond has an endpoint in \(U=B_r(A_p)\). Agreement on every bond incident to \(U\), including the crossing bonds, is exactly the condition needed for identical conditional kernels. Agreement only on internal bonds would not have sufficed, but the stated geometry supplies the stronger condition.

Because \(B_r(a)\subset U\) for each of the two endpoints \(a\), ferromagnetic domain monotonicity gives

\[
q_U(A_p)\le\sum_{a\in A_p}m_U^+(a)\le2m_c(r).
\]

The common-mixture argument applies after averaging these same kernels against different exterior laws, even though the exterior coupling difference has infinite support. With total variation defined as a supremum over events, the observable's oscillation is two. Hence

\[
|u_p(s)+u_p(1-s)|
\le\min\{2,4m_c(r)\}.
\]

The paired integral has length \(1/2\), while the response prefactor is \(2\beta_c\). This gives \(2\beta_c\min\{1,2m_c(r)\}\) per patch bond, with no missing factor of two.

For the square and \(r<N/2\), the set \(d_{S_N}(p)\ge r+1\) has exactly \((N-2r)^2\) sites. Thus the slightly stronger separated estimate is

\[
F(S_N)\le
4\beta_c(N-2r)^2m_c(r)
+2\beta_c\big[N^2-(N-2r)^2\big],
\]

which implies the displayed \(8\beta_cNr\) collar term. In an infinite-volume comparison no extra collar is needed in the depth condition \(r<d_S(p)\). To apply the same conditional-kernel argument inside a finite ambient box, \(U\cup\partial U\) must lie in that box, exactly as the working note requires.

## Limit and scope check

The proof bounds the absolute value of each paired integrand, so it gives a genuine upper bound. The independent FK fact \(0<R(S)\le1\) supplies only the lower bound \(F(S)\ge0\); it is not being used to infer an upper bound.

For the square, fixing \(r\), taking \(N\to\infty\), and then taking \(r\to\infty\) yields zero area density from \(m_c(r)\to0\). Alternatively, \(r=\lfloor\sqrt N\rfloor\) gives a single explicit admissible choice for sufficiently large \(N\). The van Hove extension uses the same division into a fixed-depth collar and its interior and is valid under the stated collar-fraction hypothesis. Rectangles require both side lengths to diverge; a fixed-width strip is correctly excluded.

The square patch has \(4N\) frustrated primal plaquettes, so the independently proved cycle bound gives the stated positive lower bound \(N\kappa(\beta_c)\). This is compatible with \(o(N^2)\). The latter does not prove \(O(N)\), a perimeter coefficient, a local counterterm classification, or a finite shape-dependent remainder; a modulus such as \(m_c(r)\) without a rate cannot supply those conclusions.

The ambient free-box limit precedes patch growth in the primary statement. Critical uniqueness, the common-mixture estimate, and the fact that the interpolation stays inside \([-\beta_c,\beta_c]\) are essential inputs. The surface-tension references in the source-boundary paragraph are contextual and are not premises of this proof; this audit has not repeated their literature verification. No new numerical check was necessary.
