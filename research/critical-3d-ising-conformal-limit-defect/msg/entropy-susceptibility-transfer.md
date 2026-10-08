# Entropy transport of the actual conditional susceptibility

Research date: 2026-10-08. This derivation controls the actual conditional susceptibility computed at one uniform source amplitude and observed under the opposite uniform endpoint. It combines the established physical row concentration and matching-law susceptibility fluctuation with an exponential entropy inequality. In particular, for the complete plane,

\[
P_t\left|\frac{U_{N,s}}{\mathcal V_{N,s}}-1\right|
\le C_{\beta,K}\log(2N+1)\,D(P_t\Vert P_s)
+C_{\beta,K}\frac{[1+\log(2N)]^{3/2}}{\sqrt N}.
\tag{1}
\]

Here \(U_{N,s}\) is the conditional variance defined in the actual \(s\)-state, and \(\mathcal V_{N,s}\) is its unconditional source variance. If \(s\) stays a fixed positive distance from the amplitude endpoints, the logarithmic entropy factor in (1) can be replaced by a model constant depending on that distance.

The accepted endpoint entropy bound then proves transported absolute bulk-susceptibility cancellation whenever \(N|t-s|^4[\log(2N)]^2\to0\), uniformly including saturated amplitudes. For baselines in a fixed interior interval, the earlier full entropy-continuity window \(N|t-s|^4\log(2N)\to0\) suffices. Both conclusions extend to fixed slabs and to a stated logarithmic thickness range. They concern relative susceptibility errors; no new logarithmic endpoint entropy theorem is claimed.

## Actual source and observation

Let \(N\ge1\) be an integer, \(m=2N+1\), \(\beta=\beta_c\), and use the actual reflected finite source

\[
B_N=2\beta\sum_{i=-N}^{N}X_i,\qquad
X_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)},\qquad
\mu_{N,s}=\frac{e^{sB_N}}{\mu_0(e^{sB_N})}\mu_0,
\quad 0\le s\le1.
\tag{2}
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
\tag{3}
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
\tag{4}
\]

The accepted row variance bounds give \(v_0m\le\mathcal V\le C_Em\). Also \(|\mathsf X|\le4\beta m\), and \(\mathfrak h_N=O(\log m)\).

## Exponential square of the physical row score

