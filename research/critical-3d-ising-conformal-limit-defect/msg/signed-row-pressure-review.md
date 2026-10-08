# Signed-row pressure interface: independent review

Review date: 2026-10-08. The actual [signed spatial third-response file](../work/signed-spatial-third-response.md), equations (18)–(23), passes independent review. This review accepts its separately audited uniform third-cumulant estimates (4)–(6) and checks the covariance-operator and pressure consequences. It does not re-audit the outward-reference or complex-parameter proof that supplies those estimates.

The definitions and previously established \(C^2\) results are those of [softened-pressure-regularity.md](../work/softened-pressure-regularity.md). No mathematical correction is required.

## Input and normalization

For every critically dominated signed background, the accepted estimates include

\[
\sup_i\sum_{j,k}|T_\kappa(i,j,k)|\le C_{\rm sum},
\]

\[
\sum_{\max\{|j-i|,|k-i|\}>R}|T_\kappa(i,j,k)|
\le C_{\rm tail}R^{-1/10},
\qquad
T_\kappa(i,j,k)=\operatorname{cum}_\kappa(X_i,X_j,X_k).
\tag{1}
\]

They apply uniformly in finite free volumes and canonical limits, include repeated indices, and do not require longitudinal homogeneity. These last two points are needed for the finite-segment argument.

The softened coupling is \(\beta(2t-1)\), so each parameter derivative inserts \(2\beta X_i\). The actual finite-segment pressure is

\[
f_N(t)=\frac1N\log\mu_0
\exp\left(2\beta t\sum_{i=1}^NX_i\right).
\]

The existing identity is \(p''=4\beta^2\chi\). Thus the new third derivative has the factor \(8\beta^3\), exactly as stated.

## Lipschitz covariance operator

For a finite row change \(d\), the interpolation \(\kappa+sd\), \(0\le s\le1\), remains critically dominated when both endpoint profiles are admissible. No positivity or ordering of the profiles is required. Finite local tilting gives

\[
\frac{d}{ds}\mathsf C_{\kappa+sd}(i,j)
=\sum_kd_kT_{\kappa+sd}(i,j,k).
\]

By (1), every absolute row sum is at most \(C_{\rm sum}\|d\|_\infty\); symmetry gives the same column bound. Integrating entries and applying Schur proves canonical equation (18), without differentiating an infinite partition function.

For an infinite row difference, truncate the change to finite intervals. Local uniqueness identifies every covariance-entry limit with the target field. The common absolute row bound passes first over finite sets of column indices and then by exhaustion; the column bound passes identically. Both covariance operators are already bounded by the inverse-square covariance envelope, so Schur proves the claimed operator inequality. No operator-norm convergence of the truncations is asserted.

The improved centered-density and information remainder is also consistent. For an admissible square-summable increment,

\[
|\langle d,(\mathsf C_{\kappa+sd}-\mathsf C_\kappa)d\rangle|
\le C_{\rm sum}s\,\|d\|_2^2\|d\|_\infty.
\]

Integrating this with the existing bounded interpolation weights gives the stated order \(\|d\|_2^2\|d\|_\infty\); the underlying density identities are unchanged.

## Susceptibility derivative

The series

\[
\Theta(t)=\sum_{j,k}T_{\mu_t}(0,j,k)
\]

converges absolutely and uniformly by (1). Every fixed finite sum is continuous in \(t\): along \(t_n\to t\), any local subsequential limit satisfies the limiting finite-range specification, and uniqueness identifies it with \(\mu_t\). The uniform tail then makes \(\Theta\) continuous on \([0,1]\).

For a fixed covariance, begin in \(\mu_s\) and change the row parameter from \(s\) to \(u\) on a finite interval only. The bounded local tilt gives the difference as

\[
C_t^{(M)}(j)-C_s(j)
=
2\beta\int_s^t
\sum_{|k|\le M}
T_{\mu_u^{(M)}}(0,j,k)\,du.
\]

