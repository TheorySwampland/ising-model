# Thermal spectral continuity at the classical scale

Date: 2026-10-12. Unit: Ising 3.3.8, batch 12. Status: author derivation with the inherited theorem chain stated explicitly; independent review is pending. The original [problem](../input/problem.md) remains unresolved. All peer reads below are fixed at commit 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa.

The new conclusion is a vanishing square-root coefficient for the actual thermal Fourier covariance difference. It controls every bounded nonnegative spectral multiplier uniformly, even when that multiplier changes with temperature. In the zero-residue branch, a stronger estimate holds uniformly over all ordered temperature intervals sufficiently near criticality. No critical anomalous exponent, constant pure-power amplitude, or full-law uniqueness at that normalization is inferred.

## Model and inherited input

For the homogeneous zero-field nearest-neighbor Ising model on \(\mathbb Z^3\), use the prescribed critical free state and write
\[
G_\beta(x)=\int_{\mathbb T^3}e^{ik\cdot x}g_\beta(k)\,dm(k),
\qquad dm(k)=(2\pi)^{-3}dk,\qquad \mathbb T^3=[-\pi,\pi]^3.
\tag{1}
\]
The critical density \(g_c\) is the canonical pointwise thermal limit for every \(k\ne0\), not an arbitrary representative on the momentum axis. Put
\[
\mathscr E(k)=2\sum_{j=1}^3(1-\cos k_j),\qquad
\widehat A(k)=2\sum_{j=1}^3\cos k_j=6-\mathscr E(k),\qquad
F_\beta(k)=g_\beta(k)^{-1}.
\tag{2}
\]

The inherited inputs are these precisely scoped peer conclusions.

| Input | Exact source and scope |
| --- | --- |
| Native inverse response | [native-scale-comparison.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md), (20)–(26): the DSS positive-semidefinite fourth-cumulant matrix gives \(\partial_\beta(F_\beta+\beta\widehat A)\ge0\) at each subcritical momentum. |
| Critical density and axis measure | [native-momentum-response.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md), (6)–(18): \(0<g_\beta\le C/\mathscr E\), \(\int g_\beta\,dm=1\), the pointwise critical thermal limit, and normalized Stieltjes-measure convergence. The densities are even and nonincreasing in each \(\lvert k_j\rvert\). |
| Classical critical covariance | The same note, (19)–(33): \(N^{-2}\sum_xG_c(x)\delta_{x/N}\to A_c\lvert x\rvert^{-1}dx\) for every real \(N\to\infty\), where \(L_c=4\pi A_c\ge0\). This step uses the inherited Euclidean invariance of every actual normalized tangent. |
| Positive-residue homogeneous thermal window | [homogeneous-thermal-window.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/homogeneous-thermal-window.md), (1), (6)–(14): when \(A_c>0\), every homogeneous change \(0\le N^2(\beta_c-\beta_N)\le\Lambda<\infty\) preserves the classical field covariance. Its inputs include [classical-field-limit.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md), the finite native second-moment and attenuation identities, raw fourth-deficit coupling monotonicity, and free-box variance capture. |