Use the accepted [weighted row concentration](../work/weighted-line-response.md#finite-positive-comparison), equations (3), (10), and (11), for the physical coefficient vector \(d_i=2\beta\mathbf1_{\{-N,\ldots,N\}}(i)\). Its weighted propagator norms satisfy

\[
H(d)\le4\beta bq\sqrt m,\qquad
r(d)\le4\beta b\mathfrak h_N.
\tag{5}
\]

The first is the Hilbert–Schmidt bound. For the second, each doubled-endpoint row has two propagators per longitudinal index, and the maximum of \(\sum_{j=-N}^{N}(1+|i-j|)^{-1}\) is \(\mathfrak h_N\). Thus the weighted Schur estimate gives exactly (5).

The concentration input is already valid in the actual canonical signed background:

\[
\mu\bigl(|\mathsf X|>H(d)\sqrt t+r(d)t\bigr)\le2e^{-t},
\qquad t>0.
\tag{6}
\]

For \(x>0\), choose
\(t=\min\{x^2/[4(4\beta bq)^2m],\,x/[2(4\beta b)\mathfrak h_N]\}\).
Then the threshold in (6) is at most \(x\). On the entire possible range \(x\le4\beta m\), this gives

\[
\begin{aligned}
\mu(|\mathsf X|>x)
&\le2\exp\!\left[
-\min\left\{\frac{x^2}{64\beta^2b^2q^2m},
\frac{x}{8\beta b\mathfrak h_N}\right\}\right]\\
&\le2\exp\!\left[-\frac{x^2}{C_{\rm sq}m\mathfrak h_N}\right].
\end{aligned}
\tag{7}
\]

Indeed \(x/(8\beta b\mathfrak h_N)\ge x^2/(32\beta^2bm\mathfrak h_N)\), and \(C_{\rm sq}\ge32\beta^2b\). For \(x>4\beta m\) the event is empty, so the last inequality holds for all \(x\ge0\).

Integrating this global square tail proves the explicit bound

\[
\boxed{\quad
\mu\exp\!\left(\frac{\mathsf X^2}{2C_{\rm sq}m\mathfrak h_N}\right)\le3.
\quad}
\tag{8}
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
\tag{9}
\]

Set

\[
\lambda_N=\frac{v_0}{4C_{\rm sq}\mathfrak h_N}.
\tag{10}
\]

By conditional Jensen, (8), and \(\mathcal V\ge v_0m\),

\[
P e^{2\lambda_N U/\mathcal V}
\le\mu e^{2\lambda_N\mathsf X^2/\mathcal V}
\le3.
\]

Since \(|Z|\le U/\mathcal V+1\), this implies

\[
P e^{2\lambda_N|Z|}\le3e^{2\lambda_N}.
\tag{11}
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
\tag{12}
\]

In particular, the right side is \(o(\lambda_N)\) whenever the matching-law relative susceptibility fluctuation tends to zero.

Let \(Q\ll P\) be any actual comparison law with finite \(D(Q\Vert P)\). The entropy variational inequality applied to \(\lambda_N|Z|\), followed by (12), proves

\[
\boxed{\quad
Q|Z|
\le\frac{4C_{\rm sq}}{v_0}\mathfrak h_N D(Q\Vert P)
+\sqrt3\,e^{\lambda_N}\omega.
\quad}
\tag{13}
\]

For completeness, the variational inequality follows from Jensen under \(Q\):
\(QF-D(Q\Vert P)=Q\log(e^F/(dQ/dP))\le\log Pe^F\).
All observables here are bounded at fixed \(N\). The constants in (13) come from the actual critical row estimate and the lower physical source variance, rather than an unverified tail assumption.

## Interior source amplitude

There is no logarithmic loss if the defining baseline obeys \(s\in[\delta,1-\delta]\) for some fixed \(0<\delta\le1/2\). Tilting by \(e^{a\mathsf X}\) changes the actual source amplitude to \(s+a\), so it remains admissible for every \(|a|\le\delta\). The accepted physical row covariance bound consequently gives

\[
\log\mu e^{a\mathsf X}\le\tfrac12 C_Em a^2,
\qquad |a|\le\delta.
\tag{14}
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
\tag{15}
\]

The preceding tail is at most \(2e^{-x^2/(C_\delta m)}\) on its whole support, so
\(\mu e^{\mathsf X^2/(2C_\delta m)}\le3\).
The calculation (9)–(13), with \(C_{\rm sq}\mathfrak h_N\) replaced by \(C_\delta\), now proves

\[
\boxed{\quad
Q\left|\frac U{\mathcal V}-1\right|
\le\frac{4C_\delta}{v_0}D(Q\Vert P)
+\sqrt3\,e^{\lambda_\delta}\omega,
\qquad s\in[\delta,1-\delta].
\quad}
\tag{16}
\]

Only the defining baseline \(s\) is required to be interior for this direction. To use (16) for both transported endpoint susceptibilities, both corresponding defining amplitudes must lie in that fixed interior interval.

## Complete plane and slab

For the complete plane, let \(P_u=\mu_{N,u}|_{\mathscr P}\) and \(U_{N,u}=\operatorname{Var}_{\mu_{N,u}}(B_N\mid\mathscr P)\). The accepted [plane fluctuation theorem](../work/plane-susceptibility-fluctuation.md) gives

\[
\omega_{N,s}
=\left\|\frac{U_{N,s}}{\mathcal V_{N,s}}-1\right\|_{L^2(P_s)}
\le\frac{T_N}{v_0m}
=O_{\beta,K}\!\left(m^{-1/2}[1+\log m]^{3/2}\right).
\tag{17}
\]

Set \(Q=P_t\) in (13) or (16). Both laws are the actual uniform physical endpoint observations, and their finite-source densities are mutually absolutely continuous. This proves (1), and its interior version, for the actual function \(U_{N,s}\). Exchanging the roles of \(s,t\) gives the other transported susceptibility.

More generally, for an integer \(h\) with \(0\le h<N\), observe the complete physical slab \(\mathscr S_h\), and write \(P_{N,h,u}\), \(U_{N,h,u}\) for its actual laws and susceptibilities. The accepted [slab fluctuation theorem](../work/slab-susceptibility-fluctuation.md) gives

\[
\omega_{N,h,s}
\le\frac{T_{N,h}^{\rm slab}}{v_0m}.
\tag{18}
\]

Consequently the exact complete-slab endpoint estimate is

\[
\boxed{\quad
P_{N,h,t}\left|\frac{U_{N,h,s}}{\mathcal V_{N,s}}-1\right|
\le\frac{4C_{\rm sq}}{v_0}\mathfrak h_N
D(P_{N,h,t}\Vert P_{N,h,s})
+\sqrt3\,e^{\lambda_N}\frac{T_{N,h}^{\rm slab}}{v_0m}.
\quad}
\tag{19}
\]

For an interior defining amplitude, replace its first coefficient by \(4C_\delta/v_0\) and \(\lambda_N\) by \(\lambda_\delta\). These conclusions also hold for finite observed subsets using their accepted matching-law fluctuation bounds.

At fixed \(h\), the last term has the rate in (17). If the integer thickness obeys

\[
0\le h=h(N)\le\gamma\log m,\qquad
0\le\gamma<\frac1{8\beta},
\tag{20}
\]

the accepted explicit slab constant gives

\[
\frac{T_{N,h}^{\rm slab}}{v_0m}
=O_{\beta,K,\gamma}\!\left(
m^{-1/2+4\beta\gamma}[1+\log m]^{3/2}
\right)\longrightarrow0.
\tag{21}
\]

Indeed its exponential thickness factor is \(e^{4\beta h}\); the remaining Fisher and projected-score terms have at most the displayed size when \(h=O(\log m)\). This identifies the thickness condition independently of the comparison density.

## Actual endpoint amplitude window

The accepted [endpoint entropy theorem](../work/tilted-slab-response.md), equations (6)–(7), supplies an explicit bound for these same physical slab laws. Use exactly its constant \(W_{N,h}\), and put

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
\tag{22}
\]

