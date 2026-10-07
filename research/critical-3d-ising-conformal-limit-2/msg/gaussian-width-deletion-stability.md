# Gaussian width stability along a deletion history

Date: 2026-10-07. The actual deletion experiment at one Gaussian width preserves the remaining model's variance normalization, and every fixed number of its width derivatives, throughout a fixed multiplicative width window. This holds along the entire finite history on the same horizon \(m_N\delta_N\to0\) supplied by the [annealed deletion theorem](annealed-defect-deletion.md). No defect hypothesis at another width is needed.

Every domain is sampled at the reference width \(N\) and then held fixed while the observing width varies. The derivatives below are derivatives of a source on that fixed induced graph. They are not derivatives of a changing random-domain law. The result compares each remainder to the original model; it does not prove convergence or a Cauchy property for the original normalization slope.

## Actual experiment and conclusion

In a finite critical free outer box \(H\subset\mathbb Z^3\), retain the original nearest-neighbor couplings. For every induced \(A\subseteq H\), let
\[
 w_M(x)=e^{-|x|^2/(2M^2)},\qquad
 V_A(M)=E_A\left(\sum_{x\in A}w_M(x)\sigma_x\right)^2.
 \tag{1}
\]
Extend the covariance of \(A\) by zero whenever an endpoint is outside \(A\). Empty domains have \(V_\varnothing(M)=0\).

Fix \(N>0\). Starting from \(A_0=H\), at step \(j\) draw one ordered pair with probability
\[
 \frac{w_N(u)w_N(v)G_{A_j}(u,v)}{V_{A_j}(N)},
\]
draw the corresponding pair-sourced current and one independent vacuum current in \(A_j\), and remove the complete positive-support component of the marked first endpoint. Repeated endpoints retain their mark. This is precisely \(Q_{w_N,A_j}\), with its actual surviving normalizer. At extinction the process is absorbing. No acceptance weighting is inserted.

