# Review of actual endpoint density transport

Review date: 2026-10-08. **PASS for the complete saved source (1)–(18).** The `tilted_slab_gluing` reviewer read the actual [endpoint density source](endpoint-density-susceptibility-transfer.md) in full and independently reconstructed its row norm constants, finite-volume Rényi calculation, canonical bounded-source passage, opposite-endpoint transport, and plane and slab cancellation windows. The accepted [weighted comparison interface](../work/weighted-line-response.md#finite-positive-comparison) was checked directly; its underlying proof and the established matching-law fluctuation results were not rerun. No correction was needed.

## Exact finite-row norm

The physical coupling increment is \(g_i=2\beta(t-s)\) on \(m=2N+1\) rungs. The inherited Hilbert–Schmidt estimate therefore gives
\(\mathcal H(g)^2\le4b^2q^2\|g\|_2^2=16\beta^2b^2q^2md^2\), including the factor four for the two endpoint labels at each rung.

For the Schur estimate, a row indexed by \(i\) has scalar sum \(H_{N+i+1}+H_{N-i+1}-1\), maximized at \(i=0\). This is \(h_N=2H_{N+1}-1\). Each row has two endpoint labels to sum, and \(|g_i|=2\beta d\), so its weighted sum is bounded by \(4\beta b h_Nd\). Symmetry of the nonnegative kernel then proves the operator norm bound in (6). The harmonic bound \(h_N\le1+2\log(N+1)\) is valid as stated.

## Rényi coefficient and canonical passage

The original baseline at amplitude \(s\) remains critically dominated, including \(s=0,1\). For the finite-volume auxiliary tilt, the inherited curvature bound is
\(\psi''(\lambda)\le\mathcal H(g)^2/[2(1-\alpha r(g))^2]\)
throughout \(0\le\lambda\le\alpha\), provided \(\alpha r(g)<1\). The proof does not assume that these auxiliary couplings stay in the original interval.

In the exact identity for \(\psi(\alpha)-\alpha\psi(1)\), the two nonnegative integration kernels have masses \((\alpha-1)/2\) and \((\alpha-1)^2/2\). Their sum is \(\alpha(\alpha-1)/2\). After division by \(\alpha-1\), this gives the coefficient \(\alpha\mathcal H(g)^2/4\) in (8). At order two, \(2r(g)\le\eta_N(d)\), and substitution of the Hilbert–Schmidt bound gives exactly
\(8\beta^2b^2q^2md^2/[1-\eta_N(d)]^2\).

The limiting operation is legitimate at saturated amplitudes: \(e^Y\) and \(e^{\alpha Y}\) are bounded cylinder observables for the fixed finite source, evaluated in the original admissible baseline. Their canonical limits determine the likelihood moment directly. No Gibbs state at the doubled or outward amplitude is invoked. Repeating the argument from baseline \(t\) with increment \(-g\) proves the reverse orientation with the same norms. Conditional expectation of the complete likelihood onto any observation sigma-field and conditional Jensen prove (5), including infinite observations. The separate treatment of \(d=0\) is correct.

## Actual opposite endpoint

For (11), the density \(dP_t/dP_s-1\) is paired with \(U_{N,s}-P_sU_{N,s}\) under \(P_s\). The density norm is the actual endpoint chi-square norm from (5), giving precisely \(T_N\sqrt{e^{\mathfrak D_N(d)}-1}\). Throughout this calculation, the susceptibility is the function computed at amplitude \(s\), and the transporting law is the opposite uniform endpoint \(P_t\).

The uncentered density paired with \(U_{N,s}-\mathcal V_{N,s}\) proves (12) using \(\mathcal V_{N,s}\ge2\beta^2\operatorname{sech}^2(6\beta)m\). Alternatively, total variance gives the exact mean displacement \(P_sU_{N,s}-\mathcal V_{N,s}=-I_N(s)\). Combining it with (11) yields the retained Fisher loss in (13), with the accepted bound \(I_N(s)\le4L_N\). Neither formula replaces the conditional susceptibility by one computed in a different law.

## Window and slab

The prefactor \(T_N/v_N^{\min}\) is \(O_{\beta,K}(m^{-1/2}[1+\log m]^{3/2})\). Criterion (14) thus gives the exponent \(-\epsilon/2\) in (15). In the sufficient regime (16), \(\eta_N(d_N)=O((\log m)^{3/2}/\sqrt m)\to0\), and the leading coefficient of \(\log m\) in \(\mathfrak D_N(d_N)\) is \(8\beta^2b^2q^2\gamma<1\). A fixed positive margin follows uniformly over all admissible baseline amplitudes, including pairs approaching saturation.

The density bound is independent of the observed region, so both slab estimates in (17) follow by the same pairings. Under (18), \(h\le\log m/(8\beta)\) whenever the condition is nonempty. The existing logarithmic-thickness estimate therefore bounds the slab prefactor by a model constant times \(e^{4\beta h}\sqrt m[1+\log m]^{3/2}\). The product of this thickness factor and the density factor has exponent \((8\beta h+\mathfrak D_N(d))/2\). Criterion (18) gives the same vanishing rate as (15). No comparability of \(N-h\) and \(N\) is needed for that bound; the accepted slab theorem already covers all \(h<N\).

All eighteen equations pass. The result supplies actual opposite-endpoint bulk cancellation in the explicit shrinking-amplitude regime, while paying an extensive \(O(Nd^2)\) density exponent. Its scope correctly excludes an improved endpoint-entropy window, a fixed-strength endpoint estimate, and an infinite homogeneous-source density. Only this independent review note was written; no canonical theorem, navigation file, numerical scan, or commit was changed.

## Variance refinement audit

**PASS for the subsequently saved additions (8a)–(8c) and their window paragraph.** The actual revised source was read, including the explicit integer domains for \(N\) and \(h\). Its original (1)–(18) remain consistent with the preceding audit.

The finite row potential is exactly \(a(g)=2\beta d h_N\). Hence, for \(0\le\lambda\le2\),
\(4ba(g)\lambda\le16\beta bdh_N=2\eta_N(d)\le1/2\).
This verifies the hypothesis of the accepted weighted third-derivative estimate, with bound
\(C_{\rm sum}(2b)\|g\|_\infty\|g\|_2^2=(2\beta)^3C_{\rm sum}(2b)md^3=c_3md^3\).

Subtracting \(\psi''(0)=d^2\mathcal V_{N,s}\) from the second derivative costs at most \(c_3md^3\lambda\). The normalized first moment of the two positive Rényi kernels is
\[
\frac{(\alpha-1)\int_0^1v^2\,dv+\int_1^\alpha(\alpha-v)v\,dv}{\alpha-1}
=\frac{\alpha(\alpha+1)}6.
\]
Their normalized mass remains \(\alpha/2\). These two constants give exactly the full-law expansion (8b), for every \(1<\alpha\le2\), and give remainder coefficient one at order two. The reverse expansion correctly uses the variance in its own baseline law. The passage again concerns bounded finite-source moments in an original admissible canonical law.

The inherited physical variance bound \(\mathcal V_{N,u}\le C_E m\) proves (8c) in both observed orientations by data processing. The source correctly limits the two-sided expansion to the complete physical laws; it does not claim an observed expansion with the projected Fisher information. Every earlier order-two transport bound can use the minimum of the two valid upper budgets under \(\eta_N(d)\le1/4\).

In the stated shrinking regime, \(md_N^3=O((\log m)^{3/2}/\sqrt m)\to0\) and \(\eta_N(d_N)\to0\). Thus \(\gamma<1/C_E\) supplies a fixed strict margin for the refined order-two budget, exactly as claimed. No correction to the actual refinement or its scope was needed.
