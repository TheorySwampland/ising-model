# Fourth-cumulant geometry and native thermal response

Date: 2026-10-12. The positive-semidefinite fourth-cumulant matrix is inherited from the [DSS matrix deduction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), whose theorem and derivation were read here. The additions are a finite-cube heat-kernel estimate for its normalized Gram geometry and its application to the actual critical source. A second deduction pays mesoscopic endpoint matching on a hypothetical vanishing-defect branch without presupposing a Gaussian Riesz field limit. Neither conclusion gives a positive limiting fourth defect.

## Original source and Gram representation

Work first with any finite zero-field Ising ferromagnet and a nonzero nonnegative source

\[
M=\sum_xw_x\sigma_x,\qquad
V=EM^2,\qquad F_u=E[M\sigma_u],\qquad
K=-\kappa_4(M),\qquad \delta=K/(2V^2).
\tag{1}
\]

Set

\[
Q_{uv}=-\kappa_4(M,M,\sigma_u,\sigma_v).
\tag{2}
\]

The inherited matrix theorem states that \((-\kappa_4(\sigma_u,\sigma_v,\sigma_a,\sigma_b))_{u,v}\) is positive semidefinite for every marked pair \(a,b\). It follows by differentiating the scalar DSS covariance domination in an arbitrary signed field direction. Contracting its marked indices against \(w_aw_b\ge0\) gives \(Q\succeq0\). Lebowitz gives entrywise nonnegativity, while repeated-label algebra gives

\[
Q_{uu}=2F_u^2.
\tag{3}
\]

On vertices with \(F_u>0\), therefore,

\[
R_{uv}=\frac{Q_{uv}}{2F_uF_v}
=\langle v_u,v_v\rangle,\qquad
\|v_u\|=1,\qquad 0\le R_{uv}\le1
\tag{4}
\]

for vectors in a real Hilbert space. Every finite restriction suffices below. With \(\pi_u=w_uF_u/V\), one has

\[
\sum_u\pi_u=1,\qquad
\boxed{\delta=\left\|\sum_u\pi_uv_u\right\|^2.}
\tag{5}
\]

For a distinct pair, the actual infinitesimal response to increasing its pair coupling is

\[
A_{uv}=\operatorname{Cov}(M^2,\sigma_u\sigma_v)
=2F_uF_v-Q_{uv}
=F_uF_v\|v_u-v_v\|^2.
\tag{6}
\]

These are exact identities in the original law. They also hold in its prescribed free infinite-volume limit for finitely supported \(w\), by finite-volume convergence of the displayed bounded spin polynomials. Equation (6) does not compare different coupling backgrounds and is distinct from the derivative \(C_e=\partial_{J_e}K\) in the restoration route.

## Finite-cube estimate

Let \(U=\{1,\ldots,m\}^3\), \(n=m^3\), and let \(v_u\) be any unit vectors whose Gram entries are nonnegative. Define

\[
\eta=\frac1{n^2}\sum_{u,v\in U}\langle v_u,v_v\rangle,
\qquad
\mathcal E_U=\sum_{\substack{\{u,v\}\subset U\\u\sim v}}
\|v_u-v_v\|^2.
\tag{7}
\]

There is an absolute \(c>0\), independent of the Hilbert-space dimension, such that

\[
\boxed{\mathcal E_U\ge c n^{1/3}(\eta^{-2/3}-1).}
\tag{8}
\]

Here \(1/n\le\eta\le1\); for \(m=1\) the assertion is the equality zero.

**Proof.** Let \(\mathsf L\) be the positive graph Laplacian on the cube, with only its internal edges, and \(P_t=e^{-t\mathsf L}\). This is the reflecting, or Neumann, chain; no exterior boundary penalty is introduced. The one-dimensional path has eigenvalues

\[
4\sin^2\frac{\pi k}{2m},\qquad 0\le k<m,
\]

and the nonconstant normalized cosine eigenfunctions have absolute value at most \(\sqrt{2/m}\). Since \(\sin(\pi k/(2m))\ge k/m\), its kernel obeys

\[
\max_{i,j}P_t^{(1)}(i,j)
\le\frac1m+\frac2m\sum_{k=1}^{m-1}e^{-4tk^2/m^2}
\le\frac1m+\frac{\sqrt\pi}{2\sqrt t}.
\tag{9}
\]

The last step bounds the decreasing Gaussian sum by its integral over \([0,\infty)\). Tensorization gives

\[
\max_{u,v}P_t(u,v)
\le\left(\frac1m+\frac{\sqrt\pi}{2\sqrt t}\right)^3.
\tag{10}
\]

