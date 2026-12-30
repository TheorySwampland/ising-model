# The observation scale inside a homogeneous comparison window

Unit Ising 3.3.8, batch 14. Author: Lacia / root. Date: 2026-10-12 UTC.
Status: completed author manuscript, awaiting a complete nonauthor review.
The original non-Gaussian conformal-limit problem remains open.

This note records a quantitative consequence of the actual homogeneous
window proved in batch 13. In that window the subcritical susceptibility
endpoint spreads beyond the observation scale. The corresponding field
with the usual susceptibility-volume normalization converges to zero,
even though its critical-variance normalization retains the critical
field's second moments. This identifies a missing scale separation in a
proposed use of fixed-subcritical large-volume asymptotics. It does not
prove or disprove Gaussianity at the critical normalization.

## 1. State and adopted input

Use the exact zero-field, unit-coupling, nearest-neighbor free states of
the problem. Fix \(0<\beta_*<\beta_c\), and set
\[
 G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta^{\rm f},\qquad
 \chi(\beta)=\sum_xG_\beta(x)\quad(\beta<\beta_c),\qquad
 C_N=\sum_{\|x\|_\infty\le\lfloor N\rfloor}G_c(x).
 \tag{OE1}
\]
Here \(C_N\) is a scalar truncated susceptibility, not a covariance
matrix. All scales \(N\) are positive real numbers. The standard
subcritical finiteness and critical divergence of susceptibility are
retained as previously adopted original-model inputs.

The specific source chain is:

| Input | Source and exact use |
| --- | --- |
| Positive critical axis Stieltjes transform and variance comparison | [HC](homogeneous-cooling-window-batch-13.md), HC6, HC10--12. These give \(S_c(N^{-2})\asymp C_N\), \(A_N^2\asymp N^3C_N\), and the actual bulk Fourier envelope. |
| Homogeneous variance stability | HC17, HC20, used only to state what is preserved by \((\beta_c-\beta)C_N\to0\). |
| Subcritical response and legitimate infinite sums | [plain-3 native-scale-comparison.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md), (20)--(29). Root completely read this 353-LF version, Git blob `7db1748327847662e001bc7c4babf0a05b32af74`. The scalar inequality needed here is also derived below. |
| Hilbert realization of the actual field | [TC](thermal-field-coupling-batch-13.md), TC15--19: the Hermite Hilbert space and the polynomial envelope for point evaluations. No new spin coupling is needed here. |
| Moment upper bound | The already adopted zero-field ferromagnetic Wick domination for positive spin sources, with absolute-value domination of signed coefficients. |

HC's canonical axis representation retains its stated primary
antecedents. No new independent certification of those antecedents is
claimed. This note does not require a positive critical spectral residue,
a classical Gaussian branch, or an assumed pure power law.

Let \(\phi(u)=e^{-|u|^2}\) and
\[
 A_N^2=\operatorname{Var}_{c}\sum_x\phi(x/N)\sigma_x,
 \qquad \varepsilon=hC_N,\qquad \beta=\beta_c-h\ge\beta_*.
 \tag{OE2}
\]
Throughout, \(h>0\).

## 2. Two scalar bounds in the original model

The subcritical covariance differentiation and Lebowitz inequality give
\[
 0\le\chi'(\beta)\le6\chi(\beta)^2.
 \tag{OE3}
\]
For completeness, differentiate \(\sum_xG_\beta(x)\). Each native
unordered edge \(\{u,v\}\) contributes
\(\sum_x\operatorname{Cov}_\beta(\sigma_0\sigma_x,
\sigma_u\sigma_v)\), bounded above by
\(\sum_x[G_\beta(u)G_\beta(x-v)+G_\beta(v)G_\beta(x-u)]\).
The two orientations and three positive coordinate directions sum to
\(6\chi^2\). All summands in the derivative are nonnegative by GKS.
On a compact subcritical interval the same products at a larger still
subcritical parameter dominate the sums, paying differentiation and
the free-volume passage. No fourth-cumulant matrix sign is needed for
this scalar estimate.

Since \(\chi(\beta)\uparrow\infty\) at \(\beta_c\), integrate
\(0\le-\partial_\beta\chi^{-1}\le6\) to obtain
\[
 \boxed{\chi(\beta_c-h)\ge(6h)^{-1}.}
 \tag{OE4}
\]
The direction of this inequality matters in all that follows.

