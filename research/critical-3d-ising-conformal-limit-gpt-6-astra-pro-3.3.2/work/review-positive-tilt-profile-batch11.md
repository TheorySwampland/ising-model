# Cross-review and derivation: translation of the Gaussian nonlinear profile

Date: 2026-10-06. Ising 3.3.2. The root researcher proposed the translation interpolation and its covariance-norm estimate. This reviewer checked that argument and supplied the stronger entrywise estimate below. The root then supplied the additional quadratic tilt factor, independently checked in §4 here. The record therefore cross-reviews the combined derivation; it is not independent authorship of every step. Sections 6–11 bind the completed full-text review of the final root artifact and separately check its radial-flow identities, pinning bridge, and scalar convergence criterion.

The positive-source multiplicity identity used here is proved in `positive-tilt-source-multiplicity.md`, scratch artifact `batch11-source-positive-tilt-multiplicity.md`, SHA-256 `a3cca94383093eebf8fc0308091cedce42eeac18183f5f65251fa8bc97e9c6e9`. The preceding reviewed version had SHA-256 `d2d09538648512de4dc2f464023d0bfd23722d7494ef1c5d2ecc720188683b0b`; its original bytes are retained as `batch11-source-positive-tilt-multiplicity-pre-global.md`. The new version adds the all-space Gaussian Fourier maximum and updates the companion-estimate status. The main point of this review is that one can control the source current covariance for the complete smooth positive-source mixture, with the exact source normalization retained. This does not give a corresponding estimate for every fixed collection of distant odd sources.

## 1. Actual field and covariance comparison

Use the specified critical infinite-volume free nearest-neighbor Ising state on \(\mathbb Z^3\). For every real \(N\ge2\), write

\[
w_{N,x}=e^{-|x|^2/(2N^2)},\qquad
V_N=\Big\langle\Big(\sum_xw_{N,x}\sigma_x\Big)^2\Big\rangle_0,
\qquad b_N=V_N^{-1/2},\qquad f_{N,x}=b_Nw_{N,x},
\]

\[
Y_N=\sum_xf_{N,x}\sigma_x,\qquad
l_{N,u}=(Gf_N)_u,\qquad
m_{N,u}(z)=\langle\sigma_u\rangle_{zf_N},\qquad
\Omega_{N,u}(z)=\frac{z l_{N,u}}{m_{N,u}(z)}.
\tag{TR1}
\]

For \(z=0\), define \(\Omega_{N,u}(0)=1\). Here external field means the bounded reweighting by \(\exp(zY_N)\) for every fixed \(N,z\). The Gaussian source is in \(\ell^1\); a spatial field tilt and all the derivative operations below are thus defined directly on the given infinite-state measure.

The needed covariance comparison is entrywise:

\[
0\le C_h(u,x):=\operatorname{Cov}_h(\sigma_u,\sigma_x)
\le G(u-x),\qquad h\ge0.
\tag{TR2}
\]

The lower inequality follows from the ferromagnetic association/GKS inequality. The upper inequality is a special case of the completely reviewed Ding–Song–Sun covariance comparison, and is also the positive-field covariance consequence of GHS. It is not necessary to use the stronger Loewner comparison in this particular derivation. The cited finite theorem has already been checked in the own-unit `fourth-cumulant-matrix-and-field-comparison.md`; no new assertion of its literature priority is made here.

To pass (TR2) rigorously to a nonnegative summable field, first use a finite-support field in a growing free box. At each fixed field support, the reweighting is bounded above and below by fixed positive constants, so convergence of the original spin law gives convergence of all its tilted finite-spin moments. Then let finite field truncations converge in \(\ell^1\). The exponential weights converge uniformly in spin configurations; their normalized finite-spin moments converge too. The inequalities therefore pass in the stated order. This applies also to each convex interpolation between two translated Gaussian sources.

## 2. A uniform envelope for Gaussian translations

Let \(d\in\mathbb Z^3\), with Euclidean norm \(|d|\le N\), and define \((T_df_N)(x)=f_N(x+d)\). Keeping the same \(b_N\),

\[
\boxed{|T_df_N(x)-f_N(x)|
\le C\frac{|d|}{N}\,b_Nw_{2N,x}.}
\tag{TR3}
\]

