# Independent review of the wired finite checker

Ising 3.3.9, second research batch. Reviewer: magnetic-source branch. This is a static review of the complete [checker](../check/wired_response.py), its [saved result](../output/wired-response-check.json), the complete [manuscript](../work/wired-response.md), and the [author handoff](symmetric-boundary.md). These are working-tree artifacts of this batch; the read-only source intake baseline is main `74cbd4b46942c393345d1d760e64bcfbc5b38af8`.

## Decision

The rational assertion directions and the use of the partition-function ratio are correct for the supplied cases. No concrete checker defect was found. The checker and both written scope statements accurately distinguish the sampled finite identities from the analytic proof of the full response envelope. No previously passed test suite was rerun, and none of the reviewed files was modified.

The exact assertion involving the boundary mean is

\[
0\le m_A^{\mathrm{sw}}(h)-m_A^{\mathrm f}(h)
\le B_A T(h),\qquad
T(h)=\frac{Z_+(h)-Z_-(h)}{Z_+(h)+Z_-(h)}=\tanh\alpha(h).
\tag{WC1}
\]

The code does **not** directly assert either

\[
T(h)\le\tanh(hB_A)
\quad\text{or}\quad
m_A^{\mathrm{sw}}(h)-m_A^{\mathrm f}(h)
\le B_A\tanh(hB_A).
\tag{WC2}
\]

The missing link in a direct finite numerical check is supplied in manuscript WR15 by the analytic bound \(0\le\alpha'(s)\le B_A\) for **every** \(s\in[0,h]\), together with \(\alpha(0)=0\). Integrating gives \(\alpha(h)\le hB_A\), and increasing \(\tanh\) then proves WC2. Checking \(\alpha'\) at three positive fields does not by itself establish that integral bound. The script docstring and the handoff's verification record already state this separation explicitly; manuscript §9 claims finite calibration of the two DSS bounds and the mixture identity, not direct numerical certification of WC2.

## Rational Gibbs weight

The parameters in the code are \(q_e=e^{2J_e}\) and \(r=e^{2h}\). For integer weights \(w_i\), the mass actually enumerated is

\[
\prod_e q_e^{\mathbf1\{\sigma_i=\sigma_j\}}
r^{\sum_iw_i\mathbf1\{\sigma_i=+1\}}
=\exp\!\left(\sum_eJ_e+hW\right)
\exp\!\left(\sum_eJ_e\sigma_i\sigma_j+hM\right),
\quad W=\sum_iw_i.
\tag{WC3}
\]

The prefactor is independent of the spin configuration. Therefore all normalized moments returned by `finite_law` are the physical Ising moments. All sampled \(q_e,r\) and all powers used by the supplied sources are rational, and the computation remains in `Fraction` arithmetic.

For the two pinned ghost calculations, the graph, its couplings, the source weights and \(h\) are identical; the ghost weight is zero. The prefactor in WC3 is consequently the same for the plus and minus pin. It cancels from the ratio defining `tanh_alpha`. There is no unmatched pin-dependent constant or missing \(e^{hW}\) factor in WC1. Normalized moments are also used for comparisons between different graphs, so their different spin-independent prefactors do not affect those comparisons.

One must not identify the derivative of the code's unnormalized `z` with the physical source mean without removing the prefactor: \(\partial_h\log z_{\rm code}=m+W\). The current checker does not make that substitution. It obtains each mean directly from its normalized first moment.

The use of rational weights is a property of the supplied integer-weight cases. This enumeration is not a general exact-arithmetic implementation for an arbitrary real smooth source.

## Mapping of the positive-field assertion

Let \(b\) denote the deterministic plus-boundary field on the internal graph, and let \(m_\pm=m[hw\pm b]\). Spin flip gives \(m[hw-b]=-m[b-hw]\). The code quantities consequently match manuscript WR13–WR16 as follows.

