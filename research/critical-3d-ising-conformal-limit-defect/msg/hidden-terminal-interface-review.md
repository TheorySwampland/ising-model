# Hidden-terminal interface review

Review date: 2026-10-08. This independent algebra review covers [the hidden-terminal interface](hidden-terminal-interface.md), its use of [the K4 theorem](k4-energy-certificate.md), and the [symmetric-hub checker](../work/hidden-hub-energy-certificate.py) with its [retained output](../work/hidden-hub-energy-certificate.json). A separate delegated review checked the symmetric-family formulas and polynomial construction. No graph scan, coefficient expansion, or other test was rerun.

## Cavity comparison

Equations (1)–(4) pass. Four distinct endpoints ensure that flipping either endpoint of one probe reverses its energy while preserving the other probe energy. The resulting marginal probability-ratio bounds imply

\[
|h|+|K_E|\le S_e,\qquad |k|+|K_E|\le S_f.
\]

Consequently both hyperbolic cosines in the exact binary covariance denominator are at most \(\cosh(S_e+S_f-2|K_E|)\). Combining this with \(2|\sinh(2K_E)|/(2\cosh K_E)^2=\tanh|K_E|\) gives precisely the stated reverse comparison. The denominator argument is nonnegative. The cubic constant \(\cosh^2(12\beta_c)\) follows from the degree-six local coupling bound; no volume or remote-sign dependence enters it. The infinite-state statement uses only local finite energy and the specified local tilt, rather than an infinite partition function.

The four-terminal logarithmic expansion and equation (6) also pass: global reversal permits the additional quartic coefficient, and it adds directly to the binary energy interaction. Its cancellation with the pair contribution must be retained.

## Trace reduction

The balanced-component proposition passes under its stated hypothesis. A zero-field trace on at most three terminals has only a constant and pair terms. In the positive component, log-supermodularity of the terminal marginal makes every pair coefficient nonnegative: its mixed logarithmic difference is four times that coefficient. Equivalently, conditioning a possible third terminal to (+1) reduces this assertion to the ferromagnetic two-terminal covariance inequality.

A component gauge transfers each coefficient with the product of its two boundary gauge signs. Summing component traces and direct terminal couplings therefore gives \(|\kappa^{\mathrm{eff}}_{ij}|\le J^{\mathrm{eff}}_{ij}\), even when the component gauges are mutually incompatible. The K4 theorem then applies to the exact terminal marginal. This argument does not permit arbitrary repeated elimination or arbitrary frustrated component traces.

## Obstruction

Equations (9)–(13) pass. Writing \(s=t^2\), substitution of the two energy means and their product moment into the binary odds gives exactly \(R_x=1+4xs/(1+s)^2\). Thus \((1-z)^{-1}>1+z\) disproves inherited positive-reference odds domination. The listed cubic paths are nearest-neighbor paths with distinct internal vertices; degree-two reduction produces the asserted tangents while every original coupling remains at most \(\beta_c\) in magnitude. The obstruction persists at arbitrarily weak coupling.

The numerical illustration now explicitly sets both probe couplings to zero, as required for the covariance \(-9/98\) and positive cross-product sum \(5/18\). Only the odds remain invariant under changing those probe couplings. The frustrated three-terminal example likewise gives the stated ratios \(25/9\) and \(689/289\); it defeats coefficientwise trace domination, not the target correlation inequality.

## Symmetric family

Equations (14)–(18) and the checker construction pass. Gauging the hub gives raw energy-sector weights \(4(e^{-2\alpha},c,c,e^{2\alpha}B_J)\). The cross-correlation formula follows from the product of the two pair magnetizations. The identities

\[
2y(B_J-c^2)=N_s,\qquad Z_s=\frac{M_s}{2yz}
\]

give the stated covariance and precisely polynomial (17). All cleared denominators are strictly positive; no division by \(Q\) or \(N_s\) excludes a zero-coupling boundary. The six sign cases cover every finite parameter value in the specified family.

The source implements these six shifted polynomials with exact integer arithmetic, asserts coefficient nonnegativity, and records the coefficient summary and hash. This review checked the formulas, sign coverage, and implementation against the retained output; it did not independently regenerate the coefficient lists.

The reviewed results establish the stated structural interface, restricted trace theorem, failed comparison mechanisms, and symmetric-family inequality. They neither prove nor refute the general full-reference signed energy product inequality, whose required spatial control remains unresolved.

The subsequently proved [general clock theorem](../work/signed-energy-product.md) resolves the full-reference product inequality. This review remains evidence for the earlier trace argument, cavity equivalence, counterexamples to different comparisons, and exact symmetric-family certificate.

## Execution record

The checker author executed the retained script from `/Users/Reiko/Project/Research/Topic/ising-model` with:

~~~sh
uv run research/critical-3d-ising-conformal-limit-defect/work/hidden-hub-energy-certificate.py
~~~

The recorded exit code was `0`, and standard output was:

~~~text
Certified 6 exact symmetric-hub polynomials; summary: /Users/Reiko/Project/Research/Topic/ising-model/research/critical-3d-ising-conformal-limit-defect/work/hidden-hub-energy-certificate.json
~~~

The author confirmed the tested script content. A later metadata-only SHA-256 check, without regenerating the polynomial calculation, identified the executed artifacts:

* Script `hidden-hub-energy-certificate.py`: `019b36946c1490ee9f4e15dff78613bece2f86070bcffbe81fafe1e359df79fe`.
* Output `hidden-hub-energy-certificate.json`: `85f5e8c5502ee5a8a59bd74e6f996d516e174c9c650fd6e114c661405f32e08b`.

The research lead then removed one extra blank line at the script's end to pass the Git whitespace check. The retained script hash is `bcce824689bee80850a96554abde88cb850c7ed46938beb735b06d728fffd192`; its only difference from the executed script is that terminal blank line. The output is unchanged. No mathematical rerun was performed for this provenance or formatting check.
