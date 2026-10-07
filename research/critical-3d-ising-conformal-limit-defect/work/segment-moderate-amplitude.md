# Physical slice decoupling at a larger segment amplitude

Research date: 2026-10-08. The complete physical-plane decoupling theorem extends from \(\theta_N=O(N^{-1/2})\) to a growing normalized amplitude, including \(\theta_N\asymp\sqrt{\log N/N}\) with a sufficiently small explicit prefactor. Total variation and both entropy directions tend to zero, and affinity tends to one, uniformly in the stated amplitude interval. The improvement comes from retaining the operator norm in the existing Gaussian bilinear moment comparison. It requires no new tilted-state covariance bound.

## Statement

Retain the definitions of the canonical straight critical state, the centered energy source \(B_N\), its normalization \(L_N\), and the complete physical plane laws \(P_{\theta,N},P_0\) from [segment-slice-decoupling.md](segment-slice-decoupling.md). Explicitly,

\[
\kappa=\pi^2/3-1,\qquad
m=2N+1,\qquad
b_E=8K_{\rm IR}\sqrt\kappa,\qquad
L_N=2\beta b_E\sqrt m,
\tag{1}
\]

\[
B_N=2\beta\sum_{k=-N}^N
[\alpha_{q_k}-\mu_0(\alpha_{q_k})],
\qquad
\frac{d\mu_{\theta,N}}{d\mu_0}
=\frac{e^{\theta B_N}}{M_N(\theta)}.
\tag{2}
\]

Set

\[
\overline r_N=\frac{\log(2N)}{16\kappa(2N+1)},
\qquad
R_N=\log\frac1{\overline r_N}.
\tag{3}
\]

Thus \(R_N=\log N-\log\log N+O(1)\). Write \(d_N(t)\) and \(\mathcal A_N(t)\) for total variation and affinity between \(P_{t/L_N,N}\) and \(P_0\), with the entire physical spin plane observed.

**Theorem.** Fix \(0<c<1/2\). Uniformly over

\[
|t|\le c\sqrt{R_N},
\qquad\text{equivalently}\qquad
|\theta|\le\frac{c\sqrt{R_N}}{L_N},
\tag{4}
\]

one has

\[
d_N(t)\longrightarrow0,\qquad
\mathcal A_N(t)\longrightarrow1,
\tag{5}
\]

\[
\operatorname{Ent}(P_{t/L_N,N}\mid P_0)
+\operatorname{Ent}(P_0\mid P_{t/L_N,N})
\longrightarrow0.
\tag{6}
\]

More quantitatively, for every \(0<\zeta<(1-2c)/2\), uniformly over (4),

\[
d_N(t)
=O_c\!\left(\overline r_N^{(1-2c)/2-\zeta}\right),
\qquad
1-\mathcal A_N(t)
=O_c\!\left(\overline r_N^{1-2c-\zeta}\right),
\tag{7}
\]

\[
\operatorname{Ent}(P_{t/L_N,N}\mid P_0)
+\operatorname{Ent}(P_0\mid P_{t/L_N,N})
=O_c\!\left(\overline r_N^{(1-2c)/2-\zeta}\right).
\tag{8}
\]

The constants may also depend on \(\zeta\) and the already fixed model constants. For example, \(c=1/4\) permits a normalized amplitude \(\sqrt{R_N}/4\), with total variation and symmetric entropy decaying at every power strictly below \(1/4\) of \(\overline r_N\), and affinity deficit at every power strictly below \(1/2\).

For every fixed \(T<\infty\), there is a stronger compact-amplitude conclusion. For every \(0<\zeta<1/2\), uniformly for \(|t|\le T\),

\[
d_N(t)=O_{T,\zeta}\!\left(\overline r_N^{1/2-\zeta}\right),
\qquad
1-\mathcal A_N(t)
=O_{T,\zeta}\!\left(\overline r_N^{1-\zeta}\right),
\tag{9}
\]

