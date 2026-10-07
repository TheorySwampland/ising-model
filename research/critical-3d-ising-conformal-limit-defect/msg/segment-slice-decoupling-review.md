# Segment-to-slice decoupling review

Research date: 2026-10-08. Independent final review of [segment-slice-decoupling.md](../work/segment-slice-decoupling.md), including all equations (1)–(32), following an independent derivation of the proposed covariance and entropy arguments.

**Result: the mathematical argument passes without a required correction.** The notation \(u_N(t)\) is consistent in (7), (9), and (32), as confirmed in the source. The canonical note was not edited by this reviewer.

## Audit coverage

* Equations (1)–(15): the score normalization, physical marginal, half-segment covariance, and Laplace scales are consistent. Substituting the energy kernel bound gives exactly \(\overline r_N=\log(2N)/[16(\pi^2/3-1)(2N+1)]\). Each half has squared Laplace scale \(N/(2N+1)\), which supplies the stated \(\sqrt2\) exponential bound. Both signs of the source are covered without energy symmetry.
* Equations (16)–(20): the threshold covariance kernel is nonnegative by allocation association. The integral covariance identity and Hölder interpolation give \(t^2r_N^{1-2|t|}(4\sqrt2)^{2|t|}\), hence the stated constant \(2\,2^{1/4}\) for \(|t|\le1/4\). The zero-covariance and zero-source cases are handled. The optional unbounded extension is valid for the two nonnegative integral identities in (18), using clamps and the stated integrability.
* Equations (21)–(24): the conditional reflection inequality is valid on the complete physical plane. The source [line-spectral.md](../work/line-spectral.md) establishes site reflection positivity on the closed half-space, including the shared plane, and its \(L^2\) extension. Therefore \(\mathbf1_E(F-g)\) is an admissible observable for every plane event. The resulting inequality retains physical orientations and does not assume conditional independence of the infinite half-spaces. The paired affinity and total variation directions are correct.
* Equations (25)–(26): the central score has range length \(4\beta\), so both central-tilt entropies are at most \(2\beta^2\theta_N^2\). Pinsker and the Hellinger triangle inequality give precisely the constants in (5).
* Equations (27)–(32): the density is the conditional expectation of the full physical tilt. Its second moment and the partition-function logarithm have the stated bounds. The positive-density decomposition of forward entropy, Jensen under \((R-1)_+dQ/d\), and the conditional-Jensen estimate for reverse entropy all have the correct directions. In particular, reverse entropy uses more than a total variation or second-moment bound.

The rates (6) and (11) follow uniformly on \(|t|\le1/4\); the \(d=0\) case is correctly separated. The theorem proves convergence for the entire physical slice under the shrinking coupling amplitude \(\theta_N=t/L_N\). It does not assert fixed-amplitude, unit-shift, Perron-state, continuum, or second inverse-gap control. No further mathematical correction was found.

The linked [companion review](segment-rp-covariance-review.md) is present. No integration issue remains in the material checked here.