The actual positive Stieltjes representation in HC implies that
\(S_c(\lambda)\) decreases and \(\lambda S_c(\lambda)\)
increases. Therefore for \(R\ge1\),
\[
 S_c((RN)^{-2})\le R^2S_c(N^{-2}).
\]
HC11 has uniform constants at every sufficiently large real scale.
It follows that a fixed \(K<\infty\) and \(N_0\) satisfy
\[
 \boxed{C_{RN}\le K R^2C_N
 \quad(N\ge N_0,\ R\ge1).}
 \tag{OE5}
\]
In particular the constant does not increase when \(R=R_N\) grows.
This is a truncated-susceptibility upper comparison, not regular
variation or convergence of a scale ratio.

## 3. Actual susceptibility endpoint and correlation quantile

At each strictly subcritical parameter define a probability law on the
original lattice by
\[
 \mathbb P_\beta(X=x)=G_\beta(x)/\chi(\beta).
 \tag{OE6}
\]
GKS gives \(G_\beta(x)\le G_c(x)\). Combining OE4--5 yields
\[
 \boxed{
 \mathbb P_\beta(\|X\|_\infty\le RN)
 \le 6hC_{RN}\le 6K R^2\varepsilon
 \quad(N\ge N_0,\ R\ge1).
 }
 \tag{OE7}
\]
This is a statement about the actual endpoint law, rather than a
substitute continuum kernel.

For \(0<\eta<1\), define its quantile length by
\[
 \xi_\beta(\eta)=\inf\{r\ge0:
       \mathbb P_\beta(\|X\|_\infty\le r)\ge\eta\}.
 \tag{OE8}
\]
Put \(R=(\eta/(12K\varepsilon))^{1/2}\). When
\(\varepsilon\le\eta/(12K)\), this is at least one, and the
probability in OE7 is at most \(\eta/2\). Consequently
\[
 \boxed{
 \xi_{\beta_c-h}(\eta)>
       \sqrt{\frac{\eta}{12K}}\frac{N}{\sqrt\varepsilon}.
 }
 \tag{OE9}
\]
The real-radius definition already includes lattice rounding.

For any positive function \(h_N\) on all sufficiently large real
scales with \(\varepsilon_N=h_NC_N\to0\), OE4 and OE7--9 give
\[
 \frac{\chi(\beta_c-h_N)}{C_N}\longrightarrow\infty,
 \quad \frac{\xi_{\beta_c-h_N}(\eta)}{N}\longrightarrow\infty,
 \quad \mathbb P_{\beta_c-h_N}(\|X\|_\infty\le RN)\to0
 \quad\text{for every fixed }R<\infty.
 \tag{OE10}
\]
For \(R<1\), use containment in the radius-\(N\) box.
Because \(C_N\to\infty\), the window implies \(h_N\to0\),
so the fixed lower bound \(\beta_*\) holds eventually.

There is also a direct Fourier consequence. Let \(g_\beta\) be the
canonical Fourier density, equal below criticality to the continuous
Fourier series of \(G_\beta\). HC12 and OE4 imply
\[
 \boxed{
 0\le \mathbb E_\beta e^{iq\cdot X/N}
 =\frac{g_\beta(q/N)}{\chi(\beta)}
 \le C\varepsilon\max\{1,|q|^{-2}\},
 \quad q\ne0,\ q/N\in[-\pi,\pi]^3.
 }
 \tag{OE11}
\]
The equality uses reflection symmetry of \(G_\beta\); positivity is
that of the actual Fourier density. For each fixed nonzero \(q\), the
characteristic function tends to zero in the window. Its value at zero
is one. This discontinuous pointwise limit is not a probability law on
\(\mathbb R^3\), consistently with OE10. No pointwise Fourier
temperature monotonicity has been asserted.

## 4. The susceptibility-volume field vanishes in the window

The conventional subcritical volume normalizer and its field are
\[
 B_{\beta,N}^2=N^3\chi(\beta),\qquad
 \Psi_{\beta,N}=B_{\beta,N}^{-1}
                 \sum_x\sigma_x\delta_{x/N}.
 \tag{OE12}
\]
For every fixed nonnegative smooth source \(r\) in HC5,
HC8--12 and OE4 give
\[
 \operatorname{Var}_\beta\Psi_{\beta,N}(r)
 \le C_r\frac{S_c(N^{-2})}{\chi(\beta)}
 \le C_r\varepsilon.
 \tag{OE13}
\]

