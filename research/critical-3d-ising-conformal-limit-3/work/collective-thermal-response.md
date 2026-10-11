# Collective thermal damping and noisy response length

Written 2026-10-12, from batch baseline \(\texttt{a7b874610e97f2a9086770b6048bb5a3013dbc8c}\). The complete [entry](../ENTRY.md) was reread. This note continues the actual variance-preserving path of [intermediate-compensation.md](intermediate-compensation.md) and the fixed-noise record of [source-visible-response.md](source-visible-response.md).

There is now a bound on the entire observed response curve, rather than only its endpoints. For every fixed admissible horizon \(T\) and every fixed noise standard deviation \(\varepsilon>1\),

\[
\boxed{
\int_0^T\sqrt{I_{N,\varepsilon}(t)}\,dt
\le C_{\varepsilon,T}D_{N,0}.
}
\tag{1}
\]

Here \(X_N\) has variance one along the actual compensated path, \(D_{N,t}=3-E_tX_N^4\), and \(I_{N,\varepsilon}\) is the parameter Fisher information of \(Z_N=X_N+\varepsilon G\). No Gaussian-limit premise is required for (1). On a hypothetical branch \(D_{N,0}\to0\), the full noisy curve has vanishing Fisher length. The restriction \(\varepsilon>1\) is an explicit summability condition of this proof; it is not asserted to be necessary.

A second result concerns the native, unprojected thermal fourth response \(\mathcal C_{N,t}\). For one fixed smooth nonnegative source and every fixed \(T\), uniformly for \(0\le t\le T\),

\[
\boxed{
\mathcal C_{N,t}\ge
\mathcal L_{N,t}
+\left[6\beta_c(1-\rho)-o_N(1)\right]D_{N,t},
\qquad
\rho=\mu_{\beta_c}^{\mathrm f}(\sigma_0\sigma_{e_1}).
}
\tag{2}
\]

The nonnegative \(\mathcal L_{N,t}\) is the previously identified local quadratic edge-response term. The new term in (2) comes from the conditional fourth-deficit contrast. Its smooth-source boundary cost is paid, without dividing by the minimum source weight. There is also a source-sensitive upper bound

\[
\boxed{
\mathcal C_{N,t}
\le C_{f,T}\chi_N
D_{N,t}^{3/4}D_{N,0}^{1/4}.
}
\tag{3}
\]

These estimates do not produce a positive fixed-time deficit. The damping coefficient in (2) has constant size; a critical susceptibility factor or another collective response estimate is still missing. Equation (1) does give a scale-independent inverse criterion: a positive lower bound on this actual noisy curve length would force a positive original deficit.

## Actual normalization

Fix \(0\le f\in C_c^\infty(\mathbb R^3)\), \(f\ne0\), and every sufficiently large real \(N\). In the prescribed original critical free state \(\mu\), set

\[
w_x=f(x/N),\quad S_N=\sum_xw_x\sigma_x,\quad
V_N=\mu S_N^2,\quad a_x=w_x/\sqrt{V_N},\quad
X_N=\sum_xa_x\sigma_x,\quad q_N=\sum_xa_x^2.
\tag{4}
\]

Let \(B_N\) be a fixed-shape containing cube with a positive macroscopic buffer around the source. Write

\[
E_B=\beta_c\sum_{e\in F_B}\sigma_e,\qquad
F_B=\{\{u,v\}:u\sim v,\ \{u,v\}\cap B_N\ne\varnothing\},
\]

\[
dP_{t,\theta}\propto e^{tX_N^2/2-\theta E_B}\,d\mu.
\tag{5}
\]