The constant is independent of \(N,x,d\) in the displayed range. To prove it, differentiate the Gaussian along the segment \(x+sd\), \(0\le s\le1\). The absolute derivative is at most

\[
\frac{|d|}{N}\frac{|x+sd|}{N}
e^{-|x+sd|^2/(2N^2)}.
\]

Set \(r=|x|/N\). The inequalities \(|x+sd|^2\ge |x|^2/2-|d|^2\) and \(|x+sd|/N\le r+1\) bound this by
\(e^{1/2}(|d|/N)(r+1)e^{-r^2/4}\). Since \((r+1)e^{-r^2/4}\le C e^{-r^2/8}\), integration over \(s\) gives (TR3). A sup-norm displacement at most \(N\) only changes the numerical constants, because its Euclidean norm is at most \(\sqrt3N\).

For each fixed \(A<\infty\), the same Gaussian shell argument as in the positive-source proof gives

\[
\sup_{|u|\le AN}\sum_xw_{2N,x}G(u-x)\le C_A\chi_N,
\qquad
V_N\asymp N^3\chi_N.
\tag{TR4}
\]

For clarity, take a first ball of radius \((A+3)N\) about \(u\), and then shells of radii comparable to \(2^j(A+3)N\). Outside the first ball, \(|x|\ge |x-u|-|u|\) gives Gaussian suppression \(Ce^{-c_A4^j}\). The sliding inequality \(\chi_L\le C(L/N)^2\chi_N\) supplies only a fixed factor times \(4^j\). Their sum is finite. This proof is uniform over \(|u|\le AN\); it does not assume a continuum radial covariance.

There is also a matching lower bound for the linear profile:

\[
\boxed{l_{N,u}\ge c_A b_N\chi_N\qquad(|u|\le AN).}
\tag{TR5}
\]

Indeed restrict \(y=u-x\) to \(\Lambda_{\lfloor N\rfloor}\). Then \(|x|\le |u|+|y|\le(A+\sqrt3)N\), so \(w_{N,x}\ge e^{-(A+\sqrt3)^2/2}\), and the restricted correlation sum is \(\chi_N\). Equations (TR4)–(TR5) require only the fixed critical infrared/sliding inputs already proved and adopted, not the stronger susceptibility-growth refinement.

## 3. Translation interpolation with the correct convention

Translation invariance of the base state gives exactly

\[
m_{N,u+d}(z)=\langle\sigma_u\rangle_{zT_df_N}.
\tag{TR6}
\]

To check the sign, set \(\tau_x=\sigma_{x+d}\). Then \(\sigma_{u+d}=\tau_u\) and \(\sum_xf_N(x)\sigma_x=\sum_yf_N(y+d)\tau_y\), which is precisely the field on the right. No noninteger translation of the spin state is introduced. The variance of \(T_df_N\cdot\sigma\) equals that of \(f_N\cdot\sigma\) for this integer translation, so the same \(b_N\) is correct.

Let \(\delta f=T_df_N-f_N\), and interpolate by
\(h_s=z(f_N+s\delta f)\). The source in parentheses is a convex combination of two positive sources, so \(h_s\ge0\) for every \(s\in[0,1]\). Differentiation of the normalized exponential expectation gives

\[
m_{N,u+d}(z)-m_{N,u}(z)
=z\int_0^1\sum_x\delta f_x C_{h_s}(u,x)\,ds.
\tag{TR7}
\]

The derivative is legitimate because \(\delta f\in\ell^1\) and all spins are bounded. The series is absolutely dominated by \(\sum_x|\delta f_x|\); differentiation and integration may be passed through it. More sharply, (TR2), (TR3), and (TR4) yield

\[
\boxed{|m_{N,u+d}(z)-m_{N,u}(z)|
\le C_A z\frac{|d|}{N}b_N\chi_N.}
\tag{TR8}
\]

Using only covariance Cauchy–Schwarz would produce the weaker norm bound of order \(z|d|/N\). The entrywise comparison keeps the important local source factor \(b_N\chi_N\). Directly applying (TR3) to the zero-field convolution similarly gives

\[
\boxed{|l_{N,u+d}-l_{N,u}|
\le C_A\frac{|d|}{N}b_N\chi_N.}
\tag{TR9}
\]

