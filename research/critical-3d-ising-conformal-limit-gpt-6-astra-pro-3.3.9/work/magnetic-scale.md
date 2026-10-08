# A fixed-fraction magnetic radius on many real scales

Ising 3.3.9. Research date: 2026-10-09, Asia/Shanghai. Read-only baseline: 27f594bc58edea146ca5e5fe31786d3809807ef5. This note refines the scale choice in [the real-response theorem](real-response.md), without assuming a critical exponent.

## Result

Fix one nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\). The actual source is \(M_N=\sum_xf(x/N)\sigma_x\), for all real \(N>0\), in the prescribed critical infinite free state. Normalized quantities below are defined only when \(V_N>0\), which holds for every sufficiently large real \(N\) by the positive plateau of \(f\). Write

\[
V_N=E M_N^2,\quad W_N=\sum_xf(x/N),\quad
K_N=-\kappa_4(M_N)/V_N^2,
\]

\[
C_R(N)=\sum_{x,y}f(x/N)f(y/N)Q_R(y-x),\qquad
Q_R(z)=\mathbf1_{\Lambda_R}(z)
\langle\sigma_0\sigma_z\rangle_{\Lambda_R,\beta_c,0}^{\mathrm f}.
\tag{1}
\]

The main note denotes this \(C_R(N)\) by \(B_R(w_N)\). It is the local response slope; the upper magnetic intercept is \(W_Nb_R\), with \(b_R=\langle\sigma_0\rangle^+_{\Lambda_R,\beta_c,0}\).

**Theorem.** For every \(0<\eta<2/3\), there are a fixed fraction \(\lambda\in(0,1)\) and a measurable set \(\mathcal E\subset[1,\infty)\) with

\[
\underline{\operatorname{dens}}_{\log}\mathcal E:=
\liminf_{T\to\infty}\frac1{\log T}
\int_{\mathcal E\cap[1,T]}\frac{dN}{N}\ge\eta
\tag{2}
\]

such that, for every sufficiently large \(N\in\mathcal E\),

\[
C_{\lfloor\lambda N\rfloor}(N)\le V_N/2
\tag{3}
\]

and hence

\[
\boxed{\quad
K_N\ge\frac{V_N}{8W_N^2b_{\lfloor\lambda N\rfloor}^{\,2}}
\ge c_f\frac{\chi_N}{N^3b_{\lfloor\lambda N\rfloor}^{\,2}},
\qquad N\in\mathcal E.
\quad}
\tag{4}
\]

Here \(\chi_N=\sum_{\|z\|_\infty\le\lfloor N\rfloor}G(z)\). The number \(\lambda\) and the set may depend on \(f,\eta\), and the model; they are fixed before \(N\to\infty\). No numerical critical amplitude or explicitly computable universal constants are claimed.

This is an unconditional response-slope control at a fixed physical fraction of the source size on many real scales. The boundary-amplitude factor in (4) remains unbounded by the present proof. Neither positive logarithmic density nor (4) asserts a positive limiting deficit or an eventual all-scale statement.

## Provenance

The counting method belongs to the established regular-scale framework. Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Theorem 5.12 and equations (5.52)–(5.53), already use susceptibility growth and an upper scale comparison to obtain abundant regular scales for \(d>2\). The proof here specializes that method to an arbitrary prescribed gain determined by the smooth source, then fills intervals of real scales. It is not a new general regular-scale theorem. No four-dimensional triviality or current-mixing theorem is used.

The exact-model input is

\[
\chi_N\ge cN^{4/3},\qquad
\frac{\chi_L}{L^2}\le C_{\rm IR}\frac{\chi_\ell}{\ell^2}
\quad(L\ge\ell\ge1,\;L,\ell\in\mathbb N).
\tag{5}
\]

Enlarge \(C_{\rm IR}\) to be at least one. The first estimate is the read-only baseline unit's [susceptibility theorem](../../critical-3d-ising-conformal-limit/work/susceptibility-bound.md), whose full proof was read here. Its stronger [strict-growth note](../../critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) was also read but is not needed. The susceptibility proof uses Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3, MMS, and the infrared bound. The second estimate is [Aizenman–Duminil-Copin, Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6), explicitly valid for \(d>2\), nearest-neighbor ferromagnets, and \(\beta\le\beta_c\). Its fixed factor \(1/\beta_c\) is included in \(C_{\rm IR}\).

The positive plateau and finite support of \(f\) give, with the fixed-ratio covariance comparison,

\[
V_N\ge c_fN^3\chi_N,\qquad
\|f\|_\infty W_N\le C_fN^3.
\tag{6}
\]

These comparisons hold for all sufficiently large real \(N\). Since \(Q_R\le G\) on its support, there is \(A_f\ge1\) such that

\[
\frac{C_R(N)}{V_N}\le A_f\frac{\chi_R}{\chi_N}.
\tag{7}
\]

The variance is the original infinite-state variance, not that of an isolated free box of radius \(N\). The derivation and alternative block-covering argument for (6) are recorded in the main note and its independent review.

## Prescribed-gain counting

Put

\[
L_f=\log(2A_f),\qquad
a_m=\frac43m\log2,\qquad
U_m=2m\log2+\log C_{\rm IR}.
\tag{8}
\]

Choose an integer \(m\) with \(a_m>L_f\), and set \(q=2^m\), \(N_j=q^j\). Define

\[
d_j=\log\frac{\chi_{N_j}}{\chi_{N_{j-1}}}.
\]

