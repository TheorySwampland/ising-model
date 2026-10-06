# Gaussian-source law flow, entropy, and the surviving projected DLR defect

Date: 2026-10-06. This note concerns only the infinite-volume free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\) at its critical inverse temperature. Every observation scale \(N\) is real. No unique spin scaling limit, critical exponent, density of an unsmoothed spin source, or pure-power amplitude is assumed.

The new quantitative conclusions are an entropy and Fisher-information lower bound in terms of the actual fourth defect, a matching lower bound for the Gaussian-score defect of the projected microscopic DLR score, and an integrated identity showing exactly which conditional covariance cancels the large negative volume contact response. The last identity prevents an incorrect entropy-monotonicity inference. It does not give convergence of the scalar laws.

## 1. Definitions and source conditions

Use the fixed Gaussian source

\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad S_N=\sum_xw_N(x)\sigma_x,\quad V_N=\mathbb ES_N^2,\quad b_N=V_N^{-1/2},\quad Y_N=b_NS_N.
\tag{1.1}
\]

Thus \(\mathbb EY_N=0\) and \(\mathbb EY_N^2=1\). At each fixed positive \(N\), \(Y_N\) is bounded because \(w_N\in\ell^1\). All source sums and all fixed-order scale derivatives converge absolutely, uniformly on compact subsets of \(N>0\). Set

\[
t=\log N,\quad Z_N=\partial_tY_N,\quad k_N=\tfrac12\partial_t\log V_N,\quad \mathcal A_N=\sum_xw_N(x)^2,\quad j_N=\tfrac12\partial_t\log\mathcal A_N.
\tag{1.2}
\]

The Gaussian variance proof establishes \(\sup_{N\ge N_0}\|Z_N\|_2<\infty\). Write

\[
D_x=\sigma_x-\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\quad v_x=\operatorname{sech}^2\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\quad \kappa=\mathbb Ev_0>0,
\]

\[
T_N=\frac{\sum_xw_N(x)D_x}{\kappa b_N\mathcal A_N},\qquad \overline v_N=\frac{\sum_xw_N(x)^2v_x}{\kappa\mathcal A_N}.
\tag{1.3}
\]

The exact one-site conditional identity, proved by conditioning on the spin at \(x\), is

\[
\mathbb E[D_xF]=\mathbb E[v_x\partial_xF],\qquad \partial_xF=\tfrac12\{F(\sigma_x=1)-F(\sigma_x=-1)\}.
\tag{1.4}
\]

In particular,

\[
\mathbb E[T_NY_N]=1,\qquad \mathbb E[T_NZ_N]=j_N-k_N.
\tag{1.5}
\]

All such identities first apply in finite free boxes to finite sums. Bounded local expectations pass to the prescribed free state; the Gaussian \(\ell^1\) tails then pass each identity to (1.1)--(1.5). No nonlocal current-event limit is involved.

The fixed even-observable covariance proof gives

\[
|\operatorname{Cov}(v_x,v_y)|\le C(1+|x-y|_\infty)^{-2}.
\tag{1.6}
\]

It follows, also for this noncompact Gaussian probe, that

\[
\mathbb E\overline v_N=1,\qquad \|\overline v_N-1\|_2\le C N^{-1}.
\tag{1.7}
\]

For clarity about this extension, \(\mathcal A_N\asymp N^3\), and the covariance numerator in (1.7) is bounded by

\[
C\sum_{x,y}e^{-(|x|^2+|y|^2)/N^2}(1+|x-y|_\infty)^{-2}\le C'N^4.
\]

Complete the square in the two Gaussian weights; the sum in their common center is \(O(N^3)\), while the remaining three-dimensional radial sum of \((1+|z|_\infty)^{-2}e^{-c|z|^2/N^2}\) is \(O(N)\). Dividing by \(\mathcal A_N^2\) proves (1.7).

The native positive-probe comparison and the critical susceptibility growth give \(V_N\asymp N^3\chi_{\lfloor N\rfloor}\), hence, in particular, \(b_N\le C N^{-2}\) at all sufficiently large scales. Only this weaker consequence is needed for the errors below. The previously proved stronger growth is not needed to justify any differentiation.