The vanishing holds for the whole distribution in a fixed Hilbert norm.
Use the real Hermite functions \(h_\alpha\) and the space
\[
 \|T\|_{\mathsf E_5}^2=
 \sum_{\alpha\in\mathbb N_0^3}
 (2|\alpha|+4)^{-10}|T(h_\alpha)|^2.
 \tag{OE14}
\]
TC15--19 prove
\(\|\delta_u\|_{\mathsf E_5}\le Cr(u)\), with
\(r(u)=(1+|u|^2)^{-4}\). For each fixed \(N\) the series in
OE12 is absolutely convergent in \(\mathsf E_5\). Since
\(G_\beta\ge0\), absolute domination of the inner products gives
\[
\begin{aligned}
 \mathbb E_\beta\|\Psi_{\beta,N}\|_{\mathsf E_5}^2
 &=B_{\beta,N}^{-2}\sum_{x,y}G_\beta(x-y)
       \langle\delta_{x/N},\delta_{y/N}\rangle_{\mathsf E_5}\\
 &\le C B_{\beta,N}^{-2}
             \operatorname{Var}_\beta\sum_xr(x/N)\sigma_x
 \le C\varepsilon.
\end{aligned}
 \tag{OE15}
\]
Absolute summability of the envelope pays the interchange. The
continuous embedding \(\mathsf E_5\to\mathcal S'\) uses the strong
dual topology: every bounded Schwartz set is bounded for the dual
Hermite test norm. Thus \(\varepsilon_N\to0\) implies
\[
 \boxed{\Psi_{\beta_c-h_N,N}\ \Longrightarrow\ 0
 \quad\text{in strong }\mathcal S',}
 \tag{OE16}
\]
with the stronger mean-square estimate OE15 on its varying laws.

For a real Schwartz \(f\), choose a constant multiple of the same
positive envelope dominating \(|f|\). Positivity of even spin
correlations and Wick domination give, for every fixed integer \(m\),
\[
 \mathbb E_\beta|\Psi_{\beta,N}(f)|^{2m}
 \le C_{m,f}\varepsilon^m.
 \tag{OE17}
\]
Hölder then proves convergence to zero of every mixed Schwartz moment
of positive degree, with absolute bound
\(C_{f_1,\ldots,f_n,n}\varepsilon^{n/2}\). No claim about uniformity
in growing moment order or source amplitude is made.

## 5. The two orders of limits at second order

At a fixed strictly subcritical \(\beta\), absolute summability gives
an elementary variance calibration, without invoking a CLT:
\[
 \frac{\operatorname{Var}_\beta\sum_x\phi(x/N)\sigma_x}
      {N^3\chi(\beta)}
 =\sum_z\frac{G_\beta(z)}{\chi(\beta)}
       \frac1{N^3}\sum_x\phi(x/N)\phi((x+z)/N)
 \longrightarrow\int_{\mathbb R^3}\phi(u)^2\,du>0.
 \tag{OE18}
\]
For each fixed \(z\), the inner sum converges by Riemann sampling.
Cauchy--Schwarz and the uniform Gaussian sampling bound dominate it by
a constant independent of \(z,N\), paying the probability-weighted
dominated convergence.

Along the actual window of OE10 the same ratio instead tends to zero
by OE13. Meanwhile HC17 gives
\[
 \frac{\operatorname{Var}_{\beta_c-h_N}
              \sum_x\phi(x/N)\sigma_x}{A_N^2}\to1,
 \qquad
 \frac{A_N^2}{B_{\beta_c-h_N,N}^2}\le C\varepsilon_N\to0.
 \tag{OE19}
\]
Both facts concern the original laws. The fixed-subcritical
large-volume calibration is therefore not uniform in this triangular
window. A proof that transports critical fields by HC or TC still
needs actual near-critical information at the retained observation
scale; substituting the fixed-temperature asymptotic leaves a genuine
gap already at second order.

## 6. Contribution and remaining problem

OE7--19 are a short consequence of established scalar response,
positive spectral scale control, and Hilbert envelope bounds. Related
susceptibility endpoint escape was already proved in plain-3's
`native-spectral-response.md` and subsequently quantified there in a
positive-amplitude branch. This note makes no claim of global novelty.
Its specific contribution is the explicit comparison-window bound
\(CR^2hC_N\), the matched observation quantile, and the whole-field
degeneracy with the susceptibility-volume normalizer, uniformly over
both unresolved critical spectral branches.

No exponent, pure-power amplitude, scale-law uniqueness, strict
non-Gaussian observable, OS clustering, or Möbius covariance is proved
here. In particular, endpoint escape alone is not a theorem against a
Gaussian triangular-array limit at another normalization. The original
existence question remains open, and the attempt to pay actual
critical covariance convergence or relative information length by a
fixed-subcritical theorem remains unfinished.
