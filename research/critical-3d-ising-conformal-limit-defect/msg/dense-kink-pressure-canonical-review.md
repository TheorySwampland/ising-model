# Canonical dense kink pressure review

Research date: 2026-10-08. **Verdict: PASS.** The complete actual canonical file [dense-kink-pressure.md](../work/dense-kink-pressure.md), equations (1)–(20), was read against the [dense source](dense-kink-pressure.md), the [periodic response source](periodic-kink-ward.md), and their completed independent reviews. The consolidation preserves the proved claims, constants, normalization, and finite/canonical scope. No mathematical correction is required.

## Strict input and actual product

The first theorem paragraph explicitly defines \(K=K_{\rm IR}\ge1\), before any periodic response formula uses it. The separate normalizations \(A=S_-/\Lambda_-\), \(B=S_+/\Lambda_+\) and the displayed \(q\) agree with the general unequal-pressure [strict canonical theorem](../work/strict-junction-contraction.md). Reflection compatibility is needed only for its optional sharper constant and the finite-width zero-pressure specialization.

The operator chain \(AB^2A\le ABA\le2qA^2-A^3=q^2A-A(A-qI)^2\le q^2I\) is valid in quadratic-form order. It proves \(\|BA\|\le q\), and factoring contractive outer powers gives (5). The argument never commutes \(A\) with \(B\).

Every shifted physical row extracts \(\Lambda_+\), while every unchanged row extracts \(\Lambda_-\). Thus (6) is exactly \(e^{-p_W|I|}H_{I,W}\). Inserting \(Au=u\) at the right exterior produces exactly \(r\) noncommuting blocks controlled by (5), including when \(r=1\). The added matrix factor changes neither the physical insertion nor the kink count. The maximal-run convention prevents artificial subdivision of one shifted interval.

At fixed finite \(I\), canonical local convergence applies to its bounded source, while the established canonical junction pressure limit gives \(p_W\to p\). The pointwise lower insertion bound gives precisely the upper free-energy term \((2\beta+p)|I|\) in (8). The raw straight-line version (9) uses canonical \(p=0\); the canonical note correctly retains \(p_W\) for general free cross-sections.

## Dense period and geometric scope

The cyclic word in the dense pressure section has \(r\) shifted and \(r\) unchanged runs, all nonempty. With the period cut at an unchanged part, \(N\) repeated finite periods have \(Nr\) maximal shifted runs and \(NM\) shifted rows. Restoring the extracted plateau factors gives \(p_{T,W}=Mp_W+\log\rho(\mathcal P_W)\), with the sign and coefficient shown in (10).

The period product is nonsymmetric but positive. Its Perron eigenvalue is bounded by its norm, which is at most \(q^r\). Taking the canonical finite-insertion bound first and its periodic packet limit second proves \(cr\le Mp-p_T\le(2\beta+p)M\). No simultaneous width/period limit is presumed. The constant-word exceptions and the distinction between raw and pressure-subtracted costs are retained correctly.

For the microscopic zigzag, \(I_N\) contains \(N\) isolated shifted rows and hence \(N\) actual compact excursions. With \(2N\varepsilon\to L\), the bound \(H_{I_N}\le q^N\) gives the exponent \((cL+o(1))/(2\varepsilon)\), and the lower source bound gives the upper scaled cost \(\beta L\). The lower scaled cost is \(cL/2\), as in (14).

The \(2N\) extra transverse connectors have total physical length tending to \(L\). The canonical note states this explicitly, so its Hausdorff obstruction is not presented as a smooth tangent approximation or a vanishing-extra-length result. Perimeter and corner counterterms remain possible, and no counterterm is selected.

## Periodic mixed comparison and translation

The periodic response section retains the actual closed field word \(\kappa^k=\kappa^0\), the correct source phase \(z_i=t_i+1\), and the increment \(\kappa^{i-1}-\kappa^i\). The minimum cyclic gap \(d\ge2\) ensures that every subset of the unit motions preserves the ordered word. Distinct source phases have disjoint edge supports, so all mixed interpolations remain critically dominated.

For source types \(i\ne j\), the longitudinal separation is \(|z_j-z_i+rT|\). The two crossed propagator products give the coefficient \(2K^2b_i b_j\) in (15). Among \(N\) copies of each source, the relative-period pair count is \((N-|r|)_+\). The prescribed order—finite free-volume integration, volume removal at fixed sources, division by \(N\), then packet pressure limits—proves (16) with the full summable periodized kernel.

Adding singleton motions counts each unordered source pair once. The periodic source point set has its \(n\)-th point in either direction at distance at least \(nd\); the row-sum bound is therefore \(4\zeta(2)K^2b_{\max}^2/d^2\), and unordered pairs give the factor \(2\zeta(2)\) in (17).

Moving all cuts translates the complete field by one row. Its finite-width sharp period product is a cyclic rotation of invertible factors and has the same Perron eigenvalue. The canonical packet passage gives zero simultaneous pressure increment. This proves (18), whose absolute value is correctly outside the signed sum. The separate plateau increments telescope to zero around the closed word; their removal does not change that collective bound.

The complementary relation (19) follows from the two-source rectangle and zero total translation increment. If one subset preserves every palette occupancy, its complement does also, because the full translation preserves all occupancies. Both plateau terms then vanish without an equality-of-pressure assumption.

## Balanced response

For the period-\(2d\) word with \(d\) rows at each actual line position, the transverse field-exchange involution combined with translation by \(d\) preserves the background and exchanges the two rightward unit moves. Thus their pressure increments agree in compatible free cylinders and canonically. Together with the zero simultaneous increment, (16) yields \(|F_1|=|F_2|\le\mathcal K_{12}/2\).

The source phases are separated by \(d\), and

\[
\sum_{r\in\mathbb Z}|d+2dr|^{-2}=\frac{\pi^2}{4d^2}.
\]

Substituting the one-bond norm \(b=2\beta\) gives exactly \(\pi^2\beta^2K^2/d^2\) in (20). The moved word has duty cycle \((d+1,d-1)\) at the same total period \(2d\); \(d\ge2\) keeps both runs nonempty.

The canonical text preserves the precise summability statement: these particular fixed-period imbalance increments are summable over balanced backgrounds. It does not compare pressures of different balanced periods, improve every individual force, or control an isolated ribbon force. The general collective comparison still allows arbitrary free widths, while the finite-width balanced symmetry has the stated compatibility restriction.
