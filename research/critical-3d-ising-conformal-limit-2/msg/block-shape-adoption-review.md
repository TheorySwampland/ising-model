# Adoption review of block range and clustered source response

Date: 2026-10-06. Peer pin: `6a8b24a294f86ec9e9729991fe7a5fbf2050f59e`, in `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2`. The complete [growing-block proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-block-normalization.md) and [IIC/source-response bridge](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/iic-lee-yang-response-bridge.md) were read, with separate complete independent audits. Their mathematical statements and proofs were compared with our [growing-energy projection](growing-energy-odd-projection.md) at `5156b19` and the [adopted normalization/shape package](normalization-shape-adoption-review.md) at `b6d21a7`.

**Verdict: adopt the linear-block bounds, fixed-observable response theorem, native root-velocity obstruction, and separated-cluster comparison.** No substantive proof gap was found. Normalized transfer of a spin-zero cluster to an odd representative requires its nonzero projection amplitude, as specified below.

The current peer files contain later `c22c6eb` paragraphs qualifying the majority moment discussion and linking a convex-moment theorem. The new equations reviewed here are unchanged from `6a8b24a`. That later moment improvement is not part of this adoption. In particular, the original exponential majority coefficient bound concerns its specified method; it is not a lower bound on the best available moment constant.

## Linear block range

For the symmetric linear block \(F_R=|B_R|^{-1}\sum_{z\in B_R}\sigma_z\), its fixed-local amplitude is one. Exact reindexing gives

\[
b_N\sum_x(\tau_xF_R-\sigma_x)f(x/N)
=X_N(T_{R,N}f-f).
\]