All Gram entries are nonnegative, so

\[
\langle v,P_tv\rangle_{\ell^2(U;\mathcal H)}
\le(\max P_t)n^2\eta.
\tag{11}
\]

The spectral inequality \(1-e^{-t\lambda}\le t\lambda\) also gives

\[
n-\langle v,P_tv\rangle\le t\mathcal E_U.
\tag{12}
\]

For \(t\le m^2\), (10) is at most \(C_0t^{-3/2}\). Choose \(t=A(n\eta)^{2/3}\), with a fixed \(A\) satisfying \(C_0A^{-3/2}\le1/2\). If \(\eta\le A^{-3/2}\), then \(t\le m^2\), and (11)–(12) imply

\[
\mathcal E_U\ge\frac{n}{2t}
\ge c n^{1/3}\eta^{-2/3}.
\tag{13}
\]

For the remaining range, the first nonzero path eigenvalue is at least \(4/m^2\). The vector-valued Poincaré inequality yields

\[
\mathcal E_U\ge\frac4{m^2}
\sum_u\|v_u-\bar v\|^2
=4n^{1/3}(1-\eta).
\tag{14}
\]

On the fixed interval \([A^{-3/2},1]\), \(\eta^{-2/3}-1\le C_A(1-\eta)\). Equations (13)–(14) prove (8). In particular, the finite boundary is fully accounted for by the reflecting heat kernel. ∎

## Native critical consequence

Return to \(\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\), with

\[
w_{N,x}=f(x/N),\qquad
0\le f\in C_c^\infty(\mathbb R^3),\qquad f\ne0.
\tag{15}
\]

Choose a fixed cube strictly inside a positive plateau of \(f\), and let \(U_N\) be an integer cube approximating its dilation. Its side \(m_N\asymp_f N\) and cardinality \(n_N\asymp_f N^3\). The inherited sliding susceptibility and fixed-ratio comparisons, used also in the [original block argument](current-route.md), give

\[
V_N\asymp_f N^3\chi_N,
\qquad
c_f\chi_N\le F_{N,u}\le C_f\chi_N\quad(u\in U_N),
\qquad w_{N,u}\ge c_f.
\tag{16}
\]

For the lower potential bound, the larger positive plateau contains a cube of radius \(c_fN\) centered at each \(u\in U_N\). Summing the original \(G\) on that cube gives the lower bound. The upper bound follows from the fixed containing source cube. Only fixed-ratio susceptibility comparison is used, not a power law or a susceptibility exponent.

In particular, \(\pi_{N,u}\ge c_f/n_N\) on \(U_N\). By (5) and entrywise nonnegativity,

\[
\eta_N:=n_N^{-2}\sum_{u,v\in U_N}R_{N,uv}
\le C_f\delta_N.
\tag{17}
\]

Let \(E(U_N)\) denote the set of internal nearest-neighbor edges, and define the actual local-coupling response

\[
\mathcal T_N
=\sum_{\{u,v\}\in E(U_N)}
\operatorname{Cov}_{\beta_c}^{\mathrm f}(M_N^2,\sigma_u\sigma_v)
=\left.\frac{d}{ds}E_sM_N^2\right|_{s=0},
\tag{18}
\]

where \(dP_s\propto\exp\{s\sum_{E(U_N)}\sigma_u\sigma_v\}\,d\mu_{\beta_c}^{\mathrm f}\). This is a finite local reweighting, so the derivative does not require differentiating an infinite-volume Gibbs state through its critical point.

Equations (6), (8), (16), and (17) imply constants \(c_f,d_f>0\) such that

\[
\boxed{\delta_N\le d_f
\quad\Longrightarrow\quad
\mathcal T_N\ge c_f N\chi_N^2\delta_N^{-2/3}.}
\tag{19}
\]

Thus a small original defect forces a larger native thermal response on edges wholly inside a fixed positive plateau. An equivalent all-scale formulation, after changing constants, is

\[
\boxed{\delta_N\ge c_f
\left(1+\frac{\mathcal T_N}{N\chi_N^2}\right)^{-3/2}.}
\tag{20}
\]

For \(\delta_N>d_f\), the latter follows by making \(c_f\le d_f\); otherwise invert (19). This is not a bound on the collective restoration ratio \(C_e/(V_NA_e)\). The automatic estimate \(A_{uv}\le2F_uF_v\) only supplies \(\mathcal T_N\le C_fN^3\chi_N^2\), so (20) alone gives a vanishing bound of order \(N^{-3}\), weaker than the previously proved original-defect amplification. Its content is the quantitative tradeoff with the actual thermal response, not an improved unconditional defect floor.

