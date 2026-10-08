# Independent review of the finite real-response checker

Ising 3.3.9, 2026-10-09, Asia/Shanghai. Reviewer: `zero_mechanism`. The complete [checker](../check/finite_response.py), the structure and all records of its [saved output](../output/finite-response-check.json), and the associated [finite certificate note](../work/finite-response-certificate.md) were reviewed. No frozen mathematical proof was edited.

**Verdict:** after the two interval-direction corrections described below, the checker rigorously verifies the listed finite comparisons at its chosen fields using exact rational arithmetic and rigorous logarithm enclosures. The actual response certificate, variance substitution, affine certificate, and the `1/8` and `2/15` cutoff formulas have the correct directions and normalizations. One targeted rerun of the existing cases passed. The output supplies finite algebra and comparator checks, not a critical three-dimensional amplitude or a general automated proof of the inequalities.

## Reviewed versions and necessary correction

| File | Final SHA-256 |
| --- | --- |
| `check/finite_response.py` | `6abb9c15943798f3269bb5a9e8043954d9d389f45f9e0774ec578143f3b74aee` |
| `output/finite-response-check.json` | `d74b9317d3336aaca020315287c9b481cf2921631584e253ff5918c78a9a321e` |

The initially reviewed code had SHA-256 `1d5aab9bad4b6860902fe055fbd7fc8b64b3455790256baef3a793afd04d8887`. It asserted

\[
U\le B+h_{\rm hi}C,
\qquad
m\ge\frac{Vh_{\rm lo}}{1+Dh_{\rm hi}^2/(6V)}.
\]

Those are valid weaker interval-envelope checks, but passing them alone does not certify the exact-field statements (9) and (5) of the finite certificate note. The first permits a slightly larger affine upper bound than at the actual h; the second tests a slightly smaller Jensen lower bound. This distinction was reported to the author before making any change.

With the author's explicit authorization, only these two numerical assertions were strengthened to

\[
U\le B+h_{\rm lo}C,
\qquad
m\ge\frac{Vh_{\rm hi}}{1+Dh_{\rm lo}^2/(6V)}.
\tag{R1}
\]

The correct direct-certificate interval calculations were left unchanged. The existing exact enumeration was then run once with `python check/finite_response.py`, from the unit directory, and exited successfully. No cases or field values were added. The output was regenerated and remained byte-identical: the corrections strengthen assertions without changing the recorded calculations. This review therefore does not retrospectively claim that the earlier assertions already certified the exact-field versions of (5) and (9).

As a narrow diagnostic before the rerun, the stricter affine inequality was also evaluated from the saved exact `B,C,U` values and the reconstructed rational logarithm lower endpoint. All 120 margins were positive; the smallest was approximately `0.1698562138`. This was a read-only check of the existing output, not a second spin enumeration or new critical-scale evidence.

## The enumerated law and local comparisons

All five graphs have seven or eight vertices. Their edge lists contain each undirected edge once. The three test couplings use `q=3/2,2,3`, with `q=exp(2J)`. The four positive test fields use `r=3/2,2,3,5`, with `r=exp(2h)`. Source coefficients are nonnegative integers, including zeros and a nonuniform source with coefficients equal to two.

For a spin configuration, the code assigns weight

\[
q^{\#\{\text{aligned inner edges}\}+
       \sum_i b_i\mathbf1_{\{\sigma_i=+1\}}}
r^{\sum_i w_i\mathbf1_{\{\sigma_i=+1\}}}.
\]

This differs from the intended Ising Gibbs weight with coupling J, positive-boundary fields `J b_i`, and source field `h w_i` only by a configuration-independent factor. It therefore gives the correct normalized law. In particular, neither the magnetic field nor the coupling is off by a factor of two. Rational q and r and integer source coefficients make every enumerated weight, partition-function ratio, and moment rational.

At zero field and free boundary, the source is symmetric. The code checks its first and third moments are zero, then computes

\[
V=E M^2,\qquad D=3V^2-E M^4,\qquad K=D/V^2.
\]

