# A logarithmic bound for the third row response

Research date: 2026-10-08. This note sharpens the spatial third-response estimate by applying polynomial approximation to the already proved complex covariance bound. It gives an \(\ell^2\) fiber bound of order \((1+\log r)/r^2\), an absolute double tail of order \((1+\log R)/\sqrt R\), and a finite-strip plane Fisher derivative of order \(\sqrt N(1+\log N)\). The third derivative of the actual softened pressure consequently has modulus \(O(\delta^{1/3}\log(e/\delta)^{2/3})\); the pressure and its finite-width and finite-segment approximations are uniformly \(C^{3,\gamma}\) for every \(\gamma<1/3\).

The canonical finite-source covariance certificate has the same derivative bound. Equality between that certificate and the canonical complete-plane Fisher information is not assumed. These sensitivity estimates do not themselves improve the existing projected relative-entropy window or control the conditional susceptibility under a different observed law.

## Imported analytic input

Use the raw row energy notation

\[
X_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)},\qquad
T_\kappa(i,j,k)=\operatorname{cum}_\kappa(X_i,X_j,X_k),
\]

\[
h(r)=\frac1{1+|r|},\qquad
B=\max\{1,2K_{\rm IR}\},\qquad
q=\sqrt{\frac{\pi^2}{3}-1},\qquad
\rho=\frac1{8qB}.
\tag{1}
\]

The baseline is any finite free critically dominated signed field, \(|\kappa_e|\le\beta_c\). For a finite real row vector \(v\) with \(\|v\|_2=1\), let

\[
f_{ij,v}(z)=\operatorname{Cov}_{\kappa+zv}(X_i,X_j).
\]