## 2. A sharp Hermite bound from the actual Lee--Yang coordinates

Define

\[
B_N=3-\mathbb EY_N^4.
\tag{2.1}
\]

The canonical Lee--Yang representation of a variance-one positive-source law has nonnegative ordered coordinates \(p_j\), with \(\sum_jp_j\le1\), and cumulants

\[
B_N=3\sum_jp_j^2,\qquad \kappa_6(Y_N)=30\sum_jp_j^3.
\tag{2.2}
\]

These formulas apply to the Gaussian probe by finite-support approximation at fixed \(N\): the source is bounded, the approximating moment generating functions converge locally uniformly, and the variance normalization converges. The coordinate compactness and product argument in `lee-yang-coordinates.md`, Section 2, then pass (2.2) to the limit. The proof below allows a Gaussian factor in the canonical representation and does not need to exclude it at finite \(N\).

Since \(\mathbb EY_N^4\ge(\mathbb EY_N^2)^2=1\), one has \(0\le B_N\le2\). Therefore

\[
\kappa_6(Y_N)\le30p_1\sum_jp_j^2\le10\sqrt{2/3}\,B_N<9B_N
\tag{2.3}
\]

whenever \(B_N>0\); the weak inequality with right side \(9B_N\) also holds if \(B_N=0\).

Let \(G_0\) be an independent standard Gaussian, fix \(\varepsilon\ge0\), and put

\[
U_{N,\varepsilon}=Y_N+\varepsilon G_0,\qquad \sigma_\varepsilon^2=1+\varepsilon^2,
\]

\[
H_{3,\varepsilon}(u)=u^3-3\sigma_\varepsilon^2u.
\tag{2.4}
\]

Gaussian convolution leaves the fourth and sixth cumulants unchanged. Expanding the sixth and fourth moments through cumulants gives exactly

\[
\begin{aligned}
\mathbb EH_{3,\varepsilon}(U_{N,\varepsilon})^2
&=6\sigma_\varepsilon^6-9\sigma_\varepsilon^2B_N+\kappa_6(Y_N)\\
&\le6\sigma_\varepsilon^6.
\end{aligned}
\tag{2.5}
\]

The inequality uses \(\sigma_\varepsilon^2\ge1\) and (2.3). No coefficientwise inference from a real exponential bound is used. Also

\[
\mathbb E[U_{N,\varepsilon}H_{3,\varepsilon}(U_{N,\varepsilon})]=-B_N.
\tag{2.6}
\]

## 3. Entropy and Fisher information detect the fourth defect quantitatively

Assume \(\varepsilon>0\). Let \(p_{N,\varepsilon}\) be the strictly positive density of \(U_{N,\varepsilon}\), and define its negative score

\[
\mathsf S_{N,\varepsilon}(u)=-\partial_u\log p_{N,\varepsilon}(u),\qquad I_{N,\varepsilon}=\mathbb E\mathsf S_{N,\varepsilon}(U_{N,\varepsilon})^2.
\tag{3.1}
\]

At fixed \(N\), this is a Gaussian mixture with bounded centers. Thus its density, derivatives, and polynomially weighted boundary terms have Gaussian tails. Ordinary integration by parts gives

\[
\mathbb E[\mathsf S_{N,\varepsilon}(U_{N,\varepsilon})U_{N,\varepsilon}]=1,
\]

\[
\mathbb E[\mathsf S_{N,\varepsilon}(U_{N,\varepsilon})H_{3,\varepsilon}(U_{N,\varepsilon})]=\mathbb EH'_{3,\varepsilon}(U_{N,\varepsilon})=0.
\tag{3.2}
\]

Consequently the score relative to the centered Gaussian of variance \(\sigma_\varepsilon^2\) satisfies

\[
\mathbb E\left[\left(\mathsf S_{N,\varepsilon}(U_{N,\varepsilon})-\frac{U_{N,\varepsilon}}{\sigma_\varepsilon^2}\right)H_{3,\varepsilon}(U_{N,\varepsilon})\right]=\frac{B_N}{\sigma_\varepsilon^2}.
\tag{3.3}
\]

Cauchy--Schwarz and (2.5) prove

