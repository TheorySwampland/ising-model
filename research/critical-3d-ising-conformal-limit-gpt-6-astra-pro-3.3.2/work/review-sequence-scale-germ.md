# Independent review of logarithmic scale concentration and the exact Gaussian scale germ

Reviewer: flow branch of Ising 3.3.2 research batch 17, 2026-10-07 UTC. The initial complete reviewed author manuscript is /workspace/scratch/721cd34a7607/batch17-sequence-scale-germ.md, SHA256 ae6ae2e27a48e3fca7f45e95ed4f137352c7e5470a7edc2e8da4469e8c15f373. Every section, SG1–SG29, and the complete accompanying source ledger were read. No author or repository file was edited by this reviewer. Any later source-only revision is identified separately below and in the JSON record.

## 1. Verdict and precise claim boundary

**Pass for the stated results.** The manuscript proves an actual-state bound on the Gaussian overlap at all real width ratios, extends it to every fixed real Schwartz Lipschitz cylinder, and obtains an exponential estimate for a continuous logarithmic scale average centered by its actual deterministic mean. It also proves exactly which information is contained in the complete real-width Gaussian record and gives a quantitative lower bound on the sensitivity needed to recover a microscopic spin.

The compact inverse is measurable, the weighted sequence-space density argument is valid, and the continuous average is obtained by a legitimate order of finite approximations. No regular variation, critical exponent, fixed amplitude, limiting mixed moments, non-Gaussian limit, or conformal law is used in these arguments. None of those original conclusions follows from the results.

The distinction between one common-spin coupling and the laws of the rescaled field is maintained. The exact far-record sigma-algebra is nontrivial, while each fixed bounded field cylinder becomes asymptotically independent of every fixed bounded original-spin observable. The observing function used by exact reconstruction depends on the whole width record and has no uniform sensitivity bound. There is no contradiction.

## 2. Actual normalizers and the all-ratio input

The starting quantities are exactly

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=\sum_{x,y}w_N(x)w_N(y)G(x-y),\qquad b_N=V_N^{-1/2}.
\]

Every fixed positive width has absolutely summable weights. Positivity of \(G\) and \(G(0)=1\) imply \(V_N\ge1\); its double series converges uniformly on compact positive width intervals. Thus \(b_N\) is continuous, strictly positive, and bounded on those intervals. It may depend on the actual critical state and need not have an explicit formula. It is never replaced by a finite-box normalization, a power law, or an auxiliary spectral overlap.

SG14 uses the all-ratio sliding infrared theorem for nearest-neighbor ferromagnets in \(d>2\). The fixed model has \(d=3\) and fixed \(0<\beta_c<\infty\), so its \(1/\beta_c\) is a constant. The primary Aizenman–Duminil-Copin v4 statement and complete section 5.3 proof were freshly reopened for this review. The printed calculation needs its retained repairs; directly repeating the displayed (5.35) would be incorrect.

The complete section 3 of the existing review-variance-density-envelope manuscript was independently read and checked. It restricts the large-width Fourier integral to

\[
[-r\ell/L,r\ell/L]^d,\qquad r=\pi/(4d).
\]

Coordinatewise decrease of the nonnegative Fourier density controls the discarded Gaussian tails by the inside integral, with a fixed constant since \(\ell\ge1\). After \(q=(L/\ell)p\), one has \(\|q\|_1\le\pi/4\), so the axial and diagonal comparisons stay within their stated domains. The consistent theta exponent is \(-L^2|p|^2/4\), and the Gaussian Fourier integral contributes its \(L^d\) factor. The resulting inequality is

\[
\widetilde\chi_L
\le C(L/\ell)^2[\widetilde\chi_\ell+C/\beta].
\]

The Gaussian integral in the additive term contributes \(\ell^{-d}\) before multiplication by \(L^d\). The onsite term absorbs the additive constant for \(\beta\) in a fixed interval below \(\beta_c\); MMS compares the Gaussian and cube sums. This proves the needed all-ratio bound with one constant, rather than a constant multiplied once per dyadic step.

For the prescribed free state, the critical passage can be verified directly:

\[
\sup_{\beta<\beta_c}G_\beta^{\mathrm f}(0,x)
=\sup_{\beta<\beta_c}\sup_kG_{\Lambda_k,\beta}^{\mathrm f}(0,x)
=\sup_kG_{\Lambda_k,\beta_c}^{\mathrm f}(0,x)
=G_{\beta_c}^{\mathrm f}(0,x).
\]

GKS gives monotonicity in the two indices; finite-volume analyticity gives the middle equality after their suprema are interchanged. Only finite cube susceptibilities need to pass in this way. This avoids depending on identification with a different critical-state prescription. It is a proof simplification, not a new critical-continuity theorem.

## 3. Gaussian completion and Schwartz envelopes

With \(H_N=\sum_zG(z)e^{-|z|^2/(4N^2)}\), the inner cube \(\|z\|_\infty\le\lfloor N\rfloor\) gives \(H_N\ge e^{-3/4}\chi_{\lfloor N\rfloor}\). On successive dyadic shells the Gaussian decays as \(Ce^{-c4^j}\), while the one all-ratio estimate grows by at most \(C4^j\). Since \(N/\lfloor N\rfloor\le2\) for \(N\ge1\), every rounding error has a fixed cost. Hence SG16 is valid for all real widths and gives \(H_M/H_N\le C(M/N)^2\) and \(H_N\le CN^2\).

At equal widths, the exact square completion has translated inner sum

\[
\sum_xe^{-|x-z/2|^2/N^2}\asymp N^3.
\]

The comparison is uniform in the translation and all \(N\ge1\); for example, unit cube bounds or a ball count prove both directions. This establishes \(V_N\asymp N^3H_N\) with the actual \(V_N\).

For \(N\le M\), setting \(z=x-y\) gives

\[
\frac{|y+z|^2}{2N^2}+\frac{|y|^2}{2M^2}
=\frac{|y+zM^2/(N^2+M^2)|^2}{2q^2}
+\frac{|z|^2}{2(N^2+M^2)},
\quad q^2=\frac{N^2M^2}{N^2+M^2}.
\]

Thus SG18 has the correct translation, Gaussian denominator, and coefficient. Since \(q\ge1/\sqrt2\), its inner sum is at most \(CN^3\). Its outer sum is \(H_{\sqrt{(N^2+M^2)/2}}\le H_M\). Division by the two actual square roots gives

\[
\mathbb E[Y_NY_M]
\le C(N/M)^{3/2}\sqrt{H_M/H_N}
\le C(N/M)^{1/2}.
\]

No additive error depending on the smaller width remains. This is what allows integration on logarithmic intervals of arbitrary length.

The positive dyadic Gaussian envelope in SG19 is valid for all Schwartz tests, including functions without Gaussian decay. Choose the least \(j\) with \(2^j\ge|u|\): its summand is bounded below by a fixed multiple of \((1+|u|)^{-p}\). The variance enlargement costs \(2^{5j/2}\), and the cross-width comparison costs at most an additional \(2^{(j+\ell)/2}\) after extracting \((N/M)^{1/2}\). The net summable factors are \(2^{-(p-3)j}\) and \(2^{-(p-3)\ell}\), exactly as in SG20. Positivity permits Tonelli before summation, and \(p>3\) suffices.

Flipping one spin changes the field cylinder by at most twice its displayed positive source majorant. The factor two is correct because the coordinate-oscillation convention is half the flip difference. This proves the claimed covariance estimate using the retained FKG majorant inequality, including signed Schwartz probes.

## 4. The centered exponential bound and the continuous scale integral

The complete existing lipschitz-local-odd-moment-comparison manuscript was read. Its centered nonodd extension is a valid finite-graph theorem:

\[
\mathbb E e^{s(U-\mathbb EU)}
\le(\mathbb E e^{sA})^2
\le e^{s^2\operatorname{Var}(A)}.
\]

The first comparison follows from a simultaneous heat-bath sandwich of the \(sU\)-tilted measure and the original measure between the two linear \(\pm sA\) tilts. At each update the original ferromagnetic field is monotone and the additional conditional increment is between the two deterministic bounds. No association or attractiveness of the nonlinear tilted measure is assumed. A stationary joint coupling exists on the finite state space. The coordinate metric then gives