The already audited [complex covariance input](signed-spatial-third-response.md#complex-covariance-and-differentiation), equation (14), states that this function is analytic on a neighborhood of the closed disk \(|z|\le\rho\) and

\[
|f_{ij,v}(z)|\le6\quad(|z|\le\rho),\qquad
|f_{ij,v}(x)|\le a_{ij}
:=\min\{1,8B^2h(i-j)^2\}
\quad(x\in[-\rho,\rho]).
\tag{2}
\]

Only this established input is used from the outward reference construction. That construction remains finite-volume; no infinite enhanced-line state is introduced here.

## Bernstein inequality at the interval center

**Lemma.** If \(P\) is a complex polynomial of degree at most \(M\ge1\), then

\[
|P'(0)|\le\frac M R\sup_{x\in[-R,R]}|P(x)|,
\qquad R>0.
\tag{3}
\]

Here is a proof of precisely the center form needed below. Rescale the interval to \([-1,1]\), rotate the complex phase so that the derivative at zero becomes real and nonnegative, and take the real part. These operations preserve the derivative's magnitude and do not increase the interval supremum. Taking the odd part also preserves that derivative and does not increase the supremum. The zero polynomial is immediate; otherwise let \(k\le M\) be the resulting odd degree and normalize its supremum to at most one.

Suppose the derivative of this real odd polynomial \(O\) at zero exceeds \(k\). Choose the sign of the Chebyshev polynomial \(T_k\) so that its derivative at zero is \(k\), and set \(c=k/O'(0)<1\). At the \(k+1\) successive Chebyshev extrema, the polynomial \(cO-T_k\) has the sign opposite to \(T_k\), because \(|cO|<1\). It therefore has a root in each of the \(k\) intervals between consecutive extrema. Its central interval contains zero. The polynomial is odd and its derivative at zero is zero, so that root has multiplicity at least three. Counting multiplicity gives at least \(k+2\) roots for a polynomial of degree at most \(k\), a contradiction. The polynomial cannot vanish identically, since that would contradict \(c<1\) and the supremum normalization. This proves (3), including complex coefficients and even values of the original degree bound \(M\).

## Analytic interpolation with one logarithm

Let \(f\) satisfy (2), with \(0<a\le1\) in place of \(a_{ij}\). Write its Taylor series at zero as \(f(z)=\sum_{k\ge0}c_kz^k\). Cauchy's estimate gives \(|c_k|\le6\rho^{-k}\). Choose

\[
M=\left\lceil\log_2(6/a)\right\rceil\ge3,
\qquad P_M(z)=\sum_{k=0}^{M}c_kz^k.
\tag{4}
\]

For real \(|x|\le\rho/2\),

\[
|f(x)-P_M(x)|
\le6\sum_{k=M+1}^{\infty}2^{-k}
=6\,2^{-M}\le a.
\]

Hence \(\sup_{[-\rho/2,\rho/2]}|P_M|\le2a\). The linear Taylor coefficient is retained exactly, so \(P_M'(0)=f'(0)\). Applying (3) gives

\[
\boxed{\quad
|f'(0)|\le\frac{4a}{\rho}
\left\lceil\log_2(6/a)\right\rceil
\le\frac{4a}{\rho}\log_2(12/a).
\quad}
\tag{5}
\]

This argument includes \(a=1\); there is no smallness assumption beyond the stated interval \(0<a\le1\). The second inequality only uses \(\lceil x\rceil\le x+1\).

Set

\[
C_3=\frac{32B^2\log_2(12)}{\rho},
\qquad
w(r)=\frac{1+\log(1+|r|)}{(1+|r|)^2}.
\tag{6}
\]

Since \(a_{ij}\le8B^2h(i-j)^2\) and \(1/a_{ij}\le(1+|i-j|)^2\),

\[
\log_2(12/a_{ij})
\le\log_2(12)+2\log_2(1+|i-j|)
\le\log_2(12)[1+\log(1+|i-j|)].
\]

The final inequality uses \(2/\log 2\le\log_2(12)\). Finite normalized differentiation identifies \(f_{ij,v}'(0)=\sum_kv_kT_\kappa(i,j,k)\). Taking the real \(\ell^2\) dual supremum in (5) therefore proves

\[
\boxed{\quad
\left(\sum_k|T_\kappa(i,j,k)|^2\right)^{1/2}
\le C_3 w(i-j).
\quad}
\tag{7}
\]

The constant is independent of volume, row length, the unit direction, and the critically dominated signed background. Repeated indices are included.

## Absolute double tail

Write \(r_0=2^{-1/2}\), and define

\[
C_{\rm tail}^{\sharp}
=4\sqrt5\,C_3
\left[
\frac{1+\log2}{1-r_0}
+\frac{(\log2)r_0}{(1-r_0)^2}
\right],
\qquad
C_{\rm sum}^{\sharp}=9C_3+C_{\rm tail}^{\sharp}.
\tag{8}
\]

On the annulus \(R<\max\{|j-i|,|k-i|\}\le2R\), symmetry allows a factor two and restriction to \(R<|j-i|\le2R\). There are at most \(2R\) such \(j\)'s and at most \(4R+1\le5R\) allowed \(k\)'s. Cauchy–Schwarz and the decreasing function \(w\) give

\[
\begin{aligned}
\sum_{R<\max\{|j-i|,|k-i|\}\le2R}|T_\kappa(i,j,k)|
&\le4\sqrt5\,C_3R^{3/2}
\frac{1+\log(1+R)}{(1+R)^2}\\
&\le4\sqrt5\,C_3R^{-1/2}[1+\log(1+R)].
\end{aligned}
\tag{9}
\]

Sum this estimate over the radii \(2^aR\), \(a\ge0\). For \(R\ge1\),

\[
1+\log(1+2^aR)
\le1+\log2+\log R+a\log2.
\]

The sums of \(r_0^a\) and \(ar_0^a\), followed by \(1+\log R\ge1\), give

\[
\boxed{\quad
\sum_{\max\{|j-i|,|k-i|\}>R}|T_\kappa(i,j,k)|
\le C_{\rm tail}^{\sharp}
R^{-1/2}(1+\log R),
\quad R\in\mathbb N,\ R\ge1.
\quad}
\tag{10}
\]

The nine terms with both distances at most one are each bounded by \(C_3\). Taking \(R=1\) in (10) proves

\[
\boxed{\quad
\sup_i\sum_{j,k}|T_\kappa(i,j,k)|
\le C_{\rm sum}^{\sharp}.
\quad}
\tag{11}
\]

All these estimates pass to every canonical critically dominated background. First pass finitely many bounded spin cumulants by local convergence, and then exhaust the finite index sets. This argument preserves the uniform tail in (10); it passes no outward auxiliary Gibbs state to infinite volume.

## Plane Fisher derivative

Now use the physical twist-row energies \(E_k=2\beta X_k\), where \(\beta=\beta_c\), under the actual finite-segment tilt with amplitude \(\theta\in[0,1]\). A fixed coordinate change identifies these raw rung variables with the row used above. Put

\[
H_+=\sum_{k=1}^{N}E_k,\qquad
H_-=\sum_{k=1}^{N}E_{-k},\qquad
B_N=E_0+H_++H_-.
\]

The already established finite-strip [plane Fisher identity](tilted-plane-response.md) is

\[
I_N^{\rm strip}(\theta)=J_N^{\rm strip}(\theta),
\qquad
J_N^{\rm strip}(\theta)
=\operatorname{Var}_\theta E_0
+4\operatorname{Cov}_\theta(E_0,H_+)
+4\operatorname{Cov}_\theta(H_-,H_+).
\tag{12}
\]

Differentiate this finite-source physical covariance formula. Its derivative is

\[
\begin{aligned}
(J_N^{\rm strip})'(\theta)
={}&\operatorname{cum}_\theta(E_0,E_0,B_N)
+4\operatorname{cum}_\theta(E_0,H_+,B_N)\\
&+4\operatorname{cum}_\theta(H_-,H_+,B_N).
\end{aligned}
\tag{13}
\]

The first raw cumulant sum is at most \(C_{\rm sum}^{\sharp}\), and the second raw sum is at most the same constant, both anchored at zero. Their combined coefficient is therefore five.

For the last sum, anchor at \(i\in\{1,\ldots,N\}\) in the positive block. Every negative index \(-j\), \(j\ge1\), lies at distance \(i+j>i\) from that anchor. The double tail (10), even after restricting the third index to \([-N,N]\), gives

\[
\begin{aligned}
\sum_{i,j=1}^{N}\sum_{k=-N}^{N}
|T_\theta(i,-j,k)|
&\le C_{\rm tail}^{\sharp}
\sum_{i=1}^{N}i^{-1/2}(1+\log i)\\
&\le2C_{\rm tail}^{\sharp}\sqrt N(1+\log N).
\end{aligned}
\tag{14}
\]

The three scaled energy factors contribute \((2\beta)^3\). Thus

\[
\boxed{\quad
\left|\frac{d}{d\theta}I_N^{\rm strip}(\theta)\right|
\le(2\beta)^3
\left[
5C_{\rm sum}^{\sharp}
+8C_{\rm tail}^{\sharp}\sqrt N(1+\log N)
\right].
\quad}
\tag{15}
\]

This is uniform in transverse width, segment length, and admissible amplitude. Endpoint derivatives can be interpreted from the admissible side; the bounded finite-source tilt itself has derivatives on a larger real interval. No derivative of a conditional half-space law with pinned spins was used.

## Canonical covariance certificate

Define \(J_N(\theta)\) in the canonical state by the same three finite-source covariances in (12). It is a finite combination of bounded cylinder moments. Its derivative exists directly under the bounded finite tilt and is the canonical version of (13). Local convergence at fixed \(N\), or the canonical version of (10)–(11), gives

\[
\boxed{\quad
|J_N'(\theta)|
\le(2\beta)^3
\left[
5C_{\rm sum}^{\sharp}
+8C_{\rm tail}^{\sharp}\sqrt N(1+\log N)
\right].
\quad}
\tag{16}
\]

The finite-width certificates and their derivatives converge to these canonical finite-covariance quantities. At fixed \(N\), this can also be seen directly from the finitely many source-energy probabilities and their bounded exponential tilts.

The earlier complete-plane passage establishes \(I_N(\theta)\le J_N(\theta)\). It does not identify these quantities by an infinite-plane Markov factorization. Therefore (16) is a derivative bound for the actual canonical covariance certificate, not a claim that \(I_N'=J_N'\), nor a claim about the derivative of an arbitrary finite observed marginal's Fisher information.

## Hölder modulus of the third response

The stronger tail also improves the [anchored third-response continuity theorem](signed-spatial-third-response.md#hölder-pressure-response). Retain its established fourth-cumulant constant

\[
c=\coth\beta,\qquad
K_4=8B^2(c^2+2c+3).
\tag{17}
\]

The already proved local estimate gives, for two critically dominated profiles \(\kappa,\kappa'\) agreeing away from the row, with \(\delta=\|\kappa'-\kappa\|_{\ell^\infty(\mathrm{row})}\),

\[
|T_{\kappa'}(i,j,k)-T_\kappa(i,j,k)|
\le\frac{3K_4\delta}{1+\operatorname{diam}\{i,j,k\}}.
\tag{18}
\]

This input follows from the uniform fourth-cumulant majorant and finite-row interpolation; its passage to arbitrary row differences is already established by local uniqueness. No fourth derivative of an infinite pressure is assumed.

For any row index set \(I\), put

\[
\Theta_\kappa^I(i)=\sum_{j,k\in I}T_\kappa(i,j,k).
\]

These sums converge absolutely by (11). Inside the integer cutoff \(\max(|j-i|,|k-i|)\le R\), the reciprocal-diameter sum is at most \(8R+1\). Outside it, apply (10) separately to both backgrounds. Thus

\[
|\Theta_{\kappa'}^I(i)-\Theta_\kappa^I(i)|
\le3K_4\delta(8R+1)
+2C_{\rm tail}^{\sharp}R^{-1/2}(1+\log R),
\qquad R\ge1.
\tag{19}
\]

The bound is uniform in the anchor, in \(I\), and in the finite width. In particular, clipping the index set to a finite segment does not change the constants.

Define the increasing function

\[
\omega(0)=0,\qquad
\omega(\delta)=
\delta^{1/3}\left[3+\log_+(1/\delta)\right]^{2/3}
\quad(\delta>0),
\]

\[
H_\sharp=\max\{51K_4+2C_{\rm tail}^{\sharp},\,2C_{\rm sum}^{\sharp}\}.
\tag{20}
\]

For \(0<\delta\le1\), let \(\ell_\delta=3+\log(1/\delta)\) and choose
\(R=\lceil\delta^{-2/3}\ell_\delta^{2/3}\rceil\).
Then
\[
\delta(8R+1)\le17\delta^{1/3}\ell_\delta^{2/3},
\qquad
R^{-1/2}(1+\log R)\le\delta^{1/3}\ell_\delta^{2/3}.
\]
For the second inequality, use \(R\le2\delta^{-2/3}\ell_\delta^{2/3}\) and
\[
1+\log2+\tfrac23\log(1/\delta)+\tfrac23\log\ell_\delta
\le\ell_\delta.
\]
The last difference is positive at \(\delta=1\) and increases with \(\log(1/\delta)\). For \(\delta>1\), use the two absolute sums in (11) and \(\omega(\delta)\ge1\). Consequently

\[
\boxed{\quad
\sup_i|\Theta_{\kappa'}^I(i)-\Theta_\kappa^I(i)|
\le H_\sharp\omega(\delta).
\quad}
\tag{21}
\]

The monotonicity in (20) is literal: on \(0<\delta\le1\), its logarithmic derivative has the sign of \(1-2/[3+\log(1/\delta)]>0\); for \(\delta\ge1\), it is a positive multiple of \(\delta^{1/3}\).

## Softened pressure consequence

Use the actual pressure \(p\), finite-width pressure \(p_r\), and normalized finite-segment log partition function \(f_N\) from [softened-pressure-regularity.md](softened-pressure-regularity.md). Their third derivatives and uniform \(C^3\) convergence are already proved in [signed-spatial-third-response.md](signed-spatial-third-response.md).

The homogeneous formula is \(p'''(t)=8\beta^3\Theta_t^{\mathbb Z}(0)\). At finite width the same formula holds with its strip cumulants. For a segment of length \(N\),
\[
f_N'''(t)=\frac{8\beta^3}{N}
\sum_{i=1}^{N}\Theta_{\kappa_{N,t}}^{[1,N]}(i).
\]
The coupling-profile difference between amplitudes \(s,t\) has row sup norm at most \(2\beta|t-s|\), including the inhomogeneous segment background. Therefore (21) gives uniformly for \(g\in\{p,p_r,f_N\}\),

\[
\boxed{\quad
|g'''(t)-g'''(s)|
\le8\beta^3H_\sharp\,\omega(2\beta|t-s|),
\qquad s,t\in[0,1].
\quad}
\tag{22}
\]

All endpoint derivatives retain their one-sided admissible interpretation. Since \(\omega(\delta)\le C_\gamma\delta^\gamma\) on a bounded interval for every \(\gamma<1/3\), all these pressures have a common \(C^{3,\gamma}\) bound for every such exponent. Their existing uniform \(C^3\) convergence improves to

\[
p_r\longrightarrow p,\qquad f_N\longrightarrow p
\quad\text{in }C^{3,\gamma}([0,1])
\quad\text{for every }0<\gamma<1/3.
\tag{23}
\]

Indeed, choose \(\gamma<\gamma'<1/3\), use the uniform \(\gamma'\)-Hölder bound from (22), and interpolate it with the uniform convergence of the third derivatives. This does not assert convergence in a limiting \(1/3\)-Hölder norm.

Monotonicity of \(\omega\) also gives an explicit uniform third-order Taylor remainder:

\[
\left|
g(t+u)-g(t)-g'(t)u-\frac12g''(t)u^2-\frac16g'''(t)u^3
\right|
\le\frac{8\beta^3H_\sharp}{6}
|u|^3\omega(2\beta|u|),
\qquad t,t+u\in[0,1].
\tag{24}
\]

This is \(O(|u|^{10/3}\log(e/|u|)^{2/3})\) as \(u\to0\). The estimate follows by integrating the difference of third derivatives against \((|u|-v)^2/2\); no fourth derivative is used. A \(C^{3,1/3}\) conclusion without the logarithmic loss is not asserted.

## Entropy scope and review

For projected entropy, the exact [conditional susceptibility identity](../msg/slab-entropy-transfer.md) still contains expectations of \(U_u\) under an observed law at a different parameter. Neither (15) nor (16) bounds those transported expectations. A derivative estimate at matching amplitudes is not a uniform remainder estimate for endpoint relative entropy. Consequently no enlarged entropy window or reverse-mixed-law bound is claimed here.

The [analytic source proof and final canonical review](../msg/reverse-slab-score.md) record the Taylor-polynomial and center-Bernstein argument, the explicit spatial constants, and the plane sensitivity calculation. The independent [analytic and final written-file review](../msg/analytic-row-derivative-review.md) passed the actual source equations (1)–(16) and all canonical equations (1)–(24). Both final reviews checked the cutoff rounding, constants, clipped profiles, pressure normalization, weaker Hölder-norm convergence, Taylor remainder, and canonical Fisher limitation. No correction remains. The imported analytic disk estimate, original plane Fisher identity, local fourth-response bound, and earlier pressure limits were used as established inputs, without rerunning their checks. No numerical scan or new infinite enhanced-line state is used.