Monotonicity and (5) give \(0\le d_j\le U_m\), while its lower susceptibility bound gives

\[
\sum_{j=1}^n d_j
=\log\chi_{N_n}-\log\chi_1
\ge a_m n+O(1).
\tag{9}
\]

Call \(j\) good if \(d_j\ge L_f\). If \(g_n\) counts good indices up to \(n\), then

\[
\sum_{j=1}^n d_j\le g_nU_m+(n-g_n)L_f.
\]

Consequently

\[
\boxed{\quad
\liminf_{n\to\infty}\frac{g_n}{n}
\ge\delta_m:=
\frac{a_m-L_f}{U_m-L_f}>0.
\quad}
\tag{10}
\]

Ignoring finitely many indices below the source-comparison cutoff does not change this density. Since \(\delta_m\to2/3\) as \(m\to\infty\), choose \(m\) larger if needed so that \(\delta_m\ge\eta\). The strict refinement \(\chi_N/N^{4/3}\to\infty\) alone does not increase the limiting \(2/3\) guarantee: its additional logarithm can be \(o(\log N)\).

At good \(j\), (7) already gives \(C_{N_{j-1}}(N_j)\le V_{N_j}/2\). To obtain real intervals instead of only geometric sample points, set

\[
\lambda=q^{-2},\qquad
\mathcal E=\bigcup_{\substack{j\ {\rm good}\\j\ge2}}[N_j,N_{j+1}).
\tag{11}
\]

For any \(N\) in a good interval,

\[
\lfloor\lambda N\rfloor\le N_{j-1},\qquad \chi_N\ge\chi_{N_j}.
\]

Therefore

\[
\frac{C_{\lfloor\lambda N\rfloor}(N)}{V_N}
\le A_f\frac{\chi_{N_{j-1}}}{\chi_{N_j}}
\le\frac12.
\tag{12}
\]

Every interval in (11) has logarithmic length \(\log q\). At geometric endpoints its density is \(g_n/n+o(1)\); truncating a final interval changes the numerator and denominator by at most \(\log q\). Thus (10) proves (2). Applying the main response theorem proves (4).

No interpolation of random fields or normalized laws is used in this extension. The already established source comparison (7) holds pointwise for all real \(N\). The set \(\mathcal E\) can have arbitrarily long gaps on a logarithmic scale; no bounded-gap result follows from positive density.

## Why the radius matters

The main note's unconditional all-scale construction uses \(R_N\asymp\sqrt{\chi_N}\), because the infrared upper bound alone then controls \(C_{R_N}/V_N\). Its valid consequence is

\[
K_N\gtrsim_f \frac{\chi_N}{N^3b_{R_N}^2}.
\tag{13}
\]

The sufficient condition \(b_{R_N}^2\lesssim\chi_N/N^3\) at this particular radius may be too strong for the expected interacting scaling. To diagnose the scale, assume only for this paragraph the matching powers

\[
\chi_N\asymp N^{3-2\Delta},\qquad b_R\asymp R^{-\Delta},
\qquad 1/2<\Delta<1.
\tag{14}
\]

These are conditional power-counting assumptions, not proved or imported estimates on the original model. They would give

\[
\frac{N^3b_{R_N}^2}{\chi_N}
\asymp N^{\Delta(2\Delta-1)}\longrightarrow\infty
\quad\text{when }R_N\asymp\sqrt{\chi_N}.
\tag{15}
\]

Thus (13) would certify a decaying lower bound. A uniform bound on (15) would be incompatible with the two hypothetical powers in (14); pursuing it under those same assumptions would be a poor scale choice. This observation refutes neither (13) nor the original problem.

At \(R=\lambda N\), the same hypothetical powers instead give

\[
\frac{N^3b_{\lfloor\lambda N\rfloor}^2}{\chi_N}
\asymp\lambda^{-2\Delta},
\tag{16}
\]

which is independent of \(N\). This explains why (3) provides a more suitable interface for a boundary-amplitude theorem. The susceptibility fraction is proved small on \(\mathcal E\); the required boundary amplitude remains open there.

## Remaining input and transfer

It would be sufficient to establish

\[
\boxed{\quad
b_{\lfloor\lambda N\rfloor}^{\,2}\le A_*\frac{\chi_N}{N^3}
\quad\text{for all sufficiently large }N\in\mathcal E,
\quad}
\tag{17}
\]

with \(A_*<\infty\). Then (4) gives a positive normalized fourth-deficit lower bound on this set. An unbounded subset satisfying the same inequality would already yield non-Gaussian scalar subsequential limits: the variance-normalized positive source is uniformly sub-Gaussian, tight, and has uniformly controlled moments.

That last assertion concerns the scalar source. To transfer it to the random distribution in the original problem requires an actual field limit with a nonzero limiting variance on the same probe. If the requested full field and moment limit were independently established, a positive deficit along any unbounded subsequence would make that full limit non-Gaussian. No field existence, fixed-power normalization, or uniqueness is asserted here.

Critical continuity only proves \(b_R\downarrow0\). It does not compare this decay with the simultaneous decay of \(\chi_N/N^3\). Equation (17), or a different response upper bound providing the same finite normalized-field loss, remains the material original-model gap.

## Review

The gain-counting formula, the real-interval extension, and the distinction between logarithmic density and eventual all-scale control were independently derived and checked by the zero-mechanism branch. That branch also verified (15) and compared the counting method with the primary ADC regular-scale theorem. The main response proof and finite certificate have separate reviews. No finite numerical test is presented as evidence for the missing amplitude in (17).