The constants are uniform for \(|u|,|u+d|\le AN\), \(|d|\le N\), all sufficiently large real \(N\), and all \(z\ge0\) in (TR8)–(TR9).

## 4. Uniform local Lipschitz control of the nonlinear profile

The complete Taylor source identity proves, uniformly for \(0<z\le Z<\infty\),

\[
z e^{-Z^2/2}l_{N,u}\le m_{N,u}(z)\le z l_{N,u},
\qquad 1\le\Omega_{N,u}(z)\le e^{Z^2/2}.
\tag{TR10}
\]

The root's quadratic refinement keeps the difference between the tilted and zero-field covariance. For every nonnegative summable field, GKS gives \(\langle\sigma_u\sigma_x\rangle_h\ge G(u-x)\): interpolate from zero to that field, and every derivative is a nonnegative coefficient times the GKS covariance of the two spin products. Together with (TR2), this yields the entrywise inequality

\[
0\le G(u-x)-C_h(u,x)\le m_u(h)m_x(h).
\tag{TR10a}
\]

This is an entrywise comparison. No rank-one Loewner domination is asserted.

For the interpolating source \(g_s=f_N+s\delta f\), use \(l_{s,x}=(Gg_s)_x\), \(m_{s,x}=\langle\sigma_x\rangle_{zg_s}\), and \(\rho_s=m_{s,u}/(z l_{s,u})\). The zero-field covariance norm of \(g_s\) is at most one, since \(f_N\) and its integer translate each have norm one. Applying the positive-source identity with variance \(v_s=\langle(g_s\cdot\sigma)^2\rangle_0\le1\) and normalized tilt \(z\sqrt{v_s}\) gives

\[
e^{-z^2/2}\le\rho_s\le1,\qquad
m_{s,x}\le z l_{s,x}.
\tag{TR10b}
\]

