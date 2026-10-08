# Local cylinder affinity review

Research date: 2026-10-08. **Verdict: PASS.** The complete actual file [cylinder-local-affinity.md](cylinder-local-affinity.md), equations (1)–(22), was read and checked. No mathematical correction is required.

## Affinity calculation

The exact segment product uses the bond-centered matrices \(S_i\). Dividing \(H_N\) by \((\Lambda_1/\Lambda_0)^N\) produces a probability moment sequence with limiting atom \(\langle\chi_0,\chi_1\rangle^2\). The endpoint second difference cancels the unequal pressure term exactly.

The two changed endpoint slices are at distance \(k+1\). Applying the established signed energy product comparison gives two crossing propagator products for each pair of transverse source edges, so the coefficient is exactly bounded by \(2(\sum_e|\delta_e|)^2g_W(k+1)^2\). All interpolated couplings remain in the admitted interval. The nonnegative sign of the endpoint second difference comes from its positive transfer moment representation, independently of the interpolation covariance sign.

The weighted logarithmic telescope then gives \(-2\log a_\chi\le2b^2M_W\). This proves the stated bond-centered affinity bound without requiring equal pressures or reflection symmetry. The retained cylinder prefactor and weighted moment are already established dependencies; no old proof or numerical scan was rerun.

Both physical bridge identities were checked directly from the left Perron equation for \(T_0\) and the right Perron equation for \(T_1\). Their pressure factors are respectively \(e^{-p/2}\) and \(e^{p/2}\). Adding after moving those factors gives

\[
a_\chi\cosh(p/2)
=\langle\psi_0,\cosh(V/2)\psi_1\rangle.
\]

Positivity of the coordinates and \(|V|\le b\) give the claimed general lower bound. For one bond, the hyperbolic cosine is constant on every spin configuration, so the one-bond bridge is an exact identity. The full sign-flip specialization, including the \(\operatorname{sech}\beta\) factor for physical slice affinity, is correct. Polynomial dependence on transverse area has the stated uniform meaning for a fixed-size local change; the general formula retains its explicit dependence on \(b\).

## Product and boundary calculation

The physical sign-field construction keeps all accumulated dual chains. In particular, returning to the same transverse position is not silently identified with returning to the same sign field. Retraced walks give the required closing property. The actual sharp longitudinal product is the displayed product of the \(S_i\); the note correctly distinguishes it from direct multiplication of physical \(T_i\) matrices at transitions.

The spectral root argument applies to arbitrary full-slice eigenfunctions at each fixed width. Taking the even correlation separation removes any sign concern, and taking roots eliminates the finite Walsh prefactor. Isospectrality then transfers the operator estimate to \(S_i\).

There are at most \(2A\) transverse bonds. Positivity of \(B_W^{1/2}\) makes the diagonal bounds on \(D_i\) into the asserted entrywise bounds on \(S_i\). Its entries lie between \(e^{-3\beta A}\) and \(e^{3\beta A}\), which imply the coordinate ratio and the lower bound \(\min\chi_i\ge e^{-6\beta A}2^{-A/2}\). Squaring this minimum accounts for the constant \(c_\beta=12\beta+\log2\) in the entrywise relative error.

All other factors and both boundary vectors are nonnegative, so successive multiplication preserves the two entrywise inequalities. The projector product gives precisely the listed adjacent overlap factors and the two exterior factors. The logarithmic error is at most twice the sum of the individual relative errors when each is at most one half. The dwell condition makes their sum at most half the requested error, proving the stated \(O(A^2+A\log(m/\varepsilon))\) arbitrary-boundary scale.

## Scope

The conclusion concerns a fixed free transverse cylinder with explicit plateau pressure subtraction. The exact arbitrary-boundary estimate and its longer settling scale are compatible with the sharper Perron-endpoint gluing theorem in [cylinder-signed-gap-gluing.md](cylinder-signed-gap-gluing.md). Neither result supplies an infinite-width limit, removes the dwell condition, or equates finite-cylinder slice laws with growing restrictions of the full critical state.
