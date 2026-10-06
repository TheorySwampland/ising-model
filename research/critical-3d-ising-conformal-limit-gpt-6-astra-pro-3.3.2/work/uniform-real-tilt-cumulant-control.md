# Uniform real-tilt control by the fourth defect

Date: 2026-10-06. Model: the prescribed infinite-volume free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\) at \(\beta_c\). Every observation scale below is an actual real \(N\ge1\).

This note bounds the full real-tilt gradient-energy loss by the native fourth defect and proves a uniform fourth-order remainder estimate. It then produces a single set of positive lower logarithmic density on which every real tilt has a quantitative response at the fourth-defect scale. No higher signed-slot cumulant sign is assumed.

## 1. Native notation and conclusions

Retain

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=\mathbb E\left(\sum_xw_N(x)\sigma_x\right)^2,\qquad
b_N=V_N^{-1/2},
\]

\[
f_N=b_Nw_N,\qquad
Y_N=f_N\cdot\sigma,\qquad
r_{i,N}(x)=b_N\frac{x_i}{N}w_N(x),\qquad
Z_{i,N}=r_{i,N}\cdot\sigma,\qquad
K_N=\sum_{i=1}^3Z_{i,N}^2.
\tag{UC1}
\]

Thus \(\mathbb EY_N^2=1\). Set

\[
B_N=3-\mathbb EY_N^4>0,\qquad
d_N=-\operatorname{Cov}(K_N,Y_N^2)>0,
\]

\[
M_N(z)=\mathbb Ee^{zY_N},\qquad
Q_N(z)=\frac{\mathbb E[K_Ne^{zY_N}]}{M_N(z)},\qquad
\delta_N(z)=Q_N(0)-Q_N(z).
\tag{UC2}
\]

For real \(z\), reflection gives \(\mathbb E_{zf_N}Z_{i,N}=0\). The quantity \(Q_N(z)\) is therefore a sum of tilted variances. The retained positive-field covariance comparison makes \(\delta_N(z)\) even, nonnegative, and nondecreasing in \(|z|\).

There are fixed finite constants \(C_E,C_T>0\), independent of \(N\) and real \(z\), such that

\[
\boxed{0\le\delta_N(z)\le C_E z^2B_N,}
\tag{UC3}
\]

\[
\boxed{
\left|\delta_N(z)-\frac12d_Nz^2\right|
\le C_T z^4B_N^{3/2}.
}
\tag{UC4}
\]

The first estimate in particular implies \(d_N\le2C_EB_N\). The remainder estimate is valid on the whole real axis. Its local complex version will be stated with its actual zero-free radius.

Let \(C_D=2C_E\). For every \(\eta\in(0,1/6)\), there is a measurable set \(E_\eta\) of logarithmic scales with

\[
\boxed{
\liminf_{T\to\infty}
\frac{|E_\eta\cap[t_0,T]|}{T-t_0}
\ge
\frac{1/6-\eta}{3/4-\eta}>0
}
\tag{UC5}
\]

and a constant \(c_\eta>0\) such that, at every \(t\in E_\eta\),

\[
\boxed{
\delta_{e^t}(z)\ge
c_\eta B_{e^t}\min(z^2,1)
\qquad\text{for every real }z.
}
\tag{UC6}
\]

Here \(|\cdot|\) is Lebesgue measure in \(t=\log N\), and \(t_0\ge0\) can be any sufficiently large fixed starting point. The same set works for all real tilts, including arbitrarily small ones. These conclusions do not give a positive lower bound for \(B_N\), or make (UC6) hold at every sufficiently large scale.

## 2. Exact positive-envelope covariance bound

First work in a finite zero-field Ising ferromagnet with finite nonnegative pair couplings. Let \(G=C_0\), and let \(C_h\) denote the covariance matrix at field \(h\).

Two distinct previously established facts will be used:

* Positive-field Loewner order: if \(0\le h\le H\), then \(C_H\preceq C_h\preceq G\).
* Ding--Song--Sun's entrywise maximum at zero field: \(C_h(a,b)\le G_{ab}\). In particular \(G-C_h\) has nonnegative entries.

The entrywise statement is not inferred from the Loewner statement. Both statements concern covariances with the actual field-dependent means subtracted.