\[
\boxed{
I_{N,\varepsilon}-\frac1{1+\varepsilon^2}
\ge\frac{B_N^2}{6(1+\varepsilon^2)^5}.
}
\tag{3.4}
\]

Here the left side is exactly the squared norm of the relative score in (3.3), because of the first identity in (3.2).

Let \(D_{N,\varepsilon}\) denote relative entropy against the centered Gaussian with the same variance:

\[
D_{N,\varepsilon}=D\!\left(\mathcal L(U_{N,\varepsilon})\,\middle\|\,\mathcal N(0,1+\varepsilon^2)\right).
\tag{3.5}
\]

The exact Gaussian-noise integration identity is

\[
D_{N,\varepsilon}=\frac12\int_{\varepsilon^2}^{\infty}\left[I(Y_N+\sqrt sG_0)-\frac1{1+s}\right]ds.
\tag{3.6}
\]

A proof is included to fix all endpoints. The mixture density at noise variance \(s>0\) satisfies \(\partial_sp_s=\tfrac12\partial_u^2p_s\). Gaussian tail domination on compact positive \(s\)-intervals allows differentiation of its entropy and two integrations by parts, yielding \(\partial_sh(p_s)=\tfrac12 I(p_s)\). Subtracting from the entropy of the variance-\(1+s\) Gaussian gives \(\partial_sD_s=\tfrac12[(1+s)^{-1}-I(p_s)]\). Finally convexity of relative entropy under mixtures, or its direct log-sum proof, gives

\[
0\le D_s\le\mathbb E D\!\left(\mathcal N(Y_N,s)\,\middle\|\,\mathcal N(0,1+s)\right)=\tfrac12\log(1+s^{-1})\longrightarrow0.
\]

The Gaussian divergence formula here follows by integrating its logarithmic density ratio, using \(\mathbb EY_N^2=1\). Integrating the derivative from \(\varepsilon^2\) to a finite endpoint and then taking that endpoint to infinity proves (3.6). The integrand is nonnegative by Cauchy--Schwarz and \(\mathbb E\mathsf S U=1\).

The fourth defect in (3.4) remains \(B_N\) at every noise variance. Integrating (3.4) in (3.6) therefore gives

\[
\boxed{
D_{N,\varepsilon}\ge\frac{B_N^2}{48(1+\varepsilon^2)^4}.
}
\tag{3.7}
\]

These estimates are consequences of the actual scalar Lee--Yang law. They hold before any scaling limit and require no Ising mixing estimate beyond the inputs supplying that law.

## 4. A microscopic cubic identity survives projection, uniformly in the smoothing

There is also a direct lower bound for the projected microscopic score, which does not divide a small density error by a density denominator. Put \(\delta_x=b_Nw_N(x)\). Applying (1.4) to \(Y_N^3\) gives the exact cubic identity

\[
\mathbb E[D_xY_N^3]=3\delta_x\mathbb E[v_xY_N^2]-6\delta_x^2\mathbb E[v_x\sigma_xY_N]+4\delta_x^3\mathbb Ev_x.
\tag{4.1}
\]

Indeed, if \(Y_N^{(x)}=Y_N-\delta_x\sigma_x\), its discrete derivative is \(3\delta_x(Y_N^{(x)})^2+\delta_x^3\). Expanding the square proves (4.1), including the repeated-spin contribution.

Multiplying by \(w_N(x)/(\kappa b_N\mathcal A_N)\) and summing yields

\[
\begin{aligned}
\mathbb E[T_NY_N^3]-3
&=3\mathbb E[(\overline v_N-1)Y_N^2]\\
&\quad-\frac{6b_N}{\kappa\mathcal A_N}\sum_xw_N(x)^3\mathbb E[v_x\sigma_xY_N]
+\frac{4b_N^2}{\kappa\mathcal A_N}\sum_xw_N(x)^4\mathbb Ev_x.
\end{aligned}
\tag{4.2}
\]

Since \(\mathbb EY_N^4\le3\), \(0<v_x\le1\), \(0<w_N\le1\), and \(\sum_xw_N^r\le\mathcal A_N\) for \(r\ge2\), equations (1.7) and (4.2) prove

