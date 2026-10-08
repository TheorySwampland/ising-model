# Sparse physical observation of a homogeneous line change

Research date: 2026-10-08. This note proves two-sided information bounds independent of the number of observed spins for specified sparse physical observation sets. The source change is the full homogeneous softened line. In particular, observations on an infinite quadratic transverse ray retain mutually absolutely continuous laws and every finite likelihood and inverse-likelihood moment, including at full source strength. The proof retains a spatial magnetization factor in the existing ghost-pinning argument and then uses conditional Bernoulli likelihoods.

This is sparse observation under a homogeneous source change, distinct from sparse changes of the source observed on a complete slab. No dense-plane or complete-slab reverse-entropy bound is inferred.

## Conditional spatial budget

Use the actual homogeneous softened-line family \(\mu_\theta\), \(0\le\theta\le1\), from [pinned-pattern-line-transfer.md](../work/pinned-pattern-line-transfer.md). In its fixed gauge and coordinates the row bonds have endpoints \(x_z=(0,0,z)\), \(y_z=(1,0,z)\), energies \(E_z=2\beta\sigma_{x_z}\sigma_{y_z}\), and coupling \(-\beta+2\beta\theta\). Put \(\beta=\beta_c\), \(K=K_{\rm IR}\ge1\), and \(c_0=1-\tanh(6\beta)>0\).

Let \(a_1,a_2,\ldots\) be distinct physical vertices in \(\{z=0\}\), in a fixed deterministic order. Write \(A_{j-1}=\{a_1,\ldots,a_{j-1}\}\). For a finite set \(A\) and an unpinned vertex \(a\), define

\[
M_A(v)=\min\left\{1,\sum_{b\in A}G_c(v,b)\right\},
\]

\[
\begin{aligned}
\mathcal C_{A,a}(z)
={}&G_c(x_z,a)M_A(y_z)+M_A(x_z)G_c(y_z,a)\\
&+2M_A(a)M_A(x_z)M_A(y_z),\\
\Gamma_A(a)
={}&\frac{2\beta}{c_0}\sum_{z\in\mathbb Z}\mathcal C_{A,a}(z),
\qquad \Gamma_j=\Gamma_{A_{j-1}}(a_j).
\end{aligned}
\tag{1}
\]

The empty-set budget is zero. Each sum in (1) is finite: for a fixed finite planar set, every factor linking it to a row endpoint is \(O((1+|z|)^{-1})\), so the products have summable inverse-square tails.

For every history \(\xi\in\{-1,1\}^{A_{j-1}}\), every \(\tau\in\{-1,1\}\), and every admissible amplitude,

\[
\boxed{\quad
\left|\partial_\theta
\log\mu_\theta(\sigma_{a_j}=\tau\mid\sigma_{A_{j-1}}=\xi)
\right|\le\Gamma_j.
\quad}
\tag{2}
\]

All finite conditional probabilities are positive, and the derivatives are continuous with the usual one-sided endpoint interpretation.

Let \(P_\theta^{(n)}\) be the actual law of the first \(n\) observed spins, and put \(d=|t-s|\). For every \(\alpha>1\),

\[
\boxed{\quad
D_\alpha(P_t^{(n)}\Vert P_s^{(n)}),\qquad
D_\alpha(P_s^{(n)}\Vert P_t^{(n)})
\le\frac\alpha2d^2\sum_{j=1}^n\Gamma_j^2.
\quad}
\tag{3}
\]

At \(\alpha=1\), the coefficient is \(1/2\) for each directed relative entropy; the Jeffreys divergence is at most \(d^2\sum_{j\le n}\Gamma_j^2\). Lower positive Rényi orders are bounded by monotonicity.

If \(\sum_j\Gamma_j^2<\infty\), the two laws on the full countable observation set are mutually absolutely continuous, and (3) holds with the infinite sum. If the stronger condition \(\sum_j\Gamma_j<\infty\) holds, their logarithmic density satisfies

\[
\boxed{\quad
\left\|\log\frac{dP_t}{dP_s}\right\|_\infty
\le d\sum_j\Gamma_j,
\qquad
e^{-d\sum_j\Gamma_j}\le\frac{dP_t}{dP_s}
\le e^{d\sum_j\Gamma_j}.
\quad}
\tag{4}
\]

## Retained magnetization in the ghost comparison

