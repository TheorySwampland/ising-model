# Actual endpoint susceptibility transfer

Research date: 2026-10-08. This theorem controls the actual conditional susceptibility computed at one uniform source amplitude and observed under the opposite uniform endpoint. It combines the established physical row concentration and matching-law susceptibility fluctuation with an exponential entropy inequality. In particular, for the complete plane,

\[
P_t\left|\frac{U_{N,s}}{\mathcal V_{N,s}}-1\right|
\le C_{\beta,K}\log(2N+1)\,D(P_t\Vert P_s)
+C_{\beta,K}\frac{[1+\log(2N)]^{3/2}}{\sqrt N}.
\tag{E1}
\]

Here \(U_{N,s}\) is the conditional variance defined in the actual \(s\)-state, and \(\mathcal V_{N,s}\) is its unconditional source variance. If \(s\) stays a fixed positive distance from the amplitude endpoints, the logarithmic entropy factor in (E1) can be replaced by a model constant depending on that distance.

The accepted endpoint entropy bound then proves transported absolute bulk-susceptibility cancellation whenever \(N|t-s|^4[\log(2N)]^2\to0\), uniformly including saturated amplitudes. For baselines in a fixed interior interval, the earlier full entropy-continuity window \(N|t-s|^4\log(2N)\to0\) suffices. Both conclusions extend to fixed slabs and to a stated logarithmic thickness range. They concern relative susceptibility errors; no new logarithmic endpoint entropy theorem is claimed.

The entropy argument is given in (E1)–(E25). A separate density proof below, (D1)–(D18) with (D8a)–(D8c), supplies finite-order Rényi bounds used by the higher-moment companion. The broader absolute-first-moment window and the narrower density window remain distinct.

The separate [symmetric sparse likelihood theorem](symmetric-sparse-plane-likelihood.md) proves both complete-plane density directions, finite-order Rényi control, and every fixed susceptibility moment between fixed reflected sparse profiles under its stated stronger spacing condition, including infinitely many unit-strength rung changes. The later [polynomial sparse transport theorem](polynomial-sparse-plane-transport.md) gives probability transport at its stated near-linear spacing and, for \(a_j=D\lceil j^s\rceil\), both relative entropies \(O(D^{-2})\) when \(s>3/2\) and actual susceptibility moment transport of each fixed order \(r\ge1\) when \(s>r+1\), without a likelihood power-moment bound. In both results the profiles stay fixed as the finite susceptibility source grows, and each susceptibility retains its defining background. The fixed-strength homogeneous uniform endpoint remains open.

Two later supporting obstructions identify limits of the available methods. The [concentrated reflected-source example](../msg/concentrated-half-source-obstruction.md) retains Gaussian source concentration, extensive variance, every matching susceptibility moment, and the reflected half-source identities, yet the opposite fixed endpoint expectation of its normalized susceptibility diverges; that model is noncubic and lacks the critical spatial comparison for arbitrary physical coupling profiles. The [six-spin cubic ladder](../msg/cubic-ladder-susceptibility-sign.md), with all omitted couplings zero, shows that the transported correction can have either sign and that deleting it strictly underestimates entropy even along a ferromagnetic interpolation. Neither obstruction refutes the prescribed full critical cubic model's endpoint target or a proof using additional spatial information.

## Actual source and observation

Let \(N\ge1\) be an integer, \(m=2N+1\), \(\beta=\beta_c\), and use the actual reflected finite source

\[
B_N=2\beta\sum_{i=-N}^{N}X_i,\qquad
X_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)},\qquad
\mu_{N,s}=\frac{e^{sB_N}}{\mu_0(e^{sB_N})}\mu_0,
\quad 0\le s\le1.
\tag{E2}
\]

The baseline \(\mu_0\) is the prescribed straight defect state. Fix any spin observation sigma-field \(\mathscr O\), and define

\[
\mu=\mu_{N,s},\qquad
P=\mu|_{\mathscr O},\qquad
\mathsf X=B_N-\mu B_N,\qquad
\mathcal V=\mu(\mathsf X^2),
\]

\[
U=\operatorname{Var}_{\mu}(B_N\mid\mathscr O),\qquad
Z=\frac{U}{\mathcal V}-1,\qquad
\omega=\|Z\|_{L^2(P)}.
\tag{E3}
\]

These are bounded finite-source quantities, even when \(\mathscr O\) is an infinite plane or slab. The conditional variance retains the defining \(\mu_{N,s}\)-law throughout.

Keep the model constants

\[
b=\max\{1,2K_{\rm IR}\},\qquad
q^2=\frac{\pi^2}{3}-1,\qquad
c_*=\operatorname{sech}^2(6\beta),\qquad
v_0=2\beta^2c_*,
\]

