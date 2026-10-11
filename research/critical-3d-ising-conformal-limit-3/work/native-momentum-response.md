# Native momentum response and Coulomb-scale limit

Date: 2026-10-12. The [entry](../ENTRY.md) was reread in full. This note combines the [native inverse-covariance flow](native-scale-comparison.md) with positive transfer, the Fourier axis comparison, and the explicitly adopted radiality of every critical covariance tangent. The conclusion concerns the prescribed critical free nearest-neighbor Ising model itself. No comparison field is introduced.

There exists a constant \(A_c\in[0,\infty)\) such that

\[
\boxed{|x|_2G(x)\longrightarrow A_c
\quad\text{as }|x|_2\to\infty,
\text{ uniformly in the lattice direction}.}
\tag{1}
\]

The zero value is allowed and is not excluded here. Equivalently, the classical covariance normalization has a full limit: for every real Schwartz pair \(f,g\),

\[
\boxed{
N^{-5}\sum_{x,y\in\mathbb Z^3}
G(x-y)f(x/N)g(y/N)
\longrightarrow
A_c\iint\frac{f(u)g(v)}{|u-v|_2}\,du\,dv.
}
\tag{2}
\]

This is a covariance assertion, not a claim of full field-law convergence. If \(A_c=0\), the entire classical covariance limit is zero; the normalization appropriate for a possible anomalous exponent remains undetermined. In particular this theorem does not supply the \(\Delta_\sigma\in(1/2,1)\) required by the [problem](../input/problem.md).

The coefficient is identified by a canonical critical momentum-axis limit. Use the Fourier convention

\[
G_\beta(x)=(2\pi)^{-3}\int_{[-\pi,\pi]^3}
e^{ik\cdot x}g_\beta(k)\,dk\qquad(\beta<\beta_c).
\tag{3}
\]

The full pointwise thermal limit \(g_c(k)=\lim_{\beta\uparrow\beta_c}g_\beta(k)\) exists at every \(k\ne0\). It represents the actual critical Fourier covariance. With \(\lambda=2(1-\cos r)\) and

\[
S_c(\lambda)=g_c(r,0,0),\qquad 0<r\le\pi,
\tag{4}
\]

the function \(S_c\) has a positive Stieltjes extension to every \(\lambda>0\), and

\[
\boxed{
L_c:=\lim_{\lambda\downarrow0}\lambda S_c(\lambda)
\text{ exists in }[0,\infty),
\qquad A_c=\frac{L_c}{4\pi}.
}
\tag{5}
\]

The passage from this axis, a set of measure zero, to (2) is not inferred from pointwise identification of a bulk density on that axis. The proof uses the factor-one Fourier sandwich in all directions and then radiality of covariance tangents. That step is given explicitly below.

## Input and distinction from prior work

The following are inherited inputs rather than new theorems of this note.