It checks `0<K<=2`. It does not substitute a tilted second moment for the zero-field variance or take a fourth cumulant in a plus-boundary comparator.

`neighborhood` forms graph-distance neighborhoods of radii zero and one. Its set comprehension is evaluated before the set is enlarged, so it adds one graph-distance layer per iteration. `local_model` keeps the induced inner edges, restricts the original source to the local domain, and counts each crossing edge once as a plus-boundary bond at its inner endpoint. This implements the correct finite-graph conditional plus comparator, including local domains whose boundary is empty. Source coefficients outside the domain do not enter its conditional inner field.

For each positive source site x, the local zero-field free law supplies its two-point row. Since that law has zero means, the raw two-point function used by the code is also its covariance. Its local zero-field plus law supplies the intercept. Consequently the recorded sums are exactly

\[
B=\sum_xw_x\langle\sigma_x\rangle^+_{A_x,0},
\qquad
C=\sum_x\sum_{y\in A_x}w_xw_y
  \langle\sigma_x\sigma_y\rangle^{\mathrm f}_{A_x,0}.
\]

The code checks `0<=C<=V` for each local setup. At a chosen field it independently enumerates the tilted original graph to obtain m and the tilted local plus graphs to obtain U, then checks `0<m<=U`. These are the actual finite-model comparator quantities, rather than values reconstructed from the proposed certificate.

## Variance lower bound and its use

The lower approximation deletes the final edge of the original graph while retaining its vertices and source. It is therefore a genuine weakening of one nonnegative interaction. The code independently enumerates this inner free law and checks

\[
0<v\le V.
\tag{R2}
\]

GKS gives the same direction analytically. This construction is a legitimate instance of the finite certificate note's interaction-weakening option, even when the weakened graph disconnects. It tests a coupling weakening with the same source; it does not test every possible smaller source or inner geometry.

The direct certificate uses

\[
K\ge\left[\frac6{hU}-\frac6{vh^2}\right]_+.
\tag{R3}
\]

Its substitution direction is correct because `v<=V` implies `-1/V>=-1/v`. The code retains the original K on the left. It never replaces the original normalization V by v in that left-hand quantity.

The deliberately false candidate `101 V/100` is rejected by its explicit comparison with V in every base case. This checks that particular invalid candidate. It is not a general validation API for arbitrary proposed lower bounds: the genuine lower-bound check here is the independent enumeration and assertion (R2).

## Rational logarithm intervals and exact-field directions

Put `z=(r-1)/(r+1)`. The tested r values give `0<z<1`, and

\[
h=\tfrac12\log r=\operatorname{arctanh}z
=\sum_{k=0}^{\infty}\frac{z^{2k+1}}{2k+1}.
\]

For `t=140`, the code takes

\[
h_{\rm lo}=\sum_{k=0}^{t-1}\frac{z^{2k+1}}{2k+1},
\qquad
h_{\rm hi}=h_{\rm lo}
+\frac{z^{2t+1}}{(2t+1)(1-z^2)}.
\]

Every omitted term is positive. Replacing each omitted denominator by `2t+1` and summing the geometric series bounds the remainder from above. Thus `0<h_lo<=h<=h_hi` with exact rational endpoints.

Since `C>=0`, the corrected first check in (R1) implies `U<=B+Ch`. For the Jensen expression, positivity of V,D and h gives

\[
\frac{Vh}{1+Dh^2/(6V)}
\le\frac{Vh_{\rm hi}}{1+Dh_{\rm lo}^2/(6V)}.
\]

The corrected second check in (R1) therefore proves the exact-field Jensen comparison for every tested row. No global monotonicity of that rational function of h is presumed. The variable named `jensen_lower` denotes the lower-response formula; after the correction its value is an upper enclosure of that formula, which is the direction needed to certify a lower bound on m.

The direct certificate expression need not be monotone in h. The code correctly bounds its two terms separately:

\[
c_{\rm lo}=\left[\frac6{h_{\rm hi}U}
-\frac6{v h_{\rm lo}^2}\right]_+,
\qquad
c_{\rm hi}=\left[\frac6{h_{\rm lo}U}
-\frac6{v h_{\rm hi}^2}\right]_+.
\]

