# Review of the transverse ribbon curvature

Research date: 2026-10-08. Reviewer: `graphical_estimate/cycle_review`.

**Result: PASS** for the complete current [ribbon-transverse-curvature.md](ribbon-transverse-curvature.md), including the growing two-offset theorem, gradient comparison, and longitudinal phase corollary. The review focused on the new physical geometry, phase-uniform kernel, and order of limits. No additional probabilistic inequality is needed beyond the already established normalized signed energy product theorem.

## Pressure interface

The pressure exists for every integer displacement, not only one transverse ray. Connector changes produce two fixed end loops, so their cost disappears after the longitudinal pressure limit. The period-shift identity and translation exchanging the two sides prove the stated quotient invariance and evenness.

The intrinsic logarithm-squared upper bound is valid: round a minimizing real longitudinal shift to an integer period, leaving a representative with norm at most \(\delta(d)+\|v\|_\infty/2\). A finite test length comparable to this norm, the general loop bound, and subadditivity prove equation (4). This step does not use a fixed-width remainder at a growing width.

## Kernel and endpoint geometry

The phase-uniform line sum with constant 20 is correct. After choosing a maximal coordinate of \(v\) and reindexing, one has

\[
\|d+rv\|_\infty\ge
\max\{\delta(d),a|r+\theta|\},
\qquad a\ge1,\quad |\theta|\le1/2.
\]

The central contribution is at most \(4/(1+\delta)^2\). For the two tails, \(|r+\theta|\ge|r|/2\) and the decreasing integral give \(16/[a(1+\delta)]\). Their sum is at most \(20/(1+\delta)\), independently of the longitudinal component of \(d\).

The two tracks in equation (6) really change the line pairs to

\[
(0,d),\quad(-u,d),\quad(0,d+u),\quad(-u,d+u).
\]

Thus the four pressures are exactly those in (7). Differences between endpoint connector orderings contribute only fixed end loops at fixed \(d,u\). There is no missing corner cell at the pressure level.

The definition of \(B_u\) includes the extra \(u\) between the two tracks. The threshold \(\delta(d)\ge2B_u+2\) makes all cross-endpoint differences nonzero and bounds them below by half of \(\|d+rv\|_\infty\). Consequently the infrared estimate is used only away from the origin. Bounding each propagator by \(4K_{\rm IR}/(1+\|d+rv\|_\infty)\), including two pairings and the factor \((2\beta_c)^2\), gives the stated constant 128. Combining it with the line sum gives 2560.

Within-track overlaps do not invalidate the interpolation: each track is first reduced to its actual flip mask; only the two opposing reduced masks must be disjoint. The positive comparison sum may then be enlarged by counting all unreduced cell translates with multiplicity.

## Growing offsets

The product-grid filling has at most \(|P|\|u\|_1\) plaquettes. Each nonparallel pair of unit steps supplies one plaquette, parallel pairs have zero commutator boundary, and the product-grid boundaries telescope. Its source endpoints lie within \(D_P+\|u\|_1\) of the origin for a constant depending only on \(P\).

With bottom shift \(u\) and top shift \(z\), the actual four gaps are

\[
d,\quad d-u,\quad d+z,\quad d+z-u.
\]

The cross-endpoint offset is at most \(2D_P+\|u\|_1+\|z\|_1\). Therefore

\[
c_P=4D_P+2,
\qquad
\delta(d)\ge c_P+2(\|u\|_1+\|z\|_1)
\]

gives exactly the separation used in the preceding proof. Replacing the source count by \(|P|^2\|u\|_1\|z\|_1\) proves (10b) with the stated uniform constant. Zero offsets and the centered and forward specializations are correct.

The gradient identity in (14) also has the correct signs: setting \(u=-e_i\), \(z=a\) gives

\[
T(d+a+e_i)-T(d+e_i)-T(d+a)+T(d)
=\Delta_{e_i}T(d+a)-\Delta_{e_i}T(d).
\]

## Consequence and limit

The discrete interpolation is consistent with the new uniform radial estimate: its entire window stays at transverse distance comparable to \(\delta(d)\), and the chosen length is admissible for every fixed offset when \(\delta(d)\) is large. Applying the resulting unit-step bound to a shortest path proves the stated mesoscopic comparison; all intermediate points stay at distance at least \(\delta(d)/2\).

For a longitudinal torsion phase, \(qu=kv\) gives exact \(q\)-periodicity. The first differences have zero sum, while adjacent first differences are bounded by \(C_{P,u}/(1+\delta)\). Averaging their differences gives precisely the factor \((q-1)/2\) in (12a); the case \(q=1\) is exact invariance.

The order of limits is sound throughout: ambient finite-volume limits are taken for fixed insertions; the longitudinal pressure limit is then taken with each particular displacement and offset fixed. The surviving comparison constants are uniform, so the resulting inequality applies to every eligible growing-offset sequence. No uniform finite-length endpoint remainder has been silently assumed.

The scope is stated correctly. These are actual all-direction transverse response and mesoscopic flatness bounds. They do not prove logarithmic absolute tension, a summable force, convergence of the tension at infinite separation, or rotational isotropy between macroscopically different longitudinal directions.