\[
\operatorname{Ent}(P_{t/L_N,N}\mid P_0)
+\operatorname{Ent}(P_0\mid P_{t/L_N,N})
=O_{T,\zeta}\!\left(\overline r_N^{1/2-\zeta}\right).
\tag{10}
\]

The allowed lattice coupling amplitude still vanishes. This theorem does not reach a fixed nonzero \(\theta\), the unit-strength displaced segment, or the two entire translated straight-line ground states.

## Determinant Laplace bound

Let \(H_j=\sum_{\ell=1}^j\ell^{-1}\), and put

\[
\mathcal B=4K_{\rm IR}^2\kappa,\qquad b_E=4\sqrt{\mathcal B}.
\tag{11}
\]

For \(j\) consecutive longitudinal sites, let \(K_j\) be the positive semidefinite matrix with entries

\[
(K_j)_{ab}=\frac{2K_{\rm IR}}{1+|a-b|},
\qquad
T_{j,N}=\frac{K_j}{\sqrt{\mathcal B}\sqrt m}.
\tag{12}
\]

The all-order comparison in [line-moment-bound.md](line-moment-bound.md), combined with energy convex order from [finite-segment-amplitude.md](finite-segment-amplitude.md), gives for

\[
Z_{j,N}=\frac1{b_E\sqrt m}
\sum_{k\in J_j}[\alpha_{q_k}-\mu_0(\alpha_{q_k})]
\tag{13}
\]

the bound

\[
\boxed{\quad
\mathbb E e^{sZ_{j,N}}
\le\det(I-s^2T_{j,N}^2)^{-1/2},
\qquad |s|\|T_{j,N}\|<1.
\quad}
\tag{14}
\]

To check the normalization and the radius in this step, energy convex order first compares \(Z_{j,N}\) to

\[
\frac2{v b_E\sqrt m}\sum_{k\in J_j}V_y(k).
\]

This comparison variable is symmetric. Its even moments are bounded by those of

\[
\frac4{b_E\sqrt m}\sum_{k\in J_j}g_kh_k
=\frac1{\sqrt{\mathcal B}\sqrt m}\sum_{k\in J_j}g_kh_k,
\]

where the two independent Gaussian vectors have covariance \(K_j\). Summing the nonnegative even series proves (14) for either sign of \(s\). The exact Gaussian determinant needs only the operator-norm radius shown in (14), not the smaller radius obtained by bounding the determinant by its trace.

The established Hilbert–Schmidt estimate and the row-sum bound give

\[
\operatorname{Tr}T_{j,N}^2\le\frac jm,
\qquad
\|T_{j,N}\|
\le\frac{2H_j-1}{\sqrt{\kappa m}}.
\tag{15}
\]

Indeed, a row of \(K_j\) is at most \(2K_{\rm IR}(2H_j-1)\); its nonnegative symmetric entries bound the operator norm by this maximal row sum. For \(s^2\|T_{j,N}\|^2<1\),

\[
-\frac12\log\det(I-s^2T_{j,N}^2)
\le
\frac{s^2\operatorname{Tr}T_{j,N}^2}
{2(1-s^2\|T_{j,N}\|^2)}.
\tag{16}
\]

This follows termwise from \(-\log(1-x)\le x/(1-x_*)\) for \(0\le x\le x_*<1\). All matrices are finite; no bounded infinite convolution operator is being assumed.

Define the two explicit norm bounds

\[
\delta_N=\frac{2H_N-1}{\sqrt{\kappa m}},
\qquad
\Delta_N=\frac{2H_m-1}{\sqrt{\kappa m}}.
\tag{17}
\]

The normalized half scores \(X_\pm\) of the preceding note are \(Z_{N,N}\) on the respective halves. Since \(N/m<1/2\), (14)–(16) imply