\[
C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K_{\rm IR}^2\right),\qquad
\mathfrak h_N=2\sum_{j=1}^{N+1}\frac1j-1,\qquad
C_{\rm sq}=64\beta^2b^2q^2.
\tag{E4}
\]

The accepted row variance bounds give \(v_0m\le\mathcal V\le C_Em\). Also \(|\mathsf X|\le4\beta m\), and \(\mathfrak h_N=O(\log m)\).

## Exponential square of the physical row score

Use the accepted [weighted row concentration](weighted-line-response.md#finite-positive-comparison), equations (3), (10), and (11), for the physical coefficient vector \(d_i=2\beta\mathbf1_{\{-N,\ldots,N\}}(i)\). Its weighted propagator norms satisfy

\[
H(d)\le4\beta bq\sqrt m,\qquad
r(d)\le4\beta b\mathfrak h_N.
\tag{E5}
\]

The first is the Hilbert–Schmidt bound. For the second, each doubled-endpoint row has two propagators per longitudinal index, and the maximum of \(\sum_{j=-N}^{N}(1+|i-j|)^{-1}\) is \(\mathfrak h_N\). Thus the weighted Schur estimate gives exactly (E5).

The concentration input is already valid in the actual canonical signed background:

\[
\mu\bigl(|\mathsf X|>H(d)\sqrt t+r(d)t\bigr)\le2e^{-t},
\qquad t>0.
\tag{E6}
\]

For \(x>0\), choose
\(t=\min\{x^2/[4(4\beta bq)^2m],\,x/[2(4\beta b)\mathfrak h_N]\}\).
Then the threshold in (E6) is at most \(x\). On the entire possible range \(x\le4\beta m\), this gives

\[
\begin{aligned}
\mu(|\mathsf X|>x)
&\le2\exp\!\left[
-\min\left\{\frac{x^2}{64\beta^2b^2q^2m},
\frac{x}{8\beta b\mathfrak h_N}\right\}\right]\\
&\le2\exp\!\left[-\frac{x^2}{C_{\rm sq}m\mathfrak h_N}\right].
\end{aligned}
\tag{E7}
\]

Indeed \(x/(8\beta b\mathfrak h_N)\ge x^2/(32\beta^2bm\mathfrak h_N)\), and \(C_{\rm sq}\ge32\beta^2b\). For \(x>4\beta m\) the event is empty, so the last inequality holds for all \(x\ge0\).

Integrating this global square tail proves the explicit bound

\[
\boxed{\quad
\mu\exp\!\left(\frac{\mathsf X^2}{2C_{\rm sq}m\mathfrak h_N}\right)\le3.
\quad}
\tag{E8}
\]

For example, if \(Y=\mathsf X^2/(C_{\rm sq}m\mathfrak h_N)\), then \(\mu(Y>y)\le2e^{-y}\), and
\(\mu e^{Y/2}\le1+\int_0^\infty e^{y/2}e^{-y}\,dy=3\).
The deterministic upper bound on the finite physical source is essential in passing from the Bernstein tail to the global square tail. No infinite enhanced-source state or new complex zero-free estimate is involved.

## Conditional square and entropy transfer

The conditional variance satisfies

\[
0\le U
=\mu(\mathsf X^2\mid\mathscr O)
-\mu(\mathsf X\mid\mathscr O)^2
\le\mu(\mathsf X^2\mid\mathscr O).
\tag{E9}
\]

Set

\[
\lambda_N=\frac{v_0}{4C_{\rm sq}\mathfrak h_N}.
\tag{E10}
\]

By conditional Jensen, (E8), and \(\mathcal V\ge v_0m\),

\[
P e^{2\lambda_N U/\mathcal V}
\le\mu e^{2\lambda_N\mathsf X^2/\mathcal V}
\le3.
\]

Since \(|Z|\le U/\mathcal V+1\), this implies

\[
P e^{2\lambda_N|Z|}\le3e^{2\lambda_N}.
\tag{E11}
\]

These estimates apply directly to any observation sigma-field in the actual canonical law; there is no conditional half-space factorization or new observation-exhaustion step.

For \(y\ge0\), \(e^y-1\le ye^y\). Cauchy–Schwarz with the existing \(L^2\) fluctuation therefore gives

\[
\begin{aligned}
\log P e^{\lambda_N|Z|}
&\le P(e^{\lambda_N|Z|}-1)\\
&\le\lambda_N\|Z\|_2
\left(Pe^{2\lambda_N|Z|}\right)^{1/2}\\
&\le\sqrt3\,e^{\lambda_N}\lambda_N\omega.
\end{aligned}
\tag{E12}
\]

In particular, the right side is \(o(\lambda_N)\) whenever the matching-law relative susceptibility fluctuation tends to zero.

Let \(Q\ll P\) be any actual comparison law with finite \(D(Q\Vert P)\). The entropy variational inequality applied to \(\lambda_N|Z|\), followed by (E12), proves

\[
\boxed{\quad
Q|Z|
\le\frac{4C_{\rm sq}}{v_0}\mathfrak h_N D(Q\Vert P)
+\sqrt3\,e^{\lambda_N}\omega.
\quad}
\tag{E13}
\]

For completeness, the variational inequality follows from Jensen under \(Q\):
\(QF-D(Q\Vert P)=Q\log(e^F/(dQ/dP))\le\log Pe^F\).
All observables here are bounded at fixed \(N\). The constants in (E13) come from the actual critical row estimate and the lower physical source variance, rather than an unverified tail assumption.

## Interior source amplitude

There is no logarithmic loss if the defining baseline obeys \(s\in[\delta,1-\delta]\) for some fixed \(0<\delta\le1/2\). Tilting by \(e^{a\mathsf X}\) changes the actual source amplitude to \(s+a\), so it remains admissible for every \(|a|\le\delta\). The accepted physical row covariance bound consequently gives

\[
\log\mu e^{a\mathsf X}\le\tfrac12 C_Em a^2,
\qquad |a|\le\delta.
\tag{E14}
\]

Chernoff optimization at \(a=\min\{x/(C_Em),\delta\}\), and the analogous negative tilt, yield

\[
\mu(|\mathsf X|>x)
\le2\exp\!\left[
-\min\left\{\frac{x^2}{2C_Em},\frac{\delta x}{2}\right\}\right].
\]

Using \(|\mathsf X|\le4\beta m\) again, put

\[
C_\delta=\max\{2C_E,8\beta/\delta\},\qquad
\lambda_\delta=\frac{v_0}{4C_\delta}.
\tag{E15}
\]

The preceding tail is at most \(2e^{-x^2/(C_\delta m)}\) on its whole support, so
\(\mu e^{\mathsf X^2/(2C_\delta m)}\le3\).
The calculation (E9)–(E13), with \(C_{\rm sq}\mathfrak h_N\) replaced by \(C_\delta\), now proves

\[
\boxed{\quad
Q\left|\frac U{\mathcal V}-1\right|
\le\frac{4C_\delta}{v_0}D(Q\Vert P)
+\sqrt3\,e^{\lambda_\delta}\omega,
\qquad s\in[\delta,1-\delta].
\quad}
\tag{E16}
\]

Only the defining baseline \(s\) is required to be interior for this direction. To use (E16) for both transported endpoint susceptibilities, both corresponding defining amplitudes must lie in that fixed interior interval.

## Complete plane and slab

For the complete plane, let \(P_u=\mu_{N,u}|_{\mathscr P}\) and \(U_{N,u}=\operatorname{Var}_{\mu_{N,u}}(B_N\mid\mathscr P)\). The accepted [plane fluctuation theorem](plane-susceptibility-fluctuation.md) gives

\[
\omega_{N,s}
=\left\|\frac{U_{N,s}}{\mathcal V_{N,s}}-1\right\|_{L^2(P_s)}
\le\frac{T_N}{v_0m}
=O_{\beta,K}\!\left(m^{-1/2}[1+\log m]^{3/2}\right).
\tag{E17}
\]

Set \(Q=P_t\) in (E13) or (E16). Both laws are the actual uniform physical endpoint observations, and their finite-source densities are mutually absolutely continuous. This proves (E1), and its interior version, for the actual function \(U_{N,s}\). Exchanging the roles of \(s,t\) gives the other transported susceptibility.

More generally, for an integer \(h\) with \(0\le h<N\), observe the complete physical slab \(\mathscr S_h\), and write \(P_{N,h,u}\), \(U_{N,h,u}\) for its actual laws and susceptibilities. The accepted [slab fluctuation theorem](slab-susceptibility-fluctuation.md) gives

\[
\omega_{N,h,s}
\le\frac{T_{N,h}^{\rm slab}}{v_0m}.
\tag{E18}
\]

Consequently the exact complete-slab endpoint estimate is

\[
\boxed{\quad
P_{N,h,t}\left|\frac{U_{N,h,s}}{\mathcal V_{N,s}}-1\right|
\le\frac{4C_{\rm sq}}{v_0}\mathfrak h_N
D(P_{N,h,t}\Vert P_{N,h,s})
+\sqrt3\,e^{\lambda_N}\frac{T_{N,h}^{\rm slab}}{v_0m}.
\quad}
\tag{E19}
\]

For an interior defining amplitude, replace its first coefficient by \(4C_\delta/v_0\) and \(\lambda_N\) by \(\lambda_\delta\). These conclusions also hold for finite observed subsets using their accepted matching-law fluctuation bounds.

At fixed \(h\), the last term has the rate in (E17). If the integer thickness obeys

\[
0\le h=h(N)\le\gamma\log m,\qquad
0\le\gamma<\frac1{8\beta},
\tag{E20}
\]

the accepted explicit slab constant gives

\[
\frac{T_{N,h}^{\rm slab}}{v_0m}
=O_{\beta,K,\gamma}\!\left(
m^{-1/2+4\beta\gamma}[1+\log m]^{3/2}
\right)\longrightarrow0.
\tag{E21}
\]

Indeed its exponential thickness factor is \(e^{4\beta h}\); the remaining Fisher and projected-score terms have at most the displayed size when \(h=O(\log m)\). This identifies the thickness condition independently of the comparison density.

## Actual endpoint amplitude window

The accepted [endpoint entropy theorem](tilted-slab-response.md), equations (6)–(7), supplies an explicit bound for these same physical slab laws. Use exactly its constant \(W_{N,h}\), and put

\[
d=|t-s|,\qquad
\varepsilon_{\rm inf}=W_{N,h}d^2,\qquad
A=2C_Emd^2.
\]

When \(0<d\le1/3\) and \(\varepsilon_{\rm inf}\le1/(4e)\), both entropy directions have sum at most

\[
\mathcal J_{N,h}(d)
:=
\varepsilon_{\rm inf}
\left[8+5A+4\log\frac1{4\varepsilon_{\rm inf}}\right].
\tag{E22}
\]

The case \(d=0\) has zero entropy. Equation (E19) therefore holds with its entropy replaced by \(\mathcal J_{N,h}(d)\). For the thickness regime (E20), including the complete plane and every fixed slab, \(W_{N,h}=O_{\beta,K,\gamma}(\log m)\).

First allow arbitrary admissible endpoint amplitudes, including saturation. If

\[
\boxed{\quad
md_N^4[\log m]^2\longrightarrow0,
\quad}
\tag{E23}
\]

then \(\mathfrak h_N\mathcal J_{N,h}(d_N)\to0\). To check the logarithmic entropy term as well, (E23) gives \(\varepsilon_{\rm inf}=o(m^{-1/2})\). Thus
\(\varepsilon_{\rm inf}\log(1/\varepsilon_{\rm inf})\log m\to0\), while
\(\varepsilon_{\rm inf}A\log m=O(md_N^4[\log m]^2)\to0\).
The remaining term is smaller. All smallness conditions in (E22) hold eventually. Equations (E19)–(E21) prove

\[
\boxed{\quad
P_{N,h,t_N}\left|
\frac{U_{N,h,s_N}}{\mathcal V_{N,s_N}}-1\right|
\longrightarrow0,
\qquad
P_{N,h,s_N}\left|
\frac{U_{N,h,t_N}}{\mathcal V_{N,t_N}}-1\right|
\longrightarrow0.
\quad}
\tag{E24}
\]

The conclusions are uniform over all admissible amplitude pairs whose separation is bounded by a sequence satisfying (E23). For the plane, this includes \(d_N=o(N^{-1/4}[\log N]^{-1/2})\).

If both endpoints stay in a fixed interval \([\delta,1-\delta]\), apply (E16) in the two directions. The accepted entropy-continuity theorem already gives \(\mathcal J_{N,h}(d_N)\to0\) under

\[
\boxed{\quad
md_N^4\log m\longrightarrow0.
\quad}
\tag{E25}
\]

Thus the same actual absolute transported convergence (E24) holds throughout that full earlier entropy window, including \(d_N=o((N\log N)^{-1/4})\) for the plane. A one-direction version only requires its defining susceptibility baseline to stay interior.

The conclusion (E24) controls the absolute error. In particular \(P_t(U_s)/\mathcal V_s\to1\), with the original \(s\)-susceptibility retained. This is an actual endpoint statement in a much wider shrinking window than the separate density-moment criterion \(md_N^2=O(\log m)\).

## Endpoint density refinement

The density argument below reaches the opposite endpoint through a quantitative actual likelihood moment, including saturated source amplitudes. It is retained both for an explicit density estimate and for the higher-moment application. Its order-two cancellation window has \(N|t-s|^2\) bounded by a small multiple of \(\log N\), which is narrower than the entropy-transport windows (E23) and (E25).

For independent use, its physical notation is restated. It agrees with (E2)–(E4); in particular \(\mathfrak h_N\) is the same harmonic factor, and \(v_N^{\min}=v_0m\). The density proof uses finite-volume outward couplings only as an auxiliary comparison. It assumes neither a canonical physical law at amplitude \(2t-s\) nor an infinite enhanced-line state.

### Density source and constant

Let \(\beta=\beta_c\), \(K=K_{\rm IR}\), \(N\in\mathbb Z_{\ge1}\), and use the actual reflected segment family

\[
X_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)},\qquad
B_N=2\beta\sum_{i=-N}^N X_i,
\qquad
\mu_{N,\theta}=\frac{e^{\theta B_N}}{\mu_0e^{\theta B_N}}\mu_0,
\quad 0\le\theta\le1.
\tag{D1}
\]