\[
\mathbb E_{sU}U-\mathbb EU\le
\mathbb E_{sA}A-\mathbb E_{-sA}A
=2\mathbb E_{sA}A.
\]

Integration gives the square of the positive linear MGF. The last bound uses the retained zero-field Ising pairing theorem for the positive linear source \(A\), rather than an unproved pairing theorem for \(U\). Applying the argument to \(-U\) covers negative \(s\). The centered bound has exponent \(s^2\operatorname{Var}(A)\); importing the stronger odd-function exponent \(s^2\operatorname{Var}(A)/2\) would not be justified.

For fixed \(a,T,s\), SG21 is a nonnegative \(\ell^1\) sequence because the width interval is compact and every Schwartz lattice envelope is uniformly summable there. The source cube is truncated first, leaving an ordinary function of finitely many spins even before replacing the scale integral by Riemann sums. The finite-box comparison then passes to the actual free state while keeping the original deterministic \(b_N\). Only afterward is the source cube removed.

Uniform convergence of the truncated fields on the fixed width interval, followed by Lipschitz continuity of \(F\), gives uniform convergence of the truncated cylinders. Boundedness of \(F\) controls the exponential expectations. The covariance majorants converge by their \(\ell^1\) bounds and \(0\le G\le1\). Thus both sides of the centered MGF inequality survive the two limits. This argument does not require a tilted infinite Gibbs state.

The exact double integral in SG22 is

\[
\int_0^T\int_0^T e^{-|t-s|/2}\,dt\,ds
=4T-8(1-e^{-T/2})\le4T.
\]

The formula is valid for all \(T>0\); its cancellation at small \(T\) is harmless. It proves SG5 and the Chernoff estimate SG6. Borel–Cantelli on integer \(T=n\), followed by the deterministic \(O(\|F\|_\infty/n)\) filling estimate for every real \(T\in[n,n+1)\), proves SG7. The intersection is countable, with each cylinder allowed its own constant. These are deviations from the moving deterministic average, whose convergence has not been proved.

## 5. Exact and measurable scale-record reconstruction

The radial shell coefficients satisfy \(|A_m|\le r_m\le C(m+1)^{3/2}\). Consequently their generating series converges normally on compact subdisks. All allowed shell sequences form a compact metrizable product of finite discrete sets. Each fixed record coordinate is continuous on that product by a uniform tail bound.

The width set \(D_R\) is dense in an open interval of finite real widths. After the map \(N\mapsto e^{-1/(2N^2)}\), equality of two records gives zeros of an analytic difference accumulating strictly inside the open unit disk. The identity theorem therefore yields equality of every shell coefficient. A sequence accumulating only at infinite width would instead accumulate at the boundary \(z=1\), so the proof appropriately excludes that inference.

The record map is a continuous injection from the compact coefficient space into the Hausdorff space \(\mathbb R^{\mathbb N}\). Its image is compact and closed, and its inverse on the image is continuous. Coordinate recovery is therefore Borel measurable; this is stronger than mere injectivity of an unspecified observation map. If desired, the recovered sign can be extended to all records by an arbitrary fixed value outside the closed image. This makes the event used in the TV calculation an ordinary measurable event on the product space.

Every observed width is itself a measurable function of the shell coefficients, while the dense countable record recovers all of them. These are the two exact inclusions in SG8. As \(A_0=\sigma_0\), the tail identity SG9 follows without a probabilistic zero-one law. The unbiased sign and its measurable recovery give the TV lower bound \(1/2\), and conditioning on the record gives the same upper bound. The TV convention is explicitly stated and correct.

## 6. Finite signed recovery and the sensitivity lower bound

The weighted real space \(\mathcal B\) is isometric to an \(\ell^1\) space via \(a_m\mapsto r_ma_m\). Its continuous dual therefore consists exactly of the bounded coefficient sequences displayed in section 7.1. If such a functional vanishes on the sampled exponential vectors, its Laplace series is analytic on the open right half-plane and vanishes on a set with an interior accumulation point. It vanishes identically. Equivalently, its power series vanishes for every \(z\in(0,1)\), so all coefficients are zero. Hahn–Banach then proves density of the real span.