Suppose that

\[
0\le f\le u,\qquad |r|\le u,
\]

coordinatewise, and write \(Y=f\cdot\sigma\), \(U=u\cdot\sigma\), \(Z=r\cdot\sigma\). For \(z\ge0\), put \(L_v=G-C_{zv}\). The two facts above give

\[
0\preceq L_f\preceq L_u,\qquad (L_u)_{ab}\ge0.
\]

Consequently

\[
\begin{aligned}
0\le\operatorname{Var}_0Z-\operatorname{Var}_{zf}Z
&=r^{\mathsf T}L_fr\\
&\le r^{\mathsf T}L_ur
\le |r|^{\mathsf T}L_u|r|
\le u^{\mathsf T}L_uu\\
&=\operatorname{Var}_0U-\operatorname{Var}_{zu}U.
\end{aligned}
\tag{UC7}
\]

The first comparison is Loewner order. The next two comparisons use the separately known nonnegative entries of \(L_u\). Spin flip extends this inequality to negative \(z\).

For a nonnegative summable source \(u\), denote its fourth-root defect by

\[
\mathfrak q(u)=
\left[-\kappa_4(u\cdot\sigma,u\cdot\sigma,u\cdot\sigma,u\cdot\sigma)\right]^{1/4}.
\tag{UC8}
\]

The retained scalar Lee--Yang representation is

\[
\mathbb Ee^{zU}
=\exp(g_uz^2/2)\prod_j(1+a_jz^2),
\qquad
a_j\ge0,\quad \sum_ja_j<\infty,\quad g_u\ge0,
\tag{UC9}
\]

with

\[
\mathfrak q(u)^4=12\sum_ja_j^2.
\]

For every real \(z\), differentiating twice gives the exact scalar variance loss

\[
\begin{aligned}
\operatorname{Var}_0U-\operatorname{Var}_{zu}U
&=2z^2\sum_ja_j^2
\frac{3+a_jz^2}{(1+a_jz^2)^2}\\
&\le 6z^2\sum_ja_j^2
=\frac{z^2}{2}\mathfrak q(u)^4.
\end{aligned}
\tag{UC10}
\]

The Gaussian factor cancels. The bound uses \((3+x)/(1+x)^2\le3\) for \(x\ge0\). Termwise differentiation on compact real intervals is justified by \(\sum_ja_j<\infty\); the displayed loss series is also dominated by \(6z^2\sum_ja_j^2\).

Combining (UC7)--(UC10) proves the general positive-envelope estimate

\[
\boxed{
0\le\operatorname{Var}_0Z-\operatorname{Var}_{zf}Z
\le\frac{z^2}{2}\mathfrak q(u)^4
\quad(0\le f\le u,\ |r|\le u,\ z\in\mathbb R).
}
\tag{UC11}
\]

This uses only a scalar Lee--Yang factorization. It asserts neither a higher mixed-cumulant sign nor matrix complete monotonicity.

## 3. Gaussian envelope and the actual infinite state

Take

\[
u_N=b_Nw_{\sqrt2N}.
\tag{UC12}
\]

Then \(f_N\le u_N\), and \(|r_{i,N}|\le u_N\), because

\[
\frac{|r_{i,N}(x)|}{u_N(x)}
\le \frac{|x|}{N}e^{-|x|^2/(4N^2)}
\le\sqrt{2/e}<1.
\]

The companion pinning-residual proof established positive-cone monotonicity of \(\mathfrak q\), its fourth-root Minkowski inequality, and contraction under probability mixtures of integer translations. Its exact discrete Gaussian convolution calculation gives a fixed constant \(D\ge1\) such that

\[
\mathfrak q(u_N)\le D\mathfrak q(f_N)=D B_N^{1/4}
\qquad(N\ge1).
\tag{UC13}
\]

For completeness, the needed comparison is native to the lattice:

\[
(p_N*w_N)(x)
=w_{\sqrt2N}(x)
\frac{\sum_y e^{-|y-x/2|^2/N^2}}
{\sum_y e^{-|y|^2/(2N^2)}},
\qquad
p_N(y)=\frac{w_N(y)}{\sum_xw_N(x)}.
\]

