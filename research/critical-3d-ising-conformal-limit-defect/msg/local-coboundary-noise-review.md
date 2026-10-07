# Probability review of the local difference classification

Review date: 2026-10-08. This review checks the conditional block argument, its moving-test application, and the critical covariance estimate in [local-coboundary-obstruction.md](../work/local-coboundary-obstruction.md). The [separate algebra review](local-coboundary-algebra-review.md) checks the finite-word representation theorem. Earlier source audits of the critical local-probe comparison and the single-slice antichain estimate are not repeated.

**Verdict: the probability mechanism and normalization pass.** Given the finite-word lemma, the three cases have the claimed non-tightness or finite-test vanishing behavior. No Markov assumption about the infinite slice process is needed. The written theorem correctly restricts the vanishing branch to the actual stationary critical state and distinguishes finite-test convergence from a distribution-space convergence theorem.

## Block decomposition

Write a selected block as \(A\times\{b,\ldots,b+L-1\}\). The draft uses start spacing \(L+2r+2\), which supplies both required separations:

* No nearest-neighbor Ising interaction connects different selected spin blocks, including when \(r=0\).
* No observable window of length \(r+1\) intersects two selected blocks.

The number of blocks whose rescaled starts belong to a fixed interval of positive length is bounded above and below by constants times \(a^{-1}\). Only finitely many blocks are retained at each fixed mesh. Their union therefore has the usual finite-set DLR conditional law. Given its complement, this law factors exactly over blocks, irrespective of coupling signs or stationarity.

Every summand in the weighted observable is then either exterior-measurable or a function of exactly one selected block and the fixed exterior. Thus the total sum decomposes into an arbitrary conditional shift and a sum of independent block contributions. The Schwartz coefficients and boundedness of the local function justify the infinite exterior sum and all reindexing. Independence would fail without the separation of the interaction graph; additive decomposition would fail if one observable window could see two blocks. Both requirements are explicitly met.

## Matching boundary words

For two assignments agreeing on their first and last \(r\) letters, every window crossing the left boundary sees only the common first buffer, and every window crossing the right boundary sees only the common last buffer. Their contributions agree exactly for every exterior assignment. Hence the difference is determined solely by internal windows, even though each individual block contribution can depend on the exterior.

Writing

\[
\Delta_j=f(\xi_j^1,\ldots,\xi_{j+r}^1)-f(\xi_j^0,\ldots,\xi_{j+r}^0),
\qquad d=\sum_{j=0}^{L-r-1}\Delta_j\ne0,
\]

the weighted difference before normalization is

\[
\sum_{j=0}^{L-r-1}h(a(b+j))\Delta_j
=d\,h(ab)+R_{a,b},
\qquad
|R_{a,b}|\le a\|h'\|_\infty\sum_jj|\Delta_j|.
\]

The error is uniform in the block start and exterior. Selecting starts on one fixed-sign interval with \(|h|\ge h_0\) gives a common signed gap of magnitude at least \(|d|h_0a^{1-\Delta}/2\) after normalization, for all sufficiently small \(a\). The physical extent of a block need not lie inside the selected interval: the displayed derivative estimate already controls that issue. A separate narrow calculation independently confirmed the cancellation and spacing requirements.

The finite-energy lower bound in (11) applies to each complete block assignment. It therefore supplies the two required atoms of the conditional block contribution, with mass at least the same positive \(\varepsilon\), even if other assignments yield the same values. Their positions may depend on the exterior and the block start. The fair-coin extraction needs only uniform masses and the common lower bound on the gap, so this dependence is harmless.

After conditioning on selectors and residual draws, all active increments have one sign and magnitude at least a constant times \(a^{1-\Delta}\). The unequal-weight antichain estimate therefore yields

\[
\sup_c\mu(|T_a^F(h)-c|\le M)
\le C\frac{1+Ma^{\Delta-1}}{\sqrt{N_a+1}}
\le C\bigl(\sqrt a+Ma^{\Delta-1/2}\bigr).
\]

The estimates are uniform in the exterior-measurable shift and hence in deterministic centering. Setting \(\Delta=2\) proves the first branch. No covariance lower bound or Gaussian limit is being substituted for this genuine concentration estimate.

## One exact difference

For \(F=c_0+\delta G\), stationarity gives \(\mu F=c_0\). Exact reindexing gives

\[
\mathscr D_a^F(h)=\sum_kq_a(ak)G_k,
\qquad
q_a(x)=\frac{h(x-a)-h(x)}a.
\]

The sign and normalization are correct. This is an effective exponent \(\Delta=1\), rather than \(2\), for the primitive \(G\). For nonzero Schwartz \(h\), its derivative is not identically zero; a nonzero constant is not Schwartz. Since \(q_a\to-h'\) in \(C^1\), one fixed interval gives a common sign and positive lower bound for all small meshes, while \(\|q_a'\|_\infty\) remains bounded. These are exactly the moving-test uniformities required by the block proof. Therefore its constants remain independent of \(a\), and the estimate is \(C(1+M)\sqrt a\).

This step does not rely on a CLT valid only for fixed tests. The draft explicitly proves and uses the stronger uniformity needed for its mesh-dependent test.

## Two exact differences