* The native thermal inverse flow gives \(\partial_\beta[g_\beta(k)^{-1}+\beta\widehat A(k)]\ge0\), with \(\widehat A(k)=2\sum_{j=1}^3\cos k_j\). Its fourth-matrix premise and exact response are recorded in [native-scale-comparison.md](native-scale-comparison.md#translation-invariant-inverse-flow).
* Positive site and bond transfer gives the subcritical one-coordinate spectral representation. The finite-cylinder construction is retained in [anisotropic contact covariance](../../critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md#positive-transfer-in-the-actual-state); the spin observable has normal support in a single layer, so no shifted-support remainder is needed here.
* The subcritical coordinate momentum monotonicity, infrared bound, and factor-one axis sandwich are [Aizenman–Duminil-Copin, Proposition 5.4 and Corollary 5.5, equation (5.22)](https://arxiv.org/html/1912.07973v4#S5.SS3). The exact corollary was freshly checked for its coefficient and small-momentum domain. These inputs apply in three dimensions; no four-dimensional Gaussian-limit result is used.
* Every susceptibility-normalized covariance tangent is radial, with compactness and mixed-moment control, by the scoped [Euclidean tangent adoption](../../critical-3d-ising-conformal-limit-2/msg/euclidean-tangent-adoption-review.md#adopted-statement). Only its covariance radiality is needed. The native additive covariance gradient and pointwise infrared bound are retained in [two-point regularity](../../critical-3d-ising-conformal-limit/work/two-point-regularity.md).

The earlier [critical density construction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/linear-screening.md#3-the-actual-critical-density-and-its-monotonic-representative) proves an almost-everywhere monotone representative and explicitly does not assert a full pointwise \(\beta\)-limit or prescribe coordinate-plane values. The [hard-plane passage](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/hard-plane-linear-energy-continuity.md) likewise leaves exceptional momentum-plane values unused. The new thermal inverse flow pays this pointwise passage, after which the critical axis residue can be compared with every radial blowdown. The Euclidean adoption fixes its main proof sources at commit `310a201e41443893bdcdaf640c5eebd1eaa7b2d3`; that established scope is retained. No new independent certification of the inherited radiality theorem is performed.

## Canonical critical Fourier value

Fix \(\beta_0\in(0,\beta_c)\). The finite-energy parity argument in the preceding note gives the uniform lower bound

\[
g_\beta(k)\ge c_*:=\tfrac12\operatorname{sech}^2(6\beta_c)>0
\qquad(\beta_0\le\beta<\beta_c).
\tag{6}
\]

The corrected inverse

\[
\Sigma_\beta(k)=g_\beta(k)^{-1}+\beta\widehat A(k)
\tag{7}
\]

is nondecreasing in \(\beta\) at every fixed \(k\), and is bounded above by \(c_*^{-1}+6\beta_c\). Therefore it has a finite limit at every momentum. Subtracting \(\beta\widehat A(k)\) shows that \(g_\beta(k)^{-1}\) also has a limit. The uniform infrared bound is

\[
0<g_\beta(k)\le\frac C{\mathscr E(k)},\qquad
\mathscr E(k)=2\sum_{j=1}^3(1-\cos k_j).
\tag{8}
\]

For \(k\ne0\), it makes the limiting inverse strictly positive. Thus

\[
g_c(k):=\lim_{\beta\uparrow\beta_c}g_\beta(k)
\quad\text{exists for every }k\ne0,
\qquad c_*\le g_c(k)\le C/\mathscr E(k).
\tag{9}
\]

The majorant in (8) is integrable on the three-dimensional torus. Dominated convergence therefore gives \(L^1\) convergence of the subcritical densities and convergence of every Fourier coefficient. Those coefficients are precisely \(G(x)\): finite-free correlations are continuous in \(\beta\) and increase both with \(\beta\) and with the volume, so the two suprema commute. Hence

\[
G(x)=(2\pi)^{-3}\int_{[-\pi,\pi]^3}e^{ik\cdot x}g_c(k)\,dk.
\tag{10}
\]

This identifies the thermal-canonical representative, including its specified values at nonzero coordinate-plane momenta. It does not assert absolute convergence of the critical Fourier series. At \(k=0\), \(g_\beta(0)=\chi(\beta)\to\infty\); assigning \(g_c(0)=\infty\) is harmless for (10).

Coordinate monotonicity and the subcritical axis sandwich pass pointwise through (9). In the small-momentum region \(\|k\|_1\le1\),

\[
\boxed{
g_c(\|k\|_1,0,0)-C_0
\le g_c(k)
\le g_c(\|k\|_\infty,0,0),
}
\tag{11}
\]

where \(C_0\) is uniform because \(\beta\ge\beta_0>0\). Only this region of the primary corollary is used, so every displayed axis argument lies in the first Brillouin zone.

## Critical axis measure

Fix \(\beta<\beta_c\) and a transverse momentum \(p\in[-\pi,\pi]^2\). The normal Fourier coefficients are

\[
c_{\beta,n}(p)=\sum_{z\in\mathbb Z^2}e^{ip\cdot z}G_\beta(n,z).
\tag{12}
\]

These sums converge absolutely below criticality. Apply the inherited positive transfer construction to a finite tangential plane wave, normalized by the square root of its support size, and let that support exhaust the plane. Absolute summability passes every finite Hausdorff difference to the limit. Consequently there is a positive finite measure \(\mu_{\beta,p}\) on \([0,1]\) with

\[
c_{\beta,n}(p)=\int_{[0,1]}r^n\,d\mu_{\beta,p}(r)
\quad(n\ge0).
\tag{13}
\]

Subcritical summability excludes mass at \(r=1\). Summing the normal Fourier series gives

\[
g_\beta(k_1,p)
=\mu_{\beta,p}\{0\}
+\int_{(0,1)}
\frac{1-r^2}{(1-r)^2+r\lambda}\,d\mu_{\beta,p}(r),
\qquad\lambda=2(1-\cos k_1).
\tag{14}
\]

This is a Stieltjes function of \(\lambda\). For the axis \(p=0\), write it as

\[
S_\beta(\lambda)=a_\beta+
\int_{[0,\infty)}\frac{\nu_\beta(dt)}{\lambda+t},
\qquad a_\beta\ge0,
\tag{15}
\]

using \(t=(1-r)^2/r\). The subcritical measure has no mass at \(t=0\), but such mass is allowed in its critical limit.

Normalize the measure at the physical reference value \(\lambda=1\): place mass \(a_\beta\) at infinity and use \((1+t)^{-1}\nu_\beta(dt)\) on \([0,\infty)\). Its total mass is \(S_\beta(1)\), uniformly bounded by (8). Weak compactness on \([0,\infty]\) therefore applies. For each \(\lambda>0\), the kernel \((1+t)/(\lambda+t)\), with value one at infinity, is continuous and bounded on that compactification.

For \(0<\lambda\le4\), the full thermal limit (9) identifies every resulting Stieltjes transform with \(S_c(\lambda)\). Equality on this interval determines the extension and measure uniquely: the Taylor coefficients at \(\lambda=1\) are all moments of the finite reference measure under \(u=(1+t)^{-1}\in[0,1]\), including \(u=0\) for infinity, and polynomial approximation gives moment uniqueness. Thus

\[
\boxed{
S_c(\lambda)=a_c+\int_{[0,\infty)}\frac{\nu_c(dt)}{\lambda+t},
\qquad a_c\ge0,\quad
\int\frac{\nu_c(dt)}{1+t}<\infty.
}
\tag{16}
\]

This construction never sums the critical covariance over a transverse plane. Such a sum need not be finite. It also does not identify an arbitrary almost-everywhere density value with a value on the momentum axis: the axis is fixed by the actual thermal limit before the measure compactification.

For \(\lambda>0\), equation (16) shows that \(\lambda S_c(\lambda)\) is nondecreasing. Its limit at zero is

\[
L_c=\nu_c\{0\}.
\tag{17}
\]

To justify this even when \(\nu_c\) has infinite total mass, use its finite reference-weighted measure. For \(0<\lambda\le1\), the integrand \(\lambda(1+t)/(\lambda+t)\) is at most one and tends to the indicator of \(t=0\). The infinity mass contributes \(a_c\lambda\to0\). Dominated convergence proves (17); the infrared bound makes \(L_c\) finite. Since \(2(1-\cos r)/r^2\to1\),

\[
\lim_{r\downarrow0}r^2g_c(r,0,0)=L_c.
\tag{18}
\]

## From the axis to the whole classical covariance

Define the actual displacement covariance measures

\[
\nu_N=\frac1{N^2}\sum_{x\in\mathbb Z^3}G(x)\delta_{x/N}.
\tag{19}
\]

The spatial infrared bound \(G(x)\le C/(1+|x|)\) implies, for every fixed \(R>0\),

\[
\nu_N(B_R)\le CR^2+CN^{-2},\qquad
\limsup_{N\to\infty}\nu_N(B_r)\le Cr^2.
\tag{20}
\]

The first bound gives compactness and a common tempered-measure envelope. The second excludes an origin contact in every limit.

Every subsequential limit of (19) is radial. Here is the normalization passage rather than an assumption of radiality at finite lattice spacing. Let

\[
\widetilde\nu_N=\chi_N^{-1}\sum_xG(x)\delta_{x/N},\qquad
b_N=\chi_N/N^2.
\tag{21}
\]

The inherited susceptibility-normalized compactness applies to \(\widetilde\nu_N\), and \(b_N\) is bounded by the infrared estimate. From any sequence select a subsequence on which \(b_N\to b\ge0\) and \(\widetilde\nu_N\) converges. Its limit is radial by the adopted tangent theorem. Since \(\nu_N=b_N\widetilde\nu_N\), the resulting classical limit is radial as well, including the zero limit when \(b=0\). This uses no positive lower bound for the classical variance.

The Fourier transform of (19) is the periodic distribution with density \(N^{-2}g_c(k/N)\). On its expanding central cell put

\[
F_N(k)=N^{-2}g_c(k/N)\mathbf1_{[-\pi N,\pi N]^3}(k).
\tag{22}
\]

There is the uniform bound

\[
0\le F_N(k)\le C|k|^{-2}.
\tag{23}
\]

The other periodic cells vanish against any fixed Schwartz test as \(N\to\infty\): each cell has total density mass \((2\pi)^3N\), by \(G(0)=1\), while a Schwartz test on the cell indexed by \(m\ne0\) is at most \(C_K[N(1+|m|)]^{-K}\). Summing gives \(O(N^{1-K})\) for \(K>3\). Thus Fourier transforms of subsequential limits of \(\nu_N\) are exactly the distributional limits of \(F_N\). Bound (23) makes each such limit an absolutely continuous positive measure, with density \(F(k)\le C|k|^{-2}\), and its density is radial almost everywhere.

By (11), on every fixed compact set away from zero, for all sufficiently large \(N\),

\[
N^{-2}g_c(\|k\|_1/N,0,0)-C_0N^{-2}
\le F_N(k)
\le N^{-2}g_c(\|k\|_\infty/N,0,0).
\tag{24}
\]

The two axis terms converge locally uniformly there by (18). Passing against nonnegative test functions gives

\[
\frac{L_c}{\|k\|_1^2}
\le F(k)
\le\frac{L_c}{\|k\|_\infty^2}
\quad\text{for almost every }k\ne0.
\tag{25}
\]

If \(L_c=0\), this already forces \(F=0\). Otherwise write the radial density as \(F(k)=f(|k|_2)\). For almost every radius \(r>0\), (25) holds for almost every direction. Choose such directions tending to a coordinate axis. Both their \(\ell^1\) and \(\ell^\infty\) norms tend to one, so

\[
f(r)=\frac{L_c}{r^2}.
\tag{26}
\]

This is the required passage from a canonical axis value to a bulk density. It uses a full-measure set of nearby directions and the inherited radiality; it makes no assumption of joint continuity on an exceptional momentum plane.

Every subsequential covariance limit is therefore the same. With the Fourier convention (3), the inverse transform of \(|k|^{-2}\) in three dimensions is \((4\pi|x|)^{-1}\). Consequently

\[
\boxed{\nu_N\longrightarrow\frac{L_c}{4\pi|x|_2}\,dx}
\tag{27}
\]

as tempered measures, along the full real scale \(N\to\infty\). The real-scale conclusion follows directly from the same bounds and compactness, or by the harmless replacement of a real \(N\) by its integer part.

## Pointwise correlation and Schwartz covariance

The inherited additive gradient estimate, combined with the native infrared bound, gives

\[
|G(x+e_j)-G(x)|\le\frac C{(1+|x|_\infty)^2}
\tag{28}
\]

away from a fixed neighborhood of zero. Let \(H_N\) be the multilinear interpolation of \(H_N(x/N)=NG(x)\). Equation (28) makes these interpolants uniformly Lipschitz on every compact subset of \(\mathbb R^3\setminus\{0\}\), and the infrared estimate bounds them there. Their local uniform subsequential limits coincide with the density in (27): on any such compact set, the lattice Riemann sums for (19) and the interpolated densities have the same limit. Thus the entire family satisfies

\[
H_N(z)\longrightarrow\frac{L_c}{4\pi|z|_2}
\quad\text{locally uniformly for }z\ne0.
\tag{29}
\]

Given any sequence of lattice sites \(x_j\) tending to infinity, put \(N_j=|x_j|_2\). A subsequence of \(x_j/N_j\) converges on the unit sphere; (29) then gives \(|x_j|_2G(x_j)\to L_c/(4\pi)\). Applying this to any sequence violating uniformity proves (1). In particular,

\[
\boxed{nG(ne_1)\longrightarrow A_c.}
\tag{30}
\]

For the field covariance, define

\[
A_N(z)=N^{-3}\sum_xf(x/N)g(x/N+z),\qquad
A(z)=\int f(u)g(u+z)du.
\tag{31}
\]

Discrete Schwartz convolution bounds give a common bound \(|A_N(z)|\le C_m(1+|z|)^{-m}\) for every fixed \(m\), and ordinary Riemann sums give local uniform convergence to \(A\). The exact covariance is \(\int A_N\,d\nu_N\). The common mass bounds (20) control the near-origin and large-displacement contributions, so (27) proves (2), including signed Schwartz tests.

There are two useful scalar consequences, with no exponent assumption:

\[
\frac{\chi_N}{N^2}\longrightarrow
A_c\int_{[-1,1]^3}|z|_2^{-1}dz,
\tag{32}
\]

\[
\frac1{N^5}
\operatorname{Var}\left(\sum_xe^{-|x|^2/(2N^2)}\sigma_x\right)
\longrightarrow8\pi^{5/2}A_c
=2\pi^{3/2}L_c.
\tag{33}
\]

For (32), the limiting measure gives no mass to the cube boundary, and (20) handles its origin. For (33), use (2) and the exact Gaussian convolution integral. These are full limits at the classical normalization, which may be zero. They do not make the variance ratios converge in the zero-amplitude branch.

## What the momentum order does and does not control

The reciprocal \(F_c(\lambda)=1/S_c(\lambda)\) is increasing and concave. This can be checked without importing a reciprocal-function theorem. Differentiating (16) and applying Cauchy–Schwarz gives

\[
2S_c'(\lambda)^2\le S_c(\lambda)S_c''(\lambda),\qquad
F_c''(\lambda)=
\frac{2S_c'(\lambda)^2-S_c(\lambda)S_c''(\lambda)}{S_c(\lambda)^3}\le0.
\tag{34}
\]

Also \(S_c(\lambda)\to\infty\) as \(\lambda\downarrow0\), even if \(L_c=0\). Otherwise its axis values would be uniformly bounded near zero; coordinate momentum monotonicity would bound \(g_c\) almost everywhere on the entire torus. Convolving with the positive product Poisson kernel gives

\[
\sum_x r^{|x|_1}G(x)\le\|g_c\|_\infty\qquad(0<r<1).
\tag{35}
\]

Monotone convergence as \(r\uparrow1\) would contradict critical susceptibility divergence. Hence \(F_c(0+)=0\). In particular the inverse stiffness

\[
\frac{F_c(\lambda)}\lambda
\quad\text{is nonincreasing as }\lambda\text{ increases},
\qquad
\lim_{\lambda\downarrow0}\frac{F_c(\lambda)}\lambda
=\frac1{L_c},
\tag{36}
\]

where \(1/0=\infty\). This is the signed momentum-scale comparison used above.

A bounded logarithmic derivative does not thereby acquire a limit. Define

\[
\vartheta(\lambda)=\frac{\lambda F_c'(\lambda)}{F_c(\lambda)}
=-\frac{\lambda S_c'(\lambda)}{S_c(\lambda)}.
\tag{37}
\]

Normalize the Stieltjes integrand in (16) to a probability measure, putting its constant term at \(t=\infty\), and let \(X=\lambda/(\lambda+t)\in[0,1]\). Direct differentiation yields

\[
\vartheta=EX,\qquad
\frac{d\vartheta}{d\log\lambda}
=\vartheta+\vartheta^2-2EX^2,
\qquad
\left|\frac{d\vartheta}{d\log\lambda}\right|
\le\vartheta(1-\vartheta).
\tag{38}
\]

Thus the native axis has a uniform scale-derivative bound, but the derivative's sign is not fixed. The infinite-stiffness branch \(L_c=0\) is compatible with \(\vartheta\) tending to a value below one, tending to one with a vanishing Coulomb residue, or failing to stabilize. No one of these alternatives is selected by (38).

The previous thermal dispersion equation still contains the difference

\[
\frac{\widehat T_\beta(k)}{g_\beta(k)^2}
-\frac{\widehat T_\beta(0)}{\chi(\beta)^2}.
\tag{39}
\]

Concavity of the reciprocal at each fixed \(\beta\) does not order its \(\beta\)-increments and does not determine the sign of (39). The present proof instead uses thermal order to reach the actual critical axis, then positive transfer to extract its Coulomb residue. It does not estimate the signed curvature required for a nonzero anomalous-power normalization.

## Nearcritical plane-to-bulk bound

The same actual subcritical spectral measures constrain how the plane susceptibility can grow relative to the bulk susceptibility. Put

\[
P_\beta:=\sum_{z\in\mathbb Z^2}G_\beta(0,z),
\qquad
\chi_\beta:=\sum_{x\in\mathbb Z^3}G_\beta(x).
\tag{40}
\]

Both sums are finite for \(\beta<\beta_c\). Absolute summability, (15), and Tonelli's theorem give the exact identities

\[
\begin{aligned}
P_\beta
&=\frac1{2\pi}\int_{-\pi}^{\pi}
S_\beta\bigl(2(1-\cos k)\bigr)\,dk
=a_\beta+\int_{(0,\infty)}
\frac{\nu_\beta(dt)}{\sqrt{t(t+4)}},\\
\chi_\beta
&=S_\beta(0)
=a_\beta+\int_{(0,\infty)}\frac{\nu_\beta(dt)}t.
\end{aligned}
\tag{41}
\]

Here the one-dimensional resolvent integral is \((2\pi)^{-1}\int_{-\pi}^{\pi}[t+2(1-\cos k)]^{-1}dk=[t(t+4)]^{-1/2}\). There is no subcritical atom at zero, as established above.

Fix \(0<\varepsilon\le1\), and write \(m_\beta(\varepsilon)=\nu_\beta([0,\varepsilon])\). The low-spectral part obeys Cauchy–Schwarz:

\[
\int_{(0,\varepsilon]}
\frac{\nu_\beta(dt)}{\sqrt{t(t+4)}}
\le
\left(\int_{(0,\varepsilon]}\frac{\nu_\beta(dt)}t\right)^{1/2}
\left(\int_{(0,\varepsilon]}\frac{\nu_\beta(dt)}{t+4}\right)^{1/2}
\le\frac12\sqrt{\chi_\beta m_\beta(\varepsilon)}.
\tag{42}
\]

Let \(M=\sup_{\beta_0\le\beta<\beta_c}S_\beta(1)<\infty\), supplied by (8). For \(t>\varepsilon\),

\[
\frac{1+t}{\sqrt{t(t+4)}}\le\frac2{\sqrt\varepsilon}.
\tag{43}
\]

Indeed, for \(\varepsilon<t\le1\) the left side is at most \(t^{-1/2}\), and for \(t\ge1\) it is at most two. Including the constant term, the high-spectral part is therefore at most \(2M/\sqrt\varepsilon\). Combining this with (42) yields the finite-parameter estimate

\[
\boxed{
\frac{P_\beta}{\sqrt{\chi_\beta}}
\le\frac12\sqrt{m_\beta(\varepsilon)}
+\frac{2M}{\sqrt{\varepsilon\chi_\beta}}.
}
\tag{44}
\]

To pass to criticality, denote the finite reference-weighted measures already constructed above by

\[
\tau_\beta=a_\beta\delta_\infty+(1+t)^{-1}\nu_\beta(dt),
\qquad
\tau_c=a_c\delta_\infty+(1+t)^{-1}\nu_c(dt).
\tag{45}
\]

The uniqueness argument for (16) proves full weak convergence \(\tau_\beta\Rightarrow\tau_c\) on \([0,\infty]\). The function \(f_\varepsilon(t)=(1+t)\mathbf1_{[0,\varepsilon]}(t)\), with value zero at infinity, is bounded and upper semicontinuous on this compact space. Portmanteau thus gives, for every fixed \(\varepsilon>0\),

\[
\limsup_{\beta\uparrow\beta_c}m_\beta(\varepsilon)
\le\int f_\varepsilon\,d\tau_c
=\nu_c([0,\varepsilon]).
\tag{46}
\]

This passage needs no continuity-point assumption at \(\varepsilon\). First let \(\beta\uparrow\beta_c\) in (44), using \(\chi_\beta\to\infty\). Then let \(\varepsilon\downarrow0\); local finiteness and (17) give \(\nu_c([0,\varepsilon])\to L_c\). Consequently

\[
\boxed{
4\limsup_{\beta\uparrow\beta_c}\frac{P_\beta^2}{\chi_\beta}
\le L_c=4\pi A_c.
}
\tag{47}
\]

In particular, \(A_c=0\) forces \(P_\beta=o(\sqrt{\chi_\beta})\). A strictly positive limsup of this actual plane-to-bulk ratio would force \(A_c>0\), but no such lower bound is proved here. Equation (47) constrains the zero-amplitude branch without selecting either branch, and no converse is asserted.

## Scope

The actual improvement is the full classical covariance limit, the uniform directional limit (1), the canonical critical spectral residue identifying their common coefficient, and the nearcritical plane-to-bulk bound (47). The null-axis issue is paid by (24)–(26), rather than by asserting continuity of an almost-everywhere density on that axis. The radiality step is the already adopted nontrivial native tangent theorem; it is not re-proved or inferred from cubic symmetry alone.

If \(A_c>0\), equation (2) is a nondegenerate Coulomb covariance with exponent \(\Delta=1/2\). If \(A_c=0\), the classical normalization collapses and the target's possible anomalous normalization is still open. No positivity of \(A_c\), strict anomalous exponent, nonzero anomalous amplitude, higher-law uniqueness, or special-conformal covariance is proved here. Separate inherited Gaussian rigidity may be applied to a nondegenerate Coulomb tangent, but that full-law extension is not assumed in this covariance argument.