Both theta sums are comparable to \(N^3\), uniformly in their center and \(N\ge1\). Hence \(w_{\sqrt2N}\le D(p_N*w_N)\), after increasing \(D\), and monotonicity and convolution contraction give (UC13). Countable convolution is passed by \(\ell^1\) truncation and continuity of the fourth cumulant.

All sources in (UC1) and (UC12) are in \(\ell^1\) at fixed \(N\). To pass (UC11), first use reflected finite free boxes and finite source truncations, retaining the fixed infinite-volume coefficient \(b_N\). At fixed \(z,N\), the spin sums and their exponentials have deterministic bounds. Local free-state convergence and the \(\ell^1\) tail estimates therefore pass all tilted means, variances, and fourth cumulants. No uniform mixing estimate or infinite covariance inverse is needed.

The positive-source Lee--Yang representation also passes by the retained finite-source/free-state argument: moment generating functions converge locally uniformly, remain normalized to one at the origin, and retain the scalar imaginary-zero property and its canonical representation. Equivalently the scalar cumulant inequalities below may be passed directly from finite sources at each fixed order.

Applying (UC11) to each gradient and using reflection gives

\[
\delta_N(z)\le\frac32D^4z^2B_N.
\tag{UC14}
\]

Thus one may take

\[
C_E=\frac32D^4,\qquad C_D=3D^4.
\tag{UC15}
\]

At the origin, \(\delta_N(z)=d_Nz^2/2+O_N(z^4)\), by the exact fourth-cumulant identity and reflection. Dividing (UC14) by \(z^2\) and taking \(z\to0\) at fixed \(N\) gives \(d_N\le C_DB_N\). This is a pointwise scale estimate; it does not exchange the field limit with a limit in \(N\).

## 4. Uniform higher-cumulant bounds by positive polarization

For every positive source \(v\), the scalar representation (UC9) gives, for \(n=2m\ge4\),

\[
|\kappa_n(v\cdot\sigma)|
=\frac{n!}{m}\sum_ja_j^m
\le\frac{n!}{m}\,12^{-n/4}\mathfrak q(v)^n.
\tag{UC16}
\]

Indeed \(\sum_ja_j^m\le(\sum_ja_j^2)^{m/2}\). No statement about the sign of a cumulant with signed slots is used in this estimate.

Let \(v_1,\ldots,v_n\) be nonnegative sources with \(v_j\le u_N\). The exact polarization identity is

\[
\kappa_n(v_1\cdot\sigma,\ldots,v_n\cdot\sigma)
=\frac1{n!}
\sum_{S\subseteq\{1,\ldots,n\}}
(-1)^{n-|S|}
\kappa_n\left(\left(\sum_{j\in S}v_j\right)\cdot\sigma\right).
\tag{UC17}
\]

One can verify it by expanding each diagonal cumulant multilinearly: inclusion-exclusion cancels every term which omits an index; the remaining \(n!\) terms use each index exactly once.

Every subset sum is positive and bounded by \(nu_N\). Monotonicity and homogeneity give \(\mathfrak q(\sum_{j\in S}v_j)\le n\mathfrak q(u_N)\). Applying (UC16) and then \(n^n\le e^n n!\) yields

\[
\left|\kappa_n(v_1\cdot\sigma,\ldots,v_n\cdot\sigma)\right|
\le\frac{n!}{m}
\left(2e\,12^{-1/4}D\right)^nB_N^{n/4}.
\tag{UC18}
\]

The factorial estimate follows, for example, from
\(\log(n!)\ge\int_1^n\log x\,dx=n\log n-n+1\).

Write \(r_{i,N}=r_{i,N,+}-r_{i,N,-}\). Both parts are positive and bounded by \(u_N\). Expanding the two signed slots costs at most four positive tuples; summing the three coordinate gradients costs another factor three. Define

\[
\gamma_{m,N}
=\sum_{i=1}^3
\kappa_{2m}(Z_{i,N},Z_{i,N},
\underbrace{Y_N,\ldots,Y_N}_{2m-2\text{ slots}}).
\tag{UC19}
\]

For \(n=2m\ge4\), (UC18), together with
\(12^{1-n/4}/m\le1\), gives the uniform bound

