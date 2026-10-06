# Independent review of microscopic rounding stability

Reviewed 2026-10-06. Read the complete [microscopic-rounding-stability.md](microscopic-rounding-stability.md), SHA-256 `6082627d4eb260cdb473b9110fc272d231ddb0be9dbe9740a326ae256482ab18`, and rechecked the additive estimate and concluding scope in the inherited two-point regularity note. The new deductions pass. They apply to the homogeneous nearest-neighbor critical free state on \(\mathbb Z^3\), after its stated infinite-volume passage, not uniformly to arbitrary finite volumes, temperatures, or deleted domains.

## Relative estimate

MMS gives \(G(x)\ge f(\|x\|_1)\ge f(3n)>0\), with \(n=\|x\|_\infty\). Thus dividing the additive estimate by \(G(x)\) has the direction stated. For \(n\ge16\), \(\ell=\lfloor n/8\rfloor\) satisfies all three rounding inequalities used in the proof. Monotonicity then gives
\[
\frac{f(\lfloor n/4\rfloor)}{f(3n)}
\le\frac{f(2\ell)}{f(48\ell)}.
\]
The log-convex interpolation parameter is exactly \(1/47\). Equivalently,
\[
\frac{f(2\ell)}{f(48\ell)}
\le
\left(\frac{f(\ell)}{f(48\ell)}\right)^{46/47}
\le C\ell^{46/47}.
\]
The numerator uses the upper \(k^{-1}\) estimate and the denominator the lower \(k^{-2}\) estimate. Multiplying by \(16/n\) proves the stated \(Cn^{-1/47}\) bound. This does not assume a target scaling exponent or comparable correlations at two fixed multiples of a scale. Finitely many remaining sites at \(2\le n<16\) have positive denominators and can be absorbed into one constant.

The inputs have the correct provenance. The additive estimate is inherited from the pinned peer file at commit `34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3`, blob `feeed3f71dea7f89689c7b3020a0ed07681ef4dd`. Its proof uses positive spectral measures for finite transverse tests and MMS, avoiding the problematic displayed relative ratio in ADC (5.45). The axial critical bounds, integer-separation log convexity, and dimension/model fit were independently checked in [review-uniform-bridge-escape.md](review-uniform-bridge-escape.md). The older peer note states the additive bound, normalized compactness, and conditional pointwise upgrade; it does not state this unconditional relative one-step estimate. The present note correctly credits the inherited part and identifies the interpolation as the added deduction.

## Translation budget

A coordinate path of length \(\|h\|_1\le n/2\) keeps every anchor at norm at least \(n/2\). Consequently every relative step is bounded by \(C(n/2)^{-1/47}\), uniformly in path direction. For all sufficiently large \(n\) this is at most \(1/2\), so the logarithm inequality applies to both signs of a step. Summing logarithmic increments proves (5), including the trivial case \(h=0\).

Its stated uniform corollary can be read precisely as follows: for any deterministic budget \(b(n)=o(n^{1/47})\), the supremum of
\[
\left|G(x+h)/G(x)-1\right|
\]
over \(\|x\|_\infty=n\) and \(\|h\|_1\le b(n)\) tends to zero. The earlier length restriction is automatic eventually. Bounded rounding is a special case. No conclusion for all sublinear budgets or for a scale doubling follows.

## Four-point uniformity

Fix the rounding bound \(K\). Translate the endpoint currently being moved to zero and, if needed, exchange labels within its pair. Both its old and new positions are in the fixed window \(\Lambda_{\lceil K\rceil}\). Panis's theorem chooses one \(N=N(K,\epsilon)\) uniformly over these positions and all partners outside its outer window. All remaining endpoints in any intermediate configuration have distance at least \(R-O(K)\) from this origin.

For this fixed \(N\), equations (10) and (U7) of the annealed note give a bound of the form
\[
\epsilon+
C|\partial_{\rm in}\Lambda_{N+1}|
  (R-O(K)-N-1)^{-1/191}.
\]
This is uniform over all configurations with the required minimum distance, without any comparability assumption between their different pair distances. First letting \(R\to\infty\) and then \(\epsilon\downarrow0\) proves the one-endpoint statement. Changing an endpoint of the second pair is legitimate by exchange of the two independent currents; within-pair exchange is also harmless by the symmetric cumulant formula. Four sequential changes give (6). The minimum separation remains positive for all intermediate configurations once \(R\) is large enough.

The compact separated continuum application has \(R\ge c/a-O(1)\), so its supremum claim follows directly. It compares two bounded rounding conventions along the same meshes. It neither provides a channel subsequence in the first place nor relates different mesh subsequences. The qualitative source-change input supplies no explicit modulus for (6), even though the bridge term has a power bound. The stronger relative control on the individual two-point factors does not change that fact.

No mandatory correction was identified. These are analytic consequences of the stated lattice inputs; a finite regression test would not certify their critical or uniform limiting assertions.
