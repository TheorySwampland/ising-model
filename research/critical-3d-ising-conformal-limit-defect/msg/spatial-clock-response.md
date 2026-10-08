# Spatial clock-response handoff

Research date: 2026-10-08. Baseline: de1a55d. The requested extra-position decay is proved for nonnegative backgrounds, and a separate source-flow estimate screens positive character responses by an actual active-edge event. A graph-uniform product of two energy-covariance envelopes is disproved. The Gaussian cycle inequality for arbitrary signed multicyclic graphs, including the frustrated straight-rung path, remains open.

## Positive spatial theorem

The new canonical [spatial energy theorem](../work/spatial-energy-response.md) proves, on every finite free zero-field ferromagnetic graph,

\[
|\operatorname{cum}(E_1,E_2,E_3)|
\le
\sum_{\text{eight cyclic matchings}}
G(\cdot,\cdot)G(\cdot,\cdot)G(\cdot,\cdot).
\]

The coefficient is one and is optimal. All six endpoint slots remain visible; repeated or absent probe edges and zero couplings are allowed. There is no local \(\coth\) factor or defect partition normalization loss.

The proof is short. The exact two-character formula writes an energy covariance as \(c_--c_+\) and its two-propagator envelope as \(c_-+c_+\). Positive clock monotonicity gives

\[
|\partial_3(c_--c_+)|
\le\partial_3(c_-+c_+).
\]

Differentiating the two products of spin correlations and applying the established coefficient-one energy comparison yields precisely the eight Gaussian cycles. This is a spatial third-cumulant theorem, rather than another bound which charges only a local constant for the third insertion.

For the straight transverse row in any nonnegative critically dominated background, \(B=\max\{1,2K_{\rm IR}\}\) gives

\[
|\operatorname{cum}(E_i,E_j,E_k)|
\le
\frac{8B^3}
{(1+|i-j|)(1+|j-k|)(1+|k-i|)}.
\]

The double kernel sum is exactly \(\pi^2+1\). Therefore the absolute third-cumulant row sum is at most \(C_3=8B^3(\pi^2+1)\). In particular, two nonnegative critically dominated row profiles satisfy

\[
\|\mathsf C_{J^{(1)}}-\mathsf C_{J^{(0)}}\|_{\ell^2\to\ell^2}
\le C_3\|J^{(1)}-J^{(0)}\|_{\ell^\infty}.
\]

The canonical proof treats finite changes first, then passes through finite-support quadratic forms and uniqueness. It does not assert operator-norm convergence of truncations or transfer this Lipschitz bound to the frustrated path. No infinite line-pressure derivative is asserted.

## Exact obstruction and signed scope

The [positive-cycle obstruction](spatial-energy-obstruction.md) rules out every graph-uniform inequality

\[
|\operatorname{cum}(E_1,E_2,E_3)|
\le C(H_{12}H_{23}+H_{12}H_{13}+H_{13}H_{23}),
\]

where \(H_{ij}\) is the ordinary two-propagator energy envelope. On a cycle of length \(3L\), with fixed tangent \(t\) and three equally spaced probe edges, the cumulant has order \(t^{3L-3}\), whereas that energy-tree sum has order \(t^{4L}\). The ratio diverges as \(t^{-L}\). The same family has the correct Gaussian-triangle scale and makes its universal coefficient at least one.

The obstruction has a cubic realization with fixed \(J=\beta_c\) on the cycle and zero couplings elsewhere. Its reference is the same positive cycle. It does not refute an energy-tree bound stated only with the larger fully coupled critical \(G_c\).

The [signed-cycle proof](signed-cycle-three-energy.md) also establishes the coefficient-one Gaussian triangle bound for three actual edges of an arbitrary signed unicyclic graph. Repeated probes satisfy the same bound on every signed graph. The cyclic calculation keeps the frustrated denominator, then controls it by an exact routing lower bound and a scalar convexity inequality. It is not a proof for general signed multicyclic graphs.

Moreover, the signed version of the stronger intermediate derivative inequality is false. The [analytic note](spatial-energy-analytic.md) gives a frustrated triangle with coupling magnitude \(\log3\): its absolute third edge cumulant is \(137781/226981>1/2\), while the positive-reference derivative of the crossing-product sum is \(1661/9261<1/5\). Thus a signed extension cannot simply differentiate the existing normalized comparison. This example does not refute the final eight-cycle envelope.

## Positive flow screening

The separately audited [source-flow theorem](clock-flow-screening.md) expands the positive clock edge weight as

\[
e^{2J_e\cos\theta}
=\cosh^2J_e
\left[1+t_e e^{i\theta}+t_e e^{-i\theta}+t_e^2e^{2i\theta}\right].
\]

The normalized character is the ratio of a positive \(\mathbb Z_4\) charged-flow sum to its vacuum sum. For a charge \(p\), let \(K_p\) be the union of occupied components meeting its nonzero source charges. If \(c_p>0\) and \(J_e>0\), then

\[
0\le\partial_e\log c_p
\le2[\coth J_e-G_J(e)]\,
\mathbb P_p(e\text{ carries nonzero flow in }K_p).
\]

Conditional on \(K_p\), the exterior law is an unrestricted vacuum flow on the induced complement. Its mean edge degree is bounded by the full vacuum mean
\(2t_e[G_J(e)-t_e]/(1-t_e^2)\).
Subtracting that mean before estimating the interior degree preserves the normalization and yields the sharp active-edge coefficient.

Four distinct \(+1\) charges necessarily occupy one component modulo four; they need no additional connectivity conditioning in this representation. General charges can split, which is why the union definition is retained. Neutral bridge appendages contribute exactly zero response. Neutral cycles can still lie in the source component, so this is not automatically a minimal connecting subgraph.

The theorem also gives a positive three-energy envelope with the two character masses multiplied by their respective active-source-edge probabilities. The [flow review](clock-flow-screening-review.md) checks exact one-edge sharpness, zero cases, repeated charges, and finite nonnegative source mixtures. Quantitative escape or an infinite source-flow law requires an additional identification; the parallel four-charge investigation handles that interface. No signed source-flow positivity is claimed.

## Verification

The positive finite theorem and cycle obstruction received independent reciprocal actual-file audits. The [canonical review](spatial-energy-response-review.md) checks the full spatial theorem, exact row sum, and positive-profile operator passage. The [signed-cycle review](signed-cycle-three-energy-review.md) checks the separate signed finite theorem. The flow statement has the independent review linked above. The synthesis author reconstructed these arguments directly; the bulk team independently recovered the positive eight-cycle proof.

No numerical scan, proof re-audit of the earlier coefficient-one theorem, navigation edit, or commit was performed. The remaining signed spatial comparison is stated as a problem, not inferred from the positive result.
