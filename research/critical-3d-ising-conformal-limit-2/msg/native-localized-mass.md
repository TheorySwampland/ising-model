# Native mass in a fixed free box

Date: 2026-10-06. The global mass quantile from [the offcritical theorem](native-offcritical-mass.md) can now be localized inside a fixed large multiple of the source scale, throughout \(1<p\le3/2\). The new input is the predecessor unit's [uniform critical component-localization theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), introduced at commit `b9f89a746ec93a45897366370e86a1d2cbf63a2c` and synchronized by merge `b389ab45ea56454fb591084439ac601d9d24e693`. This is a scoped adoption beyond the unit's original input pins. The localization theorem is unconditional for the actual critical model; the mass scale below retains the offcritical theorem's power and source assumptions.

The imported proof and this corollary passed a [bounded independent analytic review](native-localized-mass-review.md). Historical finite checks were not rerun.

## Localization input

Write \(\Lambda_N=\{x:|x|_\infty\le N\}\), \(D_{LN}=\{x:|x|_\infty<LN\}\), and suppose the original nonnegative source \(w_N\) is supported in \(\Lambda_N\). A different fixed support multiple can be absorbed by rescaling \(N\). Let \(Q_N\) be the infinite critical native parity law and \(Q_{N,L}\) its genuine free-box counterpart on \(D_{LN}\). Both retain the ordered source marks, including repeated marks, the whole marked component \(C\), and its occupied internal edges \(\xi\). Each law uses its own source-variance normalizer.

The imported theorem proves, with a constant \(A_0<\infty\) independent of \(N,w_N,L\),

\[
\begin{aligned}
e_{N,L}&:=Q_N(C\not\subset D_{LN})
=\|Q_N-Q_{N,L}\|_{\rm TV}\le\rho_L,\\
\rho_L&:=\min\{1,A_0/(L-1)\},\qquad L\ge2,\\
1-\frac{V_{N,L}}{V_N}&\le e_{N,L}.
\end{aligned}
\tag{1}
\]

Its stronger recordwise statement is

\[
Q_N(r)\le\frac{V_{N,L}}{V_N}Q_{N,L}(r)
\quad\text{for every record }r\text{ contained in }D_{LN}.
\tag{2}
\]

The exact finite comparison follows from marked-component factorization and log-supermodularity of the even-parity partition on vertex sets. The critical escape bound uses the reflected sourced-double-current screen as an upper bound on native boundary hitting, then MMS and the sliding infrared inequality \(\chi_s\le K(s/r)^2\chi_r\). The source-variance bound \(V_N\ge W_N^2\chi_N/(2000KN^3)\) cancels the susceptibility. All torus limits are taken at fixed source and fixed boundary radius through finite exit events; the resulting escape estimate proves finiteness of the entire component before its complete law is compared. This argument neither substitutes an augmented component for native meeting nor assumes a plus-boundary magnetization rate.

## Local quantile

