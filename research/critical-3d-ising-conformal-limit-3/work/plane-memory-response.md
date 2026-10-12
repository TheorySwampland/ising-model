# Whole-plane influence and magnetic memory

Date: 2026-10-12. Batch baseline: 464bf526. The actual plane predictor's influence energy tends to zero on the entire infinite plane, at the classical normalization and without a hypothesis on the sign of \(A_c\). The compact-patch statement was proved in [boundary bulk response](boundary-bulk-response.md#original-predictor-influence). The additional input here is the already proved original-model additive two-point gradient bound; it pays the missing tangential tail.

On \(A_c>0\), a separate consequence of the existing Gaussian trace decoder is that every fixed finite magnetic boundary experiment is preserved, in both information directions, by the actual plane heat-bath semigroup for times \(o(N)\). The trace representation and the plane form are inherited inputs. This is an application to the unchanged critical plane marginal, with the original magnetic normalizer, rather than a new construction of that form or a claim about the three-dimensional Glauber dynamics.

## Original predictor and its full tail

Let \(\mu\) be the prescribed critical free state, \(P=\{x_1=0\}\), and \(\pi\) its full spin-plane marginal. Fix real \(f\in C_c^\infty(\{x_1>0\})\), with support a positive distance above \(P\), and put

\[
U_N(f)=N^{-5/2}\sum_xf(x/N)\sigma_x,\qquad
M_N(f)=E_\mu[U_N(f)\mid\sigma_P].
\tag{1}
\]

Every \(N\) is a positive real scale. Choose one fixed nonnegative smooth envelope \(F\ge |f|\), also separated from \(P\). Write \(D_z\) for the full difference from fixing the plane spin at \(z\) to plus and minus, keeping every other plane spin fixed. Set

\[
d_{N,z}=D_zM_N(F),\qquad
a_{N,z}=E_H^{\mathrm f}[U_N(F)\sigma_{(1,z)}],
\qquad H=\{x_1\ge1\}.
\tag{2}
\]

The exact one-site field calculation in [surface influence, SI8–SI15](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/surface-influence.md), used in the preceding note, gives

\[
|D_zM_N(f)|\le d_{N,z},\qquad
0\le d_{N,z}\le C a_{N,z},\qquad
E_\pi d_{N,z}\le C J_{N,z},
\tag{3}
\]

\[
J_{N,z}=N^{-5/2}\sum_{(n,w)}F(n/N,w/N)
[G_c(n-1,w-z)-G_c(n+1,w-z)]\ge0.
\tag{4}
\]

The identity is averaged under the original \(\pi\). No free-boundary replacement of that marginal is made. For each fixed \(L\), the preceding compact-patch result says

\[
E_\pi\sum_{|z|_\infty\le LN}|D_zM_N(f)|^2
\le C_{F,L}\sqrt{\mathcal B_{N,L}/N}\longrightarrow0,
\qquad
\mathcal B_{N,L}=\sum_{|z|_\infty\le LN}a_{N,z}^2=o(N).
\tag{5}
\]