The baseline \(\mu_0\) is the prescribed straight twist. Its selected coupling is \(-\beta\), so every actual endpoint has selected coupling \(-\beta+2\beta\theta\) and remains critically dominated. Every source in (D1) is finite and bounded. Put

\[
m=2N+1,\qquad
b=\max\{1,2K\},\qquad
q^2=\frac{\pi^2}{3}-1,
\qquad
\mathfrak h_N=2\sum_{j=1}^{N+1}\frac1j-1.
\tag{D2}
\]

For \(d=|t-s|\), define

\[
\eta_N(d)=8\beta b \mathfrak h_N d,
\qquad
\mathfrak D_N(d)=
\frac{8\beta^2b^2q^2m d^2}{[1-\eta_N(d)]^2},
\quad \eta_N(d)<1.
\tag{D3}
\]

**Endpoint density theorem.** Whenever (D3) is defined, both directions satisfy

\[
\boxed{
D_2(\mu_{N,t}\Vert\mu_{N,s}),\quad
D_2(\mu_{N,s}\Vert\mu_{N,t})
\le\mathfrak D_N(d).
}
\tag{D4}
\]

The same bound holds after restriction to any spin observation sigma-field, finite or infinite. If \(P_s,P_t\) are those restrictions, their actual likelihood ratio therefore obeys

