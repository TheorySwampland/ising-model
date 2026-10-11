# Intermediate compensation and its native information cost

Written 2026-10-12, starting from commit \(\texttt{ebec1985697aad0be4f429f2cd5d83d29121749c}\). The complete [entry](../ENTRY.md) was reread. This note continues the actual source-region path in [local-magnetic-response.md](local-magnetic-response.md), using the polynomial transfer and endpoint construction in [compensated-endpoint.md](compensated-endpoint.md).

There is an intermediate positive-deficit theorem before complete cooling. Put \(L_N=W_N^2/V_N\), where \(W_N\) is the total source weight and \(V_N\) its original critical variance. If \(q_NL_N\to0\), the compensated law at time \(t_N=L_N\) has

\[
\boxed{\liminf_{N\to\infty}D_{N,t_N}\ge\frac{12}{25},
\qquad t_Nq_N\to0,\qquad\theta_N(t_N)\to0.}
\tag{1}
\]

Every fixed translated spin marginal returns uniformly to the original critical law, although the variance-one collective source has the positive deficit in (1). For fixed smooth positive probes the hypothesis is equivalent to \(\chi_N^2/N^3\to\infty\). In particular it holds under a strict two-sided power envelope with exponent \(1<p<3/2\), when \(t_N\asymp N^p\), earlier than the universal finite-support time \(N^{3/2}\).

This does not improve the already proved original-state bound \(D_{N,0}W_N^2/V_N\to\infty\). Inverting the polynomial transfer at \(t_N=L_N\) only gives a constant times \(L_N^{-4}\), whereas the original bound is stronger than \(L_N^{-1}\) by a diverging factor. The new conclusion concerns the actual intermediate compensated law. Neither the sharp scalar amplification nor the critical Curie–Weiss mechanism is new here.

A separate estimate identifies a native information cost: for \(tq_N\) bounded, the thermal energy retains variance at least \(cN^3\) after subtracting any multiple of \(X_N^2\). Its proof uses parity insertions at pairs entirely inside a positive-source plateau. It yields entropy and overlap bounds even for the spin marginal on the positive-source region. The aggregate \(X_N\) marginal remains a separate question.

## Setup

At every sufficiently large real \(N\), fix one nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\), and write

\[
w_x=f(x/N),\quad S=\sum_xw_x\sigma_x,\quad
V=\mu S^2,\quad W=\sum_xw_x,\quad s_2=\sum_xw_x^2,
\]

\[
X=S/\sqrt V,\qquad a_x=w_x/\sqrt V,\qquad
q=\sum_xa_x^2=s_2/V,\qquad L=W^2/V.
\tag{2}
\]

Here \(\mu=\mu_{\beta_c}^{\mathrm f}\) is exactly the prescribed infinite critical state. Let \(B_N\) be a containing cube with a fixed positive macroscopic buffer around the source, and set

\[
E_B=\beta_c\sum_{\{u,v\}:\,u\sim v,\ \{u,v\}\cap B_N\ne\varnothing}
\sigma_u\sigma_v,\qquad
dP_{t,\theta}=Z(t,\theta)^{-1}e^{tX^2/2-\theta E_B}\,d\mu.
\tag{3}
\]

All pairs are counted once. The adopted preceding construction gives a unique increasing compensation \(\theta(t)\in[0,1]\), defined through the complete-cooling time \(T_*\), such that

\[
E_{t,\theta(t)}X^2=1,\qquad
D_t=3-E_{t,\theta(t)}X^4,\qquad
T_*\ge q^{-1}-1,\qquad T_*q\longrightarrow1.
\tag{4}
\]

The final asymptotic is for the smooth original source family. Denote by \(b_t\) the variance of \(X\) in the cooled-only base \(P_{0,\theta(t)}\), and by \(d_b\) that base's standardized fourth deficit. Freezing \(\theta(t)\) and running the pure quadratic tilt for time \(t\) recovers the actual compensated endpoint. The source remains in its original normalization throughout.

The preceding notes give, uniformly on all real large scales,