The case \(d=0\) has zero entropy. Equation (19) therefore holds with its entropy replaced by \(\mathcal J_{N,h}(d)\). For the thickness regime (20), including the complete plane and every fixed slab, \(W_{N,h}=O_{\beta,K,\gamma}(\log m)\).

First allow arbitrary admissible endpoint amplitudes, including saturation. If

\[
\boxed{\quad
md_N^4[\log m]^2\longrightarrow0,
\quad}
\tag{23}
\]

then \(\mathfrak h_N\mathcal J_{N,h}(d_N)\to0\). To check the logarithmic entropy term as well, (23) gives \(\varepsilon_{\rm inf}=o(m^{-1/2})\). Thus
\(\varepsilon_{\rm inf}\log(1/\varepsilon_{\rm inf})\log m\to0\), while
\(\varepsilon_{\rm inf}A\log m=O(md_N^4[\log m]^2)\to0\).
The remaining term is smaller. All smallness conditions in (22) hold eventually. Equations (19)–(21) prove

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
\tag{24}
\]

The conclusions are uniform over all admissible amplitude pairs whose separation is bounded by a sequence satisfying (23). For the plane, this includes \(d_N=o(N^{-1/4}[\log N]^{-1/2})\).

If both endpoints stay in a fixed interval \([\delta,1-\delta]\), apply (16) in the two directions. The accepted entropy-continuity theorem already gives \(\mathcal J_{N,h}(d_N)\to0\) under

\[
\boxed{\quad
md_N^4\log m\longrightarrow0.
\quad}
\tag{25}
\]

Thus the same actual absolute transported convergence (24) holds throughout that full earlier entropy window, including \(d_N=o((N\log N)^{-1/4})\) for the plane. A one-direction version only requires its defining susceptibility baseline to stay interior.

The conclusion (24) controls the absolute error. In particular \(P_t(U_s)/\mathcal V_s\to1\), with the original \(s\)-susceptibility retained. This is an actual endpoint statement in a much wider shrinking window than the separate density-moment criterion \(md_N^2=O(\log m)\).

## Scope and review

The substantive new step is the exponential-square bound (8) for the actual finite row score, including saturated amplitudes, followed by the conditional-Jensen and \(L^2\) estimate (12). The physical row bound supplies exponential integrability of the conditional susceptibility; its matching-law fluctuation then makes the exponential remainder small enough for entropy transport. The larger conditional-cosh probe and higher-moment theorem are not needed here.

No transported expectation is replaced by a matching-law one. The known actual endpoint relative entropy is inserted with its correct direction. The logarithmic boundary cost is absent only when the defining amplitude has fixed room for admissible tilts in both directions.

This result adds susceptibility transport to the already established entropy-continuity window; it does not enlarge that entropy window, prove a fixed-strength endpoint limit, or bound the transported absolute susceptibility error by \(O(\log N)\). The remaining logarithmic complete-slab endpoint entropy target and full three-dimensional critical bulk limit are unresolved.

The independent [primary actual-file review](entropy-susceptibility-transfer-review.md) and [second actual-file review](entropy-susceptibility-transfer-second-review.md) both passed all twenty-five equations, constants, entropy directions, interior qualifications, and endpoint windows without a correction. The source author read both complete reports, and the coordinating lattice-response author independently read and reconstructed the complete actual source. Its input theorems were used at their stated interfaces without rerunning their proofs. No canonical theorem, navigation file, old verification, numerical scan, or commit is changed.

The complete entropy proof has been consolidated into [the canonical endpoint susceptibility theorem](../work/endpoint-susceptibility-transfer.md), where its equations are labeled (E1)–(E25). The source author read that actual canonical entropy section and its comparison and scope paragraphs, then confirmed equivalence with this reviewed source: only the title, equation prefixes, dependency links, and consolidation bridge were adapted. This author promotion check passed without a correction. The separate density proof is retained in the same canonical file. The final [independent complete canonical review](endpoint-susceptibility-transfer-review.md) passed all forty-six formulas, both complete proof bodies, equation references, and scope without a correction; the source author read that complete report.
