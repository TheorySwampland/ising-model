# Product-record stability: independent review

Date: 2026-10-07. The complete [main proof](product-record-stability.md), equations (1)–(20) including (6a)–(6b), passes independent review. It proves stability of the actual conditional law of a fixed finite source vector under added native observations, uniformly over complete native baselines. The Gaussian and erasure plane applications have the stated fixed-strength, mesh-uniform scope. No mathematical correction is required.

The finite comparison is the one already checked in the complete [source-independence review](product-record-source-independence-review.md). This audit reconstructs its conditional use and the specific filtering, pinning, coupling, and limiting steps needed here; it does not certify an additional peer package wholesale. A separate reader independently checked the complete new draft, particularly the erasure increment, the integrated Wasserstein argument, both strength couplings, and the plane and slab factors. No file outside this review was edited, and no numerical checker was run.

## Conditional increment

Conditioning on a compatible complete baseline output leaves the original ferromagnetic pair couplings with the actual likelihood fields and pins. The added record remains a product of site channels at that fixed baseline. Therefore the arbitrary-field version of the finite comparison applies to \(M\pm F\).

At fixed \(Y\), the mean over the added record of \(m_{\mathcal H}(F)\) is \(m_{\mathcal F}(F)\). Its variance is consequently the conditional expectation of their squared difference. Averaging gives exactly (1), including the same positive envelope on the right. The signed-source condition (2) makes \(LM\pm\varphi(U)\) increasing by the coordinate Lipschitz inequality, proving (3).

The word “baseline” retains its product-channel hypothesis. An arbitrary processed observable need not leave a ferromagnetic posterior, and is not covered. Observation pins are allowed; incompatible outputs have zero probability.

## Gaussian increment

The Brownian martingale starts from \(m_{\mathcal F}(M)\), rather than from zero. Conditional Itô isometry therefore gives the squared increment in (5). Each intermediate posterior has the original pair interactions with signed fields and possibly pinned sites. DSS bounds its spin covariances by the zero-field comparison covariance; deleting pinned sites only decreases that reference covariance. Summing with \(w_x\ge0\) gives the deterministic bound \(F_i\), so (6) holds uniformly over compatible baseline values.

For ordered precision profiles, the common Brownian paths provide nested observation sigma-fields. Their endpoints are sufficient for the corresponding paths, including in the presence of the unchanged native baseline. The later Brownian increments are independent of the earlier noise conditional on the spins, and have precision \(t_i-s_i\). Thus the two actual terminal posterior laws are compared under the intended common experiment.

This coupling matters: two independently generated terminal records would not give the same increment estimate. The common-minimum construction for unordered profiles is valid; the Wasserstein triangle inequality supplies stability with constants depending only on the fixed order, rather than silently identifying the two terminal records.

## Erasure increment

The finite-change comparison supplies the needed bound without dividing by a possibly small conditional spin variance. With the other posterior fields held fixed, apply DSS to background \(g\) and perturbations \(\pm H\delta_i\), then let \(H\to\infty\). For an unpinned site,
\[
0\le
\frac{E[\sigma_x\mid\sigma_i=+1]-E[\sigma_x\mid\sigma_i=-1]}2
\le G(x,i).
\]
The zero-background endpoint follows from
\(E_{\pm H\delta_i}\sigma_x=\pm\tanh(H)G(x,i)\).
Other pins can be handled on the remaining graph, followed by zero-field domain comparison. Positive source coefficients give \(0\le d_i\le F_i\).

For a binary spin, its conditional regression is exactly
\[
E[M\mid\sigma_i]=EM+d_i(\sigma_i-E\sigma_i).
\]
Hence a perfect reveal gains \(v_i d_i^2\). An independent reveal flag multiplies this by \(p_i\); its unrevealed outcome adds no information. Orthogonality of the sequential martingale increments proves (6a). The convention at \(v_i=0\) avoids conditioning on an impossible sign.

For shared uniforms and \(p_i\le p_i'\), the extra reveal probability on the old nonreveal event is \((p_i'-p_i)/(1-p_i)\). The uniform conditional bound can be averaged over that event, multiplying by \(1-p_i\) and yielding exactly (6b). When the larger mask and its revealed spins are fixed, the earlier flags depend only on independent uniforms within their allowed intervals. They are ancillary even with the unchanged baseline present. Retaining them makes the sigma-fields nested without changing the larger terminal posterior law.

## Conditional law