For fixed indices, local uniqueness identifies the interval-exhaustion limit with \(\mu_u\). Once its cutoff exceeds \(|j|\), the tail in \(k\) is controlled by (1). The total absolute sum also gives an integrable majorant. Thus the finite sums and integrals pass to the homogeneous limit.

Summing over \(j\) is justified by the same absolute double-sum bound and the already established absolute covariance summability. This proves

\[
\chi(t)-\chi(s)=2\beta\int_s^t\Theta(u)\,du.
\]

All interpolation parameters remain admissible, in either ordering of \(s,t\). No infinite-source exponential density is introduced.

Consequently \(\chi'=2\beta\Theta\), continuously with one-sided endpoint derivatives. The existing \(p''=4\beta^2\chi\) proves

\[
p\in C^3([0,1]),\qquad
p'''(t)=8\beta^3\Theta(t),\qquad
\|p'''\|_\infty\le8\beta^3C_{\rm sum}.
\tag{2}
\]

## Finite transverse width

After removing free longitudinal ends at fixed width, the same moment limits and uniform estimates (1) apply to the infinite strip. Finite-row interpolation therefore identifies \(p_r'''=8\beta^3\Theta_r\).

The previously established joint parameter-and-width local convergence applies to third cumulants, which are polynomials in finitely many spin moments. Compactness of \(t\in[0,1]\) makes every fixed finite-offset sum converge uniformly. The common double tail then gives \(\sup_t|\Theta_r(t)-\Theta(t)|\to0\). Together with existing \(C^2\) convergence, this proves the asserted \(C^3\) convergence of \(p_r\).

## Actual finite segment

The segment source is bounded for each fixed \(N\), so normalized differentiation gives exactly

\[
f_N'''(t)=\frac{8\beta^3}{N}
\sum_{i,j,k=1}^N T_{\mu_{N,t}}(i,j,k).
\tag{3}
\]

All repeated indices are retained. Although \(\mu_{N,t}\) is not longitudinally homogeneous, it is critically dominated, so (1) holds uniformly in \(N,t\) and anchor \(i\).

The interior averaging can be stated quantitatively. Fix an offset cutoff \(R\) and a buffer \(L\). Let \(\varepsilon(L,R)\) bound the discrepancy between a shifted segment third cumulant and the homogeneous one at offsets bounded by \(R\), when all three probes are at least distance \(L\) from both segment ends. Uniqueness and compactness give \(\varepsilon(L,R)\to0\) as \(L\to\infty\) at fixed \(R\): any contrary sequence has a local limit agreeing with the homogeneous softened specification on every fixed neighborhood.

The two offset tails cost at most \(2C_{\rm tail}R^{-1/10}\). At most \(2(L+R+1)\) anchors lie in the boundary part, and each anchored total has absolute value at most \(C_{\rm sum}\). Hence the argument admits the bound

\[
\begin{aligned}
\sup_t\left|
\frac{f_N'''(t)}{8\beta^3}-\Theta(t)
\right|
\le{}&
2C_{\rm tail}R^{-1/10}
+(2R+1)^2\varepsilon(L,R)\\
&+\frac{4C_{\rm sum}(L+R+1)}{N}.
\end{aligned}
\tag{4}
\]

Taking \(N\to\infty\), then \(L\to\infty\), then \(R\to\infty\) proves uniform convergence of the third derivatives. Existing \(C^2\) convergence supplies the lower derivatives, yielding \(\|f_N-p\|_{C^3([0,1])}\to0\).

A fixed site near a fixed endpoint is never replaced by the homogeneous state. Only shifted interior anchors enter that local limit; the endpoint fraction is treated separately.

## Taylor statement and scope

The bounded third derivative gives a uniform second-order remainder \(O(|u|^3)\) for admissible increments. Uniform continuity of \(p'''\) gives a uniform third-order remainder \(o(|u|^3)\). Both statements include endpoints from the admissible side.

The proof uses the summable signed row tail, not the unresolved pointwise signed Gaussian-triangle inequality. It establishes neither a fourth pressure derivative nor analyticity and invokes no infinite enhanced-line state outside the critical domination range.

No tests, scans, or additional proof branches were introduced during this interface review.
