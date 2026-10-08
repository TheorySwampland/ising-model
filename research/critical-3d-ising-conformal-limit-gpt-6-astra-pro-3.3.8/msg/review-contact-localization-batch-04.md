# Independent review of positive geometry response and pivotal mass

Unit **Ising 3.3.8**, batch 04. Review date: 2026-10-08 UTC.

**Verdict: PASS.** The complete frozen manuscript
[`contact-localization-batch-04.md`](../work/contact-localization-batch-04.md)
was read and independently reconstructed. Its verified SHA-256 is
`322967ca66c993add93c83ffdf6dfd330e6046b29926abfe2d0233a5ec02b842`.
The reviewer did not develop or author its geometry, monotonicity, or pivotal
arguments. The preceding contact-mass manuscript was also read to check the
inherited contact conventions and the exact escape remainder in CL19.

## 1. Conditional kernels under mixed boundary signs

The finite graph `C union partial C` with all edges meeting `C` correctly
determines both boundary hitting and the event that a component avoids the
grid: an escaping nearest-neighbor path must first hit `partial C`. Revealing
the full geometry and the original grid spins fixes the color of each hitting
cluster and leaves independent fair colors on every cluster contained in `C`.
Thus the conditional covariance of two spins after that richer observation is
exactly the internal-cluster indicator in `K^tau`, and total covariance proves
`Q^tau=K^tau+J^tau`.

Conditioning instead on all original spins leaves independent Bernoulli `p`
coins on the agreeing edges. For two equal-sign sites, their hitting events
are increasing in these coins, and multiplying the indicators by their common
sign does not change their covariance. For opposite-sign sites, the events
use disjoint plus and minus induced edge families, so their conditional
covariance is zero. Consequently the bond term `B^tau` is entrywise
nonnegative as well as PSD.

The asserted monotonicity of `beta_x=sigma_x theta_x` is valid under each
individual spin increase. If the spin at `x` is fixed positive, its active
plus graph can only grow; if fixed negative, its active minus graph can only
shrink, and the preceding negative sign reverses the change. If the spin at
`x` itself changes, the value moves from `[-1,0]` to `[0,1]`. This also covers
changes of an observed boundary spin, although the FKG application holds the
boundary fixed. The actual finite conditional Ising law with arbitrary signed
boundary fields is ferromagnetic and associated. FKG therefore gives the
entrywise sign of `H^tau`; its PSD property is immediate from covariance.

The two total-covariance identities now prove CL7 exactly, and averaging the
original grid law proves CL8. No association of a mixed-color bond marginal
is inferred or required. Each nonnegative component kernel inherits a row
upper bound from `q_r`, as claimed, since the decomposition is entrywise.

## 2. The Bernoulli projection has the correct lower-bound direction

On a frozen spin configuration, opening one active edge changes the boundary
color sum only when its two components are distinct and exactly one already
hits the boundary. The newly observed component has the common endpoint sign
and contributes that sign times its source mass. This proves CL9, including
the zero cases where both components are observed, both are unobserved, or
they already coincide.

For a Bernoulli `p` coordinate, the inner product with its standardized
centered variable is exactly

`sqrt(p(1-p)) E_(omega_ne_e)[b_a(omega_e=1)-b_a(omega_e=0)]`.

The standardized active coordinates are mutually orthonormal. Bessel's
inequality bounds the **variance below** by the sum of squared coefficients.
The squared common spin sign disappears, giving CL11. Averaging conditional
on the actual grid and adding the PSD spin-response variance gives CL12.
This does not replace a squared mean pivotal mass by a mean squared pivotal
mass. It also does not claim entrywise positivity after subtracting the
first-order projection; only its PSD remainder is guaranteed.

## 3. Boundary-edge factor and constants

For `e={u,v}` crossing the cell boundary, `v` is already observed. Requiring
the actual active edge to be closed contributes the factor `1-p` to the
left-hand pivotal expectation. On the resulting event where `u` has an
unobserved component, that component is precisely its original FK cluster
confined to `C`, and its mass is `|K(u)|`. It is distinct from the cluster of
`v`; their independent fair colors agree with probability `1/2` before
conditioning on colors. Therefore

`(1-p) E[1_agree I_e] = (1/2) E_phi[|K(u)|; K(u) subset C]`.