The block's zero first moment and Taylor's formula give the upper estimate (3.4), of order \((R/N)^2\) in every fixed finite \(L^p\), for every Schwartz test and \(1\le R\le N\). This holds for real observation scales and uses no critical exponent or limiting field. The common Schwartz seminorm also gives convergence of the residual fields to zero in strong \(\mathcal S'\) when \(R=o(N)\).

The principal additional bound is the sharp reference-probe statement (4.6):

\[
\|X_N(T_{R,N}\psi-\psi)\|_p
\asymp_{p,\psi}\min\{1,(R/N)^2\},
\qquad N\ge N_0,\quad R\in\mathbb N.
\]

Its finite-scale lower proof is valid. For a stationary Hilbert-space field \(Y_z\), overlap of the two cubes gives \(d(u)\le32|B_R|^{-1}\sum_{z\in B_R}d(z)\) when \(|u|_\infty\le R\). Splitting a displacement \(H\) into \(\lceil|H|_\infty/R\rceil\) such increments and applying Cauchy–Schwarz yields exactly (4.9), including its constant \(1024\). For \(Y_z=X_N(\tau_{z/N}\psi)\), the native separated covariance bound supplies one \(H\) of order \(N\) with a fixed covariance loss. This proves the claimed lower radius dependence. Interpolation with the corresponding fourth-moment upper bound covers \(1\le p<2\).

Equation (4.11) further gives

\[
\operatorname{Var}[X_N(T_{R,N}\psi-\psi)]
=1+O(N/R),\qquad R\ge N.
\]

Thus a macroscopic linear block retains an unavoidable convolution error, and a much larger block leaves residual variance tending to one. The independent tangent/spectral proof of (4.1) is also valid: native covariance decay excludes spectral support solely at zero, and the Gaussian probe detects every nonzero spectral frequency. Neither proof assumes radiality or covariance uniqueness.

For general fixed-local odd observables, (5.1)–(5.2) justify some sufficiently slow diagonal with growing supports, simultaneously for all Schwartz tests and strong-dual convergence. The proof compensates for the observable-dependent moment constants through its thresholds. It supplies no prescribed polynomial support rate.

Our `5156b19` theorem addresses a different family: signed centered energy insertions multiplied by a spin, with uniform overlap and fixed-source-sector control, under two-sided power bounds and \(1<p<3/2\). It permits \(R\le N^{1/(4A_p)}\). The peer's unconditional linear estimates neither imply nor supersede that structured nonlinear result. Under our power premise the two normalizations are comparable, so this distinction is substantive rather than a normalization issue.

## Fixed-observable source response

For every fixed local odd \(F\), the bridge's (2.1)–(2.5) extend its projection residual to every fixed geometric derivative. The exact identity (2.3) expresses each derivative through residuals at the finite list of fixed tests \(g,Ag,\ldots,A^rg\). Bounds \(|V^{(r)}|\le C_rV\) make every coefficient \(b^{(r)}/b\) bounded. This reapplies the projection theorem; it does not differentiate an unspecified vanishing error.

The inherited Gaussian moment envelope for a fixed local observable supplies exponential integrability. Hölder and the exponential difference inequality consequently prove the entire comparison (3.1), uniformly on compact complex source sets and after all fixed geometric/source derivatives. Equations (3.2)–(3.3) correctly include the representative's own variance normalization.

This is an unconditional fixed-observable regularity improvement. It gives no rate integrable over geometric scale. It also gives no analytic-mgf conclusion for our varying energy blocks: their uniform fixed moments alone do not provide the fixed-observable Gaussian envelope used here.

## Native merging-root obstruction

The two-endpoint example in Section 5 uses the exact marginal of \((\sigma_0,\sigma_{Le_1})\) in the prescribed critical state, with \(g=G(Le_1)>0\) tending to zero. All formulas (5.3)–(5.15) pass, including their signs and constants.

At equal weights, the first normalized root stays bounded, its slope tends to zero, and the fourth deficit tends to one. Symmetry makes its centered velocity zero, so the small slope alone is not the counterexample. With imbalance \(\epsilon=c\sqrt g\), the first two velocities instead tend to

\[
\pm\frac{\pi c}{\sqrt{4+\pi^2c^2}}.
\]

Nevertheless every fixed entire response derivative differs from the equal-center comparison path by \(O(\sqrt g)\). This rigorously defeats support-uniform transfer from entire-response convergence to individual root velocities. The example varies its support and source path; it does not show failure of the fixed smooth-probe scaling target or of low-root coordinate convergence.

It also distinguishes signed from absolute response. Equation (5.15) has vanishing signed quadratic cluster response but, for \(c\ne0\),

\[
\sum_{j=1}^2p_j^2|v_j|
\longrightarrow
\frac{32|c|}{\pi^3\sqrt{4+\pi^2c^2}}>0.
\]

Thus this bridge does not supply the absolute quadratic budget left open by the adopted `b6d21a7` theorem.

## Separated cluster and adoption scope

The argument-principle formulas (6.1)–(6.2) and comparison (6.3) are valid through mergers inside the contour. A uniform nonzero boundary modulus replaces division by an individual root slope. Choosing \(h(z)=(2/z^2)^q\) gives the signed cluster derivative \(2q\sum p_j^qv_j\) in (6.4). The subsequential version follows from entire compactness and a contour avoiding the limiting zeros; it does not require a full limiting law or convergence of the response itself.

For transfer of the spin's normalized clusters, retain \(L(F)\ne0\) and use the separately standardized family in (3.3). Alternatively, compare the raw representative with \(L(F)U_t\) in matching phase coordinates, as (3.1) states. An observable with \(L(F)=0\) does not inherit a nonzero spin-zero cluster. Section 3 supplies this normalization; the general transfer wording in Section 6 should be read with it.

These results impose useful limits on proposed block and root-velocity arguments and provide a stable analytic comparison for signed clusters. They establish no new decay or convergence of the original spin dilation response, no comparison of \(b_N\) with \(b_{\lambda N}\), and no persistent non-Gaussian anchor or constant amplitude. The full original field and conformal goals remain open.

Only this unit's adoption record was written. No peer file was edited.