The dimension-general Fourier monotonicity and factor-one axis comparison are in [Aizenman–Duminil-Copin v4, Proposition 5.4 and Corollary 5.5](https://arxiv.org/html/1912.07973v4#S5.SS3); their primary text was inspected for the coefficient and three-dimensional applicability. No four-dimensional limit theorem, Ornstein–Zernike pole theorem, or peer thermal mass improvement is used here. The complete upstream DSS and Euclidean arguments are inherited, not newly certified in this note.

## Statement

Let
\[
D(\beta_1,\beta_2)=\lVert g_{\beta_2}-g_{\beta_1}\rVert_{L^1(dm)},
\qquad \beta_1\le\beta_2\le\beta_c.
\]
There is a constant \(C\), uniform in a fixed left neighborhood of criticality, with
\[
D(\beta_1,\beta_2)\le C\sqrt{\beta_2-\beta_1}.
\tag{3}
\]
The new endpoint improvement is
\[
\boxed{D(\beta_c-t,\beta_c)=o(\sqrt t).}
\tag{4}
\]
It implies a deterministic function \(\varepsilon(t)\to0\) as \(t\downarrow0\) such that, for \(0\le u\le s\le t\),
\[
\boxed{
D(\beta_c-s,\beta_c-u)
\le\min\{C\sqrt{s-u},\ \varepsilon(t)(\sqrt s+\sqrt u)\}.
}
\tag{5}
\]
The second estimate is uniform over the entire temperature tail. It does not replace the right side by \(o(\sqrt{s-u})\) without a branch assumption.

When the canonical critical residue is zero, there is the stronger result
\[
\boxed{
L_c=0\ \Longrightarrow\
\lim_{t\downarrow0}
\sup_{\beta_c-t\le\beta_1<\beta_2\le\beta_c}
\frac{D(\beta_1,\beta_2)}{\sqrt{\beta_2-\beta_1}}=0.
}
\tag{6}
\]
This implication uses only the first two rows of the input table and \(L_c=0\); it needs no Euclidean tangent theorem, Coulomb Gaussianity, or positive-residue thermal window. Removing its branch assumption is not proved.

## Spectral loss and its integral

Integrate the native inverse response, with \(h=\beta_2-\beta_1\), to obtain
\[
F_{\beta_1}(k)\le F_{\beta_2}(k)+h\widehat A(k).
\tag{7}
\]
The critical endpoint follows from the canonical pointwise thermal limit. The right side is positive because it bounds the strictly positive left side. If \(\widehat A(k)\le0\), (7) gives \(g_{\beta_1}(k)\ge g_{\beta_2}(k)\). Otherwise inversion gives
\[
\begin{aligned}
0\le q_h(k)&:=(g_{\beta_2}(k)-g_{\beta_1}(k))_+\\
&\le\frac{h\widehat A(k)g_{\beta_2}(k)^2}
{1+h\widehat A(k)g_{\beta_2}(k)}
\le\min\{g_{\beta_2}(k),6h g_{\beta_2}(k)^2\}.
\end{aligned}
\tag{8}
\]
No Fourier ordering of the covariance densities was assumed. The exact one-spin identity \(G_\beta(0)=1\) pays for the opposite sign:
\[
\int(g_{\beta_2}-g_{\beta_1})\,dm=0,
\qquad D(\beta_1,\beta_2)=2\int q_h\,dm.
\tag{9}
\]
As \(\mathscr E(k)\asymp\lvert k\rvert^2\) on the chosen cell, infrared domination implies
\[
q_h(k)\le C\min\{\lvert k\rvert^{-2},h\lvert k\rvert^{-4}\}.
\tag{10}
\]
Splitting the radial integral at \(\sqrt h\) proves (3). For the endpoint pair and fixed \(0<r<R<\infty\), this also gives
\[
\int_{\lvert k\rvert<r\sqrt t}q_t\,dm\le Cr\sqrt t,\qquad
\int_{\lvert k\rvert>R\sqrt t}q_t\,dm\le CR^{-1}\sqrt t
\tag{11}
\]
for all sufficiently small \(t\). The constants are independent of \(r,R,t\).

## Middle annulus

Take \(N=t^{-1/2}\). Both actual displacement measures
\[
\nu_N^c=N^{-2}\sum_xG_c(x)\delta_{x/N},\qquad
\nu_N^t=N^{-2}\sum_xG_{\beta_c-N^{-2}}(x)\delta_{x/N}
\tag{12}
\]
converge as tempered measures to \(A_c\lvert x\rvert^{-1}dx\). For \(A_c>0\), use the homogeneous thermal window at the fixed parameter one. Field-covariance convergence determines the displacement measure because convolution tests \(f*\check g\) determine a tempered distribution; the common infrared mass bounds give compactness. For \(A_c=0\), ordinary GKS gives \(0\le\nu_N^t\le\nu_N^c\to0\), so no positive-branch thermal theorem is needed.

Their central-cell Fourier densities are
\[
H_N^c(p)=N^{-2}g_c(p/N),\qquad
H_N^t(p)=N^{-2}g_{\beta_c-N^{-2}}(p/N),
\quad p\in[-\pi N,\pi N]^3.
\tag{13}
\]
They converge distributionally to \(L_c\lvert p\rvert^{-2}\) and satisfy \(0\le H_N\le C\lvert p\rvert^{-2}\). To retain the Fourier aliases explicitly, the full Fourier transforms of (12) are periodic with period \(2\pi N\). Every cell has total density mass \((2\pi)^3N\), by (1); all noncentral cells contribute \(O(N^{1-K})\) against a Schwartz test of decay order \(K>3\). Thus the central densities have the same distributional limit.

Distributional convergence alone would not control a positive part. Actual coordinate monotonicity closes this gap. Fix \(p\in(0,\infty)^3\). On a small cube immediately below \(p\), the average of \(H_N\) is at least \(H_N(p)\); on a small cube immediately above \(p\), its average is at most \(H_N(p)\). Vague convergence passes these cube averages to the limiting density, as their boundaries have zero limiting mass. Send the side length to zero and use continuity of \(L_c\lvert p\rvert^{-2}\) to get pointwise convergence of both densities at every such \(p\). Evenness covers the other open orthants. Coordinate hyperplanes have measure zero, so infrared domination gives
\[
\int_{r\le\lvert p\rvert\le R}
\lvert H_N^c(p)-H_N^t(p)\rvert\,dp\longrightarrow0.
\tag{14}
\]
Changing variables \(k=\sqrt t\,p\) yields
\[
\frac1{\sqrt t}
\int_{r\sqrt t\le\lvert k\rvert\le R\sqrt t}q_t(k)\,dm(k)
\longrightarrow0.
\tag{15}
\]
Combine (9), (11), and (15), first sending \(t\downarrow0\), then \(r\downarrow0\) and \(R\uparrow\infty\), to prove (4). The function
\[
\varepsilon(t)=\sup_{0<v\le t}
\frac{D(\beta_c-v,\beta_c)}{\sqrt v}
\]
is finite by (3) and tends to zero by (4). Triangle inequality proves the second bound in (5), and (3) proves the first.

## Zero-residue ordered interval

The inherited axis representation and thermal measure convergence are
\[
S_\beta(\lambda)=a_\beta+\int_{[0,\infty)}\frac{\nu_\beta(ds)}{\lambda+s},
\qquad
\omega_\beta=a_\beta\delta_\infty+(1+s)^{-1}\nu_\beta(ds)
\Rightarrow\omega_c.
\tag{16}
\]
These finite measures on \([0,\infty]\) have uniformly bounded masses and \(L_c=\omega_c\{0\}\). Assume \(L_c=0\). For \(0<\lambda\le1\),
\[
\lambda S_\beta(\lambda)=\int f_\lambda(s)\,d\omega_\beta(s),
\qquad
f_\lambda(s)=\frac{\lambda(1+s)}{\lambda+s},
\quad f_\lambda(\infty)=\lambda.
\tag{17}
\]
For fixed \(b>0\), this kernel is at most one on \([0,b]\), and at most \(\lambda(1+b)/b\) outside. Portmanteau gives
\(\limsup_{\beta\uparrow\beta_c}\omega_\beta([0,b])\le\omega_c([0,b])\), which tends to zero as \(b\downarrow0\). Therefore, for each \(\eta>0\), there are \(t_\eta,\lambda_\eta>0\) such that
\[
\sup_{\beta_c-t_\eta\le\beta\le\beta_c}
\sup_{0<\lambda\le\lambda_\eta}\lambda S_\beta(\lambda)\le\eta.
\tag{18}
\]
Coordinate monotonicity gives
\(g_\beta(k)\le S_\beta(2(1-\cos\lVert k\rVert_\infty))\).
Thus there is \(d_\eta>0\) for which
\[
g_\beta(k)\le\frac{C\eta}{\lvert k\rvert^2}
\quad(0<\lvert k\rvert\le d_\eta,\ 
\beta_c-t_\eta\le\beta\le\beta_c).
\tag{19}
\]
For any ordered pair in this tail, integrate (8) using (19) on the small ball and ordinary infrared domination outside it. The two contributions to \(D\) are at most \(C\eta^{3/2}\sqrt h\) and \(Ch/d_\eta\). Hence
\[
\sup_{\beta_c-t\le\beta_1<\beta_2\le\beta_c}
\frac{D(\beta_1,\beta_2)}{\sqrt{\beta_2-\beta_1}}
\le C\eta^{3/2}+\frac{C\sqrt t}{d_\eta},
\qquad 0<t\le t_\eta.
\tag{20}
\]
First let \(t\downarrow0\) with \(\eta\) fixed, then let \(\eta\downarrow0\). This proves (6). The argument does not use the middle-annulus proof or identify a spatial Coulomb amplitude before radiality is established.

## Uniform quadratic functional

For any measurable \(0\le a(k)\le1\), let
\(\mathcal Q_\beta[a]=\int a(k)g_\beta(k)\,dm(k)\).
The equal-mass identity gives the exact dual relation
\[
\boxed{
\sup_{0\le a\le1}
\lvert\mathcal Q_{\beta_2}[a]-\mathcal Q_{\beta_1}[a]\rvert
=\tfrac12D(\beta_1,\beta_2).
}
\tag{21}
\]
Thus all the estimates above are uniform over these multipliers, including temperature-dependent ones. For every finitely supported real source \(w\), \(M_w=\sum_xw_x\sigma_x\), this implies
\[
\boxed{
\lvert\operatorname{Var}_{\beta_2}M_w-\operatorname{Var}_{\beta_1}M_w\rvert
\le\tfrac12\lVert\widehat w\rVert_\infty^2D(\beta_1,\beta_2).
}
\tag{22}
\]
The coefficients and support may change with temperature. For \(w\ge0\), \(\lVert\widehat w\rVert_\infty=\sum_xw_x\), and GKS fixes the sign of the increment. For signed sources retain the absolute value. This does not replace \(\lVert\widehat w\rVert_\infty^2\) by \(\lVert w\rVert_2^2\); no spectral \(L^\infty\) bound is established.

Fourier inversion and GKS also give
\[
0\le G_{\beta_2}(x)-G_{\beta_1}(x)\le D(\beta_1,\beta_2)
\quad(x\in\mathbb Z^3),
\]
and therefore
\[
\boxed{\sup_x\lvert G_c(x)-G_{\beta_c-t}(x)\rvert=o(\sqrt t).}
\tag{23}
\]
Let \(p(\beta)\) be pressure per site. Its subcritical derivative is
\(e_\beta=3G_\beta(e_1)\), and local thermal continuity identifies
\(p'_-(\beta_c)=e_c\). Convexity and (23) yield
\[
\boxed{
0\le p(\beta_c-t)-p(\beta_c)+t p'_-(\beta_c)
=\int_0^t(e_c-e_{\beta_c-s})\,ds=o(t^{3/2}).
}
\tag{24}
\]
Equivalently \(p(\beta_c)-p(\beta_c-t)-t p'_-(\beta_c)\le0\), with absolute value \(o(t^{3/2})\). No right derivative, specific-heat exponent, or pointwise estimate on \(p''\) is inferred. This thermodynamic statement does not give a finite-box relative-entropy bound at simultaneous critical scaling of the box size; boundary terms and limit order would need a separate estimate.

## Dependency and remaining estimate

The new step combines the signed inverse-flow loss estimate, the exact one-spin spectral sum rule, and coordinate-monotone annular \(L^1\) convergence. Its unconditional endpoint conclusion uses the previously proved positive-residue homogeneous thermal window. That branch inherits Euclidean tangent radiality, Coulomb Gaussian rigidity, the corrected Lee–Yang step, and the finite native thermal comparison through the source table. It is not a fresh independent certification of those results. The zero-residue uniform interval statement has the narrower dependency set explicitly recorded above.

The local \(o(\sqrt t)\) result improves the earlier \(O(\sqrt t)\) thermal modulus and has the uniform spectral functional form (21). It does not compare the original critical covariance at two spatial scales. At a source radius \(N\), (22) retains the full squared source mass, which may overwhelm the covariance in an anomalous normalization. No summable critical logarithmic drift, contraction of the critical scale orbit, nonzero fourth amplitude, or special-conformal Ward cancellation follows. The full original goal remains open.
