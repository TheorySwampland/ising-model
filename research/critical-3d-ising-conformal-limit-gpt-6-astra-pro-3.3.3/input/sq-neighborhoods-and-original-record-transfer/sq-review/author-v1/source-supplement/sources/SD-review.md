# Independent review of the response scale density

Unit: Ising 3.3.7. Batch: 004. Reviewer: cluster-flow contributor. Author under review: root. Verdict: **PASS**.

Reviewed manuscript: [scale-density.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/scale-density.md), complete Sections 1–8, including (SD1)–(SD26). SHA-256 checked after the complete reading:

```text
09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1
```

The reviewer did not develop the scale-density argument. Before review, the coordinator communicated its intended susceptibility-ratio conclusion because it is useful in the reviewer's separate ordinary-FK concentration result. This review reconstructs the complete displayed proof, rather than accepting that communicated conclusion. The ordinary-FK concentration theorem is not a premise of the manuscript under review.

## 1. Positive covariance and the exact factor eight

For finitely supported complex coefficients, the covariance sequence is positive definite by the variance of the corresponding spin sum. Its Herglotz representation is a finite nonnegative torus measure of total mass one. The Gaussian summation in SD9 is absolutely convergent, since \(0\le G\le1\), so using the spectral representation term by term is legitimate even though \(G\) is not summable.

The Fourier normalization was independently checked. With \(g_N(z)=e^{-|z|^2/(4N^2)}\), Poisson summation gives the prefactor \((2\sqrt\pi N)^3\), and exponent \(-N^2|k+2\pi m|^2\). Replacing \(N\) by \(2N\) multiplies the prefactor by eight and decreases every nonnegative exponential term. Hence the pointwise upper bound is exactly eight. This is a bound on the Fourier kernels, not a false pointwise comparison of the real-space Gaussians by eight. Integration against the positive spectral measure gives SD10. Monotonicity of \(\Xi\) uses the separate fact \(G\ge0\).

On \(|z|_\infty\le r\), the Gaussian weight is at least \(e^{-3/4}\). This verifies SD11 and the direction of the comparison in SD12. The inherited shell bound and \(\lfloor N\rfloor\ge N/2\) give the stated \(c_*=e^{-3/4}/(12\tanh\beta_c)\). No critical exponent, reflection-positivity bound, or sharp-ball doubling estimate was inserted.

## 2. Actual source normalization and its domain

The square completion in Section 3 is exact, including the shift \(z_\ell/2\). The lower one-dimensional bound follows from at least \(2N-1\ge N\) lattice points in the length-\(2N\) interval and the factor \(e^{-1}\). Unimodality supplies the integral-plus-two upper bound for arbitrary shifts, not just integer centers. This proves uniform constants for every real \(N\ge1\).

Tonelli applies to the convolution formula for \(V_N\), because its coefficients and correlations are nonnegative. The resulting estimates are \(V_N\asymp N^3\Xi(N)\), \(\sum w_N^2=O(N^3)\), and the two coefficient bounds in SD14. Since \(\Xi(N)\ge cN\), the maximum coefficient squared and the inherited diagonal correction are \(O(N^{-4})\). The ratio \(V_{\sqrt2N}/V_N\) uses only these constants, monotonicity of \(\Xi\), and SD10.

Every Gaussian coefficient sequence is in \(\ell^1\) at each fixed real scale. The manuscript retains the same infinite critical state and invokes the already reviewed fixed-source extension of the local correction estimate. It does not exchange a diverging source scale with a new finite-volume dynamics limit. No new issue was found at that domain boundary.

## 3. Strict records and positive logarithmic lower density

The proof needs an upper bound on each logarithmic increment, but no positive lower bound on each individual increment. The distinction was checked explicitly. From \(0\le s_j-s_{j-1}\le3\) and \(s_j\ge j+\log_2c_*\), a strict new maximum of \(h_j=s_j-\eta j\) raises its running maximum by at most \(3-\eta\). Non-record indices contribute exactly zero increase. Summing proves SD17 with its finite additive constant and denominator \(3-\eta\).