\[
\left\|\frac{dP_t}{dP_s}\right\|_{L^2(P_s)}
\le e^{\mathfrak D_N(d)/2},
\qquad
\chi^2(P_t\Vert P_s)\le e^{\mathfrak D_N(d)}-1,
\tag{D5}
\]

and likewise with \(s,t\) exchanged. This includes \(s=0\) or \(t=1\), or the reversed directions at those endpoints. Smallness of \(d\log N\) is required; an admissible doubled amplitude is not.

### Weighted finite-source proof

Use the accepted [weighted line comparison](weighted-line-response.md), equations (2)–(9), for the physical coupling increment

\[
g_i=2\beta(t-s)\mathbf1_{\{-N,\ldots,N\}}(i).
\]

On the doubled row-endpoint space, let \(\mathcal H(g)\) and \(r(g)\) be the Hilbert–Schmidt and operator norms of
\(\sqrt{|g_i g_j|}G_c(x_i^\alpha,x_j^\gamma)\).
The established weighted bound and a direct finite-row Schur estimate give

\[
\mathcal H(g)^2\le16\beta^2b^2q^2m d^2,
\qquad
r(g)\le4\beta b \mathfrak h_N d.
\tag{D6}
\]

For the second estimate, each propagator is at most \(b/(1+|i-j|)\), and there are two endpoint labels. The maximum finite row sum is

