# Critical-model application and the ultraviolet scale of fourth-cycle control

Date: 2026-10-03. This note specializes the [fourth-cycle theorem](overlap-fourth-cycle-control.md), after checking the dimension and temperature range of the primary infrared input. It discharges the unnormalized pointwise hypothesis for the prescribed critical free state. It does not establish B_N comparable to N, a mixed source bound, or the full conformal scaling limit.

## 1. The known pointwise upper bound applies to the fixed critical model

The required primary inputs are Proposition 5.1, equation (5.4), and Theorem 5.6, equation (5.24), of Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4#S5). The former holds for nearest-neighbor ferromagnets in all dimensions, and the latter explicitly has d>2 and beta<=beta_c. These are auxiliary reflection-positive estimates, not an application of the paper's four-dimensional Gaussian scaling-limit theorem. Their specialization and use here are explicit.

For the homogeneous Ising model on Z^3, let S_beta(x)=E_beta sigma_0 sigma_x and chi_R(beta)=sum_{||y||_infty<=R}S_beta(y). The sliding-scale estimate with lower scale one, together with chi_1<=27, gives

\[
 \chi_R(\beta)\le C R^2
 \quad\text{uniformly for }\beta_c/2\le\beta<\beta_c.
 \tag{1}
\]

The constant depends on the fixed model, not R or beta in this interval. Let R=||x||_infty>=3 and r=floor(R/3). For each ||y||_infty<=r, MMS gives S_beta(y)>=S_beta(x). Therefore

\[
 (2r+1)^3 S_\beta(x)\le\chi_r(\beta)\le Cr^2,
 \qquad
 S_\beta(x)\le\frac{K}{1+\|x\|_\infty}.
 \tag{2}
\]

The bounded-distance cases use S_beta<=1. The averaging set is the inner cube of radius floor(R/3); reversing this MMS comparison or averaging only over a farther annulus would not justify the bound.

Now take any finite free nearest-neighbor subgraph Lambda of Z^3 with the homogeneous coupling beta. GKS domain monotonicity yields G_{Lambda,beta}(x,y)<=S_beta(x-y). At fixed finite Lambda its correlations are continuous in beta. Sending beta up to beta_c in this inequality gives

\[
 \boxed{G_{\Lambda,\beta_c}^{\mathrm f}(x,y)
 \le\frac{K}{1+\|x-y\|_\infty},}
 \tag{3}
\]

uniformly in Lambda. Passing through the defining free-box exhaustion proves the same bound for the specified infinite critical free state. This passage does not assume a conformal limit, a power-law asymptotic, or an exact anomalous exponent. It also avoids a need to interchange the infinite-volume and critical-temperature limits: continuity is used only at fixed finite Lambda before the free-box limit.

The source record is [stored here](../input/sources/ising-infrared-bound.json). The finite critical state and diagonal G(x,x)=1 fix the conventions; no numerical estimate of beta_c is used.

## 2. Unconditional complete fourth-tensor bound at signal strength alpha/N

Let D_N be any subset of an N by N by N box, with correlations either from the infinite critical free state or from any finite critical free subgraph containing it. Put C_N=(G(x,y)^2)_{x,y in D_N} and X_x=sigma_x sigma'_x. Equations (3) and (6) of the fourth-cycle note give

\[
 \operatorname{tr}(C_N^4)\le C_0N^4,
 \qquad
 \boxed{\|\kappa_4(Y_{\alpha/N})\|_F^2\le36 C_0\alpha^4,}
 \tag{4}
\]

where Y_s=sqrt(s)X+Z uses all coordinates of D_N and independent standard Gaussian noise. The constant C_0 depends only on the fixed critical model. Every finite tensor entry and every summed bound passes to the free-state limit with fixed D_N; the constant is independent of that set's size. This is an actual-model, full-coordinate fourth-tensor statement.