\[
\boxed{\quad
\log\mathbb E e^{sX_\pm}
\le\frac{s^2}{4(1-s^2\delta_N^2)},
\qquad |s|\delta_N<1.
\quad}
\tag{18}
\]

For the full score \(B_N/L_N=Z_{m,N}\), they give

\[
\boxed{\quad
\log\mathbb E e^{sB_N/L_N}
\le\frac{s^2}{2(1-s^2\Delta_N^2)},
\qquad |s|\Delta_N<1.
\quad}
\tag{19}
\]

Both \(\delta_N\) and \(\Delta_N\) are \(O(\log N/\sqrt N)\).

## Finite-amplitude covariance bound

The associated half scores have

\[
0\le r_N:=\operatorname{Cov}(X_+,X_-)\le\overline r_N.
\]

Their nonnegative Hoeffding kernel has mass \(r_N\). For a positive anchor \(s>|t|>0\), apply the exponential covariance identity with the anchor having the sign of \(t\). By Cauchy–Schwarz and (18), if \(2s\delta_N<1\),

\[
\operatorname{Cov}(e^{sX_+},e^{sX_-})
\le\mathbb E e^{2sX_+}
\le\exp\!\left[\frac{s^2}{1-4s^2\delta_N^2}\right],
\tag{20}
\]

and the same inequality holds with \(-s\). Hölder with exponent \(|t|/s\) in the positive kernel measure now yields

\[
\boxed{\quad
\varepsilon_N(t):=
\operatorname{Cov}(e^{tX_+},e^{tX_-})
\le E_N(t;s),
\quad}
\tag{21}
\]

\[
E_N(t;s)=
t^2\overline r_N^{\,1-|t|/s}
s^{-2|t|/s}
\exp\!\left[
\frac{|t|s}{1-4s^2\delta_N^2}
\right].
\tag{22}
\]

If \(r_N=0\), the covariance kernel vanishes and the left side of (21) is zero. If \(t=0\), set \(E_N(0;s)=0\).

The full physical conditional reflection-positive lemma and the bounded central-slice correction, already proved in [segment-slice-decoupling.md](segment-slice-decoupling.md), then give

\[
\boxed{\quad
d_N(t)\le\sqrt{E_N(t;s)}+\frac{\beta|t|}{L_N},
\qquad
1-\mathcal A_N(t)
\le E_N(t;s)+\frac{2\beta^2t^2}{L_N^2}.
\quad}
\tag{23}
\]

Neither use of that lemma imposed a small-\(t\) restriction. Only the exponential covariance estimate in the earlier theorem did so, and (21) replaces it.

## Growing interval

Take \(s=\sqrt{R_N}\). Since

\[
R_N\delta_N^2,\;R_N\Delta_N^2
=O\!\left(\frac{(\log N)^3}N\right)\longrightarrow0,
\tag{24}
\]

the radius requirement holds for all sufficiently large \(N\). Also \(s\ge1\) eventually, so the factor \(s^{-2|t|/s}\) is at most one. For \(|t|\le c\sqrt{R_N}\), (22) gives the explicit bound

\[
E_N(t;\sqrt{R_N})
\le c^2R_N
\exp[-\gamma_N(c)R_N],
\qquad
\gamma_N(c)=1-c-\frac{c}{1-4R_N\delta_N^2}.
\tag{25}
\]

Here \(\gamma_N(c)\to1-2c>0\). Thus the right side is

\[
O_c(R_N)\exp[-(1-2c+o(1))R_N].
\tag{26}
\]

Equations (23)–(26), together with \(|t|/L_N=O_c(\sqrt{\log N/N})\), prove (5) and (7). Powers of \(R_N\), and the vanishing correction in the exponent, are absorbed by the arbitrarily small power loss \(\zeta\). The central-slice terms decay at least as fast as the stated rates.

If instead \(|t|\le T\), (22) gives

\[
E_N(t;\sqrt{R_N})
\le T^2\exp[-R_N+O_T(\sqrt{R_N})].
\tag{27}
\]