\[
\max_{-N\le i\le N}\sum_{j=-N}^N\frac1{1+|i-j|}
=2\sum_{j=1}^{N+1}\frac1j-1=\mathfrak h_N.
\]

Indeed the sum at row \(i\) equals \(H_{N+i+1}+H_{N-i+1}-1\), maximized at zero by concavity of the harmonic sums. Multiplication by \(2b|g_i|\) proves the Schur bound. In particular \(\mathfrak h_N\le1+2\log(N+1)\).

Work first in a finite free box with the baseline couplings of \(\mu_{N,s}\). Write

\[
Y=(t-s)B_N,\qquad
\psi_\Lambda(\lambda)=\log\mu_{N,s}^{\Lambda}(e^{\lambda Y}).
\]

For a fixed \(\alpha>1\) with \(\alpha r(g)<1\), the weighted outward comparison gives

\[
0\le\psi_\Lambda''(\lambda)
\le\frac{\mathcal H(g)^2}{2[1-\alpha r(g)]^2},
\qquad 0\le\lambda\le\alpha.
\tag{D7}
\]

Here \(\lambda>1\) may produce couplings outside the critically dominated interval. Those are only auxiliary finite-volume couplings, covered by the positive weighted comparison. The actual source endpoints at \(\lambda=0,1\) remain admissible.

For any twice differentiable convex \(\psi\) with \(\psi(0)=0\),