This reconstructs CL14 and its `1/[2(1-p)]` factor without a free-cell FK
substitution. The full-geometry color description used here is one of the
already adopted original critical-state inputs; all masses appearing in the
identity are nevertheless finite-cell masses.

Translation and cubic symmetry of the prescribed original state give the same
annealed edge agreement probability
`pi_c=(1+G(e_1))/2` for every boundary edge. Weighted Cauchy--Schwarz gives
`E[1_agree I_e^2] >= (E[1_agree I_e])^2/pi_c`. Combining this with
`p(1-p)` from the projection gives exactly
`p/[4(1-p)pi_c]` in CL16. The boundary-edge count is `6(r-1)^2`, with repeated
inner vertices retained at edges and corners, so the second Cauchy--Schwarz
step gives `p/[24(1-p)pi_c]` in CL17.

Closing the six incident edges isolates each inner vertex. Given spins these
closures have probability at least `(1-p)^6`, hence `A_r(u)` has that lower
bound. Squaring it in CL16 yields
`3p(1-p)^11/(2pi_c)` times `(r-1)^2/r^3`, exactly CL18. This is positive but
decays at order `1/r`; it gives no growing critical contact susceptibility.

## 4. Escape averaging and physical-scale scope

The inherited placement formula bounds `m_r` below by one eighth of confined
root-cluster mass when `r>=4T+2`. Splitting the mass inside `B_R` according to
escape from `B_T` gives CL19 with its stated original mass-weighted remainder.
The row `A_r(u)` in the new boundary estimate still contains whole-cluster
confinement near the inner boundary. No finite-volume free susceptibility has
been substituted for that row.

For each fixed cluster radius `rho`, direct integration gives

`integral_R^U 1_(rho>T) dT/T = log(max(R,min(U,rho))/R)`.

Multiplying by `|K(0) cap B_R|` and applying Tonelli proves CL20. The maximum
correctly includes radius zero, and equality at integer radii is irrelevant
to the integral. At finite `U` the quantity is finite; as `U` increases it is
a nonnegative limit, without an integrable majorant supplied by almost-sure
cluster finiteness. The manuscript correctly identifies the unresolved
mass-weighted logarithmic-radius moment. It also correctly keeps the grid
radius in this averaging distinct from the physical observation scale in a
fixed-grid curvature derivative.

## 5. Finite calibration and adoption boundary

The complete new
[`check_geometry_pivotal.py`](../check/check_geometry_pivotal.py) and
[`geometry-pivotal-result.json`](../check/geometry-pivotal-result.json) were
read. The saved result records **5,824 exact rational assertions passed**.
At `p=1/2`, giving equal weight to every compatible bond/color configuration
is the correct Edwards--Sokal joint weight. The code checks its spin marginal,
conditions separately on spins and boundary colors, and includes all four
boundary sign patterns on both graphs. Its coefficient
`2 sigma_u sum(first-chaos coefficients)` is the correct pivotal mean at this
value of `p`. Every principal minor is checked for the PSD assertions, and the
conditional boundary-agreement probabilities are retained in the finite
weighted Cauchy--Schwarz checks. No annealed cubic-lattice constant is
incorrectly inserted into those finite conditional examples.

No concrete discrepancy was found, so the already completed checker was not
rerun. The analytic review above supplies the general-`p`, actual-grid proof;
the finite checks are not critical asymptotic evidence. The newly read peer
texts are used only for the author's explicitly marked model comparison,
not as additional premises of CL7--CL20. No mathematical repair was needed,
and the author's frozen manuscript was not edited.

## 6. Typographical identity confirmation

After the mathematical review, the author inserted the missing backslash in
the conditional-expectation delimiter `mid` in CL3, making it `\mid`.
The final manuscript SHA-256 is
`b5a6eb0bf4ec7a0a7de7395bf0834b54f5129db01fcda5e60756bb923bf4c0cf`
(17,823 bytes). The reviewer independently reversed precisely that one-byte
insertion in memory and obtained the originally reviewed SHA-256
`322967ca66c993add93c83ffdf6dfd330e6046b29926abfe2d0233a5ec02b842`
(17,822 bytes). Thus the final body has exactly the reviewed mathematics,
with only this rendering repair. The PASS verdict applies to that final body;
no mathematical re-review or checker rerun was needed.