The common sub-Gaussian bound (7) belongs to the original zero-field law. No such bound is asserted separately for each randomly biased posterior. Both conditional laws in (8) average back to that original source law, which is precisely what the tail argument needs.

For each member of the finite Lipschitz net, (3) bounds the squared \(L^2\) norm of its conditional-expectation increment by \(\rho_M\). Bounding the maximum by an \(\ell^2\) norm gives \(\sqrt{N\rho_M}\), while replacing an arbitrary net function costs \(2\eta\). This proves (10).

Each clipping transport costs at most its conditional \(r\)-th tail moment. The tower property makes both averaged costs equal to the same prior tail \(T_r(K)\). The cube diameter and the three-term Wasserstein triangle inequality therefore give exactly (11). The uniform tail bound (9) follows from marginal sub-Gaussian tails and Cauchy–Schwarz, with the source dimension fixed.

The infimum defining \(\Omega\) is nondecreasing in its argument. Its limit at zero follows by first fixing \(K,\eta\), then sending the increment bound to zero, then \(\eta\) to zero and \(K\) to infinity. It controls the expected uncapped \(W_r^r\), not only a bounded metric or convergence in probability. Zero envelope variance and zero increment variance are correctly handled separately.

For polynomials, coordinate clipping gives the stated Lipschitz constants and exponential \(L^2\) tail. Since \(\mathcal F\subset\mathcal H\), \(m_{\mathcal H}-m_{\mathcal F}\) is an orthogonal projection on \(L^2\). Its contraction property gives (12) with the same logarithmic order as in the preceding theorem. Higher moments justify interpolation. No source-law subsequence is needed.

## Plane and slab

The separated-source estimate and natural plane precision combine as
\[
s_{a,i}F_{a,i}^2
\le C_h A\,a^{2-2\Delta}a^{2\Delta}
       (1+|ai|)^{-4\Delta}.
\]
Summing over the plane outside physical radius \(R\) cancels the remaining \(a^2\) and gives \(C_hA(1+R)^{2-4\Delta}\). This exponent is negative throughout the stated range. The source covariance bound supplies a common finite envelope variance, so the same modulus applies uniformly in mesh, bounded precision profile, and native baseline.

For uniform strengths, the dose is instead bounded by \(C_h|\alpha-\beta|\). Gaussian channels use the Brownian coupling; erasures use the shared masks, with
\[
|\min(1,\alpha q_i)-\min(1,\beta q_i)|
\le|\alpha-\beta|q_i.
\]
The nonuniform weighted dose (18) has the correct \(a^2\) factor. These statements keep the same baseline in both experiments.

For the slab, the natural volume precision contributes one extra power of \(a\). There are at most \(C(1+\epsilon/a)\) normal layers, each with the same transverse bound. This gives exactly the factor \(\epsilon+a\) in (19). The separation from the larger slab makes the source bound uniform across those layers. No plane precision is substituted for volume precision.

## Passage and scope

At fixed mesh and fixed finite record sets, free-volume convergence of finite spin marginals passes bounded prediction increments. One may subtract the two explained second moments, using
\[
E|m_{\mathcal H}(F)-m_{\mathcal F}(F)|^2
=E[m_{\mathcal H}(F)^2]-E[m_{\mathcal F}(F)^2],
\]
and pass each term by the bounded squared-loss variational formula. The fixed channel preserves total-variation convergence. Clipping and the uniform unconditional moments then handle the quantitative observables.

For countable records, the proof increases finite restrictions at fixed mesh. \(L^2\) martingale convergence passes the prediction bounds, while the compact-net estimate and the same prior tails pass the conditional-law bound. Finite restrictions of a countable baseline are treated in the same order. No infinite likelihood density or exchange of a conditioning operation with a continuum field limit is used.

The new conclusion is mesh-uniform, annealed conditional-law stability for the fixed source vector, including spatial truncation at bounded natural strength and precision continuity under the stated coupling. The underlying DSS filtering bound and positive-envelope argument are inherited. The earlier Gaussian-branch source result concerns a fixed patch; the present theorem supplies a different uniform law estimate without assuming a Gaussian branch.

Equation (20) is also valid: when \(Y\) is generated only from the separator \(B\), adding its exact spins gives \(m_{Y,B}=m_B\). Small positive-envelope saturation error would therefore imply source-law saturation. The theorem does not prove that error small, replace retained microscopic patch information by a few smooth trace observations, or extend compact-strength uniformity to diverging strength. With these boundaries retained, the full proof passes.