## Mesoscopic endpoint matching

There is a separate useful consequence of (17), requiring only nonnegative fourth entries. For \(1\le r\le c_fN\), take deterministic weights \(b_{N,r}(u,v)\ge0\) on ordered distinct pairs inside \(U_N\), with

\[
\max_{u,v}b_{N,r}(u,v)\le C r^{-3},\qquad
\sum_{u,v}b_{N,r}(u,v)\asymp N^3,
\qquad
\sup_u\sum_v[b_{N,r}(u,v)+b_{N,r}(v,u)]\le C.
\tag{21}
\]

One concrete choice takes \(u\) in a smaller concentric plateau cube and \(v-u\) in a lattice annulus \(r\le|v-u|_\infty\le2r\), with weight \(r^{-3}\); choose the fixed upper ratio of \(r/N\) small enough that both endpoints stay in \(U_N\). Its total mass and endpoint load have the stated bounds. Neither this construction nor the following estimate changes the original interaction.

Put \(\lambda_{N,uv}=1-R_{N,uv}\), the same exact endpoint matching factor as in [the clock response](clock-anisotropy.md). Then

\[
\frac{\sum b_{N,r}(u,v)(1-\lambda_{N,uv})}
{\sum b_{N,r}(u,v)}
\le C_f\delta_N(N/r)^3.
\tag{22}
\]

Indeed, bound each pair weight by \(Cr^{-3}\), use (17) to sum \(R\) over the full plateau square, then divide by total pair mass. Since \(0\le\lambda\le1\), the same right side, multiplied by two, bounds the weighted mean of \(1-\lambda^2\).

Consequently, on any actual scale family with \(\delta_N\to0\), choose a fixed \(0<\alpha<1/3\) and

\[
r_N=\lfloor N\delta_N^\alpha\rfloor.
\tag{23}
\]

Then \(r_N/N\to0\), while \(r_N\to\infty\). For the latter, even the repeated-label lower bound gives \(\delta_N\ge c_fN^{-3}\), so \(N\delta_N^\alpha\ge c_fN^{1-3\alpha}\to\infty\). Equation (22) tends to zero at rate \(C_f\delta_N^{1-3\alpha}\). The radius is a deterministic function of the original source law, not of the spin configuration; its dependence on that law is allowed in this existence statement. No prescribed universal power \(r_N=N^\gamma\) is asserted.

Writing \(X_N=M_N/\sqrt{V_N}\), the matched response is exactly

\[
\operatorname{Cov}(X_N^2,\sigma_u\sigma_v)
=\frac{2F_{N,u}F_{N,v}}{V_N}\lambda_{N,uv}.
\tag{24}
\]

By (16), the factors \(F_{N,u}^2F_{N,v}^2\) vary within fixed multiplicative bounds on the plateau. Hence (22) also proves

\[
\frac{\sum b_{N,r_N}(u,v)
\operatorname{Cov}(X_N^2,\sigma_u\sigma_v)^2}
{\sum b_{N,r_N}(u,v)
[2F_{N,u}F_{N,v}/V_N]^2}
\longrightarrow1,
\qquad
\sum b_{N,r_N}(u,v)
[2F_{N,u}F_{N,v}/V_N]^2\asymp_f\frac{\chi_N^2}{N^3}.
\tag{25}
\]

This obtains a native mesoscopic response from a single source's vanishing fourth defect. The earlier [mesoscopic fusion argument](mesoscopic-fusion.md) instead starts from a full Gaussian Riesz field with all fixed moments, and derives sharper continuum asymptotics and its finite-tilt obstruction. Those conclusions are not consequences of (25). In particular, (22) does not allow \(r\) to remain microscopic, and neither (24) nor (25) transfers the response of a changed two-replica law into a positive original defect.

## Original pair response and its Fisher budget

Symmetrize the weights in (21), which leaves every displayed pair observable unchanged. On two independent original critical configurations \(\sigma,\tau\), set

\[
\epsilon_{uv}=\sigma_u\sigma_v,\qquad
g_{uv}=E\epsilon_{uv},\qquad
\mathcal H_{N,r}=\sum_{u,v}b_{N,r}(u,v)
(\epsilon_{uv}^{\sigma}-g_{uv})(\epsilon_{uv}^{\tau}-g_{uv}).
\tag{26}
\]

