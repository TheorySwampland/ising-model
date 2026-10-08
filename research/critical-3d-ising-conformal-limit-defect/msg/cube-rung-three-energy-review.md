# Cube-rung three-energy review

Review date: 2026-10-08. Independent actual-file audit of [the cube-family proof](cube-rung-three-energy.md), [the retained checker](../work/cube-rung-three-energy-certificate.py), and [its exact output](../work/cube-rung-three-energy-certificate.json) passes. The audit checked the algebra and certificate construction; it did not rerun the checker, the prescribed-point spin enumeration, or a parameter scan.

## Layer and signed response

The isolated square has partition polynomial \(1+t^4\), adjacent source numerator \(t+t^3\), and opposite-pair and four-spin numerator \(2t^2\). These give the stated \(a,b\) and \(a^2=b(1+b)/2\). The two-replica rung expansion therefore gives exactly (2), and specialization to \((h,h,h,-h)\) cancels every quadratic term, leaving \(D_-=1-b^2h^4\).

The three rung derivatives must be taken independently before specialization, as the note does. An independent reconstruction used

\[
\partial_{ijk}\log D
=\frac{D_{ijk}}D
-\frac{D_{ij}D_k+D_{ik}D_j+D_{jk}D_i}{D^2}
+\frac{2D_iD_jD_k}{D^3}.
\]

At the stated specialization, the first derivatives are

\[
D_0=D_2=b^2h(1-w),\quad
D_1=bh(1-bw),\quad
D_3=bh(1+2b+bw).
\]

Substitution of these and the corresponding second and third derivatives reproduces all three polynomials \(F_A,F_B,F_C\) in (5)–(6). The factor \((1-w)^3\) is correct for three distinct coupling derivatives. The two identities for \(F_A\pm F_B\) hold exactly, and \(|F_C|/F_A=2b/(1+b)\le1\). Thus class \(A\) controls all three absolute cumulants.

The four distinct-rung triples have exactly the listed three orbits under the reflection fixing the negative rung: omit the negative rung, omit its opposite positive rung, or omit either adjacent positive rung. No probe orbit is missing.

## Positive reference

A separate delegated algebra review reconstructed the propagators from the same layer-source expansion. Their unnormalized same-layer numerators are

\[
a+(a+5ab)h^2+ab h^4,
\qquad
b+(b+b^2+4a^2)h^2+b^2h^4,
\]

and the cross-layer numerators are

\[
h(2a+2ab)+4ab h^3,
\qquad
h(2b+2a^2)+h^3(2b^2+2a^2).
\]

These reproduce (10)–(11). Each rung triple has two adjacent separations and one opposite separation. In a labeled triangle contraction, an odd number of its three links cross layers; the four allowed crossing patterns occur twice each. This gives exactly (12), including its factors two and four, and then (13).

Dividing out the common positive factors and clearing \(P^3(1-bw)(1+bw)^3\) gives precisely (14). All divided factors are strictly positive when \(b,h>0\); the zero-coupling cases are separately valid. Increasing the positive reference couplings increases every propagator in the envelope.

## Certificate and provenance

The source constructs the advertised polynomial using exact sparse integer arithmetic. Its successive coordinate transforms implement

\[
q_{rs}=\sum_{i\le r,\,j\le s}
r_{ij}\binom{7-i}{r-i}\binom{9-j}{s-j},
\]

with the original degree bounds retained. The substitution covers the entire permitted \((b,w)\) domain, and its clearing multiplier is positive. The displayed table and retained JSON contain 79 positive entries and the single zero at \((7,9)\); the minimum is six. The implementation asserts the degree, raw and transformed counts, coefficient signs, and that zero corner.

The retained execution is the repository-root invocation

~~~sh
uv run research/critical-3d-ising-conformal-limit-defect/work/cube-rung-three-energy-certificate.py
~~~

Its recorded exit code is zero. A metadata-only SHA-256 read of the current script agrees with the hash retained by that execution:

~~~text
a4fc76ded4b0e654e07ea04f2e85acb8dfa83844f9af34b779803d0166bc48b9
~~~

The retained transformed-coefficient hash is

~~~text
e6f640c85a50b682e0554a62908ddb32f7002d88a0ecd6a50f15ba84ccff5256
~~~

This review inspected the transform and saved coefficients; it did not independently regenerate the coefficient list. The prescribed-point fractions agree with the audited formulas at \(a=65/313\), \(b=25/313\), \(h=1/5\). The separate 256-configuration calibration is reported by the author and was not repeated here.

## Scope

The degree-six tree lower bound gives \(\operatorname{atanh}(1/5)\le\beta_c\), so the specified calibration lies in the critically dominated cubic class. The analytic theorem itself covers the full finite two-parameter family, including magnitudes above the critical value. It concerns an actual cube with one negative rung, equal rung magnitudes, uniform positive intralayer couplings, and three distinct rung probes. It proves neither the unrestricted signed-cube statement nor the general signed Gaussian-triangle inequality. The independent signed-row summability theorem is a different result and is not inferred from this certificate.