Retain assumptions (1) and (3) of [the offcritical mass theorem](native-offcritical-mass.md#assumption-and-conclusion), in addition to the support condition above. That theorem gives a constant \(c>0\) such that, for sufficiently large \(N\),

\[
Q_N(|\xi|\ge c m_N)\ge\frac12,
\qquad
m_N=
\begin{cases}
N^p,&1<p<3/2,\\
N^{3/2}/\log N,&p=3/2.
\end{cases}
\tag{3}
\]

Here \(|\xi|\) counts occupied parity edges of the marked component, not all induced lattice edges on its vertices. Combining (1) and (3) by a union bound proves

\[
\boxed{Q_N(C\subset D_{LN},\ |\xi|\ge c m_N)
\ge\frac12-\rho_L.}
\tag{4}
\]

Summing (2) over these records also gives

\[
\boxed{Q_{N,L}(|\xi|\ge c m_N)
\ge\frac{V_N}{V_{N,L}}\left(\frac12-\rho_L\right)
\ge\frac12-\rho_L}
\tag{5}
\]

whenever \(\rho_L\le1/2\). Choose one fixed integer \(L\) with \(\rho_L\le1/4\), before taking \(N\to\infty\). The infinite law and the correctly normalized free-box law then both have local mass at least \(c m_N\) with probability at least \(1/4\). In the infinite law the event in (4) also requires the *entire* marked component to stay in the box. No conditioning on that event changes the source law in (4) or (5).

Since the lattice degree is six, \(|\xi|\le3|C|\). Both conclusions imply vertex-mass quantiles with threshold \(c m_N/3\), and local first-moment lower bounds of the same order. Thus the earlier lack of fixed-scale localization below \(p=3/2\) is removed for these mass estimates. The endpoint logarithm remains.

There is also a finite-box attenuation check. The global offcritical argument chooses \(s_N=1-A/m_N\) with \(V_{\beta(s_N)}(w_N)\le V_N/8\), where \(\tanh\beta(s_N)=s_N\tanh\beta_c\). GKS and (1) imply

\[
\frac{V_{D_{LN},\beta(s_N)}(w_N)}{V_{N,L}}
\le\frac1{8(1-\rho_L)}\le\frac16
\quad\text{when }\rho_L\le\frac14.
\tag{6}
\]

The all-edge finite Laplace comparison therefore also supplies the free-box quantile directly. Equation (6) attenuates every edge of the finite free box. It is not a comparison for attenuating only that box inside an otherwise unchanged infinite critical system.

## Vanishing defect bound

For the usual source \(w_{N,x}=f(x/N)\), with fixed nonzero nonnegative smooth \(f\) supported in \(\Lambda_1\), assume the two-sided critical power law. Put \(D=D_{LN}\), with the fixed \(L\) chosen above, and use the original infinite critical law. Then the local vertex mean \(L_D=\mathbb E_{Q_N}|C\cap D|\) is at least \(c m_N\). The source potential \(F_u=\sum_xw_{N,x}G(x,u)\) satisfies \(\sup_u F_u\le C N^{3-p}\), while \(V_N\ge cN^{6-p}\) and \(|D|\le C_LN^3\). For the entrywise squared covariance matrix on \(D\), its row sums bound its operator norm by

\[
B_D\le
\begin{cases}
C_LN^{3-2p},&1<p<3/2,\\
C_L(1+\log N),&p=3/2.
\end{cases}
\tag{7}
\]

Let \(\theta_N\) be the probability that two independent original native components meet, and put \(\delta_N=(3V_N^2-\mathbb E M_{w_N}^4)/(2V_N^2)\). The [native second-moment inequality](native-capacity.md#native-second-moment), applied directly to these infinite-law occupations, therefore gives

\[
\delta_N\ge\theta_N\ge
\frac{V_N^2L_D^4}{4|D|^2B_D\sum_{u\in D}F_u^4}
\ge
\begin{cases}
c_LN^{8p-12},&1<p<3/2,\\
c_L(1+\log N)^{-5},&p=3/2.
\end{cases}
\tag{8}
\]

For example, below the endpoint the numerator is at least a constant times \(N^{12+2p}\), while the denominator is at most a constant times \(N^{24-6p}\). This confirms the exponent \(8p-12\). The endpoint reproduces the earlier logarithmic bound by a separate localization argument. The power bound is stronger than an \(N^{-p}\) lower bound only when \(p>4/3\); it still tends to zero at every fixed \(p<3/2\). Equation (8) does not transfer a vanishing free-box bound through an additive error. It applies the second-moment inequality directly in the original infinite law.

## Remaining intersection problem

The subsequent [conditional decoration theorem](native-decoration-capacity.md#direct-mass-quantile-at-the-original-coupling), with [independent review](native-decoration-capacity-review.md), proves the same localized vertex-mass scale directly at the original critical coupling. It uses a conditional upper hitting comparison and the augmented occupation second moment, then the same independent localization input. That proof requires no offcritical attenuation; it does not improve the mass order or supply the intersection estimate below.

Let \(\theta_{N,L}\) be the analogous meeting probability under the free-box law. The imported product-law identity gives

\[
|\theta_N-\theta_{N,L}|\le2\rho_L-\rho_L^2.
\tag{9}
\]

Thus a finite-box estimate \(\liminf_N\theta_{N,L}>2\rho_L-\rho_L^2\), for one fixed \(L\), would imply a positive original normalized fourth defect through \(\theta_N\le\delta_N\). Such an estimate is still missing. The error is additive, so localization alone gives no relative control of a meeting probability tending to zero.

The mass quantile does not force the needed one-point occupation scale or prevent independent components from concentrating their intersections on rare events. Even the local mean \(cN^p\) only yields the elementary overlap first-moment lower bound of order \(N^{2p-3}\) by Cauchy–Schwarz in a box of volume \(O(N^3)\); this tends to zero below the endpoint. At the endpoint the corresponding bound is of order \((\log N)^{-2}\). Native spatial overlap, rather than whole-component localization, is now the outstanding geometric input. No normalization, full convergence, non-Gaussianity, or conformal obligation is completed by this corollary.