\[
\boxed{
|\gamma_{m,N}|
\le (2m)!\,A^{2m}B_N^{m/2},
\qquad A=2eD.
}
\tag{UC20}
\]

The constant \(A\) is independent of \(m\), \(N\), and the real tilt subsequently considered. The order of argument is important: first pass to the infinite free state at fixed \(N\), then use its translation-invariant Gaussian envelope estimate (UC13) in the polarization bound. No assertion is made that the same relative \(B_N\) estimate holds inside every finite free box. Odd total cumulants vanish by zero-field spin-flip symmetry. The two-slot bound is a magnitude estimate; no alternating matrix sign has been introduced.

## 5. Analytic radius and the uniform real remainder

In the scalar representation for \(Y_N\), write \(a_{j,N}\) for the inverse-square root parameters. Since

\[
B_N=12\sum_ja_{j,N}^2,
\]

the nearest possible zero of \(M_N\) has modulus at least

\[
\rho_N=(12/B_N)^{1/4}.
\tag{UC21}
\]

If there is no zero the assertion is automatic. Reflection gives \(\mathbb E[Z_{i,N}e^{zY_N}]=0\) for complex \(z\) as well: reflecting the \(i\)-th coordinate flips \(Z_{i,N}\) and preserves \(Y_N\). Hence \(Q_N(z)\) is analytic wherever \(M_N(z)\ne0\), in particular on \(|z|<\rho_N\).

Near the origin its covariance-cumulant Taylor expansion is

\[
\delta_N(z)
=-\sum_{m\ge2}
\frac{\gamma_{m,N}}{(2m-2)!}z^{2m-2}.
\tag{UC22}
\]

This follows either by differentiating the local joint cumulant generating function twice in a gradient direction, or directly by differentiating the quotient defining \(Q_N\). The joint generating function is used only in a neighborhood of the origin, where its value is nonzero by continuity. No multivariate Lee--Yang zero-free theorem is required.

By (UC20), the series converges absolutely when
\(A^2|z|^2\sqrt{B_N}<1\). This disk lies inside the scalar zero-free disk (UC21), since \(A=2eD>1\). The identity theorem therefore extends (UC22) throughout the series disk.

The coefficient \(\gamma_{2,N}\) is exactly \(-d_N\). Put

\[
q=A^2|z|^2\sqrt{B_N}.
\]

For \(q\le1/2\), the tail of (UC22) obeys

\[
\begin{aligned}
\left|\delta_N(z)-\frac12d_Nz^2\right|
&\le A^6B_N^{3/2}|z|^4
\sum_{m\ge3}(2m)(2m-1)q^{m-3}\\
&\le128A^6B_N^{3/2}|z|^4.
\end{aligned}
\tag{UC23}
\]

The numerical sum at \(q=1/2\) is \(128\). This is the local complex statement, with its actual scale-dependent analyticity condition retained.

For the remainder of the real axis, \(q>1/2\), use (UC3) and \(d_N\le C_DB_N=2C_EB_N\):

\[
\begin{aligned}
\left|\delta_N(z)-\frac12d_Nz^2\right|
&\le\delta_N(z)+\frac12d_Nz^2\\
&\le2C_EB_Nz^2\\
&\le4C_EA^2B_N^{3/2}z^4.
\end{aligned}
\tag{UC24}
\]

Since \(4C_EA^2=6D^4A^2\le128A^6\), equations (UC23)--(UC24) prove (UC4) with

\[
C_T=128A^6.
\tag{UC25}
\]

The argument for (UC24) uses real positive-field comparison. Consequently the global result is asserted only for real \(z\); complex \(z\) retains the restriction in (UC23).

## 6. A common set of positive logarithmic density

The density estimate has a sharper constant than the uniform envelope bound alone would give. Let

\[
F_N=-\kappa_4(w_N\cdot\sigma)=B_NV_N^2.
\]

Write \(\mathcal T(v_1,v_2,v_3,v_4)=-\kappa_4(v_1\cdot\sigma,v_2\cdot\sigma,v_3\cdot\sigma,v_4\cdot\sigma)\). The raw source \(w_N\) increases pointwise with \(N\). Positive-cone monotonicity of \(\mathfrak q\) implies that \(F_N\) is nondecreasing. More explicitly, \(\dot w_N=(|x|^2/N^2)w_N\ge0\), with the dot denoting \(\partial_{\log N}\), and

