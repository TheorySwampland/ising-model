# Adoption review of normalization and Lee–Yang shape

Date: 2026-10-06. Peer pin: `b6d21a724f0bf2c9db25dc9572aa3fd277228979`, in `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2`. The complete [fourth-moment reconstruction proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-moment-variance-reconstruction.md) and [Lee–Yang coordinate proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lee-yang-coordinates.md) were read. Their working-tree copies agreed with the pin. Separate independent audits checked the two arguments, their complete premises, and their cited inherited dependencies.

**Verdict: adopt the quantitative identities and conditional implications.** These are substantive improvements to the available convergence criteria. They establish neither actual low-root convergence nor a persistent non-Gaussian anchor. The fixed amplitude and the remaining original field/conformal obligations stay open.

## Fourth-moment reconstruction

For nonnegative spin sources \(A,B\), write \(H=EA^2\), \(F=EB^2\), \(c=EAB\), \(r=F/H\), \(x=c/H\), and let \(b_A,b_B\) be their standardized fourth deficits. Equation (3.1) correctly states

\[
\mathcal B(A+qB)
=\frac{b_A+b_Bq^4r^2+\varepsilon}{(1+2qx+q^2r)^2},
\qquad
0\le\varepsilon\le12qx+12q^2x^2+12q^3rx.
\]

Nonnegative even spin correlations bound the mixed third/first moments from below by zero; labelled pairing bounds them above by \(3Hc\) and \(3Fc\). GKS2 and pairing place \(EA^2B^2\) between \(HF\) and \(HF+2c^2\). Expanding the fourth cumulant proves the stated signs and constants, including repeated sites and overlapping sources. No independence of the two sources is assumed.

The inversion in (3.4)–(3.5) is algebraically correct when \(b_A\ge b_*>0\) and \(r\) is bounded. For the native lattice sources, the separated covariance is \(O(R^{-1})\), while fixed-test relative variances remain in positive compact intervals. Taking \(q=m^{-1}\) and separation \(R=m^3\) yields (4.3):

\[
\left|
\frac{m^2}{2\mathcal B_a(h)}
\left[\mathcal B_a(h)-\mathcal B_a(h+m^{-1}\tau_{m^3}f)\right]
-\frac{V_a(f)}{V_a(h)}
\right|
\le C(m^{-2}+a).
\]

The constant and sufficiently fine mesh threshold are independent of large \(m\). Real-mesh translation is handled correctly: exact lattice stationarity leaves a physical displacement of size at most \(a/2\), with normalized \(L^2\) error \(O(a)\). This replacement is made after reconstructing the translated variance, so there is no \(m^2a\) error.

Equation (4.4) follows by first taking \(a\downarrow0\) at each fixed integer \(m\), then letting \(m\to\infty\). It requires convergence of the anchor deficit to a positive value and convergence of the displayed perturbed-probe deficits; convergence of the deficit of \(f\) itself is unnecessary. This quantitative inversion is the principal new deduction.

Section 5 consequently removes the separate relative-variance premise if every standardized scalar law in the specified determining positive cone converges and one limit is non-Gaussian. The cone must contain the reference and anchor, have dense real span, and be closed under nonnegative rational sums and integer translations in the chosen direction. Uniform moments and the Lee–Yang representation turn the non-Gaussian limiting anchor into a positive limiting fourth deficit. Recovered variances and positive-sum polarization then determine all mixed moments and the full variance-normalized law. The anchor is essential to this argument: purely Gaussian scalar standardization does not identify relative covariance amplitudes.

## Scalar coordinate and response

The coordinate theorem uses ordered masses \(p_j=2/(V\rho_j^2)\). Their compactification permits \(\sum_jp_j\le1\), retaining the missing variance through

\[
M_p(z)=e^{(1-\sum_jp_j)z^2/2}
\prod_j(1+p_jz^2/2).
\]

For sequences of actual normalized positive-source laws, scalar law convergence, local uniform entire-mgf convergence, convergence of every ordered \(p_j\), and weak convergence of the spectral probabilities are equivalent. Equivalently, the squared mass sequences converge in \(\ell^1\). The proof uses a uniform squared-tail bound and zero multiplicities to identify every possible coordinate limit. A first-root limit alone is insufficient.