\[
\begin{aligned}
\psi(\alpha)-\alpha\psi(1)
={}&(\alpha-1)\int_0^1v\psi''(v)\,dv
+\int_1^\alpha(\alpha-v)\psi''(v)\,dv.
\end{aligned}
\]

The two nonnegative kernels have total integral \(\alpha(\alpha-1)/2\). Therefore (D7) proves

\[
D_\alpha(\mu_{N,t}^{\Lambda}\Vert\mu_{N,s}^{\Lambda})
\le\frac{\alpha\mathcal H(g)^2}{4[1-\alpha r(g)]^2}.
\tag{D8}
\]

The finite-source likelihood expression, rather than a canonical outward state, is what passes to full space: for fixed \(N,s,t,\alpha\), both \(e^{Y}\) and \(e^{\alpha Y}\) are bounded cylinder observables in the original admissible baseline. Their expectations converge under free-volume exhaustion. The normalized bounded local tilt at the actual endpoint identifies \(\mu_{N,t}\). Thus (D8) passes to the actual complete-configuration laws. The same argument with baseline \(t\) and increment \(-g\) gives its reverse orientation, since the weighted norms are unchanged.

Take \(\alpha=2\) and use (D6). The condition \(2r(g)<1\) is ensured by \(\eta_N(d)<1\), and the resulting constant is exactly (D3)–(D4). For any observed sigma-field, its density is the conditional expectation of the full likelihood ratio. Conditional Jensen bounds its second moment by the full one, proving (D5) without a plane factorization assumption. The case \(d=0\) is interpreted directly, with identical endpoint laws and zero divergence.

### Variance refinement

The accepted weighted third-derivative estimate gives a sharper budget under the stronger smallness condition \(\eta_N(d)\le1/4\). Set

\[
c_3=(2\beta)^3C_{\rm sum}(2b),
\qquad
C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K^2\right),
\qquad
\mathcal V_{N,u}=\operatorname{Var}_{\mu_{N,u}}B_N.
\tag{D8a}
\]