The weights here count ordered pairs, consistently in every sum; symmetrization introduces no factor of two. For the actual finite tilt \(dP_z\propto e^{z\mathcal H_{N,r}}d(\mu\otimes\mu)\), the inherited centered-clock identity gives, with \(Y_N\) the copy of \(X_N\) and \(Z_N=e^{-i\pi/4}(X_N+iY_N)/\sqrt2\),

\[
L_{N,r}:=\left.\frac{d}{dz}E_z\operatorname{Re}Z_N^4\right|_{z=0}
=\frac32\sum_{u,v}b_{N,r}(u,v)
\operatorname{Cov}(X_N^2,\epsilon_{uv})^2.
\tag{27}
\]

Thus (25) gives \(L_{N,r_N}\asymp_f\chi_N^2/N^3\) on the stated vanishing-defect branch. The exact Fisher information at zero is

\[
\mathcal F_{N,r}=\operatorname{Var}(\mathcal H_{N,r})
=\sum_{u,v,p,q}b_{N,r}(u,v)b_{N,r}(p,q)
\operatorname{Cov}(\epsilon_{uv},\epsilon_{pq})^2.
\tag{28}
\]

For every weight family satisfying (21), the native infrared bound proves

\[
\boxed{\mathcal F_{N,r}\le C_f N^3/r.}
\tag{29}
\]

To see this with the actual covariance retained, write \(H(x)=G(x)^2\). Lebowitz, including repeated endpoints, gives

\[
0\le\operatorname{Cov}(\epsilon_{uv},\epsilon_{pq})
\le G(u-p)G(v-q)+G(u-q)G(v-p).
\]

Squaring, using \((a+b)^2\le2a^2+2b^2\), and exchanging \(p,q\) in the symmetric second sum bounds (28) by

\[
4\sum_{u,v,p,q}b_{N,r}(u,v)b_{N,r}(p,q)H(u-p)H(v-q).
\tag{30}
\]

Let \(\mathcal M=\sum b_{N,r}\), \(\ell=\sup_u\sum_v b_{N,r}(u,v)\), and \(c_r=r^3\max b_{N,r}\), so \(\mathcal M=O(N^3)\), \(\ell,c_r=O(1)\). Define

\[
 B_r=\sum_{|z|\le r}H(z),\qquad
 h_r=\sup_{|z|>r}H(z),\qquad
 T_r=\sum_{|z|>r}H(z)^2.
\tag{31}
\]

For each fixed \(u,v\), split the second pair \((p,q)\) according to whether \(|u-p|\le r\) and \(|v-q|\le r\). The near–near sum is at most \(c_rr^{-3}B_r^2\), using the maximum pair weight. Each mixed sum is at most \(\ell h_rB_r\), using the row or column load. On the far–far set, weighted Cauchy–Schwarz bounds the sum by

\[
\left(\sum_{p,q\ {\rm far}}b_{N,r}(p,q)H(u-p)^2\right)^{1/2}
\left(\sum_{p,q\ {\rm far}}b_{N,r}(p,q)H(v-q)^2\right)^{1/2}
\le\ell T_r.
\tag{32}
\]

Consequently (30) is at most \(4\mathcal M[c_rr^{-3}B_r^2+2\ell h_rB_r+\ell T_r]\). The three-dimensional infrared estimate \(H(z)\le C(1+|z|)^{-2}\) gives \(B_r\le Cr\), \(h_r\le Cr^{-2}\), and \(T_r\le C/r\). This proves (29), without requiring any additional distance support of the pair kernel.

For weights satisfying only (21), the simpler bound is \(\mathcal F_{N,r}\le C_fN^3r^{-3}\mathcal B_N^2\), where \(\mathcal B_N=\max_{u\in U_N}\sum_{v\in U_N}G(u-v)^2\). It follows from (30) by bounding the second pair weight by \(Cr^{-3}\) before summing \(p,q\). Neither estimate is a lower bound on Fisher information or a finite-strength entropy estimate. The improved premise for mesoscopic matching is the addition here; a paid finite perturbation and its return to the original law remain separate requirements.

## Scope

The source, normalization, and thermal derivative in (19) are those of the specified critical model. The heat kernel is only an auxiliary finite-cube calculation in the fourth-cumulant Gram space. It neither adds a probabilistic spin smoothing nor substitutes a comparison covariance for \(G\). All constants in the native corollaries depend only on the fixed positive source and chosen plateau.

The full target still needs an original non-Gaussian floor, fixed exponent and amplitude, full-sequence field and moment convergence, and the remaining conformal estimate. This note isolates two more native consequences of small defect; it does not rule out that branch.
