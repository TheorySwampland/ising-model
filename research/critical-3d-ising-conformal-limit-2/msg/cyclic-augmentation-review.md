# Review of cyclic augmentation

Date: 2026-10-06. Reviewed [cyclic-augmentation.md](cyclic-augmentation.md) in full after independently reconstructing its leaf projection, cumulant transformation, repeated-label estimate, and ratio bound. This is a separate mathematical review; no new search, numerical scan, or subagent was used for this review. No mathematical gap was found in the stated results.

## Leaf identity

The source consists of \(n=\sum_i k_i>0\) distinct unit-weight leaves attached to an arbitrary finite zero-field ferromagnetic core, with integer \(k_i\ge0\). The original core source is \(k\), and all induced or projected core quantities retain the original core couplings. Summing out the leaves at zero external field leaves the core Gibbs marginal unchanged.

The conditional moment-generating function and its displayed expansions give exactly

\[
V=n(1-r)+rU,
\qquad
D_{\mathrm L}=r^2D+2(1-r)[n(1-3r)+4rU].
\]

The fourth-cumulant cross term has the required coefficient \(8r(1-r)U\) in the defect. Since \(U\ge n\), the additional term in \(D_{\mathrm L}\) is nonnegative, proving \(\delta_{\mathrm L}\ge\eta^2\delta\), with \(\eta=rU/V\).

The current projection correctly retains repeated endpoints. For parent \(i\), the \(k_i(k_i-1)\) distinct ordered leaf pairs contribute \(rk_i(k_i-1)/V\) to core entry. The \(k_i\) repeated pairs contribute another \(rk_i/V\), since their even-even leaf bridge opens with probability \(r\). This supplies \(rk_i^2/V\), exactly the missing diagonal of the core source-pair law. Conditional on core entry, the projected component therefore has law \(Q_k\); each specified singleton leaf has mass \(s=(1-r)/V\).

The one-visit formula gives \(p_a=(1-r+rF_i)^2/V\) for a leaf with parent \(i\). Two core-reaching components collide exactly when their core projections do, so

\[
A_{\mathrm L}=\eta^2A+2s\sum_a p_a-ns^2.
\]

Expanding this identity and subtracting the checked defect formula gives exactly

\[
A_{\mathrm L}-\delta_{\mathrm L}
=\eta^2(A-\delta)+\frac{2r^2(1-r)}{V^2}
\sum_i k_i(F_i-1)^2.
\]

## Repeated-label estimate and ratio

The formal-label count remains valid when distinct formal labels occupy the same physical vertex. The four repeated-label multiplicity types have precisely the coefficients \(2,8,6,12\) displayed in the note. Writing \(X=\sum_i k_i(F_i-1)^2\), their total can equivalently be expressed as

\[
D_{\mathrm{rep}}
=12X+2U+6\sum_{a\ne b}H_{ab}(1-H_{ab})
\ge12X+2U.
\]

All omitted four-distinct-formal-label defects are nonnegative by the finite four-spin inequality. Thus \(D\ge12X+2U>0\). In particular the division by \(\delta\) is justified.

Equation (8) then has the correct coefficient \((1-r)/3\). To check equation (9) explicitly, divide (8) by \(\delta_{\mathrm L}\):

\[
\frac{A_{\mathrm L}}{\delta_{\mathrm L}}-1
\le
\frac{\eta^2\delta}{\delta_{\mathrm L}}
\left(\frac A\delta-1+\frac{1-r}{3}\right)
\le\frac A\delta-1+\frac{1-r}{3}.
\]

The second step uses both \(\eta^2\delta\le\delta_{\mathrm L}\) and \(A\ge\delta\), so its bracket is nonnegative. The bound controls one leaf layer uniformly in its size. It proves neither preservation of factor two nor a bound uniform over arbitrarily many layers.

At \(t=0\), conditioning on core entry is correctly avoided: the \(n\) independent source leaves give \(A_{\mathrm L}=\delta_{\mathrm L}=1/n\). The stated identities have the corresponding continuous interpretation.

## Pointwise obstruction and scope

The complete-graph example in equation (10) is correct. At fixed coupling one, every nonconstant configuration has at least \(N-1\) disagreeing edges, so the total relative nonconstant weight is exponentially small after summing at most \(2^N\) configurations. This yields \(v_N=N^2(1+O(e^{-cN}))\), and exchangeability gives the singleton hit probability \(v_N/N^2\to1\). Keeping coupling one in the induced graph gives the deletion loss \(1-v_{N-1}/v_N\sim2/N\). The singleton is a possible cluster value with the strictly positive mass displayed in the note. Hence the claimed graph-uniform pointwise comparison fails, while \(\delta_w\to1\); this is not a counterexample to an integrated transfer bound.

The reviewed note keeps the original nonnegative same-source endpoint average, including repetitions. Its inherited switching, one-visit, and four-spin sign inputs are identified separately from its new calculations. The conclusions exclude the stated single-layer amplification mechanism and the proposed pointwise comparison. They leave the general cyclic-graph transfer constant, the critical lattice fourth defect, and the scaling-limit and conformal requirements unresolved. No numerical evidence or formal certification is asserted.
