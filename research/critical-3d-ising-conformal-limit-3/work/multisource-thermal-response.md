# Multiple-source thermal response and covariance transport

Written 2026-10-12 from baseline `acdbeaf7fed6c1c56c7403f4dca16d99636e67d0`. The complete [entry](../ENTRY.md) was reread. This note extends the actual compensated path in [collective-thermal-response.md](collective-thermal-response.md) to a finite vector of positive probes.

Two conclusions distinguish a measurable native response from a response that would certify non-Gaussianity.

* For one fixed smooth source consisting of two distant reflected lobes, at every sufficiently large real scale either its original fourth deficit exceeds a fixed positive constant, or its noisy two-lobe record has a fixed positive Fisher length by time one. This uses the original three-dimensional critical model, with its actual native cooling.
* For every fixed finite family of positive probes dominated by the compensated source, the Fisher length after transport to constant covariance is at most a constant times the original deficit, at sufficiently large fixed noise. The same estimate holds for the density derivative after subtracting the moving Gaussian with the same covariance.

The first lower bound detects a change in covariance. It therefore does not establish the second, covariance-transported lower bound needed to force a positive original deficit.

## Actual path and probe

Use the prescribed critical free state \(\mu\) on \(\mathbb Z^3\). Fix \(0\le f\in C_c^\infty(\mathbb R^3)\), \(f\ne0\), and, for every sufficiently large real \(N\), put

\[
w_x=f(x/N),\qquad
V_N=\mu\left(\sum_xw_x\sigma_x\right)^2,\qquad
a_x=w_x/\sqrt{V_N},\qquad
X=\sum_xa_x\sigma_x.
\tag{1}
\]

Let \(B_N\) be a containing cube with a fixed macroscopic buffer, and set

\[
E_B=\beta_c\sum_{\{u,v\}:\,u\sim v,\ \{u,v\}\cap B_N\ne\varnothing}
\sigma_u\sigma_v,
\qquad
dP_t=\frac{e^{tX^2/2-\theta_N(t)E_B}}{Z_N(t)}\,d\mu.
\tag{2}
\]

The previously constructed increasing compensation satisfies

\[
E_tX^2=1,\qquad
D_t=3-E_tX^4\ge0,\qquad
\theta_N'(t)\operatorname{Cov}_t(X^2,E_B)=1-D_t/2.
\tag{3}
\]

All pair interactions remain nonnegative. Every fixed horizon \(T\) is admissible for all sufficiently large real \(N\). The original normalization in (1) stays fixed. The inherited transfer is

\[
D_t\le\sqrt3(1+t)^4D_0,
\qquad
\int_0^T D_t\,dt\le K_TD_0,
\quad
K_T=\frac{\sqrt3}{5}[(1+T)^5-1].
\tag{4}
\]

For a finite record take fixed nonnegative coefficients

\[
Y_i=\sum_x b_{i,x}\sigma_x,
\qquad 0\le b_{i,x}\le K_i a_x,
\qquad i=1,\ldots,d,
\qquad \ell^2=\sum_{i=1}^dK_i^2.
\tag{5}
\]

The coefficients may depend on \(N\), but the constants \(d,K_i\) do not. Write

\[
\Gamma_t=E_t[YY^{\mathsf T}],\qquad
Z_t=Y+\varepsilon G_d,
\qquad A_t=\Gamma_t+\varepsilon^2I_d,
\tag{6}
\]

where \(G_d\) is independent standard Gaussian. Denote the density of \(Z_t\) by \(p_t\), the centered Gaussian density of covariance \(A_t\) by \(g_t\), and the raw vector Fisher information by

\[
I_{\mathrm{vec},\varepsilon}(t)
=\int_{\mathbb R^d}\frac{(\partial_t p_t)^2}{p_t}\,dz.
\tag{7}
\]

## Reflected source with a paid initial separation

Choose a nonzero nonnegative even smooth bump \(g\) supported in a fixed cube, with a smaller positive plateau. For one large fixed separation \(L\), put

\[
f_1(x)=g(x-Le_1/2),\qquad
f_2(x)=g(x+Le_1/2),\qquad f=f_1+f_2.
\tag{8}
\]

The supports are disjoint. Take \(B_N\) centered at the origin and invariant under the lattice reflection \(x\mapsto-x\). Define

\[
S_i=\sum_xf_i(x/N)\sigma_x,\qquad
Y_i=S_i/\sqrt{V_N},\qquad
X=Y_1+Y_2,\qquad Y_-=Y_1-Y_2.
\tag{9}
\]