The existing finite-pattern proof represents prescribed signs on \(A\) by signed couplings to a free ghost spin, takes their strength to infinity, and applies the normalized signed energy product theorem before that limit. The positive reference has nonnegative fields at \(A\) after fixing the ghost to plus. Its magnetization obeys \(m_A(v)\le M_A(v)\), and its truncated covariance is bounded by the zero-field physical propagator.

Retain the factor \(m_A(a)\) in its reference two-point function:

\[
G_J(x,a)
=\operatorname{Cov}_A^+(\sigma_x,\sigma_a)+m_A(x)m_A(a)
\le G_c(x,a)+M_A(x)M_A(a),
\qquad
G_J(x,g)\le M_A(x).
\tag{5}
\]

These are exactly the positive-field inputs already used in the earlier proof, with their spatial factors retained. In particular, the magnetization bound follows by sequential plus pinning; it is not obtained by integrating a constant covariance estimate to infinite field.

For arbitrary signs on the actual preceding pins, a further unpinned vertex \(a\) still has one-site field bounded by \(6\beta\). The denominator in the exact binary conditioning identity is therefore at least \(c_0\). Apply the signed energy product comparison to the physical energy \(X_z=\sigma_{x_z}\sigma_{y_z}\) and \(\sigma_a\sigma_g\). Equation (5) then gives

\[
\left|
\mathbb E_\theta[X_z\mid\sigma_A=\xi,\sigma_a=\tau]
-\mathbb E_\theta[X_z\mid\sigma_A=\xi]
\right|
\le c_0^{-1}\mathcal C_{A,a}(z).
\tag{6}
\]

The estimate is uniform in the signs, amplitude, and finite free physical volume. The ghost fields are auxiliary finite-graph couplings; they are not assumed critically bounded. Their hard-pin limit and the physical canonical limit pass as in the established finite-pattern theorem, using finite energy for each fixed observed atom.

That theorem also supplies the actual homogeneous derivative of every finite-pattern log probability. Subtract the score of the history from the score of the history with the new spin. The common unconditional mean cancels, leaving

\[
\begin{aligned}
\partial_\theta\log\mu_\theta(\sigma_a=\tau\mid\sigma_A=\xi)
=2\beta\sum_{z\in\mathbb Z}
\bigl(&\mathbb E_\theta[X_z\mid\sigma_A=\xi,\sigma_a=\tau]\\
&-\mathbb E_\theta[X_z\mid\sigma_A=\xi]\bigr).
\end{aligned}
\tag{7}
\]

The two original score series and the series in (7) converge absolutely. Summing (6) proves (2). Thus (2) is an actual conditional likelihood derivative, not an assumption about a transported Fisher expectation.

## Conditional likelihood transfer

For completeness, the needed scalar mechanism from [conditional-bernoulli-renyi-transfer.md](conditional-bernoulli-renyi-transfer.md) is short. At a fixed history, write \(\lambda_\theta\) for the conditional Bernoulli log odds. Equation (2) gives \(|\partial_\theta\lambda_\theta|\le2\Gamma_j\), hence \(|\lambda_t-\lambda_s|\le2d\Gamma_j\).

The Bernoulli log normalizer \(\psi(\lambda)=\log(1+e^\lambda)\) has \(0\le\psi''\le1/4\) on the entire real line. If \(\delta=\lambda_t-\lambda_s\), its exact Rényi logarithmic moment is

\[
\psi(\lambda_s+\alpha\delta)-\alpha\psi(\lambda_s+\delta)
+(\alpha-1)\psi(\lambda_s)
\le\frac{\alpha(\alpha-1)}8\delta^2
\le\frac{\alpha(\alpha-1)}2d^2\Gamma_j^2.
\tag{8}
\]

The first inequality follows by integrating \(\psi''\) with nonnegative kernels on the scalar logit interval. The extrapolated scalar logit in (8) is an identity for a two-state law; it changes no physical Ising coupling.

Under \(P_s\), the finite observed likelihood is the product of the successive conditional likelihoods. Conditioning its \(\alpha\)-power on the previous history and applying (8), then iterating, gives

\[
\mathbb E_{P_s}\left(\frac{dP_t^{(n)}}{dP_s^{(n)}}\right)^\alpha
\le\exp\left[\frac{\alpha(\alpha-1)}2d^2
\sum_{j=1}^n\Gamma_j^2\right].
\tag{9}
\]

Swap the endpoints for the reverse bound. The finite-alphabet limit \(\alpha\downarrow1\), or the entropy chain rule, gives the relative-entropy assertions. Each conditional estimate holds uniformly over its history, so no history law is replaced by another amplitude's law.