Direct differentiation, with \(l'_s=\sum_x\delta f_xG(u-x)\), gives exactly

\[
\rho'_s
=\frac{\sum_x\delta f_x[C_{zg_s}(u,x)-G(u-x)]
+(1-\rho_s)l'_s}{l_{s,u}}.
\tag{TR10c}
\]

Use (TR10a) only after taking the absolute coefficients in the first sum. Its absolute value divided by \(l_{s,u}\) is at most

\[
z^2\sum_x|\delta f_x|l_{s,x}
=z^2\langle|\delta f|,Gg_s\rangle
\le z^2\|\,|\delta f|\,\|_G\|g_s\|_G
\le Cz^2\frac{|d|}{N}.
\tag{TR10d}
\]

Here (TR3), the nonnegative entries of \(G\), and \(V_{2N}/V_N\le C\) show \(\|\,|\delta f|\,\|_G\le C|d|/N\). This is the legitimate use of covariance Cauchy–Schwarz: it is applied to the zero-field positive semidefinite kernel after the entrywise absolute bound. No such matrix bound is inferred from (TR10a).

For the second term, \(1-\rho_s\le1-e^{-z^2/2}\le z^2/2\). The convex interpolation of the lower bounds (TR5), together with (TR9), gives \(|l'_s|/l_{s,u}\le C_A|d|/N\). Integrating (TR10c) therefore proves the order \(z^2|d|/N\) for the inverse profile. As \(\Omega=1/\rho\) and \(\rho\ge e^{-Z^2/2}\), the reciprocal changes the constant by at most \(e^{Z^2}\). Thus

\[
\boxed{
|\Omega_{N,u+d}(z)-\Omega_{N,u}(z)|
+|\Omega_{N,u+d}(z)^{-1}-\Omega_{N,u}(z)^{-1}|
\le C_{A,Z}z^2\frac{|d|}{N}.
}
\tag{TR11}
\]

The result includes \(z=0\) by its exact constant extension. It has no inverse power of \(z\) in its constant, and does not require \(\chi_N/N^{4/3}\to\infty\).

At small tilt, differentiating the ratio of the one-spin generating function and the field MGF gives

\[
a_{N,u}:=-\frac{\operatorname{cum}_0(\sigma_u,Y_N,Y_N,Y_N)}{l_{N,u}}
=6\lim_{z\downarrow0}\frac{\Omega_{N,u}(z)-1}{z^2}.
\tag{TR11a}
\]

Consequently \(|a_{N,u+d}-a_{N,u}|\le C_A|d|/N\). Also \(0\le a_{N,u}\le2\): the lower bound follows from the zero-field Lebowitz four-point inequality; for the upper bound, apply GKS to \((\sigma_u\sigma_x,\sigma_y\sigma_z)\) and sum against nonnegative coefficients, giving \(\langle\sigma_uY_N^3\rangle_0\ge l_{N,u}\langle Y_N^2\rangle_0=l_{N,u}\). Subtracting the three pairings proves the stated upper bound. These are fixed-\(N\) Taylor limits; uniform spatial bounds pass through their one-sided limits without an interchange with \(N\to\infty\).

On the grid \(N^{-1}\mathbb Z^3\), the values \(\Omega_{N,u}(z)\) have a uniformly Lipschitz multilinear extension to every fixed physical cube. Each coordinate derivative of that extension is a convex combination of neighboring grid differences multiplied by \(N\), and is bounded by (TR11). Its range remains \([1,e^{Z^2/2}]\). Taking its reciprocal gives a Lipschitz extension of the inverse profile. This is interpolation of a lattice observable, not a claimed noninteger translation symmetry of the Ising measure.

There is also optional uniformity in the real tilt parameter. Put
\(A_{N,u}(z)=H_{N,u}(z)/(z l_{N,u})\). The coefficientwise pairing proof gives \(A(0)=1\), nonnegative coefficients bounded by those of \(e^{z^2/2}\), and \(A'(z)\le z e^{z^2/2}\). The same bound holds for \(\mathcal M_N'(z)\), while \(A\ge1\). As \(\Omega=\mathcal M/A\),

\[
|\partial_z\Omega_{N,u}(z)|
\le z(e^{z^2/2}+e^{z^2})\le C_Zz.
\tag{TR12}
\]

Thus the interpolated profiles are equicontinuous jointly on compact physical regions and bounded nonnegative tilt intervals. Compactness gives locally uniform subsequences, with no uniqueness conclusion.

## 5. What happens to the exact current covariance

Let \(u,v\) be nearest neighbors in a fixed macroscopic region, and take a translated cube \(W_{N,R}\) containing both, of radius \(R\), with \(1\le R\le N\). The positive-source result gives

\[
\Omega_{N,v}(z)-\Omega_{N,u}(z)
=r_{N,z}^{-1}\operatorname{Cov}_{\mathcal Q_{u,N}^{z}}
(\Psi_e,\widehat K_{W_{N,R}})+\mathcal R_{N,R}(z),
\]

\[
|\mathcal R_{N,R}(z)|
\le C_Az^2\left(\frac{R^2\chi_N}{N^3}+\frac{R^3}{N^3}\right).
\tag{TR13}
\]

The translated-window estimate follows from (TR4), since it lies in a slightly enlarged fixed macroscopic region. Both source-sector nonroot expectations are nonnegative and have the same upper bound; their signed difference needs that upper bound once. The Gaussian has source labels inside the window, and \(\widehat K\) retains that random record as specified in the original proof.

Combining (TR11), (TR13), and \(\chi_N\le CN^2\), for \(R=\lfloor N^\alpha\rfloor\), \(0<\alpha<1/2\), gives

\[
\boxed{
\left|r_{N,z}^{-1}\operatorname{Cov}_{\mathcal Q_{u,N}^{z}}
(\Psi_e,\widehat K_{W_{N,R}})\right|
\le C_{A,Z,\alpha}z^2
\left(N^{-1}+N^{2\alpha-1}+N^{3\alpha-3}\right).
}
\tag{TR14}
\]

Every term is integrable with respect to \(d\log N\) at infinity. The estimate is uniform for \(0\le z\le Z\) and the displayed roots; the \(z=0\) covariance is exactly zero. For a fixed nearest-neighbor edge, \(r_{N,z}\) is bounded above and below by fixed positive constants, so the unnormalized covariance has the same bound.

The vanishing here follows from a complete smooth positive-source average. A fixed arbitrary odd-port law is not covered. Further, a macroscopic displacement takes order \(N\) nearest-neighbor moves: summing (TR11) gives only an order-one change across a physical distance of order one. Therefore (TR14) does not force the limiting profile to be spatially constant, does not determine the radial covariance in the scale-flow identity, and does not by itself settle pure-power normalization or the full-sequence spin law.

## 6. Frozen full-text review and corrections

The root's full artifact `batch11-root-positive-tilt-radial-response.md`, intended for `work/positive-tilt-radial-response.md`, was read completely through (PR31), including its final scope paragraph. The reviewed final bytes have SHA-256

`7f5a2ce0adb48f494f54029041d953a6543ada18e83450c858d74adcce36832c`.

The original complete-read version had digest `25214534481f896d68852880dbb03c50f9ddfdb9fc36da29b980db1bba7d6a12`. Review prompted the explicit definition of \(X_N(a),K_N,d_N\) before (PR29), producing the intermediate digest `bd9514e95b46f924bbeb560434f34c412764b586297ee7f2dff6fa673e093b5f`; the final version additionally makes the source in (PR4) nonzero. Both modifications were read and checked. They resolve a missing definition and the otherwise undefined zero-source ratio.

The global supremum invoked in (PR9) was true but not fully proved in the earlier source companion, which then supplied only a bounded-macroscopic-region shell bound. The updated source companion now supplies its complete proof (PT29a): the lattice covariance has a positive spectral measure, the Gaussian's all-index Fourier transform is positive, and therefore \(0\le(Gw_L)(x)\le(Gw_L)(0)\). The zero-center shell bound and the all-ratio susceptibility inequality give \(\sup_x(Gw_{cN})(x)\le C_c\chi_N\). This resolves the source-coverage issue without assuming a pointwise radial form for \(G\).

Equations (PR1)–(PR19) agree with the derivations in Sections 1–5 above. In particular, the second summand in (PR7) and the resulting absolute bound (PR8) have a **plus** sign; the same integer translation convention is used at both endpoints; the nonroot error is the difference of two nonnegative quantities with one common upper bound; and the Gaussian nonroot estimate holds for moving cubes. The final supremum in (PR19) is uniform in all sufficiently large real scales, nearest-neighbor edges in a fixed macroscopic region, and \(0<z\le Z\) after division by \(z^2\). The limiting value at zero is defined separately and is zero.

The companion pinning artifact `batch11-amplitude-pinning-residual.md` was also read completely. Its reviewed digest is `5f355f4955e602cdfcbe8b35321d2f2709e0eaead45c182e13920dc3e50cc626`. Section 9 below checks the precise part used by (PR30). The complete Sections 1–3 of `work/fourth-cumulant-matrix-and-field-comparison.md`, SHA-256 `616be76c80f1fcdb409dd86d67d75ff69b19a467e8d2bd397c8f0fa03b26e93a`, and the complete Sections 1–6 of `work/gaussian-law-flow-gradient-energy.md`, SHA-256 `845dbb0c6dde2e4e49a926dd9c93d39a35b91643b578d0b2affc691463383058`, were reread for those dependencies. This is not a new full audit of every primary paper cited by those retained notes, nor a claim of independent authorship of the jointly developed translation bound.

## 7. Independent calculation of the exact radial MGF identity

Let \(t=\log N\), \(f_N=b_Nw_N\), \(\ell_N=Gf_N\), \(q_N(x)=|x|^2/N^2\), and \(k_N=\tfrac12\partial_t\log V_N\). On every compact interval of positive real scales, the Gaussian source and every derivative used below converge in \(\ell^1\). Since \(V_N>0\), the normalization and the normalized source are differentiable there. Differentiating the unnormalized Gaussian gives \(\partial_t w_N=q_Nw_N\), hence

\[
\partial_t f_N=(q_N-k_N)f_N.
\tag{TR15}
\]

The covariance form is symmetric, so differentiating \(V_N\) gives

\[
k_N=\langle q_Nf_N,Gf_N\rangle.
\]

With \(\mu_N(x)=f_N(x)\ell_{N,x}\), its nonnegative masses sum to \(\langle Y_N^2\rangle_0=1\), and the last identity is exactly \(\mathbb E_{\mu_N}q_N=k_N\). There is no missing factor two: it was removed by the one-half in the definition of \(k_N\).

At each fixed real tilt, the scale derivative of the bounded spin-source expectation is

\[
\begin{aligned}
\partial_t\log\mathcal M_N(z)
&=z\sum_x(q_N(x)-k_N)f_N(x)m_{N,x}(z)\\
&=z^2\sum_x(q_N(x)-k_N)\mu_N(x)\rho_{N,x}(z)\\
&=z^2\operatorname{Cov}_{\mu_N}(q_N,\rho_{N,\cdot}(z)).
\end{aligned}
\tag{TR16}
\]

This proves (PR22) directly on the native lattice. No continuous-center stationarity, approximate heat equation, or average over lattice phases enters this calculation. The same formula holds for negative real tilt by the even extension of \(\rho\); at zero both sides vanish.

Every fixed radial moment under \(\mu_N\) is uniformly bounded on the large-scale tail. Indeed \(q_N^jw_N\le C_jw_{\sqrt2N}\) pointwise, and positivity of \(G\), followed by covariance Cauchy–Schwarz, gives

\[
\mathbb E_{\mu_N}q_N^j
=b_N^2\langle q_N^jw_N,Gw_N\rangle
\le C_j\sqrt{V_{\sqrt2N}/V_N}\le C_j'.
\]

This is the precise domination needed to integrate bounded profile remainders against the radial centering. It does not impose a sign on the covariance in (TR16).

## 8. Fourth-response expansion and the Binder coefficient

For each fixed root, the completely averaged pairing inequality gives the entire marked series

\[
A_{N,x}(z):=\frac{\langle\sigma_x\sinh(zY_N)\rangle_0}{z\ell_{N,x}}
=\sum_{n\ge0}c_{N,x,n}z^{2n},
\qquad c_{N,x,0}=1,\quad 0\le c_{N,x,n}\le\frac1{2^nn!}.
\]

The even MGF has the same Gaussian coefficient majorant. Thus, on a fixed disk with \(e^{r^2/2}-1<1\), both entire functions stay uniformly away from zero. Their quotients \(\rho=A/\mathcal M\) and \(\Omega=\mathcal M/A\) are uniformly analytic on a smaller disk, uniformly in \(N,x\). Directly dividing their first two coefficients gives

\[
\rho_{N,x}(z)=1-\frac{a_N(x)}6z^2+O(z^4),
\qquad
\Omega_{N,x}(z)=1+\frac{a_N(x)}6z^2+O(z^4),
\]

\[
a_N(x)=3-\frac{\langle\sigma_xY_N^3\rangle_0}{\ell_{N,x}}
=\frac{-\kappa_4(\sigma_x,Y_N,Y_N,Y_N)}{\ell_{N,x}}.
\]

The pairing upper bound gives \(a_N(x)\ge0\). GKS applied to \(\sigma_x\sigma_u\) and \(\sigma_v\sigma_w\), then summed with three positive source weights, gives \(\langle\sigma_xY_N^3\rangle_0\ge\ell_{N,x}\), so \(a_N(x)\le2\). The argument includes repeated marks because the GKS statement is about spin products, with their usual parity algebra.

Multiplying by \(\mu_N(x)\) and summing gives exactly \(\mathbb E_{\mu_N}a_N=B_N\). Differentiation of the fourth cumulant, using (TR15), then yields

\[
\begin{aligned}
\partial_tB_N
&=-4\kappa_4(\partial_tY_N,Y_N,Y_N,Y_N)\\
&=4\sum_x(q_N(x)-k_N)\mu_N(x)a_N(x)\\
&=4\operatorname{Cov}_{\mu_N}(q_N,a_N).
\end{aligned}
\tag{TR17}
\]

The coefficient and sign in (PR27) therefore pass independently of any derivative of a Taylor remainder. The bounded radial moments justify the alternative fixed-scale expansion of (TR16). Dividing the proven \(z^2|v-u|/N\) estimate by \(z^2\) and then taking its fixed-\(N\) Taylor limit gives (PR28). No limit in \(N\) is exchanged with this operation.

## 9. Check of the two-pin bridge and its integrable error

The final root note now defines the native gradient energy by \(X_N(a)=b_N\sum_xw_N(x-a)\sigma_x\), \(K_N=N^2|\nabla_aX_N(0)|^2\), and \(d_N=-\operatorname{Cov}(K_N,Y_N^2)\). This agrees with the pinning artifact's \(K_N=\sum_iZ_{i,N}^2\), since \(N\partial_{a_i}X_N(0)=b_N\sum_x(x_i/N)w_N(x)\sigma_x\).

For the heat identity used in (PR29), the retained Gaussian law-flow proof was checked through its fourth-coefficient extraction. The exact Gaussian PDE is \(\partial_tX_N=N^2\Delta_aX_N+c_NX_N\), with the center-zero normalization retained. Integer periodicity and a width-\(N\) complex-center strip suppress every nonzero center Fourier mode exponentially. Its bound follows from absolute-source pairing and the fixed-factor Gaussian variance ratio. Consequently \(N^2\Delta_a\mathbb E e^{zX_N(a)}|_{a=0}\) and its fixed \(z\)-derivatives are \(O(e^{-cN})\). Subtraction of the exact second-moment cancellation leaves a fourth-order error, and extraction of its coefficient gives

\[
\partial_tB_N=4c_NB_N+12\operatorname{Cov}(K_N,Y_N^2)+e_N,
\qquad |e_N|\le Ce^{-cN}.
\]

Thus the substitution \(d_N=-\operatorname{Cov}(K_N,Y_N^2)\) produces the minus sign in (PR29), rather than reversing it. This heat calculation is used only for the comparison with the pinning response, not in (TR16) or (TR17).

The relevant positive decomposition in the pinning artifact can also be checked directly. For \(Z=r\cdot\sigma\), \(g=G_{ab}\in(0,1)\), and \(s_a=\operatorname{Cov}(Z,\sigma_a)\), spin-flip symmetry gives conditional means \((s_a\pm s_b)/(1\pm g)\) and conditional second moments \((\mathbb EZ^2\pm\mathbb E[Z^2\sigma_a\sigma_b])/(1\pm g)\). Subtracting the squares of those means gives

\[
-\kappa_4(Z,Z,\sigma_a,\sigma_b)
=\frac{2g}{1-g^2}(s_a^2+s_b^2-2gs_as_b)
+\frac{1-g^2}{2}\bigl(\operatorname{Var}(Z\mid+-)-\operatorname{Var}(Z\mid++)\bigr).
\]

The first term is the complete two-mark Gram projection. The second is nonnegative by the already proved absolute-field Loewner comparison: after deleting the pinned vertices, the aligned field dominates the absolute value of the opposite-pin field. The matrix theorem behind that comparison was reread through its arbitrary-signed-field Hessian proof and two-spin Schur complement; no entrywise matrix ordering is promoted to a Loewner ordering. For repeated marks the exact formula is \(2s_a^2+0\). Distinct disconnected marks factorize to zero.

For nearest-neighbor critical free boxes and their infinite limit, \(G_{ab}\le\tanh(6\beta_c)<1\) for distinct marks, by the single-site DLR equation. Thus both pin probabilities stay away from zero uniformly. Fixed-scale \(\ell^1\) truncation passes the conditional moments and all weighted sums. Reflection gives \(\operatorname{Cov}(Z_{i,N},Y_N)=0\), so contraction with the actual positive marks proves \(d_N=P_N+R_N\), with both terms nonnegative and the stated conditional means retained.

The projection estimate in the pinning artifact compares \(P_N\) within fixed factors to \(S_N=\sum_{i,a}f_N(a)\ell_{N,a}\operatorname{Cov}(Z_{i,N},\sigma_a)^2\). The Gaussian global convolution maximum bounds \(S_N\le Cb_N^2\chi_N^2\le C\chi_N/N^3\). The reverse inequality uses the established positive gradient variance, discards an exponentially small fixed macroscopic Gaussian tail, and applies weighted Cauchy–Schwarz with weights \(f_N(a)\ell_{N,a}\). This yields \(S_N\ge c\chi_N/N^3\). The tail contribution is bounded in absolute value by covariance Cauchy–Schwarz; no sign of that truncation error is required.

With \(\chi_N\le CN^2\) and the retained native Binder bound \(N^{3/4}\log(2+N)B_N\to\infty\),

\[
0\le P_N/B_N\le C/(NB_N)
=o\bigl(N^{-1/4}\log(2+N)\bigr).
\]

This is absolutely integrable in \(dN/N\); so is \(e_N/B_N\). Combining the exact equations therefore gives precisely

\[
\frac{\operatorname{Cov}_{\mu_N}(q_N,a_N)}{B_N}
=c_N-3R_N/B_N-3P_N/B_N+e_N/(4B_N).
\tag{TR18}
\]

Thus (PR30), including both error coefficients, passes. Neither positivity of \(R_N\) nor summability of \(P_N/B_N\) proves cancellation between \(c_N\) and \(3R_N/B_N\). Sections 6–7 of the pinning artifact supply further localization estimates but are not needed as extra assumptions for (PR30).

## 10. Full proof check of the scalar criterion (PR31)

Fix distinct \(z_j>0\) with \(z_j\to0\), and write

\[
I_j(T)=\int_{\log N_0}^{T}
\operatorname{Cov}_{\mu_{e^t}}(q_{e^t},\rho_{e^t,\cdot}(z_j))\,dt.
\]

Integrating (TR16), with no expansion in \(z\), gives the exact finite-endpoint equality

\[
z_j^2 I_j(T)
=\log\mathcal M_{e^T}(z_j)-\log\mathcal M_{N_0}(z_j).
\tag{TR19}
\]

For real \(z\), Jensen's inequality and pairing give \(1\le\mathcal M_N(z)\le e^{z^2/2}\). Thus convergence of the improper signed integral is exactly convergence of the finite real logarithm, equivalently of the positive MGF value.

Suppose these integrals converge for every \(j\). The unit variances give tightness of the scalar laws. The pairing bound gives uniform moments of every fixed order and, for complex \(z\),

\[
|\mathcal M_N(z)|\le\mathcal M_N(\operatorname{Re}z)
\le e^{(\operatorname{Re}z)^2/2}\le e^{|z|^2/2}.
\]

The entire functions consequently form a normal family on the whole complex plane. Every sequence of real scales tending to infinity has a subsequence with an entire locally uniform limit. Any two such limits agree at every \(z_j\), by (TR19). Their distinct common points accumulate at zero, an interior point of the entire domain; the analytic identity theorem makes the two limits equal everywhere. In particular their values on the imaginary axis coincide. Taking a further weakly convergent subsequence, if needed, identifies these values with that subsequence's characteristic function. Thus every subsequential law is the same. Tightness then gives convergence along the full family of real scales, not just along integers or dyadic scales. Uniform integrability, supplied by a higher uniform moment, passes every scalar moment to the limit.

Conversely, suppose the scalar laws converge weakly along all real scales. For each fixed real \(z_j\), the variables \(e^{z_jY_N}\) are uniformly integrable: their second moments satisfy \(\mathbb Ee^{2z_jY_N}\le e^{2z_j^2}\). Continuous truncation followed by this bound gives convergence of their expectations. Their limits are finite and at least one, so their real logarithms converge. Equation (TR19) then gives convergence of the corresponding improper signed integrals. This proves the other direction.

No infinite-time Taylor interchange is used anywhere in this argument. Absolute integrability is a stronger sufficient condition; only convergence of the signed integrals is claimed necessary. The theorem is a criterion: the new local covariance estimate does not establish its hypothesis.

## 11. Review decision and exact scope

The translation convention, positivity of every interpolating field, Gaussian envelope uniformity, retention of the source factor, summable-field passage, zero-tilt endpoint, entrywise covariance-loss comparison, and source-mixture error have each been checked. The order \(z^2|d|/N\) needs no polynomial susceptibility-growth lower bound. The exact native radial MGF identity, bounded fourth-response profile, signed Binder coefficient, pinning-error comparison, and both directions of the scalar full-family criterion also pass the full-text audit at the frozen digest above.

The particular adjacent-root covariance (PT30) is now quantitatively integrable after the complete Gaussian source average. The macroscopic signed radial integrals in (PR31) remain unproved. Summing the spatial bound over order \(N\) lattice edges allows an order-one profile variation, so the former statement does not establish the latter. The proof also does not yield a fixed nonzero pure-power amplitude: that still requires convergence of a centered variance primitive \(\int(k_N-\kappa)\,d\log N\). Even a proof of (PR31) for this one Gaussian scalar would leave the original joint field law, non-Gaussianity, OS structure, and full conformal covariance obligations. No claim in the reviewed note settles those obligations.