An inverse-bubble application must still be distinguished from (4). Writing B_N=||C_N||, (3) gives B_N<=C N but does not prove B_N>=cN. Thus s=alpha/N cannot be relabeled s=alpha/B_N without further input. If B_N>=bN is separately available on a sequence, (4) holds there at alpha/B_N with an additional b^(-4) factor. No such lower bound is established here.

## 3. A normalized envelope avoids the assumption B_N comparable to N

A second, conditional criterion is more flexible. Assume that for some fixed p with 3/2<p<9/4 and K_0<infinity,

\[
 C_N(x,y)\le K_0 B_N N^{-3}
 \left(\frac{1+\|x-y\|_\infty}{N}\right)^{-p}
 \quad(x,y\in D_N).
 \tag{5}
\]

This is a B_N-normalized envelope, not a restatement of (3). Under (5),

\[
 \boxed{\operatorname{tr}(C_N^4)\le C_pK_0^4 B_N^4,
 \qquad\|\kappa_4(Y_{\alpha/B_N})\|_F^2
 \le36C_pK_0^4\alpha^4.}
 \tag{6}
\]

To prove this, set w_p(x)=(1+||x||_infty)^(-p). The same near/far split as in the fourth-cycle note gives

\[
 (w_p*w_p)(r)\le c_p(1+\|r\|_\infty)^{3-2p}.
 \tag{7}
\]

The near-region sum uses p<3; the outer tail and the radius-zero sum use 2p>3. Squaring the convolution bound and summing over a cube uses 4p<9:

\[
 \sum_{\|r\|\le N}(1+\|r\|)^{6-4p}\le c'_pN^{9-4p}.
\]

The normalization in (5), the at most N^3 choices of a center, and this last bound give the exponent identity

\[
 N^{4p-12}\,N^3\,N^{9-4p}=1,
\]

proving (6). At p=9/4 this proof instead gives a logarithmic loss. The finite diagonal is not dropped in any of these sums.

The envelope itself must still be proved on the sequence where it is used. The criterion permits B_N=o(N); its constant is independent of N but can deteriorate as p approaches the endpoint 9/4. No source cumulant or complete even-gap control follows from it alone.

## 4. An exact local threshold that any full-tensor method must respect

Every overlap coordinate is a fair sign, so kappa(X_i,X_i,X_i,X_i)=-2. These diagonal entries alone imply

\[
 \boxed{\|\kappa_4(Y_{\alpha/B_N})\|_F^2
 \ge4\alpha^4\frac{|D_N|}{B_N^4}.}
 \tag{8}
\]

Consequently a volume-independent upper bound on this full Frobenius tensor at fixed alpha>0 requires B_N at least of order |D_N|^(1/4). For full cubic boxes this is N^(3/4). This is a necessary condition for this particular tensor norm, not a necessary condition for a CFT or an even Poincare gap.

The exponent threshold in (5) is consistent with (8): at a diagonal entry, (5) already forces B_N>=K_0^(-1)N^(3-p), which grows faster than N^(3/4) when p<9/4. Contact indices cannot be ignored to improve the stated full-tensor conclusion. Renormalized or spatially separated observables would be a different assertion.

## Evidence and remaining task

This corollary uses the checked primary MMS and infrared statements, the complete fourth-cycle proof, and elementary finite-volume continuity. The preceding exact checker already includes all repeated-index entries and the fourth-cumulant Gaussian scaling identity; it does not constitute a numerical verification of an infinite-volume infrared theorem. The normalized-envelope argument is an analytic convolution proof, not a measured critical exponent.

The two formerly conditional pieces are now distinguished: the unnormalized envelope (3) is established for the specified model from the primary inputs; the B_N-normalized envelope (5) and inverse-bubble lower comparison are not established. Neither (4) nor (6) controls the five-slot mixed source tensor or the complete nonlinear source posterior. All original continuum construction and conformal-symmetry obligations remain.