For a strict record \(j\), \(h_i\le h_j\) for every preceding index, including \(i=0\). Rearrangement gives SD18. The half-open intervals in SD19 are disjoint. For \(2^J\le R<2^{J+1}\), intervals with indices at most \(J-1\) are wholly counted; losing the one possible final interval does not affect the limiting lower density. The resulting lower bound is precisely \((1-\eta)/(3-\eta)\), not an ordinary spatial density.

For real \(1\le r\le2^j\), \(i=\lceil\log_2r\rceil\) obeys \(0\le i\le j\). The two rounding losses are \(2^i\le2r\) and \(N<2^{j+1}\), giving the factor \(4^\eta\) in SD20. For \(2^j<r\le N\), monotonicity and \(r/N>1/2\) suffice. All real scales inside the selected intervals are covered. No claim of bounded gaps follows, and the deterministic example in Section 7 correctly has arbitrarily long strictly decreasing stretches of \(h_j\), while maintaining \(s_j\ge j\).

The record-counting proof is complete in the manuscript. The classical Pliss reference is provenance, not an unverified additional quantitative assumption.

## 4. Time, short marks, and the outer Gaussian tail

The inherited local correction bound is applied with integer \(m=\lceil\sqrt{1+t}\rceil\), so \(1+t/m^2\le2\) and SD21 follows from SD11 and SD14. If \(m\le N\), SD20 applies; if \(m>N\), the probability bound by one supplies the statement after taking \(C_\eta\ge1\). This verifies all \(t\ge0\), including \(t=0\).

For the exact mark law, changing variables to the difference \(z\) and applying Cauchy–Schwarz to the translated coefficient sequence proves SD22. Repeated marks are included, and there is no unweighted resampling of source positions. The same split at \(r=N\) proves SD5 for every \(r\ge1\).

The outer-tail coefficient comparison is correctly oriented:
\(w_N1_{|x|_\infty>LN}\le e^{-L^2/4}w_{\sqrt2N}\).
Squaring it in the nonnegative two-point variance sum gives \(e^{-L^2/2}\), then covariance Cauchy–Schwarz restores the exponent \(e^{-L^2/4}\) in the mark probability. The ratio of source variances is uniformly bounded by SD15. The union over the two marks costs only a numerical factor. This verifies SD6 without a pointwise estimate on \(G(x)\).

## 5. The retained signed sector and absolute covariance

The zero-bias chord input SD23 is explicitly a moment bound under the positive heat-bath joint law, not under equilibrium. The fourth deficit itself remains an equilibrium moment. Applying Cauchy–Schwarz under the correct joint law to an arbitrary discarded event, then splitting the exact SD24 identity, gives SD7 with the displayed constants \(2B_N\) and \(3K_N\).

The complement of the retained sector is contained in the union of early time, short source separation, and the two outer-mark events. Thus SD8 is a valid upper bound after enlarging one constant; truncating it by one preserves validity. No independence of these events or timewise sign of the covariance is needed.

For SD25, each summand of the restricted response density is nonnegative by heat-bath attractiveness and the nonnegative source. The absolute value is taken after the equilibrium expectation defining the covariance. Triangle inequality and Tonelli dominate its time integral by
\(E_{\mathbb Q_N}[|Y_N^2-1|1_{|I-J|_\infty\le r}]\).
SD23 and Cauchy–Schwarz give the asserted bound. In particular this is a statement about an absolute integral, not cancellation of its signed time contributions.

For the concrete cutoffs in Section 6, the three probability terms are respectively \(O((\log N)^{-\eta/2})\), \(O((\log N)^{-\eta})\), and \((\log N)^{-2}\). Taking the square root and retaining the \(O(N^{-4})\) diagonal term proves SD26. The ceiling in the time cutoff contributes only a smaller \(O(N^{-1})\) change in its ratio for large \(N\).

## 6. Review boundary

No mathematical repair was required. This review does not repeat the previous independent proof intake of the critical shell bound, the unit-2 polynomial correction, or the positive heat-bath chord law; their exact uses and boundaries were checked. No numerical test was needed for the new analytic statement.

The strongest reviewed conclusion is a positive lower logarithmic density of actual real scales with joint time/mark localization and its explicit error. The statement does not establish the sign or magnitude of the retained configuration expectation, a static exponent, a fixed normalization constant, full-sequence convergence, a non-Gaussian gap, OS reconstruction, or conformal covariance. The ordinary FK and heat-bath configuration laws remain separate throughout.