Reflection exchanges \(Y_1,Y_2\), and preserves every law in (2), for every real \(N\). In particular \(E_tXY_-=0\). The record in (9) satisfies (5) with \(d=2\), \(K_1=K_2=1\), and \(\ell=\sqrt2\).

The original reflected lobes can be made uniformly weakly correlated. More precisely, there is a constant \(C_g\), independent of sufficiently large \(L\), such that

\[
c_N:=\frac{\mu(S_1S_2)}{\mu S_1^2}
\le\frac{C_g}{L}
\tag{10}
\]

for all sufficiently large real \(N\). Here \(\mu S_1^2=\mu S_2^2\) exactly.

To pay (10), use the already adopted susceptibility comparison and the MMS comparison, stated in [Aizenman–Duminil-Copin, Proposition 5.1 and Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.SS1):

\[
\chi_R\le C(R/r)^2\chi_r\quad(R\ge r\ge1),
\qquad
G(y)\ge G(z)\quad\text{if }|z|_\infty\ge3|y|_\infty,
\tag{11}
\]

where \(G(z)=\mu(\sigma_0\sigma_z)\) and \(\chi_r=\sum_{|z|_\infty\le r}G(z)\). These statements apply in dimension three; the cited paper's four-dimensional main theorem is not being applied. Average the second inequality over \(|y|_\infty\le\lfloor|z|_\infty/3\rfloor\), then apply the first. For \(|z|_\infty\ge6N\), this gives

\[
G(z)\le C\frac{\chi_{\lfloor|z|_\infty/3\rfloor}}{|z|_\infty^3}
\le C\frac{\chi_N}{N^2|z|_\infty}.
\tag{12}
\]

Every cross-lobe displacement has size comparable to \(LN\), while the total weight of either lobe is \(O_g(N^3)\). Thus \(\mu(S_1S_2)\le C_gN^3\chi_N/L\). Restricting both points to a positive plateau and using (11) at a fixed ratio gives \(\mu S_1^2\ge c_gN^3\chi_N\), uniformly over the translated lattice sampling of that plateau. This proves (10).

Choose \(L\) once so that \(c_N\le1/7\) eventually. Equations (9)–(10) then give the explicit initial odd-mode variance

\[
v_-(0):=E_0Y_-^2
=\frac{1-c_N}{1+c_N}\ge\frac34.
\tag{13}
\]

No exponent, regular-scale subsequence, or translation of the mesh has been assumed.

## Exact loss of the odd-mode variance

Freeze an admissible time \(t\). Let \(Q_t=P_{0,\theta_N(t)}\) be its cooled-only base, and put

\[
b_t=E_{Q_t}X^2.
\tag{14}
\]

Reflection still exchanges the lobes. Since their covariance is nonnegative in the zero-field ferromagnet \(Q_t\),

\[
E_{Q_t}Y_-^2\le E_{Q_t}(Y_1+Y_2)^2=b_t.
\tag{15}
\]

Restore the actual endpoint by running \(Q_t\) under the pure quadratic tilt \(e^{sX^2/2}\), \(0\le s\le t\). Reflection gives \(E_sXY_-=0\) all along this restoration. The fourth-cumulant identity gives

\[
\frac d{ds}E_sY_-^2
=\frac12\operatorname{Cov}_s(Y_-^2,X^2)
=\frac12\kappa_{4,s}(Y_-,Y_-,X,X)\le0.
\tag{16}
\]

The final sign uses the inherited [DSS fourth matrix](native-scale-comparison.md), contracted in its fixed pair against the nonnegative coefficients of \(X\). The other two slots may have the signed coefficients of \(Y_-\). This does not require a sign for \(\kappa_4(Y_-)\). Combining (15)–(16) proves the exact native inequality

\[
\boxed{v_-(t):=E_tY_-^2\le b_t.}
\tag{17}
\]