This proves (9), again allowing an arbitrarily small power loss.

## Entropy in the larger interval

The two density inequalities in the preceding theorem are valid at any bounded finite source amplitude; only their particular Laplace constants were restricted to \(|t|\le1/4\). They apply here with new determinant constants. Let

\[
R=\frac{dP_{t/L_N,N}}{dP_0},
\qquad d=d_N(t)>0,\qquad
u_N(t)=\frac{|t|\sqrt{I_N}}{L_N}.
\]

Conditional Jensen, \(M_N\ge1\), and (19) imply, whenever \(2|t|\Delta_N<1\),

\[
\log\mathbb E R^2
\le\frac{2t^2}{1-4t^2\Delta_N^2},
\qquad
\log M_N(t/L_N)
\le\frac{t^2}{2(1-t^2\Delta_N^2)}.
\tag{28}
\]

Consequently,

\[
\operatorname{Ent}(P_{t/L_N,N}\mid P_0)
\le d\left[
1+\frac{2t^2}{1-4t^2\Delta_N^2}
+\log\frac1d\right],
\tag{29}
\]

\[
\operatorname{Ent}(P_0\mid P_{t/L_N,N})
\le d\left[
1+\frac{t^2}{2(1-t^2\Delta_N^2)}
\right]+u_N(t)\sqrt d.
\tag{30}
\]

When \(d=0\), both entropies vanish. The physical-plane Fisher theorem gives \(I_N=O(\log N)\), so on (4),

\[
u_N(t)=O_c\!\left(\frac{\log N}{\sqrt N}\right).
\tag{31}
\]

The determinant contributions in the brackets of (29)–(30) are \(O_c(R_N)\). The total variation has the positive power decay (7). The elementary function \(x\log(1/x)\) is increasing for sufficiently small \(x\), which allows its bound to be passed from the upper estimate on \(d\). Equations (29)–(31) therefore prove (6) and (8), with logarithmic factors absorbed by a slightly smaller power loss in the estimate on \(d\).

For \(|t|\le T\), both determinant contributions are uniformly bounded for large \(N\), and \(u_N(t)=O_T(\sqrt{\log N/N})\). Combining (9) with (29)–(30) similarly proves (10).

## Full-state response

The weak source has a nontrivial effect when the entire Gibbs configuration is observed. This follows from the already sourced associated-sequence central limit theorem in [line-average-limit.md](line-average-limit.md), applied now to the centered energy row

\[
a_k=\alpha_{q_k}-\mu_0(\alpha_{q_k}),\qquad
\chi_A=\sum_{n\in\mathbb Z}\operatorname{Cov}(a_0,a_n).
\]

This row is bounded, stationary, and associated. Its covariance sum is finite by the endpoint energy bound, and is strictly positive: the finite-energy property gives \(\operatorname{Var}(a_0)>0\), while all its covariances are nonnegative. Thus

\[
\frac{B_N}{L_N}\ \xrightarrow{\rm law}
Z\sim\mathcal N(0,\sigma_A^2),
\qquad
\sigma_A^2=\frac{\chi_A}{b_E^2}>0.
\tag{32}
\]

For every fixed real \(t\), the determinant estimate (19) bounds the exponential moment at \(2t\), and at any other fixed parameter, uniformly for sufficiently large \(N\). It supplies the uniform integrability needed for

\[
M_N(t/L_N)\longrightarrow e^{t^2\sigma_A^2/2}
\]

and for passing the absolute likelihood difference to the limit. Consequently,

\[
\boxed{\quad
\operatorname{TV}(\mu_{t/L_N,N},\mu_0)
\longrightarrow
\frac12\mathbb E\left|e^{tZ-t^2\sigma_A^2/2}-1\right|
=2\Phi\!\left(\frac{|t|\sigma_A}{2}\right)-1,
\quad}
\tag{33}
\]