Here \(C_{\rm sum}(2b)\) is the explicit inherited raw-row third-cumulant constant used in [weighted-line-response.md, (16)](weighted-line-response.md). The row potential of this increment is \(a(g)=2\beta d \mathfrak h_N\). Thus \(4ba(g)\lambda\le1/2\) for every \(0\le\lambda\le2\) when \(\eta_N(d)\le1/4\), and that accepted estimate gives \(|\psi_\Lambda'''(\lambda)|\le c_3m d^3\). The same bounded fixed-source passage as above applies.

The second derivative consequently differs from \(d^2\mathcal V_{N,s}\) by at most \(c_3m d^3\lambda\). Integrate this bound against the two positive kernels preceding (D8). Their first moment divided by \(\alpha-1\) is \(\alpha(\alpha+1)/6\). For every \(1<\alpha\le2\),

\[
\boxed{
\left|D_\alpha(\mu_{N,t}\Vert\mu_{N,s})
-\frac\alpha2d^2\mathcal V_{N,s}\right|
\le\frac{\alpha(\alpha+1)}6c_3m d^3.
}
\tag{D8b}
\]

The reverse formula uses its own baseline variance \(\mathcal V_{N,t}\). In particular the remainder coefficient is one at \(\alpha=2\). The two-sided expansion (D8b) concerns the complete physical laws. Restriction gives only its upper bound for an observed law, not an expansion with observed Fisher information.

The established row variance bound \(\mathcal V_{N,u}\le C_E m\) gives the common observed upper budget

\[
D_\alpha(P_t\Vert P_s),\ D_\alpha(P_s\Vert P_t)
\le\widehat{\mathfrak D}_{N,\alpha}(d)
:=\frac\alpha2 C_E m d^2
+\frac{\alpha(\alpha+1)}6c_3m d^3,
\quad 1<\alpha\le2,\quad\eta_N(d)\le\tfrac14.
\tag{D8c}
\]

Consequently every order-two transport conclusion below remains valid with \(\mathfrak D_N\) replaced by the smaller of that budget and \(\widehat{\mathfrak D}_{N,2}=C_E m d^2+c_3m d^3\), whenever the stronger smallness condition holds. No additional physical field extension is required.

### Actual complete-plane transport

Let \(\mathscr P\) observe every physical spin at \(z=0\), and set

\[
P_u=\mu_{N,u}|_{\mathscr P},\qquad
U_{N,u}=\operatorname{Var}_{\mu_{N,u}}(B_N\mid\mathscr P),
\qquad
\mathcal V_{N,u}=\operatorname{Var}_{\mu_{N,u}}B_N.
\tag{D9}
\]

The accepted [plane susceptibility theorem](plane-susceptibility-fluctuation.md), equations (3)–(8), supplies its explicit \(T_N\), uniform in \(u\), with

\[
\|U_{N,u}-P_uU_{N,u}\|_{L^2(P_u)}\le T_N,
\qquad
\|U_{N,u}-\mathcal V_{N,u}\|_{L^2(P_u)}\le T_N,
\]

\[
T_N=O_{\beta,K}(\sqrt N[1+\log(2N)]^{3/2}).
\tag{D10}
\]

The same statements hold for any finite plane observation. All finite-source endpoint laws are equivalent, so the conditional variance computed under \(s\) has a well-defined version under the other endpoint \(t\).

Combining (D5) with centered Cauchy–Schwarz gives the actual opposite-endpoint bound

\[
\boxed{
|P_t(U_{N,s})-P_s(U_{N,s})|
\le T_N\sqrt{e^{\mathfrak D_N(d)}-1}.
}
\tag{D11}
\]

This transports the function \(U_{N,s}\); it is not replaced by \(U_{N,t}\). Its reverse counterpart transports \(U_{N,t}\) under \(P_s\).

Put

\[
c_*=\operatorname{sech}^2(6\beta),\qquad
v_N^{\min}=2\beta^2c_*m.
\]

The accepted row lower-variance bound gives \(\mathcal V_{N,u}\ge v_N^{\min}\). Direct Cauchy–Schwarz against the density, using the second norm in (D10), gives

\[
\boxed{
\left|\frac{P_t(U_{N,s})}{\mathcal V_{N,s}}-1\right|
\le\frac{T_N}{v_N^{\min}}e^{\mathfrak D_N(d)/2}.
}
\tag{D12}
\]

A version that keeps the exact matching-law Fisher loss is

\[
\left|\frac{P_t(U_{N,s})}{\mathcal V_{N,s}}-1\right|
\le\frac{I_N(s)+T_N\sqrt{e^{\mathfrak D_N(d)}-1}}
{v_N^{\min}},
\qquad I_N(s)\le4L_N,
\tag{D13}
\]

where \(L_N=\beta^2[1+(4\pi^2/3)K^2+8K^2\log(2N)]\). This follows from total variance \(P_sU_{N,s}=\mathcal V_{N,s}-I_N(s)\), not equality between conditional and unconditional susceptibility. Equations (D11)–(D13) hold with the endpoints exchanged as well.

### Explicit cancellation window

For any fixed \(\epsilon>0\), the finite criterion

\[
\eta_N(d)<1,
\qquad
\mathfrak D_N(d)\le(1-\epsilon)\log m
\tag{D14}
\]

implies, uniformly in all admissible endpoint amplitudes,

\[
\left|\frac{P_t(U_{N,s})}{\mathcal V_{N,s}}-1\right|,
\quad
\left|\frac{P_s(U_{N,t})}{\mathcal V_{N,t}}-1\right|
=O_{\beta,K}(m^{-\epsilon/2}[1+\log m]^{3/2}).
\tag{D15}
\]

For a convenient asymptotic sufficient regime, let

\[
md_N^2\le\gamma\log m,
\qquad
0\le\gamma<\frac1{8\beta^2b^2q^2}.
\tag{D16}
\]

Then \(\eta_N(d_N)=O((\log m)^{3/2}/\sqrt m)\to0\), and
\(\mathfrak D_N(d_N)\le[8\beta^2b^2q^2\gamma+o(1)]\log m\).
A fixed positive margin in (D14) eventually follows. Thus (D15) proves actual endpoint cancellation in this regime, including pairs that approach either saturated amplitude. The bound is relative to the extensive \(\mathcal V_{N,s}\); it is not an absolute logarithmic susceptibility error.

Using the refined order-two budget (D8c), the same conclusion holds under \(md_N^2\le\gamma\log m\) for any fixed \(\gamma<1/C_E\). Indeed \(\eta_N(d_N)\to0\) and \(md_N^3=O((\log m)^{3/2}/\sqrt m)\to0\), so \(\widehat{\mathfrak D}_{N,2}\le(C_E\gamma+o(1))\log m\). The exact budget condition (D14) is then applied with this permitted replacement.

### Complete-slab consequence

The density theorem (D4)–(D5) is independent of the observation. For the actual slab \(|z|\le h<N\), with \(h\in\mathbb Z_{\ge0}\), use its conditional susceptibility \(U_{N,h,u}\) and the explicit matching-law constant \(T_{N,h}^{\rm slab}\) from [slab-susceptibility-fluctuation.md](slab-susceptibility-fluctuation.md), equations (4)–(6). The same proof gives

\[
|P_{N,h,t}(U_{N,h,s})-P_{N,h,s}(U_{N,h,s})|
\le T_{N,h}^{\rm slab}\sqrt{e^{\mathfrak D_N(d)}-1},
\]

\[
\boxed{
\left|\frac{P_{N,h,t}(U_{N,h,s})}{\mathcal V_{N,s}}-1\right|
\le\frac{T_{N,h}^{\rm slab}}{v_N^{\min}}
 e^{\mathfrak D_N(d)/2}.
}
\tag{D17}
\]

These are again actual endpoint directions. At fixed \(h\), criterion (D14) gives the same vanishing rate as (D15), with a constant also depending on \(h\). More generally, if

\[
\eta_N(d)<1,
\qquad
8\beta h+\mathfrak D_N(d)\le(1-\epsilon)\log m,
\tag{D18}
\]

then the accepted slab constant is at most
\(C_{\beta,K}e^{4\beta h}\sqrt m[1+\log m]^{3/2}\)
for all sufficiently large \(N\) in this regime. Substitution in (D17) gives the rate in (D15). Indeed (D18) forces \(h=O_\beta(\log m)\), so the remaining Fisher and score-moment terms in that accepted constant have at most this displayed size. No polynomial-in-thickness bound outside this regime is claimed.

## Transport comparison

The entropy estimate (E13), and its interior version (E16), control an absolute first moment of the normalized susceptibility under the actual opposite endpoint. Combined with the known directed entropy, they give (E24) under \(md_N^4(\log m)^2\to0\), including saturated amplitudes; a fixed interior margin removes one logarithm through (E25). The same conclusions hold for the stated fixed or logarithmically growing slabs. This does not improve the entropy theorem inserted in (E22).

The density bound (D8c) has a separate higher-moment role. The [complete-plane higher-moment theorem](plane-susceptibility-higher-moment.md#opposite-uniform-endpoint) combines it with its matching-law \(L^p\) susceptibility estimate by Hölder. For every fixed \(1\le r<\infty\), it proves

\[
\frac{U_{N,s_N}}{\mathcal V_{N,s_N}}\longrightarrow1
\quad\text{in }L^r(P_{t_N}),
\qquad
md_N^2\le\gamma\log m,
\quad 0\le\gamma<\frac2{C_E},
\]

and the reversed endpoint statement. Its proof chooses a fixed density exponent \(1<\alpha\le2\) with \(\alpha C_E\gamma/2<1\), using the complete-law variance expansion only for an observed upper bound. That companion retains the full Hölder proof. This all-finite-moment conclusion has the narrower amplitude scale and is not promoted to the broader first-moment entropy window here.

## Scope

All transported susceptibilities keep the Gibbs law in which their conditional variances were computed. The comparison laws in (E19), (E24), (D11), and (D17) are the actual opposite uniform endpoint observations. The previously established mixed-source law is a different comparison law; its fixed-amplitude transport results are not substituted for these endpoint statements.

The conditional exponential-square proof is carried out directly in the canonical law using a bounded finite source and conditional Jensen. Its small exponential remainder comes from the actual matching-law fluctuation; no conditional susceptibility is replaced by a matching-law expectation. The density proof separately passes bounded fixed-source moments from finite-volume outward comparisons in an original admissible baseline, and its two-sided variance expansion (D8b) is asserted only for complete physical laws.

The logarithmic cost in entropy transport is absent only when the defining amplitude has fixed room for admissible tilts in both directions. Neither proof establishes fixed-strength uniform-endpoint transport, a logarithmic bound on the absolute unnormalized susceptibility error, a homogeneous infinite-source conditional variance, or a density for an entire infinite line change. The logarithmic complete-slab endpoint entropy target, full mesh convergence, non-Gaussian bulk law, and conformal covariance remain unresolved.

## Review

The full [entropy source](../msg/entropy-susceptibility-transfer.md) passed both its [primary independent actual-file review](../msg/entropy-susceptibility-transfer-review.md) and [second independent review](../msg/entropy-susceptibility-transfer-second-review.md), covering all twenty-five equations. The full [density source](../msg/endpoint-density-susceptibility-transfer.md) passed its [independent actual-file review](../msg/endpoint-density-susceptibility-transfer-review.md), including the subsequently saved variance refinement. The coordinating lattice-response author read the complete sources and reviews before authorizing this consolidation; the research lead also reconstructed the stronger entropy argument and its exact inherited endpoint-entropy input.

This canonical text retains both complete proofs, with equation prefixes E and D and destination-relative links. The separate [higher-moment companion](plane-susceptibility-higher-moment.md) has its own completed source and canonical audits. The [independent actual-canonical review](../msg/endpoint-susceptibility-transfer-review.md) subsequently passed all forty-six formulas, both complete proof bodies, equation references, the companion comparison, and scope without correction. The author read the complete report. No shared navigation file, old pointer, numerical scan, or commit was changed in preparing this theorem.