The previously constructed path \(\theta=\theta_N(t)\) has \(E_tX_N^2=1\), \(\theta'>0\), and all pair interactions remain nonnegative. Its original normalization \(V_N\) does not vary with \(t\). Abbreviate

\[
D_t=-\kappa_{4,t}(X_N)=3-E_tX_N^4=2\delta_t,
\]

\[
\mathcal A_t=\operatorname{Cov}_t(X_N^2,E_B),\qquad
\mathcal C_t=
\left.\frac{d}{dh}\left[-\kappa_{4,P_{t,\theta}}(X_N)\right]
\right|_{\text{couplings }J_e\mapsto J_e+h\beta_c,\ e\in F_B}.
\tag{6}
\]

Thus \(\mathcal C_t\) is a raw fourth-cumulant derivative in the displayed background, before imposing variance compensation. The constraint gives

\[
\theta'(t)\mathcal A_t=1-D_t/2.
\tag{7}
\]

The inherited fourth-clock monotonicity gives \(\mathcal C_t\ge0\). The exact compensated balance is

\[
\boxed{
D_t'=4D_t-\frac12\kappa_{6,t}(X_N)-\theta'(t)\mathcal C_t.
}
\tag{8}
\]

The scalar Lee–Yang product gives \(\kappa_{6,t}\ge0\), and the adopted transfer bound gives

\[
D_t\le\sqrt3(1+t)^4D_0.
\tag{9}
\]

Every fixed \(T\) is eventually admissible on all real scales. All finite-\(N\) identities below apply on any interval on which this path exists.

## All-order variation on the actual path

The input here is the already proved [ordered Wick-increment theorem](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md), equation (3) and its positive recursion (11), read in full for this batch. It states that each raw even Gaussian pairing remainder is nonnegative and increases under ordered ferromagnetic pair couplings, including repeated labels. This is an inherited theorem about Wick remainders, not a monotonicity claim for higher Ursell functions.

Let

\[
\gamma_m=(2m-1)!!,\qquad
\mathsf W_m(J)=
\gamma_m[E_JX_N^2]^m-E_JX_N^{2m},\qquad m\ge1.
\tag{10}
\]

After contracting all labeled positions against \(a_x\ge0\), the inherited theorem gives \(\mathsf W_m\ge0\) and \(\partial_{J_e}\mathsf W_m\ge0\). Along the compensated path write \(W_m(t)=\gamma_m-E_tX_N^{2m}\), so \(W_1=0\), \(W_2=D_t\).

Let \(\mathcal C_m(t)\ge0\) be the native heating derivative of \(\mathsf W_m\) in direction \(E_B\). Its pure quadratic-heating derivative, evaluated at variance one, is exactly

\[
\mathcal H_m(t)
=\frac12\left[
W_{m+1}(t)-W_m(t)-m\gamma_mD_t
\right]\ge0.
\tag{11}
\]

The identity follows by differentiating the variance and the \(2m\)-th moment under \(e^{hX_N^2/2}\); the Gaussian terms cancel because \(\gamma_{m+1}=(2m+1)\gamma_m\). Its sign follows from the same inherited coupling monotonicity, since a positive quadratic source tilt adds nonnegative pair interactions. Therefore

\[
\boxed{
W_m'(t)=\mathcal H_m(t)-\theta'(t)\mathcal C_m(t),
\qquad
0\le\mathcal H_m(t)\le\tfrac12W_{m+1}(t).
}
\tag{12}
\]

This is a decomposition into positive directional rates on the actual, generally unordered compensated path.

The scalar Lee–Yang product supplies the coefficientwise moment bound

\[
0\le W_m(t)\le b_mD_t,\qquad
b_m=\frac{m(m-1)}6\gamma_m.
\tag{13}
\]

For completeness, write the variance-one product as
\(M(z)=e^{gz^2/2}\prod_j(1+p_jz^2/2)\), with
\(g+\sum_jp_j=1\), \(3\sum_jp_j^2=D\).
Coefficientwise in \(z^2\),

\[
0\le e^{z^2/2}-M(z)
\le\frac{Dz^4}{24}e^{z^2/2}.
\tag{14}
\]

Indeed \(e^u-(1+u)\le \tfrac12u^2e^u\) coefficientwise for \(u\ge0\); telescope the product and sum \(\sum p_j^2\). Comparing the \(z^{2m}\) coefficient proves (13).

Put

\[
K_T=\frac{\sqrt3}{5}\bigl[(1+T)^5-1\bigr],
\qquad \int_0^TD_t\,dt\le K_TD_0.
\tag{15}
\]

Integrating (12) and using nonnegativity gives the actual cooling budget

\[
\int_0^T\theta'\mathcal C_m\,dt
\le
\left[b_m+\tfrac12b_{m+1}K_T\right]D_0.
\tag{16}
\]

The positive variation of \(W_m\) is at most \(\int\mathcal H_m\). Its total variation, equivalently that of the raw moment on this variance-one path, is consequently bounded by

\[
\boxed{
\int_0^T\left|\frac d{dt}E_tX_N^{2m}\right|dt
\le
[b_m+b_{m+1}K_T]D_0.
}
\tag{17}
\]

The coefficient is explicitly

\[
b_m+b_{m+1}K_T
=\frac{m\gamma_m}{6}
\left[(m-1)+(m+1)(2m+1)K_T\right].
\tag{18}
\]

It grows only as \(O_T(m^3\gamma_m)\). Odd moments vanish, and the second moment is exactly constant.

The same directional split applies before source contraction. For the finite positive measure on \(2m\) formal source positions whose weight is \(\prod_i a_{x_i}\) times the corresponding Wick remainder, its total mass is \(W_m(t)\). Its derivative is a positive magnetic measure minus a positive thermal measure. Hence its total \(\ell^1\) variation satisfies the bound in (17) as well. In particular all signed \(2m\)-probe contractions dominated by this fixed positive envelope are controlled simultaneously.

## Entire noisy-curve Fisher length

Let \(G\) be independent standard Gaussian and keep

\[
Z_N=X_N+\varepsilon G,\qquad \varepsilon>1
\tag{19}
\]

fixed throughout. Let \(p_t\) be its density and
\(I_\varepsilon(t)=\int(\partial_tp_t)^2/p_t\).
The denominator is controlled directly, with no asymptotic density substitution. Jensen and \(E_tX_N=0\), \(E_tX_N^2=1\) give

\[
p_t(z)=\phi_{\varepsilon^2}(z)
E_t\exp\left\{\frac{zX_N}{\varepsilon^2}
-\frac{X_N^2}{2\varepsilon^2}\right\}
\ge e^{-1/(2\varepsilon^2)}\phi_{\varepsilon^2}(z).
\tag{20}
\]

At each fixed \(N\), \(X_N\) has finite support as a scalar random variable. The Gaussian translation expansion and its parameter derivative are therefore valid in \(L^2(\phi_{\varepsilon^2}^{-1}\,dz)\):

\[
\partial_tp_t(z)
=\sum_{m\ge2}
\frac{\partial_t E_tX_N^{2m}}{(2m)!}
\phi_{\varepsilon^2}^{(2m)}(z).
\tag{21}
\]

The absent orders zero and two have zero derivatives, and odd orders vanish. To justify the expansion without uniform-in-\(N\) assumptions, first use the entire Hermite translation series for one fixed value of \(X_N\), then sum its finitely many values. Each translation has finite weighted norm
\(\int\phi_{\varepsilon^2}(z-x)^2/\phi_{\varepsilon^2}(z)\,dz=e^{x^2/\varepsilon^2}\).

Gaussian derivative orthogonality gives

\[
\left\|\phi_{\varepsilon^2}^{(k)}
\right\|_{L^2(\phi_{\varepsilon^2}^{-1})}
=\varepsilon^{-k}\sqrt{k!}.
\]

Together with (20), the triangle inequality yields

\[
\sqrt{I_\varepsilon(t)}
\le e^{1/(4\varepsilon^2)}
\sum_{m\ge2}
\frac{\varepsilon^{-2m}}{\sqrt{(2m)!}}
\left|\partial_tE_tX_N^{2m}\right|.
\tag{22}
\]

Integrate and apply (17). Since
\(\gamma_m/\sqrt{(2m)!}
=2^{-m}\sqrt{\binom{2m}{m}}\le1\),
the explicit constant

\[
\boxed{
C_{\varepsilon,T}
=e^{1/(4\varepsilon^2)}
\sum_{m\ge2}
\frac{\varepsilon^{-2m}}{\sqrt{(2m)!}}
[b_m+b_{m+1}K_T]
<\infty
}
\tag{23}
\]

proves (1). The summand is bounded by a constant times \(m^3\varepsilon^{-2m}\); this is where \(\varepsilon>1\) enters. Tonelli and this summable integrated bound justify the all-order passage. No time derivative of a scalar Gaussian or Edgeworth approximation is taken.

In the notation of the preceding source-visible note, the exact observed score is

\[
u_t(z)=\frac12E_t[X_N^2-1\mid Z_N=z]
-\theta'(t)\bigl(E_t[E_B\mid Z_N=z]-E_tE_B\bigr).
\tag{24}
\]

Thus the theorem states the following direct control of the requested collective thermal residual:

\[
\boxed{
\int_0^T
\left\|
\theta'(t)\bigl(E_t[E_B\mid Z_N]-E_tE_B\bigr)
-\tfrac12E_t[X_N^2-1\mid Z_N]
\right\|_{L^2(P_t^{Z_N})}\,dt
\le C_{\varepsilon,T}D_{N,0}.
}
\tag{25}
\]

The total-variation length of the density curve and the \(L^2\) length of its square-root density are each at most half the right side. This is stronger than endpoint entropy closeness and rules out a finite noisy Fisher length hidden in rapid small endpoint oscillations. It still does not bound the instantaneous Fisher information or its time integral.

For \(0<\varepsilon\le1\), (17) remains valid but the series (23) is not summable by these estimates. The preceding note's fixed-noise endpoint results remain available in that range; an all-noise curve-length theorem is not claimed.

## Positive-source fourth-root comparison

The native damping and upper bounds require a source comparison that also pays weights near zero. Define the symmetric four-linear form

\[
Q_t(A,B,C,D)=-\kappa_{4,t}(A,B,C,D)
\]

for positive spin sources, and
\(\mathcal Q_t(A)=Q_t(A,A,A,A)^{1/4}\).
The inherited DSS fourth matrix is positive semidefinite in either pair of slots when the remaining two sources have nonnegative weights. It implies

\[
\boxed{
Q_t(A,B,C,D)
\le\mathcal Q_t(A)\mathcal Q_t(B)
\mathcal Q_t(C)\mathcal Q_t(D),\qquad
\mathcal Q_t(A+B)\le\mathcal Q_t(A)+\mathcal Q_t(B).
}
\tag{26}
\]

Here is the needed iteration. Put \(R=Q(A,A,B,B)\), \(U=Q(A,A,A,B)\), \(W=Q(A,B,B,B)\), \(K_A=Q(A^4)\), \(K_B=Q(B^4)\). The three fixed-pair Cauchy–Schwarz inequalities give
\(R^2\le UW\), \(U^2\le K_AR\), \(W^2\le K_BR\).
If \(R>0\), they yield \(R\le\sqrt{K_AK_B}\); the zero case is immediate. Applying fixed-pair Cauchy–Schwarz twice more proves the four-source inequality in (26). Expanding the fourth power proves its triangle inequality. This is a deduction from the actual fourth matrix, not an assumption about a generic positive quartic form.

Write

\[
F_{t,u}=E_t[X_N\sigma_u],\qquad
H_{t,u}=-\kappa_{4,t}(X_N,X_N,X_N,\sigma_u).
\tag{27}
\]

Both are nonnegative, and \(\sum_ua_uH_{t,u}=D_t\). GKS and Lebowitz give directly on the actual path

\[
\frac d{dt}F_{t,u}
=F_{t,u}-\frac12H_{t,u}
-\theta'\operatorname{Cov}_t(X_N\sigma_u,E_B)
\le F_{t,u}.
\]

Consequently

\[
F_{t,u}\le e^tF_{0,u}
\quad\text{for every site and }0\le t\le T.
\tag{28}
\]

## A paid collective conditional contrast

Fix a native edge \(e=uv\) in the current ferromagnetic background. Put

\[
g_e=E_t(\sigma_u\sigma_v),\qquad
A_e=\operatorname{Cov}_t(X_N^2,\sigma_u\sigma_v),\qquad
C_e=\partial_{J_e}[-\kappa_{4,t}(X_N)].
\]

Let \(K_\pm\) be the raw fourth deficits of the normalized conditional laws given \(\sigma_u\sigma_v=\pm1\). The inherited [bond-conditioning identity](cyclic-response.md#finite-conditioning-theorem) is

\[
C_e=\frac{6g_e}{1-g_e^2}A_e^2
+\frac{1-g_e^2}{2}(K_+-K_-).
\tag{29}
\]

Set

\[
h_{uv}=(a_u+a_v)
\left[1-\left(\frac{|a_u-a_v|}{a_u+a_v}\right)^4\right],
\tag{30}
\]

with value zero when \(a_u+a_v=0\). The conditional contrast has the stronger lower bound

\[
\boxed{
K_+-K_-\ge h_{uv}H_u^+,\qquad
H_u^+=
\frac{H_{t,u}+H_{t,v}}{1+g_e}
+\frac{3A_e(F_{t,u}+F_{t,v})}{(1+g_e)^2}.
}
\tag{31}
\]

The second equality is exact. In the aligned conditional law,
\(E(X_N\sigma_u\mid+)
=(F_{t,u}+F_{t,v})/(1+g_e)\)
and \(E(X_N^2\mid+)=1+A_e/(1+g_e)\); insert these into its third-source, one-spin fourth cumulant.

For the first inequality, fuse \(u,v\) in the plus conditional graph and retain all other source coefficients. Let \(P(z)\) be its raw fourth deficit when the fused coefficient is \(z\). All coefficients of this polynomial of degree at most four are nonnegative, by the fourth tensor inequality. The normalized signed clock comparison used in the preceding bond-conditioning proof gives

\[
K_+=P(a_u+a_v),\qquad |K_-|\le P(|a_u-a_v|).
\]

For \(0\le r\le1\) and \(1\le j\le4\),
\((1-r^j)/j\ge(1-r^4)/4\).
Apply this coefficientwise to the polynomial difference, and use
\(P'(a_u+a_v)=4H_u^+\).
This proves (31), including zero source coefficients and repeated source labels.

Dropping only the explicitly positive second term in \(H_u^+\), equations (29)–(31) imply

\[
C_e\ge
\frac{6g_e}{1-g_e^2}A_e^2
+\frac{1-g_e}{2}h_{uv}(H_{t,u}+H_{t,v}).
\tag{32}
\]

It remains to sum the second term without losing the smooth boundary of \(f\).

Let

\[
\mathcal L_t=\beta_c\sum_{e\in F_B}
\frac{6g_e}{1-g_e^2}A_e^2,\qquad
m_N(T)=\inf_{\substack{0\le t\le T\\e\in F_B}}(1-g_e).
\]

Since \(h_{uv}\ge a_u+a_v-|a_u-a_v|\), and every positive-source vertex has all six incident native edges in \(F_B\),

\[
\sum_{e\in F_B}h_{uv}(H_{t,u}+H_{t,v})
\ge12D_t-2Q_t(X_N,X_N,X_N,Y_N),
\]

\[
Y_N=\sum_ub_{N,u}\sigma_u,\qquad
b_{N,u}=\sum_{v\sim u}|a_u-a_v|.
\tag{33}
\]

Indeed replacing \(\sum_e(a_u+a_v)(H_u+H_v)\) by \(12\sum_ua_uH_u\) costs at most \(\sum_e|a_u-a_v|(H_u+H_v)\); the subtraction in the lower bound for \(h\) costs the same amount. Zero-weight exterior vertices are included in \(Y_N\), so no boundary term is discarded.

The derivative weights satisfy
\(0\le b_{N,u}\le C_f/(N\sqrt{V_N})\)
on a fixed containing cube. The original susceptibility estimate \(V_N\asymp_f N^3\chi_N\) gives
\(\operatorname{Var}_0(Y_N)\le C_fN^{-2}\).
On the actual path,

\[
\frac d{dt}\operatorname{Var}_t(Y_N)
=\tfrac12\kappa_{4,t}(Y_N,Y_N,X_N,X_N)
+\operatorname{Cov}_t(Y_N,X_N)^2
-\theta'\operatorname{Cov}_t(Y_N^2,E_B)
\le\operatorname{Var}_t(Y_N).
\tag{34}
\]

Therefore \(\operatorname{Var}_t(Y_N)\le C_{f,T}N^{-2}\). Since
\(-\kappa_4(Y_N)\le2\operatorname{Var}(Y_N)^2\),
equation (26) yields

\[
Q_t(X_N,X_N,X_N,Y_N)
\le C_{f,T}N^{-1}D_t^{3/4}.
\tag{35}
\]

The elementary contact bound \(D_t\ge2/n_N\), with
\(n_N=|\{x:a_x>0\}|\le C_fN^3\),
turns this into a relative error \(O_{f,T}(N^{-1/4})D_t\). Summing (32) now proves

\[
\boxed{
\mathcal C_t\ge\mathcal L_t+
\left[6\beta_cm_N(T)-C_{f,T}N^{-1/4}\right]D_t.
}
\tag{36}
\]

The preceding buffered local-return theorem gives
\(g_{e,t}\to\rho\) uniformly in \(e\in F_B\) and \(0\le t\le T\):
\(\theta_N(T)\to0\), \(Tq_N\to0\), and critical uniqueness identify every translated local limit. Hence \(m_N(T)\to1-\rho>0\), proving (2).

Combining (8) and (36), with
\(c_N(T)=6\beta_cm_N(T)-C_{f,T}N^{-1/4}>0\)
for large \(N\), gives the genuine pointwise damping bound

\[
D_t'\le[4-c_N(T)\theta'(t)]D_t
-\tfrac12\kappa_{6,t}-\theta'(t)\mathcal L_t,
\]

\[
D_t\le D_0\exp\{4t-c_N(T)\theta_N(t)\}.
\tag{37}
\]

The original variance constraint is retained in both formulas.

## Source-sensitive thermal upper bound

The narrow mixed-sixth sign
\(\kappa_6(Y_1,\ldots,Y_6)\ge0\)
for positive sources is an inherited input with an explicit three-replica proof, including repeated labels, in [fixed-matching-sixth-ursell-and-initial-fourth-budget.md, Section 2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-matching-sixth-ursell-and-initial-fourth-budget.md). Its local-trace proof was read. It is distinct from higher-cumulant coupling monotonicity.

The exact product-cumulant identity gives

\[
C_e=
4(F_{t,v}H_{t,u}+F_{t,u}H_{t,v})
-\kappa_{6,t}(X_N,X_N,X_N,X_N,\sigma_u,\sigma_v).
\]

Thus

\[
\mathcal C_t\le4\beta_cQ_t(X_N,X_N,X_N,\mathsf Y_t),
\quad
\mathsf Y_t=\sum_ub_{t,u}\sigma_u,\quad
b_{t,u}=\sum_{v:\,uv\in F_B}F_{t,v}.
\tag{38}
\]

The following paid translation argument avoids a lower bound on \(f\). For an integer translation \(z\), let \(X_{N,z}\) be the translated source with its unchanged coefficients and normalization. Its initial variance is one, and its initial fourth deficit is \(D_0\). Equation (34), with \(Y_N\) replaced by \(X_{N,z}\), gives
\(\operatorname{Var}_t(X_{N,z})\le e^t\), uniformly in \(z\).
Mixed-sixth positivity, fourth-clock cooling monotonicity and (26) give

\[
\frac d{dt}\mathcal Q_t(X_{N,z})
\le
\operatorname{Cov}_t(X_{N,z},X_N)\mathcal Q_t(X_N)
\le e^{t/2}D_t^{1/4}.
\tag{39}
\]

This follows by differentiating its raw fourth deficit first; the magnetic derivative is at most
\(4\operatorname{Cov}(X_{N,z},X_N)
Q_t(X_{N,z},X_{N,z},X_{N,z},X_N)\).
Division by its fourth-root derivative factor gives (39); zero deficits are handled by continuity. Consequently (9) yields

\[
\sup_{z,\ t\le T}\mathcal Q_t(X_{N,z})
\le C_TD_0^{1/4}.
\tag{40}
\]

By (28), \(b_{t,u}\) is bounded by \(C_T(k_N*a)_u\), where \(k_N\ge0\) is a truncated sum of the six translated original critical two-point functions, on a radius \(C_fN\). Its total mass is at most \(C_f\chi_N\). Every displacement needed for \(u\in B_N\) and its shell is retained; outside that set \(b_{t,u}=0\).

The source order, (26), and (40) therefore give

\[
\mathcal Q_t(\mathsf Y_t)
\le C_T\sum_zk_N(z)\mathcal Q_t(X_{N,z})
\le C_{f,T}\chi_ND_0^{1/4}.
\tag{41}
\]

Insert (41) into (38) to obtain (3). At \(t=0\) it specializes to
\(\mathcal C_{N,0}\le C_f\chi_ND_{N,0}\).
The translated sources are only comparison observables in the same actual law; the compensated source and its normalization have not been replaced.

For comparison with the new [native Gram response bound](gram-response.md#native-critical-consequence), when \(D_0\) is sufficiently small,

\[
\mathcal A_{N,0}\ge
c_f\frac{\chi_N}{N^2}D_{N,0}^{-2/3},
\qquad
\frac{\mathcal C_{N,0}}{\mathcal A_{N,0}}
\le C_fN^2D_{N,0}^{5/3}.
\tag{42}
\]

The elementary GKS bound also gives \(\mathcal C/\mathcal A\le6\) at variance one. Neither upper bound has a positive source-scale lower counterpart. Extending the Gram lower response uniformly along the compensated path requires control of its evolving source-potential geometry; original translation invariance alone cannot supply that extension.

## Remaining collective question

In the thermal coordinate the exact target response remains

\[
\Gamma_\theta=\frac{dD}{d\theta}
=\frac{4D-\kappa_6/2}{\theta'}-\mathcal C.
\tag{43}
\]

Equation (36) supplies a positive collective part of \(\mathcal C\), and (3) controls its source-weighted upper scale. They do not determine the cancellation in (43). The constant damping in (37) produces only a finite factor \(e^{-c\theta}\); it does not provide a positive original fourth deficit.

Equation (25) gives an actual time-integrated answer after fixed noise and subtraction of the quadratic source response, for \(\varepsilon>1\). It uses the inherited all-order Wick comparison with its correct normalized coupling scope, and pays the observed-density denominator through (20). The all-order monotonicity, the scalar Lee–Yang moment bound, and the fourth-root matrix input are credited premises; the compensated variation budget, noisy Fisher-length consequence, and paid conditional-contrast damping are the new deductions here.

No microscopic Fisher lower bound has been substituted for an observed one. A positive fixed-time \(D_{N,t}\), a positive lower bound on the residual curve length, or an all-noise version of (1) remains unproved. The original non-Gaussian conformal-limit target remains unresolved.