When \(\sum_j\Gamma_j^2<\infty\), the finite likelihood ratios form a mean-one martingale under \(P_s\), bounded in every fixed \(L^\alpha\), \(\alpha>1\), by (9). Their \(L^1\) limit defines \(P_t\) on all observed coordinates because it has the correct finite restrictions. The same argument in reverse proves mutual absolute continuity. Fatou passes every fixed Rényi moment bound. This supplies likelihood and inverse-likelihood moments of all finite positive orders.

Under \(\sum_j\Gamma_j<\infty\), the conditional log-likelihood increments are bounded by \(d\Gamma_j\). Their series converges uniformly over spin configurations. Normalization passes to its positive exponential, proving (4) directly. Square summability alone is not promoted to a bounded density claim.

## Explicit polynomial observation ray

Take a separation scale \(R\ge2\) and an exponent \(p\ge2\), and observe

\[
a_j=(\lceil Rj^p\rceil,0,0),\qquad j\ge1.
\tag{10}
\]

For the following estimates it is enough to use the deterministic envelope

\[
u_j(z)=\frac{K}{\max\{(R/2)j^p,|z|\}},
\qquad
V_{j-1}(z)=\sum_{i<j}u_i(z),
\qquad
T_j=M_{A_{j-1}}(a_j).
\]

The denominator is at least one. Both physical propagators from \(a_j\) to the row endpoints are bounded by \(u_j\), since \(\lceil Rj^p\rceil-1\ge(R/2)j^p\). Equation (1) gives the convenient upper bound

\[
\Gamma_j\le\frac{4\beta}{c_0}
\left[\sum_z u_j(z)V_{j-1}(z)
+T_j\sum_zV_{j-1}(z)^2\right].
\tag{11}
\]

For real \(1\le r\le q\), monotonicity of the positive summand and an integral over \([0,\infty)\) give

\[
\sum_{z\in\mathbb Z}
\frac1{\max\{r,|z|\}\max\{q,|z|\}}
\le\frac{5+2\log(q/r)}q.
\tag{12}
\]

Indeed the zero term is at most \(1/q\), and the integral over the positive half-line is \((2+\log(q/r))/q\). Therefore, for \(i\le j\),

\[
\sum_z u_i(z)u_j(z)
\le\frac{2K^2}{Rj^p}\left[5+2p\log(j/i)\right].
\]

Use \(\sum_{i<j}\log(j/i)\le j\), and put \(A_p=5+2p\). Summing the preceding kernel yields

\[
\sum_z u_jV_{j-1}\le\frac{2K^2A_p}{R}j^{1-p},
\qquad
\sum_zV_{j-1}^2\le\frac{4K^2A_p}{R}
\sum_{i<j}i^{1-p}.
\tag{13}
\]

The second bound sums over the larger of the two indices; counting the diagonal twice only enlarges it.

For \(i<j\), the rounding error gives
\(\lceil Rj^p\rceil-\lceil Ri^p\rceil\ge(R/2)(j^p-i^p)\).
Also \(j^p-i^p\ge j^{p-1}(j-i)\). Hence, writing \(H_m=\sum_{i=1}^m i^{-1}\),

\[
T_j\le\frac{2K}{R}j^{1-p}H_{j-1},
\qquad
\Gamma_j\le\frac{8\beta K^2A_p}{c_0R}j^{1-p}
\left[1+\frac{4K}{R}H_{j-1}\sum_{i<j}i^{1-p}\right],
\quad j\ge2.
\tag{14}
\]

Here \(\Gamma_1=0\), because an individual spin is fair under every zero-field amplitude.

## Infinite quadratic ray

Set \(p=2\). Then \(A_p=9\), and (14) becomes

\[
\Gamma_j\le\frac{G_R}{j}
\left[1+\frac{4K}{R}H_{j-1}^2\right],
\qquad
G_R=\frac{72\beta K^2}{c_0R}.
\tag{15}
\]

Since \(H_{j-1}\le1+\log j\),

\[
\sum_{j\ge1}\Gamma_j^2
\le70G_R^2(1+4K/R)^2
\le\frac{C_2}{R^2},
\qquad
C_2=70\left(\frac{72\beta K^2}{c_0}\right)^2(1+2K)^2.
\tag{16}
\]

One elementary bound used here is \(\sum_{j\ge1}(1+\log j)^4/j^2\le70\). Its continuous summand is unimodal, with integral \(65\) on \([1,\infty)\) and maximum \(16/e^2\); bounding the sum by that integral plus twice the maximum gives a number below \(70\).

