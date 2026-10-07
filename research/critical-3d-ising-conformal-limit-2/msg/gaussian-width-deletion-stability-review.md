# Review of Gaussian width deletion stability

Date: 2026-10-07. Reviewer: Lacia. **Verdict: pass.** Lacia independently reconstructed the spectral comparison, removed-pair estimate, width derivatives, and history averaging, then read the complete [main proof](gaussian-width-deletion-stability.md), equations (1)–(28). The required [annealed deletion budget](annealed-defect-deletion.md#actual-successive-deletion) and its [independent review](annealed-defect-deletion-review.md) were read. The cited peer [spectral argument, §3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-variance-spectral-coercivity.md) was checked read only. One additional agent independently verified the exact spectral comparison and pair exponential moments. No substantive correction is needed.

## Original pair moment

The original critical free-state covariance is stationary and positive definite, so it has a finite positive spectral measure. For every real \(M>0\), the full Poisson expansion is
\[
\widehat w_M(p)=(2\pi)^{3/2}M^3
\sum_{z\in\mathbb Z^3}e^{-M^2|p+2\pi z|^2/2}>0.
\]
For \(\lambda\ge1\), comparison of every term gives \(\widehat w_{\lambda M}\le\lambda^3\widehat w_M\). Squaring and integrating against the positive spectral measure proves \(V(\lambda M)\le\lambda^6V(M)\), without discarding any Poisson index or assuming a spectral density. Gaussian summability and \(|G(x)|\le1\) justify the Fourier and covariance sums.

Real-space covariance positivity makes \(\pi_N\) a probability. Reweighting its two Gaussian source factors by \(e^{\theta T_N}\) changes their width to \(N/\sqrt{1-\theta}\). Thus (13), including its exponent three, follows exactly for \(0\le\theta<1\).

The finite-box argument does not incorrectly impose stationarity on a free box. GKS bounds its reweighted numerator by the original infinite-state variance. Once \(V_H(N)\ge V(N)/2\), which holds eventually at each fixed \(N\), the bound becomes \(2(1-\theta)^{-3}\). The same box threshold works for every \(\theta<1\). This supplies uniform constants for the stated limsup, without a rate of exhaustion uniform in \(N\).

## Removed pair and derivative

The zero-extended covariance satisfies \(0\le G_A(u,v)\le G_H(u,v)\) coefficientwise. Therefore \(\eta_A=(1-G_A/G_H)\pi_{N,H}\) is a positive submeasure, with zero-mass conventions harmless, and its mass is exactly the reference-width variance loss. The covariance quotient is independent of the observing width because the graph and its couplings are frozen.

The two identities in (16) follow by direct source reweighting. The denominator bound is valid even for smaller observing widths: (14) at \(\theta=1/2\) gives \(Ee^{T/2}\le16\), hence \(ET\le2\log16\). Jensen then gives the stated positive lower bound \(c_a\). The bound depends on the fixed lower width ratio, not on the source scale or box.

For \(x=e^{-2t}T\), differentiation gives \(x'=-2x\) and \((e^{s(t)T})'=2xe^{s(t)T}\). Consequently the exact polynomial recurrence is
\[
P_{k+1}(x)=2x[P_k(x)-P_k'(x)],
\]
with degree at most \(k+1\). This checks both its sign and its normalization.

Hölder uses conjugate exponents \(1/\alpha\) and \(1/(1-\alpha)\). Since the submeasure density lies in \([0,1]\), its first factor is bounded by \(\ell^\alpha\). The exponential rate in the second factor is at most
\[
\frac{1-b^{-2}}{1-\alpha}<1.
\]
This inequality is precisely \(\alpha<b^{-2}\). The strict gap absorbs every fixed polynomial into an exponential with parameter below one. It proves (21) uniformly over the entire fixed width interval and every specified finite derivative order. For \(b=1\), a positive exponential parameter absorbs the polynomial. No endpoint exponent is used.

The lower denominator bound and the same moment argument control all original variance derivatives. The Leibniz recursion (24) then proves the claimed \(C^r\) ratio estimate by induction. Derivatives are with respect to \(t=\log(M/N)\), exactly as defined in the theorem; no derivative of the history distribution occurs.

On the event that the variance ratio stays in \([1/2,1]\), the derivatives of the logarithm and inverse square root are uniformly bounded as scalar functions of that ratio. Every composition term contains at least one controlled loss factor; its remaining factors are bounded. Products of \(\ell^\alpha\) are at most \(\ell^\alpha\). The order-zero functions also vanish at loss zero. This proves (26). The main note correctly defines the restricted expression as zero outside its good event, so no logarithm or inverse is evaluated at extinction.

## History and critical passage

Every realized remainder satisfies the deterministic estimate. Covariance domain order makes its reference-width loss increase with the deletion index, so the final loss bounds all earlier estimates. There is no sum over the history or over the continuum of widths. Concavity gives
\[
E\ell_m^\alpha\le(E\ell_m)^\alpha
\le\min\{1,2m\delta_{N,H}\}^{\alpha}.
\]
Markov at loss threshold \(1/2\) yields (8), and the composition bound gives (9) on the same history-wide good event. The constants remain independent of the deletion count.

For each fixed \(N,m,a,b,\alpha,r\), the Gaussian source is absolutely summable. Deterministic source tails and free exhaustion give convergence of its original second and fourth moments, with positive limiting variance. Thus the original defect and every right side converge. Together with the eventual finite-box exponential-moment bound, this proves exactly the finite-box limsup statements (7)–(9). No limiting random-domain law, convergence of complete component histories, or uniqueness on an infinite punctured domain is required. Only after this passage may \(N\) and \(m=m_N\) vary.

Finally, the slope difference in (28) is exactly one half of \(\partial_t\log v_j\), and the inverse-square-root ratio is the ratio of the two actual normalization coefficients. These consequences preserve the same good-event restriction. The theorem compares each remainder with its original model across a fixed width window. It proves neither a scale-Cauchy estimate for the original normalization nor a limiting exponent or amplitude, and it does not compare independently resampled deletion histories. The audit uses analytic identities and inequalities, not numerical extrapolation.