\[
\dot F_N
=4\mathcal T(w_N,w_N,w_N,\dot w_N)\ge0
\tag{UD1}
\]

by the PSD form with the two positive marked sources \(w_N,\dot w_N\). Differentiation is legitimate in \(\ell^1\) at every fixed \(N\).

The retained exact native heat identity is

\[
\dot B_N=4c_NB_N-12d_N+e_N,\qquad
|e_N|\le Ce^{-cN},\qquad
k_N=\tfrac12\dot{\log V_N},\quad c_N+k_N=3.
\]

Consequently

\[
\dot F_N
=V_N^2(12B_N-12d_N+e_N),
\qquad
\frac{d_N}{B_N}\le1+\frac{e_N}{12B_N}
\le1+\epsilon_N^{\mathrm{raw}},
\tag{UD2}
\]

where

\[
\epsilon_N^{\mathrm{raw}}=\frac{|e_N|}{12B_N}\ge0,
\qquad
\int^\infty\epsilon_N^{\mathrm{raw}}\frac{dN}{N}<\infty.
\tag{UD3}
\]

The integrability uses the already retained Binder lower bound \(N^{3/4}\log(2+N)B_N\to\infty\). This first gives an upper bound of one modulo a nonnegative integrable error.

The already proved common-center Gaussian reduction improves one to \(3/4\). We spell out the additional input and the differentiated error, rather than extracting the stronger constant from source monotonicity alone.

The finite-current counting proof in the frozen signed-cumulant/current-response note gives

\[
K_4(x_1,x_2,x_3,x_4)
=-\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4}),
\qquad 0\le K_4\le2,
\]

including all coincident labels, and \(K_4(0,0,0,0)=2\). The finite spin coefficients pass to the prescribed free state. This is a dimension-independent finite switching statement; no four-dimensional triviality result or nonlocal current-event limit is used.

Put \(v_1=0\), \(\bar v=(v_1+v_2+v_3+v_4)/4\), and

\[
\mathcal R_4(v_2,v_3,v_4)
=\sum_{j=1}^4|v_j-\bar v|^2
=\frac14\sum_{i<j}|v_i-v_j|^2,
\]

\[
\mathcal Z_4(N)=
\sum_{v_2,v_3,v_4}
K_4(0,v_2,v_3,v_4)
e^{-\mathcal R_4/(2N^2)}.
\tag{UD4}
\]

The quadratic form has eigenvalues \(1,1,1/4\) on each coordinate triple; consequently
\(\frac14\sum_{j=2}^4|v_j|^2\le\mathcal R_4\le\sum_{j=2}^4|v_j|^2\).
The sums and their scale derivatives converge absolutely, and \(\mathcal Z_4(N)\ge2\).

Translation invariance and completion of the square give exactly

\[
F_N=
\sum_{v_2,v_3,v_4}
K_4(0,v_2,v_3,v_4)e^{-\mathcal R_4/(2N^2)}
\Theta_{4,N}(\bar v),
\]

\[
\Theta_{4,N}(b)
=\left(\frac{\pi}{2}\right)^{3/2}N^3
\sum_{k\in\mathbb Z^3}
e^{-\pi^2N^2|k|^2/2}e^{2\pi i k\cdot b}
=\left(\frac{\pi}{2}\right)^{3/2}N^3(1+a_{4,N}(b)).
\tag{UD5}
\]

Every Fourier index is retained. The nonzero-mode series and its logarithmic derivative give uniform bounds
\(|a_{4,N}|\le Ce^{-cN^2}\) and
\(|\dot a_{4,N}|\le CN^2e^{-cN^2}\) for \(N\ge1\).

Let \(\mathbb E_{4,N}\) denote expectation under the positive normalized weights in (UD4). Define \(e_{4,N}=\mathbb E_{4,N}a_{4,N}(\bar v)\). Then

\[
F_N=\left(\frac{\pi}{2}\right)^{3/2}N^3
\mathcal Z_4(N)(1+e_{4,N}),
\]