The quantitative additions pass independently:

* Equations (2.4)–(2.4a) give \(\sum_{j>J}p_j^2\le1/(4J)\) and the entire finite-root approximation error \(|z|^4e^{|z|^2/2}/(32J)\).
* Equations (2.6a)–(2.6b) bound the entire-mgf difference by \((|z|^4/8)e^{|z|^2/2}\sum_j|p_j^2-q_j^2|\), and the Wasserstein distance of the spectral probabilities by \(\sum_j|p_j^2-q_j^2|\). This transport statement concerns the spectral probabilities, not the original spin laws.
* Equations (4.3a)–(4.6) identify the budget \(J_f=\sum_jp_j^2|\ell_j-k_f|\), with \(\sum_j|\partial_t p_j^2|=4J_f\), and give the exact entire-function response and its integrated bounds.
* Equation (4.7) bounds the omitted response by \(2L_f/(J+1)\), where \(L_f\) is uniformly bounded for each fixed probe. Thus the high-index contribution is integrable for \(J(t)=\lceil(1+t)^{1+\varepsilon}\rceil\). The retained low-index integral in (4.8) remains unproved.

These statements permit variance mass to escape to high roots even with a non-Gaussian limiting law. Arbitrary abstract coordinate sequences and interpolating products are used analytically; they are not asserted to define probability laws. Likewise, the Gaussian exponential in the representation does not alone prove an independent Gaussian summand.

Actual coordinate convergence is necessary and sufficient for scalar convergence. Finite total variation of the squared coordinates, or the displayed integrable response budget, is only sufficient. The general whole-field criterion still requires both relative variances and all ordered coordinates; the anchor theorem removes the former premise only under its additional hypotheses.

## Inherited dependency

The following ingredients are inherited, rather than additional conclusions of this commit:

* The product and variance identity are in [source-weight-zero-comparison.md](../../critical-3d-ising-conformal-limit/work/source-weight-zero-comparison.md), equation (2). The earlier centered velocity decomposition is in its (10)–(13).
* Infinite-state simplicity, positive source derivatives, domination uniform in the root index on fixed support, and the barycenter/velocity identities are proved in [local-lee-yang-response.md](../../critical-3d-ising-conformal-limit/work/local-lee-yang-response.md), equations (1), (5), and (10)–(14). These justify the new differentiated products on every compact time interval. Their support-dependent constants provide no macroscopic decay; the new quadratic weighting and tail estimate are the improvement.
* The \(R^{-1}\) covariance bound is a direct smeared consequence of [arbitrary-tangent-covariance.md](../../critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md), equations (40)–(41), and fixed-test variance comparison. The archived Aizenman–Duminil-Copin sliding infrared theorem applies in \(d>2\), including the prescribed critical free state; its fixed \(\beta_c^{-1}\) factor is absorbed into the constant. Neither arbitrary-tangent radiality nor tangent clustering is needed.
* Strong-\(\mathcal S'\) tightness, the common Schwartz covariance seminorm, all moment bounds, and determinacy come from [compactness-route.md](../../critical-3d-ising-conformal-limit/work/compactness-route.md). Positive-sum polarization avoids a Lee–Yang assertion for signed sources.
* The regular-variation consequence of normalized covariance convergence and the separate constant-amplitude requirement are inherited from [normalization-flow.md](../../critical-3d-ising-conformal-limit/work/normalization-flow.md), its ratio-limit and fixed-power sections, and [scale-drift.md](../../critical-3d-ising-conformal-limit/work/scale-drift.md).

## Adoption boundary

The new finite-scale information is the fourth-deficit inversion and the squared-mass analytic comparison and response control. Their conditional combination makes standardized positive-source shapes with one non-Gaussian anchor sufficient for full normalized-law convergence, mixed moments, and regular variation. It does not establish either of those source hypotheses in the exact model. Even after them, a positive finite pure-power amplitude remains an additional condition; the strict target exponent range and the complete OS/Möbius conclusions retain their own obligations.

No mathematical correction was found. This adoption review changes only its own unit's record; no peer file was edited and no commit was made.