| Code quantity or assertion | Exact mathematical content |
|---|---|
| `mp`, `mm` | \(m[hw+b]\), \(m[hw-b]\), with the common physical positive source tilt |
| `qp = (mp + mm) / 2` | \(q'(h)=(m[b+hw]-m[b-hw])/2\) |
| `ap = (mp - mm) / 2` | \(\alpha'(h)=(m[hw+b]-m[hw-b])/2\) |
| `0 <= qp <= mf` | The first DSS comparison, with its FKG lower sign, at the sampled \(h\) |
| `0 <= ap <= boundary_mean` | The second DSS comparison and its FKG lower sign, at the sampled \(h\) |
| `0 <= tanh_alpha <= 1` | Nonnegative tilted ghost mean; it does not bound that mean by \(\tanh(hB_A)\) |
| `mw == qp + ap * tanh_alpha` | The tilted two-component mixture derivative identity |
| `0 <= mf <= ma <= mw <= mp` | Free / actual finite graph / symmetric wired / pinned-plus response sandwich |
| `0 <= mw - mf <= boundary_mean * tanh_alpha` | WC1, combining the sign and derivative bounds with the mixture identity |

In particular, the ghost is not assigned probability one half after the source tilt. The correct pin probabilities are \(Z_\pm/(Z_++Z_-)\). The full mixture identity can also be checked directly as

\[
\frac{Z_+m_++Z_-m_-}{Z_++Z_-}
=\frac{m_++m_-}{2}
+\frac{m_+-m_-}{2}\frac{Z_+-Z_-}{Z_++Z_-}.
\tag{WC4}
\]

The two DSS assertions are distinct uses of the source theorem: the first has background \(b\) and perturbation \(hw\), and the second has background \(hw\) and perturbation \(b\). No derivative of an inequality between generating functions is taken in the checker. The root's source/proof review handles the universal theorem underlying those finite calibrations.

WC2 could in principle also be calibrated by exact arithmetic in these rational cases. If \(B_A=a/d\ge0\) in lowest terms, then \(h=\frac12\log r\) gives

\[
T\le\tanh(hB_A)
\iff \frac{Z_+}{Z_-}\le r^{a/d}
\iff \left(\frac{Z_+}{Z_-}\right)^d\le r^a.
\tag{WC5}
\]

This is an exact rational comparison, although its integer exponents may be prohibitively large. WC5 is a possible future extension, not an assertion in the present script and not a calculation performed in this review. No extension is required to support the present, accurately limited calibration claim.

## Graph operation and zero-field assertion

`source_comparator` preserves internal edges and replaces each family of crossing edges at an interior vertex by one ghost edge with parameter

\[
q_{x\mathfrak g}=\prod_{y\notin A}q_{xy}
=\exp\!\left(2\sum_{y\notin A}J_{xy}\right).
\tag{WC6}
\]

Multiplication of the `q` parameters therefore implements addition of the crossing couplings. The star example has three crossing bonds at its center and exercises a quotient edge of parameter \(q^3\). Edges entirely in the exterior are absent from the quotient calculation, as required after all exterior spins are identified: their energies are then spin-independent constants. The extra ghost has source weight zero.

The numerical samples compute the finite quotient directly and compare its response with the original finite graph. They do not separately simulate a large finite exterior tree coupling or its limit as that coupling tends to infinity. They also do not use a second independent constructor for the quotient. The algebra of WC6 was checked statically here; the sample's parallel-edge coverage should be understood in that precise sense.

At zero field the assertions are

\[
0<v_A\le V_H\le V_A^{\mathrm{sw}}\le v_A+B_A^2,
\qquad
V_A^{\mathrm{sw}}=\operatorname{Var}_A^+(M)+B_A^2.
\tag{WC7}
\]

The second raw moments of the free, actual free and symmetric wired graphs equal their variances by spin-flip symmetry. The plus-pinned variance is correctly centered by subtracting \(B_A^2\). Thus the code neither substitutes a plus raw second moment for a centered variance nor reverses the final GHS direction. Its equality and final inequality together imply \(\operatorname{Var}_A^+(M)\le v_A\).

The additional fourth-moment assertion is only

\[
E_A^{\mathrm f}M^4\le E_HM^4\le E_A^{\mathrm{sw}}M^4.
\tag{WC8}
\]

It concerns untruncated fourth moments. It does not calibrate monotonicity of \(3V^2-EM^4\), of that quantity divided by \(V^2\), or of any positive limiting fourth amplitude.

## Exact coverage

The saved JSON reports `PASS`. Its counts and record dimensions agree with the loop structure; this review read the saved output without invoking `run()`.

| Coverage item | Present sample |
|---|---|
| Graph family | Path on 7 vertices; cycle on 8; ladder on 8; cube on 8 with a face retained; star on 7 with three crossing edges at one interior vertex |
| Original coupling | Three uniform choices \(q=e^{2J}\in\{3/2,2,3\}\) in each graph |
| Source | Three nonzero weights \(1,2,1\), total weight \(W=4\), at the specified sites of each graph; other weights zero |
| Zero field | \(r=1\), giving 5 graphs × 3 couplings = 15 graph/parameter cases |
| Positive field | \(r=e^{2h}\in\{3/2,2,3\}\), giving 45 graph/parameter/field cases |
| Mixture identity | 45 cases, the same positive-field grid |
| DSS pair | 45 pairs, the same positive-field grid; each pair contains the two distinct scalar comparisons in the table above |
| Exterior source rejection | One call with source weights \([1,1]\) and \(A=\{0\}\), which must raise `ValueError` |

The 15 zero-field cases include both WC7 and WC8. Counts label parameter cases, rather than independently sampled theorems or individual `assert` statements. The positive-field inequalities share enumerated inputs and are algebraically related.

The final one-edge counterexample is an exact algebraic calibration, not another `finite_law` enumeration: at \(q=2\), the code substitutes \(\tanh J=(q-1)/(q+1)=1/3\) and compares the true local slope \(4/3\) with the incorrectly source-free-ghost slope \(1\). The local slope formula follows directly from the two-spin zero-field covariance \(\partial_h E\sigma_x=E[\sigma_x(\sigma_x+\sigma_y)]=1+\tanh J\). This confirms the stated reason for rejecting an exterior source; it does not test the corrected exterior-source formula WR27 at positive fields.

The checker supplies no numerical coverage of continuous field intervals, negative source fields, arbitrary signed or real-valued sources, a critical coupling enclosure, an outer free-volume limit, a growing three-dimensional source, or the star-family limit used to discuss sharpness. The saved JSON stores the sampled responses and variance bracket, but not all underlying partition functions, plus-centered variances or fourth moments. It is a reproducible test report tied to the script, not a standalone witness for every assertion with the script removed.

## Snapshot and continuation

The following SHA-256 digests identify the reviewed working-tree contents.

| File | SHA-256 |
|---|---|
| `check/wired_response.py` | `c8e5bf98a4485eaf5e1d446d00637bd29efd73c1ed01f168daee62ea3329ffca` |
| `work/wired-response.md` | `2f3086480a37dbb18811c0c55cd7ed8f5d8bac2febd1837189606e14419870bb` |
| `msg/symmetric-boundary.md` | `dbae17302531ab7b8b265e26edd30f66f6fb7b1c911e7bc35be5e06319a5650b` |
| `output/wired-response-check.json` | `333517b9ed41a4392724a1eceb3637f44f1cdbb9c13cbec62e35d2c89af47c96` |

No additional test run is needed for the current claim. A future claim of direct exact numerical validation of the full \(B_A\tanh(hB_A)\) envelope would require an added comparison such as WC5 or a certified enclosure, with its own recorded coverage. The present result remains a finite algebra and direction calibration supporting the separately written analytic proof; it provides no original-model scale amplitude.
