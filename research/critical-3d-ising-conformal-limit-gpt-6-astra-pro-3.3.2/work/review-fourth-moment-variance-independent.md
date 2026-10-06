# Independent review of fourth-moment variance reconstruction

Reviewed 2026-10-06 by the full-sequence research task. This restores that task's independent review under a distinct filename, preserving the separate source-audit review.

Reviewed file: [fourth-moment-variance-reconstruction.md](fourth-moment-variance-reconstruction.md).

## 1. Verdict and scope

The proof passes. In particular, the finite-mesh reconstruction error is uniformly O(m⁻²+a), with no hidden m²a factor. The hypotheses in the conditional convergence theorem are not established by the reconstruction argument: convergence of the standardized positive-source laws and the existence of a non-Gaussian limiting anchor remain necessary inputs. The result recovers relative variances from those inputs; it does not establish a pure-power amplitude or conformal covariance.

The proof uses the native critical free three-dimensional nearest-neighbor Ising family. It does not need a prior theorem asserting radiality, scale invariance, or clustering of every tangent field.

## 2. Native translated-probe estimates

The uniform upper and lower variance bounds for every fixed positive compact test are valid. A lower plateau cube exists inside the test's positive region; a bounded number of translates of a lattice cube of comparable size covers the reference support. The L² triangle inequality and stationarity compare their variances. The number of cubes depends on the two fixed shapes, not on the physical translation. This also gives a small-mesh threshold independent of that translation.

For probes separated by physical distance R and N=a⁻¹, the supports each contain O(N³) sampled sites. MMS therefore bounds their raw covariance by C N⁶q(⌊RN/2⌋). The inequality q(L)≤Cχ_L/L³ follows by summing G(z)≥q(L) over the cube of radius L/3. The reference plateau yields V_a(ψ)≥cN³χ_⌊N⌋: the two points x and x+z both lie in the plateau for x,z in the smaller reference cube. The sliding infrared inequality χ_L/χ_N≤C(L/N)² then gives normalized cross covariance at most C/R. Integer roundings change only the constants. These steps hold for all sufficiently small real a and all sufficiently large real R, with constants independent of R.

Rounding the physical translation to an integer lattice translation leaves a displacement δ of the fixed test with |δ|≤a/2. A fixed smooth envelope bounds the resulting test difference by C_f a. Covariance positivity and the reference envelope give a normalized L² error O(a), hence an O(a) error in the variance. This rounding estimate is uniform over all translations. No approximate physical translation invariance has been assumed in place of exact lattice stationarity.

## 3. Exact mixed fourth cumulants

For nonnegative-coefficient spin sums A,B, put H=EA², F=EB², c=EAB≥0. The nonnegativity and pairing inequalities imply

\[
-3Hc\le EA^3B-3Hc\le0,
\qquad -3Fc\le EAB^3-3Fc\le0.
\]

Expanded GKS2 gives EA²B²≥HF, and pairing gives EA²B²≤HF+2c². Therefore

\[
-2c^2\le EA^2B^2-HF-2c^2\le0.
\]

The coefficients 4q,6q²,4q³ in the fourth-cumulant expansion give exactly

\[
0\le\varepsilon\le12qx+12q^2x^2+12q^3rx,
\quad r=F/H,\quad x=c/H.
\]

The resulting deficit formula in equation (3.1) is correct. Repeated sites and overlapping supports do not invalidate the expanded inequalities. When c=0, the mixed fourth cumulants vanish by these bounds; independence is neither needed nor asserted.

## 4. Reconstruction algebra and rounding order

With D=1+q²r and E=2qx, the added numerator is at most 12qxD+12q²x². The original numerator is bounded by 2D² because both deficits lie in [0,2]. Comparing (D+E)⁻² and D⁻² gives the claimed O(qx+q²x²) error in the fourth deficit.

The exact decoupled identity is

\[
\frac{b_A-b_0(q)}{2b_Aq^2}-r
=-\frac{\frac{3b_A+b_B}{2b_A}q^2r^2+q^4r^3}{(1+q^2r)^2}.
\]

Both coefficients and the sign were checked. Under b_A≥b_*>0 and r≤M, combining the two formulas gives an error bounded by C(q²+x/q+x²).

Taking q=m⁻¹ and R=m³ gives x≤Cm⁻³, hence O(m⁻²). The exact fourth-moment inequality is applied to the actual physically translated source. Only after division by q² is the variance of that source replaced by the unshifted variance, using the already separate O(a) rounding estimate. Thus no fourth-moment rounding error is divided by q², and there is no m²a term. The uniform variance and separation estimates justify constants and a small-a threshold independent of m.

## 5. Full-limit quantifiers

At each fixed integer m, convergence of the anchor and mixed-probe deficits gives convergence of D_a^f(m). The variance ratios stay in a fixed positive compact interval. The reconstruction estimate bounds their limsup minus liminf by 2C/m²; then m→∞ proves the full ratio limit and the displayed O(m⁻²) reconstruction of that limit.

The order of limits is essential and correctly stated: a↓0 with each mixed probe fixed, followed by m→∞. No growing-observation-window convergence is assumed. Convergence of the unmixed f deficit is not needed in this argument; its [0,2] bound already controls the q⁴ term.

## 6. From separately standardized positive probes to the whole field

The cone is countable, closed under nonnegative rational sums and the required integer translations. A dense rational subspace of real-valued compact smooth tests can be generated by differences of positive compact smooth tests. Adjoining ψ, translations, and rational positive sums preserves countability and density of the real span.

For variance-one Lee–Yang limits, the fourth deficit is three times the sum of squared limiting inverse-square zero masses. Consequently the assumed non-Gaussian anchor has a strictly positive limiting deficit. This is stronger than an arbitrary non-Gaussian-variable assertion and uses the proved Lee–Yang class structure.

The translated-mixture probes lie in the cone, so the finite-mesh theorem determines every relative variance. Scalar law convergence, uniform Ising moment bounds, and these variance limits determine scalar moments with one common reference normalizer. Positive-source polarization then determines mixed moments in the dense span. The common Schwartz covariance envelope extends them to all Schwartz tests; tightness and exponential-moment determinacy identify a single field law. The anchor retains positive variance and its non-Gaussian law. No uniqueness of an assumed continuum Gibbs specification is imported.

## 7. Regular variation and the remaining amplitude question

The exact relation V_a(ψ_λ)=V_(a/λ)(ψ), where ψ_λ(x)=ψ(x/λ), gives the ratio limit from the common-normalizer field convergence and moment convergence. Positivity of the limiting variance and continuity in λ follow from the positive-probe comparison and the common covariance envelope. The exact finite-scale cocycle makes the limit a continuous positive multiplicative function of λ, hence a power λ^(2κ).

This proves regular variation under the stated conditional field convergence hypotheses. It does not prove convergence of the remaining slowly varying amplitude. A fixed positive pure-power amplitude still requires the separate scalar amplitude condition, as the note states.

## 8. Disposition

No mathematical correction was required by this independent review. The model/state restriction added to Section 3 is appropriate: the proof needs precisely the stated nonnegativity, GKS2, and pairing inequalities. The result is a valid quantitative deduction plus a conditional full-sequence theorem, with its unproved hypotheses and remaining pure-amplitude/conformal questions accurately separated.