\[
\boxed{|\mathbb E[T_NY_N^3]-3|\le C(N^{-1}+b_N+b_N^2)\le C'N^{-1}.}
\tag{4.3}
\]

Let

\[
\mathsf T_{N,\varepsilon}=\mathbb E[T_N\mid U_{N,\varepsilon}].
\]

This conditional expectation exists in \(L^2\) even at \(\varepsilon=0\); no density is needed for that case. Independence and centering of \(G_0\), together with \(\mathbb ET_NY_N=1\), imply

\[
\mathbb E[T_NH_{3,\varepsilon}(U_{N,\varepsilon})]=\mathbb E[T_NY_N^3]-3.
\tag{4.4}
\]

Combining (2.6), (4.3), and conditional expectation gives

\[
\mathbb E\left[\left(\mathsf T_{N,\varepsilon}-\frac{U_{N,\varepsilon}}{\sigma_\varepsilon^2}\right)H_{3,\varepsilon}(U_{N,\varepsilon})\right]=\frac{B_N}{\sigma_\varepsilon^2}+e_N,
\qquad |e_N|\le C N^{-1}.
\tag{4.5}
\]

The error \(e_N\) is independent of \(\varepsilon\). Thus

\[
\boxed{
\left\|\mathsf T_{N,\varepsilon}-\frac{U_{N,\varepsilon}}{1+\varepsilon^2}\right\|_2
\ge\frac{\bigl(B_N/(1+\varepsilon^2)-C N^{-1}\bigr)_+}{\sqrt6(1+\varepsilon^2)^{3/2}}.
}
\tag{4.6}
\]

The square of the norm on the left is \(\mathbb E\mathsf T_{N,\varepsilon}^2-(1+\varepsilon^2)^{-1}\), since \(\mathbb E\mathsf T_{N,\varepsilon}U_{N,\varepsilon}=1\). Formula (4.6) therefore also bounds this excess projected-score variance.

## 5. Combining the native fourth-defect growth with the new inequalities

The proved native path-capacity and weighted radial-growth estimates give, for this fixed Gaussian probe and all real \(N\to\infty\),

\[
N^{3/4}\log(2+N)B_N\longrightarrow\infty.
\tag{5.1}
\]

For every finite \(E\), (3.4), (3.7), and (4.6) consequently imply

\[
\inf_{0<\varepsilon\le E}N^{3/2}\log^2(2+N)\,D_{N,\varepsilon}\longrightarrow\infty,
\tag{5.2}
\]

\[
\inf_{0<\varepsilon\le E}N^{3/2}\log^2(2+N)\left[I_{N,\varepsilon}-\frac1{1+\varepsilon^2}\right]\longrightarrow\infty,
\tag{5.3}
\]

\[
\inf_{0\le\varepsilon\le E}N^{3/4}\log(2+N)\left\|\mathsf T_{N,\varepsilon}-\frac{U_{N,\varepsilon}}{1+\varepsilon^2}\right\|_2\longrightarrow\infty.
\tag{5.4}
\]

Here take \(E>0\) in (5.2)--(5.3). The scaled error in (4.6) is \(O(N^{-1/4}\log N)\to0\), which proves (5.4). These conclusions are uniform over bounded noise levels, including arbitrarily shrinking positive noise levels in (5.2)--(5.3), and even zero noise for the conditional-expectation assertion (5.4). No relation such as \(N\varepsilon\to\infty\) is needed for these moment-based lower bounds.

All displayed lower bounds can still tend to zero without their prefactors. They constrain the rate of approach to the Gaussian law and Gaussian score, while allowing a Gaussian tangent. They give no positive scale-independent fourth-defect or entropy anchor.

## 6. Exact continuity equation for the smoothed law

For the remainder of the note, fix one \(\varepsilon>0\), independent of \(N\). Put

\[
p_t(u)=\mathbb E\gamma_\varepsilon(u-Y_{e^t}),\qquad r_t(u)=\mathbb E[Z_{e^t}\gamma_\varepsilon(u-Y_{e^t})],\qquad m_t(u)=\frac{r_t(u)}{p_t(u)}.
\tag{6.1}
\]

Here \(m_t(U)=\mathbb E[Z_{e^t}\mid U]\) is the velocity after conditioning on the observed scalar. Direct differentiation yields

\[
\boxed{\partial_tp_t=-\partial_ur_t=-\partial_u(p_tm_t).}
\tag{6.2}
\]

Let \(h_\varepsilon(t)=-\int p_t\log p_t\,du\). On compact \(t\)-intervals the Gaussian source, its derivative, and the microscopic score are uniformly bounded random variables. Mixture-density derivatives and logarithms then admit Gaussian-tail bounds sufficient for differentiation and integration by parts. Thus

\[
\boxed{\partial_th_\varepsilon(t)=\mathbb E[Z_{e^t}\mathsf S_{e^t,\varepsilon}(U_{e^t,\varepsilon})].}
\tag{6.3}
\]

For all \(t\), entropy is bounded at both ends:

\[
\tfrac12\log(2\pi e\varepsilon^2)\le h_\varepsilon(t)\le\tfrac12\log(2\pi e(1+\varepsilon^2)).
\tag{6.4}
\]

For the lower bound, the mutual information \(\mathbb E D(\mathcal N(Y_N,\varepsilon^2)\|p_t)\) equals \(h_\varepsilon(t)-h(\varepsilon G_0)\) and is nonnegative. For the upper bound, nonnegativity of the relative entropy against the Gaussian with the same mean and variance gives the claim. Both quantities are finite by the Gaussian-mixture bounds already used.

## 7. The conditional covariance that cancels the volume contact

The weighted Gaussian finite-difference proof in `dlr-score-smoothed-projection.md` extends to the present Gaussian source using (1.7), \(\sup_xw_N(x)=1\), and \(\sum_xw_N(x)^3/\mathcal A_N\le1\). Its proof gives

\[
\left\|\mathsf T_{N,\varepsilon}-\mathsf S_{N,\varepsilon}(U_{N,\varepsilon})\right\|_2\le\eta_{N,\varepsilon},
\]

\[
\eta_{N,\varepsilon}=C\left[\frac1{N\varepsilon}+b_N\varepsilon^{-2}e^{Cb_N^2/\varepsilon^2}(1+b_N^2/\varepsilon^2)\right].
\tag{7.1}
\]

The exact one-site finite difference and its shifted Gaussian second-derivative integral are unchanged; Gaussian tails permit the sum over \(x\) by Minkowski followed by finite-support convergence. Consequently, for fixed \(\varepsilon>0\),

\[
\int_{t_0}^{\infty}\eta_{e^t,\varepsilon}\,dt<\infty.
\tag{7.2}
\]

Indeed, eventually \(b_N\le CN^{-2}\), so the integrand is bounded by \(C_\varepsilon(N^{-1}+N^{-2})\).

Define the scalar conditional covariance, including the independent smoothing noise in the conditioning sigma-field,

\[
R_{N,\varepsilon}=\mathbb E\operatorname{Cov}(T_N,Z_N\mid U_{N,\varepsilon}).
\tag{7.3}
\]

The exact total-covariance decomposition is

\[
R_{N,\varepsilon}=\mathbb E[T_NZ_N]-\mathbb E[\mathsf T_{N,\varepsilon}Z_N].
\tag{7.4}
\]

Combining (1.5), (6.3), and (7.1) proves

\[
\boxed{
\partial_th_\varepsilon(t)=j_{e^t}-k_{e^t}-R_{e^t,\varepsilon}+\rho_\varepsilon(t),\qquad |\rho_\varepsilon(t)|\le C\eta_{e^t,\varepsilon}.
}
\tag{7.5}
\]

Explicitly, \(\rho_\varepsilon(t)=\mathbb E[Z_{e^t}(\mathsf S-\mathsf T)]\). Its bound uses the uniform \(L^2\) bound on \(Z_N\). In particular it is absolutely integrable on the large-scale tail.

The volume contact integrates exactly:

\[
\int_{t_0}^{T}(j_{e^t}-k_{e^t})\,dt=-\frac12\log\frac{V_{e^T}/\mathcal A_{e^T}}{V_{e^{t_0}}/\mathcal A_{e^{t_0}}}.
\tag{7.6}
\]

Since the entropy range in (6.4) has width \(\tfrac12\log(1+\varepsilon^{-2})\), integrating (7.5) gives the uniform endpoint estimate

\[
\boxed{
\left|\int_{t_0}^{T}R_{e^t,\varepsilon}\,dt+\frac12\log\frac{V_{e^T}/\mathcal A_{e^T}}{V_{e^{t_0}}/\mathcal A_{e^{t_0}}}\right|\le\frac12\log(1+\varepsilon^{-2})+C\int_{t_0}^{\infty}\eta_{e^t,\varepsilon}\,dt.
}
\tag{7.7}
\]

The right side is finite and independent of \(T\). In particular,

\[
\boxed{\int_{t_0}^{T}R_{e^t,\varepsilon}\,dt=-\tfrac12\log\chi_{\lfloor e^T\rfloor}+O_{\varepsilon,t_0}(1)\longrightarrow-\infty.}
\tag{7.8}
\]

The comparison \(V_N/\mathcal A_N\asymp\chi_{\lfloor N\rfloor}\) suffices for the bounded error. Thus the conditional covariance cannot be discarded as an integrable error, even though the projected DLR score itself has the correct density-score approximation at fixed smoothing.

No pointwise sign of \(R_{N,\varepsilon}\) or of \(\partial_th_\varepsilon\) is asserted. The strict negative sign of \(\mathbb E[T_NZ_N]=j_N-k_N\) is a property before this conditioning. Its replacement by \(\mathbb E[\mathbb E(T_N\mid U)Z_N]\) would erase exactly the term in (7.7).

## 8. What remains for full-sequence convergence

The actual scalar continuity equation is governed by \(m_t(u)=\mathbb E[Z_{e^t}\mid U=u]\). Its entropy pairing is (6.3). The microscopic contact identifies a different pairing; equations (7.5)--(7.8) quantify their difference and show that it has an essential cumulative contribution.

The new lower bounds (5.2)--(5.4) restrict how quickly a Gaussian law or Gaussian projected score can be approached. They are compatible with \(B_N\to0\). The entropy is only bounded, and neither its convergence nor a dissipative sign has been proved. No summable estimate for the scalar velocity \(m_t\), its resolvent, or the low Lee--Yang coordinates follows from these identities.

The missing law-flow information can therefore be sought directly in the conditioned dilation velocity or in the signed conditional covariance after subtracting its known logarithmic cumulative part. An estimate must control the actual moving law, not merely its fixed-noise score identity. Fixed pure-power amplitude still requires a separate finite centered normalization integral. The original non-Gaussian conformal full-sequence problem remains open.

## 9. Proof and source record

The files below were read in full, except that only Sections 1--3 of the even-observable proof are required for (1.6)--(1.7). Every imported statement keeps its original lattice state and source scope.

* `work/dlr-score-structure.md`: the exact single-site identity, contact normalization, and the distinction between an amplified score and a spin-normalized local residual.
* `work/dlr-score-smoothed-projection.md`: the complete weighted Gaussian finite-difference proof and the global conditional-score estimate. Section 1 above supplies its extension from the compact reference probe to this fixed Gaussian.
* `work/gaussian-variance-spectral-coercivity.md`: the actual Gaussian-source normalization, uniform \(\|\partial_{\log N}Y_N\|_2\), and exact contact \(j_N-k_N\). Its separate Laplace-energy auxiliary variable is not substituted for the actual source derivative.
* `work/even-and-all-local-projection.md`, Sections 1--3: finite switching, the fixed even-window covariance envelope, and summation against Schwartz weights. The local-IIC conclusions from later sections are not used here.
* `work/lee-yang-coordinates.md`: the full canonical scalar product and cumulant formulas, with Gaussian mass allowed in limits.
* `work/native-path-capacity-anchor.md` and `work/weighted-radial-moment-growth.md`: the already proved actual-model bound (5.1). Its use in this note is only the direct composition stated in Section 5; it is not recounted as a new capacity theorem.

All entropy, Fisher-information, Gaussian-mixture, cubic-moment, and conditional-covariance steps used here are proved explicitly above. No external entropy monotonicity theorem, log-concavity statement, or matrix strengthening of GHS is assumed.