Approximation of the unit vector at \(m=0\) in the weighted \(\ell^1\) norm gives uniform error at most the same norm on every allowed spin configuration. The rescaling \(c_j=d_j/b_{N_j}\) is in the correct direction. Therefore SG13 is genuinely uniform reconstruction by a finite signed linear combination. It gives no control on the number or size of coefficients. The subsequent bounded piecewise linear classifier is legitimate because an error below \(1/2\) leaves the two target signs separated by a positive gap.

The root covariance is exactly \(H_{N/\sqrt2}/\sqrt{V_N}\). The bound \(H_{N/\sqrt2}\le H_N\), the variance comparison, and \(H_N\le CN^2\) give \(CN^{-1/2}\) for every \(N\ge1\), including the endpoint where \(N/\sqrt2<1\). The covariance-majorant inequality then proves SG11.

If \(e=\|H-\sigma_0\|_2<1\), then

\[
\mathbb E[\sigma_0H]
=1-\mathbb E[\sigma_0(\sigma_0-H)]\ge1-e.
\]

Combining with SG11 gives both sensitivity inequalities in SG12. The direction of \(N_j^{-1/2}\le R^{-1/2}\) is correct. The lower bound is compatible with finite exact classification because the coefficients are allowed to become arbitrarily sensitive.

## 7. Stable finite-cylinder statement and remaining target

The shifted Gaussian estimate in SG28 follows directly from

\[
w_M(x)\le e^{|z|^2/(2M^2)}w_{\sqrt2 M}(x-z),
\]

whose logarithmic form reduces to \(-|x+z|^2\le0\). The Gaussian correlation sum is exactly \(H_M\) up to the stated fixed width convention. The all-ratio estimate and the positive envelope require only \(\sum_j2^{-(p-2)j}<\infty\), which follows from the chosen \(p>3\). Thus every fixed local bounded \(U\) has the stated covariance decay.

For a fixed bounded measurable \(U\) on the whole original spin space, conditional expectations on increasing finite spin boxes converge in \(L^1\). Keeping that finite box fixed while taking \(N\to\infty\), then removing it, proves SG27. The error is bounded by \(2\|F\|_\infty\|U-U_K\|_1\). This does not give a rate uniform over all such \(U\), or over reconstructors depending on the tail record.

Finally, SG29 is the exact centered-mixture fourth-cumulant identity. The positive variance-of-variances term is retained, and it vanishes for the reference Gaussian probe because each variance is exactly one. No actual limiting law average or asymptotic Ising-inequality violation is asserted.

The moving unmixed expectations, the centered variance primitive, and a determining full hierarchy still require estimates. The manuscript correctly leaves every original fixed-power, uniqueness, non-Gaussianity, OS, and Möbius requirement open.

## 8. Reading, verification and changes

The complete author manuscript, its complete initial source ledger, the repository guide, own entry and original problem, and the complete retained lipschitz-local-odd-moment-comparison manuscript were read. The own status was read only in its current batch16 section and adjoining historical context. The source-audit file was searched for provenance and inspected at lines 125–275; this is not a complete audit of its history.

The retained review-variance-density-envelope manuscript was read through line 230, including its complete section 3 repair of the all-ratio input; only that source section is needed here. Its later source record was located by search, not certified as a fresh complete review. Aizenman–Duminil-Copin arXiv:1912.07973v4 section 5.3 was freshly reopened through the full sliding-bound proof; the transfer-matrix derivation had already been read completely earlier in this flow branch. The original primary FKG paper was not freshly reopened by this reviewer; the finite Ising FKG proof and the entire retained comparison derivation were directly checked. The ordinary positive-source pairing theorem remains the already audited input identified in that complete retained proof; no new proof of all its source ancestry is claimed here.

The reviewer requested a source-record clarification pointing to the complete existing small-Fourier-cube repair and suggested the direct free-state left-continuity passage. The author confirmed these source-only revisions; no SG1–SG29 correction was needed. Final amended file identities are supplied in the accompanying JSON ledger.

No mathematical executable, simulation, finite-current enumeration, or numerical analytic continuation was run. Hashing and JSON serialization are metadata checks only. This independent analytical review is not formal verification or a proof of the original conjecture.
