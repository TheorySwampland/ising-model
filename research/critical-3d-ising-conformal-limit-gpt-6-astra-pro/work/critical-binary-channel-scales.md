# The critical free-state bubble norm diverges: an unconditional channel-scale match

Date: 2026-10-03. This note discharges the assumption B_N -> infinity used in [full Gaussian/binary bracketing](binary-channel-bracketing.md), for full cubic observation windows in the specified infinite-volume critical free state. It does not prove B_N comparable to N, a source-information bound, or any conformal limit. The quantitative bubble input is a cited theorem, not a new result of this unit.

## 1. Keep the two bubble quantities distinct

Let G_c(z) be the two-point function of the critical nearest-neighbor Ising model on Z^3 in its infinite-volume free state. Define

\[
 \mathfrak b(R)=\sum_{\|z\|_\infty\le R}G_c(z)^2,\qquad
 D_N=\{0,\ldots,N-1\}^3,
\]

\[
 C_N=(G_c(x-y)^2)_{x,y\in D_N},\qquad
 B_N=\|C_N\|_{2\to2}.
 \tag{1}
\]

The primary source is Hugo Duminil-Copin and Romain Panis, arXiv:2404.05700v2, *New lower bounds for the (near) critical Ising and phi^4 models' two-point functions*. Equation (1.1) uses finite free-boundary measures; the paragraph following (1.2) defines their infinite-volume limit. Theorem 1.8 establishes divergence of the bubble in dimensions three and four. Remark 1.9, equation (1.42), strengthens this in dimension three to

\[
 \mathfrak b(16m)^2\ge c\log m\qquad(m\ge2).
 \tag{2}
\]

The source's B_m is the truncated SUM called mathfrak b here, not our finite-window covariance OPERATOR norm B_N. No power-law exponent is assumed. The version and checked passages are recorded in `input/sources/critical-bubble-channel-scale.json`.

## 2. The finite-window Rayleigh identity

The all-ones vector on D_N has squared norm N^3. Counting ordered pairs with a given displacement gives exactly

\[
 \frac{\mathbf1^{\mathsf T}C_N\mathbf1}{N^3}
 =\sum_{z\in\mathbb Z^3}G_c(z)^2
    \prod_{j=1}^3(1-|z_j|/N)_+.
 \tag{3}
\]

Every weight in the inner cube ||z||_infty <= floor(N/2) is at least 1/8. Positivity and the operator Rayleigh bound therefore give

\[
 \boxed{B_N\ge\frac18\mathfrak b(\lfloor N/2\rfloor)\longrightarrow\infty.}
 \tag{4}
\]

Take m=floor(N/32) in (2). For sufficiently large N it satisfies m>=2 and 16m<=floor(N/2). Hence, for some c_0>0 and all sufficiently large N,

\[
 \boxed{B_N\ge c_0\sqrt{\log N}.}
 \tag{5}
\]

The earlier infrared/MMS corollary gives B_N<=C_0 N. These bounds do not establish B_N comparable to N and do not close the inverse-bubble fourth-tensor estimate from the preceding batch.

Equations (3)--(5) use the infinite-state marginal on a growing observation cube. They are not asserted for an Ising measure whose free boundary is exactly that same cube: domain monotonicity only directly gives its covariance an upper bound by C_N. A separate boundary comparison would be needed to transfer the lower estimate to such finite-volume matrices. Every finite-source and finite-observation channel identity still applies to the infinite state, since it only uses its finite marginal distribution.

## 3. Exact inverse-bubble bracketing with no dimension-error sum

Write B_q for a binary symmetric channel of squared reliability q, and let H_N be any square-integrable target jointly distributed with the overlaps on D_N. For fixed alpha>0 put s_N=alpha/B_N. The bracketing theorem gives a complete-information comparison at this strength for every N, regardless of the number of observed coordinates.

Its elementary coefficient bounds yield the more explicit form, whenever B_N>4alpha,

\[
 \boxed{
 \mathcal I_{H_N}(B_{\alpha/(B_N+\alpha)}^{\otimes D_N})
 \le \mathcal I_{H_N}(\sqrt{\alpha/B_N}X+Z)
 \le \mathcal I_{H_N}(B_{\alpha/(B_N-3\alpha)}^{\otimes D_N}).}
 \tag{6}
\]

For the lower bound, q_-(s)>=s/(1+s). For the upper bound, q_+(s)<=(s/(1-3s)) for s<1/4. Monotonicity of binary-channel prediction information in q follows by adding independent sign noise. Applying these facts to the already proved all-coordinate comparison proves (6); no local approximation is summed over N^3 sites.

The two normalized endpoint strengths are alpha/(1+alpha/B_N) and alpha/(1-3alpha/B_N). By (5), both differ from alpha by O_alpha((log N)^(-1/2)). This is a bound on channel parameters, NOT a quantitative bound on their information difference. Existence and continuity of any limiting information curve would still need proof. Uniform bounds on a fixed strength interval transfer directly without that extra premise.

Thus the leading-scale equivalence of the binary and Gaussian information problems no longer requires a conjectural B_N~N, a critical exponent, or the Gaussian-field-tail condition log|D_N|=o(B_N). The remaining source-sensitive inverse estimate in [the source-reduction note](binary-ising-source-reduction.md), equation (14), and any positive lower bound on its source ratio remain separate obligations.

## Evidence

The primary bubble theorem and its free-state convention were read directly. The short all-size derivation (3)--(6) is elementary. `checks/check_critical_binary_scales.py` independently counts finite-window displacements and verifies the Rayleigh weight and rational endpoint algebra; it does not test an infinite-volume critical bubble numerically. This note has self-review, not independent-agent or proof-assistant certification. All writes remain confined to the continuation unit.