The scalar frozen-base identity from [intermediate-compensation.md, equations (6)–(7)](intermediate-compensation.md#scalar-amplification-with-a-moving-cooled-base) says

\[
D_t<12/25
\quad\Longrightarrow\quad
\frac1{1+t}\le b_t
\le\frac1{1+t(1-D_t/2)}.
\tag{18}
\]

It follows by integrating the reciprocal variance under the restored tilt, with the inherited scalar deficit comparison. In particular, along any \(D_0\to0\) sequence, (4) and (18) give \(b_t\to1/(1+t)\) at every fixed time. This conclusion concerns the growing source variance; local return of fixed spin marginals is not being substituted for it.

There is a completely finite-scale version. Let

\[
d_*:=\frac1{128\sqrt3}.
\tag{19}
\]

At time one, \(D_0\le d_*\) implies \(D_1\le1/8\) by (4). Therefore

\[
v_-(1)\le b_1\le\frac{16}{31}<\frac58,
\qquad
v_-(0)-v_-(1)\ge\frac18.
\tag{20}
\]

Only the weaker final gap is retained for a simple constant.

## Raw noisy Fisher lower bound

For the two-lobe record, consider the fixed observed statistic

\[
W=Z_1-Z_2=Y_-+\sqrt2\varepsilon G.
\tag{21}
\]

The source coefficient of \(Y_-\) has absolute value bounded by that of \(X\). Every even spin-product moment is nonnegative. Termwise expansion, followed by the scalar variance-one moment bound, therefore gives

\[
E_tY_-^2\le E_tX^2=1,
\qquad
E_tY_-^4\le E_tX^4\le3.
\tag{22}
\]

It is unnecessary to assert a positive-source Lee–Yang theorem for the signed variable \(Y_-\). Gaussian independence in (21) gives

\[
\operatorname{Var}_t(W^2)\le E_tW^4
\le3+12\varepsilon^2+12\varepsilon^4
=3(1+2\varepsilon^2)^2.
\tag{23}
\]

Differentiating the expectation of this one fixed statistic and applying score Cauchy–Schwarz yields

\[
|v_-'(t)|
\le\sqrt{\operatorname{Var}_t(W^2)}
\sqrt{I_{\mathrm{vec},\varepsilon}(t)}.
\tag{24}
\]

Thus, for every fixed \(\varepsilon>0\), every sufficiently large real \(N\) satisfies the native dichotomy

\[
\boxed{
D_{N,0}>d_*
\quad\text{or}\quad
\int_0^1\sqrt{I_{\mathrm{vec},\varepsilon}(t)}\,dt
\ge\frac1{8\sqrt3(1+2\varepsilon^2)}.
}
\tag{25}
\]

The second alternative follows whenever \(D_{N,0}\le d_*\). The record, source, cooling region, time, and noise in (25) are fixed independently of \(N\).

More generally, (10) permits any fixed \(T>0\): choose \(L\) so that \((1-C_g/L)/(1+C_g/L)>1/(1+T)\), and combine (17)–(18) with (23)–(24). This gives a positive raw length on every vanishing-deficit branch. Time one makes the constants in (25) explicit.

## Wick remainder budget for the whole record

For \(2m\) spin labels define the Gaussian pairing remainder

\[
\mathcal R_{2m,t}(x_1,\ldots,x_{2m})
=\sum_{\pi\text{ pairing}}\prod_{\{i,j\}\in\pi}
E_t(\sigma_{x_i}\sigma_{x_j})
-E_t\prod_{i=1}^{2m}\sigma_{x_i}.
\tag{26}
\]

The inherited [ordered Wick-increment theorem](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) makes this remainder nonnegative and nondecreasing under each ferromagnetic pair coupling, including repeated labels. The actual path is not coupling-ordered, but its derivative is the difference of a positive magnetic rate and a positive native-cooling rate.

The preceding [collective response note, equations (10)–(18)](collective-thermal-response.md#all-order-variation-on-the-actual-path) already paid the total variation of the complete tensor with weight \(a_{x_1}\cdots a_{x_{2m}}\). In its notation,

\[
\gamma_m=(2m-1)!!,\qquad
b_m=\frac{m(m-1)}6\gamma_m,
\qquad
B_{m,T}=b_m+b_{m+1}K_T,
\tag{27}
\]

and the bound is \(B_{m,T}D_0\). Its static mass is at most \(b_mD_t\). This uses monotonicity of raw Wick remainders, not monotonicity of arbitrary higher Ursell functions.

For a multiindex \(\alpha\in\mathbb N^d\), let \(M_\alpha(\Gamma)\) denote the corresponding centered Gaussian moment of covariance \(\Gamma\), and set

\[
R_\alpha(t)=M_\alpha(\Gamma_t)-E_tY^\alpha.
\tag{28}
\]

When \(|\alpha|=2m\), contraction of (26) against (5) gives

\[
0\le R_\alpha(t)\le K^\alpha b_mD_t,
\qquad
\int_0^T|R_\alpha'(t)|\,dt
\le K^\alpha B_{m,T}D_0,
\quad K^\alpha=\prod_iK_i^{\alpha_i}.
\tag{29}
\]

Both degree zero and degree two remainders vanish, and odd moments vanish by spin-flip symmetry. The Gaussian covariance in (28) is allowed to move: the derivative estimate controls the remainder after that Gaussian part is subtracted.

## Density derivative after Gaussian subtraction

Let \(\phi_\varepsilon\) denote the density of \(N(0,\varepsilon^2I_d)\). Jensen's inequality and \(E_t|Y|^2=\operatorname{Tr}\Gamma_t\le\ell^2\) give the actual-density lower bound

\[
p_t(z)\ge e^{-\ell^2/(2\varepsilon^2)}\phi_\varepsilon(z).
\tag{30}
\]

For \(r_t=p_t-g_t\), the multivariate Gaussian translation expansion is

\[
r_t(z)=-\sum_{m\ge2}\sum_{|\alpha|=2m}
\frac{R_\alpha(t)}{\alpha!}\,
\partial^\alpha\phi_\varepsilon(z).
\tag{31}
\]

The sign of translation is positive in even total degree. Gaussian derivative orthogonality gives

\[
\|\partial^\alpha\phi_\varepsilon\|_{L^2(\phi_\varepsilon^{-1})}
=\varepsilon^{-|\alpha|}\sqrt{\alpha!}.
\tag{32}
\]

There are \(n_{m,d}=\binom{2m+d-1}{d-1}\) multiindices of total degree \(2m\). Cauchy–Schwarz and the multinomial identity imply

\[
\sum_{|\alpha|=2m}\frac{K^\alpha}{\sqrt{\alpha!}}
\le\sqrt{n_{m,d}}\frac{\ell^{2m}}{\sqrt{(2m)!}}.
\tag{33}
\]

Equations (29)–(33), integrated in time, prove

\[
\boxed{
\int_0^T
\left[\int\frac{(\partial_tp_t-\partial_tg_t)^2}{p_t}\,dz\right]^{1/2}dt
\le C_{\varepsilon,K,d,T}D_0,
\qquad \varepsilon>\ell.
}
\tag{34}
\]

An explicit admissible constant is

\[
C_{\varepsilon,K,d,T}
=e^{\ell^2/(4\varepsilon^2)}
\sum_{m\ge2}
\frac{B_{m,T}\sqrt{n_{m,d}}}{\sqrt{(2m)!}}
\left(\frac{\ell}{\varepsilon}\right)^{2m}.
\tag{35}
\]

Indeed \(B_{m,T}=O_T(m^3\gamma_m)\), while \(\gamma_m/\sqrt{(2m)!}\le1\). Thus (35) converges under the displayed strict noise condition. This also justifies the time derivative and series passage in the integrated weighted norm. At each finite \(N\), the Ising record has finite support; the Gaussian translation expansion for \(g_t\) converges in the same norm since \(\|\Gamma_t\|\le\ell^2<\varepsilon^2\). These observations identify the summable series with the actual densities, rather than a formal moment expansion.

The quantity in (34) is a density-derivative residual. It is not obtained by subtracting two scores measured under different laws. The next section gives an actual Fisher-length formulation.

## Covariance transport and its actual Fisher length

First, the moving covariance has uniformly bounded speed without an estimate on \(\theta_N'\). GKS and the coefficient domination (5) give

\[
0\le\frac12\operatorname{Cov}_t(Y_iY_j,X^2)
\le K_iK_j(1-D_t/2),
\]

\[
0\le\theta_N'\operatorname{Cov}_t(Y_iY_j,E_B)
\le K_iK_j(1-D_t/2).
\tag{36}
\]

Their difference is \(\Gamma_{ij}'\). Consequently

\[
|\Gamma_{ij}'|\le K_iK_j,
\qquad
\|\Gamma_t'\|_{\mathrm{op}}\le\ell^2,
\qquad
\varepsilon^2I\preceq A_t\preceq(\varepsilon^2+\ell^2)I.
\tag{37}
\]

Define a deterministic differentiable matrix transport by

\[
H_t=\tfrac12\Gamma_t'A_t^{-1},
\qquad S_t'=H_tS_t,
\qquad S_0=A_0^{1/2}.
\tag{38}
\]

Then \(S_tS_t^{\mathsf T}=A_t\), since both sides solve the same matrix differential equation and agree initially. The transported record and its density are

\[
\widetilde Z_t=S_t^{-1}Z_t,
\qquad
q_t(w)=\det(S_t)\,p_t(S_tw).
\tag{39}
\]

The determinant is positive by the initial condition and the linear flow. This record has covariance \(I_d\) exactly. The transport may include a rotation; it is explicitly fixed by (38), so no time-dependent coordinate choice is hidden in its Fisher information.

The Gaussian density satisfies

\[
\partial_tg_t+\operatorname{div}_z(H_tz\,g_t)=0,
\tag{40}
\]

because \(A_t'=H_tA_t+A_tH_t^{\mathsf T}\). Thus differentiating (39) gives

\[
\partial_tq_t(w)
=\det(S_t)\left[
\partial_tr_t+\operatorname{div}_z(H_tz\,r_t)
\right](S_tw).
\tag{41}
\]

In particular, a change of variables shows

\[
\sqrt{I_{\mathrm{tr},\varepsilon}(t)}
:=\left[\int\frac{(\partial_tq_t)^2}{q_t}\,dw\right]^{1/2}
=\left\|\partial_tr_t+\operatorname{div}_z(H_tz\,r_t)\right\|_{L^2(p_t^{-1})}.
\tag{42}
\]

The added spatial term is also paid by (29). The exact Gaussian derivative identity is

\[
\operatorname{div}(Hz\,\partial^\alpha\phi_\varepsilon)
=-\varepsilon^2\sum_{i,j}H_{ij}
\partial^{\alpha+e_i+e_j}\phi_\varepsilon
-\sum_{i,j}H_{ij}\alpha_j
\partial^{\alpha+e_i-e_j}\phi_\varepsilon.
\tag{43}
\]

Terms with \(\alpha_j=0\) in the second sum vanish. The trace term cancels the derivative of \(z\). With \(n=|\alpha|\), factorial comparison in (32) gives

\[
\left\|\operatorname{div}(Hz\,\partial^\alpha\phi_\varepsilon)\right\|_{L^2(\phi_\varepsilon^{-1})}
\le(2n+3)\left(\sum_{i,j}|H_{ij}|\right)
\varepsilon^{-n}\sqrt{\alpha!}.
\tag{44}
\]

For instance the first factorial ratio is at most \(n+2\), and the second, after multiplication by \(\alpha_j\), is at most \(n+1\). By (37)–(38),

\[
\sum_{i,j}|H_{t,ij}|
\le d^{3/2}\|H_t\|_{\mathrm{op}}
\le\frac{d^{3/2}\ell^2}{2\varepsilon^2}.
\tag{45}
\]

Use (30)–(33) with the static part of (29) and (44)–(45). The resulting series differs from (35) only by another polynomial factor in \(m\), so it converges for the same \(\varepsilon>\ell\). Both the original series and its termwise divergence converge in the weighted \(L^2\) space, hence in distributions; the latter limit is therefore the distributional divergence of the former. This justifies the spatial derivative passage without asserting boundedness of the divergence operator. It gives

\[
\|\operatorname{div}(H_tz\,r_t)\|_{L^2(p_t^{-1})}
\le C_{\varepsilon,K,d}D_t.
\tag{46}
\]

Combining (4), (34), and (42)–(46) proves the actual transported-curve theorem

\[
\boxed{
\int_0^T\sqrt{I_{\mathrm{tr},\varepsilon}(t)}\,dt
\le\widetilde C_{\varepsilon,K,d,T}D_0,
\qquad \varepsilon>\ell.
}
\tag{47}
\]

There is no Gaussian-limit premise in (34) or (47). A positive limiting lower bound on this specified transported Fisher length would force a positive original fourth deficit. For the reflected pair, the sufficient fixed-noise condition is simply \(\varepsilon>\sqrt2\).

## What the two bounds establish

Equation (25) gives a nonzero observable response of the actual native compensated deformation, even under the putative \(D_0\to0\) alternative. Equations (34) and (47) show that this observation alone cannot close the scalar non-Gaussianity argument: its covariance motion is not removed by fixing only \(E_tX^2\).

In the reflected example the covariance has fixed even and odd eigendirections. The even direction is the compensated source, while the odd direction loses a definite variance by (20). A centered Gaussian family can have exactly such covariance motion and positive raw Fisher length. The native lower bound is therefore compatible with the entire transported length tending to zero; the latter is in fact forced by (47) on a vanishing-deficit branch.

The inherited ingredients are the actual scalar compensation and deficit transfer, scalar Lee–Yang moment comparison, the ordered Wick-increment theorem, the DSS fourth matrix, and the native MMS/sliding susceptibility comparison. The new deductions are the reflected native dichotomy, the finite-record remainder variation consequence, the moving-Gaussian density-derivative estimate, and its explicit covariance-transported Fisher formulation. The substantive next missing input is a positive lower bound after the transport in (38)–(39), or another collective shape response not exhausted by covariance. No such bound, positive original fourth-deficit limit, pure-power full-mesh normalization, full field convergence, or Möbius covariance is proved here.