Write
\[
 \delta_{N,H}
 =\frac{3V_H(N)^2-E_H M_{w_N}^4}{2V_H(N)^2},\qquad
 \ell_j=1-\frac{V_{A_j}(N)}{V_H(N)}.
 \tag{2}
\]
The inherited [actual-history budget](annealed-defect-deletion.md#actual-successive-deletion) gives
\[
 0\le\ell_j\le\ell_m\le1,\qquad
 E\ell_m\le B_{N,H}:=\min\{1,2m\delta_{N,H}\}.
 \tag{3}
\]
The [normalized-defect theorem](normalized-deletion-defect.md) also controls the changing fourth-defect denominator. The present proof needs only (3), covariance domain monotonicity, and the Gaussian source.

Fix
\[
 0<a\le1\le b<\infty,\qquad
 0<\alpha<b^{-2},\qquad r\in\mathbb N_0,\qquad
 I=[\log a,\log b].
 \tag{4}
\]
For each realized history define the smooth variance ratios
\[
 v_j(t)=\frac{V_{A_j}(Ne^t)}{V_H(Ne^t)},\qquad
 \|F\|_{C^r(I)}
 =\max_{0\le k\le r}\sup_{t\in I}|\partial_t^kF(t)|.
 \tag{5}
\]
When \(I\) is a singleton, the norm records the displayed derivatives at that point. Set
\[
 \mathcal G=\left\{\inf_{0\le j\le m,\ t\in I}v_j(t)\ge\tfrac12\right\}.
 \tag{6}
\]

Let \(H\uparrow\mathbb Z^3\) through the prescribed critical free boxes, with \(N,m,a,b,\alpha,r\) fixed first. Write \(\delta_N\) for the original infinite-state Gaussian defect and \(B_N=\min\{1,2m\delta_N\}\). There are constants depending only on \(a,b,\alpha,r\), independent of \(N,m\), such that
\[
 \boxed{\ \limsup_{H\uparrow\mathbb Z^3}
 E\max_{j\le m}\|v_j-1\|_{C^r(I)}
 \le C_{a,b,\alpha,r}B_N^\alpha.\ }
 \tag{7}
\]
Also,
\[
 \boxed{\ \limsup_{H\uparrow\mathbb Z^3}P(\mathcal G^c)
 \le \min\{1,C_{a,b,\alpha,0}B_N^\alpha\},\ }
 \tag{8}
\]
and
\[
 \boxed{\ \limsup_{H\uparrow\mathbb Z^3}
 E\!\left[
 \mathbf1_{\mathcal G}\max_{j\le m}
 \left(\|\log v_j\|_{C^r(I)}
       +\|v_j^{-1/2}-1\|_{C^r(I)}\right)\right]
 \le C_{a,b,\alpha,r}B_N^\alpha.\ }
 \tag{9}
\]
The expression inside (9) is defined only on \(\mathcal G\), and extended by zero on its complement. No logarithm or inverse is assigned at extinction.

Thus, after the fixed-\(N,m\) volume passage, any \(m_N\delta_N\to0\) makes the entire history's variance ratios converge to one in every fixed \(C^r\) mean over the window. On an event with probability tending to one, the same assertion holds for the logarithmic ratios and the ratios of the actual inverse-standard-deviation normalizers. Constants may depend on the fixed window and derivative order. Neither a growing window nor a growing derivative order is claimed.

## Original Gaussian pair moments

First work in the original infinite stationary state. Its covariance \(G\) is positive definite and has a positive spectral measure \(\rho\) on \([-\pi,\pi)^3\). Poisson summation gives the exact positive Fourier series
\[
 \widehat w_M(p)
 =(2\pi)^{3/2}M^3
   \sum_{z\in\mathbb Z^3}e^{-M^2|p+2\pi z|^2/2}.
 \tag{10}
\]
For every \(\lambda\ge1\), termwise comparison yields
\[
 0<\widehat w_{\lambda M}(p)\le\lambda^3\widehat w_M(p).
\]
Consequently
\[
 V(\lambda M)
 =\int|\widehat w_{\lambda M}|^2\,d\rho
 \le\lambda^6V(M).
 \tag{11}
\]
The real-space positive covariance sum also gives \(V(\lambda M)\ge V(M)\). All Poisson indices are retained. This is a short reconstruction of the spectral input already present in the peer [Gaussian variance proof, §3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-variance-spectral-coercivity.md); no strict curvature estimate or power law from that note is used.

Under the original ordered-pair probability, put
\[
 \pi_N(u,v)=\frac{w_N(u)w_N(v)G(u-v)}{V(N)},\qquad
 T_N(u,v)=\frac{|u|^2+|v|^2}{2N^2}.
 \tag{12}
\]
For \(0\le\theta<1\), direct reweighting and (11) give
\[
 \boxed{\ E_{\pi_N}e^{\theta T_N}
 =\frac{V(N/\sqrt{1-\theta})}{V(N)}
 \le(1-\theta)^{-3}.\ }
 \tag{13}
\]
Only nonnegative \(\theta\) is asserted in this upper bound.

For a finite original box \(H\), use its own covariance and variance in \(\pi_{N,H}\). GKS and zero extension give
\[
 E_{\pi_{N,H}}e^{\theta T_N}
 =\frac{V_H(N/\sqrt{1-\theta})}{V_H(N)}
 \le\frac{V(N/\sqrt{1-\theta})}{V_H(N)}.
\]
At each fixed \(N\), free exhaustion gives \(V_H(N)\to V(N)>0\). Hence, eventually in that exhaustion,
\[
 E_{\pi_{N,H}}e^{\theta T_N}\le2(1-\theta)^{-3}
 \quad(0\le\theta<1).
 \tag{14}
\]
The same eventual threshold works for all displayed \(\theta\), because only the denominator comparison was used. This supplies constants uniform in \(N\) for the final limsup bounds, without asserting stationarity of a finite free box. An arbitrary finite ferromagnet would instead need its own pair exponential-moment bound.

## A deterministic deleted domain

Fix one finite \(H\) for which (14) holds and one \(A\subseteq H\). On the support of \(\pi_{N,H}\), define
\[
 R_A(u,v)=\frac{G_A(u,v)}{G_H(u,v)}\in[0,1],\qquad
 d\eta_A=(1-R_A)\,d\pi_{N,H},\qquad
 \ell=\eta_A(\text{all pairs}).
 \tag{15}
\]
Here the zero extension of \(G_A\) is understood. Zero entries of \(G_H\) have zero pair mass and may be assigned \(R_A=0\). Covariance domain monotonicity proves the interval in (15); it is not a Loewner-order assertion. The ratio \(R_A\) depends only on the two domains and their original couplings, and is independent of the observing width.

Let \(M=Ne^t\), \(T=T_N\), and \(s(t)=1-e^{-2t}\). Exact source reweighting gives
\[
 \frac{V_H(M)-V_A(M)}{V_H(N)}
 =\int e^{s(t)T}\,d\eta_A,\qquad
 \frac{V_H(M)}{V_H(N)}
 =\int e^{s(t)T}\,d\pi_{N,H}.
 \tag{16}
\]
The mass \(\ell\) is exactly \(1-V_A(N)/V_H(N)\).

The denominator in (16) is bounded away from zero uniformly on \(I\). For \(t\ge0\) it is at least one. For \(t\le0\), Jensen and (14) at \(\theta=1/2\) give
\[
 E_{\pi_{N,H}}T\le2\log16,\qquad
 \int e^{s(t)T}\,d\pi_{N,H}
 \ge e^{-2(a^{-2}-1)\log16}=:c_a>0.
 \tag{17}
\]
This weaker but uniform bound avoids imposing stationarity on \(H\). For the original infinite state, (11) gives the sharper lower bound \(a^6\).

All derivatives of the first expression in (16) have a positive-measure representation with a fixed polynomial:
\[
 \partial_t^k\frac{V_H(Ne^t)-V_A(Ne^t)}{V_H(N)}
 =\int P_k(e^{-2t}T)e^{s(t)T}\,d\eta_A,
 \tag{18}
\]
\[
 P_0(x)=1,\qquad
 P_{k+1}(x)=2x\bigl(P_k(x)-P_k'(x)\bigr).
 \tag{19}
\]
In particular \(P_1(x)=2x\). Formula (19) follows by differentiating \(x=e^{-2t}T\), and \(\deg P_k\le k\).

Put \(s_b=1-b^{-2}\ge0\). By (4), one can choose
\[
 \frac{s_b}{1-\alpha}<\theta<1.
 \tag{20}
\]
When \(b=1\), choose any positive \(\theta<1\). Write \(r_A=1-R_A\), so \(0\le r_A\le1\) and \(Er_A=\ell\). Hölder gives
\[
 \begin{aligned}
 \int|P_k(e^{-2t}T)|e^{s(t)T}\,d\eta_A
 &\le
 \ell^\alpha
 \left(
 E_{\pi_{N,H}}
 \left[|P_k(e^{-2t}T)|e^{s(t)T}\right]^{1/(1-\alpha)}
 \right)^{1-\alpha}\\
 &\le C_{a,b,\alpha,k}\ell^\alpha.
 \end{aligned}
 \tag{21}
\]
The first step uses \(E r_A^{1/\alpha}\le E r_A=\ell\). For the second, \(e^{-2t}\le a^{-2}\), and the strict gap in (20) absorbs the fixed polynomial into \(e^{\theta T}\); (14) then applies. This strict exponent margin is why no logarithmic factor is needed. The endpoint \(\alpha=b^{-2}\) is not asserted.

Equations (17) and (21) prove
\[
 \sup_{t\in I}
 \frac{|\partial_t^k[V_H(Ne^t)-V_A(Ne^t)]|}
      {V_H(Ne^t)}
 \le C_{a,b,\alpha,k}\ell^\alpha.
 \tag{22}
\]
The same polynomial and exponential-moment argument without \(r_A\), followed by (17), bounds every fixed original ratio
\[
 \sup_{t\in I}
 \frac{|\partial_t^kV_H(Ne^t)|}{V_H(Ne^t)}
 \le C_{a,b,k}.
 \tag{23}
\]
For (23), choose a suitable exponential parameter below one independently of \(\alpha\).

Let \(L_A(t)=1-V_A(Ne^t)/V_H(Ne^t)\). Differentiate \(V_H L_A=V_H-V_A\). Leibniz gives the recursion
\[
 L_A^{(k)}
 =\frac{\partial_t^k(V_H-V_A)}{V_H}
  -\sum_{j=1}^k\binom kj
      \frac{\partial_t^jV_H}{V_H}L_A^{(k-j)}.
 \tag{24}
\]
Induction using (22)–(23) proves the deterministic bound
\[
 \boxed{\ \|L_A\|_{C^r(I)}
 \le C_{a,b,\alpha,r}\ell^\alpha.\ }
 \tag{25}
\]
This includes \(A=\varnothing\): its ratio is identically zero, \(L_A=1\), and \(\ell=1\).

If the ratio is at least \(1/2\) throughout \(I\), composition with \(\log(1-L)\) and \((1-L)^{-1/2}-1\) gives
\[
 \boxed{
 \left\|\log\frac{V_A}{V_H}\right\|_{C^r(I)}
 +\left\|\left(\frac{V_A}{V_H}\right)^{-1/2}-1\right\|_{C^r(I)}
 \le C_{a,b,\alpha,r}\ell^\alpha.\ }
 \tag{26}
\]
Each differentiated term contains at least one derivative of \(L_A\), or \(L_A\) itself at order zero; the other factors are uniformly bounded on this event. Products of bounds \(\ell^\alpha\) remain bounded by \(\ell^\alpha\), since \(0\le\ell\le1\).

## Entire history and critical passage

Apply (25) to every realized \(A_j\). Ordinary GKS makes the zero-extended covariances decrease with \(j\), so \(\ell_j\le\ell_m\). Therefore, on every history,
\[
 \max_{j\le m}\|v_j-1\|_{C^r(I)}
 \le C_{a,b,\alpha,r}\ell_m^\alpha.
 \tag{27}
\]
Concavity and (3) imply \(E\ell_m^\alpha\le B_{N,H}^\alpha\). Markov applied to the order-zero bound gives \(P(\mathcal G^c)\le C B_{N,H}^\alpha\). On \(\mathcal G\), (26) holds simultaneously for every \(j\), giving (9)'s finite-box counterpart. There is no union bound over the deletion count or over the observing widths.

The original second and fourth moments converge under fixed-\(N\) free exhaustion. For the full Gaussian source this follows by its absolute summability and the deterministic source-tail bound. Thus \(\delta_{N,H}\to\delta_N\), and all right sides just obtained converge. The eventual bound (14) makes their constants independent of the box. Taking limsup proves (7)–(9).

These statements are directly about finite-box expectations and probabilities. They require neither a unique infinite random-domain Gibbs law nor convergence of a full component history. Only after this fixed-\(N,m\) passage is \(N\) allowed to grow and \(m=m_N\) chosen. No rate for the outer-box exhaustion uniform in \(N\) is presumed.

## Normalization slope and scope

On \(\mathcal G\), every remaining variance is positive. Define the source-width slopes with the graph frozen:
\[
 k_{A_j}(M)=\tfrac12\partial_{\log M}\log V_{A_j}(M),\qquad
 k_H(M)=\tfrac12\partial_{\log M}\log V_H(M).
\]
Then
\[
 k_{A_j}(Ne^t)-k_H(Ne^t)
 =\tfrac12\partial_t\log v_j(t).
 \tag{28}
\]
Equation (9), at derivative order \(r+1\), bounds all fixed \(C^r\) derivatives of these slope differences by \(CB_N^\alpha\) in the same restricted mean. It also controls the relative slope primitive within the window, since its integral is one half of the difference of \(\log v_j\) at the endpoints. The inverse-square-root ratio in (9) is exactly the ratio of the remainder's Gaussian normalization coefficient to the original one.

This compares genuine remaining-model normalizers with their original-model counterparts over a continuum of widths. It uses the defect only at the reference width through the actual-history loss budget. It supplies no estimate of \(k_H(M)\) minus a limiting exponent, no relation between independently resampled histories at different reference widths, and no tail-Cauchy estimate for the original scale flow. The missing fixed pure-power amplitude, full-sequence field convergence, and positive critical fourth defect remain separate.

The deterministic missing-pair submeasure argument was developed independently within the normalization branch; the research lead strengthened the first-derivative bound to every fixed derivative and reconstructed the spectral input. A separate child audit verified (18)–(26), the strict exponent range, and the history averaging. The research lead read the complete proof, and the [fresh independent review](gaussian-width-deletion-stability-review.md) passes equations (1)–(28), including the finite-box passage and good-event restrictions. No numerical approximation is used.