\[
n:=|\{x:w_x>0\}|\asymp_f N^3,\quad
s_2\asymp_f W\asymp_f N^3,\quad
V\asymp_f N^3\chi_N,\quad
q\asymp_f\chi_N^{-1},\quad L\asymp_f N^3/\chi_N.
\tag{5}
\]

In particular \(q\to0\). The critical infrared bound gives \(L\ge c_fN\), so the times used below diverge.

## Scalar amplification with a moving cooled base

The following consequence of the inherited sharp [Lee–Yang comparison](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/lee-yang-spectrum.md), equations LYS3–LYS5, is useful independently of a spatial estimate.

For the frozen-base tilt write \(v_s=E_sX^2\) and \(d_s=3-E_sX^4/v_s^2\), with \(v_0=b\), \(v_t=1\). Its exact variance equation is

\[
v_s'=v_s^2(1-d_s/2),\qquad
\frac1b=1+t-\frac12\int_0^t d_s\,ds.
\tag{6}
\]

The standardized deficit increases whenever it is below \(4/3\), and cannot cross down through \(4/3\). At relative tilt \(u=tb=1\), its deficit is at least \(12/25\); that lower bound persists for later times by the same barrier.

Suppose \(D_t<12/25\). Then every \(d_s\le D_t\), \(u=tb<1\), and

\[
\frac1{1+t}\le b
\le\frac1{1+t(1-D_t/2)}
\le\frac1{1+19t/25},\qquad 1-u\le b.
\tag{7}
\]

For \(\mathfrak b(r)=(1-r)(1-3r/2)\), the inherited comparison applied to \(X/\sqrt b\) gives

\[
D_t\ge
\frac{d_b}{[1-u\mathfrak b(\sqrt{d_b/3})]^2}.
\tag{8}
\]

Since \(1-\mathfrak b(r)=5r/2-3r^2/2\), equations (7)–(8) imply

\[
\boxed{
D_t<\frac{12}{25}
\quad\Longrightarrow\quad
D_t\ge
\left[\frac b{\sqrt{d_b}}+\frac5{2\sqrt3}\right]^{-2}.
}
\tag{9}
\]

No global monotonicity above the \(4/3\) barrier is assumed. The useful spatial question is whether \(b^2/d_b\) can vanish at an admissible intermediate time.

## Uniform block amplification for cooled nearest-neighbor bases