The inherited [two-point regularity, equation (1)](../../critical-3d-ising-conformal-limit/work/two-point-regularity.md#additive-gradient-estimate), combined with the infrared bound, gives

\[
|G_c(x+e_i)-G_c(x)|\le \frac{C}{(1+|x|_\infty)^2}.
\tag{6}
\]

This is an additive gradient estimate proved by positive transfer and MMS. It does not differentiate the error in \(G_c(x)\sim A_c/|x|\).

Choose a fixed \(L_0\) larger than twice the tangential support radius of \(F\). For \(r=|z|_\infty>L_0N\), the infrared bound and free-domain domination give

\[
a_{N,z}\le C_F\frac{N^{1/2}}r.
\tag{7}
\]

Every argument of \(G_c\) in (4), including the intermediate normal step, has norm at least a fixed multiple of \(r\). Apply (6) twice, sum the nonnegative source coefficients, and retain the normalization in (4):

\[
0\le J_{N,z}\le C_FN^{-5/2}N^3r^{-2}
=C_F\frac{N^{1/2}}{r^2}.
\tag{8}
\]

Equations (3), (7), and (8) now yield the summable estimate

\[
E_\pi|D_zM_N(f)|^2
\le E_\pi d_{N,z}^2
\le C a_{N,z}E_\pi d_{N,z}
\le C_F\frac{N}{r^3}.
\tag{9}
\]

Two-dimensional lattice annuli therefore give, uniformly for large \(N\) and \(L\ge L_0\),

\[
\boxed{
E_\pi\sum_{|z|_\infty>LN}|D_zM_N(f)|^2\le C_F/L.}
\tag{10}
\]

First send \(N\to\infty\) at fixed \(L\) in (5), and then send \(L\to\infty\) in (10). The resulting unconditional theorem is

\[
\boxed{
e_N(f):=E_\pi\sum_{z\in\mathbb Z^2}|D_zM_N(f)|^2
\longrightarrow0.}
\tag{11}
\]

In particular the sum is finite at every sufficiently large scale. The improvement from a bounded classical energy to a vanishing one uses the actual free-surface theorem in (5). The gradient bound only pays the tail.

One can retain a quantitative dependence on the actual free-surface suppression. Define

\[
\rho_N=\sup_{r\ge N}\frac{\chi_\partial(r)}r\longrightarrow0.
\tag{11a}
\]

For a boundary patch of radius \(LN\), covariance Cauchy–Schwarz and its maximum row sum give
\(\mathcal B_{N,L}\le C_F\chi_\partial(CLN)\), with a constant independent of \(L\ge L_0\). The smooth-source difference in (4), reindexed as in the preceding note, also gives \(J_{N,z}\le C_FN^{-3/2}\) uniformly in \(z\): the normal separation of the source pays the infrared bound. Thus the compact part can be estimated with its explicit area, giving

\[
e_N(f)\le C_F\left[
L\sqrt{\frac{\chi_\partial(CLN)}N}+\frac1L\right]
\le C_F\left[L^{3/2}\sqrt{\rho_N}+\frac1L\right].
\tag{11b}
\]

Choose \(L=\rho_N^{-1/5}\), which eventually exceeds \(L_0\). This proves

\[
\boxed{e_N(f)\le C_F\rho_N^{1/5}.}
\tag{11c}
\]

The bound supplies a rate in terms of the original surface quantity, not a proved power of \(N\).

The same energy bound applies to bounded Lipschitz functions of any fixed finite bulk-source vector. Choose \(F\ge\sum_i|f_i|\), and let \(\psi:\mathbb R^d\to\mathbb R\) be Lipschitz for the \(\ell^1\) norm. The two conditional half-space laws obtained by changing one plane spin admit an ordered coupling, by ferromagnetic monotonicity with the other signed boundary fields retained. In that coupling,
\(\sum_i|U_N^+(f_i)-U_N^-(f_i)|\le U_N^+(F)-U_N^-(F)\).
Taking conditional expectations gives

\[
\left|D_zE_\mu[\psi(U_N)\mid\sigma_P]\right|
\le\operatorname{Lip}(\psi)d_{N,z},
\qquad
E_\pi\sum_z\left|D_zE_\mu[\psi(U_N)\mid\sigma_P]\right|^2
\le C_F\operatorname{Lip}(\psi)^2\rho_N^{1/5}.
\tag{11d}
\]

At each fixed \(N\), the source is a finite cylinder observable. The ordered couplings pass from the finite half-boxes to the canonical conditional kernels used in (3). No comparison under a new plane marginal is needed.

## The actual plane form

Use the already constructed plane form from [nonlinear channel, Section 2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/nonlinear-channel.md). For
\(K_zA=E_\pi[A\mid\sigma_{P\setminus\{z\}}]\), define

\[
\mathcal E_P(A,A)=\sum_z\|(I-K_z)A\|_{L^2(\pi)}^2,
\qquad
\mathcal E_P(A,A)=\tfrac14\sum_zE_\pi[v_z(D_zA)^2],
\tag{12}
\]

where \(v_z=1-(E_\pi[\sigma_z\mid\sigma_{P\setminus\{z\}}])^2\).
The original finite-energy property gives
\(\operatorname{sech}^2(6\beta_c)\le v_z\le1\).
The sum of projection forms is densely defined, closed, conservative and Markov. Its generator \(A_P\ge0\) and semigroup \(P_s=e^{-sA_P}\) refer to unit-rate conditional resampling at each site of the actual marginal \(\pi\). This marginal is not replaced by a nearest-neighbor two-dimensional Ising law.

Equation (11) places \(M_N(f)\) in the form domain and gives

\[
\mathcal E_P(M_N(f),M_N(f))\le e_N(f)/4\longrightarrow0.
\tag{13}
\]

Thus for every \(s_N\ge0\) with \(s_Ne_N(f)\to0\),

\[
0\le \|M_N(f)\|_2^2-\langle M_N(f),P_{s_N}M_N(f)\rangle_\pi
\le s_Ne_N(f)/4\longrightarrow0.
\tag{14}
\]

This is the direct spectral inequality \(1-e^{-s\lambda}\le s\lambda\). On \(A_c>0\), the inherited Coulomb boundary saturation identifies the limiting norm with the reflected covariance of \(f\). On \(A_c=0\), the norm itself tends to zero. No positive spectral gap or specific power for the time in (14) follows from (11).

Equation (11d) also preserves the actual finite magnetic likelihoods defined below for every time sequence satisfying \(s_N\rho_N^{1/5}\to0\), without a hypothesis on \(A_c\). Indeed truncate \(e^{t\cdot u}\) smoothly on \(|u|\le R\). Its conditional expectation has energy at most \(C_{R,K}\rho_N^{1/5}\), uniformly for \(t\) in a compact set \(K\). The original Ising exponential moment bound makes the conditional truncation error uniformly small in \(L^2(\pi)\) as \(R\to\infty\). Apply semigroup contraction and the same spectral inequality, then send \(N\to\infty\) before \(R\to\infty\). The normalizers are at least one. This proves (21), and therefore (22)–(23)'s information conclusions, in this unconditional surface-dependent window as well.

## Finite magnetic strength through a growing heat-bath time

There is a more explicit time window for finite magnetic experiments on \(A_c>0\), obtained from the existing trace decoder rather than from an unproved rate in (11). Fix a finite vector \(U_N=(U_N(f_i))_{i\le d}\), with all source supports strictly above \(P\). Preserve its actual likelihood and normalizer:

\[
L_{N,t}=\frac{E_\mu[e^{t\cdot U_N}\mid\sigma_P]}{Z_N(t)},
\qquad Z_N(t)=E_\mu e^{t\cdot U_N},\qquad
d\pi_{N,t}=L_{N,t}\,d\pi.
\tag{15}
\]

For compact real \(K\), [auxiliary boundary scaling, equations (14)–(21)](auxiliary-boundary-scaling.md#gaussian-trace-decoder) gives fixed finite trace vectors

\[
V_N^m=(T_N(h_j))_{j\le m},\quad
T_N(h)=N^{-3/2}\sum_zh(z/N)\sigma_{(0,z)},
\quad
\ell_{m,t}(v)=e^{t^{\mathsf T}B_mv-\frac12t^{\mathsf T}R_mt},
\tag{16}
\]

such that

\[
\limsup_N\sup_{t\in K}
\|L_{N,t}-\ell_{m,t}(V_N^m)\|_2^2\le\varepsilon_m(K),
\qquad \varepsilon_m(K)\longrightarrow0.
\tag{17}
\]

The same theorem supplies uniform positive and inverse likelihood moments. For each fixed \(m\), the trace moments also give all exponential moments needed below, uniformly in \(N\) and \(t\in K\).

Each trace has the exact form energy

\[
\mathcal E_P(T_N(h))=\bar v\,N^{-3}\sum_zh(z/N)^2
=O_h(N^{-1}),\qquad \bar v=E_\pi v_0.
\tag{18}
\]

This calculation is already contained in the cited plane-form construction. To use it for (16), choose a bounded smooth truncation \(g_{m,t,R}\) of \(\ell_{m,t}\), equal to it on \(|v|\le R\), with a common Lipschitz constant for \(t\in K\). Uniform exponential moments imply

\[
\lim_{R\to\infty}\sup_{N,t\in K}
\|\ell_{m,t}(V_N^m)-g_{m,t,R}(V_N^m)\|_2=0.
\tag{19}
\]

Conditional-variance contraction for Lipschitz maps and (18) give

\[
\sup_{t\in K}\mathcal E_P(g_{m,t,R}(V_N^m))\le C_{m,R,K}/N.
\tag{20}
\]

The spectral inequality \((1-e^{-s\lambda})^2\le s\lambda\) then shows that
\(\|(P_{s_N}-I)g_{m,t,R}(V_N^m)\|_2\to0\) whenever \(s_N=o(N)\).
Use the contraction of \(P_s\) for the two approximation errors, first send \(N\to\infty\), then \(R\to\infty\), then \(m\to\infty\). This proves

\[
\boxed{
\sup_{t\in K}\|P_{s_N}L_{N,t}-L_{N,t}\|_2\longrightarrow0
\quad\text{for every }s_N=o(N).}
\tag{21}
\]

The truncation order avoids asserting form continuity from an arbitrary \(L^2\) approximation. The proof needs no growing trace dimension or growing magnetic parameter window.

The self-adjoint Markov semigroup is a probability kernel on the countable spin configuration space, modulo \(\pi\)-null sets. This follows, for example, by its positivity and normality on the cylinder algebra and regular conditional disintegration; \(L^2\) contraction ensures preservation of bounded monotone limits. Under that kernel the density of \(\pi_{N,t}P_{s_N}\) relative to \(\pi\) is \(P_{s_N}L_{N,t}\). Hence (21) gives

\[
\sup_{t\in K}\|\pi_{N,t}P_{s_N}-\pi_{N,t}\|_{\rm TV}\longrightarrow0.
\tag{22}
\]

There is also convergence of both chi-squared divergences and both relative entropies. Markov Jensen preserves the uniform positive and inverse moments:

\[
E_\pi(P_sL_{N,t})^q\le E_\pi L_{N,t}^q,\qquad
E_\pi(P_sL_{N,t})^{-q}\le E_\pi L_{N,t}^{-q}.
\tag{23}
\]

For the two densities \(r=L_{N,t}\), \(s=P_{s_N}L_{N,t}\), the inherited Hölder interpolation bound is
\(E_\pi[(r-s)^2/s]\le C_K(E_\pi|r-s|^2)^{1/3}\), and likewise with \(r,s\) reversed. Equation (21) proves the claim. The same heat-bath kernel is independent of \(t\); the endpoint source law and its original normalizer in (15) are retained.

## Remaining distinction

The new whole-plane conclusion is (11), obtained by combining the previous compact-patch estimate with a summable tail. The growing-time magnetic conclusion (21)–(23) is a consequence of the inherited full Gaussian trace decoder and exact trace form energy, and is explicitly conditional on \(A_c>0\). General form construction, spectral contraction, Gaussian boundary saturation and finite-trace compression are not claimed as new mechanisms.

Neither result identifies the rare auxiliary deletion law with \(\pi\), controls a fixed macroscopic free cut by a typical boundary estimate, or proves that the positive free-bulk correction vanishes. The heat-bath clock is an auxiliary dynamics of the actual plane marginal, not Euclidean normal translation or the original three-dimensional Glauber time. The complete non-Gaussian conformal-limit problem remains unresolved.