The positive-part map is nondecreasing, so

\[
c_{\rm lo}\le\mathcal C_h(v,U)\le c_{\rm hi}.
\]

The code checks `c_lo<=c_hi` and, more strongly than necessary for (R3), `K>=c_hi`. Its positive-certificate counter is incremented only when the exact rational `c_lo>0`. Neither sign decisions nor inequality assertions use the floating-point JSON display values.

## Affine and half-slope constants

For `B>0` and `v>C`, the tested affine formula is

\[
K\ge\frac89\frac{(v-C)^3}{v^2B^2}.
\]

This matches the proved normalized formula. The replacement of V by v is justified analytically by the increasing function `(s-C)^3/s^2` for `s>C`; it is not an unsupported replacement of a denominator. The code returns zero when the positive-gap condition is absent and does not divide by a zero intercept.

On `B>0` and `2C<=v`, the code separately checks

\[
K\ge\frac{v}{8B^2},\qquad
K\ge\frac{2v}{15B^2}.
\]

Both constants are correct. The first follows from `H(1/2)>=1/(4 sqrt(3))`, hence `6H(1/2)^2>=1/8`. For the second, the finite-data field `h_*=3B/v` gives `U(h_*)<=5B/2`; substitution into (R3) gives

\[
\frac{6}{(3B/v)(5B/2)}
-\frac{6}{v(3B/v)^2}
=\left(\frac45-\frac23\right)\frac{v}{B^2}
=\frac{2v}{15B^2}.
\]

The checker verifies these two consequent inequalities against the exact original K in the six eligible local setups. It does not separately enumerate a tilted law at `h_*`, which generally is not one of its four selected logarithmic fields. The proof of that field choice remains the analytic substitution above.

## Saved coverage and limits

The output structure was parsed without rerunning spin enumeration. It contains 120 records with one common schema, five graph/source cases, three coupling values, two local radii, and four field values. Its counters agree with this structure:

| Comparison or event | Count |
| --- | ---: |
| Independently enumerated base/inner variance pairs | 15 |
| Local intercept/slope setups | 30 |
| Tested positive real fields with the response and direct-certificate comparisons | 120 |
| Strictly positive rational lower certificates | 78 |
| Positive affine certificates | 25 |
| Half-slope setups checking both cutoff constants | 6 |
| Rejections of the specified excessive variance candidate | 15 |

The displayed strongest row is an actual stored row, for the cube with a face source, `q=r=3`, and graph radius one. It has `V=216/17`, `v=4293/355`, `K=19361/10800`, and displayed direct certificate approximately `1.1928499123`. This is a finite graph example at an explicit coupling, not a critical-amplitude estimate.

The exact rationals `V,v,D,K,B,C,U,q,r` are preserved as fraction strings. The logarithm width and certificate values are converted to ordinary floats for display. Those displayed decimal endpoints are not outward-rounded rational enclosures and should not be used as stand-alone certified numerical bounds. Reconstructing the short positive series from the exact r and recorded term count recovers the rigorous interval. The internally checked inequalities and positive counts use exact rational values before conversion. The choice of the displayed strongest sample uses floating-point lower values; it is a display selection, not a certified optimization over h. Each selected row's certificate was nonetheless checked individually.

The exact tilted original mean m and the full local covariance rows are not saved in the JSON. Their checks are visible in the enumerating code and were executed in the targeted rerun; the output alone cannot independently reconstruct those comparisons without recalculating the relevant finite laws. The original output's finite data are unchanged after the strengthened checks, but the final code hash identifies the stricter verification path.

The graph-distance neighborhoods here are finite comparator tests. They do not certify a translated cubic-domain calculation for a growing smooth probe, approximate the critical coupling with rigorous bounds, control an exterior limit uniformly in a moving source, or establish a non-Gaussian scaling amplitude. The general optimized H coefficient, all possible couplings and fields, and the original three-dimensional scale hypotheses are proved or left open in the mathematical notes, not exhaustively tested by this finite program. No Monte Carlo approximation enters these checks.