The [original block certificate](current-route.md#finite-block-comparison) extends uniformly to diffuse source families in free-volume limits of zero-field nearest-neighbor ferromagnetic laws whose couplings are all at most \(\beta_c\). For such a law \(Q_N\), put

\[
\widehat V_N=E_{Q_N}S_N^2,\qquad
\widehat d_N=3-\frac{E_{Q_N}S_N^4}{\widehat V_N^2}.
\]

Then

\[
\boxed{
\frac{\widehat V_N}{s_{2,N}}\longrightarrow\infty
\quad\Longrightarrow\quad
\frac{\widehat d_NW_N^2}{\widehat V_N}\longrightarrow\infty.
}
\tag{10}
\]

This assertion is uniform over the varying couplings; no translation invariance of \(Q_N\) is needed.

Here is the extension explicitly. Tile by cubes of radius \(r\le N\) and take \(z\ge0\). At fixed interior couplings, replace the conditional boundary fields by their nonnegative critical plus-boundary upper bounds; FKG comparison increases the positive-source exponential expectation. Next raise each interior coupling to \(\beta_c\). GKS increases this same expectation: expand \(e^{zS_i}\) into spin products with nonnegative coefficients and use the nonnegative fields. This step does not assert stochastic domination under a coupling increase. GHS bounds the magnetic curvature of the resulting critical plus block by its critical free variance. The same iterative conditional comparison as in the original certificate therefore gives

\[
\log E_{Q_N}e^{zS_N/\sqrt{\widehat V_N}}
\le A_{N,r}z+B_{N,r}z^2/2,
\]

\[
A_{N,r}\le
C_f\frac{N^3\overline m_r}{\sqrt{\widehat V_N}},
\qquad
B_{N,r}\le C_f\frac{s_{2,N}\chi_{2r}}{\widehat V_N}.
\tag{11}
\]

Here \(\overline m_r\) is the average critical plus magnetization in a radius-\(r\) cube. Critical continuity gives \(\overline m_r\to0\). The Lee–Yang lower MGF bound and the same optimization give

\[
\widehat d_N\ge\frac49\frac{(1-B_{N,r})^3}{A_{N,r}^2}
\quad\text{when }B_{N,r}<1.
\tag{12}
\]

Let \(H_N=\widehat V_N/s_{2,N}\to\infty\). Choose an integer \(r_N\le\sqrt N\) tending to infinity so slowly that \(\chi_{2r_N}\le\sqrt{H_N}\). Then \(B_{N,r_N}\to0\), and (11)–(12), together with \(W_N\asymp N^3\), yield

\[
\frac{\widehat d_NW_N^2}{\widehat V_N}
\ge\frac{c_f}{\overline m_{r_N}^2}\longrightarrow\infty.
\tag{13}
\]

All estimates depend on the fixed source geometry and the critical comparison model, not on the cooling sequence. In the intended application \(Q_N=P_{0,\theta_N}\), a finite local perturbation of the critical free state, the weighted Lee–Yang statement follows by the already adopted finite-volume passage.

## Earlier intermediate floor

Assume

\[
q_NL_N=\frac{s_{2,N}W_N^2}{V_N^2}\longrightarrow0.
\tag{14}
\]

For every fixed \(c>0\), choose \(t_N=cL_N\). These times are eventually admissible by (4), and \(t_Nq_N\to0\). Equation (6) gives

\[
\frac{V_Nb_{t_N}}{s_{2,N}}
=\frac{b_{t_N}}{q_N}
\ge\frac1{q_N(1+t_N)}\longrightarrow\infty.
\tag{15}
\]

Apply (10) to the actual cooled base. There is a sequence \(H_N\to\infty\) such that

\[
d_b=H_N\frac{bV_N}{W_N^2}
=H_N\frac b{L_N}.
\tag{16}
\]

If \(D_{t_N}<12/25\), equation (7) yields \(bL_N\le25/(19c)\), and consequently

\[
\frac{b^2}{d_b}=\frac{bL_N}{H_N}\longrightarrow0.
\tag{17}
\]

Equation (9) now excludes any subsequence whose terminal deficit stays below \(12/25-\varepsilon\). Thus

\[
\boxed{
q_NL_N\to0
\quad\Longrightarrow\quad
\liminf_ND_{N,cL_N}\ge\frac{12}{25}
\quad\text{for every fixed }c>0.
}
\tag{18}
\]

This proves the deficit part of (1). The argument retains every repeated-source contribution and uses the source-region cooled model itself.

For fixed \(f\), condition (14) is equivalent to \(\chi_N^2/N^3\to\infty\), and to divergence of the quartic endpoint parameter \(g_N\) in the preceding note. Under \(G(x)\asymp(1+|x|)^{-p}\), \(1<p<3/2\), it holds on every real scale, with

\[
t_N\asymp N^p,\qquad
t_Nq_N\asymp N^{2p-3}\to0,\qquad
\frac{t_N}{\sqrt{n_N}}\asymp N^{p-3/2}\to0.
\tag{19}
\]

No such strict power envelope is asserted for the original model. Without it, (18) applies on every sequence where the actual susceptibility satisfies (14). The native limsup estimate alone does not establish (14).

Because (18) holds for each fixed \(c>0\), a diagonal choice also gives deterministic \(c_N\downarrow0\), as slowly as necessary, with \(t_N=c_NL_N\to\infty\) and the same liminf floor. This supplies no explicit rate or fixed-time conclusion.

## Finite-support floor and unconditional subsequence

There is a second, quantitative estimate needing no variance-density amplification. In any zero-field ferromagnetic law, for a nonnegative source \(Y=\sum_{x=1}^n a_x\sigma_x\), let \(v=EY^2\) and \(F_x=E(Y\sigma_x)\). Lebowitz nonpositivity of the four-spin Ursell function and its repeated-label identity give

\[
3v^2-EY^4
\ge2\sum_xa_x^2F_x^2
\ge\frac{2v^2}{n}.
\tag{20}
\]

Indeed \(-U_4(x,x,y,z)=2G(x,y)G(x,z)\); retain these terms in the full nonnegative sum and then use \(v=\sum_xa_xF_x\). This elementary contact bound is an input, not a new critical-model estimate.

Apply (20) to the cooled base, so \(d_b\ge2/n\). Equations (7) and (9), with the other case \(D_t\ge12/25\) included, give for every admissible time

\[
\boxed{
D_t\ge
\min\left\{
\frac{12}{25},\
\left[
\frac{\sqrt{n/2}}{1+19t/25}
+\frac5{2\sqrt3}
\right]^{-2}
\right\}.
}
\tag{21}
\]

In particular, at \(t=\lambda\sqrt n\), \(\lambda>0\),

\[
D_t\ge d_\lambda:=
\left[\frac{25}{19\lambda\sqrt2}
+\frac5{2\sqrt3}\right]^{-2}>0.
\tag{22}
\]

For \(\lambda=1\) this is approximately \(0.1775\). Admissibility is guaranteed whenever \(q(1+\lambda\sqrt n)<1\). Under the strict power hypothesis, \(q\sqrt n\to0\), so every fixed \(\lambda\) is admissible on all sufficiently large real scales. The stronger result (18) then reaches its floor earlier.

There is also a native subsequence conclusion without a power assumption. The [already derived Duminil-Copin–Panis consequence](compensated-endpoint.md#which-endpoint-regime-is-known-for-the-original-critical-source) is

\[
\limsup_{N\to\infty}\chi_N/N^{3/2}\ge c>0.
\tag{23}
\]

Together with (5), this gives an unbounded sequence with \(q_N\sqrt{n_N}\le A_f<\infty\). Fix \(0<\lambda<(4A_f)^{-1}\). Since \(q_N\to0\), the times \(\lambda\sqrt{n_N}\) are eventually admissible on that sequence, have \(t_Nq_N\le1/4\), and obey (22). In view of \(T_*q_N\to1\), they stay a fixed fraction before complete cooling. The conclusion here is not \(t_Nq_N\to0\).

## Local return at genuinely intermediate times

For each fixed \(0<\theta_0<1\), the cooled-only variance obeys

\[
b_N(\theta_0)\le C_{\theta_0,f}q_N.
\tag{24}
\]

To see this directly, put \(\beta'=(1-\theta_0)\beta_c<\beta_c\). Conditional on the exterior of \(B_N\), the interior cooled law has coupling \(\beta'\) and boundary fields lying between the all-minus and all-plus boundary fields. Couple this law and the free \(\beta'\) block law monotonically between those extremes. At a source site \(x\), their disagreement probability is at most the plus magnetization \(m_x^+\).

GHS, integrated from zero to the nonnegative plus-boundary fields, and zero-field volume comparison give

\[
m_x^+
\le\sum_{u\in\partial B_N}h_u^+
G^{\mathrm f}_{B_N,\beta'}(x,u)
\le C_{\theta_0}N^2e^{-c_{\theta_0}N}.
\tag{25}
\]

The last estimate uses the fixed buffer and subcritical exponential decay. The corresponding two-point expectation differs from the free block value by at most \(2(m_x^++m_y^+)\). After summing source weights,

\[
E_{0,\theta_0}S^2
\le\chi(\beta')s_2+
C_{\theta_0}N^2e^{-c_{\theta_0}N}W^2
\le C_{\theta_0,f}s_2,
\tag{26}
\]

which proves (24); at \(\theta_0=1\) it is exactly \(b_N=q_N\).

If a compensated sequence has \(t_Nq_N\to0\), then (6) requires \(b_N/q_N\to\infty\). Monotonicity of the cooled-only variance and (24) therefore force

\[
\theta_N(t_N)\longrightarrow0.
\tag{27}
\]

The complete modified interaction satisfies

\[
\sup_x\sum_y
|J_{xy}^{(N)}-\beta_c{\bf1}_{x\sim y}|
\le6\beta_c\theta_N+C_ft_Nq_N\longrightarrow0.
\tag{28}
\]

Here \(a_{\max}\sum_xa_x\le C_fq_N\), by the fixed smooth-source Riemann sums. Uniform convergence of every fixed-set DLR kernel now implies that every translated local subsequential limit is a critical Gibbs state. Critical uniqueness gives, for each fixed finite \(K\),

\[
\boxed{
\sup_{z\in\mathbb Z^3}
\left\|(P_{t_N,\theta_N})_{z+K}-\mu_K\right\|_{\mathrm{TV}}
\longrightarrow0.
}
\tag{29}
\]

This proves the remaining assertions in (1). The established inputs are subcritical susceptibility finiteness and exponential decay in [Duminil-Copin–Tassion, Theorem 2.1](https://arxiv.org/abs/1502.03050), the finite-graph GHS inequality, and critical continuity in [Aizenman–Duminil-Copin–Sidoravicius](https://arxiv.org/abs/1311.1937). A general finite-graph statement of the GHS inequality used in (25) is [Camia–Garban–Newman, Theorem 3.6](https://arxiv.org/abs/1205.6610); no planar scaling theorem is used.

## Native residual energy variance

For each fixed \(M<\infty\), uniformly for every real large \(N\), \(0\le\theta\le1\), and \(0\le tq_N\le M\),

\[
\boxed{
\inf_{k\in\mathbb R}
\operatorname{Var}_{P_{t,\theta}}(E_B-kX^2)
\ge c_{f,M}N^3.
}
\tag{30}
\]

The proof uses only the finite-energy conditional kernels of pairs located where the source is strictly positive. It does not require spatial mixing, a source-free collar, or a remote test region. Cancelling an actual finite conditional density to extract a uniform Walsh coefficient is an inherited device; see [metric source projection, MP25–MP26](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/metric-source-projection.md#an-explicit-bounded-local-probe-detects-each-original-coupling). The estimates below additionally control the nonlocal collective coupling between the pair scores and separate native edge coefficients from a rank-one source quadratic.

Choose a plateau cube where \(0<m_f\le w_x\le M_f\). Pack \(c_fN^3\) disjoint two-site cells there: a positive fraction are nearest-neighbor pairs, another positive fraction are distance-two nonedges, and no native nearest-neighbor edge joins different cells. Choose the cells inside the plateau so that every native neighbor of their union also has positive source weight. For a cell \(e=(u,v)\), let \(p_e(s,r\mid\sigma_{e^c})\) be its exact conditional kernel under \(P_{t,\theta}\). The native fields are bounded by \(6\beta_c\), while every added collective field is bounded by

\[
ta_{\max}\sum_xa_x\le C_ftq\le C_fM.
\]

Thus \(p_e(s,r\mid\sigma_{e^c})\ge\delta_{f,M}>0\), uniformly in all exterior configurations. Define the conditional parity score

\[
T_e=
\frac{\sigma_u\sigma_v}
{4p_e(\sigma_u,\sigma_v\mid\sigma_{e^c})}.
\tag{31}
\]

It satisfies \(E[T_e\mid\sigma_{e^c}]=0\) and \(ET_e^2\le1/(4\delta)\). For every quadratic spin polynomial \(F\), conditional summation gives exactly

\[
\operatorname{Cov}(F,T_e)
=\frac14\sum_{s,r=\pm1}srF(s,r,\sigma_{e^c})
=[\sigma_u\sigma_v]F.
\tag{32}
\]

The final coefficient is independent of the exterior.

For distinct cells \(e=(u,v)\), \(j=(p,r)\), the dependence of \(T_j\) on the spins in \(e\) occurs only through \(y=a_u\sigma_u+a_v\sigma_v\). In the inverse conditional kernel, this dependence is a sum of four exponentials whose slopes have absolute value at most \(2t(a_p+a_r)\). Therefore, throughout the relevant interval,

\[
|\partial_y^2T_j|\le
\delta^{-1}t^2(a_p+a_r)^2.
\]

The same four-point parity sum as in (32) is a mixed finite difference, so

\[
|E(T_eT_j)|
\le\delta^{-1}t^2a_ua_v(a_p+a_r)^2.
\tag{33}
\]

Disjointness gives \(\sum_j(a_p+a_r)^2\le2q\). Since \(a_ua_v\le q\), absolute row sums bound the score Gram matrix by

\[
\|\operatorname{Cov}(T_e,T_j)\|_{\mathrm{op}}
\le C_G:=\delta^{-1}(1/4+2M^2).
\tag{34}
\]

Now take \(F=E_B-kX^2\). Its extracted coefficients are \(\beta_c-2ka_ua_v\) on edge cells and \(-2ka_ua_v\) on nonedge cells. If \(|k|\le\beta_c V/(4M_f^2)\), every edge coefficient is at least \(\beta_c/2\). Otherwise every nonedge coefficient has magnitude at least \(\beta_cm_f^2/(2M_f^2)\). Hence, in either case,

\[
\sum_ec_e(F)^2\ge c_fN^3.
\tag{35}
\]

For \(H=\sum_ec_e(F)T_e\), equations (32) and (34) give
\(\operatorname{Cov}(F,H)=\sum_ec_e(F)^2\) and
\(\operatorname{Var}(H)\le C_G\sum_ec_e(F)^2\).
Cauchy–Schwarz proves (30). The infinite-volume statement uses the exact finite-set DLR kernels in (31), so no interchange of growing boxes is hidden.

## Entropy, overlap, and the source projection

Along the straight parameter segment, put

\[
\psi(s)=\log\mu e^{s(tX^2/2-\theta E_B)},
\qquad 0\le s\le1.
\]

For \(\theta>0\), equation (30) with \(k=t/(2\theta)\), applied at \((st,s\theta)\), gives

\[
\psi''(s)\ge c_{f,M}N^3\theta^2.
\tag{36}
\]

The case \(\theta=0\) has a zero right side. Integrating the two entropy formulas and the midpoint convexity gap yields

\[
D_{\mathrm{KL}}(\mu\Vert P_{t,\theta}),
\ D_{\mathrm{KL}}(P_{t,\theta}\Vert\mu)
\ge\tfrac12c_{f,M}N^3\theta^2,
\]

\[
\boxed{
\operatorname{Aff}(\mu,P_{t,\theta})
\le e^{-c_{f,M}N^3\theta^2/8},
\qquad
\|\mu-P_{t,\theta}\|_{\mathrm{TV}}
\ge1-e^{-c_{f,M}N^3\theta^2/8}.
}
\tag{37}
\]

The same estimates hold for the spin marginal on the positive-source region \(\Lambda_N=\{x:w_x>0\}\). This requires an additional conditioning argument. Let \(K_N\) be the union of the selected plateau pairs, and fix \(\eta=\sigma_{\Lambda_N\setminus K_N}\). Every native neighbor of \(K_N\) is in \(\Lambda_N\), and all quadratic source interactions remain in \(\Lambda_N\). Consequently the conditional law of \(K_N\) under either endpoint depends on no spins outside \(\Lambda_N\). Its parameter chord is exactly

\[
Q_s^\eta\propto
\exp\{H_0^\eta+s(tX^2/2-\theta E_B)^\eta\},
\qquad 0\le s\le1.
\]

The parity proof uses only bounded conditional fields and coefficient extraction, so it applies uniformly in \(\eta\), with the same \(cN^3\theta^2\) lower pressure curvature. Both conditional entropy directions are at least \(cN^3\theta^2/2\), and every conditional affinity is at most \(e^{-cN^3\theta^2/8}\). The entropy chain rule and affinity disintegration therefore give

\[
\boxed{
\operatorname{Aff}(\mu_{\Lambda_N},P_{t,\theta,\Lambda_N})
\le e^{-c_{f,M}N^3\theta^2/8},\qquad
\|\mu_{\Lambda_N}-P_{t,\theta,\Lambda_N}\|_{\mathrm{TV}}
\ge1-e^{-c_{f,M}N^3\theta^2/8},
}
\tag{37a}
\]

as well as both marginal entropy bounds from (37). In the affinity calculation the remaining factor is the affinity of the \(\eta\) marginals, at most one.

Thus \(N^{3/2}\theta_N\to\infty\), if it holds, forces source-region spin-law asymptotic singularity even though every fixed local observation can satisfy (29). It is not proved that the specific times in (18) satisfy this additional condition.

The information cost also has an exact expression on the compensated path. Write

\[
A=X^2/2,\quad
a=\operatorname{Var}(A),\quad c=\operatorname{Cov}(A,E_B),
\quad
R=\operatorname{Var}(E_B)-c^2/a.
\tag{38}
\]

Then \(\theta'=a/c\), and

\[
I_t=\operatorname{Var}(A-\theta'E_B)=\theta'^2R,
\qquad
\frac d{dt}E_tE_B=-\theta'R,\qquad
R\ge c_{f,M}N^3.
\tag{39}
\]

Parameterizing instead by \(\theta\), let
\(F(\theta)=\log Z(t(\theta),\theta)-t(\theta)/2\).
The variance constraint gives \(F'=-E_\theta E_B\), \(F''=R_\theta\), and therefore

\[
\mu E_B-E_\theta E_B=\int_0^\theta R_u\,du,
\]

\[
D_{\mathrm{KL}}(\mu\Vert P_\theta)
=\int_0^\theta(\theta-u)R_u\,du,\qquad
D_{\mathrm{KL}}(P_\theta\Vert\mu)
=\int_0^\theta uR_u\,du.
\tag{40}
\]

These are full-law identities. Although the extra conditioning argument gives the spin-marginal estimates (37a), it does not identify the marginal information of the single aggregate \(X\).

For the scalar source marginal the exact Fisher decomposition is

\[
R=E\operatorname{Var}(E_B\mid X)+R_X,\qquad
R_X=\operatorname{Var}(E[E_B\mid X])-c^2/a\ge0,
\]

\[
I_{X,t}=\theta'^2R_X.
\tag{41}
\]

The proof of (30) does not bound \(R_X\) below. Accordingly (37)–(37a) prove neither aggregate-\(X\) marginal singularity nor a fourth-deficit floor for that variable; the independent arguments (18) and (21) supply the latter on their stated time ranges.

## Transfer limitation and provenance

The previously established fourth-only comparison and scalar invariant give

\[
D_{N,0}\ge(1+t)^{-4}D_{N,t}
\sqrt{\frac{3-D_{N,t}}3}.
\tag{42}
\]

At \(t=cL_N\), equation (18) only yields \(D_{N,0}\ge c'L_N^{-4}\). At \(t=\lambda\sqrt{n_N}\), equation (22) only yields \(D_{N,0}\ge c_\lambda n_N^{-2}\), weaker even than (20) in the original law. Both are weaker than the already adopted original bound \(D_{N,0}L_N\to\infty\). A positive fixed-time compensated floor would have substantially different transfer force; it remains unproved.

The scalar comparison, its \(4/3\) barrier and \(12/25\) floor were inherited from the earlier Lee–Yang note and were checked only at the formulas used here. That note already treats the critical window and independent-sign example. The classical quadratic perturbation mechanism and Gaussian transform are also present in [Camia–Jiang–Newman](https://arxiv.org/html/2111.05146v2), Theorem 1 and equations (6)–(7). No new mechanism or literature-wide priority is claimed for those inputs.

The additional deductions here are the uniform extension of the own-unit block certificate to the cooled bases, its earlier actual-path consequence (18), the quantitative finite-support bound (21), the buffered confinement and local-return conclusion, and the native residual-energy estimate (30) with its information consequences. The fourth-only coupling monotonicity is used only through the already adopted transfer (42); no general higher mixed-cumulant sign is imported. The main target, including original non-Gaussian amplitude, pure-power full-mesh normalization, full field convergence, and Möbius covariance, remains unresolved.