\[
\dot e_{4,N}
=\mathbb E_{4,N}\dot a_{4,N}
+\operatorname{Cov}_{4,N}
\left(a_{4,N},\frac{\mathcal R_4}{N^2}\right).
\]

The denominator lower bound \(\mathcal Z_4\ge2\), the coefficient bound \(K_4\le2\), and the nine-dimensional Gaussian sum imply
\(\mathbb E_{4,N}(\mathcal R_4/N^2)\le CN^9\).
This crude polynomial bound suffices to absorb the differentiated covariance error into \(Ce^{-c'N^2}\). For all sufficiently large real \(N\), therefore,

\[
\dot{\log F_N}
=3+\mathbb E_{4,N}\frac{\mathcal R_4}{N^2}+\omega_N,
\qquad
\omega_N=\frac{\dot e_{4,N}}{1+e_{4,N}},
\qquad |\omega_N|\le Ce^{-cN^2}.
\tag{UD6}
\]

This is the justified differentiated common-center formula from the frozen note, Section 5, equations (5.3)--(5.7).

Compare (UD6) with the exact heat formula in (UD2). One obtains

\[
\boxed{
\frac{d_N}{B_N}
=\frac34-\frac1{12}
\mathbb E_{4,N}\frac{\mathcal R_4}{N^2}
+\frac{e_N}{12B_N}-\frac{\omega_N}{12}
\le\frac34+\epsilon_N^{\mathrm{cm}},
}
\tag{UD7}
\]

where
\(\epsilon_N^{\mathrm{cm}}=\epsilon_N^{\mathrm{raw}}+|\omega_N|/12\ge0\)
is integrable against \(dN/N\). This sharper estimate holds at every sufficiently large real scale. The earlier \(C_D\) bound continues to apply for every \(N\ge1\).

The retained native scale-flow analysis proves

\[
\liminf_{T\to\infty}
\frac1{T-t_0}\int_{t_0}^T
\frac{d_{e^t}}{B_{e^t}}\,dt\ge\frac16.
\tag{UC26}
\]

Let

\[
E_\eta=\left\{t\ge t_0:
\frac{d_{e^t}}{B_{e^t}}\ge\eta\right\},
\qquad 0<\eta<1/6.
\tag{UC27}
\]

The quotient is nonnegative and measurable. Equation (UD7) gives the sharper pointwise estimate

\[
\frac{d_{e^t}}{B_{e^t}}
\le\eta+(3/4-\eta)\mathbf1_{E_\eta}(t)
+\epsilon_{e^t}^{\mathrm{cm}}.
\]

For every finite \(T>t_0\), therefore,

\[
\frac1{T-t_0}\int_{t_0}^T\frac{d_{e^t}}{B_{e^t}}\,dt
\le\eta+(3/4-\eta)
\frac{|E_\eta\cap[t_0,T]|}{T-t_0}
+\frac1{T-t_0}\int_{t_0}^T\epsilon_{e^t}^{\mathrm{cm}}\,dt.
\]

The last term tends to zero by absolute integrability. Taking the lower limit and using (UC26) proves (UC5).

The variance-one bound \(\mathbb EY_N^4\ge(\mathbb EY_N^2)^2=1\) gives \(B_N\le2\). Choose

\[
z_\eta^2=\min\left\{1,\frac{\eta}{4C_T\sqrt2}\right\}.
\tag{UC28}
\]

At any scale in \(E_\eta\), (UC4) gives, simultaneously for \(|z|\le z_\eta\),

\[
\delta_N(z)
\ge B_Nz^2\left(\frac{\eta}{2}-C_Tz^2\sqrt{B_N}\right)
\ge\frac{\eta}{4}B_Nz^2.
\tag{UC29}
\]

For \(|z|>z_\eta\), monotonicity in \(|z|\) gives
\(\delta_N(z)\ge\eta B_Nz_\eta^2/4\). Thus (UC6) holds with

\[
c_\eta=\eta z_\eta^2/4>0.
\tag{UC30}
\]

All bounds are pointwise on the same set \(E_\eta\). No limit in \(z\), no time-average interchange, and no assumption that \(B_N\to0\) is used.

Equivalently the native mixed exponential term satisfies, on \(E_\eta\),

\[
-\operatorname{Cov}(K_N,e^{zY_N})
\ge c_\eta M_N(z)B_N\min(z^2,1)
\qquad(z\in\mathbb R).
\tag{UC31}
\]

This strengthens the earlier conclusion of unbounded common real-tilt response scales to positive lower density in logarithmic scale.

### The same scales can carry the localized two-pin residual

The companion two-pin theorem decomposes \(d_N=P_N+R_N\), with both terms nonnegative and \(P_N/B_N\) integrable against logarithmic scale. For distinct marks, write

\[
\mathcal R_{i,N}^{ab}
=\frac{1-G_{ab}^2}{2}
\left[
\operatorname{Var}(Z_{i,N}\mid\sigma_a=+1,\sigma_b=-1)
-\operatorname{Var}(Z_{i,N}\mid\sigma_a=+1,\sigma_b=+1)
\right]\ge0,
\]

so that \(R_N=\sum_{i,a\ne b}f_N(a)f_N(b)\mathcal R_{i,N}^{ab}\). Fix \(0\le\alpha<3/4\) and \(\lambda>0\), and put

\[
R_N^{\mathrm{cut}}
=\sqrt{4(1+\lambda)\log\log(3+N)}.
\]

Let \(R_N^{\mathrm{win}}\) be this positive sum restricted by

\[
|a|,|b|\le N R_N^{\mathrm{cut}},
\qquad |a-b|_\infty>N^\alpha.
\tag{UW1}
\]

The previously proved separation and container estimates give

\[
0\le d_N-R_N^{\mathrm{win}}
\le P_N+R_N^{\le N^\alpha}
+R_N^{\mathrm{out}(R_N^{\mathrm{cut}})},
\qquad
\int^\infty
\frac{d_N-R_N^{\mathrm{win}}}{B_N}\,\frac{dN}{N}<\infty.
\tag{UW2}
\]

In particular \(0\le R_N^{\mathrm{win}}/B_N\le C_D\), and also \(R_N^{\mathrm{win}}/B_N\le3/4+\epsilon_N^{\mathrm{cm}}\) for sufficiently large \(N\). Its lower long-time mean is still at least \(1/6\). Define

\[
\widehat E_{\eta,\alpha,\lambda}
=\{t\ge t_0:R_{e^t}^{\mathrm{win}}/B_{e^t}\ge\eta\}.
\]

The same bounded-mean argument proves

\[
\liminf_{T\to\infty}
\frac{|\widehat E_{\eta,\alpha,\lambda}\cap[t_0,T]|}{T-t_0}
\ge\frac{1/6-\eta}{3/4-\eta}>0.
\tag{UW3}
\]

This set is contained in \(E_\eta\). Consequently (UC6) and (UC31) hold for every real \(z\) on these same scales, while the explicitly restricted two-pin residual is at least \(\eta B_N\). The result couples the spatially localized residual and the full real-tilt response on one set of positive lower logarithmic density. The adaptive separation radius from the companion theorem can replace \(N^\alpha\) because its omitted normalized contribution is also integrable.

## 7. Agreement of normalized responses near the Gaussian regime

For real \(z\ne0\), put

\[
H_N(z)=z^2/2-\log M_N(z)>0,\qquad
\Xi_N(z)=\frac{zH_N'(z)}{H_N(z)},\qquad
\Theta_N(z)=\frac{z^2\delta_N(z)}{H_N(z)}.
\tag{UC32}
\]

The scalar canonical representation gives

\[
H_N(z)=\sum_j\left(a_{j,N}z^2-\log(1+a_{j,N}z^2)\right).
\]

For \(u\ge0\),

\[
0\le\frac{u^2}{2}-\bigl(u-\log(1+u)\bigr)
=\int_0^u\frac{t^2}{1+t}\,dt
\le\frac{u^3}{3}.
\]

It follows that, on the entire real axis,

\[
0\le\frac{B_Nz^4}{24}-H_N(z)
\le\frac{|z|^6B_N^{3/2}}{3\cdot12^{3/2}}.
\tag{UC33}
\]

Also

\[
4(u-\log(1+u))-\frac{2u^2}{1+u}
=2\int_0^u\frac{t^2}{(1+t)^2}\,dt,
\]

so

\[
0\le4H_N(z)-zH_N'(z)
\le\frac{2|z|^6B_N^{3/2}}{3\cdot12^{3/2}}.
\tag{UC34}
\]

The relative error in (UC33) is at most
\(|z|^2\sqrt{B_N}/(3\sqrt3)\). Therefore, when
\(0<|z|^2\sqrt{B_N}\le1\), the denominator \(H_N(z)\) stays above a fixed positive multiple of \(B_Nz^4\). Equations (UC4), (UC33)--(UC34), and \(d_N/B_N\le C_D\) give

\[
\boxed{
|\Xi_N(z)-4|
+\left|\Theta_N(z)-12\,d_N/B_N\right|
\le C|z|^2\sqrt{B_N}.
}
\tag{UC35}
\]

Here \(C\) is independent of \(z,N\) in the displayed region. For every fixed \(Z<\infty\), this is uniform over \(0<|z|\le Z\) along any sequence with \(B_N\to0\). It does not exchange that sequence limit with a logarithmic-time average.

Thus the normalized real-tilt responses agree, to the stated precision, with the complete fourth-curvature quotient in the near-Gaussian regime. The quotient still has to be centered and controlled across scales. The result does not replace it by its smaller two-mark projection.

## 8. Source record and exact remaining obligations

* The complete own-unit fourth-cumulant matrix and absolute-field comparison proof was read. It retains Ding--Song--Sun's scalar entrywise comparison and separately derives the matrix order used in (UC7). Primary input: Jian Ding, Jian Song, and Rongfeng Sun, A New Correlation Inequality for Ising Models with External Fields, arXiv:2107.09243v3, Corollary 1.3, https://arxiv.org/pdf/2107.09243v3 . The present proof explicitly identifies which of its two consequences is used at each step.
* The complete own-unit Lee--Yang coordinate proof was read. The scalar canonical and cumulant statements in (UC9) and (UC16) are its retained positive-source input. The mathematical text of C. M. Newman, Inequalities for Ising models and field theories which obey the Lee--Yang theorem (1975), including the scalar product, cumulant, and moment arguments, was also read in this branch: https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf . The exact scalar power-sum calculation needed here is reproduced in (UC16).
* The Gaussian envelope comparison comes from the companion batch-11 two-pin residual proof, Section 7, equations (AT3)--(AT9), which was independently audited by this branch. Its final source fingerprint at that audit was 5f355f4955e602cdfcbe8b35321d2f2709e0eaead45c182e13920dc3e50cc626. The discrete convolution and its infinite-mixture passage are retained explicitly in Section 3 above.
* Before adopting the sharper density constant, this branch read in full the frozen own-unit work/signed-cumulant-current-response.md and work/review-signed-cumulant-current-response.md. Their finite switching proof, all-label positivity, native free-state passage, exact theta expansion, and differentiated relative error were checked. Section 5, equations (5.3)--(5.7), is the source of (UD4)--(UD6); the essential derivation and its assumptions are retained above. The primary finite-current input is Aizenman--Duminil-Copin, arXiv:1912.07973v4, Sections 3.1--3.2, https://arxiv.org/html/1912.07973v4 . Its four-dimensional theorem is not used.
* The native fourth-flow identity, reflection, positive-field response, and lower time mean (UC26) come from the complete own-unit Gaussian gradient-energy and signed-energy proofs. Their already adopted critical susceptibility and Binder inputs retain their original source credits. This note does not claim to re-audit every earlier primary paper anew.
* The factorial budget is given for all \(m\) with one constant; it is not a fixed-order estimate incorrectly summed over \(m\). The only complex continuation used is through the scalar zero-free disk for \(Y_N\). No matrix complete-monotonicity theorem, higher signed-slot sign, or reciprocal multivariate transform is imported.

The uniform comparison (UC3) and the common positive-density set (UC6) control the full response relative to \(B_N\); they do not provide a lower bound for \(B_N\) itself. The estimate (UC4) is a remainder relative to \(B_N^{3/2}\), not a pointwise comparison with \(d_N\) at scales where \(d_N/B_N\) is arbitrarily small. The fixed pure-power drift integral, the non-Gaussian full-sequence field limit, and the required conformal properties remain open.