Let \(P_\theta^{R,2}\) be the law of the full infinite physical spin record on the ray (10). Equations (3) and (16) prove actual mutual absolute continuity and, for every \(\alpha>1\),

\[
\boxed{\quad
D_\alpha(P_t^{R,2}\Vert P_s^{R,2}),\qquad
D_\alpha(P_s^{R,2}\Vert P_t^{R,2})
\le\frac{\alpha C_2}{2R^2}|t-s|^2.
\quad}
\tag{17}
\]

Each relative entropy has coefficient \(C_2/2\), and the Jeffreys divergence is at most \(C_2|t-s|^2/R^2\). The same bounds hold uniformly for every finite prefix. Thus a fixed-strength homogeneous line change becomes small in both entropy directions on this entire infinite record as \(R\to\infty\). No bound on its max-relative entropy is asserted from the quadratic-ray envelope.

## Bounded density for a faster ray

For \(p>2\), define

\[
Z_p=1+\frac1{p-2},\qquad
Y_p=1+\frac1{p-2}+\frac1{(p-2)^2},
\]

\[
\Lambda_{R,p}=
\frac{8\beta K^2(5+2p)}{c_0R}
\left(1+\frac{4KZ_p}{R}\right)Y_p.
\tag{18}
\]

Integral comparison gives \(\sum_{i\ge1}i^{1-p}\le Z_p\) and \(\sum_{j\ge1}j^{1-p}(1+\log j)\le Y_p\). The latter summand is decreasing on \([1,\infty)\) when \(p>2\). Equation (14) therefore implies \(\sum_j\Gamma_j\le\Lambda_{R,p}=O_{\beta,K,p}(R^{-1})\).

For the full infinite record \(P_\theta^{R,p}\),

\[
\boxed{\quad
\left\|\log\frac{dP_t^{R,p}}{dP_s^{R,p}}\right\|_\infty
\le |t-s|\Lambda_{R,p},
\qquad
e^{-|t-s|\Lambda_{R,p}}
\le\frac{dP_t^{R,p}}{dP_s^{R,p}}
\le e^{|t-s|\Lambda_{R,p}}.
\quad}
\tag{19}
\]

Equation (3) also gives every finite-order Rényi bound in both directions, using \(\sum_j\Gamma_j^2\le\Lambda_{R,p}^2\). In particular each directed relative entropy is at most \(|t-s|^2\Lambda_{R,p}^2/2\).

## Scope and review

For every distinct amplitude pair \(s\ne t\), the actual complete-configuration Gibbs laws are mutually singular by the [line-coupling equivalence theorem](../work/line-coupling-equivalence.md): the homogeneous row has infinitely many identical nonzero coupling increments. Equations (17) and (19) concern their sparse physical observations and are consistent with that global singularity.

These estimates remove observation cardinality from the information bound for the stated geometries. They do not remove it for dense plane observations or bound reverse entropy on a complete physical slab. The observation order is deterministic and the conditional estimates hold for every observed spin history. No Gaussian channel, random erasure, hidden susceptibility substitution, or inadmissible physical amplitude occurs.

The coordinating lattice-response author proposed the explicit polynomial ray and its quadratic refinement and independently checked the spatial kernel constants. This branch derived the retained-magnetization pin envelope and its spatial summation, with that author checking the resulting bounds. The companion conditional Bernoulli Rényi argument was supplied by `check_gauge_response` and independently read and reconstructed here at its application. The established ghost-pinning and actual homogeneous differentiation theorems are used as inputs without rerunning their old proofs. The [independent actual-file source review](sparse-observation-line-transfer-review.md) passed all nineteen equations, constants, and scope qualifications without correction before canonical promotion. Only this message note was written; no canonical file, navigation file, numerical scan, or commit was changed.

## Canonical promotion check

The promoted [canonical sparse-observation theorem](../work/sparse-observation-line-transfer.md) was read in full and compared with this source. All nineteen equations, conditional-score and information proofs, spatial constants, infinite-record identifications, and scope agree. The three changed dependency links point to the same inputs; the remaining difference is the source and review paragraph. No mathematical or editorial correction was needed.

This is the author's equivalence check. The source's independent audit passed before promotion; the separate [independent actual-file review](sparse-observation-line-transfer-review.md) subsequently passed all nineteen equations in the canonical theorem without correction.