For \(F=c_0+\delta^2H\), the coefficient formula

\[
w_{a,k}=a^{-1}[h(a(k-2))-2h(a(k-1))+h(ak)]
=a\int_0^1\!\int_0^1h''(ak-a(s+t))\,ds\,dt
\]

has the correct sign and power of \(a\). Absolute summability permits reindexing, so \(\sum_kw_{a,k}=0\) exactly. Schwartz sampling gives \(\|w_a\|_1=O(1)\) and \(\|w_a\|_2^2=O(a)\), uniformly over the bounded translations in this formula.

The adopted local-probe comparison applies to every bounded fixed finite-support spin function, not only to a single-slice observable. For translations of \(H\), supports are separated by order \(|k-\ell|\) once that distance exceeds their fixed longitudinal diameter. Enlarging the constant over the finitely many remaining separations gives the asserted \(C_H/(1+|k-\ell|)\) covariance bound. The zero-field critical signed-state hypotheses hold for the straight-twist state.

For separations at most \(\lceil a^{-1}\rceil\), Cauchy–Schwarz bounds the translated coefficient product by \(\|w_a\|_2^2\), and the covariance kernel sums to \(O(\log(2/a))\). At larger separations, the covariance is at most \(C_Ha\), and the absolute coefficient double sum is \(\|w_a\|_1^2\). This gives the claimed \(Ca\log(2/a)\) variance bound. Stationarity and the exact coefficient-sum cancellation make the mean zero.

The deterministic bound \(|\mathscr D_a^F(h)|\le\|H\|_\infty\|w_a\|_1\) upgrades vanishing in \(L^2\) to vanishing in every finite \(L^p\). Hölder handles every finite mixed-test moment. The draft correctly avoids claiming the same rate for all \(p\), and it claims only finite-test convergence in this branch.

## Scope

Subject to the separate finite-word lemma, the argument handles arbitrary fixed finite transverse and longitudinal support, including nonlinear functions. It extends beyond the earlier single-slice result because matching-buffer replacements isolate independent local noise exactly; ordinary multi-slice conditioning without that replacement would not suffice.

In the first two branches, evaluation at any fixed nonzero compactly supported smooth test is non-tight, uniformly over deterministic centers. In the third branch, every centered finite-test limit is zero, so adding deterministic distributions can produce only deterministic finite-test limits. This proves the stated exclusion of a nondegenerate ordinary displacement random-field limit without asserting unnecessary distribution-space tightness in the third branch.

The argument does not cover mesh-dependent coefficients or support, nonlocal dressing, or contact counterterms applied to Schwinger functions. Its line normalization and one-dimensional block count do not apply to the original three-dimensional bulk field. The stated boundary with that target is correct.

## General exponent extension

The probability extension (18)–(20) was checked separately after its addition, without rerunning the earlier review. **It passes**, conditional on the independently checked intrinsic-order representation \(F-\mu F=\delta^mH\), where \(H\) is a centered local function without a difference representation up to a constant.

Exact reindexing gives

\[
T_{a,\Delta}^F(h)
=a^{m+1-\Delta}\sum_kq_{a,m}(ak)H_k,
\qquad q_{a,m}=a^{-m}\delta_-^mh.
\]

The integral formula for the finite difference gives Schwartz convergence \(q_{a,m}\to(-1)^mh^{(m)}\). For fixed \(m\), its first derivative is uniformly bounded. A nonzero Schwartz function has no identically zero derivative of finite order, so the limiting test supplies the common fixed-sign interval and lower bound needed by the moving-test block estimate. Applying that estimate with effective exponent \(\Delta-m\) gives exactly

\[
\sup_c\mu(|T_{a,\Delta}^F(h)-c|\le M)
\le C\bigl(\sqrt a+Ma^{\Delta-m-1/2}\bigr).
\]

The exact coefficients are

\[
w_{a,m,k}=a^{1-\Delta}\delta_-^mh(ak)
=a^{m+1-\Delta}q_{a,m}(ak).
\]

Uniform Schwartz sampling therefore gives \(\|w_{a,m}\|_1\le Ca^{m-\Delta}\) and \(\|w_{a,m}\|_2^2\le Ca^{2m+1-2\Delta}\), including \(m=0\). The existing covariance split at distance \(a^{-1}\) has a near contribution bounded by \(C\|w_{a,m}\|_2^2\log(2/a)\) and a far contribution bounded by \(Ca\|w_{a,m}\|_1^2\). Both have precisely the asserted power \(a^{2m+1-2\Delta}\). Centering \(H\) makes the mean zero for every \(m\); for \(m\ge1\), exact vanishing of the coefficient sum supplies the additional cancellation noted in the text.

If \(\Delta>m+1/2\), the concentration bound proves non-tightness even after deterministic centering. If \(\Delta<m+1/2\), the positive power in the variance bound dominates the logarithm, proving fixed-test \(L^2\) convergence to zero. The half-integer endpoint is left undecided, as required: neither its variance upper bound nor its concentration estimate establishes existence, tightness, or Gaussianity there. The extension also correctly avoids a general below-threshold claim about higher moments, since the coefficient \(\ell^1\) bound can diverge even while the variance vanishes. The earlier displacement-specific boundedness argument remains valid.
