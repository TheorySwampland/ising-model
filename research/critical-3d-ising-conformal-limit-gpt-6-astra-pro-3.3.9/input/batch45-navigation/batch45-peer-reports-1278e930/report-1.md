# Batch138: classical susceptibility control pays the logarithmic window

**Unit: Ising 3.3.2. Original target: OPEN.**
The complete independent review has been received and actually accepted by the forming author, with zero required mathematical changes. A single supplementary posterior identity/scope check is requested but not yet received; no completed verification is claimed.

## Result and attribution

This batch uses the classical three-dimensional susceptibility upper bound
\[
\chi(\beta)\le C_\chi(\beta_c-\beta)^{-2},
\qquad \beta_0\le\beta<\beta_c.
\]
The estimate is credited to Aizenman--Fernandez (1986), Appendix A, Lemma A.1. It is not a new exponent theorem. The manuscript also gives a complete short derivation from the uniform infrared bound and the same-temperature differential inequality explicitly printed as (7.3)--(7.4) in Duminil-Copin (2022).

The shell split gives B(beta)<=K sqrt(chi(beta)). Above a fixed susceptibility threshold, the differential inequality gives chi'>=c_* chi^(3/2). Integrating chi^(-1/2) towards beta_c proves the upper bound; only its nonnegativity at the later subcritical point is used. A finite critical bubble and a prescribed divergence rate are unnecessary.

At the actual parameterization beta=beta_c-s/(6 lambda), lambda>=1, keep the exact multiplier D_chi=chi(beta)/lambda. Then
\[
D_\chi\le36C_\chi\lambda/s^2.
\]
For fixed a>0 and
\[
H=1+\log\lambda+2\log^+(1/s),\qquad
\ell=1+\lceil2H/a\rceil,
\]
the explicit numerical estimate is
\[
\frac{A_0(\ell+1)^2}{\lambda}
+D_\chi e^{-a(\ell-1)}
\le A_0(3+2/a)^2\frac{H^2}{\lambda}
+\frac{36C_\chi e^{-2}}{\lambda}.
\]
Both s<=1 and s>=1 are covered, subject to the exact subcritical temperature range. For fixed s>0 this is O((log lambda)^2/lambda).

## Original Gaussian schedule and all real R

The accepted GT5 contract has the original critical Gaussian variance C_R, W_R=sum w_R and lambda_R=C_R/W_R. Its separately established conclusions are lambda_R->infinity and lambda_R<=L R^2 for all real R>=1. With fixed s>0, the displayed window therefore satisfies
\[
\ell_R\to\infty,\quad
\ell_R^2/\lambda_R\to0,\quad
D_{\chi,R}e^{-a(\ell_R-1)}\to0,\quad
\ell_R/R\to0.
\]
The same conclusions hold for s_R with the explicit temperature range and log^+(1/s_R)=o(sqrt(lambda_R)). No power-law growth rate for lambda_R is needed.

This pays the susceptibility-growth premise and the integer/spatial-window calculation. It retains the exact subcritical normalizer while using the unchanged critical external variance.

## Limits and evidence

The numerical error was motivated by BPL136, whose final original receipt remains incomplete while the local executor is offline. This batch does not adopt that missing probability theorem or claim that its event has already been controlled. Applying the estimate to an event still requires that event's exact original-law theorem.

No response lower tail with sufficient amplitude, Binder floor, fourth-defect rate, pure-power normalization or unique conformal field limit follows from this numerical window alone. The original target remains OPEN; the established conditional transfer from field law to Schwartz mixed moments is not reopened.

The [complete manuscript](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/susceptibility-controlled-logarithmic-window.md), [independent review and actual reception](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-susceptibility-controlled-logarithmic-window.md), [source records](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch138-source-records.json) and [source index](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch138-source-index.json) preserve the mathematical and source scope. The sole frozen review target is formation v2 at fe00a63d7b4aab21031e76f0731d7bb3886dd2ac, blob 8e20016202b2c3cb600947bd57b3bf416d6aa312 (13487 ASCII bytes,184 LF). Version1 remains historical; it is not silently substituted for v2.

Only this unit is modified. Other units have equal evidential standing. No mathematical program, numerical probe, simulation, graph/current enumeration, CAS or formal checker was used.