where \(\Phi\) is the standard normal distribution function. The limit is strictly positive for every \(t\ne0\). Similarly, the exact affinity identity gives

\[
\boxed{\quad
\mathcal A(\mu_{t/L_N,N},\mu_0)
=\frac{M_N(t/(2L_N))}{\sqrt{M_N(t/L_N)}}
\longrightarrow e^{-t^2\sigma_A^2/8}.
\quad}
\tag{34}
\]

Equations (33)–(34) concern observation of the entire physical Gibbs configuration, while (9)–(10) concern its complete \(z=0\) plane. They identify a source with a nontrivial global response whose midpoint plane becomes asymptotically unable to detect it. The central limit theorem is used only for this corollary; the quantitative decoupling result is independent of it.

There is also a stronger separation of these observation scopes in the growing interval. If

\[
|t_N|\longrightarrow\infty,\qquad |t_N|\le c\sqrt{R_N},
\]

then

\[
\boxed{\quad
\operatorname{TV}(\mu_{t_N/L_N,N},\mu_0)\longrightarrow1,
\qquad
\mathcal A(\mu_{t_N/L_N,N},\mu_0)\longrightarrow0,
\quad}
\tag{35}
\]

while (5)–(6) still hold for their complete physical-plane marginals. This requires no moderate-deviation theorem. Put \(Z_N=B_N/L_N\). For each fixed \(a>0\), the nondegenerate Gaussian limit supplies \(p_a>0\) such that both \(\mu_0(Z_N\ge a)\) and \(\mu_0(Z_N\le-a)\) are at least \(p_a\) for all sufficiently large \(N\). Hence \(M_N(t_N/L_N)\ge p_a e^{|t_N|a}\). On \(\{|Z_N|\le a/2\}\), the full likelihood is at most \(p_a^{-1}e^{-|t_N|a/2}\), so

\[
1-\operatorname{TV}(\mu_{t_N/L_N,N},\mu_0)
\le\mu_0(|Z_N|>a/2)+p_a^{-1}e^{-|t_N|a/2}.
\]

First send \(N\to\infty\) and then \(a\to\infty\). This proves the first limit in (35), including alternating signs of \(t_N\); the affinity limit follows from \(\operatorname{TV}\le\sqrt{1-\mathcal A^2}\).

The subsequent [physical-slab theorem](slab-shape-response.md) extends the observation region to thickness \(h_N=o(N/\log N)\) in a growing normalized-amplitude interval, with an improved sufficient constant \(c<1/\sqrt2\) under its stated normalization. At compact normalized amplitude, it permits \(h_N=o(N)\). It also treats remote unit-strength finite blocks at exponential separation. The [separated-profile theorem](../msg/separated-profile-response.md) controls the exact connected free energy of unequal profiles with either coupling sign.

For nonnegative geometric softening amplitudes, the later [admissible-path theorem](finite-amplitude-slab-response.md) further reaches \(\theta_N=o((\log N)^{-1/2})\) for complete-plane total variation and \(\theta_N=o((N\log N)^{-1/4})\) for both relative entropies. It uses the general signed energy product estimate throughout the coupling path. The two-sided normalized-amplitude statement above remains independently valid.

## Scope and verification

This is a larger-amplitude result for the prescribed physical critical state and the complete physical spin plane. It uses a finite-rank Gaussian moment comparison to control an actual normalized Ising source; it makes no Gaussian assumption about that source. It proves neither a fixed-amplitude long-segment deformation nor the non-Gaussian conformal bulk limit.

The determinant normalization, the operator-norm radius, the symmetric-comparator use in the all-order exponential series, the covariance interpolation, and both entropy directions were independently checked before writing. The final [written-theorem review](../msg/segment-moderate-amplitude-review.md) checked all (1)–(35), the uniform rates in both amplitude regimes, and the full-state response corollary, and passed without required corrections.
